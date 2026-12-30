#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Paso de construcción determinista del repositorio `cti_daily`.

Hace cuatro cosas y ninguna de ellas requiere red:

  1. Regenera el HTML de todo informe cuyo `.md` sea más reciente (el `.md` manda).
  2. Regenera el índice del README entre las marcas AUTO-ÍNDICE.
  3. Regenera los agregados `ioc_ipv4.txt`, `ioc_ipv6.txt` e `ioc_url.txt`.
  4. Informa del estado de vigencia de cada informe: eso es lo que decide, cada
     día, sobre qué hay que volver a investigar.

Lo que este script NO hace —y no puede hacer— es averiguar si hay información
nueva sobre un actor. Eso exige un analista o un agente con acceso a fuentes.
El script prepara la decisión; no la toma.

Uso:
    python3 tools/cti_build.py              # construye y escribe
    python3 tools/cti_build.py --check      # no escribe; sale 1 si algo cambiaría (CI)
    python3 tools/cti_build.py --force      # regenera todos los HTML aunque no toque el .md
    python3 tools/cti_build.py --json       # estado de vigencia en JSON, para automatizar

Sin dependencias: sólo la biblioteca estándar de Python 3.8+.
"""

import argparse
import base64
import csv
import datetime as _dt
import filecmp
import io
import ipaddress
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ───────────────────────────────────────────────────────────────────────────
# Política de publicación.
#
# Sólo los informes cuyo marcado TLP esté en este conjunto entran en el índice
# público y en los agregados de IOC. El repositorio es público: un informe
# TLP:AMBER o superior que se añada mañana quedará fuera por diseño, sin
# depender de que alguien se acuerde. Si algún día el repositorio pasa a
# privado, amplíese este conjunto de forma explícita y documentada.
# ───────────────────────────────────────────────────────────────────────────
TLP_PUBLICABLE = {"TLP:CLEAR", "TLP:WHITE"}

MARCA_INI = "<!-- AUTO-ÍNDICE: no editar a mano. Lo regenera tools/cti_build.py -->"
MARCA_FIN = "<!-- FIN AUTO-ÍNDICE -->"

FICHEROS_IOC = {
    "ipv4": "ioc_ipv4.txt",
    "ipv6": "ioc_ipv6.txt",
    "url": "ioc_url.txt",
    "hash": "ioc_hash.txt",
}

# El índice con contexto. Los `ioc_*.txt` son listas planas para ingesta
# automática; este CSV es la misma información con lo que esas listas pierden:
# de qué informe sale cada indicador, con qué confianza, qué acción permite y
# por qué está ahí. Incluye TODOS los tipos de indicador, no sólo los tres que
# tienen fichero agregado propio: hashes, nombres de fichero, agentes de
# usuario, identificadores de aplicación, ASN, CVE y cuanto declare el Anexo A.
FICHERO_INDICE = "ioc_index.csv"

# El mapa de relaciones. Se genera igual que la portada y por la misma razón:
# un diagrama con los datos incrustados a mano queda obsoleto en silencio en
# cuanto se publica un informe nuevo, y nadie se entera. Aquí la fuente de
# verdad es `red-actores.json`; la plantilla sólo pone el motor alrededor, y la
# construcción comprueba que cada nodo apunte a un informe que existe y avisa
# de los informes que todavía no están en el grafo.
RED_DATOS = "red-actores.json"
RED_PLANTILLA = os.path.join("render", "red_actores_plantilla.html")
RED_SALIDA = "red-actores-3d.html"

COLUMNAS_INDICE = [
    "informe", "fecha_informe", "tlp", "pap", "tipo", "valor", "puerto",
    "confianza", "caducidad", "accion_permitida", "agregado", "contexto",
]

# Tipos de la primera columna del Anexo A que alimentan cada fichero.
TIPO_A_FICHERO = {
    "ipv4": "ipv4",
    "ip": "ipv4",
    "ipv6": "ipv6",
    "domain": "url",
    "dominio": "url",
    "url": "url",
    "fqdn": "url",
    "hostname": "url",
    "sha256": "hash",
    "sha1": "hash",
    "sha512": "hash",
    "md5": "hash",
    "imphash": "hash",
}

# Longitud en caracteres hexadecimales de cada algoritmo admitido. Un valor que
# no case exactamente con una de estas longitudes no es un hash y se descarta:
# en las tablas del Anexo A conviven hashes con nombres de fichero y con notas.
LONGITUD_HASH = {32: "md5", 40: "sha1", 64: "sha256", 128: "sha512"}
RE_HEX = re.compile(r"^[0-9a-fA-F]+$")

RE_DOMINIO = re.compile(
    r"^(?=.{1,253}$)(?!-)[a-z0-9-]{1,63}(?<!-)(\.(?!-)[a-z0-9-]{1,63}(?<!-))+$", re.I
)


# ───────────────────────────────────────────────────── utilidades de lectura

def desenmascarar(v):
    """Revierte el ofuscado defensivo habitual: 1.2.3[.]4 → 1.2.3.4"""
    v = v.strip().strip("`").strip()
    v = v.replace("[.]", ".").replace("(.)", ".").replace("{.}", ".")
    v = v.replace("[:]", ":").replace("[@]", "@")
    v = re.sub(r"^h(?:xx|XX)p(s?)://", r"http\1://", v)
    v = re.sub(r"^\[|\]$", "", v)
    return v.strip()


def frontmatter(texto):
    """Subconjunto de YAML suficiente para la cabecera de estos informes."""
    if not texto.startswith("---"):
        return {}
    fin = texto.find("\n---", 3)
    if fin < 0:
        return {}
    datos = {}
    for linea in texto[3:fin].split("\n"):
        m = re.match(r'^([a-z_]+):\s*(.*)$', linea.strip())
        if not m:
            continue
        clave, valor = m.group(1), m.group(2).strip()
        if valor.startswith('"') and valor.endswith('"') and len(valor) > 1:
            valor = valor[1:-1]
        datos[clave] = valor
    return datos


def _clave_version(v):
    """'1.10' va después de '1.9', no antes: se compara por componentes."""
    try:
        return tuple(int(x) for x in v.split("."))
    except ValueError:
        return (0,)


def fecha_version(texto, version, fecha_fm):
    """Fecha de la versión vigente, leída del control de cambios del informe.

    El campo `fecha:` del front matter es la de emisión y no se toca: es el
    origen del expediente. Pero la ficha de la portada anunciaba esa fecha en
    informes que llevaban meses revisados, con lo que un lector veía «septiembre»
    en un producto cuya versión vigente es de noviembre. La fecha que importa
    para decidir si leerlo es la de la versión que va a leer.

    Devuelve (fecha, avisos). Se busca la fila cuya versión coincide con la del
    front matter, no la última de la tabla: las filas no están siempre en orden.
    """
    # Los `\*{0,2}` no son adorno: **la convención de la cartera es escribir en
    # negrita la fila de la versión vigente**, y sin ellos la regex no la veía.
    # El efecto era justo el que esta función existe para evitar: el 21-11-2026
    # la portada anunciaba `CTI-2026-045` v1.4 con su fecha de EMISIÓN, porque
    # su fila `| **1.4** | **2026-11-21** |` no coincidía y se caía al valor por
    # omisión. Afectaba a tres informes a la vez y el aviso lo decía en voz alta
    # sin que nadie lo leyera.
    filas = re.findall(
        r"^\|\s*\*{0,2}\s*(\d+(?:\.\d+)*)\s*\*{0,2}\s*"
        r"\|\s*\*{0,2}\s*(\d{4}-\d{2}-\d{2})\s*\*{0,2}\s*\|",
        texto, re.M)
    if not filas:
        return fecha_fm, ["no tiene control de cambios legible; se usa la fecha de emisión"]
    m = dict(filas)
    avisos = []
    if version not in m:
        return fecha_fm, ["declara la versión %s, que no figura en su control de "
                          "cambios (%s); se usa la fecha de emisión"
                          % (version, ", ".join(sorted(m, key=_clave_version)))]
    # Si el control de cambios registra una versión posterior a la declarada,
    # alguien añadió la fila y olvidó subir el front matter.
    mayor = max(m, key=_clave_version)
    if _clave_version(mayor) > _clave_version(version):
        avisos.append("declara la versión %s pero su control de cambios llega a la %s"
                      % (version, mayor))
    return m[version], avisos


def _plegar(s):
    """Minúsculas sin diacríticos, para que el buscador de la portada
    encuentre «extorsion» cuando el informe dice «extorsión».

    El mismo plegado se aplica en el navegador sobre lo que se teclea, de modo
    que los dos lados de la comparación se normalizan igual.
    """
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.lower()


def _afirmacion(texto):
    """La afirmación central del informe: su primer subtítulo `## `.

    Se lee del documento en lugar de mantenerse en el frontmatter porque ya
    está escrita ahí y duplicarla garantizaría que las dos copias divergieran.
    """
    m = re.search(r"^## (.+)$", texto, re.M)
    return m.group(1).strip() if m else ""


def _bajada(texto):
    """El segundo subtítulo `### `. No se muestra en la tarjeta —no cabe— pero
    sí se indexa: es donde están los nombres de operación, las fechas y los
    países concretos, y por tanto donde buscará quien busque «Brasil» o
    «FrostArmada».
    """
    m = re.search(r"^### (.+)$", texto, re.M)
    return m.group(1).strip() if m else ""


# Sinónimos de la taxonomía, para que el buscador encuentre lo que la gente
# teclea y no lo que el catálogo decidió llamarlo. Se mantiene corto a
# propósito: cada entrada es una promesa de que esos términos devuelven ESE
# conjunto de informes, y una lista larga de sinónimos acaba mintiendo. Va
# indexado por la categoría canónica — las OCHO de `TAXONOMIA`, y sólo ésas:
# una clave que no sea un valor canónico es sinónimo muerto que nunca casa.
SINONIMOS = {
    "Perfil de operación de extorsión": "ransomware raas cifrado rescate extorsion",
    "Perfil de actor estatal": "apt estado estatal espionaje",
    "Perfil de actor": "apt",
    "Perfil de ecosistema": "panorama ecosistema",
    "Perfil de red de bots": "botnet ddos denegacion de servicio",
    "Perfil de operación sin atribuir": "apt sin atribuir clúster",
    "Evaluación estratégica": "panorama tendencia",
    "Método analítico": "metodo fuentes coleccion",
}

# La taxonomía cerrada del campo `tipo`. Es cerrada a propósito y la compuerta
# la hace cumplir (regla G9): el campo se infló una vez a 22 valores porque
# cada informe nuevo le pegaba su aportación metodológica —«+ el cuarto
# discriminante de fechado»—, y una píldora distinta por informe no clasifica
# nada. Lo que el informe aporta va en su título y en su §1, no en el campo que
# agrupa la portada.
#
# Los dos valores de ecosistema NO se fusionan: el grafo pinta la función de
# cada nodo leyendo este campo, y un «Perfil de ecosistema» en `CTI-2026-045`
# —cuyos nodos son de tipo `crimen` y cuyo campo `actor` dice sólo «Liso»— se
# pintaría como extorsión. La distinción es la que salva ese color.
TAXONOMIA = tuple(SINONIMOS)


def _marcado_ligero(s, e):
    """Escapa a HTML y convierte el marcado mínimo que llevan los subtítulos:
    `código` y **énfasis**. No es un intérprete de Markdown y no pretende
    serlo; sólo evita que el lector vea los asteriscos y las comillas.
    """
    s = e(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    return s


def _grupo_y_alias(actor):
    """Separa «WhiteArmor · alias · alias» en el nombre y el resto.

    «No aplica» no nombra a nadie: si encabeza el campo, manda lo que sigue.
    """
    partes = actor.split(" · ")
    if partes[0] == "No aplica" and len(partes) > 1:
        partes = partes[1:]
    return partes[0], " · ".join(partes[1:])


def _parrafo_alias(alias, e):
    return '<p class="alias">%s</p>' % _marcado_ligero(alias, e) if alias else ""


def informes():
    """Devuelve los informes ordenados por identificador."""
    salida = []
    for nombre in sorted(os.listdir(RAIZ)):
        if not re.match(r"^CTI-\d{4}-\d{3}.*\.md$", nombre):
            continue
        ruta = os.path.join(RAIZ, nombre)
        texto = open(ruta, encoding="utf-8").read()
        fm = frontmatter(texto)
        salida.append({
            "md": nombre,
            "html": nombre[:-3] + ".html",
            "ruta": ruta,
            "texto": texto,
            "fm": fm,
            "id": fm.get("id", nombre[:12]),
            "tlp": fm.get("tlp", "").upper(),
            "publicable": fm.get("tlp", "").upper() in TLP_PUBLICABLE,
            "afirmacion": _afirmacion(texto),
            "bajada": _bajada(texto),
        })
        f_emision = fm.get("fecha", "")
        f_act, avisos_v = fecha_version(texto, fm.get("version", ""), f_emision)
        salida[-1]["emitido"] = f_emision
        salida[-1]["actualizado"] = f_act
        salida[-1]["revisado"] = bool(f_act and f_emision and f_act != f_emision)
        salida[-1]["avisos_version"] = avisos_v
    return salida


# ─────────────────────────────────────────────────────────── extracción IOC

def _normalizar_cabecera(c):
    return re.sub(r"[*`]", "", c).strip().lower()


def _limpiar_prosa(c):
    """Deja una celda de tabla legible en un CSV: sin énfasis ni comillas."""
    c = re.sub(r"\*\*|\*|`", "", c)
    c = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c)   # enlaces → sólo el texto
    return re.sub(r"\s+", " ", c).strip()


ALIAS_COLUMNA = {
    "tipo": ("tipo", "type"),
    "valor": ("valor", "value", "indicador"),
    "contexto": ("contexto", "context", "descripción", "descripcion"),
    "confianza": ("confianza", "confidence"),
    "caducidad": ("caducidad", "validez", "vigencia"),
    "accion": ("acción permitida", "accion permitida", "uso",
               "acción", "accion", "acción recomendada"),
}

NORMALIZA_TIPO = {
    "sha-256": "sha256", "sha-1": "sha1", "sha-512": "sha512",
    "md-5": "md5", "ip": "ipv4", "dominio": "domain",
    "user-agent": "useragent", "agente de usuario": "useragent",
    "nombre de fichero": "filename", "ruta": "filepath",
}


def filas_ioc(inf):
    """Genera una fila por indicador a partir de las tablas marcadas `cti:ioc`.

    Un único parser alimenta tanto los agregados `ioc_*.txt` como el índice
    `ioc_index.csv`: así no puede ocurrir que un fichero contenga un indicador
    que el otro no.

    Tres cosas que este parser hace y conviene no deshacer:

    - **Mapea las columnas por nombre, no por posición.** Las tablas no son
      uniformes entre informes: CTI-2026-014 tiene una con columna `Caducidad`
      y otra sin `Confianza`. Por posición se leería la confianza de una
      columna que contiene otra cosa.
    - **Sigue dentro del anexo al cruzar un `###`.** El Anexo A de 014 está
      dividido en A.1 a A.4, y detenerse en el primer subtítulo dejaba fuera
      la infraestructura de red de A.3. Sólo termina en el siguiente `## `.
    - **Toma como valores los segmentos entre tildes invertidas, y no los
      parte más.** Una celda puede llevar varios indicadores, cada uno
      entrecomillado; partir además por `·` destrozaría valores que contienen
      ese carácter, como el marcador de auditoría de ARTEX.

    Deliberadamente NO rastrea la prosa: las tablas del Anexo A son la lista
    curada, con contexto, confianza y acción permitida, mientras que la prosa
    contiene indicadores citados, ejemplos y variantes señaladas como erróneas
    —como la errata de transcripción que CTI-2026-019 documenta en una IP de
    Microsoft—. Agregarla produciría ruido que nadie podría auditar después.
    """
    fm = inf["fm"]
    dentro, mapa = False, None
    for linea in inf["texto"].split("\n"):
        if "<!-- cti:ioc" in linea:
            dentro, mapa = True, None
            continue
        if not dentro:
            continue
        if linea.startswith("## "):          # fin del anexo
            dentro, mapa = False, None
            continue
        s = linea.strip()
        if not s.startswith("|"):
            continue
        celdas = [c.strip() for c in s.strip("|").split("|")]
        normal = [_normalizar_cabecera(c) for c in celdas]
        if normal and set("".join(normal)) <= set("-: "):
            continue                         # fila separadora
        if "tipo" in normal and ("valor" in normal or "indicador" in normal):
            mapa = {}
            for idx, nombre in enumerate(normal):
                for campo, alias in ALIAS_COLUMNA.items():
                    if nombre in alias and campo not in mapa:
                        mapa[campo] = idx
            continue
        if not mapa or "valor" not in mapa:
            continue

        def celda(campo):
            i = mapa.get(campo)
            return celdas[i] if i is not None and i < len(celdas) else ""

        tipo = _normalizar_cabecera(celda("tipo"))
        tipo = NORMALIZA_TIPO.get(tipo, tipo)
        bruto = celda("valor")
        valores = re.findall(r"`([^`]+)`", bruto)
        if not valores and bruto:
            valores = [bruto]
        for v in valores:
            valor = desenmascarar(v)
            if not valor or valor.startswith("(") or valor in ("—", "-"):
                continue
            puerto = ""
            # tipos del estilo `ipv4:puerto`, con el valor 1.2.3.4:5678
            if tipo.startswith(("ipv4", "ip")) and ":" in valor:
                posible, _, resto = valor.partition(":")
                if resto.isdigit():
                    try:
                        ipaddress.IPv4Address(posible)
                        valor, puerto = posible, resto
                    except ValueError:
                        pass
            yield {
                "informe": inf["id"],
                "fecha_informe": fm.get("fecha", ""),
                "tlp": inf["tlp"],
                "pap": fm.get("pap", ""),
                "tipo": tipo,
                "valor": valor,
                "puerto": puerto,
                "confianza": _limpiar_prosa(celda("confianza")),
                "caducidad": _limpiar_prosa(celda("caducidad")),
                "accion_permitida": _limpiar_prosa(celda("accion")),
                "contexto": _limpiar_prosa(celda("contexto")),
            }


def clasificar(fila):
    """Devuelve el agregado `ioc_*.txt` que corresponde a la fila, o None."""
    destino = TIPO_A_FICHERO.get(fila["tipo"])
    if not destino and fila["tipo"].startswith("ipv4"):
        destino = "ipv4"                     # cubre `ipv4:puerto`
    if not destino:
        return None
    v = fila["valor"]
    if destino == "ipv4":
        try:
            ipaddress.IPv4Address(v)
        except ValueError:
            return None
        return "ipv4"
    if destino == "ipv6":
        try:
            ipaddress.IPv6Address(v)
        except ValueError:
            return None
        return "ipv6"
    if destino == "hash":
        if RE_HEX.match(v) and len(v) in LONGITUD_HASH:
            return "hash"
        return None
    if "://" in v or RE_DOMINIO.match(v):
        return "url"
    return None


def construir_ioc(lista):
    """Devuelve (agregados ordenados, procedencia, filas del índice CSV)."""
    agregados = {k: set() for k in FICHEROS_IOC}
    procedencia = {k: {} for k in FICHEROS_IOC}
    indice = []
    for inf in lista:
        if not inf["publicable"]:
            continue
        for fila in filas_ioc(inf):
            clase = clasificar(fila)
            fila["agregado"] = FICHEROS_IOC[clase] if clase else ""
            indice.append(fila)
            if not clase:
                continue
            if clase == "hash":
                v = fila["valor"].lower()
            elif clase == "url" and "://" not in fila["valor"]:
                v = fila["valor"].lower()
            else:
                v = fila["valor"]
            agregados[clase].add(v)
            procedencia[clase].setdefault(v, [])
            if inf["id"] not in procedencia[clase][v]:
                procedencia[clase][v].append(inf["id"])
    ordenado = {}
    for clase, valores in agregados.items():
        if clase == "ipv4":
            ordenado[clase] = sorted(valores, key=lambda x: int(ipaddress.IPv4Address(x)))
        elif clase == "ipv6":
            ordenado[clase] = sorted(valores, key=lambda x: int(ipaddress.IPv6Address(x)))
        elif clase == "hash":
            # agrupados por algoritmo: md5, sha1, sha256, sha512
            ordenado[clase] = sorted(valores, key=lambda x: (len(x), x))
        else:
            ordenado[clase] = sorted(valores)
    indice.sort(key=lambda f: (f["informe"], f["tipo"], f["valor"]))
    return ordenado, procedencia, indice


# ──────────────────────────────────────────────────────────────── vigencia

def vigencia(fm, hoy):
    """Estado de caducidad: lo que decide si hoy hay que reinvestigar."""
    caduca = fm.get("caduca", "")
    try:
        f = _dt.date.fromisoformat(caduca)
    except ValueError:
        return "sin fecha", None
    dias = (f - hoy).days
    if dias < 0:
        return "caducado", dias
    if dias <= 14:
        return "por caducar", dias
    return "vigente", dias


ETIQUETA = {
    "vigente": "vigente",
    "por caducar": "**por caducar**",
    "caducado": "**CADUCADO**",
    "sin fecha": "sin fecha",
}


# ───────────────────────────────────────────────────────────────── renderizado

def renderizar(lista, forzar=False, simular=False):
    """Regenera el HTML que no coincida con lo que produce su `.md`.

    La comparación es **por contenido, no por fecha de modificación**. git no
    preserva los mtime: en un clon nuevo o en un runner de CI todos los
    ficheros reciben la hora del checkout en un orden arbitrario, así que
    comparar mtimes da un resultado aleatorio —y de hecho hizo fallar la
    primera ejecución del flujo de verificación, que declaró obsoleto un
    informe intacto—. El renderizador es determinista: produce el mismo byte
    para la misma entrada. La pregunta correcta, por tanto, es si el HTML
    publicado es el que produce el `.md` de hoy.
    """
    hechos = []
    tmp = tempfile.mkdtemp(prefix="cti-build-")
    try:
        for inf in lista:
            destino = os.path.join(RAIZ, inf["html"])
            candidato = os.path.join(tmp, inf["html"])
            proc = subprocess.run(
                [sys.executable, os.path.join(RAIZ, "render", "cti_render.py"),
                 inf["ruta"], "-o", candidato],
                check=True, cwd=RAIZ,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            )
            # El renderizador anuncia cada éxito por stderr: eso es ruido aquí.
            # Sus avisos de directiva mal puesta, en cambio, hay que verlos.
            for linea in (proc.stderr or "").splitlines():
                if re.search(r"aviso|error|warning", linea, re.I):
                    print("  %s: %s" % (inf["md"], linea.strip()), file=sys.stderr)
            igual = os.path.exists(destino) and \
                filecmp.cmp(candidato, destino, shallow=False)
            if igual and not forzar:
                continue
            hechos.append(inf["md"])
            if not simular:
                shutil.copyfile(candidato, destino)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return hechos


# ───────────────────────────────────────────────────────────────────── índice

def tabla_indice(lista, hoy):
    filas = [
        "| Informe | Tema | Tipo | Versión de | Ver. | TLP | Vigencia | Formatos |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for inf in lista:
        fm = inf["fm"]
        estado, dias = vigencia(fm, hoy)
        if estado == "caducado":
            vig = "%s · hace %d d" % (ETIQUETA[estado], abs(dias))
        elif dias is not None:
            vig = "%s · %d d" % (ETIQUETA[estado], dias)
        else:
            vig = ETIQUETA[estado]
        if not inf["publicable"]:
            filas.append(
                "| `%s` | *no publicado — %s* | — | %s | — | `%s` | — | — |"
                % (inf["id"], inf["tlp"] or "sin marcado", inf["actualizado"], inf["tlp"])
            )
            continue
        filas.append(
            "| `%s` | %s | %s | %s | %s | `%s` | %s | [md](%s) · [html](%s) |"
            % (
                inf["id"],
                fm.get("actor", "—"),
                fm.get("tipo", "—"),
                inf["actualizado"] or "—",
                fm.get("version", "—"),
                inf["tlp"] or "—",
                vig,
                inf["md"],
                inf["html"],
            )
        )
    return "\n".join(filas)


def tabla_ioc(ioc, procedencia, indice):
    filas = [
        "| Fichero | Indicadores | Tipos incluidos | Informes que aportan |",
        "|---|---|---|---|",
    ]
    desc = {
        "ipv4": "`ipv4`, `ip`, `ipv4:puerto`",
        "ipv6": "`ipv6`",
        "url": "`domain`, `url`, `fqdn`, `hostname`",
        "hash": "`md5`, `sha1`, `sha256`, `sha512`, `imphash`",
    }
    for clase, fichero in FICHEROS_IOC.items():
        fuentes = sorted({i for v in ioc[clase] for i in procedencia[clase][v]})
        filas.append(
            "| [`%s`](%s) | %d | %s | %s |"
            % (fichero, fichero, len(ioc[clase]), desc[clase],
               ", ".join("`%s`" % f for f in fuentes) if fuentes else "—")
        )
    tipos = sorted({f["tipo"] for f in indice})
    fuentes = sorted({f["informe"] for f in indice})
    filas.append(
        "| [`%s`](%s) | %d | todos: %s | %s |"
        % (FICHERO_INDICE, FICHERO_INDICE, len(indice),
           ", ".join("`%s`" % t for t in tipos) if tipos else "—",
           ", ".join("`%s`" % f for f in fuentes) if fuentes else "—")
    )
    return "\n".join(filas)


PORTADA = "index.html"
# Barlow Condensed 600 (licencia OFL, junto al fichero). Se incrusta en la
# portada para que siga sin hacer una sola petición a terceros.
FUENTE_TITULARES = os.path.join("render", "titulares.woff2")

CSS_PORTADA = """
@font-face{font-family:"Titulares";font-weight:600;font-display:swap;
  src:url(data:font/woff2;base64,__TITULARES__) format("woff2")}
