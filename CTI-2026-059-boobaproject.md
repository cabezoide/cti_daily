---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-059"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "Estados Unidos 70 % · México 2 · Brasil 1 · República Dominicana 1 · España 2 · 0 chilenas"
niveles: ["Estratégico", "Operacional"]
autor: "Célula CTI"
actor: "Booba Project"
fecha: "2026-11-19"
caduca: "2027-01-22"
distribucion: "Revalidado el 2026-12-23 (v1.1) sobre ransomware.live; las cifras de cti.fyi no son reverificables porque esa fuente exige hoy licencia. ADVERTENCIA DE CONTENIDO: el 19-11-2026 el catálogo de este actor incluía entradas cuyo título es el nombre de un documento de identidad de una persona física concreta. Este informe documenta el patrón y NO reproduce ninguno de esos títulos, ni nombres de víctima, ni nombres de persona. Es la regla de CTI-2026-049 aplicada a un actor que la hace necesaria. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-059

## La mitad de su catálogo es sanidad y administración pública, y su cifrador ya se ha visto actuar en una red real

### Marca aparecida en junio de 2026 y activa en diciembre: 28 entradas nuevas en un mes, sin víctimas chilenas y sin muestra pública

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-059` |
| Versión | 1.1 — 2026-12-23 |
| Tipo | Perfil de operación de extorsión |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Fecha de emisión | 2026-11-19 |
| Caducidad | 2027-01-22 |
| Niveles | Estratégico · Operacional |
| Actor | Booba Project · Booba Team · Booba · `CL-CRI-1316` en Unit 42 |
| Entradas | **98** en ransomware.live al 2026-12-23 · 129 en la medición original de cti.fyi, que probablemente contaba también los almacenes (`E-6.1`) |
| Concentración sectorial | **Sanidad 30 + Administración 20 = 51 % de 98** |
| Clasificación de novedad | **Marca nueva**; su relación con Frag es una hipótesis de confianza baja (`KJ-3`) |
| Infraestructura | 4 sitios · **3 activos** al 2026-12-23 · funcionalmente separados |
| Autor | Célula CTI |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1 (modificado en 1.1).** **La mitad de su catálogo es sanidad y administración pública, y la proporción se mantiene un mes después y en otra fuente.** De 98 entradas en ransomware.live, 30 son de sanidad y 20 de administración: el 51 %. Con educación, que suma 13, llegan al 64 %. En las 28 entradas posteriores a la emisión la proporción es la misma, 14 de 28. Unit 42 cifra también la sanidad en torno al 30 %. Valoramos **casi con certeza** *(≥99 %)* la concentración en el catálogo publicado. **Confianza: alta.** *Base:* medición propia del 23 de diciembre, y consulta del sitio web de las 30 entidades sanitarias: 17 muestran contenido sanitario inequívoco y las 13 restantes no ofrecieron texto suficiente para comprobarlo (`E-6.1`). *Consecuencia:* una filtración suya daña a **terceros que no son la víctima** —pacientes, administrados, estudiantes— (`E-2`).

**KJ-2.** **El 19 de noviembre su catálogo incluía entradas cuyo título era el nombre de un documento de identidad de una persona física concreta.** Eran cuatro títulos con forma de nombre de fichero, y varios correspondían a documentos personales. Valoramos **casi con certeza** *(≥99 %)* la observación de ese día. **Confianza: alta para la observación original.** *Base:* medición propia sobre cti.fyi. *Estado:* **NO REVALIDADO en 1.1**: esa fuente exige hoy licencia, y ransomware.live no recoge ningún título con forma de fichero, lo que no prueba que se retiraran. *Consecuencia, que se mantiene:* **no se reproduce ninguno de esos títulos**, y para una organización sanitaria o pública lo expuesto puede ser la identidad de personas individuales (`E-3`).

**KJ-3 (modificado en 1.1).** **La marca es nueva, pero no sabemos si lo son quienes la operan, y el retraso de cero días que usamos como prueba no probaba nada.** Unit 42 la observa por primera vez a finales de junio de 2026 y sitúa la primera intrusión el 28 de mayo, según la notificación de una víctima. Dos proveedores la describen como probable cambio de marca de **Frag**, que dejó de publicar en junio de 2025; ProvenData revisó esa hipótesis y la deja en confianza baja, porque se apoya en el estilo del sitio y no en una comparación de cifradores. Valoramos **muy probable** *(80–95 %)* que la marca naciera a mediados de 2026 y **posible** *(40–60 %)*, sin poder afinar más, que haya continuidad con una operación anterior. **Confianza: moderada para la fecha, baja para la continuidad.** *Base:* Unit 42 y ProvenData, coherentes con nuestra medición. *Corrección:* el retraso cero sale de un campo que el rastreador rellena por omisión, y el 6 de julio es **el día en que el rastreador dio de alta al grupo**, no su estreno (`E-6.2`).

**KJ-4.** **El 19 de noviembre, cuarenta y cinco de 129 entradas llevaban marca de revisión, la proporción más alta del lote.** Valoramos **casi con certeza** *(≥99 %)* aquel recuento. **Confianza: alta para el recuento original, baja para atribuirlo al actor.** *Base:* medición propia sobre un campo que sólo ofrece cti.fyi. *Estado:* **NO REVALIDADO en 1.1, y debilitado**: otras fechas de esa fuente resultaron ser del rastreador, y la marca de revisión puede serlo también. Hay un caso independiente de cambio real: ProvenData documenta que en octubre una entrada desapareció y otra ocupó su lugar con la misma marca de tiempo y el mismo volumen. *Consecuencia:* que una entrada desaparezca no prueba que los datos se borraran, y conviene repetir la comprobación (`O-4`).

**KJ-5 (modificado en 1.1).** **Su infraestructura sigue separada por función y hoy está más completa que en noviembre: tres de sus cuatro servicios responden, incluida la sala de negociación.** Son el sitio de filtración, «Booba Chat» y un almacén; el almacén original sigue caído. Valoramos **casi con certeza** *(≥99 %)* el estado declarado por el rastreador. **Confianza: alta.** *Base:* catálogo de grupos de ransomware.live del 23 de diciembre; ProvenData publica los mismos cuatro servicios. *Consecuencia:* hay portal de negociación, luego **hay operación y no una herramienta suelta**, según el triaje de `CTI-2026-042` (`O-3`).

**KJ-6 (modificado en 1.1).** **Sigue sin víctimas chilenas, y su presencia latinoamericana es baja: cuatro entradas de 98.** Son dos mexicanas, una brasileña y una dominicana; una de las mexicanas es sanitaria, la brasileña es de administración pública y la dominicana es posterior a la emisión. Estados Unidos concentra el 70 %. Valoramos **muy probable** *(80–95 %)* que no haya ninguna entrada chilena en el catálogo visible. **Confianza: moderada**, porque el país es enriquecimiento de la fuente y falta en una entrada. *Base:* medición propia y búsqueda web por actor, Chile y 2026. *Consecuencia:* **vigilancia y no prioridad** para una organización chilena; la prioridad sigue siendo Qilin por `CTI-2026-015` (`E-4`).

**KJ-7 (modificado en 1.1).** **No hay señal pública de programa de afiliados ni de canal de Telegram, y el vector de acceso sigue sin confirmarse en ningún caso.** Unit 42 y ProvenData informan de que no hay reclutamiento, foros ni Telegram ligados al grupo, lo que **contradice los anuncios por Telegram** del perfil que citaba la versión 1.0. Unit 42 atribuye el acceso a credenciales de *infostealer*, RDP expuesto y VPN comprometida; ProvenData advierte que ninguna víctima lo ha confirmado. Valoramos **probable** *(55–80 %)* la ausencia de un programa abierto de afiliados y **posible** *(40–60 %)* el vector de credenciales sustraídas. **Confianza: baja.** *Base:* los dos proveedores, leídos en original. **La cadencia ya no se usa como apoyo**: era un artefacto de la fuente (`E-6.2`). *En contra:* ThreatDown encuentra este cifrador en el 44 % de sus casos recientes y su analista lo achaca a su facilidad de uso, algo más propio de varias manos que de un grupo cerrado. *Consecuencia:* rotar credenciales expuestas y retirar RDP de internet, que valen con independencia de este actor (`O-5`).

**KJ-8 (nuevo en 1.1).** **Su cifrador está observado en funcionamiento por un proveedor con telemetría propia, y entró por la parte de la red que gestionaba un tercero.** ThreatDown describe un caso de noviembre en la costa este de Estados Unidos: el ataque se preparó en una planta de agua administrada por otro proveedor y pasó a la red del gobierno local. Un equipo sin agente cifraba a otros a través de la red. El equipo de respuesta aisló 48 máquinas y tres ya estaban cifradas, con ficheros renombrados a `.booba`. Valoramos **casi con certeza** *(≥99 %)* que el cifrado existe y no es sólo amenaza. **Confianza: alta para el cifrado, moderada para el resto**, porque es un solo caso y el proveedor no tuvo acceso forense a la planta. *Base:* ThreatDown, leído en original; WaterISAC lo difunde sin añadir evidencia propia. *Consecuencia:* **el control es saber dónde termina la cobertura de detección y segmentar frente a redes de terceros**, sobre todo en municipios y servicios sanitarios con proveedores compartidos (`E-6.3`).

---

## 2. Resumen ejecutivo

Booba Project es una marca de extorsión y cifrado que apareció a finales de junio de 2026 y sigue activa: su última entrada es del 17 de diciembre. ransomware.live le registra **98 entradas**, 28 de ellas posteriores a la emisión de este informe.

**Lo que lo distingue es a quién afecta.** La mitad de su catálogo es sanidad y administración pública (30 y 20 de 98), y con educación llega al 64 %. La proporción no ha cambiado en el último mes y Unit 42 publica una cifra de sanidad equivalente. Cuando el afectado es un hospital o un ayuntamiento, **los datos expuestos son de las personas a las que atiende**. En noviembre su catálogo incluía incluso títulos que eran nombres de documentos de identidad de personas concretas. Este informe no los reproduce, y hoy no hemos podido comprobar si siguen publicados.

**Lo nuevo es que ya hay evidencia técnica, aunque poca.** ThreatDown contuvo en noviembre un ataque con este cifrador, que saltó desde una planta de agua gestionada por un tercero a la red del gobierno local que la supervisa. Unit 42 publicó su perfil el 14 de diciembre, con el nombre `CL-CRI-1316`. Se conocen la extensión `.booba`, la nota `booba.txt` y dos correos de contacto. **No hemos encontrado muestra, hash ni dirección de mando y control publicados, y no hay descifrador público.**

**Tres afirmaciones de la versión 1.0 no se sostienen.** El retraso de cero días no demuestra que el actor sea nuevo. Los anuncios por Telegram los contradicen los dos proveedores que tratan el asunto. Y el volumen «de 50 a 70 GB por caso» no describe un caso típico: la mediana declarada en el propio sitio es de 22 GB.

**Para Latinoamérica el riesgo directo es bajo.** Hay dos entradas mexicanas, una brasileña y una dominicana. **Ninguna chilena.** Para una organización chilena es vigilancia, no prioridad, con una salvedad: el caso de ThreatDown muestra que se puede llegar a la víctima a través de la red de un tercero, y eso no depende de la geografía.

---

## 3. Alcance y limitaciones

### 3.1 Base de la medición

> **Desde v1.1 hay dos bases y no se mezclan.** Los juicios de `§1`, el resumen y
> `E-6` usan **ransomware.live al 2026-12-23** (98 entradas). Las secciones `E-1` a
> `E-5`, `O-1` a `O-6` y los apartados A.2 y A.3 conservan la medición original
> sobre **cti.fyi al 2026-11-19** (129 entradas), hoy no reverificable y con
> **fechas que eran de carga del rastreador**. Donde difieran, manda `E-6`.

Las 129 entradas y los 4 sitios proceden de la API de cti.fyi consultada el 19 de noviembre de 2026. Reproducible con `Anexo F`.

### 3.2 Límites

- **El sector y el país son enriquecimiento derivado.** Cobertura del 74 % en ambos. `KJ-1` y `KJ-6` heredan ese límite, y `KJ-1` es el juicio principal del informe.
- **No se sabe qué registra el campo de revisión.** Es la brecha `G-4` de `CTI-2026-054` y limita `KJ-4` a la medición, sin interpretación.
- **No se leyó el sitio de filtración.** Sin acceso a Tor en este entorno.
- **Ninguna víctima ha nombrado a este actor.** ProvenData cuenta cinco organizaciones del catálogo que han reconocido un incidente, tres de ellas con *ransomware*; el vínculo procede sólo del sitio del actor (v1.1).
- **El perfil del actor citado en v1.0 no se sostiene en dos puntos**: Telegram y el volumen típico (`KJ-7`, `E-6.1`).
- **No se cuantificó el número exacto de entradas con datos de persona física**, por la razón de `§3.3`: hacerlo con precisión habría exigido examinar y clasificar títulos que contienen esos datos. Se documenta el patrón y su existencia, no su recuento fino.

### 3.3 Higiene, que en este expediente es la decisión principal

**No se reproduce:** ningún nombre de organización víctima, ningún dominio, ningún nombre de persona física, y **ningún título de entrada que sea el nombre de un documento personal**.

La regla procede de `CTI-2026-049`, donde la cartera se encontró con un actor cuya palanca de extorsión era el titular de la empresa como persona física —con identificación fiscal, domicilio y teléfono particular— y decidió documentar el mecanismo sin reproducir ni un dato, ni censurado.

**Aquí la razón es más fuerte.** En aquel caso el afectado era el dueño de la organización atacada. En éste, con el 48 % del catálogo en sanidad y administración pública, los afectados son **pacientes y administrados**: personas que no son la víctima corporativa, que no tomaron ninguna decisión sobre la seguridad de sus datos, y que no pueden hacer nada al respecto. Reproducir aquí el nombre de una tarjeta de identificación individual añadiría una exposición permanente en un documento de difusión libre, sobre alguien que ya está expuesto por decisión de un adversario.

Y conviene nombrar la tensión, porque existe: **no publicar el dato reduce la verificabilidad de este informe.** Un lector no puede comprobar `KJ-2` por sí mismo con lo que aquí se publica. Se acepta ese coste. El procedimiento del `Anexo F` permite a cualquiera con acceso a la fuente reproducir la observación sin que este documento sea el vehículo de la exposición.

### 3.4 Veredicto por nivel

| Nivel | Veredicto | Motivo |
|---|---|---|
| Estratégico | **Utilizable** | Concentración sectorial medida en dos fuentes |
| Operacional | **Utilizable en parte** (v1.1) | Infraestructura comprobada; la cadencia y las revisiones originales no se sostienen (`E-6.2`) |
| Táctico | **Utilizable con cautela** (v1.1) | Seis técnicas: el cifrado observado en respuesta a incidente, la extorsión en su propio sitio y el resto declarado por proveedor (`T-1`) |
| Técnico | **No se emite** | Sólo extensión, nota y correos (apartado A.4); sin muestra ni hash |

---

# NIVEL ESTRATÉGICO

## E-1. Cifras

> **Medición del 2026-11-19 sobre cti.fyi, no reverificable.** Lo vigente está en
> `E-6`.

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `129` | Entradas en la ventana | Noveno del semestre |
| `39` | **Entradas de sanidad (30 %)** | Primer sector |
| `23` | **Administración y sector público (18 %)** | Segundo sector |
| `48 %` | **Sanidad + administración** | **La concentración sectorial más alta del lote** |
| `56 %` | Añadiendo educación | Servicios esenciales y públicos |
| `72 / 129` | Entradas estadounidenses (56 %) | Sólo **14 países** |
| `3` | Entradas latinoamericanas (2,3 %) | **0 chilenas** |
| `129 / 129` | Entradas con captura | 100 % |
| `45 / 129` | **Entradas revisadas (35 %)** | **Media del semestre: 16,3 %** |
| `0,0 d` | Retraso mediano declarado→visto | **No prueba novedad** (`E-6.2`) |
| `4 / 2` | Sitios registrados / activos | **Separados por función** |

## E-2. La concentración sectorial, y por qué importa más que un número

> **Medición del 2026-11-19 sobre cti.fyi.** La comparación con cuatro actores del
> lote se repitió en `E-6.1` y da el mismo orden.

| Sector | Entradas | Proporción |
|---|---|---|
| **Sanidad** | **39** | 30,2 % |
| **Administración y sector público** | **23** | 17,8 % |
| Servicios profesionales | 14 | 10,9 % |
| Educación | 11 | 8,5 % |
| Tecnología | 7 | 5,4 % |
| Otros | 35 | 27,1 % |

Comparado con el resto del lote:

| Actor | Sector principal | Proporción del principal |
|---|---|---|
| **Booba Project** | **Sanidad** | **30,2 %**, y 48 % con el segundo |
| safepay | Tecnología | 17,9 % |
| Storm | Manufactura | 16,3 % |
| dragonforce | Manufactura | 16,7 % |
| krybit | Tecnología | 12,3 % |

**Ningún otro actor del lote concentra así.** Y la combinación de los dos primeros sectores —sanidad y administración pública— no es una categoría cualquiera: son los dos ámbitos donde la organización atacada **custodia datos de personas que no eligieron confiárselos**.

Un paciente no decide el nivel de seguridad de su hospital. Un ciudadano no decide el de su ayuntamiento. En ambos casos la relación es obligada o cuasi obligada, y en ambos los datos custodiados son de las categorías de mayor sensibilidad: historial clínico, situación administrativa, datos de menores en el caso de educación.

### E-2.1 Y la hipótesis que la concentración sugiere

Un actor que concentra el 48 % en dos sectores, o selecciona, o explota algo común a ellos.

La selección deliberada tiene una lógica conocida: sanidad y administración pública tienen **menor tolerancia a la interrupción** —un hospital no puede detenerse— y **mayor exposición reputacional y regulatoria**, lo que históricamente se asocia con mayor propensión al pago. El perfil del proveedor no afirma selección, pero la victimología es compatible.

La alternativa es que el vector sea común: un producto de gestión clínica, un proveedor de servicios compartido, o un conjunto de credenciales procedente de un sector concreto. **No se puede distinguir con estos datos** y es la pregunta de más valor del expediente (`G-2`).

## E-3. Los documentos personales en el catálogo

Entre las 129 entradas hay cuatro cuyo título es un nombre de fichero y no una organización. Varias de ellas corresponden a **documentos de identificación de personas físicas concretas**: tarjetas de identificación, licencias, expedientes nominales en formato de documento portátil.

**Qué significa esto, y qué no.**

**Significa** que el sitio de filtración de este actor publica, al menos en ocasiones, el inventario de ficheros individuales y no sólo el nombre de la organización. Es el mismo comportamiento que `CTI-2026-056` documentó en otro actor del lote, donde el 99 % de las entradas eran nombres de fichero; aquí es el 3 %, de modo que **es excepción y no norma** — pero la excepción incluye documentos nominales.

**No significa** que el actor se dirija a particulares. Las personas cuyos documentos aparecen son, con casi total seguridad, **pacientes, administrados o empleados de las organizaciones víctimas** de `KJ-1`, cuyos expedientes estaban en los sistemas comprometidos.

Y tiene una consecuencia práctica para una organización de esos sectores que se encuentre en este catálogo: **la notificación a afectados no es un trámite diferible**. Si el sitio publica nombres de fichero y alguno es un documento nominal, la exposición de esa persona concreta ya es pública y comprobable por cualquiera, no una posibilidad futura.

> **Y una nota sobre por qué este informe no da más detalle.** La precisión que un analista desearía aquí —cuántas entradas, de qué tipo exacto, de qué organizaciones— exigiría examinar y catalogar datos de identidad de personas concretas, y publicar el resultado los expondría otra vez. El procedimiento del `Anexo F` permite reproducir la observación a quien tenga acceso a la fuente. **Este documento no va a ser el vehículo.** Es la misma decisión de `CTI-2026-049` y con la misma incomodidad: se pierde verificabilidad y se gana no participar en la exposición.

## E-4. Relevancia regional: baja

> **Medición del 2026-11-19 sobre cti.fyi, no reverificable.** Lo vigente está en
> `E-6`.

Tres entradas latinoamericanas de 129 (2,3 %): dos brasileñas y una más. Dos españolas. **Ninguna chilena.** *(En ransomware.live, al 23 de diciembre: México 2, Brasil 1, República Dominicana 1, Chile 0; 18 países.)* Catorce países en total, con Estados Unidos en el 56 %.

Para la cartera: **vigilancia, no prioridad.** `CTI-2026-015` midió que Qilin concentra veinte de las treinta víctimas chilenas del top diez de extorsión, y ninguno de los seis actores de este lote lo desplaza. Este es, junto con `Storm` y `BrainCipher`, uno de los tres sin punto de contacto chileno.

**Con una salvedad que vale para los tres sectores de `KJ-1`:** una organización sanitaria o pública latinoamericana que use un proveedor de servicios compartido con víctimas estadounidenses de este actor está expuesta por esa vía y no por su geografía. Es el eje que la cartera tiene abierto sobre compromiso de proveedor, y es la razón por la que `G-2` importa.

## E-5. Decisiones que este informe pide

1. **Para una organización sanitaria, pública o educativa: comprobar el propio dominio.** El 88 % de las entradas lleva dominio y el 100 % captura, así que la comprobación cuesta minutos.
2. **Si aparece en el catálogo: comprobar si hay entradas con nombres de fichero asociadas**, porque de ello depende si la exposición de personas concretas ya es pública. Es la diferencia entre notificar como precaución y notificar como hecho consumado.
3. **Volver a comprobar.** El sitio cambia: hay al menos una entrada retirada y sustituida, así que una comprobación única no es concluyente (`KJ-4`).
4. **No reasignar prioridad chilena.** `KJ-6` es explícito.
5. **Perseguir el factor común de `G-2`**, porque decide si la exposición de una organización depende de su sector o de un producto concreto.

---

## E-6. Revalidación del 23 de diciembre de 2026 *(añadida en v1.1)*

### E-6.1 Lo que se volvió a medir

Medición propia sobre ransomware.live.

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `98` | Entradas registradas entre el 2026-07-06 y el 2026-12-17 | Unit 42 da 95 al 9 de diciembre, igual que esta fuente ese día; SOCRadar, 114 acumuladas |
| `28` | **Entradas posteriores a la emisión** | Todas en diciembre |
| `30` | Sanidad (31 %) | 23 de ellas estadounidenses |
| `20` | Administración pública (20 %) | 19 estadounidenses y una brasileña |
| `13` | Educación (13 %) | |
| `69 / 98` | Entradas estadounidenses (70 %) | 18 países |
| `4 / 98` | Latinoamericanas (4 %) | México 2, Brasil 1, República Dominicana 1. **Chile 0** |
| `22 GB` | **Mediana del volumen declarado** | 96 entradas lo declaran; la media es de 51 GB y el máximo de 344 |

**Por qué 98 y no 129.** El 19 de noviembre ransomware.live tenía 70 entradas y
cti.fyi 129. Pero cti.fyi repartía las suyas entre el sitio de filtración, con 73,
y los dos almacenes, con 56 (`O-3`). **Es probable que contara dos veces a muchas
víctimas**, una por su ficha y otra por su descarga. No se puede comprobar sin
licencia, y mientras tanto las 129 no deben citarse como número de víctimas.

**La comparación con el lote.** Repetida en la misma fuente, desde abril: el primer
sector pesa el 31 % en Booba Project, el 25 % en `dragonforce`, el 20 % en `Storm`,
el 17 % en `safepay` y el 16 % en `krybit`. **Sigue siendo el más concentrado de los
cinco.** `BrainCipher` no se volvió a medir.

**El volumen.** El «promedio de 50 a 70 GB» del perfil se parece a la media, pero
la media la arrastran 16 entradas de 100 GB o más. **Sólo nueve de 96 están entre
50 y 70 GB**, y la mitad central va de 7 a 66 GB. Son cifras del adversario.

**La comprobación de sector (`I-1`).** Se consultó la página pública de las 30
entidades sanitarias. En 17 el contenido es inequívocamente sanitario. En las otras
13 la página no respondió, bloqueó la lectura o devolvió muy poco texto: **no
contradicen el dato, tampoco lo confirman**. Se comprueba el sector, no la
intrusión.

**Cruce con otros actores.** Una sola entrada figuraba antes en otro catálogo del
año, el de `insomnia`. No es un republicador como el de `CTI-2026-053`.

### E-6.2 Las fechas de noviembre eran del rastreador

La versión 1.0 usaba tres argumentos basados en fechas de cti.fyi. **Ninguno se
sostiene**, y el motivo es el mismo: esa fuente cargaba de golpe lo acumulado
entre visitas. Así lo muestran los mismos actores vistos hasta el 19 de noviembre
en ransomware.live. Las ventanas no son idénticas —cti.fyi se consultó desde el 19
de mayo y ransomware.live desde abril—, pero eso no explica los máximos:

| Actor | cti.fyi: días y máximo | ransomware.live: días y máximo |
|---|---|---|
| `krybit` | 14 días, 45 en uno | **73 días, 14 en uno** |
| `Storm` | 8 días, 73 en uno | **22 días, 11 en uno** |
| Booba Project | 19 días, 36 en uno | **20 días, 10 en uno** |

- **La cadencia como prueba de que no hay afiliados** (`H-3`): retirada. Booba
  Project no publica de forma más regular que los otros dos; su mediana por día
  activo es de tres entradas, igual que la de `Storm` y mayor que la de `krybit`.
- **El retraso cero como prueba de novedad** (`KJ-3`): retirado. En `Storm` la misma
  medida pasó de 27,8 días a uno al cambiar de fuente. Aquí la fecha de ataque
  coincide con la de observación en el 91 % de las entradas, que es lo que ocurre
  cuando el campo se rellena por omisión.
- **El 6 de julio como estreno**: es el día en que ransomware.live dio de alta al
  grupo, con cinco entradas a la vez. Cuatro llevan fechas de ataque de junio.

ransomware.live también tiene fechas de observación, no de publicación. Sus tandas
son un límite superior de lo que el actor publicó junto, no una medida exacta.

### E-6.3 Lo que han publicado otros desde la emisión

| Fuente | Qué afirma | Qué base tiene |
|---|---|---|
| **ThreatDown**, 24-11 | Cifrado con extensión `.booba` en una red municipal, iniciado desde una planta de agua gestionada por otro proveedor. 48 máquinas aisladas, tres cifradas. **El 44 % de los casos de *ransomware* que atendió en 90 días** | **Respuesta a incidente propia.** Sin acceso forense a la planta. No publica el número de casos detrás del 44 % |
| **Unit 42**, 14-12 | Lo sigue como `CL-CRI-1316`. Acceso por credenciales de *infostealer*, RDP o VPN; movimiento con RDP y WMI; nota `booba.txt`; variante para Linux. Sin afiliados ni Telegram | Perfil de proveedor. **No publica hashes ni cita el caso concreto de cada técnica** |
| **ProvenData**, 16-10, con datos al 21-12 | Ningún acceso inicial está confirmado. Frag, hipótesis de confianza baja. Cinco organizaciones han reconocido incidentes. En cuatro, la publicación llegó entre dos y cinco semanas después de la detección | Revisión crítica de fuentes públicas. **Empresa de recuperación de datos, con interés comercial** |

**La discrepancia que importa:** Unit 42 describe el acceso como patrón y
ProvenData dice que ninguna víctima lo ha confirmado. La segunda lectura fija la
confianza de `KJ-7`; la primera basta para elegir los controles.

**Lo que enseña el caso de ThreatDown a un municipio o a un hospital.** El primer
aviso fue el propio cifrado, porque la preparación ocurrió donde no había
detección. Tres preguntas que conviene responder: qué redes de terceros llegan a
la nuestra, quién las vigila y si podemos aislarlas de golpe.

### E-6.4 Qué se ha revalidado y qué NO

<!-- cti:note type="warn" -->

> ⚠ **La revalidación es PARCIAL: `KJ-2` y `KJ-4` quedan pendientes.** La caducidad
> se extiende 30 días, hasta el 2027-01-22, porque el juicio principal y la mayoría
> de los demás sí se comprobaron, y el actor está activo.

| Juicio | Estado al 23-12-2026 | Por qué |
|---|---|---|
| `KJ-1` · concentración sectorial | **REVALIDADO**, con cifras de otra fuente | 51 % en ransomware.live; Unit 42 coincide en sanidad |
| `KJ-2` · documentos personales | **NO REVALIDADO** | Sólo se veía en cti.fyi, hoy con licencia |
| `KJ-3` · actor nuevo | **MODIFICADO**; su prueba original, **REFUTADA** | La marca es nueva según Unit 42; el retraso cero no lo demostraba |
| `KJ-4` · revisiones | **NO REVALIDADO** y debilitado | El campo sólo existe en cti.fyi y puede ser del rastreador |
| `KJ-5` · infraestructura | **REVALIDADO y actualizado** | Tres de cuatro servicios activos |
| `KJ-6` · relevancia regional | **REVALIDADO**, con reparto corregido | Cero chilenas; cuatro latinoamericanas |
| `KJ-7` · perfil declarado | **MODIFICADO**; Telegram, **REFUTADO** | Dos proveedores no encuentran canal ni afiliados |

---

# NIVEL OPERACIONAL

## O-1. Identificación

> **Medición del 2026-11-19 sobre cti.fyi, no reverificable.** Lo vigente está en
> `E-6`.

| Campo | Valor | Procedencia |
|---|---|---|
| Nombre | Booba Project | Títulos de sus propios sitios |
| Primera entrada observada | **2026-07-06** | Es **el alta en el rastreador**, no el estreno del actor (`E-6.2`) |
| Última entrada observada | **2026-12-17** | Medición propia sobre ransomware.live, actualizada en v1.1 |
| Aparición declarada | Finales de junio de 2026 | **Perfil de proveedor**, coherente con lo medido |
| Clasificación de novedad | **Marca nueva a mediados de 2026** | Unit 42; el retraso de 0,0 d no sirve de prueba (`KJ-3`) |
| Modelo declarado | Doble extorsión, **sin programa de afiliados** | Unit 42 y ProvenData. **No se apoya en la cadencia** (`KJ-7`) |
| Acceso declarado | Credenciales de programas de sustracción de información | **Perfil de proveedor, no corroborado** |
| Volumen declarado | 50 a 70 GB por caso | **Perfil de proveedor**; la mediana medida es de 22 GB (`E-6.1`) |
| Canal adicional declarado | ~~Anuncios por Telegram~~ | **Contradicho en v1.1** por Unit 42 y ProvenData (`KJ-7`) |
| Sitios | 4 registrados · **2 activos** · separados por función | Medición propia |

**Sobre la verificación de novedad, retirada en v1.1.** La versión 1.0 daba por probado que el actor era nuevo porque su retraso mediano era de cero días, según el método de `CTI-2026-054`. **Esa prueba no vale con fechas que rellena el rastreador** (`E-6.2`). La novedad de la marca se apoya ahora en la observación de Unit 42, y la de sus operadores queda abierta (`KJ-3`).

## O-2. El catálogo

> **Medición del 2026-11-19 sobre cti.fyi, no reverificable.** Lo vigente está en
> `E-6`.

| Medición | Valor | Lectura |
|---|---|---|
| Con captura | **129 / 129 (100 %)** | Comprobable visualmente |
| Con dominio | 113 / 129 (88 %) | Comprobable por la víctima |
| Con país | 96 / 129 (74 %) | Base de `KJ-6` |
| Con sector | 96 / 129 (74 %) | Base de `KJ-1` |
| Con fecha declarada | 80 / 129 (62 %) | — |
| **Con revisión posterior** | **45 / 129 (35 %)** | `KJ-4` |
| Con historial de título | 1 / 129 | Un solo desenmascaramiento registrado |
| **Con título que es nombre de fichero** | **4 / 129 (3 %)** | `KJ-2`, `E-3` |

En la escala de prueba de ocho niveles de `CTI-2026-048` `Anexo D`, este catálogo combina nivel 3 —captura, el que más engaña— con nivel 4 —organización identificable y verificable por dominio— en casi todo el conjunto, y alcanza nivel 6 en las cuatro entradas con nombre de fichero, porque **un inventario de ficheros es prueba de acceso que una captura no es**.

## O-3. La infraestructura separada por función

> **Estado actualizado al 2026-12-23** con ransomware.live. La sala de negociación,
> que en noviembre figuraba con incidencia, responde.

| Dirección | Título declarado | Estado |
|---|---|---|
| `7t3zi3e7ki6iseun77ofqtr6wmbpgnpc2ada6gstcxp54lw6q2zb7jad.onion` | **Booba Project** | **Activo** |
| `culappkcuogv2omb37253e236mvmsfzvl4yw3p3incyzeoixhc6ocxqd.onion` | **Booba Storage** | **Activo** |
| `eazk7las3xsvsyxgww3jgzammqjevso2ydnmlopdhl3u2muyrmmilrqd.onion` | **Booba Chat** | **Activo** (en noviembre, con incidencia) |
| `d77tnb4bkmj3e366msrzllnwsi2t5e54e4yqh7zm7y5hlfwugnwzswad.onion` | Booba Storage | Inactivo desde 2026-10-14 |

**Cuatro servicios, tres funciones, y el actor las etiqueta él mismo.** Sitio de filtración, sala de negociación, y almacenamiento por duplicado — con el almacén original caído en octubre y uno nuevo activo.

Esto tiene tres lecturas operativas:

**Primera, y es la que decide la clasificación.** El criterio más discriminante del triaje de `CTI-2026-042` `Anexo D` es *cómo contacta la víctima*: si hay portal, hay operación; si sólo hay correo, puede ser una herramienta usada por cualquiera. Aquí hay un servicio dedicado y etiquetado como sala de conversación. **Es operación.**

**Segunda: el almacén separado explica el volumen.** Los volúmenes que declara el propio sitio suman unos 4,9 TB en 96 entradas (`E-6.1`). Servir eso desde el mismo servicio que el sitio de filtración lo haría inutilizable; separarlo es la decisión de ingeniería esperable, y el hecho de que el primer almacén cayera y apareciera otro sugiere que **el almacenamiento es su restricción operativa**, no la publicación.

**Tercera: la distribución de entradas por sitio no coincide con la función declarada.** El sitio de filtración sirvió 73 entradas, el almacén activo 45 y el almacén caído 11. Que un almacén sirva entradas de catálogo indica que **el límite entre publicar y almacenar es más borroso de lo que los títulos sugieren**, o que el raspador sigue enlaces entre ellos. **En v1.1 lo segundo gana peso**: las 73 entradas del sitio de filtración casi coinciden con las 70 que ransomware.live tenía ese día (`E-6.1`).

## O-4. Las revisiones: el más editado del lote

> **Medición del 2026-11-19 sobre cti.fyi, no reverificable.** Lo vigente está en
> `E-6`.

Cuarenta y cinco de 129 entradas (35 %) llevan marca de revisión, frente al 16,3 % de media en el semestre. En el conjunto del semestre sólo `nightspire` (66 %), `Orova` (77 %), `metaencryptor` (100 %), `m3rx` (86 %), `anubis` (79 %), `Dark Project` (76 %), `spacebears` (78 %) y `titan` (86 %) superan esa proporción, y varios de ellos son sospechosos de artefacto precisamente por ser demasiado altos.

**Qué no se puede concluir.** `CTI-2026-054` dejó abierta la brecha `G-4`: no se sabe si el campo de revisión registra cambios sustantivos o también cambios triviales de la página servida. Con un 100 % en `metaencryptor` la sospecha de artefacto es seria. **Por eso `KJ-4` lleva confianza alta para la medición y baja para la interpretación.**

**Qué sí se puede hacer con ello.** Si las revisiones son sustantivas, la consecuencia práctica es directa y barata: **comprobar una vez no basta**. Una organización que busque su dominio en este catálogo y no lo encuentre, o lo encuentre con un contenido determinado, debería repetir la comprobación, porque un tercio de las entradas cambia después de publicarse. El coste de repetir es el mismo que el de la primera vez: minutos.

Y hay un dato contiguo que apoya la lectura sustantiva: `CTI-2026-054` `§E-3` documentó que las revisiones de título de otros actores son desenmascaramientos de víctima —`AuditTeam` reveló cuatro nombres en veintisiete segundos— o adiciones de cardinalidad —`Vortex` convirtió `700+ GB` en `20,90 GB`—. Este actor tiene **un solo cambio de título registrado**, de modo que sus cuarenta y cinco revisiones no son desenmascaramientos: son cambios en otra parte de la entrada.

## O-5. Lo que el perfil declara, y el único control que justifica

| Elemento declarado | Qué permite |
|---|---|
| Credenciales de programas de sustracción de información como acceso | **El único con valor preventivo**: rotación de credenciales de la organización aparecidas en filtraciones públicas |
| Sin programa de afiliados | Apoyado por dos proveedores, no por la cadencia (`KJ-7`). No genera acción |
| 50 a 70 GB por caso | **No es el caso típico**: mediana de 22 GB. Un umbral de alerta de 50 GB dejaría pasar más de la mitad (`E-6.1`) |
| Movimiento lateral y recolección masiva | Genérico, sin indicadores |
| ~~Anuncios por Telegram~~ | **Contradicho en v1.1** (`KJ-7`) |

**Un solo control, y no es nuevo.** La rotación preventiva de credenciales de la organización que aparezcan en filtraciones públicas es exactamente la recomendación a la que llegó `CTI-2026-051` `§X-2.3` por otra vía, y con la misma salvedad: **el proveedor no afirma que ése fuera el vector en ningún caso concreto**, de modo que la medida se justifica por sí misma y no por este actor.

**No se emite nivel técnico** en este expediente. Desde v1.1 se conocen la extensión, el nombre de la nota y dos correos de contacto (apartado A.4), pero no hay muestra, hash ni mando y control. Emitir una sección técnica con el contenido de esta tabla daría a una ficha de proveedor sin referencias la apariencia de inteligencia técnica, y es la decisión que `CTI-2026-048` estableció para la serie.

## O-6. Hipótesis y pre-mortem

> **Estado al 2026-12-23.** `H-1` y `H-2` siguen sin resolver. `H-4` y `H-5` no se
> han podido volver a comprobar. Hipótesis nueva, **continuidad con Frag**: posible,
> con confianza baja (`KJ-3`).

**H-1.** *La concentración en sanidad y administración es selección deliberada por propensión al pago.* **Posible** *(40–60 %)*. Apoyo: es la lógica conocida del sector. En contra: no hay ni un indicio directo.

**H-2.** *La concentración refleja un vector común —producto, proveedor o lote de credenciales— del sector.* **Posible** *(40–60 %)*. **Las dos hipótesis son las dos caras de `G-2`** y tienen consecuencias defensivas distintas: la primera no se puede mitigar, la segunda sí.

**H-3 (base sustituida en v1.1).** *No hay programa abierto de afiliados.* **Probable** *(55–80 %)*, con confianza baja. Apoyo: Unit 42 y ProvenData no encuentran reclutamiento. En contra: la frecuencia que observa ThreatDown. **Se retira el argumento original**, que comparaba su cadencia con la de `krybit` y `Storm`: el pico de 36 entradas y las tandas de los otros dos eran cargas acumuladas de cti.fyi (`E-6.2`).

**H-4.** *Las cuarenta y cinco revisiones son sustantivas.* **Posible** *(40–60 %)*. Sin resolver por `G-4` de `CTI-2026-054`.

**H-5.** *Las personas cuyos documentos aparecen son pacientes, administrados o empleados de las organizaciones víctimas, no objetivos propios.* **Muy probable** *(80–95 %)*. Apoyo: la victimología de `KJ-1` y el hecho de que los nombres de fichero aparecen junto a entradas de organización.

### Pre-mortem

*Si este informe se equivoca, será en `KJ-1`.* La concentración del 48 % se apoya en un campo de sector que es inferencia de un enriquecedor automático con cobertura del 74 %. `CTI-2026-056` `§E-2` documentó que ese mismo enriquecedor **inventa víctimas cuando no tiene datos**, y asigna sector con confianza alta a títulos que son nombres de fichero. Aquí la mayoría de los títulos son organizaciones, lo que hace la inferencia mucho más fiable, pero no se había verificado ni una de las 39 entradas sanitarias. **En v1.1 se comprobó el sector de 17 de las 30 que lista ransomware.live** (`E-6.1`), lo que reduce este riesgo sin eliminarlo.

*El segundo modo de fallo es `KJ-4`.* Si el campo de revisión es un artefacto del raspador, el 35 % no dice nada del actor y la recomendación de volver a comprobar pierde su fundamento — aunque sigue siendo barata y prudente por otros motivos.

---

# NIVEL TÁCTICO

## T-1. Mapa MITRE ATT&CK *(añadido en v1.1)*

**Sólo el cifrado está observado en un incidente por quien lo afirma.** Unit 42 no
publica identificadores: la correspondencia con ATT&CK de sus filas es nuestra.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Impacto | T1486 | Data Encrypted for Impact | Ficheros renombrados a `.booba` desde otro equipo de la misma red. **ThreatDown**, observado en respuesta a incidente |
| Impacto | T1657 | Financial Theft | Nota `booba.txt`, sala de negociación y publicación en el sitio. **ProvenData**, y medición propia de las entradas |
| Acceso inicial | T1078 | Valid Accounts | Credenciales procedentes de *infostealer*. **Unit 42**, sin confirmar por ninguna víctima según ProvenData |
| Acceso inicial | T1133 | External Remote Services | RDP expuesto o VPN comprometida. **Unit 42**, con la misma salvedad |
| Movimiento lateral | T1021.001 | Remote Services: Remote Desktop Protocol | RDP dentro de la red. **Unit 42** |
| Ejecución | T1047 | Windows Management Instrumentation | WMI para moverse entre equipos. **Unit 42** |

**Lo que se deja fuera:** la inhibición de la recuperación (borrado de copias) y la
ejecución con PowerShell. ProvenData las encontró en publicaciones de terceros y no
las da por establecidas.

---

## 14. Brechas de inteligencia y requisitos de colección

**G-1. ~~Ninguna entrada sanitaria está verificada contra la organización~~ → CERRADA EN PARTE en v1.1**: comprobado el sector de 17 de 30 (`E-6.1`).
→ **I-1.** Verificar diez de las 39 por dominio y por existencia de la organización en el sector declarado. **CUMPLIDO el 2026-12-23** para el sector; la intrusión sigue sin comprobarse.

**G-2. No sabemos si la concentración es selección o vector común.** Decide si la exposición de una organización sanitaria depende de su sector —no mitigable— o de un producto concreto —mitigable—.
→ **I-2.** Comprobar si las 62 entradas de sanidad y administración comparten producto de gestión, proveedor de servicios o geografía fina. **Es la pregunta de más valor del expediente.**

**G-3. No sabemos cuántas entradas con datos de persona física hay ni de qué organizaciones**, y no se investigó por la razón de `§3.3`.
→ **I-3.** Si una organización de este catálogo lo solicita, la comprobación sobre su propio caso es inmediata y no requiere catalogar datos ajenos. **Es la única vía que este informe considera aceptable.**

**G-4. No sabemos si el campo de revisión registra cambios sustantivos.** Heredada de `CTI-2026-054` `G-4`.
→ **I-4.** Comparar contenido antes y después en una muestra de diez entradas revisadas.

**G-5. ~~El canal de Telegram declarado no está verificado~~ → CERRADA en v1.1**: dos proveedores no encuentran ninguno.
→ **I-5.** Se reabre sólo si aparece un canal atribuible.

**G-6. No hay muestra, hash ni mando y control.** Desde v1.1 se conocen extensión, nota y correos (apartado A.4), que no bastan para un nivel técnico.
→ **I-6.** Informe de incidente de una víctima, o muestra en repositorio público. **CUMPLIDO en parte**: el caso de ThreatDown, sin hashes.

**G-7. No sabemos si hay continuidad con Frag** (nueva en v1.1).
→ **I-7.** Comparación de cifradores publicada por un proveedor.

---

# ANEXOS

## Anexo A — Indicadores

### A.1 — Infraestructura

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `7t3zi3e7ki6iseun77ofqtr6wmbpgnpc2ada6gstcxp54lw6q2zb7jad.onion` | **Sitio de filtración, activo.** Sirvió 73 de las 129 entradas | Alta | 90 días | Vigilancia |
| domain | `culappkcuogv2omb37253e236mvmsfzvl4yw3p3incyzeoixhc6ocxqd.onion` | **«Booba Storage», activo.** Sirvió 45 entradas | Alta | 90 días | Vigilancia |
| domain | `eazk7las3xsvsyxgww3jgzammqjevso2ydnmlopdhl3u2muyrmmilrqd.onion` | **«Booba Chat»: la sala de negociación.** Activa al 2026-12-23 | Alta | 90 días | Vigilancia |
| domain | `d77tnb4bkmj3e366msrzllnwsi2t5e54e4yqh7zm7y5hlfwugnwzswad.onion` | «Booba Storage» original. **Inactivo desde 2026-10-14**, sustituido; sigue caído al 2026-12-23 | Alta como registro | 90 días | Análisis |
| pattern | **Infraestructura separada y etiquetada en filtración, negociación y almacén** | **Responde afirmativamente al criterio 1 del triaje** de `CTI-2026-042`: hay portal, luego **operación y no herramienta** (`O-3`) | Alta | 90 días | Clasificación |
| artefacto | **Sustitución del almacén en octubre con el resto de la infraestructura intacta** | **El almacenamiento es su restricción operativa**, no la publicación (`O-3`) | Moderada | 90 días | Análisis |

### A.2 — Patrones del catálogo

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| pattern | **Entrada cuyo título es el nombre de un documento de identidad de una persona física** | `KJ-2`, `E-3`. **4 de 129 entradas son nombres de fichero y varias son documentos nominales.** Los títulos **no se reproducen** (`§3.3`) | **Alta como observación** | 90 días | **Notificación a afectados como hecho, no como precaución** |
| pattern | **35 % de las entradas revisadas después de publicadas** | `KJ-4`. Frente al 16,3 % del semestre. **Comprobar una vez no basta** | Alta para la medición, **baja para la interpretación** | 90 días | **Repetir la comprobación** |
| pattern | **Un solo cambio de título en 129 entradas** | A diferencia de `AuditTeam` o `Vortex`, **este actor no desenmascara progresivamente** (`O-4`) | Alta | 90 días | Análisis |
| pattern | **Entrada con captura y dominio pero sin muestra de ficheros** | Niveles 3 y 4 de la escala de `CTI-2026-048`. **La captura engaña; el dominio permite comprobar** | Alta | 90 días | Comprobación por la víctima |
| pattern | **Credencial de la organización aparecida en filtración pública previa** | Vector declarado, **no corroborado**. El único control preventivo del expediente, y es genérico (`O-5`) | **Baja como atribución**, moderada como control | Sin caducidad | **Rotación preventiva** |
| pattern | **Salida de datos del orden de 7 a 66 GB** | Mitad central de los volúmenes que declara el sitio; mediana de 22 GB (`E-6.1`). Corrige los 50 a 70 GB de v1.0 | Moderada como control | Sin caducidad | Alerta genérica |

### A.3 — Victimología y decisiones de higiene

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **39 sanidad + 23 administración = 48 % de 129** | **La concentración sectorial más alta del lote** (`KJ-1`) | Alta como recuento, **moderada como atribución** | 90 días | **Comprobación si opera en esos sectores** |
| cartera | **56 % con educación incluida** | Servicios esenciales y públicos | Alta como recuento | 90 días | Medición |
| cartera | **72 de 129 estadounidenses (56 %) · 14 países** | La segunda dispersión más estrecha del lote | Alta como recuento | 90 días | Medición |
| cartera | **3 entradas latinoamericanas (2,3 %) · 0 chilenas · 2 españolas** | `KJ-6`. **Vigilancia, no prioridad**. Al 2026-12-23, en ransomware.live: 4 de 98, 0 chilenas | Moderada | 90 días | **No reasignar prioridad chilena** |
| cartera | **Marca nueva a mediados de 2026** | Observación de Unit 42. **Se retira la prueba del retraso de 0,0 días** (`KJ-3`) | Moderada | Histórico | Clasificación |
| cartera | **Activo: última entrada el 2026-12-17** | 25 días con entradas nuevas en el rastreador desde el 2026-07-06 | Alta | **Reevaluar el 2027-01-22** | Vigilancia |
| cartera | **No se reproduce ningún nombre de víctima, dominio, persona ni título de documento personal** | Regla de `CTI-2026-049`, **reforzada aquí porque los afectados no son la víctima corporativa** (`§3.3`) | — | — | **No ingerir** |

### A.4 — Indicadores en el equipo y de contacto *(añadidos en v1.1)*

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| pattern | `.booba` | **Extensión de los ficheros cifrados.** Observada por ThreatDown; también en Unit 42 | Alta | 180 días | Alerta por renombrado masivo |
| filename | `booba.txt` | **Nota de rescate**, firmada «The Booba Team». Unit 42 y ProvenData | Alta | 180 días | Alerta por creación en varias carpetas |
| email | `boobaproject@proton.me` | Contacto del actor, según ProvenData | Moderada | 90 días | Búsqueda en correo |
| email | `boobateam@proton.me` | Contacto del actor, según ProvenData | Moderada | 90 días | Búsqueda en correo |

## Anexo B — Fuentes y valoración

| # | Fuente | Grado | Qué aportó | Salvedad |
|---|---|---|---|---|
| 1 | API de cti.fyi, entradas y ficha de grupo, 2026-11-19 | **Medición propia** sobre datos de proveedor | Las 129 entradas, los 4 sitios, la victimología, las revisiones | Evaluada en `CTI-2026-054`. **Sector y país son enriquecimiento derivado** con 74 % de cobertura |
| 2 | Ficha de perfil del grupo, misma fuente | **Proveedor, con indicio de redacción sintética** | El vector declarado, el volumen de 50-70 GB, la ausencia de afiliados, el canal de Telegram | **No corroborada en ningún punto** |
| 3 | `CTI-2026-054` §E-1 y §E-3 | Propio | El método con que v1.0 verificaba la novedad, **retirado en v1.1**, y el contexto de las revisiones de título de `O-4` | Emitido el mismo día |
| 4 | `CTI-2026-049` | Propio | **La regla de higiene de `§3.3`**, que es la decisión principal de este expediente | — |
| 5 | `CTI-2026-048` Anexo D · `CTI-2026-042` Anexo D | Propio | La escala de prueba de `O-2` y el triaje de `O-3` | — |
| 6 | `CTI-2026-051` §X-2.3 · `CTI-2026-015` | Propio | El control de credenciales de `O-5` y el contexto chileno de `E-4` | — |
| 7 | **API de ransomware.live**: históricos de este grupo y de cuatro del lote, catálogo de sitios y censo de 2026, 2026-12-23. *v1.1* | **Medición propia** | `E-6.1`, `E-6.2` y el estado de los sitios | País y sector son enriquecimiento de la fuente; las fechas son de observación |
| 8 | [Unit 42, *Booba Project: A New Extortion Group Targeting Healthcare*](https://unit42.paloaltonetworks.com/booba-project-extortion/), 14-12-2026. *v1.1* | B-2 | `CL-CRI-1316`, técnicas, extensión, nota, ausencia de afiliados | Leída en original. Sin hashes ni evidencia por caso |
| 9 | [ThreatDown, *Ransomware hit a US water plant…*](https://www.threatdown.com/blog/ransomware-water-plant-local-government/), 24-11-2026. *v1.1* | B-2 | El único incidente descrito por quien respondió (`KJ-8`) | Leída en original. El 44 % no lleva denominador |
| 10 | [ProvenData, *Booba Project Ransomware*](https://www.provendata.com/blog/booba-project-ransomware), 16-10-2026, datos al 21-12. *v1.1* | C-2 | Revisión de Frag, de los vectores y de las cinco organizaciones que reconocen incidentes; correos | Leída en original. Interés comercial en la recuperación |
| 11 | [WaterISAC](https://www.waterisac.org/tlpclear-booba-ransomware-attack-spreads-from-water-treatment-plant-to-local-government-network), `TLP:CLEAR`, 03-12-2026. *v1.1* | B-3 | Difusión sectorial del caso | Leída en original. **Resume a ThreatDown: no corrobora** |

## Anexo C — Léxico de probabilidad y confianza

ICD 203. **Casi con certeza** ≥99 % · **muy probable** 80–95 % · **probable** 55–80 % · **posible** 40–60 % · **improbable** 20–45 % · **muy improbable** 5–20 %. La **confianza** califica la base de prueba. Aquí: alta para los recuentos; **moderada para la atribución sectorial**, que es el juicio principal y descansa en enriquecimiento derivado; **baja para la interpretación de las revisiones** y para todo elemento del perfil del proveedor.

## Anexo D — Qué hacer cuando el catálogo de un actor incluye datos de personas físicas

Procedimiento para el analista, y es una ampliación del `Anexo D` de `CTI-2026-049` al caso en que los afectados **no son la víctima corporativa**.

**Paso 1 — Distinguir de quién son los datos.** No es lo mismo el titular de la empresa atacada —el caso de `CTI-2026-049`— que un paciente, un administrado o un empleado. En el primer caso la persona tiene relación con la decisión de seguridad; en el segundo, ninguna. **El segundo caso exige más cautela, no menos**, aunque el dato sea aparentemente menos sensible.

**Paso 2 — Documentar el patrón y no el dato.** Que el actor publica documentos nominales es el hallazgo; **cuáles son, no lo es**. Un informe de difusión libre que reproduzca un nombre de documento de identidad añade una exposición permanente sobre alguien ya expuesto.

**Paso 3 — No cuantificar con precisión si cuantificar exige catalogar.** Es una renuncia real: «varias de cuatro entradas» es menos informativo que un recuento exacto por tipo de documento. Pero el recuento exacto exige leer y clasificar datos de identidad ajenos, y publicarlo los reexpone. **Se renuncia a la precisión y se dice que se renuncia.**

**Paso 4 — Dar a la víctima la vía de comprobación, no el resultado.** El `Anexo F` permite a cualquiera con acceso a la fuente reproducir la observación sobre **su propio caso**. Eso conserva la utilidad operativa sin que el informe sea el vehículo de la exposición.

**Paso 5 — Y decir qué cambia para la notificación**, que es la única consecuencia que de verdad importa a los afectados. Si el sitio publica nombres de ficheros nominales, **la exposición de esa persona ya es pública y comprobable por cualquiera**: la notificación deja de ser una precaución ante un riesgo y pasa a ser la comunicación de un hecho consumado. El plazo y el tono de la notificación cambian en consecuencia.

> **El paso que distingue este método del de `CTI-2026-049` es el primero.** Allí la pregunta era si reproducir datos del dueño de la empresa; aquí es si reproducir datos de terceros que no tenían ninguna relación con la decisión. **La respuesta es más clara y la tentación es mayor**, porque un nombre en una tarjeta de identificación parece menos sensible que una declaración fiscal — y no lo es, porque su dueño no eligió nada.

## Anexo E — Marcos de referencia empleados

ICD 203. Escala de Almirantazgo con los grados propios de la cartera. TLP 2.0 y PAP. Triaje de actor nuevo de `CTI-2026-042` `Anexo D`, con el criterio de contacto como discriminante. Escala de prueba de ocho niveles de `CTI-2026-048` `Anexo D`. Método de verificación de novedad de `CTI-2026-054` `Anexo D`, correctivo 1. Reglas de higiene de datos personales de `CTI-2026-049` `Anexo D`, ampliadas en el `Anexo D` de este informe. **MITRE ATT&CK** desde v1.1 (`T-1`). No se emite nivel técnico, por la razón de `O-5`.

## Anexo F — Paquete legible por máquina

**Medición vigente (v1.1):** `GET https://api.ransomware.live/v2/groupvictims/booba%20project`, 98 entradas al 2026-12-23. **Los procedimientos de la tabla son los de cti.fyi**, que hoy responde HTTP 401 sin licencia.

