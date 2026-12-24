---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-060"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "Estados Unidos 78 % · sin relevancia latinoamericana"
niveles: ["Estratégico", "Operacional"]
autor: "Célula CTI"
actor: "Storm"
fecha: "2026-11-19"
caduca: "2027-01-22"
distribucion: "Operación de extorsión visible desde agosto de 2026, con 89 reclamaciones en cinco países, ninguna latinoamericana, y sin publicaciones conocidas en ransomware.live desde el 19-10-2026. Su recuento es un techo: un mismo grupo bancario estadounidense ocupa cuatro entradas. No se reproduce ningún nombre de víctima. Las cifras del 19-11-2026 proceden de una fuente que hoy exige licencia y no son reverificables. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-060

## Ochenta y nueve reclamaciones en diez semanas, ninguna en Latinoamérica, y más de dos meses de silencio

### Un grupo bancario ocupa cuatro entradas por un solo incidente, pero dos entidades financieras de su lista sí han confirmado una brecha

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-060` |
| Versión | 1.1 |
| Tipo | Perfil de operación de extorsión |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Fecha de emisión | 2026-11-19 |
| Caducidad | 2027-01-22 · **revalidación parcial**, véase `O-7` |
| Niveles | Estratégico · Operacional |
| Actor | Storm |
| Entradas | **89** entre el 07-08 y el 19-10-2026 (ransomware.live, 23-12-2026) · 86 en la medición original de cti.fyi |
| Clasificación de novedad | **Nuevo contemporáneo** — retraso mediano 1,1 d *(era «dudoso», 27,8 d)* |
| Estado al 2026-12-23 | **65 días sin publicar**, con el sitio en línea |
| Inflación medida | **4 entradas = 1 grupo bancario** |
| Infraestructura | **1 sitio, activo** |
| Autor | Célula CTI |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** **(REFUTADO en 1.1) No abrió con un volcado: publica desde el 7 de agosto de 2026 y lo hizo de forma sostenida durante diez semanas.** El juicio original contaba setenta y tres de 86 entradas en un solo día, el 30 de septiembre, con 27,8 días de retraso. Ese día fue el primero en que miró aquel rastreador. Otra fuente registra **89 entradas en veintidós días distintos**, 67 de ellas anteriores al 30 de septiembre, un máximo diario de once y un retraso mediano de **1,1 días**. Argos, Ransomnews y Proven Data fechan el inicio en los mismos días. Valoramos **casi con certeza** *(≥99 %)* que la actividad pública empezó entre el 6 y el 7 de agosto. **Confianza: alta.** *Base:* medición propia sobre ransomware.live, 23-12-2026, y tres fuentes más. *Consecuencia:* **la clasificación pasa de «dudoso» a nuevo contemporáneo**, y la capacidad del actor es mayor de lo que se dijo (`E-1`).

**KJ-2.** **(modificado en 1.1) Un grupo bancario estadounidense ocupa cuatro entradas, no tres, y la prensa sectorial las considera un solo incidente.** Una nombra al grupo y las otras tres a cada uno de sus bancos; la cuarta no comparte el nombre y por eso no se detectó. *American Banker* las contó y escribió que parecen referirse al mismo incidente. Una prueba de la edición 1.0 cae: **no aparecieron el mismo día**, sino tres el 18 de septiembre y una el 27. Valoramos **muy probable** *(80–95 %)* que sea un único compromiso. **Confianza: moderada**, porque el grupo no lo ha confirmado ni desmentido. *Base:* medición propia y *American Banker*, 11-11-2026. *Consecuencia:* **89 entradas son como mucho 86 organizaciones**, o 85 si otra pareja casi idéntica también es la misma (`E-2`).

**KJ-3.** **(modificado en 1.1) Infla el recuento, pero no lo inventa: al menos dos entidades financieras de su lista han confirmado una brecha.** Que el actor duplica entradas lo sostienen la ficha original, la medición propia y Proven Data, que añade reclamaciones sin prueba de compromiso. Frente a eso, un banco y una cooperativa de crédito notificaron la sustracción de datos personales; **ninguno de los dos la ha atribuido a Storm**. Valoramos **probable** *(55–80 %)* que la mayoría de las entradas responda a un incidente real. **Confianza: baja**, porque la confirmación alcanza a muy pocas. *Base:* medición propia, Proven Data y *American Banker*. *Consecuencia:* **no descartar una reclamación suya por la fama de inflar** (`O-5`).

**KJ-4.** **(modificado en 1.1) Un solo sitio, en línea el 23 de diciembre, y el canal de contacto ya se conoce: es Tox.** La dirección «Storm Blog» es la misma y sirvió las 89 entradas. Argos, WatchGuard y Proven Data publican el mismo identificador de Tox, y Argos indica que no hay portal de negociación. Valoramos **casi con certeza** *(≥99 %)* la existencia del sitio y **muy probable** *(80–95 %)* que Tox sea el canal. **Confianza: alta para el sitio, moderada para el canal.** *Base:* ransomware.live, Ransomnews y los tres proveedores. *Consecuencia:* **queda respondido el criterio que impedía clasificar al actor** (`O-3`, `O-6`).

**KJ-5.** **(modificado en 1.1) No se detuvo tras abrir el sitio: se detuvo en octubre, y lleva sesenta y cinco días en silencio.** Publicó 41 entradas en agosto, 37 en septiembre y 11 en octubre, y ninguna desde el día 19. Su hueco máximo anterior era de **ocho días**, de modo que el silencio equivale a **8,1 veces su máximo**. La fuente original daba dos entradas del 12 de noviembre que ninguna otra recoge; aun aceptándolas serían 41 días, cinco veces el máximo. Valoramos **probable** *(55–80 %)* que la operación haya cesado o cambiado de marca. **Confianza: moderada**: el sitio sigue en línea y no se conoce acción policial. *Base:* medición propia; Argos y Proven Data coinciden. *Consecuencia:* **vigilar la reaparición con otro nombre** (`O-4`).

**KJ-6.** **(revalidado y reforzado en 1.1) No tiene relevancia regional: cero entradas latinoamericanas de 89, y ahora con país en todas.** Son cinco países: Estados Unidos 69 (78 %), Canadá 10, Australia 6, Alemania 3 y Reino Unido 1. La edición 1.0 tenía 29 entradas sin país. Ninguna descripción sitúa a la víctima en la región, y las búsquedas del actor con Chile y con otros países latinoamericanos no devuelven nada. Valoramos **muy probable** *(80–95 %)* que la ausencia sea real. **Confianza: moderada**, por ser país derivado. *Base:* medición propia, 23-12-2026. *Consecuencia:* **para Chile y la región, vigilancia de línea base y nada más** (`E-3`).

**KJ-7.** **(modificado en 1.1) La antigüedad de 2021 no es suya: lo más probable es que la ficha la tomara de Storm-0501, un actor distinto.** MITRE describe a Storm-0501 como activo desde 2021 y afiliado de varios programas de ransomware, y su actividad reciente se centra en la nube. La ficha original atribuía a este actor **las dos cosas, 2021 y los pivotes a la nube**. Ninguna fuente posterior sitúa a Storm antes de agosto de 2026. Valoramos **probable** *(55–80 %)* que la ficha mezclara a los dos. **Confianza: moderada**, porque es una inferencia por coincidencia de rasgos. *Base:* MITRE ATT&CK `G1053`, Argos y Proven Data. *Consecuencia:* **no citar aquel perfil**, y desconfiar de cualquier dato sobre «Storm» sin número (`O-5.1`).

**KJ-8.** **Se ofrece como programa de afiliados completo, con hasta el 90 % para el atacante, y nadie ha visto todavía su cifrador.** Check Point leyó su anuncio de captación: reparto del 75 al 90 %, cifradores para Windows, Linux, ESXi y NAS, centro de llamadas y compra de accesos. Se presenta como «impulsado por IA» y Check Point no halló prueba de ello. Proven Data señala que **no se ha analizado ninguna muestra ni documentado ninguna intrusión completa**. Valoramos **muy probable** *(80–95 %)* que el programa exista como oferta y **posible** *(40–60 %)* que disponga de un cifrador propio. **Confianza: moderada.** *Base:* Check Point y Proven Data, leídos en original. *Consecuencia:* **preparar la respuesta para robo de datos, no sólo para cifrado** (`O-5`).

**KJ-9.** **Se le ha vinculado con Storm-1175, el actor de StormEncryptor, y no hay prueba que lo sostenga.** *American Banker* lo sugiere por el nombre y por las fechas: ambos aparecen en la primera semana de agosto, y un banco de la lista sufrió la brecha a través de su proveedor de informática, vía que encaja con ese actor. El propio artículo reconoce que Microsoft no menciona el sitio. Proven Data, Argos y DysruptionHub piden no confundir a Storm con los grupos numerados de Microsoft. **El nombre no es un indicio**: «Storm-1175» lo puso Microsoft, no el atacante. Valoramos **improbable** *(20–45 %)* que sean el mismo. **Confianza: baja.** *Base:* las cuatro fuentes citadas. *Consecuencia:* **no trasladar a este actor los indicadores de StormEncryptor** (`O-1`).

---

## 2. Resumen ejecutivo

Storm es una operación de extorsión que apareció el 7 de agosto de 2026 y publicó **89 reclamaciones en diez semanas**, casi cuatro de cada cinco contra organizaciones estadounidenses. **No tiene ninguna víctima latinoamericana ni chilena.** Desde el 19 de octubre no se le conoce actividad en la fuente principal.

**La primera edición se equivocó en su hallazgo central.** Decía que el actor abrió el sitio el 30 de septiembre volcando setenta y tres reclamaciones acumuladas y que después casi se detuvo. Ese día fue el primero en que miró el rastreador empleado. El actor llevaba publicando desde agosto, a un ritmo de una tanda cada tres o cuatro días.

El recuento sigue siendo un techo. Un grupo bancario ocupa **cuatro entradas**, una por la matriz y otra por cada uno de sus tres bancos, y la prensa especializada las considera un solo incidente. Pero el catálogo no es ficticio: un banco y una cooperativa de crédito de la lista han notificado brechas con datos personales, aunque no las atribuyen a Storm.

Se anuncia como programa de afiliados con un reparto de hasta el 90 % y se vende como «impulsado por IA», algo de lo que Check Point no encontró prueba. **Nadie ha publicado una muestra de su cifrador.** La negociación va por Tox.

El nombre confunde. No es Stormous, ni el ladrón de credenciales StormStealer, ni uno de los grupos numerados de Microsoft. Un medio lo relaciona con Storm-1175 y su cifrador StormEncryptor; la base es la coincidencia de nombre y fechas, y no se sostiene con lo publicado.

**El silencio de 65 días supera ocho veces su mayor pausa anterior.** Es probable que la operación haya cesado o cambiado de nombre, aunque el sitio sigue en línea.


---

## 3. Alcance y limitaciones

### 3.1 Base de la medición

**La medición vigente es la del 23 de diciembre de 2026** sobre el histórico por grupo de ransomware.live: 89 entradas, del 07-08 al 19-10-2026. Es reproducible con `Anexo F`.

La edición 1.0 midió 86 entradas en la API de cti.fyi. **Esa API exige hoy licencia (HTTP 401) y aquellas cifras no son reverificables**, incluidas dos entradas del 12 de noviembre que ninguna otra fuente recoge. Son fuentes distintas: la diferencia entre 86 y 89 no es un cambio del actor.

### 3.2 Límites

- **El país y el sector son enriquecimiento derivado**, con cobertura de país del 100 % en la fuente actual (era del 66 %).
- **El 72 % de las entradas lleva dominio utilizable** (64 de 89). Los títulos son razones sociales, y la detección de duplicados de `KJ-2` exige comparar nombres.
- **No se leyó el sitio de filtración.** Lo que se dice de su contenido procede de Check Point, Argos y DysruptionHub.
- **Dos víctimas han confirmado una brecha, ninguna la atribuye a este actor.** Otra organización pública reconoció un incidente sin precisar su naturaleza.
- **El perfil original del actor no debe usarse** (`KJ-7`).

### 3.3 Higiene

No se reproduce ningún nombre de víctima, incluidos los cuatro del grupo bancario de `KJ-2`. Los de las entidades que confirmaron una brecha tampoco: no atribuyen el incidente a este actor. Las fuentes del `Anexo B` permiten identificarlas. Es una renuncia con coste: el hallazgo sería más convincente con los nombres a la vista. Se describe la estructura —matriz y tres bancos— y el `Anexo F` da el procedimiento para que cualquiera con acceso a la fuente lo reproduzca. La regla es la de `CTI-2026-048`: no amplificar reclamaciones nominales que ninguna víctima ha confirmado.

### 3.4 Veredicto por nivel

| Nivel | Veredicto | Motivo |
|---|---|---|
| Estratégico | **Utilizable con la salvedad del recuento** | `KJ-2` hace de 89 un techo |
| Operacional | **Utilizable** | Cadencia medida; canal de contacto conocido por tres proveedores |
| Táctico | **Mínimo** | Sólo la extorsión es observable (`O-9`) |
| Técnico | **No se emite** | Sin indicadores de ejecución |

---

# NIVEL ESTRATÉGICO

## E-1. Cifras y cronología

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `89` | Entradas, 07-08 a 19-10-2026 | **Techo, no medida** (`KJ-2`) |
| `22` | **Días con actividad en 74** | Hueco mediano de 3 días, máximo de 8 |
| `11` | Mayor día, el 2026-09-30 | 12 % del catálogo |
| `1,1 d` | Retraso mediano entre la fecha asignada y el descubrimiento | Clasificación: **nuevo contemporáneo** |
| `65 d` | **Silencio al 2026-12-23** | 8,1 veces su hueco máximo (`KJ-5`) |
| `69 / 89` | Entradas estadounidenses (78 %) | **Sólo 5 países** |
| `0` | Entradas latinoamericanas | `KJ-6` |
| `4` | **Entradas que son un solo grupo bancario** | `KJ-2` |
| `64 / 89` | Entradas con dominio utilizable (72 %) | — |
| `1` | Sitio de infraestructura, **en línea** | `KJ-4` |

| Mes de 2026 | 08 | 09 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| Entradas | 41 | 37 | 11 | 0 | 0 |

*Base: fecha de descubrimiento en ransomware.live.*

### E-1.1 Por qué cae el volcado del 30 de septiembre

La edición 1.0 leyó setenta y tres entradas en un solo día, con fechas de un mes antes, como un actor que abría escaparate con material acumulado. **La segunda fuente tenía 67 de sus entradas registradas antes de ese día** y once en él: 78 en total, coherente con las 73 que la primera cargó de golpe al empezar a mirar. El retraso de 27,8 días medía cuánto tardó en llegar el rastreador, no cuánto tardó en publicar el actor.

El método de clasificación no falla; falla aplicarlo a una sola fuente. Con el retraso de la segunda, 1,1 días, el mismo criterio de `CTI-2026-054` da **nuevo contemporáneo**.

### E-1.2 Cuánto pasa entre el incidente y la publicación

Argos sostiene que Storm publica unos 1,8 días después del ataque, y recomienda contar con ese plazo. **Es probable que la cifra salga del campo de fecha estimada del rastreador**, cuyo retraso medio aquí es de 1,5 días. DysruptionHub vio en el sitio una fecha de publicación un día anterior a su descubrimiento, así que ese campo parece reflejar cuándo se publicó y no cuándo se atacó.

Hay dos casos con fecha pública del incidente. En uno, la interrupción fue el 3 de agosto y la reclamación apareció el 7: **cuatro días**. En otro, el incidente fue el 6 o 7 de agosto y la reclamación lleva fecha del 23: **más de dos semanas**. Con dos casos no hay plazo típico que ofrecer.

## E-2. La inflación del recuento

Cuatro entradas corresponden a **un mismo grupo bancario estadounidense**: una nombra al grupo y las otras tres a cada uno de sus bancos.

**Qué apoya que sean un solo compromiso:**

- *American Banker* revisó la lista y escribió que las cuatro parecen referirse al mismo incidente.
- Tres comparten los dos primeros términos de la razón social. La descripción de la entrada del grupo nombra como filial a la entidad de la cuarta.
- Tres aparecieron el mismo día, el 18 de septiembre, y la del grupo el 27.

**Qué podría refutarlo:** el grupo no ha confirmado ni desmentido nada, y un grupo bancario puede tener sistemas segregados.

**Qué se corrige de la edición 1.0:** decía tres entradas publicadas el mismo día, el 30 de septiembre. Eran cuatro y las fechas eran otras. La cuarta no comparte nombre con las demás, y la comparación de razones sociales no podía encontrarla.

### E-2.1 Y por qué un solo caso ya cambia la cifra

Tres entradas de más sobre ochenta y nueve son el 3,4 %. Parece poco. Pero el hallazgo no es «el recuento está inflado un 3,4 %»: es que **el recuento es un techo cuya distancia al suelo no se puede medir desde fuera**.

En la fuente actual queda otra pareja casi idéntica, de manufactura, publicada los días 10 y 14 de agosto: los dos títulos comparten los dos primeros términos y uno añade sólo la forma genérica «Company». Es probable que sea la misma organización.

Esto conecta con dos hallazgos previos de la cartera y los completa:

- `CTI-2026-050` documentó un actor con **35 entradas y sólo 26 descripciones distintas**, con al menos cuatro víctimas listadas dos veces bajo dos nombres.
- `CTI-2026-056`, en este mismo lote, documentó el caso extremo opuesto: **429 de 432 entradas eran nombres de fichero**, de modo que decenas de entradas correspondían a una sola víctima.

**Los tres juntos dicen lo mismo con intensidades distintas: una entrada de sitio de filtración no es una víctima.** Y esa es la lección transferible de los tres expedientes.

## E-3. Relevancia regional: ninguna

| País | Entradas | Proporción |
|---|---|---|
| Estados Unidos | 69 | 78 % |
| Canadá | 10 | 11 % |
| Australia | 6 | 7 % |
| Alemania | 3 | 3 % |
| Reino Unido | 1 | 1 % |

Cinco países, cero entradas latinoamericanas, cero chilenas y **ninguna sin país**. La edición 1.0 tenía el 34 % sin etiquetar y no podía demostrar la ausencia; ahora el apoyo es mejor. También se leyeron las menciones a países de la región en las 89 descripciones: hay una, y corresponde a una empresa estadounidense.

India y Rumanía, que figuraban con una entrada cada una en la primera fuente, no aparecen en ésta. No se ha podido comprobar cuál acierta.

Sectores: Manufactura 18, Servicios financieros 17, Sanidad 15. Las cuatro entradas de `KJ-2` son financieras, así que ese sector baja a catorce organizaciones como máximo.

**Para Chile y la región: vigilancia de línea base.** No desplaza ninguna prioridad. Lo único trasladable es la vía de entrada de una de las brechas confirmadas, **un proveedor de servicios informáticos**, que no depende del país.

## E-4. Decisiones que este informe pide

1. **No usar la cifra de 89 en comparaciones de volumen sin la salvedad de `KJ-2`.** Es un techo.
2. **Aplicar la comprobación de similitud del `Anexo D` a los demás catálogos de la cartera.** Cuesta minutos y ya ha encontrado algo en tres actores distintos.
3. **Vigilar una reaparición con otro nombre**, por la dirección, el identificador de Tox o el texto de captación (`I-1`).
4. **Descartar el perfil original del actor** (`KJ-7`) y no mezclar sus datos con los de Storm-1175 ni Storm-0501 (`KJ-9`).

---

# NIVEL OPERACIONAL

## O-1. Identificación

| Campo | Valor | Procedencia |
|---|---|---|
| Nombre | Storm | Título de su propio sitio, «Storm Blog» |
| Primera entrada observada | **2026-08-07** | Medición propia. Ransomnews la fecha el 6 de agosto |
| Última entrada observada | **2026-10-19** | Medición propia; coinciden Argos y Ransomnews. **cti.fyi daba el 2026-11-12, no reverificable** |
| Clasificación de novedad | **Nuevo contemporáneo**, retraso mediano 1,1 d | Método de `CTI-2026-054` |
| Antigüedad declarada | **2021** | **Perfil de proveedor — descartada**: probable confusión con Storm-0501 (`KJ-7`) |
| Modelo | RaaS, reparto del 75 al 90 % | Anuncio del actor, leído por Check Point |
| Contacto | Tox | Argos, WatchGuard y Proven Data |
| Táctica declarada | **«Inflación de víctimas»** | Perfil de proveedor — **apoyada** por medición propia y Proven Data (`KJ-3`) |
| Sitios | **1, activo** | Medición propia |

**Advertencia sobre el nombre.** Hay al menos cinco cosas distintas con nombres parecidos:

| Nombre | Qué es | Relación con este actor |
|---|---|---|
| `Storm-NNNN` | Designación provisional de Microsoft para grupos sin nombre | **Ninguna** por el nombre |
| Storm-0501 | Afiliado de varios programas de ransomware, activo desde 2021 (MITRE `G1053`) | Ninguna conocida. **Origen probable del error de `KJ-7`** |
| Storm-1175 · StormEncryptor | Actor que Microsoft sitúa en China y su cifrador, desplegado desde el 02-08-2026 | **Sugerida por *American Banker*, sin prueba** (`KJ-9`) |
| Stormous | Grupo de extorsión activo desde 2022, que anunció su cierre el 01-07-2026 según ransomware.live | Ninguna, según Argos y Proven Data |
| StormStealer | Ladrón de credenciales vendido como servicio | Ninguna, según Proven Data |

Lo que sigue se refiere sólo al actor cuyo sitio se titula «Storm Blog».

## O-2. El catálogo

| Medición | ransomware.live, 23-12 | cti.fyi, 19-11 *(no reverificable)* |
|---|---|---|
| Con captura | 89 / 89 (100 %) | 86 / 86 (100 %) |
| **Con dominio utilizable** | **64 / 89 (72 %)** | 39 / 86 (45 %) |
| Con país | 89 / 89 (100 %) | 57 / 86 (66 %) |
| Con prensa asociada | 2 / 89 | — |

Los títulos son razones sociales y no dominios. Eso dificulta que una organización se reconozca y que se detecten los duplicados, de modo que **puede haber más de los encontrados**.

DysruptionHub describe una entrada tal como se veía en el sitio: fecha de publicación, plazo de cinco días, estado pendiente y veinte miniaturas como prueba, sin lista de ficheros. Proven Data habla de plazos de dos a tres semanas.

## O-3. Infraestructura y contacto

Una sola dirección, titulada «Storm Blog», en línea el 23 de diciembre de 2026 y origen de las 89 entradas:

```
yqhecvqtdvq6p7duqcgw2qca77spbgakxcoibtx6zpvfshltsbbbhfqd.onion
```

Check Point describe un sitio más elaborado de lo habitual, con mapa de víctimas, buscador, filtros por sector y vista previa de documentos.

**El canal de contacto está identificado.** Argos, WatchGuard y Proven Data publican el mismo identificador de Tox (`Anexo A.1`), y Argos indica que no hay portal de negociación ni correo. El anuncio que leyó Check Point ofrece a los afiliados gestión de conversaciones con la víctima, así que puede existir un canal que no se vea desde fuera.

## O-4. El silencio desde octubre

| Medida | Con la última entrada del 19-10 | Aceptando la del 12-11, no reverificable |
|---|---|---|
| Silencio al 2026-12-23 | **65 días** | 41 días |
| En unidades de su hueco máximo (8 días) | **8,1** | 5,1 |
| En unidades de su intervalo medio (3,5 días) | **18,7** | 11,8 |

Con las dos bases la conclusión es la misma: **el silencio es anómalo para este actor**. El descenso ya era visible, con 11 entradas en octubre tras 37 en septiembre. Argos lo da por debilitado desde el 18 de noviembre, y Proven Data no registra ninguna entrada en los treinta días anteriores al 21 de diciembre.

Contra el cese definitivo pesan dos hechos: el sitio responde y no se encontró noticia de detención, desmantelamiento ni sucesor. **Ransomnews lo clasifica como activo sólo porque el sitio responde.**

## O-5. Qué se sabe de la operación

| Elemento | Estado al 2026-12-23 |
|---|---|
| Programa de afiliados | **Apoyado.** Check Point leyó su anuncio: 75 % de inicio, 80 % y 90 % por encima de 750.000 dólares. Un corredor de accesos lo anunció antes de la primera víctima |
| Cifradores para Windows, Linux, ESXi y NAS | **Sólo anunciados.** Ninguna muestra analizada, según Proven Data y Argos |
| «Impulsado por IA» y «resistente a la cuántica» | **Publicidad.** Check Point no encontró prueba de uso de IA |
| Inflación de víctimas | **Apoyada** por la medición propia y por Proven Data |
| Robo de datos | **Apoyado**: documentos publicados, según Proven Data, y dos notificaciones de brecha de entidades de su lista |
| Acceso con credenciales robadas | **Indicio.** Argos y Proven Data señalan que cerca de un tercio de las víctimas tenía credenciales en registros de ladrones de información. No prueba que fuera la entrada |
| Antigüedad de 2021 y pivotes a la nube | **Descartados** para este actor (`O-5.1`) |
| «Muertes de espejo», umbrales de pago por sector | Sin apoyo en ninguna fuente nueva |

La edición 1.0 usaba el volcado y el goteo como indicio de que no había afiliados. **Ese razonamiento cae con `KJ-1`.**

**El caso con vía de entrada conocida pasa por un tercero.** El banco que confirmó la brecha la atribuye a una vulnerabilidad en su proveedor de informática. No dice qué producto, ni si hubo cifrado.

### O-5.1 La antigüedad de 2021

La ficha original afirmaba que el actor «surgió por primera vez en el submundo en 2021». Ninguna fuente nueva lo repite: Check Point, Argos y Proven Data sitúan su aparición en agosto de 2026.

La explicación más económica es una mezcla de expedientes. **Storm-0501 está activo desde 2021 según MITRE** y es conocido por moverse del entorno local a la nube. La ficha atribuía a este actor las dos cosas. No se puede demostrar, porque la ficha no cita sus fuentes y ya no es accesible, pero dos rasgos coincidentes pesan más que uno.

## O-6. Clasificación

Triaje de `CTI-2026-042` `Anexo D`: cumple **cuatro criterios de siete** *(tres en la edición 1.0)*. Tiene sitio de filtración con víctimas nombradas, tiene infraestructura propia activa, tiene continuidad temporal de diez semanas y **tiene canal de contacto conocido**, Tox. Falla en análisis primario con muestra, en víctima que le atribuya el ataque y en linaje verificable.

**Clase: marca con operación, con recuento inflado, cifrador no observado y actividad interrumpida.**

## O-7. Qué se ha revalidado y qué NO

<!-- cti:note type="warn" -->

> ⚠ **La revalidación del 23-12-2026 es parcial.** Se comprobaron todos los juicios; el que abría el informe resultó falso y cinco cambiaron. La caducidad se extiende sólo treinta días porque no se sabe si la operación continúa.

| Juicio | Estado al 23-12-2026 | Cómo |
|---|---|---|
| `KJ-1` · volcado inicial | **REFUTADO** | Efecto de la primera fuente. Cuatro fuentes fechan el inicio en agosto |
| `KJ-2` · grupo bancario repetido | **MODIFICADO** | Cuatro entradas y no tres. Apoyo externo de *American Banker* |
| `KJ-3` · inflación declarada | **MODIFICADO** | Se mantiene, y se añade que hay brechas confirmadas en su lista |
| `KJ-4` · sitio único | **MODIFICADO** | El sitio sigue; el contacto se resuelve: Tox |
| `KJ-5` · detención | **MODIFICADO** | La detención es de octubre, no de septiembre |
| `KJ-6` · sin relevancia regional | **REVALIDADO** | Reforzado: país en el 100 % de las entradas |
| `KJ-7` · antigüedad de 2021 | **MODIFICADO** | Explicación probable: confusión con Storm-0501 |

**Lo que NO se ha podido comprobar:** las cifras de cti.fyi y sus dos entradas del 12-11 (la API exige licencia); el informe completo de Check Point, del que sólo se leyó el resumen público; la publicación original de Microsoft sobre StormEncryptor, consultada por fuentes secundarias; y si el grupo bancario sufrió uno o varios incidentes.

## O-8. Hipótesis y pre-mortem

**H-1.** *Las cuatro entradas bancarias son un solo compromiso.* **Muy probable** *(80–95 %)*. Apoyo: `E-2`.

**H-2.** *Hay más duplicados sin detectar.* **Probable** *(55–80 %)*. Apoyo: una pareja más casi segura, y un caso que la comparación de nombres no vio.

**H-3.** *El catálogo del primer día era trabajo acumulado.* **RETIRADA**: no hubo tal volcado.

**H-4.** *No hay red de afiliados.* **Improbable** *(20–45 %)*; era posible. En contra: el anuncio de captación.

**H-5.** *La ficha original mezcla dos actores.* **Probable** *(55–80 %)*. Es `KJ-7`.

**H-6.** *Storm es Storm-1175.* **Improbable** *(20–45 %)*. Es `KJ-9`.

### Pre-mortem

*Si algo falla aquí, será `KJ-5`.* Una sola reclamación nueva lo invalida. El sitio en línea lo hace posible.

*El segundo modo de fallo es `KJ-9`.* Si Microsoft o un informe forense vinculan el sitio con Storm-1175, este expediente tendría que fundirse con aquel actor, y cambiarían la capacidad y el origen atribuidos.

## O-9. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Impacto | T1657 | Financial Theft | Extorsión con sitio de filtración, plazos y documentos como prueba. **Observado**: 89 entradas por medición propia; Proven Data y Argos asignan la técnica |
| Acceso inicial | T1078 | Valid Accounts | Credenciales de víctimas halladas en registros de ladrones de información en torno a un tercio de los casos. **Lo afirman** Argos y Proven Data como inferencia, no como hecho forense. Confianza baja |

**No hay base para más.** El cifrado (`T1486`) lo anuncia el actor y lo asigna Argos, pero nadie ha publicado una muestra ni una víctima lo ha confirmado, y se deja fuera.


---

## 14. Brechas de inteligencia y requisitos de colección

**G-1. No sabemos si el actor ha cesado, está en pausa o cambió de nombre.** El silencio es de 65 días (`KJ-5`).
→ **I-1. CUMPLIDO el 23-12-2026**, veinte días después de su fecha: el silencio es de 8,1 huecos máximos. **Nuevo disparador:** entrada nueva, caída del sitio o el identificador de Tox en otra marca. **Reevaluar el 2027-01-22.**

**G-2. Las cuatro entradas bancarias no están confirmadas por el grupo como un solo compromiso.**
→ **I-2. CUMPLIDO en parte el 23-12-2026:** *American Banker* acredita que los tres bancos son del grupo. Falta una notificación del grupo a un regulador.

**G-3. RESUELTA en 1.1. El canal de contacto es Tox**, según tres proveedores (`O-3`).
→ **I-3. CUMPLIDO el 23-12-2026** por fuente ajena, sin leer el sitio.

**G-4. La antigüedad de `KJ-7` tiene explicación probable, no demostrada.** El perfil original sigue sin deber usarse.
→ **I-4. CUMPLIDO el 23-12-2026:** existe, es Storm-0501 (`O-5.1`).

**G-5. No sabemos cuántos duplicados más hay** (`H-2`).
→ **I-5. CUMPLIDO el 23-12-2026** sobre ransomware.live: una entrada bancaria más y otra pareja sospechosa (`E-2`).

**G-6. No hay muestra del cifrador ni indicador de ejecución**, razón por la que no se emite nivel técnico.
→ **I-6.** Informe de incidente de una víctima, o muestra en repositorio público. Sin novedad.

**G-7. No está descartado que Storm y Storm-1175 sean el mismo actor** (`KJ-9`).
→ **I-7.** Una nota de rescate de StormEncryptor que remita al sitio o al identificador de Tox de `A.1`, o una atribución de Microsoft.

---

# ANEXOS

## Anexo A — Indicadores

### A.1 — Infraestructura

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `yqhecvqtdvq6p7duqcgw2qca77spbgakxcoibtx6zpvfshltsbbbhfqd.onion` | **Único sitio del actor, «Storm Blog», en línea al 2026-12-23.** Enlace de las 89 entradas | Alta | 90 días | Vigilancia |
| pattern | **Identificador de Tox `F9C46E2A5EF6FC962F20006C7114B47E558BBA660B6A90B2E840139BFFBB833686E37375D95D`** | Contacto de negociación. Lo publican Argos, WatchGuard y Proven Data. **Añadido en 1.1.** Proven Data lista otros dos que ninguna otra fuente repite | Moderada: tres fuentes, posible origen común | 90 días | **Búsqueda en notas de rescate y en otras marcas** |
| artefacto | **1 sola dirección, sin rotación, activa** | `O-3` | Alta | 90 días | Análisis |
| artefacto | **Sin portal de negociación observable** | La negociación va por Tox (`KJ-4`) | Moderada | 90 días | Análisis |
| artefacto | **Dirección sin prefijo legible** | A diferencia de krybit y safepay: **no cazable por patrón** | Alta | Sin caducidad | Análisis |

### A.2 — Patrones del catálogo

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| pattern | **Cuatro entradas correspondientes a un solo grupo empresarial: la matriz y sus tres bancos** | `KJ-2`. Los nombres **no se reproducen** (`§3.3`) | Alta para la observación, **moderada para la unicidad** | 90 días | **Tratar el recuento como techo** |
| pattern | **Catálogo con razones sociales y 72 % de dominios utilizables** | Dificulta la detección de duplicados y el reconocimiento por la víctima (`O-2`) | Alta | 90 días | Análisis |
| artefacto | **«85 % del catálogo publicado el primer día»: RETIRADO en 1.1** | Era un efecto del rastreador (`E-1.1`) | Alta | — | **No citar** |
| artefacto | **Antigüedad de 2021: descartada para este actor** | `KJ-7`. Probable confusión con Storm-0501 | Moderada | Sin caducidad | **No citar el perfil original** |
| artefacto | **Colisión de nombre con `Storm-NNNN`, Stormous, StormEncryptor y StormStealer** | `O-1` | Alta | Sin caducidad | **Comprobar identidad antes de corroborar** |

### A.3 — Victimología

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **89 entradas, de las que 4 son una organización** | ransomware.live, 23-12-2026. **Techo, no medida** (`E-2.1`) | Alta como recuento de entradas | 90 días | Medición con salvedad |
| cartera | **69 estadounidenses (78 %) · 5 países · ninguna sin país** | `E-3` | Alta como recuento | 90 días | Medición |
| cartera | **0 entradas latinoamericanas · 0 chilenas** | `KJ-6` | **Moderada**: país derivado | 90 días | Línea base |
| cartera | **17 entradas financieras, reducibles a 14 organizaciones** | El sector afectado por `KJ-2` | Moderada | 90 días | Análisis |
| cartera | **65 días sin publicar al 2026-12-23** | 8,1 veces su hueco máximo (`O-4`) | Alta como medida | **Reevaluar el 2027-01-22** | Vigilancia |

## Anexo B — Fuentes y valoración

| # | Fuente | Grado | Qué aportó | Salvedad |
|---|---|---|---|---|
| 1 | API de cti.fyi, entradas y ficha de grupo, 2026-11-19 | **Medición propia** sobre datos de proveedor. **No reverificable: exige licencia desde diciembre** | Las 86 entradas de la edición 1.0 | **Su cronología queda refutada** (`E-1.1`) |
| 2 | Ficha de perfil del grupo, misma fuente | **Proveedor, con indicio de redacción sintética** | La declaración de inflación de víctimas —**apoyada**— y la antigüedad de 2021 —**descartada**— | **No usar**: probable mezcla con Storm-0501 (`O-5.1`) |
| 3 | CTIWatch, ficha pública, 2026-11-19 | Proveedor, prosa generada automáticamente | 89 víctimas, cifra compatible con las 86 medidas. **Lista además un `Storm-3358` distinto** (`O-1`) | Defectos en `CTI-2026-054` `§O-8.2` |
| 4 | `CTI-2026-054` Anexo D | Propio | El correctivo 1 que clasifica `KJ-1`, y el correctivo 8 que obliga la advertencia de `O-1` | Emitido el mismo día |
| 5 | `CTI-2026-050` · `CTI-2026-056` | Propio | Los otros dos casos de «una entrada no es una víctima» que `E-2.1` reúne | — |
| 6 | `CTI-2026-058` Anexo D · `CTI-2026-048` Anexo D · `CTI-2026-042` Anexo D | Propio | El método del silencio de `O-4`, la escala de prueba y el triaje de `O-6` | — |
| 7 | ransomware.live, histórico por grupo y catálogo de grupos, 2026-12-23 | **Medición propia** sobre datos de rastreador | Las 89 entradas, la cadencia, el silencio, los países | País y sector son enriquecimiento; la fecha de ataque es estimada |
| 8 | [Check Point, *Storm Ransomware Is Scaling Fast*](https://blog.checkpoint.com/exposure-management/storm-ransomware-is-scaling-fast-and-selling-an-ai-powered-image/) | Proveedor. **Leído en original el resumen público**, no el informe completo | Programa de afiliados, sitio, desmentido de la IA | Interés comercial |
| 9 | [Argos Security, ficha de Storm](https://www.argos.security/threat-actors/storm), 18-11-2026 | Proveedor. **Leída en original** (alemán) | Cronología, Tox, silencio desde el 19-10 | El plazo de 1,8 días no mide lo que dice (`E-1.2`) |
| 10 | [Proven Data, *Storm Ransomware Threat Analysis*](https://www.provendata.com/blog/storm-ransomware) | Proveedor. **Leído en original** | Ausencia de muestra, inflación, colisión de nombres, 0 entradas en 30 días al 21-12 | Declara confianza baja en el acceso inicial. Cita investigadores sin nombrarlos |
| 11 | [*American Banker*, reproducido en Yahoo](https://www.yahoo.com/news/us/articles/ransomware-crew-claims-5-banks-120000114.html), 11-11-2026 | Prensa sectorial. **Leída en original** | Las cuatro entradas del grupo bancario, las dos brechas confirmadas y el vínculo sugerido con Storm-1175 | El vínculo se apoya en nombre y fechas |
| 12 | [DysruptionHub, ficha de Storm](https://dysruptionhub.com/incidents/threat-actors/storm/) · [WatchGuard](https://www.watchguard.com/wgrd-security-hub/ransomware-tracker/storm) · [Ransomnews](https://ransomnews.com/ransomtracker/group/storm/) | Rastreadores. **Leídas en original** | Detalle de una entrada, Tox, sitio en línea el 23-12 | Pueden compartir origen con la fuente 7 |
| 13 | [MITRE ATT&CK, Storm-0501 `G1053`](https://attack.mitre.org/groups/G1053) | Referencia. **Leída en original** | Actividad desde 2021 (`KJ-7`) | — |
| 14 | [ManageEngine, *StormEncryptor*](https://www.manageengine.com/malware-protection/adversaries/stormencryptor-ransomware.html) | Proveedor, secundaria. **Leída en original** | Contexto de `KJ-9` | No se leyó la publicación original de Microsoft |

## Anexo C — Léxico de probabilidad y confianza

ICD 203. **Casi con certeza** ≥99 % · **muy probable** 80–95 % · **probable** 55–80 % · **posible** 40–60 % · **improbable** 20–45 % · **muy improbable** 5–20 %. La **confianza** califica la base de prueba. Aquí: alta para los recuentos y la cadencia; **moderada para `KJ-2`** en cuanto a la unicidad del compromiso; **moderada para `KJ-6`** por ser país derivado; **moderada para `KJ-7`** por ser inferencia; **baja para `KJ-9`**.

## Anexo D — Cómo detectar que un catálogo cuenta la misma víctima varias veces

Procedimiento, diez minutos. Es el caso simétrico del `Anexo D` de `CTI-2026-056` —que detectaba catálogos contando **ficheros**— y aquí se trata de catálogos contando **filiales, marcas o divisiones**.

**Paso 1 — Si hay dominios, comparar dominios.** Es la vía limpia y la que no exige criterio: dos entradas con el mismo dominio son la misma organización. Sólo funciona si la cobertura de dominio es alta; aquí era del 45 % en la primera fuente y por eso hubo que ir al paso 2.

**Paso 2 — Comparar razones sociales por similitud textual.** Un umbral en torno al 0,6 de similitud de secuencias devuelve candidatos manejables. **Produce falsos positivos** —dos empresas de construcción con apellidos distintos salen emparejadas— y hay que resolverlos a mano.

**Paso 3 — Buscar los términos compartidos iniciales, no la similitud global.** Es el refinamiento que encontró el caso de este informe: tres entradas que comparten **los dos primeros términos** de la razón social y difieren en el resto son candidatas a matriz y filiales, aunque su similitud global sea baja. Un grupo empresarial nombra así a sus marcas.

**Paso 4 — Comprobar la fecha.** Varias entradas de la misma organización **publicadas el mismo día** apuntan a un compromiso contado varias veces. Publicadas con meses de diferencia, pueden ser compromisos distintos — o republicación, que es el caso de `CTI-2026-055`.

**Paso 5 — Resolver la titularidad de los dominios.** Es lo único que convierte la sospecha en hallazgo, y es la parte que este informe dejó en `I-2` por no poder completarla.

**Límite comprobado en 1.1.** El paso 3 encontró tres de las cuatro entradas del grupo y **no la cuarta, cuyo nombre no comparte ningún término distintivo**. La delataba la descripción de la entrada de la matriz, que enumera sus bancos. Conviene leerla siempre. Y el paso 4 dio aquí un falso apoyo: la fecha común era la de carga del rastreador.

> **El paso más productivo es el tercero y casi nadie lo hace**, porque la intuición lleva a buscar nombres parecidos y los nombres de un grupo empresarial **no se parecen: comparten prefijo**. «Banco X Group», «Banco X and Trust» y «Banco X Community» tienen similitud global baja entre sí y comparten los dos primeros términos.
>
> Y la conclusión que une este anexo con el de `CTI-2026-056`: **el recuento de entradas de un sitio de filtración es un techo en los dos sentidos** — infla cuando cuenta ficheros o filiales por separado, y nunca deshincha. Toda comparación de volumen entre actores que no haya pasado por estos dos filtros compara cosas distintas.

## Anexo E — Marcos de referencia empleados

ICD 203. Escala de Almirantazgo con los grados propios de la cartera. TLP 2.0 y PAP. Triaje de actor nuevo de `CTI-2026-042` `Anexo D`, con el criterio de contacto como discriminante — aquí respondido en 1.1: Tox. Correctivos 1 y 8 de `CTI-2026-054` `Anexo D`. Escala de prueba de ocho niveles de `CTI-2026-048` `Anexo D`. Método del silencio de `CTI-2026-058` `Anexo D`, paso 2. El mapa MITRE ATT&CK está en `O-9`, comprobado contra la versión 20.2, y se limita a dos filas. **No se emite nivel técnico.**

## Anexo F — Paquete legible por máquina

| Medición | Procedimiento |
|---|---|
| Entradas | `GET https://api.ransomware.live/v2/groupvictims/storm` |
| Infraestructura | `GET https://api.ransomware.live/v2/groups` → grupo `Storm` → `locations[]` |
| Cadencia y silencio | Agrupar `discovered[:10]`; diferencias entre días consecutivos |
| Retraso | Mediana de `discovered − attackdate` → **1,1 días** |
| Medición original *(exige licencia)* | `GET /api/v1/posts?group=Storm&since=2026-05-19&limit=500` en cti.fyi |
| **Detección de duplicados** | Similitud de secuencias entre pares de `post_title` con umbral 0,62, **más comparación de los dos primeros términos de cada razón social** (paso 3 del `Anexo D`) y **lectura de la descripción de la matriz** |
| Verificación | Titularidad de los dominios de las entradas emparejadas |