*{box-sizing:border-box;margin:0;padding:0}
:root{
  color-scheme:dark;
  --amber:#f7a400;--mint:#4db99c;--sky:#8fb0ea;
  --amber-soft:rgba(247,164,0,.14);
  --bg:#080c18;--surface:#0f1830;--surface-2:#131e3a;
  --line:rgba(90,126,190,.28);--line-strong:#5a7ebe;
  --ink:#e9eefb;--ink-2:#b9c6e2;--ink-3:#8fa1c6;
  --mono:ui-monospace,"SF Mono","JetBrains Mono",Menlo,Consolas,monospace;
  --sans:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;
  --tit:"Titulares","Arial Narrow",var(--sans);
  --lado:clamp(18px,4vw,64px);
}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font-family:var(--sans);
  line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:var(--sky);text-underline-offset:.2em}
:focus-visible{outline:3px solid var(--amber);outline-offset:3px;border-radius:3px}
.tlp-bar{background:#fff;color:#000;font-family:var(--mono);font-size:11.5px;
  letter-spacing:.1em;text-align:center;padding:5px 10px;font-weight:700}
.wrap{max-width:1360px;margin:0 auto;padding:0 var(--lado) 72px}
h1,h2,.card h3,.stat .n{font-family:var(--tit);font-weight:600;text-wrap:balance}