| Medición | Procedimiento |
|---|---|
| Entradas | `GET /api/v1/posts?group=Booba%20Project&since=2026-05-19&limit=500` |
| Infraestructura | `GET /api/v1/groups/Booba%20Project` → `locations[]` con `title` y `site_status` |
| Concentración sectorial | Agrupar `enriched_metadata.industry_sector` → Sanidad 39, Administración 23, de 96 con sector |
| Revisiones | Contar registros con campo `updated` no vacío → 45 |
| Verificación de novedad | Mediana de `discovered − published` sobre las 80 con ambas fechas → **0,0 días** |
| Entradas con nombre de fichero | Expresión regular de extensión sobre `post_title`, como en `CTI-2026-056` `Anexo F` → 4 |

**Advertencia sobre la última fila.** El procedimiento devuelve títulos que contienen datos de identidad de personas concretas. **Quien lo ejecute hereda la decisión de `§3.3`**: documentar el patrón y no difundir los títulos. Si se ejecuta sobre el propio dominio para comprobar la exposición de la propia organización, no hay problema de esta clase.

## Anexo G — Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| 1.1 | 2026-12-23 | **Revalidación con otra fuente, ransomware.live, porque cti.fyi exige hoy licencia.** La concentración en sanidad y administración se mantiene: 51 % de 98 entradas, con el sector de 17 de 30 entidades sanitarias comprobado. **Se retiran tres argumentos de v1.0 apoyados en fechas de carga de cti.fyi**: el retraso cero, la cadencia comparada con `krybit` y `Storm` y el 6 de julio como estreno (`E-6.2`). Incorpora los análisis de Unit 42, ThreatDown y ProvenData, el mapa ATT&CK (`T-1`), la extensión, la nota y dos correos (apartado A.4). Cambia título, resumen y foco regional. **`I-1` CUMPLIDO e `I-6` CUMPLIDO en parte.** Cierra `G-5`, cierra en parte `G-1` y abre `G-7`. **La caducidad se extiende al 2027-01-22 con revalidación PARCIAL: `KJ-2` y `KJ-4` siguen pendientes** | **`KJ-8` nuevo**: cifrado observado en una red real. **`KJ-3`**: la novedad se limita a la marca y cambia de prueba. **`KJ-7`**: Telegram contradicho y cadencia retirada. **`KJ-1`, `KJ-5` y `KJ-6`** se mantienen con cifras nuevas |
| 1.0 | 2026-11-19 | Emisión inicial. Incluye la concentración sectorial más alta del lote (`KJ-1`), **la presencia de documentos de identidad de personas físicas en el catálogo y la decisión de no reproducirlos** (`KJ-2`, `§3.3`, `Anexo D`), la verificación de novedad por el método de `CTI-2026-054` (`KJ-3`), la proporción de revisiones más alta del lote (`KJ-4`) y la infraestructura separada por función (`KJ-5`). **No se emite nivel técnico**, y se explica por qué | — |

## Anexo H — Realimentación del consumidor

Este informe se corrige si se recibe: una muestra del cifrador o un hash, que permitiría emitir nivel técnico y comprobar la relación con Frag (`I-6`, `I-7`); la confirmación por una víctima de cómo entraron, que resolvería la discrepancia entre Unit 42 y ProvenData (`KJ-7`); un factor común entre las entidades sanitarias y públicas, que resolvería `G-2`; acceso a los campos de cti.fyi, que permitiría revisar `KJ-2` y `KJ-4`; o una víctima chilena, que invalidaría `KJ-6`.

El requisito más importante es ahora **`G-2`**: si las víctimas comparten proveedor o producto, el riesgo se puede reducir. El caso de `KJ-8` apunta en esa dirección, pero es uno solo.