## Anexo G — Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.1** | **2026-12-23** | **Revalidación por caducidad.** Se vuelve a medir sobre ransomware.live (89 entradas) porque cti.fyi exige licencia, y se incorporan Check Point, Argos, Proven Data y *American Banker*. Se rehacen título, resumen, `E-1` a `E-3` y `O-1` a `O-5`; se añaden `O-7` y el mapa ATT&CK (`O-9`). **La caducidad se extiende treinta días, a 2027-01-22**, con revalidación parcial. Cumplidos `I-1`, `I-3`, `I-4`, `I-5` y, en parte, `I-2` | **`KJ-1` REFUTADO**: el volcado del primer día era del rastreador; el actor publica desde el 7 de agosto. `KJ-2` modificado: cuatro entradas y no tres. `KJ-3` modificado: infla, pero hay brechas confirmadas. `KJ-4` modificado: el contacto es Tox. `KJ-5` modificado: el parón es de octubre y dura 65 días. `KJ-6` revalidado. `KJ-7` modificado: probable confusión con Storm-0501. Nuevos `KJ-8` (programa de afiliados sin cifrador observado) y `KJ-9` (vínculo con Storm-1175, improbable) |
| 1.0 | 2026-11-19 | Emisión inicial. Incluye el volcado del primer día con retraso de 27,8 días y la clasificación «dudoso» (`KJ-1`), **la inflación del recuento con un grupo bancario contado tres veces** (`KJ-2`), **la primera vez en la cartera que una ficha de proveedor no corroborada acierta de forma comprobable** (`KJ-3`), la infraestructura más simple del lote (`KJ-4`), y la contradicción de antigüedad sin resolver (`KJ-7`) | — |

## Anexo H — Realimentación del consumidor

Este informe se corrige si se recibe: una reclamación posterior al 19 de octubre de 2026, o prueba de las dos del 12 de noviembre, que movería `KJ-5` (`I-1`); una notificación del grupo bancario que aclare si fue uno o varios incidentes (`I-2`); una muestra del cifrador o un informe de incidente, que permitiría el nivel técnico (`I-6`); una víctima latinoamericana, que invalidaría `KJ-6`; o una atribución que vincule el sitio con Storm-1175 (`I-7`).

El requisito más importante es **`I-1`**, porque de él depende que este actor siga mereciendo vigilancia.