header.hero{padding:30px 0 24px;border-bottom:1px solid var(--line)}
.eyebrow{font-family:var(--mono);font-size:12.5px;color:var(--amber);margin-bottom:4px}
h1{font-size:clamp(30px,3vw,42px);line-height:1.02}

/* La pieza protagonista: el grupo del informe actualizado más recientemente,
   al tamaño de una primera plana, con su afirmación debajo. No va sobre un
   bloque ámbar a propósito: aquí el ámbar a toda página se lee como TLP:AMBER. */
.ultimo{padding:clamp(30px,4vw,56px) 0 clamp(36px,4.6vw,62px)}
.ultimo-id{font-family:var(--mono);font-size:13px;color:var(--ink-2)}
.ultimo-id strong{color:var(--amber);font-weight:600}
.ultimo h2{font-size:clamp(40px,13.5vw,184px);line-height:.92;letter-spacing:-.015em;
  margin:14px 0 0;overflow-wrap:break-word}
.ultimo h2.largo{font-size:clamp(38px,7.3vw,104px);line-height:.96}
.ultimo h2 a{color:var(--ink);text-decoration:none}
.ultimo h2 a:hover{color:var(--amber)}
.alias{color:var(--sky);font-weight:600;overflow-wrap:anywhere}
.ultimo .alias{font-size:clamp(16px,1.5vw,21px);margin-top:12px}
.ultimo-pie{display:grid;grid-template-columns:minmax(0,68ch) auto;gap:20px 48px;
  justify-content:space-between;align-items:end;margin-top:24px}
