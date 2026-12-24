#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cti_gate — compuerta obligatoria de la cartera de informes.

QUÉ PROBLEMA RESUELVE
=====================

`cti_build.py` construye. Esta compuerta **impide publicar**. Son cosas
distintas y conviene que vivan en ficheros distintos: un constructor que
además juzga acaba cediendo, porque quien lo ejecuta quiere que termine.

Las tres compuertas salen de fallos que esta cartera **ya cometió**, no de
una lista de buenas prácticas:

**G1 · CONSISTENCIA.** `CTI-2026-058` v1.0 afirmó «la última entrada es del
7 de noviembre» y «lleva doce días sin publicar» con fecha de cierre el 19:
del 7 al 19 hay doce días, así que la aritmética cerraba. Pero el dato de
partida era falso y **nada en el texto podía detectarlo**. Lo que sí se puede
detectar por máquina es la familia de fallos vecina: una versión que no
aparece en su propio control de cambios, una referencia a una sección que no
existe, un `KJ-n` citado y nunca definido, una fecha futura, una cifra que el
propio informe se contradice.

**G2 · VERACIDAD.** Un informe caducado miente por omisión, y uno que
declara un disparador cumplido sin mover el juicio miente por acción. Esta
compuerta no verifica el mundo —no puede—: verifica que **lo que el informe
dice de sí mismo** sea cierto.

**G3 · ATRIBUCIÓN DE FUENTES.** El fallo más caro de esta cartera es
presentar como hecho lo que es afirmación de un tercero, y elevar la
confianza de una fuente al citarla. La compuerta exige que toda afirmación
marcada como juicio lleve probabilidad **y** confianza del léxico ICD 203, y
que los indicadores lleven acción permitida.

**G4 · HIGIENE DE INDICADORES.** Las cinco reglas R1–R5 ya escritas: una
víctima no es un indicador, un bloque con máscara no es una dirección, una
herramienta legítima no entra en un agregado plano.

**G9 · TAXONOMÍA CERRADA.** El campo `tipo` llegó a tener 22 valores para 60
informes porque cada uno le pegaba su aportación metodológica. Una píldora por
informe no clasifica nada, y el grafo pinta la función de cada nodo buscando
cadenas literales en ese campo. Ocho valores, y la cabecera de control no
puede decir otro.

**G10 · EL INFORME HABLA DEL ACTOR.** *«No me importa mucho cómo llegamos al
informe, sino el actor»* — el usuario, 03-12-2026. Catorce títulos y cuarenta
y siete enunciados de juicio clave predicaban sobre el método propio. La
procedencia sigue siendo obligatoria (`G3`); lo que cambia es el predicado:
el juicio afirma algo del adversario, y la limitación del método viaja en su
`*Base:*` o su `*Consecuencia:*`.

CÓMO SE USA
===========

    python3 tools/cti_gate.py                 # toda la cartera
    python3 tools/cti_gate.py CTI-2026-058*   # sólo unos informes
    python3 tools/cti_gate.py --avisos        # los avisos no bloquean
    python3 tools/cti_gate.py --json          # para encadenar

**Código de salida 1 si alguna compuerta BLOQUEA.** Eso es el punto: está
enganchada en `.githooks/pre-commit` antes de construir, y un commit con un
bloqueo no sale. Para saltarla hace falta decirlo en voz alta:

    CTI_GATE_OMITIR=1 git commit …

