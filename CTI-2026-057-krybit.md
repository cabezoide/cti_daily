---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-057"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "México · Brasil · Guatemala · Colombia · Latinoamérica 17,3 %"
niveles: ["Estratégico", "Operacional", "Técnico"]
autor: "Célula CTI"
actor: "krybit · Krybit"
fecha: "2026-11-19"
caduca: "2027-01-22"
distribucion: "Operación de extorsión activa de abril a noviembre de 2026, con treinta y una reclamaciones latinoamericanas y ninguna chilena identificada, y sin publicaciones conocidas desde el 19-11-2026. No se reproduce ningún nombre de víctima: el catálogo está compuesto casi íntegramente por dominios de organización, y publicarlos equivaldría a amplificar la reclamación. Las cifras del 19-11-2026 proceden de una fuente que hoy exige licencia y no son reverificables. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-057

## Ciento setenta y nueve reclamaciones en siete meses, una de cada seis en Latinoamérica, y treinta y cuatro días de silencio

### Un rival le vació el panel en abril y siguió publicando siete meses más; sus sitios siguen en línea y toda su infraestructura conocida empieza por las mismas cinco letras

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-057` |
| Versión | 1.1 |
| Tipo | Perfil de operación de extorsión |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Fecha de emisión | 2026-11-19 |
| Caducidad | 2027-01-22 · **revalidación parcial**, véase `O-6` |
| Niveles | Estratégico · Operacional · Técnico |
| Actor | krybit · Krybit |
| Entradas | **179** entre el 03-04 y el 19-11-2026 (ransomware.live, 23-12-2026) · 154 en la medición original de cti.fyi |
| Dispersión | **58 países etiquetados** · 17,3 % Latinoamérica, corregido · **0 Chile** |
| Estado al 2026-12-23 | **34 días sin publicar**, con los 4 sitios en línea |
| Infraestructura | 5 direcciones distintas · **4 activas · las 5 empiezan por `krybi`** |
| Autor | Célula CTI |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** **(modificado en 1.1) Una de cada seis reclamaciones de krybit es latinoamericana: treinta y una de ciento setenta y nueve, el 17,3 %.** El reparto es **México siete, Brasil seis, Guatemala cuatro y Colombia tres**, con once más en ocho países. El juicio original decía veintitrés de 154 (14,9 %) con México en ocho, sobre otra fuente. La etiqueta de país de la fuente actual da 34, con México en trece y Brasil en ocho, **y no se sostiene al leer la descripción de cada entrada**: cuatro no son de la región, falta una que sí lo es y siete llevan el país latinoamericano equivocado. Valoramos **muy probable** *(80–95 %)* que la proporción regional esté entre el 15 y el 20 %. **Confianza: moderada**, porque las descripciones también son enriquecimiento y ninguna organización se verificó una a una. *Base:* medición propia sobre ransomware.live, 23-12-2026. *Consecuencia:* **una organización de la región debe buscar su propio dominio en este catálogo, y no fiarse del filtro por país** (`E-2`).

**KJ-2.** **(revalidado en 1.1, con una brecha) Sigue sin identificarse ni una víctima chilena.** Cero de 179 por etiqueta de país, cero por dominio `.cl` y cero por mención de Chile en la descripción, y las búsquedas abiertas de este actor con Chile no devuelven ninguna. Valoramos **probable** *(55–80 %)* que la ausencia sea real. **Confianza: moderada**: la fuente entrega las descripciones truncadas a unos 120 caracteres, y doce entradas quedan sin país asignado. *Base:* medición propia, 23-12-2026. *Consecuencia:* la prioridad chilena sigue siendo Qilin (`CTI-2026-015`); **krybit es prioridad regional y no nacional** (`E-2.1`).

**KJ-3.** **(revalidado en 1.1) Su catálogo se puede comprobar en minutos: 165 de 179 entradas (92 %) llevan un dominio utilizable y 176 (98 %) llevan captura.** En la medición original eran 148 y 154 de 154. Valoramos **casi con certeza** *(≥99 %)* los recuentos. **Confianza: alta para el recuento.** *Base:* medición propia sobre dos fuentes distintas. *Consecuencia:* **la reclamación es comprobable por la propia víctima**, porque el título de la entrada suele ser su dominio (`O-2`). Que haya captura no demuestra el compromiso.

**KJ-4.** **(modificado en 1.1) La dispersión geográfica es extrema y la explicación mejor apoyada es que ataca una red de afiliados, cada uno con sus propios accesos.** Son 58 países etiquetados para 179 entradas y ninguno supera el 8 %. El panel filtrado en abril contenía **cinco afiliados y dos administradores**, y Halcyon describe que el acceso inicial varía de un afiliado a otro, sin firma de entrada común ni CVE atribuida. Valoramos **probable** *(55–80 %)* que el patrón sea oportunista. **Confianza: moderada.** *Base:* medición propia y análisis de Halcyon sobre el panel. *Consecuencia:* **no hay una vulnerabilidad única que parchear contra este actor**; el juicio original dejaba abierta la hipótesis de un barrido de un solo servicio, que pierde peso (`E-3`).

**KJ-5.** **(modificado en 1.1) Las cinco direcciones conocidas de su infraestructura empiezan por `krybi`, y ése es el prefijo que hay que buscar.** Tres empiezan por `krybit`, una por `krybie` y **una quinta, hoy inactiva y ausente de la primera edición, por `krybiv`**: el patrón publicado entonces, `krybit` o `krybie`, no la habría encontrado. Las cuatro activas siguen en línea el 23-12-2026 y no ha aparecido ningún sitio suyo sin prefijo. Valoramos **casi con certeza** *(≥99 %)* la observación. **Confianza: alta.** *Base:* catálogo de grupos de ransomware.live y Ransomnews. *Consecuencia:* **quien tenga desplegada la búsqueda anterior debe acortarla a `krybi`** (`X-1`).

**KJ-6.** **(REFUTADO en 1.1) No publica en tandas separadas por semanas: publica casi cada dos o tres días, y entre el ataque y la publicación pueden pasar sólo unos días.** El juicio original contaba catorce días de actividad y una tanda de 45 entradas. Otra fuente que observó el mismo periodo registra **setenta y tres días de actividad en 231**, intervalo mediano de dos días y un máximo diario de catorce: las tandas grandes eran cargas acumuladas del primer rastreador. En dos casos con fecha del incidente publicada por la prensa, la reclamación apareció **a los dos días y en torno a una semana**. Valoramos **muy probable** *(80–95 %)* que la cadencia real sea continua. **Confianza: alta para la cadencia, baja para el intervalo**, que descansa en dos casos. *Base:* medición propia y prensa. *Consecuencia:* **no se debe contar con «semanas de margen» tras la exfiltración** (`O-3`).

**KJ-7.** **(modificado en 1.1) El rival `0APT` sí le reventó el panel, el 13 de abril de 2026, y lo publicado describe la operación por dentro.** La primera edición lo daba por posible, con confianza baja. Lo documentan con material del propio panel Halcyon y Ransom-ISAC: **dos administradores, cinco afiliados, veinte negociaciones en curso, rescates de 40.000 a 100.000 dólares y cinco carteras de Bitcoin sin un solo movimiento**, con las credenciales guardadas sin cifrar. Krybit respondió al día siguiente tomando el sitio del rival. Valoramos **casi con certeza** *(≥99 %)* que ocurrió. **Confianza: alta.** *Base:* Halcyon, 2026, y Ransom-ISAC, 14-04-2026, leídos en original. *Consecuencia:* **el modelo de afiliados 80/20 deja de ser una declaración sin apoyo**, y una filtración de esa magnitud no lo detuvo (`O-5`).

**KJ-8.** **Lleva treinta y cuatro días sin publicar, el silencio más largo de su historia, y no hay base para darlo por terminado.** La última entrada conocida es del 19-11-2026 en dos rastreadores. Su hueco máximo anterior era de veinte días y el intervalo medio, de 3,2: son **1,7 veces su máximo y 10,6 veces su media**. El ritmo ya venía bajando —36 entradas en agosto, 34 en septiembre, 15 en octubre y 11 en noviembre—. En contra del cese: **los cuatro sitios responden el 23-12-2026** y no se encontró detención, desmantelamiento ni cambio de marca. Valoramos **posible** *(40–60 %)* que sea una pausa y no el final. **Confianza: baja.** *Base:* medición propia, 23-12-2026. *Consecuencia:* **mantener la vigilancia, y no leer el silencio como desaparición** (`O-3.1`).

**KJ-9.** **Existe un cifrador real y funcional, que los antivirus clasifican como derivado de Babuk.** PCrisk ejecutó una muestra subida a VirusTotal: añade `.KRYBIT` a los ficheros y deja `RECOVER-README.txt`, que remite a un chat en Tor. Halcyon publica el mismo SHA-256. Valoramos **muy probable** *(80–95 %)* el parentesco con el código filtrado de Babuk, que descansa en nombres de detección y no en un análisis de código publicado. **Confianza: alta para la muestra, moderada para el linaje.** *Base:* PCrisk y Halcyon, leídos en original. *Consecuencia:* **la extensión, la nota y el hash dejan de ser meras declaraciones** (`X-2`).

---

## 2. Resumen ejecutivo

Krybit es una operación de extorsión con afiliados que apareció a finales de marzo de 2026 y publicó **179 reclamaciones** entre el 3 de abril y el 19 de noviembre. Importa a una organización latinoamericana y, por ahora, poco a una chilena.

**Treinta y una de esas reclamaciones (17,3 %) son de la región**: México siete, Brasil seis, Guatemala cuatro, Colombia tres y once más en otros ocho países. No se ha identificado ninguna chilena. El país que asigna el rastreador no es fiable por sí solo: doce entradas relativas a la región están mal o sin etiquetar, y Colombia no aparecería en absoluto.

En abril un grupo rival, `0APT`, le vació el panel de administración. Lo publicado muestra dos administradores, cinco afiliados, veinte negociaciones abiertas y rescates de entre 40.000 y 100.000 dólares, sin ningún pago visible. **Aquello no lo detuvo**: siguió publicando otros siete meses. El cifrador existe, hay muestra pública, y los antivirus lo emparentan con Babuk.

**La primera edición se equivocó en un punto que afecta a la respuesta.** Afirmaba que el actor publica en tandas y que entre el compromiso y la publicación hay semanas de margen. Las tandas eran del rastreador. El actor publicaba cada dos o tres días, y en los dos casos con fecha conocida del incidente la reclamación llegó entre dos días y una semana después.

**Desde el 19 de noviembre no se conoce ninguna reclamación nueva.** Treinta y cuatro días es más que cualquier pausa anterior suya, pero sus cuatro sitios siguen en línea y no consta ninguna acción policial. No se puede decidir entre pausa y cierre.

Para la búsqueda de infraestructura, el prefijo correcto es `krybi`. La edición anterior daba uno más largo que deja fuera una quinta dirección.


---

## 3. Alcance y limitaciones

### 3.1 Base de la medición

**La medición vigente es la del 23 de diciembre de 2026** sobre el histórico por grupo de ransomware.live: 179 entradas, del 03-04 al 19-11-2026. Es reproducible con `Anexo F`.

La edición 1.0 midió 154 entradas en la API de cti.fyi, con descubrimiento posterior al 19 de mayo. **Esa API exige hoy licencia (HTTP 401) y aquellas cifras no son reverificables.** Son dos fuentes distintas: que una dé 154 y la otra 179 no es crecimiento del actor. Desde el 19 de mayo la segunda registra 151, de modo que en volumen coinciden; en lo que discrepan es en las fechas (`O-3`).

### 3.2 Límites

- **Los campos de país y sector son enriquecimiento derivado, no observación.** Cobertura del 93 % para país (166 de 179) en la fuente actual. **La etiqueta falla en al menos doce entradas relativas a la región** (`E-2`); las de otras regiones no se han revisado.
- **No se leyó el sitio de filtración.** Sin acceso a la red oscura en este entorno.
- **Casi ninguna víctima se ha pronunciado.** Cuatro entradas de la fuente llevan referencia de prensa o comunicado sobre un incidente en la organización. Que hubiera incidente no prueba por sí solo que fuera obra de este actor.
- **El perfil del actor, sin corroborar en la edición 1.0, lo está hoy en lo principal** por Halcyon, Ransom-ISAC y PCrisk (`O-1`).
- **Una segunda fuente consultada el mismo día da cifras incompatibles y no se usa.** CTIWatch atribuye a este actor 183 víctimas en su cabecera y 78 en la prosa de la misma página, lo clasifica como motivado por espionaje —siendo un RaaS con reparto de ingresos— y declara su última actividad en abril de 2026, cuando hay entradas del 19 de noviembre. Los defectos están documentados en `CTI-2026-054` `§O-8.2`.

### 3.3 Higiene

**No se reproduce ningún nombre ni dominio de víctima.** Es una decisión con coste: el catálogo de este actor está formado casi íntegramente por dominios, lo que haría muy fácil ilustrar el informe con ejemplos. Publicarlos amplificaría la reclamación de un adversario sobre organizaciones que no han confirmado nada. Es la regla de la serie desde `CTI-2026-048`.

### 3.4 Veredicto por nivel

| Nivel | Veredicto | Motivo |
|---|---|---|
| Estratégico | **Utilizable** | Victimología con cobertura de país del 93 %, corregida para la región |
| Operacional | **Utilizable** | Cadencia e infraestructura medidas |
| Táctico | **Parcial** | Impacto y extorsión documentados; la intrusión depende del afiliado y sólo hay descripciones genéricas |
| Técnico | **Parcial** | Infraestructura, patrón de caza, un hash, extensión y nota; sin análisis de código publicado |

---

# NIVEL ESTRATÉGICO

## E-1. Cifras

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `179` | Entradas, 03-04 a 19-11-2026 | ransomware.live, 23-12-2026. Incluye una dedicada al rival `0APT` y al menos una organización repetida |
| `58` | **Países etiquetados** | **Ninguno supera el 8 %** |
| `31` | **Entradas latinoamericanas (17,3 %)** | Corregidas leyendo la descripción; la etiqueta da 34 |
| `0` | **Víctimas chilenas identificadas** | Por país, dominio y descripción (`KJ-2`) |
| `165 / 179` | Entradas con dominio utilizable (92 %) | `KJ-3` |
| `176 / 179` | Entradas con captura (98 %) | — |
| `73` | **Días con actividad en 231** | Publicación continua (`KJ-6`) |
| `14` | Mayor día, el 2026-09-01 | 8 % del catálogo |
| `34 d` | **Silencio al 2026-12-23** | 1,7 veces su hueco máximo anterior (`KJ-8`) |
| `4 / 5` | Direcciones activas, **las cinco con prefijo `krybi`** | `KJ-5` |

## E-2. Relevancia regional

| País | Etiqueta de la fuente | Corregido por descripción |
|---|---|---|
| **México** | 13 | **7** |
| **Brasil** | 8 | **6** |
| Guatemala | 3 | **4** |
| **Colombia** | **0** | **3** |
| Argentina · Bolivia · República Dominicana | 2 cada uno | 2 cada uno |
| Perú | 2 | 1 |
| Haití · Paraguay | 1 cada uno | 1 cada uno |
| Panamá · El Salvador | **0** | **1 cada uno** |
| **Total** | **34** | **31 (17,3 %)** |

**La etiqueta de país es un campo de enriquecimiento y aquí falla de forma apreciable.** Se leyó la descripción de las 34 entradas etiquetadas en la región y se buscaron menciones de la región en las otras 145. Resultado: cuatro etiquetadas como México o Brasil son organizaciones de Tailandia, Vietnam, Marruecos y España; una guatemalteca no tenía país; y siete tenían un país latinoamericano equivocado. **Quien filtre por Colombia no verá ninguna de las tres colombianas.**

La edición 1.0 daba 23 de 154 (14,9 %) y México con ocho, sobre otra fuente. No fue posible repetir la corrección sobre aquellos datos. La comparación con los otros actores del lote de noviembre se retira por el mismo motivo: usaba las etiquetas sin corregir.

**Lo que hace accionable este dato es que va unido a `KJ-3`.** Una organización de la región no necesita interpretar nada: el título de la entrada suele ser un dominio y basta buscar el propio.

### E-2.1 La ausencia chilena

Cero de 179. Se comprobó de tres maneras: ninguna entrada etiquetada como Chile, ningún dominio `.cl` y ninguna mención de Chile en las descripciones. Las búsquedas abiertas del actor con Chile tampoco devuelven nada.

**La comprobación tiene un límite:** las descripciones llegan truncadas a unos 120 caracteres, y doce entradas siguen sin país. Si alguna fuera chilena sin decirlo en su primera frase, no se vería.

La prioridad chilena no cambia: `CTI-2026-015` sitúa a Qilin como el actor con más víctimas en el país. Krybit es prioridad regional y no nacional.

## E-3. Lo que la dispersión dice del método

| País, según la etiqueta de la fuente | Entradas | Proporción |
|---|---|---|
| México | 13 (**7 corregidas**) | 7,3 % |
| India | 12 | 6,7 % |
| Alemania | 10 | 5,6 % |
| Francia | 9 | 5,0 % |
| Brasil | 8 (**6 corregidas**) | 4,5 % |
| Estados Unidos | 7 | 3,9 % |
| Tailandia | 6 | 3,4 % |
| Otros 51 países | 101 | 56 % |
| Sin país | 13 | 7,3 % |

Los sectores siguen el mismo patrón: Servicios profesionales 29, Tecnología 25, Comercio minorista 19, Manufactura 15 y Sanidad 15. Ninguno pasa del 16 %.

**La edición 1.0 dejaba dos explicaciones abiertas**: el barrido de un servicio expuesto o la compra de accesos a granel. El panel filtrado añade una tercera, mejor apoyada: **varios afiliados en paralelo, cada uno con sus propios accesos**. Halcyon y Picus coinciden en que el operador aporta el cifrador y el panel, y el afiliado, la intrusión; y en que no se le ha atribuido ninguna CVE, con dato de mayo de 2026.

La consecuencia es incómoda: no hay una puerta concreta que cerrar. Fortra y Derp.ca mencionan credenciales robadas y servicios remotos como vías habituales, sin publicar un caso.

## E-4. Decisiones que este informe pide

1. **Para una organización latinoamericana, y en particular mexicana: comprobar el propio dominio en este catálogo.** Coste: minutos, gracias a `KJ-3`. **Buscar por dominio y no por país** (`E-2`).
2. **Acortar a `krybi` el patrón de prefijo de `X-1` en la vigilancia de infraestructura.** El anterior deja fuera una dirección conocida.
3. **No reasignar prioridad chilena.** `KJ-2` es explícito y Qilin sigue siendo el actor relevante en Chile.
4. **Revisar los planes de respuesta que cuenten con semanas de margen.** `KJ-6` queda refutado: la reclamación puede llegar a los pocos días.

---

# NIVEL OPERACIONAL

## O-1. Identificación

| Campo | Valor | Procedencia |
|---|---|---|
| Nombre | krybit · Krybit · KryBit | Prefijo de sus propias direcciones |
| Aparición | Finales de marzo de 2026 | Halcyon: el panel registra actividad desde el 28-03-2026 |
| Primera entrada observada | **2026-04-03** | Medición propia. La edición 1.0 decía 28 de mayo, que era el inicio de la observación de su fuente |
| Última entrada observada | **2026-11-19** | Medición propia; coincide Ransomnews |
| Linaje | Derivado de Babuk | Nombres de detección antivirus (PCrisk, Halcyon). Sin análisis de código publicado |
| Modelo | RaaS, reparto 80/20 con afiliados | **Corroborado** por el panel filtrado (Halcyon) |
| Operadores en abril | 2 administradores, 5 afiliados | Panel filtrado (Halcyon) |
| Plataformas | Windows, Linux, VMware ESXi, almacenamiento en red | Halcyon y Picus. La muestra pública es de Windows |
| Extensión | `.KRYBIT` | **Observada en muestra** (PCrisk) |
| Nota | `RECOVER-README.txt` | **Observada en muestra** (PCrisk) |
| Contacto | Chat en Tor con identificador; Tox para operadores | PCrisk y Halcyon |
| Rescates | 40.000 a 100.000 dólares | Panel filtrado (Halcyon) |
| Sitios | 5 direcciones · **4 activas** | Medición propia y Ransomnews, 23-12-2026 |

Seis registros figuran en la fuente porque uno es la misma dirección mal transcrita, sin el sufijo.

## O-2. El catálogo, y por qué es verificable

| Medición | ransomware.live, 23-12 | cti.fyi, 19-11 *(no reverificable)* |
|---|---|---|
| Entradas con dominio | **165 / 179 (92 %)** | 148 / 154 (96 %) |
| Entradas con captura | **176 / 179 (98 %)** | 154 / 154 (100 %) |
| Entradas con país | 166 / 179 (93 %) | 128 / 154 (83 %) |
| Entradas con prensa asociada | 4 / 179 | 0 |

Aplicando la **escala de prueba de ocho niveles** de `CTI-2026-048` `Anexo D`, este catálogo se sitúa de forma consistente en los niveles medios: tiene nombre identificable y verificable por el afectado (dominio), tiene captura de pantalla —nivel 3, el que según aquel informe **engaña más**—, y carece de muestra de ficheros. Cuatro entradas tienen referencia de prensa en la fuente actual.

**La combinación de dominio y captura es lo que lo hace útil.** Una captura sin nombre no se puede comprobar; un nombre sin captura no demuestra acceso. Las dos juntas permiten a la víctima decidir en minutos si la reclamación la señala a ella, aunque no si es cierta.

## O-3. Cadencia: publicación continua, no tandas

| Mes de 2026 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| Entradas | 23 | 15 | 20 | 25 | 36 | 34 | 15 | 11 | 0 |

*Base: fecha de descubrimiento en ransomware.live.* Setenta y tres días con actividad en 231, intervalo mediano de dos días y medio de 3,2.

**La edición 1.0 describía catorce días de actividad en 175 y una tanda de 45 entradas el 25 de julio.** La segunda fuente vio el mismo periodo —143 entradas desde el 28 de mayo— repartido en **cuarenta y nueve días**, y no registra nada el 25 de julio. La lectura más económica es que el primer rastreador visitaba el sitio cada varias semanas y cargaba de golpe lo acumulado. **Las tandas eran suyas, no del adversario.**

**El retraso de 11,1 días cae por la misma razón.** Medía cuánto tardaba aquel rastreador en pasar. En la fuente actual el campo equivalente tampoco sirve: en 154 de 179 entradas la fecha de ataque se escribió a menos de dos minutos de la de descubrimiento, de modo que es una copia.

Lo único que fecha el intervalo son los incidentes con fecha pública independiente, y son dos. En uno, la organización comunicó una avería del 15 de junio y la reclamación apareció el 17. En otro, la organización informó de un ataque «durante la semana pasada» el mismo día en que apareció la reclamación.

> **No hay base para prometer semanas de margen.** Dos casos no son una distribución, y ambos son de organizaciones que hicieron público el incidente. Pero bastan para que un plan de respuesta no dependa de ese margen.

### O-3.1 El silencio desde el 19 de noviembre

| Medida | Valor |
|---|---|
| Silencio al 2026-12-23 | **34 días** |
| Hueco máximo anterior | 20 días (del 4 al 24 de octubre) |
| Silencio en unidades de su hueco máximo | **1,7** |
| Silencio en unidades de su intervalo medio | **10,6** |
| Sitios en línea el 2026-12-23 | **4 de 4** (Ransomnews) |

El silencio es anómalo para este actor y viene tras dos meses de descenso. Contra el cese pesan los sitios en línea y la falta de cualquier noticia de detención, desmantelamiento o cambio de marca. **No se decide.** Una entrada nueva cerraría la cuestión.

## O-4. Clasificación

Triaje de `CTI-2026-042` `Anexo D`: cumple **seis criterios de siete** *(cinco en la edición 1.0)*. Tiene sitio de filtración con víctimas nombradas y verificables, tiene infraestructura propia con cuatro sitios activos, tiene continuidad temporal de casi ocho meses medidos, tiene linaje apoyado en detecciones antivirus, tiene un modelo de afiliados acreditado por su propio panel y tiene muestra pública ejecutada por un tercero. Falla en víctima que le atribuya públicamente el ataque.

**Clase: marca con operación.**

## O-5. El panel filtrado de abril

| Fecha | Hecho | Fuente |
|---|---|---|
| 2026-03-28 a 04-12 | Periodo que cubren los datos del panel | Halcyon |
| 2026-04-13 | `0APT` accede al panel de administración y lo publica | Halcyon · Ransom-ISAC |
| 2026-04-14 | Krybit accede al servidor de `0APT` y desfigura su sitio | Halcyon · Ransom-ISAC |
| 2026-04-16 | Krybit publica 17 ficheros del rival | Ransom-ISAC |

Lo que el panel enseña y no se podía saber desde fuera: **veinte víctimas en negociación**, entre 10 y 250 GB sustraídos a cada una, y **cinco carteras de Bitcoin reutilizadas entre afiliados y sin ningún movimiento**. Es decir, ningún pago visible en las dos primeras semanas. No dice nada de lo que ocurriera después.

Halcyon anticipó entonces que ambas operaciones tendrían que reconstruirse o cambiar de nombre. **No ocurrió con krybit**, que publicó más de 150 reclamaciones después de aquello bajo la misma marca y con las mismas direcciones.

## O-6. Qué se ha revalidado y qué NO

<!-- cti:note type="warn" -->

> ⚠ **La revalidación del 23-12-2026 es parcial.** Se comprobaron todos los juicios; uno resultó falso y cuatro cambiaron. La caducidad se extiende sólo treinta días porque el estado del actor es incierto.

| Juicio | Estado al 23-12-2026 | Cómo |
|---|---|---|
| `KJ-1` · relevancia latinoamericana | **MODIFICADO** | El sentido se mantiene y la cifra pasa a 31 de 179. Descripción leída entrada por entrada |
| `KJ-2` · ausencia chilena | **REVALIDADO** | Tres comprobaciones y búsqueda abierta, con descripciones truncadas |
| `KJ-3` · catálogo verificable | **REVALIDADO** | Recontado en otra fuente |
| `KJ-4` · dispersión y método | **MODIFICADO** | La dispersión se confirma; la causa mejor apoyada son los afiliados |
| `KJ-5` · prefijo legible | **MODIFICADO** | Sigue vigente, con patrón más corto: `krybi` |
| `KJ-6` · tandas y semanas de margen | **REFUTADO** | Era un efecto de la primera fuente |
| `KJ-7` · panel comprometido | **MODIFICADO** | De posible a confirmado, con dos fuentes primarias |

**Lo que NO se ha podido comprobar:** las cifras de cti.fyi del 19-11 (la API exige licencia); la titularidad de ninguna entrada latinoamericana contra la organización (`I-2`); el linaje Babuk por análisis de código; y si hubo publicaciones posteriores al 19-11 que los dos rastreadores no vieran. Los perfiles de SOCRadar, Cyble y Barricade devolvieron error 403 y no se leyeron.

## O-7. Hipótesis y pre-mortem

**H-1.** *El acceso se obtiene por barrido de un único servicio expuesto.* **Improbable** *(20–45 %)*; era probable en la edición 1.0. En contra: varios afiliados con accesos propios y ninguna CVE atribuida.

**H-2.** *La ausencia de víctimas chilenas es real.* **Probable** *(55–80 %)*. En contra: doce entradas sin país y descripciones truncadas.

**H-3.** *El reparto 80/20 con afiliados es cierto.* **Muy probable** *(80–95 %)*. Apoyo: el panel filtrado.

**H-4.** *El silencio desde noviembre es el final de la marca.* **Posible** *(40–60 %)*. Es la otra mitad de `KJ-8`.

### Pre-mortem

*Si algo falla aquí, será `KJ-8`.* Una sola reclamación nueva lo invalida, y el periodo navideño puede explicar parte del silencio.

*El segundo modo de fallo es `KJ-1`.* La corrección se apoya en descripciones generadas por la fuente, que también pueden errar, y no se verificó ninguna organización. Es `I-2`.

*El tercero es `KJ-5`.* Si el actor genera direcciones aleatorias, el patrón deja de servir **sin aviso**.


---

# NIVEL TÉCNICO

## X-1. El prefijo legible como indicador de caza

Las cuatro direcciones activas y, en último lugar, la quinta, inactiva:

```
krybitxdpxohsmjooeb3gbgpmdddreh6mnflzac6bnezz74b7yje67yd.onion
krybitx3fh5krdnhegyp2ob3lhizsaiadturtio3ginf7it5gsdgu2yd.onion
krybitqsdzwmhnitvwuhvsntfgf2wrhxveyxroxpc44c6gkft2cqldyd.onion
krybieodq754vlwufrsuxaswxb5zpxyibaawmed2jaduoz2e5m56hmid.onion
krybivdln3oc3twbin4budgznzq7dmcolldnsx455lspxxe23b56y5qd.onion
```

Tres empiezan por `krybit`, una por `krybie` y una por `krybiv`. **Lo común a las cinco es `krybi`.** La quinta llevaba por título «KRYBit | Leaks» y no figuraba en la edición 1.0, que por eso publicó un patrón demasiado estrecho.

### X-1.1 Por qué esto es un indicador y no una curiosidad

Una dirección de servicio oculto versión 3 es la codificación de una clave pública Ed25519. **No se puede elegir el texto**: se generan pares de claves hasta que la codificación empiece por la cadena deseada. El coste crece exponencialmente con la longitud del prefijo, y cinco o seis caracteres significativos es un objetivo que requiere trabajo deliberado pero perfectamente alcanzable con herramientas públicas.

De ahí se siguen tres cosas:

1. **El actor invirtió cómputo en ser reconocible.** Eso tiene sentido en un negocio donde la víctima debe encontrar el sitio correcto y donde la suplantación por terceros —un sitio falso que recoja los pagos— es un riesgo real.
2. **Las variantes `krybie` y `krybiv` apuntan a que a veces buscó cinco letras y no seis.** Cada letra menos divide el trabajo por treinta y dos, y la sexta queda al azar. La edición 1.0 lo atribuía a un error; con dos casos, el ahorro de cómputo lo explica mejor.
3. **Y lo que el actor paga por ello: es cazable.** Cualquier dirección nueva que empiece por `krybi` es candidata a infraestructura suya **antes de que publique una sola víctima**.

### X-1.2 El contraste, que confirma que es una decisión

`BrainCipher` tiene **cincuenta y cuatro direcciones registradas y ninguna con prefijo legible** (`CTI-2026-056` `§O-3.2`). `dragonforce` tiene veinte, de las que tres sí llevan prefijo `dragonfor`/`dragongo` y diecisiete no (`CTI-2026-061`). Son decisiones distintas sobre el mismo problema, y el hecho de que coexistan demuestra que **no es una propiedad de la tecnología sino una elección del operador**.

## X-2. Artefactos del cifrador

| Elemento | Estado | Utilidad |
|---|---|---|
| Muestra de Windows, SHA-256 en `A.2` | **Publicada por Halcyon y enlazada por PCrisk** | Bloqueo y búsqueda retrospectiva. Cada compilación por víctima puede cambiar el hash |
| Detecciones `Filecoder.Babyk`, `Babuk` | ESET, Microsoft y Combo Cleaner, según PCrisk | Una alerta de familia Babuk puede ser este actor u otros muchos con el mismo código |
| Extensión `.KRYBIT` | **Observada en muestra** | Posterior al cifrado: confirma, no previene |
| Nota `RECOVER-README.txt` | **Observada en muestra** | Igual |
| Cifradores para Linux, ESXi y NAS | Descritos por Halcyon a partir del panel | Sin muestra pública localizada |
| Exfiltración de 10 a 250 GB antes del cifrado | **Panel filtrado (Halcyon)** | **Lo único con valor preventivo**, y es genérico |

**El control que más rinde es el último y no es específico de este actor:** alertar de salidas de decenas a centenares de gigabytes hacia destinos no habituales.

## X-3. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Impacto | T1486 | Data Encrypted for Impact | Cifra los ficheros y añade `.KRYBIT`. **Lo observó** PCrisk en una muestra; Halcyon asigna la técnica |
| Impacto | T1657 | Financial Theft | Doble extorsión con sitio de filtración y rescates de 40.000 a 100.000 dólares. **Lo afirma** Halcyon sobre el panel; las 179 entradas son medición propia |
| Exfiltración | T1567 | Exfiltration Over Web Service | Entre 10 y 250 GB por víctima antes de cifrar. El volumen sale del panel; **la técnica concreta la asigna Halcyon** y no se ha publicado el canal |
| Mando y control | T1573 | Encrypted Channel | Contacto con la víctima y sitio de filtración sobre servicios ocultos de Tor. **Lo asigna** Halcyon. Describe la negociación, no un implante |
| Impacto | T1490 | Inhibit System Recovery | Borrado de instantáneas de volumen. **Lo afirman** Fortra, Smarttech247 y Derp.ca, sin publicar evidencia. Confianza baja |
| Acceso inicial | T1078 | Valid Accounts | Credenciales robadas. **Lo afirman** Fortra, Smarttech247 y Derp.ca como vía habitual, sin caso documentado. Confianza baja |

**No hay base para más.** Derp.ca lista otras diez técnicas sin fuente ni procedimiento, y no se incorporan. La intrusión la ejecuta cada afiliado, de modo que dos incidentes pueden no parecerse.


---

## 14. Brechas de inteligencia y requisitos de colección

**G-1. RESUELTA en 1.1. El compromiso del panel está corroborado** (`KJ-7`, `O-5`).
→ **I-1.** Buscar publicaciones de investigadores que citen datos internos de este actor o del rival nombrado. **CUMPLIDO el 23-12-2026** con los análisis de Halcyon y Ransom-ISAC.

**G-2. Ninguna de las treinta y una entradas latinoamericanas está verificada contra la organización**, y el país es enriquecimiento derivado.
→ **I-2.** Verificar los dominios de las entradas mexicanas y brasileñas: existencia, titularidad y, si es posible, confirmación. **Pendiente y vencido**: en 1.1 sólo se contrastó la descripción de la fuente.

**G-3. No hay ni un vector de acceso observado**, más allá de menciones genéricas a credenciales robadas (`X-3`).
→ **I-3.** Informe de incidente de cualquier víctima, o coincidencia de un producto expuesto en varias.

**G-4. Hay muestra y hash, pero ningún análisis de código publicado**, ni muestra localizada para Linux, ESXi o NAS.
→ **I-4.** **CUMPLIDO en parte el 23-12-2026** (`KJ-9`). Queda buscar un análisis del cifrador.

**G-5. No sabemos si el prefijo legible seguirá usándose.** De ello depende `X-1`.
→ **I-5.** Vigilancia del patrón, y reevaluación si aparece un sitio suyo sin prefijo.

**G-6. Las cifras de CTIWatch son incompatibles entre sí** (183 / 78). ransomware.live da 179 y Ransomnews 181, y las dos fechan la última entrada el mismo día.
→ **I-6. CUMPLIDO en parte el 23-12-2026:** contrastado el total y la cadencia, no entrada por entrada.

**G-7. No sabemos si la operación sigue viva** tras 34 días de silencio (`KJ-8`).
→ **I-7.** Cualquier entrada nueva, caída de los cuatro sitios o anuncio de cierre. **Reevaluar el 2027-01-22.**

---

# ANEXOS

## Anexo A — Indicadores

### A.1 — Infraestructura

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `krybitqsdzwmhnitvwuhvsntfgf2wrhxveyxroxpc44c6gkft2cqldyd.onion` | **Activo al 2026-12-23.** Enlace de 160 de las 179 entradas | Alta | 90 días | Vigilancia |
| domain | `krybitx3fh5krdnhegyp2ob3lhizsaiadturtio3ginf7it5gsdgu2yd.onion` | Activo al 2026-12-23. Enlace de 4 entradas | Alta | 90 días | Vigilancia |
| domain | `krybitxdpxohsmjooeb3gbgpmdddreh6mnflzac6bnezz74b7yje67yd.onion` | Activo al 2026-12-23. Enlace de 14 entradas. Es la dirección que publican Halcyon y Picus | Alta | 90 días | Vigilancia |
| domain | `krybieodq754vlwufrsuxaswxb5zpxyibaawmed2jaduoz2e5m56hmid.onion` | Activo al 2026-12-23. Enlace de 1 entrada. **Prefijo `krybie`, no `krybit`** | Alta | 90 días | Vigilancia |
| domain | `krybivdln3oc3twbin4budgznzq7dmcolldnsx455lspxxe23b56y5qd.onion` | **Inactivo. Añadido en 1.1.** Prefijo `krybiv` | Moderada: sólo en el catálogo de ransomware.live | 90 días | Vigilancia |
| pattern | **Dirección de servicio oculto v3 con prefijo `krybi`** | **El indicador de caza del informe** (`X-1`), **corregido en 1.1**: antes era `krybit` o `krybie`. Un prefijo legible exige cómputo deliberado y hace al actor localizable **antes** de que publique víctimas | **Alta como método** | **Hasta que aparezca un sitio suyo sin prefijo** (`I-5`) | **Búsqueda proactiva de infraestructura** |

### A.2 — Cifrador y comprobables por la víctima

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| sha256 | `dab06e47581b87c21699bb1126b7cb2370cf86d069ad25b9b86cff8e450d7e29` | Cifrador de Krybit para Windows. Publicado por Halcyon y enlazado por PCrisk. **Añadido en 1.1** | Alta | 90 días | Bloqueo y retrohunt |
| pattern | **Extensión de fichero `.KRYBIT`** | **Observada en muestra** por PCrisk. Comprobable en el propio sistema de ficheros. **Posterior al cifrado: no es detección** | Alta | 90 días | **Comprobación por la víctima** |
| filename | `RECOVER-README.txt` | Nota de rescate, **observada en muestra** por PCrisk. Misma salvedad | Alta | 90 días | Comprobación por la víctima |
| pattern | **Entrada de sitio de filtración cuyo título es el dominio de la organización** | 165 de 179 (92 %). **El patrón que hace este catálogo comprobable en minutos** (`KJ-3`) | Alta | 90 días | **Comprobación por la víctima** |
| pattern | **Salida de datos de 10 a 250 GB previa al cifrado** | Procede del panel filtrado (Halcyon). **El único control con valor preventivo del expediente**, y es genérico (`X-2`) | Moderada como control | Sin caducidad | **Alerta, con independencia de este actor** |

### A.3 — Victimología

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **179 entradas · 92 % con dominio · 98 % con captura · 93 % con país** | ransomware.live, 23-12-2026 (`O-2`) | Alta como recuento | 90 días | Medición |
| cartera | **31 entradas latinoamericanas (17,3 %): México 7, Brasil 6, Guatemala 4, Colombia 3** | Corregidas por descripción; la etiqueta de la fuente da 34 (`KJ-1`) | **Moderada** | 90 días | **Comprobación por dominio si opera en la región** |
| cartera | **0 víctimas chilenas identificadas de 179** | Por país, dominio y descripción (`KJ-2`) | Moderada | 90 días | **No reasignar prioridad chilena** |
| cartera | **58 países etiquetados, ninguno por encima del 8 %** | `E-3` | Alta como recuento de etiquetas | 90 días | Análisis |
| cartera | **73 días de actividad en 231 · máximo diario 14** | Publicación continua. **Sustituye a «14 días en 175 y tanda de 45», refutado** (`O-3`) | Alta | 90 días | Análisis |
| cartera | **34 días de silencio al 2026-12-23** | 1,7 veces su hueco máximo (`KJ-8`) | Alta como medida | **Reevaluar el 2027-01-22** | Vigilancia |
| artefacto | **Una segunda fuente da 183 y 78 víctimas en la misma página** | `§3.2`. **No se usa ninguna de las dos** | Alta como observación | — | — |

## Anexo B — Fuentes y valoración

| # | Fuente | Grado | Qué aportó | Salvedad |
|---|---|---|---|---|
| 1 | API de cti.fyi, entradas y ficha de grupo, 2026-11-19 | **Medición propia** sobre datos de proveedor. **No reverificable: exige licencia desde diciembre** | Las 154 entradas de la edición 1.0. **Su cadencia queda refutada** | Evaluada en `CTI-2026-054`, con ocho defectos. Los campos de país y sector son **enriquecimiento derivado** |
| 2 | Ficha de perfil del grupo, misma fuente | **Proveedor, con indicio de redacción sintética** | El linaje Babuk, el reparto 80/20, las plataformas, la extensión, la nota y el compromiso del panel | **Corroborada en 1.1 por las fuentes 8 a 10** en todos esos puntos |
| 3 | CTIWatch, ficha pública del actor, 2026-11-19 | Proveedor, **prosa generada automáticamente** | **Nada utilizable.** Se consigna como contraste negativo en `§3.2` | **183 frente a 78 víctimas en la misma página**, motivación clasificada como espionaje, última actividad en abril con entradas en noviembre |
| 4 | `CTI-2026-015` | Propio | La comparación chilena de `KJ-2`: 20 de 30 víctimas chilenas son de Qilin | — |
| 5 | `CTI-2026-048` Anexo D | Propio | La escala de prueba de ocho niveles aplicada en `O-2` | — |
| 6 | `CTI-2026-042` Anexo D | Propio | El triaje de `O-4` | — |
| 7 | ransomware.live, histórico por grupo y catálogo de grupos, 2026-12-23 | **Medición propia** sobre datos de rastreador | Las 179 entradas, la cadencia, el silencio, la quinta dirección | País y descripción son enriquecimiento; la fecha de ataque es copia de la de ingesta en 154 de 179 |
| 8 | [Halcyon, *0APT vs. KryBit*](https://www.halcyon.ai/ransomware-research-reports/0apt-vs-krybit-ransomware-actors-list-opposing-operators-as-victims) y [ficha del grupo](https://www.halcyon.ai/threat-group/krybit) | Proveedor, sobre material del panel. **Leídas en original** | Panel, afiliados, rescates, carteras, hash, técnicas | Interés comercial. Datos del panel hasta abril; ficha hasta mayo |
| 9 | [Ransom-ISAC, *0APT Hacked – And Then Got Hacked Back*](https://ransom-isac.org/blog/0apt-hacked-back/), 14-04-2026 | Comunidad de respuesta. **Leída en original** | Cronología del doble compromiso, con capturas del panel | — |
| 10 | [PCrisk, *KRYBIT ransomware*](https://www.pcrisk.com/removal-guides/35210-krybit-ransomware) | Proveedor, con ejecución de muestra. **Leída en original** | Extensión, nota, detecciones antivirus | Sitio orientado a vender desinfección; consejos genéricos |
| 11 | [Picus](https://www.picussecurity.com/resource/blog/how-krybit-ransomware-works-and-how-to-test-your-defenses), 31-08-2026 · [Fortra](https://www.fortra.com/blog/krybit-ransomware-what-you-need-know) · [Smarttech247](https://www.smarttech247.com/blog-posts/six-ransomware-groups-that-emerged-in-2026) · [Derp.ca](https://www.derp.ca/ransomware/krybit/) | Proveedor, en buena parte derivados de Halcyon. **Leídas en original** | Vías de acceso genéricas y borrado de instantáneas | **No son confirmaciones independientes** del panel |
| 12 | [Ransomnews, ficha de Krybit](https://ransomnews.com/ransomtracker/group/krybit/), 2026-12-23 | Rastreador. **Leída en original** | 181 entradas, última el 19-11-2026, 4 de 4 sitios en línea | Puede compartir origen con la fuente 7 |
| 13 | Dos medios de prensa de los países afectados, 19-06-2026 y 19-07-2026 | Prensa. **Leídas en original** | Las dos fechas de incidente de `O-3` | **No se enlazan**: sus direcciones nombran a las organizaciones. No atribuyen el ataque a krybit en lo leído |

## Anexo C — Léxico de probabilidad y confianza

ICD 203. **Casi con certeza** ≥99 % · **muy probable** 80–95 % · **probable** 55–80 % · **posible** 40–60 % · **improbable** 20–45 % · **muy improbable** 5–20 %. La **confianza** califica la base de prueba con independencia de la probabilidad. En este informe los recuentos llevan confianza alta; **todo juicio que dependa del campo de país lleva confianza moderada** por ser enriquecimiento derivado; los elementos observados en muestra o en el panel filtrado llevan confianza alta.

## Anexo D — Cuándo un prefijo legible es un indicador aprovechable

Procedimiento para decidir si la infraestructura de un actor es cazable por patrón. Coste: cinco minutos.

**Paso 1 — Listar las direcciones conocidas y mirar los primeros caracteres.** Si dos o más comparten un prefijo de cuatro o más caracteres que además es pronunciable o relacionado con el nombre del actor, hay candidato.

**Paso 2 — Descartar la coincidencia.** Una dirección v3 tiene 56 caracteres de un alfabeto de 32. Que dos direcciones compartan seis caracteres iniciales por azar es, en la práctica, imposible. **Un prefijo compartido no es casualidad: es generación dirigida.**

**Paso 3 — Medir la longitud útil del prefijo.** Cuanto más largo, más específico el patrón y menos falsos positivos — pero también más fácil de abandonar por el actor. **Entre cinco y siete caracteres es el intervalo aprovechable.** Aquí cinco, comunes a las cinco direcciones conocidas; la edición 1.0 dijo seis por no conocer la quinta.

**Paso 4 — Comprobar si el actor lo usa en toda su infraestructura o sólo en la cara pública.** Si el portal de negociación o el almacenamiento no llevan prefijo, el patrón sólo encuentra el sitio de filtración. **Es la limitación más frecuente**, y aquí los cuatro activos lo llevan.

**Paso 5 — Fijar la condición de caducidad explícita.** Un patrón de prefijo deja de funcionar **sin aviso** en cuanto el actor cambia de práctica, y una vigilancia que dependa de él dará falsa tranquilidad. La caducidad no es una fecha: es **la aparición del primer sitio sin prefijo**.

> **El paso que más se olvida es el quinto, y es el que distingue un indicador de una trampa.** Los otros cuatro dicen si el patrón funciona hoy; el quinto dice cómo sabrás que ha dejado de funcionar. Sin él, la ausencia de resultados se lee como ausencia de actividad — que es el mismo error que la trampa del valor por omisión de `CTI-2026-044` `§O-2.2`, cometido con otra herramienta.

## Anexo E — Marcos de referencia empleados

ICD 203. Escala de Almirantazgo con los grados propios de la cartera. TLP 2.0 y PAP. Triaje de actor nuevo de `CTI-2026-042` `Anexo D`. Escala de prueba de ocho niveles de `CTI-2026-048` `Anexo D`. Especificación de servicios ocultos versión 3 de Tor para `X-1`. El mapa MITRE ATT&CK está en `X-3`, comprobado contra la versión 20.2.

## Anexo F — Paquete legible por máquina

| Medición | Procedimiento |
|---|---|
| Entradas | `GET https://api.ransomware.live/v2/groupvictims/krybit` |
| Infraestructura | `GET https://api.ransomware.live/v2/groups` → grupo `krybit` → `locations[]` |
| Latinoamérica | Leer `description` de cada entrada etiquetada en la región y buscar menciones de la región en las demás. **No basta con `country`** |
| Chile | `country = CL`, dominio terminado en `.cl` y mención en `description` |
| Cadencia y silencio | Agrupar `discovered[:10]`; diferencias entre días consecutivos |
| Copia de fecha | `discovered − attackdate` en segundos: menos de 120 en 154 de 179 |
| Medición original *(exige licencia)* | `GET /api/v1/posts?group=krybit&since=2026-05-19&limit=500` en cti.fyi |