.ultimo-pie p{color:var(--ink-2);font-size:16.5px;line-height:1.5}
.ultimo-pie .afirma{color:var(--ink);font-size:clamp(19px,1.75vw,25px);line-height:1.35;margin-bottom:12px}
.boton{display:inline-block;background:var(--amber);color:#1a1200;font-weight:650;
  font-size:16px;text-decoration:none;padding:13px 22px;border-radius:6px;white-space:nowrap;
  transition:transform .16s ease}
.boton:hover{transform:translateY(-2px)}

h2.sec{font-size:clamp(36px,4.6vw,64px);line-height:1;margin:clamp(64px,8vw,112px) 0 12px;
  scroll-margin-top:20px}
.sub{color:var(--ink-2);font-size:15.5px;margin-bottom:26px;max-width:72ch}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

.search{margin:0 0 30px}
.search-field{position:relative;display:flex;align-items:center}
.search-field .ic{position:absolute;left:16px;width:19px;height:19px;fill:none;
  stroke:var(--ink-2);stroke-width:2;stroke-linecap:round;pointer-events:none}
.search input{width:100%;font-family:var(--sans);font-size:17px;color:var(--ink);
  background:var(--surface);border:1px solid var(--line-strong);border-radius:6px;
  padding:15px 46px 15px 48px;transition:background .16s ease}
.search input::placeholder{color:var(--ink-3);opacity:1}
.search input:focus{background:var(--surface-2)}
.search input::-webkit-search-cancel-button{display:none}
.clr{position:absolute;right:10px;width:32px;height:32px;line-height:1;font-size:22px;
  background:none;border:0;border-radius:6px;color:var(--ink-2);cursor:pointer}
.clr:hover{color:var(--amber)}
.search-meta{display:flex;flex-wrap:wrap;gap:4px 12px;justify-content:space-between;
  align-items:baseline;margin-top:10px;font-size:13.5px;color:var(--ink-3)}
#cuenta{color:var(--ink);font-weight:600}
kbd{font-family:var(--mono);font-size:11.5px;border:1px solid var(--line-strong);
  border-bottom-width:2px;border-radius:4px;padding:1px 5px;color:var(--ink-2)}
@media (hover:none){.search-meta .tips{display:none}}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chip{font-family:var(--sans);font-size:13.5px;padding:6px 13px;
  border-radius:6px;background:none;border:1px solid var(--line-strong);color:var(--ink-2);
  cursor:pointer;transition:background .16s ease,color .16s ease}