y el hook lo escribe en la salida, porque una omisión silenciosa de una
compuerta no es una compuerta.
"""

import argparse
import datetime as _dt
import ipaddress
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tools"))

import cti_build as B                                            # noqa: E402


# ───────────────────────────────────────────────────────── léxico y constantes

# ICD 203. Si una probabilidad no está aquí, no es del léxico y no vale.
PROBABILIDAD = [
    "casi con certeza", "casi con certeza no",
    "muy probable", "muy improbable",
    "probable", "improbable",
    "posible",
    # La cartera usa «posibilidad real» para el tramo 45–55 % —así lo declara el
    # `Anexo C` de los informes— y omitirla señalaba como «juicio sin
    # probabilidad» a juicios que la llevaban, entre ellos `KJ-5` de
    # `CTI-2026-026` y `KJ-7` de `CTI-2026-035`.
    "posibilidad real", "aproximadamente igual de probable",
    "igual de probable",
]
CONFIANZA = ["alta", "moderada", "baja"]

# R4: tipos que NUNCA deben acabar en un agregado plano de bloqueo.
TIPOS_NO_BLOQUEABLES = {"herramienta", "artefacto", "asn", "cartera",
                        "pattern", "patron", "filename", "tecnica", "cve"}

# R1 · marcas de que el valor es un OBJETIVO y no infraestructura del adversario.
#
# La primera versión de esta lista incluía «víctima» y «atacad», y daba falsos
# positivos inmediatos: `CTI-2026-015` tiene una dirección *del atacante* cuyo
# contexto dice «campaña contra víctima chilena», y `CTI-2026-045` una de mando
# y control descrita en una tabla donde esas palabras aparecen. La palabra
# «víctima» en el contexto no dice de quién es la dirección. Sólo valen las
# marcas que lo dicen del valor mismo.
MARCAS_VICTIMA = ("nunca bloqueo", "prefijo atacado", "red atacada",
                  "objetivo del ataque", "prefijo objetivo", "red objetivo",
                  "asn atacado", "organización atacada")

# …y estas lo contradicen: si están, el valor es del adversario.
MARCAS_ADVERSARIO = ("mando y control", "command and control", "c2",
                     "del atacante", "del adversario", "infraestructura del actor",
                     "panel", "exfiltración", "descarga")

# El grupo numérico NO debe terminar en punto: `[\d.]+` es codicioso y capturaba
# «E-1.» del encabezado «## E-1. Cifras», que nunca coincide con la referencia
# `E-1` del cuerpo. Producía un aviso C5 por cada sección correctamente citada.
RE_SECCION = re.compile(r"^#{2,3}\s+(?:`?([A-Z]{1,2}-\d+(?:\.\d+)*|\d+)`?\.?|Anexo\s+([A-Z]))",
                        re.M)
RE_REF_SECCION = re.compile(r"`((?:KJ|E|O|X|G|H|I|A)-[\dA-Za-z.]+)`")
# El marcado real de la cartera varía: `**KJ-8.**` y `**KJ-8 (nuevo en v1.2).**`
# son ambos definiciones. Una regex estricta daba KJ-8..KJ-11 de `CTI-2026-017`
# por indefinidos cuando sí lo estaban, que es la clase de falso positivo que
# hace que una compuerta se omita siempre.
RE_DEF_KJ = re.compile(r"^\*\*(KJ-\d+)\b[^*]*\*\*", re.M)
RE_FILA_VERSION = re.compile(r"^\|\s*\*{0,2}([\d.]+)\*{0,2}\s*\|\s*\*{0,2}(\d{4}-\d{2}-\d{2})",
                             re.M)
RE_FECHA = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
RE_MASCARA = re.compile(r"/\d{1,3}$")


class Hallazgo:
    __slots__ = ("informe", "compuerta", "regla", "bloquea", "mensaje", "donde")

    def __init__(self, informe, compuerta, regla, bloquea, mensaje, donde=""):
        self.informe = informe
        self.compuerta = compuerta
        self.regla = regla
        self.bloquea = bloquea
        self.mensaje = mensaje
        self.donde = donde

    def a_dict(self):
        return {"informe": self.informe, "compuerta": self.compuerta,
                "regla": self.regla, "bloquea": self.bloquea,
                "mensaje": self.mensaje, "donde": self.donde}


# ─────────────────────────────────────────────────────── G1 · CONSISTENCIA

def g1_consistencia(inf, hoy):
    """Lo que el informe dice de su propia estructura tiene que cuadrar."""
    H = []
    t, fm, ident = inf["texto"], inf["fm"], inf["id"]
    ap = lambda r, b, m, d="": H.append(Hallazgo(ident, "consistencia", r, b, m, d))

    # ── C1 · la versión del frontmatter existe en el control de cambios
    version = fm.get("version", "")
    versiones = {m.group(1) for m in RE_FILA_VERSION.finditer(t)}
    if version and versiones and version not in versiones:
        ap("C1", True,
           "`version: %s` no aparece en el control de cambios, que lista %s. "
           "Una versión sin fila es una versión sin explicación."
           % (version, ", ".join(sorted(versiones))))

    # ── C2 · la fila más reciente del control de cambios no puede ser futura
    for v, f in RE_FILA_VERSION.findall(t):
        try:
            if _dt.date.fromisoformat(f) > hoy:
                ap("C2", True, "el control de cambios fecha la versión %s el %s, "
                               "que es futuro." % (v, f))
        except ValueError:
            ap("C2", False, "fecha ilegible en el control de cambios: %r" % f)

    # ── C3 · todo KJ-n citado está definido
    definidos = {m.group(1) for m in RE_DEF_KJ.finditer(t)}
    citados = {r for r in RE_REF_SECCION.findall(t) if r.startswith("KJ-")}
    huerfanos = citados - definidos
    if huerfanos:
        ap("C3", True, "cita juicios que no define: %s. "
                       "Una referencia a un juicio inexistente es una afirmación sin dueño."
           % ", ".join(sorted(huerfanos, key=lambda z: int(z.split("-")[1]))))

    # ── C4 · los KJ están numerados sin huecos
    if definidos:
        nums = sorted(int(k.split("-")[1]) for k in definidos)
        faltan = [n for n in range(1, nums[-1] + 1) if n not in nums]
        if faltan:
            ap("C4", False, "la numeración de juicios tiene huecos: falta %s."
               % ", ".join("KJ-%d" % n for n in faltan))

    # ── C5 · las secciones citadas existen
    presentes = set()
    for m in RE_SECCION.finditer(t):
        if m.group(1):
            presentes.add(m.group(1))
        if m.group(2):
            presentes.add("Anexo " + m.group(2))
    refs = {r for r in RE_REF_SECCION.findall(t) if not r.startswith("KJ-")}
    # G-n, H-n, I-n son listas internas (brechas, hipótesis, disparadores): no
    # son encabezados, así que sólo se comprueban los prefijos estructurales.
    faltantes = {r for r in refs
                 if r.split("-")[0] in ("E", "O", "X") and r not in presentes}
    if faltantes:
        ap("C5", False, "cita secciones que no son encabezados de este informe: %s. "
                        "Puede ser referencia a otro informe sin indicarlo."
           % ", ".join(sorted(faltantes)))

    # ── C6 · fechas futuras en el cuerpo, salvo las declaradas como futuras
    for f in set(RE_FECHA.findall(t)):
        try:
            d = _dt.date.fromisoformat(f)
        except ValueError:
            continue
        if d <= hoy:
            continue
        ctx = "\n".join(l for l in t.split("\n") if f in l).lower()
        if any(p in ctx for p in ("caduca", "reevaluar", "reevaluación", "decisión",
                                  "fecha de decisión", "hasta", "vence", "plazo",
                                  "i-1", "revisar")):
            continue
        ap("C6", False, "la fecha %s es futura y su contexto no la declara como "
                        "plazo ni como reevaluación." % f)

    # ── C9 · el control de cambios va de lo más reciente a lo más antiguo
    #    La convención de la casa dice «la primera fila de la tabla». En
    #    `CTI-2026-053` quedaron 1.0, 1.2, 1.1: quien lo lea de arriba abajo
    #    cree que la última palabra es la 1.1.
    filas = RE_FILA_VERSION.findall(t)
    if len(filas) > 1:
        def clave(v):
            try:
                return [int(x) for x in v[0].split(".")]
            except ValueError:
                return [0]
        ordenadas = sorted(filas, key=clave, reverse=True)
        if [f[0] for f in filas] != [f[0] for f in ordenadas]:
            ap("C9", False, "el control de cambios no está en orden descendente "
                            "(%s). La convención pone la versión más reciente "
                            "primero." % " · ".join(f[0] for f in filas))

    # ── C7 · frontmatter completo
    for clave in ("id", "version", "tlp", "fecha", "caduca", "actor", "distribucion"):
        if not fm.get(clave):
            ap("C7", True, "el frontmatter no declara `%s`." % clave)

    # ── C8 · el identificador del frontmatter coincide con el nombre del fichero
    esperado = inf["md"][:12]
    if fm.get("id") and fm["id"] != esperado:
        ap("C8", True, "`id: %s` no coincide con el nombre del fichero (%s)."
           % (fm["id"], esperado))

    return H


# ───────────────────────────────────────────────────────── G2 · VERACIDAD

def g2_veracidad(inf, hoy):
    """El informe no puede mentir sobre su propio estado."""
    H = []
    t, fm, ident = inf["texto"], inf["fm"], inf["id"]
    ap = lambda r, b, m, d="": H.append(Hallazgo(ident, "veracidad", r, b, m, d))

    # ── V1 · caducado
    estado, dias = B.vigencia(fm, hoy)
    if estado == "caducado":
        ap("V1", True, "CADUCADO hace %d días (`caduca: %s`). Un informe caducado "
                       "miente por omisión: o se revalida y se extiende, o se "
                       "declara histórico." % (abs(dias), fm.get("caduca")))
    elif estado == "sin fecha":
        ap("V1", True, "no declara fecha de caducidad legible.")
    elif estado == "por caducar":
        ap("V1", False, "caduca en %d días." % dias)

    # ── V2 · `caduca` no puede ser anterior a `fecha`
    try:
        if _dt.date.fromisoformat(fm.get("caduca", "")) <= \
           _dt.date.fromisoformat(fm.get("fecha", "")):
            ap("V2", True, "`caduca` (%s) no es posterior a `fecha` (%s)."
               % (fm.get("caduca"), fm.get("fecha")))
    except ValueError:
        pass

    # ── V3 · un disparador marcado CUMPLIDO exige que el control de cambios lo diga
    cumplidos = re.findall(r"\*\*CUMPLIDO[^*]*\*\*", t)
    if cumplidos:
        # Exigir la palabra «cumplido» en el control de cambios era demasiado
        # literal: `CTI-2026-053` registró el movimiento en dos versiones
        # nuevas sin usar esa palabra, y eso no es un disparador decorativo.
        # Lo que delata al decorativo es que NADA se movió: un solo asiento.
        filas_cc = RE_FILA_VERSION.findall(t)
        inicial = fm.get("version", "1.0") in ("1.0", "1")
        if len(filas_cc) < 2 and not inicial:
            ap("V3", True, "declara %d disparador(es) CUMPLIDO y su control de "
                           "cambios tiene un solo asiento: nada se movió. Un "
                           "disparador que se cumple y no mueve nada es un "
                           "disparador decorativo." % len(cumplidos))
        elif len(filas_cc) < 2 and inicial:
            # Una emisión inicial puede nacer con sus propios disparadores ya
            # comprobados —`CTI-2026-062` cumplió el suyo durante la redacción—
            # y entonces no hay versión anterior cuyo juicio mover. Bloquearlo
            # exigiría inventar un asiento 0.9 para satisfacer a la compuerta.
            ap("V3", False, "declara disparador(es) CUMPLIDO en la emisión inicial. "
                            "Correcto si se comprobaron al redactar; revisar que el "
                            "asiento 1.0 lo mencione.")
        elif not re.search(r"cumplid|CUMPLID", t[t.find("Control de cambios"):]):
            ap("V3", False, "declara disparador(es) CUMPLIDO; el control de cambios "
                            "registra movimiento pero no los nombra.")

    # ── V4 · la versión > 1.0 obliga a más de una fila de control de cambios
    filas = RE_FILA_VERSION.findall(t)
    if fm.get("version", "1.0") not in ("1.0", "1") and len(filas) < 2:
        ap("V4", True, "declara versión %s con %d fila(s) de control de cambios."
           % (fm.get("version"), len(filas)))

    # ── V5 · si el informe dice que extiende la caducidad, tiene que justificarlo
    if re.search(r"caduca.{0,40}extend|extend.{0,40}caduca", t, re.I):
        if not re.search(r"revalid", t, re.I):
            ap("V5", False, "menciona extender la caducidad sin usar la palabra "
                            "«revalidar». Añadir victimología no es revalidar.")

    return H


# ──────────────────────────────────────────────── G3 · ATRIBUCIÓN DE FUENTES

def _bloques_kj(t):
    """Los bloques de juicio, **acotados**.

    Partir sólo por el inicio del siguiente `KJ` dejaba que el último juicio se
    comiera el resto del documento —anexos incluidos—, y entonces A4 saltaba
    en el juicio de número más alto de casi todos los informes porque en algún
    anexo aparecían «no corroborado» y «confianza: alta» sin relación entre sí.
    Un bloque termina donde empieza el siguiente juicio, o en el primer
    encabezado o separador posterior.
    """
    salida = []
    for m in RE_DEF_KJ.finditer(t):
        resto = t[m.start():]
        fin = len(resto)
        sig = RE_DEF_KJ.search(resto, m.end() - m.start())
        if sig:
            fin = min(fin, sig.start())
        corte = re.search(r"\n(?:---|\s*##\s)", resto)
        if corte:
            fin = min(fin, corte.start())
        salida.append((m.group(1), resto[:fin]))
    return salida


# Un KJ que declara ser HECHO y no estimación queda fuera de la exigencia de
# probabilidad de `A1`. Las formas que la cartera usa de verdad, no inventadas:
# «es un hecho confirmado por análisis de binario, no una estimación», «esto es
# hecho medido, no estimación», «confirmado por análisis de binario».
RE_HECHO_MEDIDO = re.compile(
    r"(?:es|esto es|son)\s+(?:un\s+)?\*{0,2}hechos?\b[^.]{0,80}"
    r"(?:no\s+(?:es\s+)?(?:una\s+)?estimaci|confirmad|medid)"
    r"|\bhecho\s+medido\b"
    r"|\bconfirmado\s+por\s+an[áa]lisis\s+de\s+binario\b"
    r"|\bdato\s+publicado\b.{0,60}\bno\s+lo\s+verificamos\b")


def g3_atribucion(inf):
    """Quién dice cada cosa, y con cuánta confianza puede decirla."""
    H = []
    t, ident = inf["texto"], inf["id"]
    ap = lambda r, b, m, d="": H.append(Hallazgo(ident, "atribución", r, b, m, d))

    # ── A1 · todo KJ lleva probabilidad y confianza del léxico
    #
    #    **Con una excepción que la primera versión no hacía, y que producía
    #    falsos positivos que bloqueaban commits.** ICD 203 pide expresar la
    #    probabilidad de los JUICIOS ANALÍTICOS; un hecho observado no lleva
    #    probabilidad, y exigírsela obliga a escribir «casi con certeza» sobre
    #    algo que no se estimó sino que se midió. Cuatro juicios de la cartera
    #    lo decían con todas las letras —`CTI-2026-016` `KJ-3`: *«Esto es un
    #    hecho confirmado por análisis de binario, no una estimación»*;
    #    `CTI-2026-018` `KJ-2`: *«Esto es hecho medido, no estimación»*— y la
    #    regla los marcaba igual.
    #
    #    La excepción **no es una puerta trasera**: exige las dos cosas a la
    #    vez. Que el párrafo declare explícitamente que es hecho medido o
    #    confirmado, Y que declare confianza, que se sigue comprobando abajo.
    #    Decir «es un hecho» sin más no basta para saltarse el léxico.
    bloques = _bloques_kj(t)
    for kj, bl in bloques:
        bajo = bl.lower()
        es_hecho = RE_HECHO_MEDIDO.search(bajo)
        if not any(p in bajo for p in PROBABILIDAD) and not es_hecho:
            ap("A1", True, "%s no usa ninguna probabilidad del léxico ICD 203 "
                           "ni se declara hecho medido. Un juicio sin "
                           "probabilidad no es un juicio: es una opinión."
               % kj, kj)
        if "confianza" not in bajo:
            ap("A1", True, "%s no declara confianza." % kj, kj)
        elif not any(re.search(r"confianza[:\s\*]*(?:[a-zñáéíóú ]*\b)?" + c, bajo)
                     for c in CONFIANZA):
            ap("A1", False, "%s declara confianza con un término fuera de "
                            "{alta, moderada, baja}." % kj, kj)

    # ── A2 · el informe tiene que declarar sus fuentes
    if not re.search(r"Anexo B|Fuentes y valoración|## .*Fuentes", t):
        ap("A2", True, "no tiene anexo de fuentes. Sin él no se puede saber de "
                       "quién es cada afirmación.")

    # ── A3 · afirmación de tercero presentada sin marcar
    #    Busca el patrón peligroso: una cifra rotunda en un juicio cuya única
    #    base es un proveedor, sin que el juicio lo diga.
    for kj, bl in bloques:
        bajo = bl.lower()
        tiene_base = re.search(r"\*base:\*|\*base\*|base:|medición propia|"
                               r"declarad|según|afirma|perfil del proveedor|"
                               r"la ficha|el aviso|corrobora|observ|midió|medim", bajo)
        if not tiene_base:
            ap("A3", False, "%s no declara su base. Todo juicio debería decir de "
                            "dónde sale, aunque sea medición propia." % kj, kj)

    # ── A4 · no elevar la confianza por encima de la fuente
    #    Un juicio con confianza alta cuya base es una sola ficha de proveedor y
    #    que además dice «no corroborado» es una contradicción.
    for kj, bl in bloques:
        bajo = bl.lower()
        if re.search(r"no (?:está |se )?corrobor|sin corrobor|no verificad", bajo) \
           and re.search(r"confianza[:\s\*]*alta(?![a-z])", bajo) \
           and "alta para el dato" not in bajo \
           and "alta como" not in bajo \
           and "alta para la observación" not in bajo:
            # Aviso y no bloqueo, deliberadamente. En `CTI-2026-050` `KJ-2`
            # la confianza alta es sobre medición propia y «no verificadas»
            # califica a las reclamaciones *del adversario*: dos cosas que
            # coinciden en el párrafo sin relación lógica. Distinguirlo exige
            # leer la frase, no casarla con una expresión regular, y una
            # compuerta sólo debe bloquear lo que determina con certeza.
            ap("A4", False, "%s declara confianza alta y en el mismo juicio "
                            "aparece que algo no está corroborado. Revisar que la "
                            "confianza no se apoye en lo no corroborado: si la "
                            "fuente no corrobora, hay que decir alta *en qué*."
               % kj, kj)

    return H


# ─────────────────────────────────────────────── G4 · HIGIENE DE INDICADORES

def g4_higiene(inf):
    """R1–R5. Un indicador mal formado es peor que su ausencia."""
    H = []
    ident = inf["id"]
    ap = lambda r, b, m, d="": H.append(Hallazgo(ident, "higiene", r, b, m, d))

    try:
        filas = B.filas_ioc(inf)
    except Exception as ex:                                  # pragma: no cover
        ap("R0", False, "no se pudieron extraer las filas de indicadores: %s" % ex)
        return H

    for fila in filas:
        tipo = (fila.get("tipo") or "").strip().lower()
        valor = (fila.get("valor") or "").strip()
        ctx = " ".join(str(fila.get(k, "")) for k in fila).lower()
        corto = valor[:60]

        # ── R5 · un bloque con máscara no es una dirección
        if tipo.startswith("ipv4") and RE_MASCARA.search(valor):
            ap("R5", True, "`%s` va con tipo `%s` pero lleva máscara: el agregado "
                           "plano espera direcciones individuales. Debe ser "
                           "`artefacto`." % (corto, tipo), corto)

        # ── R1 · una víctima no es un indicador
        if tipo.startswith("ipv4") and any(k in ctx for k in MARCAS_VICTIMA) \
           and not any(k in ctx for k in MARCAS_ADVERSARIO):
            ap("R1", True, "`%s` va con tipo `%s` y su contexto lo describe como "
                           "objetivo o lleva «NUNCA bloqueo». Una ingesta ingenua "
                           "bloquearía al atacado, y el fallo sería silencioso."
               % (corto, tipo), corto)

        # ── R1b · un ASN no es una dirección
        #    El agregado plano lo descarta al validar, así que el fallo no llega
        #    a `ioc_ipv4.txt`; pero la fila queda mal tipada y el consumidor que
        #    lea la tabla —no el agregado— recibe un ASN donde espera una IP.
        if valor.upper().startswith("AS") and valor[2:3].isdigit() \
           and tipo.startswith("ipv4"):
            ap("R1b", True, "`%s` lleva tipo `ipv4` y es un **ASN**. Debe ser "
                            "`asn`, o `artefacto` si va con «NUNCA bloqueo»."
               % corto, corto)

        # ── R4 · una herramienta legítima no va a un agregado plano
        destino = B.clasificar(fila)
        if destino and tipo in TIPOS_NO_BLOQUEABLES:
            ap("R4", True, "`%s` tiene tipo `%s` y aun así cae en el agregado "
                           "`ioc_%s.txt`. Bloquearlo rompe la organización, no al "
                           "adversario." % (corto, tipo, destino), corto)

        # ── R7 · la acción permitida y el tipo no pueden contradecirse
        #
        #    El fallo que motivó esta regla se cometió al redactar `CTI-2026-062`:
        #    tres filas decían «NO bloquear» en la columna de acción permitida y
        #    llevaban tipo `domain`, que las enviaba al agregado plano —una lista
        #    de bloqueo— de todos modos. La tabla se contradecía a sí misma y sólo
        #    se detectó con un `grep` posterior a la construcción. Ahora lo
        #    detecta la compuerta, que es donde debía estar.
        accion = " ".join(str(v) for k, v in fila.items()
                          if "acci" in str(k).lower()).lower()
        # «no bloqueo PRIORITARIO» no es «no bloquear»: autoriza el bloqueo y
        # sólo le quita precedencia. `CTI-2026-037` lo usa para el hash de un
        # exploit probablemente no funcional, que es un indicador legítimo.
        accion_n = re.sub(r"no bloqueo\s+(?:prioritario|urgente|inmediato|"
                          r"preferente|automático)", "", accion)
        niega = any(k in accion_n for k in (
            "nunca bloqueo", "no bloqueo", "no bloquear", "nunca se bloquea",
            "no implementar", "no como contramedida", "jamás bloqueo"))
        # Una negación puede referirse a un objeto DISTINTO del indicador:
        # `CTI-2026-043` dice «No bloquear MeshCentral como producto» en filas
        # cuyo valor es el MD5 de una muestra concreta, y un hash no bloquea un
        # producto. Esa clase de fila baja a aviso: decidirlo exige leer qué se
        # niega, y la compuerta sólo bloquea lo que determina con certeza.
        # Y si la acción AUTORIZA expresamente el bloqueo de algo —`CTI-2026-035`
        # dice «Bloqueo SÓLO de la URL completa. NO bloquear el dominio base»—
        # la fila no se contradice: autoriza lo que publica y niega otra cosa.
        autoriza = re.search(r"bloque(?:o|ar)\s+(?:s[oó]lo|[uú]nicamente|exclusivamente|"
                             r"de la url|con revisi[oó]n|por el feed)", accion_n) is not None
        objeto_distinto = autoriza or re.search(
            r"no bloquear\s+(?!este|esta|el indicador|la direcci|el valor|el hash)"
            r"[\w.\-]{3,}", accion_n) is not None
        if destino and niega and objeto_distinto:
            ap("R7", False, "`%s` dice «no bloquear» nombrando algo que puede no "
                            "ser el indicador mismo, y su tipo `%s` lo envía a "
                            "`ioc_%s.txt`. **Revisar a mano** si lo que no debe "
                            "bloquearse es este valor o un producto."
               % (corto, tipo, destino), corto)
        elif destino and niega:
            ap("R7", True, "`%s` declara en su acción permitida que NO debe "
                           "bloquearse, y su tipo `%s` la envía al agregado "
                           "`ioc_%s.txt`, que es una lista de bloqueo. **La fila "
                           "se contradice a sí misma.** Usar `artefacto`."
               % (corto, tipo, destino), corto)

        # ── R8 · el contexto declara el valor legítimo y el tipo lo ingiere
        #
        #    `R7` depende de que el analista haya escrito «no bloquear» en la
        #    acción. Si escribió «solo detección», la contradicción existe
        #    igual y la regla no la ve: así es como el hash de `PsExec` llegó a
        #    `ioc_hash.txt` desde `CTI-2026-024` mientras el MISMO hash estaba
        #    bien tipado en `CTI-2026-014`.
        #
        #    Esta regla mira el CONTEXTO, no la acción. Y excluye dos casos que
        #    dicen «legítimo» para negar que lo sea —un dominio que suplanta a
        #    un fabricante, un sitio legítimo comprometido—, porque ésos sí son
        #    infraestructura de ataque.
        declara_legitimo = re.search(
            r"herramienta leg[ií]tima|software leg[ií]tim|binario leg[ií]tim|"
            r"int[eé]rprete leg[ií]tim|servicios? leg[ií]tim(?:o|os)s? de terc|"
            r"no es un indicador|firma es v[aá]lida|firmado por su fabricante",
            ctx) is not None
        niega_legitimidad = re.search(
            r"comprometid|suplanta|es del adversario|tapadera|no un dominio",
            ctx) is not None
        if destino and declara_legitimo and not niega_legitimidad:
            ap("R8", True, "`%s` lleva tipo `%s`, que lo envía al agregado "
                           "`ioc_%s.txt`, y su propio contexto lo declara "
                           "**legítimo**. Bloquearlo rompe la organización, no "
                           "al adversario: usar `herramienta` o `servicio`."
               % (corto, tipo, destino), corto)

        # ── R2 · ni datos personales ni nombres de víctima sin confirmar
        if re.search(r"\b(?:rut|r\.u\.t|cuit|cpf|dni|nif)\b[:\s]*[\d.\-]{6,}", ctx):
            ap("R2", True, "una fila parece contener un identificador fiscal de "
                           "persona física. No se reproducen ni censurados.", corto)

        # ── toda fila de indicador necesita acción permitida
        if not (fila.get("accion") or fila.get("accion_permitida") or
                fila.get("acción permitida") or
                any("acci" in str(k).lower() for k in fila)):
            ap("R6", False, "`%s` no declara acción permitida." % corto, corto)

    # ── R3 · toda cifra de ventana corta lleva su base de conteo
    if re.search(r"\b(?:últim|ultim)[oa]s?\s+(?:\d+\s+)?(?:días|dias|semanas|horas)\b",
                 inf["texto"], re.I):
        if not re.search(r"base de conteo|fecha de publicación|fecha de ataque|"
                         r"por publicación|declarad[ao]", inf["texto"], re.I):
            ap("R3", False, "usa una cifra de ventana corta sin declarar la base de "
                            "conteo. Publicación y ataque declarado divergen hasta "
                            "×8,3.")

    return H


# ──────────────────────────────────────────────── G6 · EL GRAFO DE ACTORES
#
# **Regla del usuario, corregida por él TRES veces. No volver a equivocarse.**
#
#   «arregla el grafico 3d es exclusivamente de herramientas y actores pero
#    aparecen frases del informe ddos»            — 19-11-2026
#   «en el grafo 3d anota que no deben ir textos largos solo herramientas»
#                                                  — 19-11-2026
#   «no debe incluir frases como "el isp regional como objetivo" recuerda solo
#    grupos y herramientas»                        — 21-11-2026
#
# El grafo contiene OBJETOS DEL ADVERSARIO: grupos, herramientas, servicios que
# abusa, mecanismos que emplea, CVE, suministradores. **Nada más.**
#
# Las tres clases que se han colado y hay que impedir, con el ejemplo real que
# las destapó cada vez:
#
#   1. VICTIMOLOGÍA — lo atacado no es el adversario.
#      «El ISP regional como objetivo», «La misión diplomática en el exterior»,
#      «Cámaras IP y de tráfico municipales».
#   2. MÉTODO O JUICIO NUESTRO — vive en los `Anexo D`, no en el grafo.
#      «El bloqueo como alerta», «Seis direcciones que NO hay que bloquear»,
#      «Valor por defecto como huella del operador», «Dos modos operativos en
#      una familia».
#   3. CASO CON NOMBRE DE VÍCTIMA — además choca con la regla de higiene R2.
#      «Caso Copec», «Caso Clínica Dávila».
#
# **Y el matiz que costó un falso positivo:** una conducta del adversario SÍ va,
# aunque su rótulo suene analítico. «Inflación del catálogo contando filiales»
# se retiró por error y hubo que restaurarla: el perfil de proveedor del actor
# declara que emplea tácticas de inflación, así que es lo que hace el
# adversario, no lo que medimos nosotros. **La prueba es: ¿lo HACE el
# adversario, o lo CONCLUIMOS nosotros?**

RE_ROTULO_FRASE = re.compile(
    "|".join([
        # victimología explícita: lo atacado descrito por su papel
        r"\bcomo\s+(?:objetivo|v[ií]ctima|superficie|blanco)\b",
        # juicio o método nuestro disfrazado de nodo
        r"\bcomo\s+(?:alerta|huella|indicador|problema|medida|prueba|se[nñ]al)\b",
        r"^(?:Lo que|Qu[eé]\b|C[oó]mo\b|Cu[aá]ndo\b|Por qu[eé]\b)",
        r"\bque\s+NO\b",
        r"\bno hay que\b",
        # un caso con nombre de víctima
        r"^Caso\s+\S",
    ]), re.I)

# Marcadores de que el nodo es nuestro y no del adversario.
RE_METODO_NUESTRO = re.compile(
    "|".join([
        r"\btriaje\b", r"\bcorrectivo", r"\bcontramedida",
        r"\bhigiene\b", r"\blecci[oó]n\b", r"\bcautela\b",
        r"\bbase de conteo\b", r"\bregla de la casa\b",
        r"\bc[oó]mo (?:leer|decidir|distinguir|medir|tratar)\b",
        r"\bno (?:se )?debe(?:n)? bloquear\b",
    ]), re.I)

# El rótulo que empieza por artículo casi siempre es una frase y no un nombre.
# No basta para bloquear —«El relato del extorsionador» describe conducta del
# adversario y se queda— pero sí para pedir una mirada.
RE_ROTULO_ARTICULO = re.compile(r"^(?:El|La|Los|Las|Lo|Un|Una)\s+", re.I)


# Tipos que el grafo NO admite. `modelo` agrupaba 29 categorías —«Extorsión
# como servicio», «Corredores de acceso inicial», «Bloque Irán»— y ninguna es
# un objeto del adversario: son maneras nuestras de ordenarlo. Las de país,
# además, eran redundantes con el clique de co-nacionalidad del renderizador.
TIPOS_PROHIBIDOS = {"modelo"}

# Fuentes que consultamos nosotros. Estaban tipadas como herramienta pública o
# suministrador, y el tipo tapaba lo que eran.
FUENTES_PROPIAS = {"ctifyi", "ctiwatch", "botnetcl", "zenlayerc2"}

# **Quinta corrección del usuario** (24-12-2026): había 14 nodos que no eran ni
# grupo ni herramienta. El rótulo era un nombre correcto; lo que nombraba no era
# un objeto del adversario sino una técnica, un formato, un componente de la
# víctima o una categoría. Un producto con nombre —ArcGIS, ClickFix— sí se queda.
RE_NO_OBJETO = re.compile(
    "|".join([
        # técnica: va en la tabla de ATT&CK del informe
        r"^(?:Elusi[oó]n|Evasi[oó]n|Redirecci[oó]n|Secuestro|Suplantaci[oó]n|"
        r"Inyecci[oó]n|Abuso|Explotaci[oó]n|Escalada|Exfiltraci[oó]n|"
        r"Persistencia|Robo|Movimiento lateral)\b",
        r"\bcomo\s+(?:adjunto|empaquetador|vector|se[nñ]uelo)\b",
        # formato de fichero
        r"^(?:Fichero|Archivo|Formato|Documento)\b",
        # componente de la víctima o de su entorno
        r"^(?:Directiva|Pol[ií]tica) de\b", r"^Portal cautivo\b", r"^Punto de\b",
        r"\bdel (?:dispositivo|equipo|sistema|cliente)$",
        # categoría
        r"^(?:Plataformas|Servicios|Granjas|Redes|Familias|Ecosistema)\s+(?:\w+\s+)?de\b",
    ]), re.I)

# Los que ya se retiraron, por si vuelven con otro rótulo.
NODOS_RETIRADOS = {
    "gpo", "desktopfile", "veriexec", "tacacs", "guestshell", "captiveportal",
    "svgadjunto", "genai", "granjasportatiles", "despliegue", "metadatosnube",
    "winrarexfil", "sauronransom", "ecosistemabots"}

# Comentario metido en el nombre: «Cereal2 — la familia que enmudeció»,
# «Sauron (¿grupo?)», «Constructor (NO es el grupo)», «INC Ransom (y Lynx)»,
# «BADBOX 3.0 (HUMAN Security, 18-11-2026)». Va en la descripción.
RE_ROTULO_COMENTARIO = re.compile(
    r"\s—\s|[¿?]|\(\s*NO\b|\(y\s|\b\d{2}-\d{2}-\d{4}\b")


def g6_grafo():
    """El grafo sólo admite objetos del adversario."""
    H = []
    ap = lambda r, b, m, d="": H.append(Hallazgo("(grafo)", "grafo", r, b, m, d))
    ruta = os.path.join(RAIZ, "red-actores.json")
    if not os.path.exists(ruta):
        return H
    try:
        g = json.load(open(ruta, encoding="utf-8"))
    except Exception as ex:
        ap("G0", True, "`red-actores.json` no se puede leer: %s" % ex)
        return H

    nodos = g.get("nodos") or []
    aristas = g.get("aristas") or []
    ids = {n.get("id") for n in nodos}

    for n in nodos:
        ident, rot = n.get("id", "?"), (n.get("l") or "")

        # ── G6.1 · el rótulo no puede ser una frase sobre lo atacado
        if RE_ROTULO_FRASE.search(rot):
            ap("G6.1", True, "el nodo `%s` se rotula **«%s»**: es una frase sobre "
                             "lo atacado o sobre un juicio, no el nombre de un "
                             "objeto del adversario. El grafo es de **grupos y "
                             "herramientas**." % (ident, rot), ident)

        # ── G6.2 · método o juicio nuestro
        #
        #    Se mira SÓLO el rótulo, no la descripción. `interruptoridioma` es
        #    una función del cifrador —el adversario aborta según el idioma del
        #    sistema— y su descripción contiene «contramedida» porque el informe
        #    advierte que NO se use como tal. Mirar la descripción lo bloqueaba
        #    por una palabra que estaba en un consejo sobre el nodo, no en lo
        #    que el nodo es.
        if RE_METODO_NUESTRO.search(rot):
            ap("G6.2", True, "el nodo `%s` («%s») describe **método o juicio "
                             "nuestro**, que vive en los `Anexo D` y no en el "
                             "grafo. Comprobación: ¿lo HACE el adversario, o lo "
                             "CONCLUIMOS nosotros?" % (ident, rot[:46]), ident)

        # ── G6.3 · caso con nombre de víctima (choca además con R2)
        if re.match(r"^Caso\s+\S", rot):
            ap("G6.3", True, "el nodo `%s` («%s») es un **caso con nombre de "
                             "víctima**. No va al grafo, y además la casa no "
                             "reproduce nombres de víctima." % (ident, rot), ident)

        # ── G6.3b · rótulo que parece frase: aviso, no bloqueo
        if RE_ROTULO_ARTICULO.match(rot):
            ap("G6.3b", False, "el nodo `%s` se rotula **«%s»**, que empieza por "
                               "artículo y suele indicar una frase en vez del "
                               "nombre de una cosa. Revisar: ¿lo HACE el "
                               "adversario?" % (ident, rot), ident)

        # ── G6.4 · techos de texto, que el usuario fijó aparte
        for campo, techo in (("d", 299), ("af", 246), ("l", 86)):
            v = n.get(campo) or ""
            if len(v) > techo:
                ap("G6.4", True, "`%s.%s` tiene %d caracteres y el techo es %d. "
                                 "La ficha de un nodo es un puntero, no un "
                                 "resumen." % (ident, campo, len(v), techo), ident)

        # ── G6.6 · el tipo tiene que ser un grupo o una herramienta
        #
        #    **Cuarta corrección del usuario sobre lo mismo** (21-11-2026):
        #    «siguen apareciendo nodos como "corredores de acceso inicial",
        #    "extorsion como servicio"». Las reglas G6.1 y G6.2 miran el
        #    rótulo y esos pasaban: «Extorsión como servicio» no es una frase
        #    sobre lo atacado ni lleva verbo conjugado. **Lo que fallaba no
        #    era el rótulo sino el TIPO.** El tipo `modelo` agrupaba 29
        #    categorías —modelos de negocio, mercados, agrupaciones por
        #    país—, y una categoría no es un objeto del adversario por bien
        #    rotulada que esté. Se retiró entero.
        #
        #    Lo mismo con las FUENTES: `cti.fyi`, `CTIWatch` y `botnet.cl`
        #    figuraban como herramienta pública, pero son sitios que NOSOTROS
        #    consultamos, no instrumentos del adversario. Y
        #    `Concentración del alojamiento adversario` figuraba como
        #    suministrador siendo una medición propia —«147 de 573
        #    direcciones de C2 en un solo AS»—: el tipo tapaba lo que el
        #    nodo era.
        if n.get("t") in TIPOS_PROHIBIDOS:
            ap("G6.6", True, "el nodo `%s` («%s») es de tipo `%s`, que **no "
                             "existe en el grafo**: agrupaba categorías y "
                             "modelos de negocio, no objetos del adversario. "
                             "El grafo es de **grupos y herramientas**."
               % (ident, rot[:46], n.get("t")), ident)
        if ident in FUENTES_PROPIAS:
            ap("G6.6", True, "el nodo `%s` («%s») es una **fuente que "
                             "consultamos nosotros**, no una herramienta del "
                             "adversario. Las fuentes van en el Anexo B de "
                             "cada informe." % (ident, rot[:46]), ident)

        # ── G6.7 · nombra algo que no es un grupo ni una herramienta
        if ident in NODOS_RETIRADOS or RE_NO_OBJETO.search(rot):
            ap("G6.7", True, "el nodo `%s` («%s») es una **técnica, un formato, "
                             "un componente de la víctima o una categoría**, no "
                             "un grupo ni una herramienta. Va en la tabla de "
                             "ATT&CK o en el `Anexo D` del informe."
               % (ident, rot[:46]), ident)

        # ── G6.8 · comentario dentro del nombre
        if RE_ROTULO_COMENTARIO.search(rot):
            ap("G6.8", True, "el nodo `%s` lleva un comentario en el nombre "
                             "(«%s»). El rótulo es sólo el nombre; la "
                             "aclaración va en `d`." % (ident, rot[:60]), ident)

        # ── G6.9 · `p` es el ORIGEN, no dónde están las víctimas
        #
        #    Siete de los 16 nodos de Latinoamérica estaban ahí por atacar la
        #    región o por usarlos alguien de ella. En esta cartera ese es el
        #    desliz natural, así que `latam` exige decir en `po` de dónde sale
        #    el ORIGEN. La máquina comprueba que se diga, no que sea cierto.
        pais = n.get("p") or "-"
        if pais != "-" and (n.get("a") or "-") == "-":
            ap("G6.9", True, "el nodo `%s` declara país `%s` y a la vez `a: -`, "
                             "«sin origen atribuible». O hay quien lo atribuya, "
                             "o `p` es `-`." % (ident, pais), ident)
        if pais in ("latam", "chile") and not (n.get("po") or "").strip():
            ap("G6.9", True, "el nodo `%s` está en `%s` sin decir en `po` en qué "
                             "se apoya ese **origen**. Que ataque a la región no "
                             "lo hace de la región: sin base, `p` es `-`."
               % (ident, pais), ident)

    # ── G6.5 · integridad: sin aislados ni extremos inexistentes
    import collections as _c
    grado = _c.Counter()
    for a in aristas:
        if len(a) != 4:
            ap("G6.5", True, "arista sin los cuatro elementos: %r" % (a,))
            continue
        for x in a[:2]:
            if x not in ids:
                ap("G6.5", True, "la arista %r apunta a `%s`, que no existe"
                   % (a, x))
        grado[a[0]] += 1
        grado[a[1]] += 1
    #    Un nodo sin aristas puede ser dos cosas muy distintas, y tratarlas
    #    igual hace daño en los dos sentidos. Si son MUCHOS, alguien ha podado
    #    de más y se ha llevado por delante relaciones reales —ya pasó: al
    #    retirar «Inflación del recuento» quedó `stormblog` colgando—, y eso
    #    debe detener el commit. Si son UNOS POCOS, lo normal es que su
    #    informe no documente ninguna relación: un perfil de victimología y
    #    cadencia no tiene por qué tenerla. **Eso es una brecha del informe,
    #    no un defecto del grafo**, y se avisa sin bloquear.
    sueltos = [n.get("id") for n in nodos if grado[n.get("id")] == 0]
    if nodos and len(sueltos) > max(4, len(nodos) * 0.05):
        ap("G6.5", True, "**%d nodos quedaron aislados** de %d (%.0f %%): eso "
                         "no es una brecha puntual, es una poda que se llevó "
                         "relaciones reales por delante. %s"
           % (len(sueltos), len(nodos), 100.0*len(sueltos)/len(nodos),
              ", ".join(sueltos[:10])))
    else:
        for i in sueltos:
            ap("G6.5", False, "el nodo `%s` no tiene **ninguna relación "
                              "documentada**: su informe no registra con qué "
                              "se vincula. Si tiene país lo integra la "
                              "co-nacionalidad; si no, queda suelto en el "
                              "mapa. Brecha del informe, no del grafo." % i, i)
    return H


# ──────────────────────── G8 · atribución de las fuentes de terceros

# Lo que cada servicio exige a cambio de dejarnos usar sus datos, y dónde se
# comprueba que seguimos cumpliéndolo.
ATRIBUCION = [
    {"marca": "ransomware.live",
     "donde": ["README.md", "index.html"],
     "por_que": "sus condiciones de uso exigen atribución en cualquier "
                "interfaz, informe o entregable, y de ahí sale toda la "
                "victimología de extorsión de la cartera"},
    {"marca": "botnet.cl",
     "donde": ["README.md", "index.html"],
     "por_que": "es la telemetría de redes de bots de CTI-2026-044 y 045"},
]


def g8_atribucion():
    """Que sigamos acreditando a quien nos deja usar sus datos.

    **Encontrado el 21-11-2026 al revisar `ransomware.live` a petición del
    usuario.** Es la fuente principal de `tools/cti_vigilancia.py` desde el
    principio, y sus términos piden atribución «in any interface, report or
    deliverable». La acreditaban **seis de cuarenta y nueve informes**, y ni
    el `README.md` ni la portada publicada. Usar los datos de alguien y no
    nombrarlo no es un descuido de forma: es incumplir la condición con la
    que nos los dieron, y este repositorio se publica en GitHub Pages.

    La comprobación es deliberadamente tonta —que la marca aparezca— porque
    lo que se vigila no es la redacción sino que nadie la borre al reescribir
    la portada.
    """
    H = []
    ap = lambda r, b, m: H.append(Hallazgo("(cartera)", "atribución", r, b, m))
    for f in ATRIBUCION:
        for fich in f["donde"]:
            ruta = os.path.join(RAIZ, fich)
            if not os.path.exists(ruta):
                continue
            try:
                t = open(ruta, encoding="utf-8").read()
            except Exception:
                continue
            if f["marca"] not in t:
                ap("G8", True, "`%s` **no acredita a `%s`**, y %s. La "
                               "atribución es una condición de uso, no una "
                               "cortesía."
                   % (fich, f["marca"], f["por_que"]))
    return H



# ──────────────── G9 · la taxonomía del campo `tipo` es cerrada

def g9_taxonomia(inf):
    """El campo `tipo` clasifica; no es donde se cuenta lo que el informe aporta.

    **Encontrado el 03-12-2026 a petición del usuario**, que pidió simplificar
    las píldoras de la portada porque había demasiadas. Había **22 valores
    distintos para 60 informes**, y la causa estaba medida: desde
    `CTI-2026-062` cada informe nuevo le pegaba al campo su propia aportación
    metodológica —«Perfil de cifrador compartido con infraestructura en cadena
    de bloques + el cuarto discriminante de fechado»—, de modo que doce
    informes tenían un valor que no compartían con ningún otro. **Una píldora
    por informe no clasifica nada**, y la portada mostraba una taxonomía que
    había dejado de serlo.

    Que el campo se infló no se descubre leyendo un informe: hay que contar la
    cartera. Por eso la regla es de máquina y no de criterio — es exactamente
    el tipo de deriva que nadie ve de uno en uno.

    Y no es sólo cosmética: el grafo pinta la función de cada nodo buscando
    cadenas literales en este campo (`red(es)? de bots`, `extorsi`,
    `actor estatal`), así que un valor inventado deja al actor sin color.
    """
    H = []
    ap = lambda r, b, m, d="": H.append(Hallazgo(inf["id"], "taxonomía", r, b, m, d))
    tipo = (inf["fm"].get("tipo") or "").strip()
    if not tipo:
        ap("G9", True, "no declara `tipo` en el frontmatter. La portada lo usa "
                       "para agrupar y el grafo para pintar la función.")
        return H
    if tipo not in B.TAXONOMIA:
        ap("G9", True, "declara `tipo` igual a «%s», que **no es uno de los "
                       "ocho valores canónicos**. Lo que este informe aporta "
                       "va en su título y en sus juicios clave; el campo "
                       "`tipo` sólo clasifica. Valores admitidos: %s."
           % (tipo, ", ".join("«%s»" % v for v in B.TAXONOMIA)))
    # La cabecera de control repite el tipo a mano, y repetir a mano es
    # desincronizar más tarde: trece informes lo tenían descompasado.
    for rot in ("Tipo", "Tipo de producto"):
        m = re.search(r"^\| %s \| ([^|]*?) \|\s*$" % rot, inf["texto"], re.M)
        if m and m.group(1).strip() != tipo:
            ap("G9b", True, "la fila «%s» de la cabecera dice «%s» y el "
                            "frontmatter dice «%s». Son el mismo dato escrito "
                            "dos veces." % (rot, m.group(1).strip()[:60], tipo))
    return H


# ──────────────── G10 · el informe habla del actor, no de su propia construcción

# Autorreferencia al producto y al método propio. La prueba es la misma que
# usa `G6` para el grafo, trasladada al texto: **¿lo HACE el adversario, o lo
# CONCLUIMOS nosotros?** Un título que dice «el relleno que mi instrumento de
# ayer no detecta» informa sobre el instrumento; el lector vino por el actor.
RE_AUTORREF = re.compile("|".join([
    r"\beste informe\b", r"\beste expediente\b",
    r"\besta cartera\b", r"\bde la cartera\b",
    r"\b(?:el|los) (?:dos )?informes? anteriores?\b",
    r"\bmi instrumento\b", r"\bnuestro (?:propio )?m[eé]todo\b",
    r"\bm[eé]todo propio\b",
    r"\bla (?:primera|segunda|tercera|cuarta|quinta) aportaci[oó]n\b",
    r"\baportaci[oó]n de m[eé]todo\b",
    r"\b(?:primer|segund|tercer|cuart|quint)[oa]?\s+"
    r"(?:instrumento|discriminante|dominio de validez)\b",
    r"\b(?:los )?tres instrumentos\b",
    r"\binstrumento de (?:medici[oó]n|detecci[oó]n|fechado)\b",
    r"\bfalso positivo de clase\b",
]), re.I)

# Referencia cruzada a otro informe. En el cuerpo es correcta y necesaria —es
# cómo se encadena la cartera—; en el titular ocupa el sitio del actor.
RE_REF_CRUZADA = re.compile(r"`?CTI-20\d\d-\d\d\d`?", re.I)


# El relato de lo que el informe aporta al método, que es lo que se acumulaba
# en `distribucion`: hasta siete marcas en un solo campo, numeradas una por
# una. Es más estrecho que `RE_AUTORREF` a propósito — aquí la procedencia es
# obligatoria y conviven en el mismo párrafo.
RE_APORTACION = re.compile("|".join([
    r"\bla (?:primera|segunda|tercera|cuarta|quinta) aportaci[oó]n\b",
    r"\bel aporte (?:central|de m[eé]todo|principal)\b",
    r"\baportaci[oó]n (?:central|de m[eé]todo)\b",
    r"\bes el primer (?:caso|expediente|actor|informe) de (?:esta cartera|la cartera)\b",
    r"\b(?:de|en) esta cartera\b", r"\bde la cartera\b",
    r"\b(?:los |las )?(?:tres|cuatro) instrumentos\b",
    r"\b(?:primer|segund|tercer|cuart)[oa]?\s+instrumento\b",
]), re.I)

# ── El informe como SUJETO de la frase
#
# En el cuerpo, una mención no es un defecto: «el `Anexo A` de este informe» o
# «§X-2 de este informe» son referencias internas y hacen falta. Medido sobre
# la cartera, el patrón amplio daba **1.929 marcas** y la inmensa mayoría eran
# de esa clase — habría sido una regla inservible.
#
# Lo que se vigila es más estrecho y es el defecto de verdad: que el informe,
# el expediente o la cartera sean el **sujeto** de la oración, porque entonces
# el predicado es un acto nuestro y no del adversario. «Este informe existe
# para explicar esa contradicción», «Esta cartera tiene desde `CTI-2026-055`
# un método de tres ejes», «Los tres informes anteriores de esta cartera
# terminaron sin nada que parchear». Así medido: **27 casos en resúmenes
# ejecutivos y 139 en el resto del cuerpo**, que ya es una lista de trabajo.
RE_SUJETO_PROPIO = re.compile(
    r"(?:^|[.;:!?]\s+|\*\*|—\s*|\n)\s*\*{0,2}"
    r"(Este informe|Este expediente|Esta cartera|La cartera"
    r"|Los (?:dos |tres )?informes anteriores|El informe anterior"
    r"|Nuestro (?:propio )?m[eé]todo"
    r"|El (?:primer|segundo|tercer|cuarto|quinto) "
    r"(?:instrumento|discriminante|dominio de validez))"
    r"\s+(?!de\b|y\b)", re.M)

# Las excepciones, que son dos, y las dos son la misma idea: no se puede
# reprochar a una frase aquello para lo que la frase existe —el razonamiento
# con que `G10d` dejó fuera «Relación con otros informes»—.
#
#  1. La advertencia de no reproducción: «Este informe NO reproduce ninguno de
#     esos datos personales» (`CTI-2026-049`, `059`). Tiene que nombrar el
#     documento, porque es el compromiso del documento.
#  2. La declaración de lo que el informe NO tiene: «Este expediente no tiene
#     hashes ni direcciones utilizables, por una limitación de nuestra
#     colección» (`CTI-2026-039`), «Este informe no contiene ni una dirección
#     de tercero» (`CTI-2026-066`). Declarar el límite de la propia colección
#     no es presumir de método — **`G3` lo exige**, y una regla que lo
#     penalizara empujaría a callarlo.
# El criterio acabó siendo más simple que la lista de verbos con que empezó, y
# es el que separa de verdad: **si la cláusula autorreferente es NEGATIVA, es
# una declaración de límite o un resultado negativo** —«este informe no puede
# responder si estamos expuestos», «no incorpora datos de la organización»,
# «no elige entre las dos», «no añade un caso geoespacial: se buscó y no
# hay»—, y `G3` obliga a decirlo. **Si es AFIRMATIVA, es presunción de
# método**: «esta cartera tiene tres informes», «este informe aporta». Se mira
# sólo la propia cláusula, no la frase entera, para que un «no» posterior de
# otra oración no la absuelva.
RE_LIMITE_PROPIO = re.compile(r"^[^.;:]{0,60}?\bno\b", re.I)

# Secciones cuyo propósito declarado ES hablar del método, de los límites del
# propio producto o del ciclo de inteligencia. Reprocharles autorreferencia
# sería pedirles que no hagan su trabajo. Los anexos de léxico, de paquete
# legible por máquina y de realimentación están aquí por eso: el `Anexo H`
# evalúa el propio informe, es literalmente su función.
RE_SEC_DE_METODO = re.compile(
    r"(anexo\s+[cdfgh]\b|qu[eé]\s+pregunta\s+responde|limitacion|sesgo"
    r"|m[eé]todo|control\s+de\s+cambios|procedencia|qu[eé]\s+cambiar[ií]a"
    r"|higiene|advertencia|disparador|realimentaci|l[eé]xico"
    r"|paquete\s+legible|por\s+qu[eé]\s+(?:este\s+)?(?:informe|expediente)"
    r"|cabecera\s+de\s+control)", re.I)


def _secciones(texto):
    """Trocea el informe en (encabezado, cuerpo) por sus `##` y `###`."""
    partes = re.split(r"^(#{2,3}\s+.+)$", texto, flags=re.M)
    sec = "(cabecera)"
    for trozo in partes:
        if re.match(r"^#{2,3}\s+", trozo or ""):
            sec = trozo
            continue
        if trozo and trozo.strip():
            yield sec, trozo

def g10_autorreferencia(inf):
    """Lo que el informe aporta al método no es el titular del informe.

    **Pedido por el usuario el 03-12-2026**, con la frase que fija el
    criterio: «no me importa mucho cómo llegamos al informe, sino el actor».
    Medido antes de escribir la regla: **catorce títulos o subtítulos** y
    **quince campos de cabecera** predicaban sobre el método y no sobre el
    adversario, concentrados en el bloque `066`–`073`.

    Esto NO es un ataque al rigor ni a la procedencia. La declaración de
    fuentes sigue siendo obligatoria (`G3`) y la fila «Origen de los datos»
    es el sitio donde va. Lo que la regla mueve es el PREDICADO: el juicio
    afirma algo del actor o del mundo, y la limitación del método viaja en
    su `*Base:*` o su `*Consecuencia:*`, que es donde el lector la busca
    cuando ya sabe por qué le importa.

        mal:  **El censo de exposición de esta cartera SÍ funciona aquí.**
        bien: **Entre 2.369 y 4.308 aparatos del producto están expuestos
              en Chile.** … *Base:* censo propio; vale con aparato que
              publica cadena de producto y no con aplicación web.

    Bloquea en el titular y en el enunciado de apertura de cada `KJ-n`, que
    son el escaparate. En `distribucion` y en las filas de cabecera **avisa**
    y no bloquea: ahí conviven la procedencia legítima y la autorreferencia,
    y separarlas es juicio, no patrón.
    """
    H = []
    ap = lambda r, b, m, d="": H.append(
        Hallazgo(inf["id"], "autorreferencia", r, b, m, d))
    t = inf["texto"]

    tit = re.search(r"^## (.+)$", t, re.M)
    sub = re.search(r"^### (.+)$", t, re.M)
    for rot, m in (("título", tit), ("subtítulo", sub)):
        if not m:
            continue
        frase = m.group(1)
        hit = RE_AUTORREF.search(frase)
        if hit:
            ap("G10", True, "el %s habla de la construcción del informe y no "
                            "del actor: «…%s…». El lector vino por el "
                            "adversario." % (rot, hit.group(0)), frase[:120])
        ref = RE_REF_CRUZADA.search(frase)
        if ref:
            ap("G10b", True, "el %s cita otro informe (`%s`). En el cuerpo es "
                             "correcto; en el titular ocupa el sitio del "
                             "actor." % (rot, ref.group(0).strip("`")), frase[:120])

    # El enunciado de apertura de cada juicio clave: lo que va en negrita
    # inmediatamente detrás de `**KJ-n.**`.
    for m in re.finditer(r"^\*\*(KJ-\d+)\.\*\*\s+\*\*(.+?)\*\*", t, re.M):
        hit = RE_AUTORREF.search(m.group(2))
        if hit:
            ap("G10c", True, "el enunciado de `%s` predica sobre el método y "
                             "no sobre el adversario: «…%s…». La limitación "
                             "del método va en su `*Base:*` o su "
                             "`*Consecuencia:*`."
               % (m.group(1), hit.group(0)), m.group(2)[:120])

    # Procedencia y autorreferencia conviven en `distribucion` y en «Lo que la
    # distingue», así que aquí se avisa y no se bloquea — y se busca algo más
    # estrecho que `RE_AUTORREF`.
    #
    # Dos campos quedan FUERA, y por la misma razón: la regla no puede avisar
    # de aquello para lo que el campo existe. «Relación con otros informes»
    # relaciona informes por definición. Y «este informe» dentro de una
    # advertencia de contenido —«este informe NO reproduce ningún dato
    # personal», `CTI-2026-041`, `049`, `059`— es el uso correcto del
    # pronombre: la advertencia tiene que decir de qué documento habla.
    # Avisar de las dos cosas era ruido permanente de veinte líneas.
    for rot, m in (("distribucion", re.search(r'^distribucion: "(.*)"$', t, re.M)),
                   ("Lo que la distingue",
                    re.search(r"^\| Lo que la distingue \| (.*?) \|\s*$", t, re.M))):
        if not m:
            continue
        n = len(RE_APORTACION.findall(m.group(1)))
        if n:
            ap("G10d", False, "«%s» cuenta %d vez%s lo que el informe aporta "
                              "al método. La procedencia sí va aquí; el "
                              "relato de las aportaciones, no."
               % (rot, n, "" if n == 1 else "es"))

    # ── el cuerpo: bloquea en el resumen ejecutivo, avisa en el resto
    #
    # El resumen ejecutivo es escaparate igual que el titular —es lo único que
    # muchos lectores leen— y por eso bloquea. `CTI-2026-070` abría con cuatro
    # párrafos sobre el método antes de nombrar al actor, y lo encontró el
    # usuario leyendo, no la compuerta: de ahí esta regla.
    resto = 0
    for sec, trozo in _secciones(t):
        if RE_SEC_DE_METODO.search(sec):
            continue
        es_resumen = bool(re.match(r"^##\s*2\.", sec))
        for h in RE_SUJETO_PROPIO.finditer(trozo):
            frase = trozo[h.start():h.start() + 160]
            # La excepción se mide desde el final del sujeto: el fragmento
            # empieza en el separador que precede al sujeto, y un `^` ahí
            # choca con el punto de la frase anterior.
            if RE_LIMITE_PROPIO.search(trozo[h.end():h.end() + 70]):
                continue          # cláusula negativa: declara un límite
            if es_resumen:
                ap("G10e", True, "en el **resumen ejecutivo**, «%s» es el "
                                 "SUJETO de la frase, así que el predicado es "
                                 "un acto nuestro y no del adversario. El "
                                 "resumen abre con el actor."
                   % h.group(1), re.sub(r"\s+", " ", frase).strip()[:110])
            else:
                resto += 1
    if resto:
        ap("G10f", False, "el cuerpo tiene %d frase%s cuyo sujeto es el propio "
                          "informe o la cartera, fuera de las secciones de "
                          "método. Revisa si el predicado es un acto nuestro "
                          "en sitio del adversario."
           % (resto, "" if resto == 1 else "s"))
    return H


# ──────────────────────────────── G7 · alineamiento con MITRE ATT&CK

RE_FILA_TTP = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*(T\d{4}(?:\.\d{3})?)\s*\|\s*([^|]*?)\s*\|",
    re.M)
RE_ID_SUELTO = re.compile(r"\bT\d{4}(?:\.\d{3})?\b")
RE_SEC_ATTACK = re.compile(r"^#+\s*[^\n]*MITRE\s*ATT&CK", re.M | re.I)

_CAT = {"c": None, "hecho": False, "avisos": []}


def _attack():
    """El catálogo, una vez por ejecución. `None` si no se pudo obtener."""
    if not _CAT["hecho"]:
        _CAT["hecho"] = True
        try:
            import cti_attack
            _CAT["c"] = cti_attack.catalogo(_CAT["avisos"])
            _CAT["mod"] = cti_attack
        except Exception as ex:
            _CAT["avisos"].append("ATT&CK: no se pudo cargar el módulo (%s)" % ex)
    return _CAT["c"]


def g7_attack(inf):
    """Que cada informe diga sus TTP, y que las diga bien.

    **Petición del usuario del 21-11-2026:** *«alineamiento de todos los
    informes a MITRE ATT&CK de TTPs […] y dejalo en un gate para mantenerlo
    en el tiempo»*.

    La comprobación de FORMA no basta y por eso existe `tools/cti_attack.py`.
    Medido el día que se escribió esto, la cartera tenía **33 referencias a
    técnicas que ATT&CK ha revocado** —nueve a `T1562.001`, que hoy es
    `T1685`— y una que no existe en ninguna de las tres matrices. Son errores
    que un `Tnnnn` bien formado no delata: se copian de informes viejos y
    envejecen solos.

    **Por qué bloquear y no avisar.** La compuerta juzga sólo los informes que
    el commit modifica, así que un bloqueo aquí no detiene el trabajo ajeno:
    obliga a poner al día el informe que ya estás tocando. La deuda se paga
    sola, informe a informe, en vez de acumularse.
    """
    H = []
    ident = inf["id"]
    ap = lambda r, b, m, d="": H.append(
        Hallazgo(ident, "attack", r, b, m, d))
    texto = inf["texto"]

    filas = RE_FILA_TTP.findall(texto)
    sueltos = set(RE_ID_SUELTO.findall(texto))

    # ── G7.1 · todo informe de adversario declara sus TTP
    #
    # Exento el informe cuyo `tipo` no tiene adversario del que extraer TTP.
    # Un «Método analítico» —`CTI-2026-054` evalúa un rastreador,
    # `CTI-2026-055` mide reclamaciones cruzadas— no observa a nadie
    # ejecutando una técnica, y exigirle una tabla ATT&CK sólo produce tablas
    # inventadas para pasar la compuerta, que es peor que no tenerla. La
    # exención es posible desde que `G9` cerró la taxonomía: antes el `tipo`
    # era texto libre y no se podía decidir por máquina.
    SIN_ADVERSARIO = ("Método analítico",)
    if not filas and not sueltos:
        if (inf["fm"].get("tipo") or "").strip() in SIN_ADVERSARIO:
            return H
        ap("G7.1", True, "el informe **no declara ni una técnica ATT&CK**. Un "
                         "producto de inteligencia sin TTP no es accionable "
                         "para detección: la tabla `| Táctica | ID | Técnica | "
                         "Procedimiento observado |` bajo un epígrafe «Mapa "
                         "MITRE ATT&CK» es obligatoria.")
        return H
    if not RE_SEC_ATTACK.search(texto):
        ap("G7.1b", False, "hay identificadores de técnica pero **no un "
                           "epígrafe «Mapa MITRE ATT&CK»**: quedan sueltos en "
                           "el cuerpo y no se pueden extraer.")

    c = _attack()
    if c is None:
        ap("G7.7", False, "**el catálogo ATT&CK no está disponible**, así que "
                          "la existencia y la vigencia de las técnicas de este "
                          "informe NO se han comprobado. Sólo la forma. "
                          "`python3 tools/cti_attack.py --refrescar`")
        return H
    tec = c.get("tecnicas") or {}
    mod = _CAT.get("mod")

    vistos = set()
    for tac, tid, nombre in filas:
        if tid in vistos:
            ap("G7.6", False, "`%s` aparece **más de una vez** en la tabla de "
                              "técnicas." % tid, tid)
        vistos.add(tid)
        d = tec.get(tid)
        if d is None:
            ap("G7.3", True, "`%s` (**%s**) **no existe** en ninguna de las "
                             "tres matrices de ATT&CK. Comprobar el "
                             "identificador: `python3 tools/cti_attack.py %s`"
               % (tid, nombre[:40] or "sin nombre", tid), tid)
            continue
        if d.get("revocada"):
            ap("G7.4", True, "`%s` está **REVOCADA** por ATT&CK; su sustituta "
                             "es **`%s`**. Una técnica retirada se copia de "
                             "informes viejos y nadie lo nota."
               % (tid, d.get("sustituida_por", "?")), tid)
            continue
        if d.get("obsoleta"):
            ap("G7.5", False, "`%s` está marcada **obsoleta** en ATT&CK. "
                              "Revisar si procede sustituirla." % tid, tid)
        # ── G7.6 · la táctica declarada tiene que ser una de las suyas
        clave = mod.ES_A_CLAVE.get(mod._norm(tac)) if mod else None
        if clave and d.get("tacticas") and clave not in d["tacticas"]:
            nombres = ", ".join((c.get("tacticas") or {}).get(x, x)
                                for x in d["tacticas"])
            ap("G7.6", False, "`%s` se declara en la táctica **«%s»**, y "
                              "ATT&CK la sitúa en **%s**. Si es el "
                              "renombrado de la v20 (Defense Evasion pasó a "
                              "Stealth), toca migrar la fila."
               % (tid, tac, nombres), tid)

    # ── G7.2 · identificadores citados fuera de la tabla que no existen
    for tid in sorted(sueltos - vistos):
        if tid not in tec:
            ap("G7.2", False, "`%s` se cita en el cuerpo y **no existe** en "
                              "ATT&CK." % tid, tid)
    return H


# ─────────────────────────────────────── compuerta transversal del repositorio

def g5_agregados():
    """Los agregados planos, comprobados empíricamente y no por confianza."""
    H = []
    ap = lambda r, b, m: H.append(Hallazgo("(cartera)", "higiene", r, b, m))

    ruta = os.path.join(RAIZ, "ioc_ipv4.txt")
    if os.path.exists(ruta):
        for n, linea in enumerate(open(ruta, encoding="utf-8"), 1):
            v = linea.strip()
            if not v or v.startswith("#"):
                continue
            if RE_MASCARA.search(v) or v.upper().startswith("AS"):
                ap("R5", True, "`ioc_ipv4.txt:%d` contiene `%s`, que no es una "
                               "dirección individual." % (n, v))
                continue
            try:
                ipaddress.IPv4Address(v)
            except ValueError:
                ap("R5", True, "`ioc_ipv4.txt:%d` contiene `%s`, que no es IPv4 "
                               "válida." % (n, v))
    return H


# ────────────────────────────────────────────────────────────────── ejecución

def _modificados():
    """Los informes que el commit toca, según git.

    **Por qué es el alcance por omisión.** Auditar la cartera entera en cada
    commit produce 49 bloqueos heredados de convenciones que no existían cuando
    se escribieron los informes antiguos, y una compuerta que bloquea siempre
    se omite siempre. Juzgando sólo lo que se toca, la deuda no crece y se
    paga al pasar por cada fichero. `--todo` audita el conjunto.
    """
    import subprocess
    try:
        r = subprocess.run(["git", "diff", "--cached", "--name-only",
                            "--diff-filter=ACM"],
                           cwd=RAIZ, capture_output=True, text=True, timeout=30)
        n = [l.strip() for l in r.stdout.split("\n") if l.strip()]
        if not n:
            r = subprocess.run(["git", "diff", "--name-only", "--diff-filter=ACM"],
                               cwd=RAIZ, capture_output=True, text=True, timeout=30)
            n = [l.strip() for l in r.stdout.split("\n") if l.strip()]
        return {os.path.basename(x) for x in n
                if re.match(r"^CTI-\d{4}-\d{3}.*\.md$", os.path.basename(x))}
    except Exception:
        # `None` significa «no se pudo determinar», que NO es lo mismo que
        # «ninguno». Sin esta distinción, un fallo de git auditaba la cartera
        # entera y un commit que no toca informes también: pasó en uso real al
        # commitear sólo `.gitignore` y `tools/`, y la compuerta lo bloqueó con
        # los 36 bloqueos heredados de informes que ese commit no tocaba.
        return None


def ejecutar(patrones=None, hoy=None, todo=False):
    hoy = hoy or _dt.date.today()
    lista = B.informes()
    if patrones:
        import fnmatch
        lista = [i for i in lista
                 if any(fnmatch.fnmatch(i["md"], p) or p in i["id"] for p in patrones)]
    elif not todo:
        mod = _modificados()
        if mod is not None:
            # Conjunto vacío = el commit no toca ningún informe = nada que
            # juzgar. Auditar la cartera entera en ese caso bloquearía un
            # cambio de utillaje por deuda ajena al cambio.
            lista = [i for i in lista if i["md"] in mod]
    H = []
    for inf in lista:
        H += g1_consistencia(inf, hoy)
        H += g2_veracidad(inf, hoy)
        H += g3_atribucion(inf)
        H += g4_higiene(inf)
        H += g7_attack(inf)
        H += g9_taxonomia(inf)
        H += g10_autorreferencia(inf)
    H += g5_agregados()
    H += g6_grafo()
    H += g8_atribucion()
    return lista, H


def main():
    ap = argparse.ArgumentParser(
        description="Compuerta obligatoria: consistencia, veracidad, atribución "
                    "de fuentes e higiene de indicadores.")
    ap.add_argument("patron", nargs="*", help="informes a comprobar (por omisión, todos)")
    ap.add_argument("--todo", action="store_true",
                    help="auditar la cartera completa, no sólo lo modificado")
    ap.add_argument("--avisos", action="store_true",
                    help="mostrar también los avisos que no bloquean")
    ap.add_argument("--json", action="store_true", help="salida legible por máquina")
    ap.add_argument("--hoy", help="fecha de referencia (ISO), para pruebas")
    a = ap.parse_args()

    hoy = _dt.date.fromisoformat(a.hoy) if a.hoy else _dt.date.today()
    lista, H = ejecutar(a.patron or None, hoy, a.todo)

    bloqueos = [h for h in H if h.bloquea]
    avisos = [h for h in H if not h.bloquea]

    if a.json:
        print(json.dumps({"informes": len(lista),
                          "bloqueos": [h.a_dict() for h in bloqueos],
                          "avisos": [h.a_dict() for h in avisos]},
                         ensure_ascii=False, indent=1))
        return 1 if bloqueos else 0

    if a.todo or a.patron:
        alcance = "cartera completa"
    elif not lista:
        alcance = "ningún informe modificado: nada que juzgar"
    else:
        alcance = "sólo lo modificado"
    print("cti_gate · %d informes (%s) · %d bloqueo(s) · %d aviso(s)"
          % (len(lista), alcance, len(bloqueos), len(avisos)))

    if bloqueos:
        print("\n╭─ BLOQUEA ──────────────────────────────────────────────────")
        por_inf = {}
        for h in bloqueos:
            por_inf.setdefault(h.informe, []).append(h)
        for ident in sorted(por_inf):
            print("│\n│ %s" % ident)
            for h in por_inf[ident]:
                print("│   [%s/%s] %s" % (h.compuerta, h.regla, h.mensaje))
        print("╰────────────────────────────────────────────────────────────")

    if avisos and a.avisos:
        print("\n╭─ avisos (no bloquean) ─────────────────────────────────────")
        por_inf = {}
        for h in avisos:
            por_inf.setdefault(h.informe, []).append(h)
        for ident in sorted(por_inf):
            print("│\n│ %s" % ident)
            for h in por_inf[ident]:
                print("│   [%s/%s] %s" % (h.compuerta, h.regla, h.mensaje))
        print("╰────────────────────────────────────────────────────────────")
    elif avisos:
        print("\n%d aviso(s) ocultos; `--avisos` los muestra." % len(avisos))

    if bloqueos:
        print("\nLa compuerta NO deja pasar esto. Para omitirla a sabiendas:")
        print("  CTI_GATE_OMITIR=1 git commit …")
        return 1

    print("\nTodo pasa.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