## Anexo G — Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.1** | **2026-12-23** | **Revalidación por caducidad.** Se vuelve a medir sobre ransomware.live (179 entradas) porque cti.fyi exige licencia, y se incorporan los análisis de Halcyon, Ransom-ISAC y PCrisk. Se añaden `O-3.1`, `O-5`, `O-6` y el mapa ATT&CK (`X-3`), un hash y una quinta dirección. **La caducidad se extiende treinta días, a 2027-01-22**: se revalidó el juicio principal y la mayoría de los demás, y el estado del actor es incierto. Quedan cumplidos `I-1` y, en parte, `I-4` e `I-6`; `I-2` sigue pendiente | **`KJ-6` REFUTADO**: las tandas y las «semanas de margen» eran efecto del rastreador. `KJ-1` modificado: 31 de 179 (17,3 %), con México en 7. `KJ-4` modificado: la dispersión se explica mejor por los afiliados. `KJ-5` modificado: el patrón es `krybi`. `KJ-7` pasa de posible a confirmado. `KJ-2` y `KJ-3` revalidados. Nuevos `KJ-8` (silencio de 34 días) y `KJ-9` (muestra real) |
| 1.0 | 2026-11-19 | Emisión inicial. Incluye la proporción latinoamericana más alta del lote (`KJ-1`), la ausencia chilena como dato (`KJ-2`), el patrón de caza por prefijo (`KJ-5`, `X-1`) y el método del `Anexo D` | — |

## Anexo H — Realimentación del consumidor

Este informe se corrige si se recibe: una reclamación posterior al 19 de noviembre de 2026, que cerraría `KJ-8` (`I-7`); verificación de cualquiera de las entradas latinoamericanas contra la organización, que elevaría `KJ-1` (`I-2`); una víctima chilena, que invalidaría `KJ-2`; un informe de incidente con vector de acceso (`I-3`); un análisis del cifrador (`I-4`); o un sitio suyo sin el prefijo `krybi`, que caducaría el indicador de `X-1` (`I-5`).

El requisito pendiente más importante es **`I-2`**, porque `KJ-1` es el que una organización de la región usará para decidir.