.chip:hover{background:var(--surface-2);color:var(--ink)}
.chip.on{background:var(--amber);border-color:var(--amber);color:#1a1200;font-weight:600}
.empty{color:var(--ink-2);font-size:16px;max-width:70ch;margin-top:4px}
.empty strong{color:var(--amber)}

/* El atributo `hidden` lo oculta todo salvo lo que declare su propio `display`:
   la hoja del navegador trae `[hidden]{display:none}`, pero cualquier regla de
   autor —aquí `.card{display:flex}`— la gana por precedencia. El resultado era
   que el filtro marcaba las tarjetas como `hidden`, el contador decía «1
   informe de 49»… y las 49 seguían en pantalla. Ni el buscador ni las píldoras
   de categoría filtraban nada.
   Es uno de los pocos casos en que `!important` es la respuesta correcta:
   `hidden` es semántica del documento y debe ganar a la presentación. */
[hidden]{display:none !important}

/* El catálogo es una lista de grupos, no una rejilla de cajas: el nombre manda,
   la afirmación lo acompaña y la fila entera es pulsable. */
.card{position:relative;display:grid;
  grid-template-columns:126px minmax(0,1fr) minmax(0,1.2fr) 200px;gap:8px 32px;
  padding:16px 0 18px;border-top:1px solid var(--line)}
.grid .card:last-child{border-bottom:1px solid var(--line)}
.card::before{content:"";position:absolute;inset:-1px auto auto 0;width:100%;height:3px;
  background:var(--amber);transform:scaleX(0);transform-origin:left;transition:transform .32s cubic-bezier(.16,1,.3,1)}
.card:hover::before,.card:focus-within::before{transform:scaleX(1)}
.card .id{font-family:var(--mono);font-size:12.5px;line-height:1.6;color:var(--ink-3)}
.card .id b{display:block;color:var(--ink-2);font-weight:600}
.card .id .rev{color:var(--amber)}
.card h3{font-size:clamp(33px,2.9vw,42px);line-height:1;overflow-wrap:break-word}
.card h3 a{color:var(--ink);text-decoration:none}
.card h3 a::after{content:"";position:absolute;inset:0}
.card:hover h3 a{color:var(--amber)}
.card .alias{font-size:14px;line-height:1.45;margin-top:6px}
.card code{font-family:inherit;font-size:inherit}
.card .meta{color:var(--ink-2);font-size:16px;line-height:1.5;max-width:70ch}
.lado{display:flex;flex-direction:column;gap:3px;align-items:flex-start}
.pills{display:flex;flex-wrap:wrap;gap:2px 12px;min-width:0}
/* Ninguna píldora puede exceder a su contenedor: con `nowrap` y sin tope, el
   tipo de `CTI-2026-062` llegó a montarse sobre la tarjeta vecina. La de
   categoría es la única con texto libre, y la única que se parte en líneas. */
.pill{font-size:13px;color:var(--ink-3);white-space:nowrap;max-width:100%;min-width:0}
.pill.cat{white-space:normal;overflow-wrap:anywhere;flex-basis:100%;color:var(--ink)}
.pill.ok{color:#7fd6bd}
.pill.warn{color:#ffd27a}
.pill.bad{color:#ffb3b3}
.links{display:flex;flex-wrap:wrap;gap:6px 16px;position:relative;z-index:1}
.links a{display:inline-block;min-height:24px;line-height:24px;font-size:13px;color:var(--sky)}
.links a:hover{color:var(--amber)}

table{width:100%;border-collapse:collapse;font-size:15.5px}
th,td{text-align:left;padding:15px 18px 15px 0;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:13.5px;color:var(--ink-3);font-weight:600;border-bottom-color:var(--line-strong)}
td code{font-family:var(--mono);font-size:14px}
td.mono{font-family:var(--tit);font-weight:600;font-size:28px;line-height:1;color:var(--amber)}
td a{display:inline-block;min-height:24px}
.note{background:var(--amber-soft);border-radius:6px;padding:20px 24px;margin:28px 0;
  font-size:15.5px;color:var(--ink-2);max-width:88ch}
.note strong{color:var(--ink)}
.stats{display:grid;gap:28px 40px;margin-top:28px;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr))}
.stat{border-top:3px solid var(--amber);padding-top:14px}
.stat .n{font-size:clamp(46px,4vw,58px);line-height:1;white-space:nowrap}
.stat .l{color:var(--ink-2);font-size:15px;margin-top:6px}

/* La mirilla del mapa: el mismo fichero del grafo en modo reducido, no una
   copia. `loading=lazy` para que la portada no pague el coste si nadie baja
   hasta aquí, y una altura fija para que no salte el diseño al cargar. */
.mirilla{margin:0 calc(50% - 50vw);border-block:1px solid var(--line)}
.mirilla iframe{display:block;width:100%;height:min(560px,72vh);border:0}
.mirilla .pie a{min-height:24px}
.mirilla .pie{display:flex;flex-wrap:wrap;gap:4px 24px;align-items:baseline;
  justify-content:space-between;padding:14px var(--lado);border-top:1px solid var(--line);
  max-width:1360px;margin:0 auto;font-size:14.5px;color:var(--ink-2)}

footer{margin-top:88px;padding-top:24px;border-top:1px solid var(--line);
  color:var(--ink-2);font-size:14px;max-width:92ch}

.saltar{position:absolute;left:12px;top:-80px;z-index:9;background:var(--amber);color:#1a1200;
  font-weight:650;padding:12px 18px;border-radius:0 0 6px 6px}
.saltar:focus{top:0}

@media (max-width:1100px) and (min-width:901px){
  .card{grid-template-columns:126px minmax(0,1fr) 200px}
  .card .meta{grid-column:2;grid-row:2}
  .card .lado{grid-column:3;grid-row:1 / span 2}
}
@media (max-width:900px){
  .ultimo-pie{grid-template-columns:minmax(0,1fr)}
  .ultimo-pie{justify-items:start}
  .card{grid-template-columns:minmax(0,1fr);padding:18px 0 20px}
  .card .id b{display:inline;margin-right:8px}
  .pill.cat{flex-basis:auto}
}
@media (max-width:620px){
  .mirilla iframe{height:340px}
  .tlp-bar{font-size:10.5px;letter-spacing:.04em}
  table,tbody,tr,td{display:block}
  thead{display:none}
  tr{padding:16px 0;border-bottom:1px solid var(--line)}
  td{padding:3px 0;border:0}
}
@media (prefers-reduced-motion:no-preference){
  .ultimo h2,.ultimo-pie{animation:entra .7s cubic-bezier(.16,1,.3,1) both}
  .ultimo-pie{animation-delay:.12s}
  @keyframes entra{from{opacity:0;transform:translateY(26px)}}
}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before{transition:none !important}
}
"""


def pagina_portada(lista, ioc, indice, hoy, red_n=None):
    """Genera la portada de GitHub Pages.

    Se escribe aquí, y no a mano, por la misma razón que el índice del README:
    un listado mantenido a mano miente en cuanto se añade un informe. Reutiliza
    la paleta de `render/cti_theme.css` para que la portada no parezca ajena a
    los informes que indexa, y es autocontenida —sin CDN ni fuentes remotas—,
    igual que ellos.
    """
    import html as _h
    e = _h.escape
    publicables = [i for i in lista if i["publicable"]]
    reciente = max((i["actualizado"] for i in publicables), default="")

    tarjetas = []
    for inf in sorted(publicables, key=lambda x: x["id"], reverse=True):
        fm = inf["fm"]
        estado, dias = vigencia(fm, hoy)
        clase = {"vigente": "ok", "por caducar": "warn",
                 "caducado": "bad", "sin fecha": ""}[estado]
        if estado == "caducado":
            txt_vig = "caducado hace %d d" % abs(dias)
        elif dias is not None:
            txt_vig = "vigente · %d d" % dias
        else:
            txt_vig = "sin fecha"
        if inf["revisado"]:
            fecha_tarjeta = (
                '<span title="Emitido el %s; esta es la fecha de la versión %s">'
                '%s · <span class="rev">rev.</span></span>'
                % (e(inf["emitido"]), e(fm.get("version", "?")), e(inf["actualizado"]))
            )
        else:
            fecha_tarjeta = e(inf["actualizado"])
        # El blob de búsqueda se construye aquí y no en el navegador: así la
        # portada sigue siendo un fichero estático y el buscador no necesita
        # descargar ni indexar nada. Lleva el identificador, el actor con sus
        # alias, la categoría, la afirmación central, el TLP, la versión y el
        # estado de vigencia — es decir, todo lo que la tarjeta muestra.
        blob = _plegar(" · ".join(filter(None, [
            inf["id"], fm.get("actor", ""), fm.get("tipo", ""),
            SINONIMOS.get(fm.get("tipo", ""), ""),
            inf["afirmacion"], inf["bajada"],
            # `foco_regional` NO se indexa a propósito: 27 de los 32 informes
            # lo tienen con Chile, de modo que buscar «chile» devolvería casi
            # todo el catálogo y el término perdería su utilidad. Los países
            # que de verdad discriminan están en los dos subtítulos.
            inf["tlp"], "v" + str(fm.get("version", "")),
            estado, inf["actualizado"], inf["md"],
        ])))
        grupo, alias = _grupo_y_alias(fm.get("actor", inf["id"]))
        tarjetas.append(
            '<article class="card" data-b="%s">\n'
            '  <div class="id"><b>%s</b> %s</div>\n'
            '  <div><h3><a href="%s">%s</a></h3>%s</div>\n'
            '  <p class="meta">%s</p>\n'
            '  <div class="lado"><div class="pills"><span class="pill cat">%s</span>'
            '<span class="pill">v%s</span>'
            '<span class="pill">%s</span>'
            '<span class="pill %s">%s</span></div>\n'
            '  <div class="links"><a href="%s" aria-label="fuente .md de %s">fuente .md</a></div></div>\n'
            '</article>' % (
                e(blob),
                e(inf["id"]), fecha_tarjeta,
                e(inf["html"]), _marcado_ligero(grupo, e), _parrafo_alias(alias, e),
                _marcado_ligero(inf["afirmacion"] or fm.get("tipo", ""), e),
                e(fm.get("tipo", "")),
                e(fm.get("version", "?")), e(inf["tlp"] or "—"),
                clase, e(txt_vig),
                e(inf["md"]), e(inf["id"]),
            )
        )

    # La primera plana: el informe actualizado más recientemente; a igual fecha,
    # el de identificador más alto. Se deriva, como todo lo demás.
    ultimo = ""
    if publicables:
        u = max(publicables, key=lambda x: (x["actualizado"], x["id"]))
        grupo, alias = _grupo_y_alias(u["fm"].get("actor", u["id"]))
        ultimo = (
            '<section class="ultimo" aria-labelledby="ultimo">\n'
            '  <p class="ultimo-id"><strong>Última actualización</strong> · %s · %s</p>\n'
            '  <h2 id="ultimo"%s><a href="%s">%s</a></h2>%s\n'
            '  <div class="ultimo-pie"><div><p class="afirma">%s</p><p>%s</p></div>'
            '<a class="boton" href="%s">Leer el informe</a></div>\n'
            '</section>\n' % (
                e(u["actualizado"]), e(u["id"]),
                # un nombre largo a tamaño de primera plana no deja ver nada más
                ' class="largo"' if len(grupo) > 16 else "",
                e(u["html"]), _marcado_ligero(grupo, e), _parrafo_alias(alias, e),
                _marcado_ligero(u["afirmacion"], e),
                _marcado_ligero(u["bajada"], e), e(u["html"]),
            )
        )

    filas_ioc_tabla = []
    desc = {
        "ipv4": "Direcciones IPv4, una por línea, ya desenmascaradas",
        # Escrito a mano, este paréntesis afirmaba «hoy ningún informe declara
        # ninguna» mientras la columna de al lado contaba dos. Se deriva del dato.
        "ipv6": ("Direcciones IPv6, una por línea" if ioc["ipv6"]
                 else "Direcciones IPv6 (hoy ningún informe declara ninguna)"),
        "url": "Dominios y URL, una por línea",
        "hash": "Hashes de fichero, agrupados por algoritmo según su longitud",
    }
    for clase, fichero in FICHEROS_IOC.items():
        filas_ioc_tabla.append(
            "<tr><td><a href=\"%s\"><code>%s</code></a></td><td class=\"mono\">%d</td>"
            "<td>%s</td></tr>" % (fichero, fichero, len(ioc[clase]), e(desc[clase]))
        )
    filas_ioc_tabla.append(
        "<tr><td><a href=\"%s\"><code>%s</code></a></td><td class=\"mono\">%d</td>"
        "<td>Todos los tipos, con informe de origen, confianza, caducidad, "
        "acción permitida y contexto. <strong>Es el que hay que ingerir.</strong></td></tr>"
        % (FICHERO_INDICE, FICHERO_INDICE, len(indice))
    )

    # El mapa sólo se anuncia si existe: la portada no debe enlazar un fichero
    # que la construcción no ha generado.
    # La mirilla va arriba y el bloque completo sigue en la sección 02: es la
    # misma página, no una copia reducida que haya que mantener aparte.
    mirilla = ""
    if red_n:
        mirilla = (
            '\n<div class="mirilla">\n'
            '  <iframe src="%s?mini=1" loading="lazy" title="Mapa de actores y '
            'herramientas, vista reducida"></iframe>\n'
            '  <div class="pie"><span>%d nodos y %d relaciones extraídas de los '
            'informes. Se gira solo; arrastra para moverlo.</span>'
            '<a href="#relaciones">Ver el mapa completo ↓</a></div>\n'
            '</div>\n' % (RED_SALIDA, red_n[0], red_n[1])
        )

    bloque_red = ""
    if red_n:
        bloque_red = (
            '<h2 class="sec" id="relaciones">'
            'Mapa de actores y herramientas</h2>\n'
            '<p class="sub">Las relaciones entre los actores y las herramientas de esta cartera, '
            'en un grafo tridimensional navegable. Se gira con el ratón, se filtra por tipo y cada '
            'nodo abre su ficha con enlace al informe de origen. Se regenera en cada construcción '
            'desde <code>%s</code>.</p>\n'
            '<div class="grid">\n'
            '<article class="card">\n'
            '  <div class="id">%d nodos · %d relaciones</div>\n'
            '  <div><h3><a href="%s">Red de actores y herramientas</a></h3></div>\n'
            '  <p class="meta">Actores estatales, clústeres, suministradores, herramientas propias '
            'y públicas, servicios legítimos abusados y vulnerabilidades. Cada nodo va pintado por su '
            'posible país de origen, y la chapa de dos letras dice si esa atribución es oficial o '
            'una valoración de proveedor.</p>\n'
            '  <div class="lado"><div class="pills"><span class="pill">HTML autocontenido</span>'
            '<span class="pill">sin dependencias</span>'
            '<span class="pill ok">siempre al día</span></div>\n'
            '  <div class="links"><a href="%s">Abrir el mapa</a>'
            '<a href="%s">datos .json</a></div></div>\n'
            '</article>\n'
            '</div>\n\n'
        ) % (e(RED_DATOS), red_n[0], red_n[1], e(RED_SALIDA), e(RED_SALIDA), e(RED_DATOS))

    retro = sum(1 for f in indice
                if f["agregado"] and "retrohunt" in f["accion_permitida"].lower()
                and "bloqueo" not in f["accion_permitida"].lower())
    caducados = sum(1 for i in publicables if vigencia(i["fm"], hoy)[0] == "caducado")

    with open(os.path.join(RAIZ, FUENTE_TITULARES), "rb") as f:
        fuente = base64.b64encode(f.read()).decode("ascii")

    return """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>cti_daily — informes de ciberinteligencia</title>
<meta name="description" content="Informes de ciberinteligencia de producción propia, en Markdown y HTML autocontenido. Marcado TLP:CLEAR.">
<style>%(css)s</style>
</head>
<body>
<a class="saltar" href="#catalogo">Saltar al catálogo</a>
<div class="tlp-bar">TLP:CLEAR &nbsp;·&nbsp; DIFUSIÓN SIN RESTRICCIÓN, CONSERVANDO LA ATRIBUCIÓN DE LAS FUENTES</div>
<main class="wrap">

<header class="hero">
  <div class="eyebrow">Célula CTI · ciclo diario</div>
  <h1>Informes de ciberinteligencia</h1>
</header>
%(ultimo)s%(mirilla)s
<h2 class="sec" id="catalogo" tabindex="-1">Informes publicados</h2>
<p class="sub">%(n)d informes. El buscador filtra sobre el identificador, el actor y sus
alias, la categoría y la afirmación central de cada informe; el nombre del grupo abre el informe
renderizado, y la fuente en Markdown es el documento canónico y se versiona.</p>

<div class="search" id="bus" hidden>
  <label class="sr" for="q">Buscar en el catálogo</label>
  <div class="search-field">
    <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg>
    <input id="q" type="search" autocomplete="off" spellcheck="false"
           placeholder="Buscar por actor, alias, categoría, identificador o afirmación…">
    <button type="button" id="x" class="clr" hidden aria-label="Limpiar la búsqueda">×</button>
  </div>
  <div class="search-meta">
    <span id="cuenta" role="status"></span>
    <span class="tips">Atajos: <kbd>Ctrl</kbd> <kbd>K</kbd> para buscar · <kbd>Esc</kbd> para limpiar</span>
  </div>
  <div class="chips" id="chips"></div>
</div>

<div class="grid" id="rejilla">
%(tarjetas)s
</div>
<p class="empty" id="vacio" hidden>Ningún informe coincide con <strong id="eco"></strong>.
Se busca sobre el identificador, el actor y sus alias, la categoría y la afirmación central
de cada informe — no sobre el cuerpo del documento.</p>

%(bloque_red)s<h2 class="sec">Agregados de IOC</h2>
<p class="sub">Reconstruidos en cada construcción desde las tablas del Anexo A de cada
informe. Enlaces directos, utilizables con <code>curl</code> desde cualquier proceso de ingesta.</p>
<table>
<thead><tr><th>Fichero</th><th>Núm.</th><th>Qué contiene</th></tr></thead>
<tbody>
%(filas_ioc)s
</tbody>
</table>

<div class="note">
<strong>Antes de cargar un <code>.txt</code> en un bloqueo.</strong> Las listas planas pierden
la confianza, la caducidad y la acción permitida de cada indicador: %(retro)d de los que
contienen están marcados <em>solo retrohunt</em>, y hay indicadores marcados
<em>no bloquear — herramienta legítima</em>. Cargarlas sin filtrar provocará cortes de
servicio propios. Para eso está <code>ioc_index.csv</code> y su columna
<code>accion_permitida</code>, escrita por quien analizó cada indicador.
</div>

<h2 class="sec">Estado del ciclo</h2>
<div class="stats">
  <div class="stat"><div class="n">%(n)d</div><div class="l">informes publicados</div></div>
  <div class="stat"><div class="n">%(n_ioc)d</div><div class="l">indicadores con contexto</div></div>
  <div class="stat"><div class="n">%(caducados)d</div><div class="l">caducados, exigen revisión</div></div>
  <div class="stat"><div class="n">%(reciente)s</div><div class="l">última actualización</div></div>
</div>

<footer>
  Todo el material está marcado <code>TLP:CLEAR</code>; la mayoría conserva
  <code>PAP:AMBER</code>, que condiciona el uso activo de los indicadores.
  Fuente, plantilla y utillaje en
  <a href="https://github.com/cabezoide/cti_daily">github.com/cabezoide/cti_daily</a>.
  Esta portada y los agregados los regenera <code>tools/cti_build.py</code>;
  editarlos a mano no sirve de nada.
  <br><br>
  <strong>Fuentes de terceros.</strong> La victimología de extorsión procede de
  <a href="https://www.ransomware.live/">ransomware.live</a>, proyecto
  independiente de Julien Mousqueton que agrega lo que los grupos publican en
  sus sitios de filtración; su atribución es condición de uso y los datos se
  usan sólo con fines no comerciales. La telemetría de redes de bots procede de
  <a href="https://botnet.cl/">botnet.cl</a>. <strong>Ninguna de las dos
  garantiza exactitud</strong>: una entrada en un sitio de filtración es una
  <em>reclamación del atacante</em>, no un incidente confirmado, y así se trata
  en todos los informes.
</footer>

</main>

<script>
/* Buscador del catálogo. Filtra tarjetas ya presentes en el documento: no
   descarga nada, no indexa nada y funciona sin conexión. Si este script no se
   ejecuta, el bloque de búsqueda queda oculto y el catálogo se ve completo,
   que es el comportamiento correcto para una página estática. */
(function(){
  var bus=document.getElementById('bus'), q=document.getElementById('q'),
      x=document.getElementById('x'), rej=document.getElementById('rejilla'),
      cuenta=document.getElementById('cuenta'), vacio=document.getElementById('vacio'),
      eco=document.getElementById('eco'), chips=document.getElementById('chips');
  if(!bus||!q||!rej) return;
  var fichas=[].slice.call(rej.querySelectorAll('.card'));
  var total=fichas.length;
  bus.hidden=false;

  function plegar(s){
    return (s||'').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
  }
  /* Las categorías salen de las propias tarjetas: si mañana se añade una, el
     filtro la recoge sin tocar este script. */
  var cats=[];
  fichas.forEach(function(c){
    var p=c.querySelector('.pill.cat'); if(!p) return;
    var v=p.textContent.trim(); if(v && cats.indexOf(v)<0) cats.push(v);
  });
  cats.sort();
  var activa='';
  if(chips){
    cats.forEach(function(v){
      var b=document.createElement('button');
      b.type='button'; b.className='chip'; b.textContent=v; b.setAttribute('aria-pressed','false');
      b.addEventListener('click',function(){
        activa = (activa===v) ? '' : v;
        [].slice.call(chips.children).forEach(function(o){
          o.classList.toggle('on', o.textContent===activa);
          o.setAttribute('aria-pressed', o.textContent===activa);
        });
        filtrar();
      });
      chips.appendChild(b);
    });
  }

  function filtrar(){
    var t=plegar(q.value).trim();
    var terminos = t ? t.split(/\\s+/) : [];
    var cat=plegar(activa);
    var n=0;
    fichas.forEach(function(c){
      var b=c.getAttribute('data-b')||'';
      var ok = terminos.every(function(w){ return b.indexOf(w)>=0; })
               && (!cat || b.indexOf(cat)>=0);
      c.hidden=!ok; if(ok) n++;
    });
    if(x) x.hidden = !q.value;
    var filtrando = terminos.length || cat;
    cuenta.textContent = filtrando
      ? (n===1 ? '1 informe de ' + total : n + ' informes de ' + total)
      : total + ' informes';
    if(vacio){ vacio.hidden = n>0; if(eco) eco.textContent = q.value || activa; }
  }

  q.addEventListener('input', filtrar);
  if(x) x.addEventListener('click', function(){ q.value=''; q.focus(); filtrar(); });
  q.addEventListener('keydown', function(ev){
    if(ev.key==='Escape'){ q.value=''; filtrar(); }
  });
  document.addEventListener('keydown', function(ev){
    /* Con modificador: un atajo de una sola tecla que no se puede desactivar
       incumple WCAG 2.1.4 (choca con el dictado por voz). */
    if((ev.ctrlKey||ev.metaKey) && !ev.altKey && !ev.shiftKey && ev.key.toLowerCase()==='k'){
      ev.preventDefault(); q.focus(); q.select();
    }
  });
  /* Permite llegar con una búsqueda ya hecha: index.html?q=apt28 */
  var m=/[?&]q=([^&]*)/.exec(location.search);
  if(m){ try{ q.value=decodeURIComponent(m[1].replace(/\\+/g,' ')); }catch(_){} }
  filtrar();
})();
</script>

</body>
</html>
""" % {
        "css": CSS_PORTADA.strip().replace("__TITULARES__", fuente),
        "ultimo": ultimo,
        "n": len(publicables),
        "n_ioc": len(indice),
        "tarjetas": "\n".join(tarjetas),
        "filas_ioc": "\n".join(filas_ioc_tabla),
        "bloque_red": bloque_red,
        "mirilla": mirilla,
        "retro": retro,
        "caducados": caducados,
        "reciente": e(reciente or "—"),
    }


def construir_red(lista):
    """Genera el mapa de relaciones desde `red-actores.json` y la plantilla.

    Devuelve (html, avisos). El html es None si falta algún insumo: el mapa es
    opcional y su ausencia no debe romper la construcción del resto.

    Las dos comprobaciones que justifican que esto viva en el constructor:

    - **Referencias rotas.** Cada nodo declara en `r` el informe del que sale.
      Si apunta a un informe que no existe, el enlace de su ficha llevaría a
      ninguna parte y nadie lo notaría hasta pulsarlo.
    - **Informes ausentes del grafo.** Al publicar un informe nuevo, el mapa no
      lo incorpora solo —las relaciones son juicios del analista, no algo
      extraíble de la prosa—, así que lo que hace la construcción es avisar.
      Es deliberado que avise y no falle: un informe sin nodo es una tarea
      pendiente, no un error de integridad.
    """
    avisos = []
    ruta_datos = os.path.join(RAIZ, RED_DATOS)
    ruta_plant = os.path.join(RAIZ, RED_PLANTILLA)
    if not (os.path.exists(ruta_datos) and os.path.exists(ruta_plant)):
        return None, avisos

    with open(ruta_datos, encoding="utf-8") as fh:
        datos = json.load(fh)
    nodos = datos.get("nodos", [])
    aristas = datos.get("aristas", [])

    ids = {n["id"] for n in nodos}
    grados = set(datos.get("_evidencia", {})) - {"_"}
    for arista in aristas:
        a, b = arista[0], arista[1]
        if a not in ids or b not in ids:
            avisos.append("red: arista hacia un nodo inexistente: %s → %s" % (a, b))
        # El cuarto campo es el grado de evidencia, y es lo que decide el grosor
        # del trazo. Un grado que no esté declarado en `_evidencia` se dibujaría
        # con el valor por omisión y nadie lo notaría, así que se avisa.
        if len(arista) >= 4 and grados and arista[3] not in grados:
            avisos.append("red: grado de evidencia desconocido %r en %s → %s"
                          % (arista[3], a, b))
        if len(arista) < 4:
            avisos.append("red: arista sin grado de evidencia: %s → %s" % (a, b))

    publicables = {i["id"]: i for i in lista if i["publicable"]}
    archivos = {i["id"]: i["html"] for i in publicables.values()}

    citados = set()
    for n in nodos:
        ref = (n.get("r") or "").strip()
        if re.fullmatch(r"CTI-\d{4}-\d{3}", ref):
            citados.add(ref)
            if ref not in archivos:
                avisos.append("red: el nodo %r cita %s, que no existe o no es publicable"
                              % (n.get("l", n["id"]), ref))
    for ident in sorted(set(publicables) - citados):
        avisos.append("red: %s no aparece en ningún nodo de %s" % (ident, RED_DATOS))

    plantilla = open(ruta_plant, encoding="utf-8").read()
    html = (plantilla
            .replace("/*__DATOS__*/",
                     "const DATOS = " + json.dumps(
                         {"nodos": nodos, "aristas": aristas},
                         ensure_ascii=False, separators=(",", ":")) + ";")
            .replace("/*__ARCHIVOS__*/",
                     "const ARCHIVOS = " + json.dumps(
                         archivos, ensure_ascii=False, indent=2) + ";")
            # El `tipo` que cada informe declara en su frontmatter. Sirve para
            # el eje de agrupación POR FUNCIÓN del grafo: «Perfil de red de
            # bots» o «Perfil de operación de extorsión» ya son juicios
            # escritos por el analista, así que la función de un actor no hay
            # que inventarla ni etiquetarla a mano — se lee de su informe.
            .replace("/*__TIPOS__*/",
                     "const TIPOS_INFORME = " + json.dumps(
                         {i["id"]: {"t": i["fm"].get("tipo") or "",
                                    "a": i["fm"].get("actor") or ""}
                          for i in publicables.values()},
                         ensure_ascii=False, indent=1) + ";")
            .replace("__N_NODOS__", str(len(nodos)))
            .replace("__N_ARISTAS__", str(len(aristas))))
    return html, avisos


def bloque_indice(lista, ioc, procedencia, indice, hoy, red_n=None):
    publicables = [i for i in lista if i["publicable"]]
    total_ioc = sum(len(v) for v in ioc.values())
    caducados = [i for i in publicables if vigencia(i["fm"], hoy)[0] == "caducado"]
    reciente = max((i["actualizado"] for i in publicables), default="")
    por_caducar = [i for i in publicables if vigencia(i["fm"], hoy)[0] == "por caducar"]

    partes = [
        MARCA_INI,
        "",
        "### Informes",
        "",
        tabla_indice(lista, hoy),
        "",
        "### Agregados de indicadores",
        "",
        tabla_ioc(ioc, procedencia, indice),
        "",
        "### Estado del ciclo",
        "",
        "| Métrica | Valor |",
        "|---|---|",
        "| Informes publicados | %d |" % len(publicables),
        "| Indicadores en listas planas | %d |" % total_ioc,
        "| Indicadores en el índice con contexto | %d |" % len(indice),
        "| Caducados (exigen revisión) | %d%s |" % (
            len(caducados),
            " — " + ", ".join("`%s`" % i["id"] for i in caducados) if caducados else "",
        ),
        "| Por caducar en 14 días | %d%s |" % (
            len(por_caducar),
            " — " + ", ".join("`%s`" % i["id"] for i in por_caducar) if por_caducar else "",
        ),
        "| Última actualización | %s |" % (reciente or "—"),
    ]
    if red_n:
        partes += [
            "| Nodos del mapa de relaciones | %d, con %d relaciones — "
            "[`%s`](%s) |" % (red_n[0], red_n[1], RED_SALIDA, RED_SALIDA),
        ]
    partes += [
        "",
        MARCA_FIN,
    ]
    return "\n".join(partes)


# ─────────────────────────────────────────────────────────────────── escritura

def escribir_si_cambia(ruta, contenido, simular):
    anterior = None
    if os.path.exists(ruta):
        anterior = open(ruta, encoding="utf-8").read()
    if anterior == contenido:
        return False
    if not simular:
        with open(ruta, "w", encoding="utf-8") as fh:
            fh.write(contenido)
    return True


def main():
    ap = argparse.ArgumentParser(description="Construcción del repositorio cti_daily")
    ap.add_argument("--check", action="store_true",
                    help="no escribe nada; sale con 1 si algo cambiaría")
    ap.add_argument("--force", action="store_true",
                    help="regenera todos los HTML aunque el .md no sea más reciente")
    ap.add_argument("--json", action="store_true",
                    help="volca el estado de vigencia en JSON y termina")
    ap.add_argument("--sin-render", action="store_true",
                    help="no comprobar las páginas en un navegador al terminar")
    opt = ap.parse_args()

    hoy = _dt.date.today()
    lista = informes()
    if not lista:
        sys.exit("error: no encuentro ningún informe CTI-*.md en %s" % RAIZ)

    if opt.json:
        print(json.dumps({
            "fecha": hoy.isoformat(),
            "informes": [
                {
                    "id": i["id"],
                    "md": i["md"],
                    "actor": i["fm"].get("actor", ""),
                    "fecha": i["fm"].get("fecha", ""),
                    "actualizado": i["actualizado"],
                    "revisado": i["revisado"],
                    "caduca": i["fm"].get("caduca", ""),
                    "version": i["fm"].get("version", ""),
                    "tlp": i["tlp"],
                    "publicable": i["publicable"],
                    "estado": vigencia(i["fm"], hoy)[0],
                    "dias": vigencia(i["fm"], hoy)[1],
                }
                for i in lista
            ],
        }, ensure_ascii=False, indent=2))
        return 0

    cambios = []

    rehechos = renderizar(lista, forzar=opt.force, simular=opt.check)
    if rehechos:
        cambios.append("HTML regenerado: " + ", ".join(rehechos))

    ioc, procedencia, indice = construir_ioc(lista)
    for clase, fichero in FICHEROS_IOC.items():
        cuerpo = "".join(v + "\n" for v in ioc[clase])
        if escribir_si_cambia(os.path.join(RAIZ, fichero), cuerpo, opt.check):
            cambios.append("%s (%d indicadores)" % (fichero, len(ioc[clase])))

    buf = io.StringIO()
    escritor = csv.DictWriter(buf, fieldnames=COLUMNAS_INDICE,
                              lineterminator="\n", extrasaction="ignore")
    escritor.writeheader()
    for fila in indice:
        escritor.writerow(fila)
    if escribir_si_cambia(os.path.join(RAIZ, FICHERO_INDICE), buf.getvalue(), opt.check):
        cambios.append("%s (%d indicadores con contexto)" % (FICHERO_INDICE, len(indice)))

    red_html, red_avisos = construir_red(lista)
    red_n = None
    if red_html is not None:
        with open(os.path.join(RAIZ, RED_DATOS), encoding="utf-8") as fh:
            _d = json.load(fh)
        red_n = (len(_d.get("nodos", [])), len(_d.get("aristas", [])))
        if escribir_si_cambia(os.path.join(RAIZ, RED_SALIDA), red_html, opt.check):
            cambios.append("%s (%d nodos, %d relaciones)" % (RED_SALIDA, red_n[0], red_n[1]))
    for inf in lista:
        for aviso in inf["avisos_version"]:
            print("aviso: %s %s" % (inf["id"], aviso), file=sys.stderr)
    for aviso in red_avisos:
        print("aviso: " + aviso, file=sys.stderr)

    portada = pagina_portada(lista, ioc, indice, hoy, red_n)
    if escribir_si_cambia(os.path.join(RAIZ, PORTADA), portada, opt.check):
        cambios.append("%s (portada de GitHub Pages)" % PORTADA)

    ruta_readme = os.path.join(RAIZ, "README.md")
    if os.path.exists(ruta_readme):
        readme = open(ruta_readme, encoding="utf-8").read()
        nuevo = bloque_indice(lista, ioc, procedencia, indice, hoy, red_n)
        if MARCA_INI in readme and MARCA_FIN in readme:
            ini = readme.index(MARCA_INI)
            fin = readme.index(MARCA_FIN) + len(MARCA_FIN)
            readme2 = readme[:ini] + nuevo + readme[fin:]
            if escribir_si_cambia(ruta_readme, readme2, opt.check):
                cambios.append("README.md (índice)")
        else:
            print("aviso: no encuentro las marcas AUTO-ÍNDICE en README.md; "
                  "el índice no se ha tocado", file=sys.stderr)
    else:
        print("aviso: no hay README.md", file=sys.stderr)

    # informe de vigencia, siempre a stdout: es el insumo de la decisión diaria
    print("── estado de vigencia · %s ──" % hoy.isoformat())
    for i in lista:
        estado, dias = vigencia(i["fm"], hoy)
        marca = {"caducado": "✗", "por caducar": "!", "vigente": "·", "sin fecha": "?"}[estado]
        print("  %s %-14s %-11s %s" % (
            marca, i["id"], estado,
            ("hace %d d" % abs(dias)) if dias is not None and dias < 0
            else ("%d d" % dias) if dias is not None else ""))

    # ── cobertura MITRE ATT&CK, junto a la vigencia
    #
    # **Petición del usuario del 21-11-2026:** alinear toda la cartera a
    # ATT&CK y mantenerlo en el tiempo. Quien bloquea es `cti_gate.py` (G7);
    # esto sólo lo hace VISIBLE en la salida que se mira todos los días, que
    # es donde se nota que quince informes no declaran ni una técnica.
    try:
        import re as _re
        # Dos cosas distintas, y mezclarlas daba un recuento que no cuadraba
        # con el de la compuerta: un informe puede CITAR técnicas en el cuerpo
        # sin tener la TABLA que las hace extraíbles. Los informes 037 a 042
        # son ese caso. La tabla es lo que vale para detección.
        _rf = _re.compile(r"\|\s*[^|]+?\s*\|\s*(T\d{4}(?:\.\d{3})?)\s*\|")
        _rs = _re.compile(r"\bT\d{4}(?:\.\d{3})?\b")
        sin_nada, solo_cuerpo, con_tabla, tecnicas = [], [], 0, set()
        for i in lista:
            ids = set(_rf.findall(i["texto"]))
            if ids:
                con_tabla += 1
                tecnicas |= ids
            elif _rs.search(i["texto"]):
                solo_cuerpo.append(i["id"])
            else:
                sin_nada.append(i["id"])
        corto = lambda xs: ", ".join(x.replace("CTI-2026-", "") for x in xs)
        print()
        print("── alineamiento MITRE ATT&CK ──")
        print("  %d de %d informes con tabla de técnicas · %d técnicas distintas"
              % (con_tabla, len(lista), len(tecnicas)))
        if solo_cuerpo:
            print("  citan técnicas sin tabla (%d): %s"
                  % (len(solo_cuerpo), corto(solo_cuerpo)))
        if sin_nada:
            print("  sin ninguna técnica (%d): %s"
                  % (len(sin_nada), corto(sin_nada)))
        if solo_cuerpo or sin_nada:
            print("  → `python3 tools/cti_gate.py --todo` detalla el resto; "
                  "G7 bloquea al tocar cada informe")
    except Exception:
        pass

    if opt.check:
        if cambios:
            print("\n--check: hay %d artefacto(s) derivado(s) sin regenerar:" % len(cambios),
                  file=sys.stderr)
            for c in cambios:
                print("  - " + c, file=sys.stderr)
            print("\nEjecuta: python3 tools/cti_build.py", file=sys.stderr)
            return 1
        print("\n--check: todo al día.")
        return 0

    if cambios:
        print("\nactualizado:")
        for c in cambios:
            print("  ✓ " + c)
    else:
        print("\nsin cambios: todo estaba al día.")

    # ── comprobación de representación
    #
    # Construir una página válida no garantiza que se vea bien. El 21-11-2026
    # se escaparon dos fallos que ninguna compuerta podía ver sin abrir un
    # navegador: una etiqueta que se salía de su tarjeta y se montaba sobre la
    # vecina, y un filtro que marcaba las tarjetas como ocultas sin que
    # dejaran de verse. Los dos pasaron porque el HTML era correcto.
    #
    # Si no hay Playwright, se avisa y se sigue: un repositorio que no se
    # puede construir en una máquina sin navegador sería peor que el fallo
    # que esto previene.
    if not opt.sin_render:
        try:
            sys.path.insert(0, os.path.join(RAIZ, "tools"))
            import cti_render
        except Exception as ex:
            print("aviso: no se pudo cargar cti_render (%s)" % ex, file=sys.stderr)
            return 0
        if not cti_render.disponible():
            print("\naviso: Playwright no está instalado; las páginas NO se han "
                  "comprobado en un navegador.", file=sys.stderr)
            print("  pip install playwright && playwright install chromium",
                  file=sys.stderr)
            return 0
        print("\ncomprobando la representación en un navegador…")
        try:
            fallos = cti_render.ejecutar(anchos=(1400, 900, 380))
        except Exception as ex:
            print("aviso: la comprobación de representación no pudo completarse "
                  "(%s); no bloquea." % ex, file=sys.stderr)
            return 0
        if fallos:
            cti_render.informar(fallos)
            print("\nLos artefactos se han escrito, pero las páginas NO se ven "
                  "bien. Para saltarse esto: python3 tools/cti_build.py "
                  "--sin-render", file=sys.stderr)
            return 1
        print("  ✓ las páginas se ven bien")
    return 0


if __name__ == "__main__":
    sys.exit(main())
