---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-067"
version: "1.0"
tipo: "Perfil de operación de extorsión + instrumento de medición de catálogo"
foco_regional: "Perú · Latinoamérica · Chile (por ausencia medida)"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "BLACKSHRANTAC · BLACK SHRANTAC · `blackshrantac`"
fecha: "2026-12-02"
caduca: "2027-03-02"
distribucion: "Elaborado con medición propia sobre el histórico completo de reclamaciones de un agregador público de sitios de filtración, cruzado con el censo completo de 2025 y 2026 —17.942 registros, 227 marcas— y con el catálogo MITRE ATT&CK v20.1 verificado por estado de revocación. **La literatura pública sobre este actor es una entrada de glosario de unas 140 palabras que declara su vector de acceso como SOSPECHA, no aporta ni un indicador, no cita ni una fuente primaria y no menciona una sola víctima; otras dos páginas no se pudieron leer. De modo que casi todo lo afirmado aquí es medición propia, y lo que no lo es se señala.** **El aporte central es un instrumento: los dos sitios de filtración de este actor NUMERAN sus objetivos, y ese contador es una regla de medir independiente del recuento del agregador.** Aplicado, dice que el recuento público **sobra en siete entradas y falta en cuarenta y tres objetivos a la vez**. **Advertencia de uso sobre las dos direcciones de servicio oculto del Anexo A: pertenecen a una operación sin publicaciones desde enero de 2026, no son resolubles por DNS ordinario y NO sirven para bloquear nada; se publican para vigilancia del propio nombre y para reproducir la medición.** **Segunda advertencia: la relevancia chilena de este actor es CERO medido, el veredicto de §3.5 es BAJO y este informe no justifica ninguna acción defensiva específica por victimología.** Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-067
## BLACKSHRANTAC: el contador del propio actor dice que el recuento público sobra en siete y falta en cuarenta y tres
### Dos sitios de filtración simultáneos sin una víctima en común, cuarenta y tres entradas que son treinta y seis víctimas, setenta y nueve objetivos numerados por el adversario, y cero chilenas sobre cuarenta de cuarenta y tres

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-067` |
| Versión | **1.0 — 2026-12-02** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión + instrumento de medición de catálogo |
| Actor | **`BLACKSHRANTAC`**, también escrito **`Black Shrantac`** y **`Blackshrantac`**. En los agregadores, la marca `blackshrantac`. **Sin alias de familia conocido y sin muestra pública** |
| Lo que la distingue | **Es el primer expediente de esta cartera que mide el catálogo de un adversario con el CONTADOR DEL PROPIO ADVERSARIO**, y el único de los ocho actores que exponen contador que operó **dos sitios a la vez con numeraciones independientes** |
| Foco regional | **Perú, y es el único foco regional medible.** Cuatro de las cuarenta y tres entradas son peruanas —dos de ellas organismos del Estado— y una mexicana. **Cero chilenas**, sobre las cuarenta entradas de las cuarenta y tres que declaran país |
| Horizonte | **Estratégico: histórico.** La operación **no publica desde el 16-01-2026** |
| Caducidad | **2027-03-02 (90 días).** Más larga de lo habitual en esta cartera **porque el objeto no es una campaña viva sino una medición cerrada sobre un histórico que ya no crece**; lo que puede cambiar es la cobertura del agregador, no la actividad del actor |
| Origen de los datos | **Medición propia triple:** el histórico completo de `blackshrantac` (43 reclamaciones, 17 campos por registro); el censo completo de reclamaciones de 2025 y 2026 (**17.942 registros, 227 marcas**) para la prueba de linaje; y el mismo cálculo de contador aplicado a **las ocho marcas de todo el censo que publican ordinal** (486 reclamaciones). Verificación de técnicas contra **ATT&CK Enterprise v20.1, 1.158 técnicas**, por estado de revocación y con control positivo |
| Relación con otros informes | **Es la continuación instrumental de `CTI-2026-062`** —los recuentos de un sitio de filtración no son medidas— y **le da por fin una regla de medir**. Usa el método de tres ejes de `CTI-2026-055` con el límite que `CTI-2026-066` le puso ayer. Corrige al alza una cifra de `CTI-2026-066` sin tocar ninguna de sus conclusiones |
| Paquete legible por máquina | Las tablas `cti:ioc` del Anexo A alimentan `ioc_index.csv`. **Las dos direcciones de servicio oculto llevan tipo `artefacto` y NO entran en ningún agregado plano, porque su acción permitida PROHÍBE bloquearlas y el tipo tiene que seguir a la acción** —la compuerta bloqueó la primera versión de este informe, que les había puesto `domain`, y la nota del final del `Anexo A` lo documenta—. Los resultados de la medición de catálogo y el instrumento de extracción llevan también `artefacto`; los dos patrones restantes —uno de corrección de recuento y uno de detección de exposición— llevan `pattern` y llegan al índice con su contexto. La tabla de cobertura del `Anexo B` **no lleva marcador de extracción**, de modo que sus cifras no llegan al índice **por construcción** y no por acierto en la elección del tipo |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **Este actor operó DOS sitios de filtración a la vez, con numeraciones independientes, y no son espejos del mismo catálogo: no comparten ni una víctima.** Las cuarenta y tres reclamaciones se reparten entre dos direcciones de servicio oculto, `b2ykcy…feixwyd.onion` (22 entradas) y `jvkpexgk…hw3xryqd.onion` (13 entradas), más ocho sin enlace. Las tres pruebas que lo deciden son independientes entre sí: **cero víctimas comunes** de 22 y 13; **ordinales que coinciden con víctimas distintas** —el objetivo número 4 es un organismo tributario senegalés en el primer sitio y una empresa de seguridad coreana en el segundo, y lo mismo ocurre con los números 5 y 6—; y **solapamiento temporal de setenta y un días**, del 13-10 al 23-12-2025, que descarta que el segundo sea la mudanza del primero. Valoramos **casi con certeza** *(≥99 %)* que fueran dos sitios con catálogos separados y numeración propia, porque un espejo con renumeración produciría el mismo conjunto de víctimas en distinto orden, y el conjunto es disjunto. **Confianza: alta.** *Base:* medición propia del 02-12-2026 sobre los enlaces de reclamación de las cuarenta y tres entradas del histórico completo.

**KJ-2.** **El recuento público de víctimas de este actor sobra en siete: las cuarenta y tres entradas del agregador son treinta y seis víctimas distintas, y la inflación tiene dos mecanismos distintos que se suman.** El primero es trivial y mecánico: **tres víctimas aparecen dos veces con el sufijo legal cambiado** —una carpintería estadounidense con `LLC` y con `Inc`, un fabricante indio con y sin el punto del `PVT`, y una razón social india escrita una vez como dominio y otra como denominación completa; los literales están en el `Anexo C`—, y cualquier normalizador de nombres las colapsa. El segundo **no lo detecta ningún normalizador**: es la **escalera de destape** de `KJ-4`, por la que el mismo objetivo se publica tres veces con el nombre progresivamente revelado, y en la que sólo el ordinal delata que son uno. Las dos correcciones dan 43 → 40 → **36**, y los dos caminos de cálculo reconcilian exactamente: **33 ordinales distintos observados más 3 víctimas sin ordinal = 36**. Valoramos **casi con certeza** *(≥99 %)* que el recuento correcto de víctimas publicadas sea 36 y no 43, porque las dos vías de cómputo son independientes y coinciden en el mismo número. **Confianza: alta.** *Base:* medición propia reproducible; el procedimiento está escrito en `X-1` y la tabla completa en el `Anexo C`.

**KJ-3.** **Y a la vez falta en cuarenta y tres: los contadores del propio actor declaran al menos setenta y nueve objetivos, de los que el agregador público ve treinta y seis.** El primer sitio numera hasta el **38** y de él se observan **20 ordinales**; el segundo numera hasta el **41** y se observan **13**. Como son series independientes (`KJ-1`), el catálogo declarado por el adversario es **al menos 38 + 41 = 79 objetivos**, y la cobertura del agregador es de **33 de 79 por ordinal (42 %)** o **36 de 79 contando víctimas (46 %)**. Valoramos **muy probable** *(80–95 %)* que el actor reclamara al menos setenta y nueve objetivos, y **casi con certeza** *(≥99 %)* que el agregador público cubra menos de la mitad, porque el límite inferior lo fija el propio adversario y no nuestra colección. *Lo que esto hace con `KJ-2` es lo interesante:* **el recuento público se equivoca en las dos direcciones a la vez** —sobra un 19 % en entradas y falta un 54 % en objetivos—, y por eso no sirve corregirlo con un factor. **Confianza: alta para el límite inferior, moderada para el total verdadero**, que podría ser mayor si alguno de los dos sitios reinició su numeración. *Base:* medición propia sobre los ordinales de los enlaces de reclamación; la validez del ordinal como contador se prueba en `O-2.2`.

**KJ-4.** **La escalera de destape es un mecanismo de presión medible desde fuera, y dos de sus peldaños nunca llegaron arriba.** Cinco de las cuarenta y tres entradas llevan el nombre de la víctima censurado con asteriscos, y en tres casos el histórico conserva la secuencia completa. En el caso estadounidense, el nombre aparece el 26-09 con cinco caracteres tapados en la primera palabra y dos en la segunda, el 02-10 con casi todo tapado y el 04-10-2025 completo —`Standard Fiber`—, **los tres con el mismo ordinal 3**; en el caso indio, el 17-09 con seis caracteres tapados, el 18-09 con el dominio ya legible y el 20-09 con la razón social entera, ordinal 1. Los nombres literales de cada peldaño están en la tabla de `O-3` y en el `Anexo C`. **Las otras dos nunca se destaparon:** la del ordinal 5 del primer sitio y una entrada turca del 17-09-2025 siguen censuradas catorce meses después. Valoramos **muy probable** *(80–95 %)* que la censura progresiva sea una cuenta atrás de negociación, porque la secuencia es monótona en la dirección del destape y coincide con el ordinal; y valoramos **posible** *(40–60 %)* que un nombre que nunca se destapa indique pago o acuerdo. *La acotación de esa segunda mitad es grande y es nuestra:* **también lo explicaría que el actor perdiera interés, que el sitio cayera antes del plazo, o que nuestra colección no viera el destape.** No tenemos forma de distinguirlo con esta fuente. **Confianza: alta para el mecanismo, baja para la lectura de pago.** *Base:* medición propia sobre los nombres y ordinales; la interpretación de la censura como cuenta atrás es inferencia nuestra sin corroboración documental.

**KJ-5.** **La relevancia chilena de este actor es cero, y conviene decir sobre cuántas entradas se mide ese cero.** No hay ninguna víctima chilena en las cuarenta y tres entradas. **Pero tres de las cuarenta y tres no declaran país**, y las tres son precisamente entradas con el nombre censurado, de modo que **el cero es un cero sobre cuarenta de cuarenta y tres**. De las tres, una —la del ordinal 5 del primer sitio— nunca se destapó y por tanto **no se puede descartar por nombre**. Valoramos **muy probable** *(80–95 %)* que no hubiera víctimas chilenas, y explícitamente **no** *casi con certeza*, porque queda una entrada sin resolver. *Consecuencia, y es la que decide el veredicto de §3.5:* este expediente **no justifica ninguna medida defensiva específica** por victimología chilena. **Confianza: alta.** *Base:* medición propia sobre el campo de país de las cuarenta y tres entradas, con el recuento de indecidibles declarado.

**KJ-6.** **El único foco regional medible es Perú, y la última reclamación de la vida del actor fue un organismo peruano de infraestructura crítica.** Cuatro de las cuarenta y tres entradas son peruanas —el 9,3 %, cuarto país del expediente tras Estados Unidos (9), India (8) y Turquía (6)— y la quinta latinoamericana es mexicana. Las cuatro peruanas son **dos organismos del Estado** —la **Autoridad Nacional del Agua** (`ana.gob.pe`) y la **Superintendencia Nacional de Fiscalización Laboral**— y **dos agroindustriales**. La de la autoridad del agua lleva el **ordinal 40 del segundo sitio, con fecha 08-01-2026**: es **una de las dos últimas reclamaciones** antes de que la marca callara. Valoramos **probable** *(55–80 %)* que la concentración peruana sea selección y no azar, porque cuatro de cuarenta y tres en un país de ese tamaño económico está por encima de lo que cabría esperar y dos de las cuatro son del mismo sector institucional; y **poco probable** *(20–45 %)* que el 11,6 % latinoamericano resultante signifique nada sobre intención regional, porque son **cinco entradas con `n`=43**. **Confianza: moderada.** *Base:* medición propia; la lectura de selección es inferencia nuestra sobre `n` pequeño y queda expresamente acotada por la regla de `cti-recuentos-no-son-medidas`.

**KJ-7.** **La fecha de fin que circula en las fuentes públicas —20 de enero de 2026— no es una fecha de actividad del adversario: es una fecha de recolección nuestra.** Ese día el agregador incorporó **cinco entradas de golpe**, con fechas de ataque repartidas entre el **15-10-2025 y el 16-01-2026** y **ninguna con enlace de reclamación**. La última fecha de ataque real del expediente es el **16-01-2026**. Valoramos **casi con certeza** *(≥99 %)* que el 20-01-2026 sea un evento de colección y no de publicación del actor, porque cinco entradas con tres meses de dispersión en sus fechas de ataque no se publican el mismo día, y porque son exactamente las cinco que carecen de enlace. *Y la consecuencia general:* **cualquier informe que tome la última observación de este agregador como fecha de cese del actor se equivoca en cuatro días en este caso**, y la dirección del error no es predecible. Es el mismo error de familia que `CTI-2026-045` documentó seis veces con la ausencia en un feed, aplicado aquí al extremo del intervalo. **Confianza: alta.** *Base:* medición propia sobre los campos de fecha de ataque y de observación de las cuarenta y tres entradas.

**KJ-8.** **La marca no legó su catálogo a nadie: cero víctimas comunes con las otras doscientas veintiséis marcas del censo. Pero eso refuta una clase de cambio de marca y no todas.** Cruzados los treinta y nueve nombres normalizados del expediente contra **17.942 registros de 2025 y 2026**, no aparece **ni una** reclamada por otra marca. El instrumento está validado con control positivo en los mismos datos: el par `eldorado` → `blacklock`, que `CTI-2026-055` documentó como sucesión real, da **47 nombres comunes** con el mismo normalizador. Valoramos **casi con certeza** *(≥99 %)* que no hubo sucesión de catálogo. *Y aquí se aplica sin cambios el límite que `CTI-2026-066` estableció ayer:* **este eje mide sucesión de catálogo y NO identidad de operador**, y un operador que cierra una marca tiene todas las razones para no republicar el catálogo viejo. De modo que **no sabemos si los operadores siguen trabajando bajo otro nombre**, y con esta fuente no podemos saberlo. Valoramos esa posibilidad **posible** *(40–60 %)*, que es el grado que permite la ausencia de evidencia en cualquier dirección. **Confianza: alta para el catálogo, nula para el operador.** *Base:* medición propia con control positivo reproducible; el límite del método es el publicado en `CTI-2026-066` `KJ-3`.

**KJ-9.** **El instrumento que hace posible este informe sólo alcanza a ocho de doscientas veintisiete marcas, y ninguna de las tres que más daño hacen en Chile está entre ellas.** De las 227 marcas con reclamaciones en el censo de 2025 y 2026, sólo **ocho** publican un ordinal en el enlace de reclamación con suficientes casos para medir: `direwolf`, `spacebears`, `global secret group`, `vortex`, `blackshrantac`, `obscura`, `curious worm` y `crazyhunter`. **Qilin, LockBit y Clop no lo hacen**, de modo que para los actores que concentran la victimología chilena **este instrumento no está disponible** y el problema que `CTI-2026-062` planteó sigue abierto para ellos. Valoramos **casi con certeza** *(≥99 %)* que la cobertura del instrumento sea del 3,5 % de las marcas, porque es un recuento directo. *Consecuencia de colección:* la vía para los demás no es el contador sino **la paginación del propio sitio**, y eso exige recolección propia que esta cartera no hace. **Confianza: alta.** *Base:* medición propia sobre los enlaces de reclamación de los 17.942 registros del censo.

**KJ-10.** **Donde el instrumento sí alcanza, el agregador público se deja fuera alrededor de un tercio del catálogo, de forma sistemática y en la misma dirección siempre.** Las ocho marcas medibles dan coberturas del **42 %, 68 %, 69 %, 69 %, 79 %, 80 %, 86 % y 100 %** —media del 74 %, mediana del 74 %— sobre 486 reclamaciones. **Ninguna supera el 100 % y siete de las ocho quedan por debajo**, lo que descarta que el hueco sea ruido simétrico. Valoramos **muy probable** *(80–95 %)* que la subcobertura sea una propiedad estructural de la recolección y no un accidente de estas marcas, porque aparece en ocho catálogos independientes con el mismo signo; y **probable** *(55–80 %)* que el orden de magnitud —en torno a un cuarto o un tercio— se traslade a marcas sin contador. *Lo que no se puede hacer con esto:* **corregir un recuento multiplicándolo por 1,35**, porque `KJ-2` y `KJ-3` demuestran que el mismo expediente puede sobrar y faltar a la vez. **Confianza: alta para las ocho medidas, moderada para la extrapolación.** *Base:* medición propia; el detalle por sitio está en el `Anexo B`.

**KJ-11.** **Toda la literatura pública técnica sobre este actor cabe en unas ciento cuarenta palabras que no citan ni una fuente, y eso hace que la capa de técnicas de este expediente sea una brecha y no un hallazgo.** La única página legible de las tres consultadas es una entrada de glosario que afirma doble extorsión **sin citar muestra, informe ni víctima**, presenta el vector de acceso inicial como **sospecha** —*«is suspected to rely on compromised credentials, phishing, or exposed remote services»*—, **no contiene ni un indicador** —ni fichero, ni extensión, ni nota de rescate, ni resumen criptográfico, ni dirección, ni CVE—, **no cita ni un identificador ATT&CK** y **no cuenta víctimas**; además su fecha de actualización no encaja con su propio texto. Las otras dos no se pudieron leer: una devuelve 403 y la otra agota el tiempo de espera. Valoramos **casi con certeza** *(≥99 %)* que no exista análisis técnico público de este actor a esta fecha. *Consecuencia, y es la honesta:* **este informe no puede decir si el actor cifraba o sólo robaba datos**, no puede nombrar su vector de acceso y no puede poblar una tabla de técnicas por debajo de la capa de impacto. Las dos técnicas de `T-2` son **las dos que nuestra propia observación sostiene** y ninguna más. **Confianza: alta.** *Base:* lectura directa de las tres páginas el 02-12-2026, con el estado de cada una declarado en el `Anexo D`.

---
## 2. Resumen ejecutivo

<!-- cti:detalle -->

**BLACKSHRANTAC fue una operación de extorsión que publicó durante cuatro
meses y se apagó.** Su primera reclamación con fecha de ataque es del
**17-09-2025** y la última del **16-01-2026**; desde entonces, **casi once
meses de silencio**. Un mapa comercial de actores fechado el 01-12-2026 la
sigue listando como actor vivo, y ese desajuste es por sí mismo un dato para
quien consuma ese mapa.

**Este informe no existe por el actor. Existe por el instrumento que el actor
dejó accidentalmente a la vista.** Los dos sitios de filtración de
BLACKSHRANTAC numeran sus objetivos en la propia dirección de la
reclamación —`…onion/targets/40`—, y ese número es **una regla de medir que no
depende de nuestra colección ni de la del agregador**: la escribió el
adversario.

**Aplicada, dice tres cosas que se contradicen sólo en apariencia.** Primera:
las cuarenta y tres entradas que el agregador publica son **treinta y seis
víctimas**, porque tres se repiten con el sufijo legal cambiado y otras cuatro
son peldaños de una escalera de destape progresivo del nombre. Segunda: los
contadores de los dos sitios declaran **al menos setenta y nueve objetivos**,
de modo que lo público cubre **menos de la mitad**. Y tercera, que es la que
importa para cualquiera que use estos recuentos: **el error va en las dos
direcciones a la vez**, sobra un 19 % en entradas y falta un 54 % en objetivos,
y por eso **no se arregla con un factor de corrección**.

**El instrumento generaliza poco y hay que decirlo:** de las 227 marcas con
actividad en el censo de 2025 y 2026, sólo **ocho** publican ordinal. Ninguna
de las tres que concentran la victimología chilena —Qilin, LockBit, Clop— está
entre ellas. Pero donde sí alcanza, el resultado es consistente: **siete de las
ocho marcas tienen cobertura inferior al 100 %, con media y mediana del 74 %**.

**La relevancia chilena de este actor es cero, medida, y el veredicto de §3.5
es BAJO sin matices.** La única concentración regional es peruana: cuatro
entradas, dos de ellas organismos del Estado —la Autoridad Nacional del Agua y
la Superintendencia Nacional de Fiscalización Laboral—, y la del agua es **una
de las dos últimas reclamaciones de la vida del actor**. Eso no justifica una
medida defensiva chilena por victimología; justifica, como mucho, que las
instituciones chilenas homólogas sepan que el sector fue objetivo en un país
vecino.

**Y hay una brecha que este informe no puede cerrar ni disimular.** La
literatura pública sobre BLACKSHRANTAC es **una entrada de glosario de unas
ciento cuarenta palabras** que declara el vector de acceso como *sospecha*, no
aporta ni un indicador y no cita ni una fuente. **No sabemos si este actor
cifraba o sólo robaba datos.** La tabla de técnicas de `T-2` tiene **dos
entradas**, que son las dos que nuestra propia observación sostiene, y el resto
está en §14 como brecha declarada.

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

Tres, y conviene separarlas porque tienen valor muy distinto:

1. **¿Qué fue BLACKSHRANTAC y qué relevancia tiene para Chile?** Respuesta
   corta: una operación de cuatro meses con foco en Estados Unidos, India y
   Turquía, un bolsillo peruano, y **cero relevancia chilena medida**.
2. **¿Cuánto de lo que un adversario reclama llega a los recuentos que esta
   cartera usa?** Respuesta: **menos de la mitad, en este caso**, y el camino
   para medirlo es el contador del propio adversario.
3. **¿Se fue la marca a otra parte?** Respuesta: **no se llevó el catálogo**, y
   con esta fuente no se puede decir más.

### 3.2 Qué NO responde

- **No dice si el actor cifraba.** No hay muestra pública ni análisis (`G-1`).
- **No dice cómo entraba.** El único vector publicado es una sospecha sin
  respaldo (`G-2`, `KJ-11`).
- **No dice si los operadores siguen activos bajo otro nombre.** El eje de
  catálogo no mide eso (`KJ-8`, `G-5`).
- **No dice cuánto robó.** Tres de las cuarenta y tres entradas declaran tamaño
  de datos y **ninguna** declara cifra de rescate.

### 3.3 Fuentes y grados

| # | Fuente | Qué aporta | Grado |
|---|---|---|---|
| 1 | **Histórico completo de reclamaciones del actor en un agregador público** (43 registros, 17 campos) | Toda la cronología, los ordinales, los dos sitios y la victimología | `C2` — proveedor, reproducible, campos derivados conocidos |
| 2 | **Censo completo de reclamaciones de 2025 y 2026** del mismo agregador (17.942 registros, 227 marcas) | La prueba de linaje de `KJ-8` y el alcance del instrumento de `KJ-9` | `C2` |
| 3 | **Catálogo del proveedor de marcas conocidas** (434 entradas) | El control que distingue «catálogo vacío» de «nombre no reconocido» (`O-5.2`) | `C2` |
| 4 | **MITRE ATT&CK Enterprise v20.1** (1.158 técnicas) | Verificación de las dos técnicas de `T-2` por estado de revocación | `A1` |
| 5 | **Entrada de glosario de un proveedor de seguridad**, ~140 palabras, leída el 02-12-2026 | **Casi nada, y eso es el hallazgo `KJ-11`.** Doble extorsión afirmada sin respaldo; vector declarado como sospecha | `D4` — proveedor sin fuente primaria ni indicador |
| 6 | **Dos páginas más que no se pudieron leer** (403 y tiempo de espera agotado) | Nada. **Se declaran como brecha de colección y no como ausencia de contenido** (`G-3`) | — |

**Las descripciones de víctima del agregador vienen marcadas por la propia
fuente como `[AI generated]`**, y una de ellas —la de la autoridad del agua
peruana— dice literalmente `N/A`. **No se usan como evidencia en ningún punto
de este informe**, y se señala aquí porque quien lea esa fuente las encontrará
redactadas con aplomo.

### 3.4 Lo que esta cartera hizo distinto esta vez

**El control que separa un cero de una ausencia.** Al reproducir los once pares
de `CTI-2026-055` sobre el histórico completo, **nueve dieron cero** y la
tentación era publicar que la prueba de catálogo depende de la ventana. **Era
falso.** Los nueve ceros corresponden **exactamente** a los nueve nombres que
**no figuran** en el catálogo de 434 marcas del proveedor: `hiveleak`,
`killsecurity`, `ransomedvc`, `bashe`, `ragroup`, `dunghill_leak`,
`unsafeleak`, `ransomblog_noname` y `soul`. El endpoint por grupo **sólo
responde al nombre canónico**, y devuelve lista vacía para los demás. **Una
lista vacía no es un catálogo vacío: es un nombre que la fuente no reconoce**,
y es el mismo error de familia que `CTI-2026-045` documentó seis veces. El
control está en `O-5.2`.

### 3.5 Veredicto

<!-- cti:table highlight="Chile" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile** | **BAJA** | **Cero víctimas chilenas** sobre 40 de 43 entradas con país declarado, y **once meses sin publicaciones** (`KJ-5`, `KJ-7`) |
| **Relevancia para Latinoamérica** | **BAJA-MEDIA, y sólo para Perú** | 4 entradas peruanas de 43, dos de ellas organismos del Estado; 1 mexicana (`KJ-6`) |
| **Actividad actual** | **SIN PUBLICACIONES desde el 16-01-2026** | Última fecha de ataque del histórico; la fecha de fin que circula —20-01— es un evento de colección (`KJ-7`) |
| **Capacidad técnica conocida** | **INDETERMINADA** | No hay muestra, análisis ni indicador público (`KJ-11`, `G-1`, `G-2`) |
| **Valor del expediente** | **ALTO, y es metodológico** | Primer instrumento de esta cartera para medir el catálogo de un adversario con su propio contador (`KJ-2`, `KJ-3`, `KJ-10`) |
| **Acción defensiva específica que justifica** | **NINGUNA por victimología** | Lo que justifica es **recalibrar cómo esta cartera cuenta víctimas** (`X-1`, `I-1`) |

---
# NIVEL ESTRATÉGICO

## E-1. La forma de una vida de cuatro meses

<!-- cti:detalle -->

**La curva de actividad de este actor es un pico y una caída**, y se lee mejor
por fecha de ataque que por fecha de observación, por las razones que `O-4`
explica.

<!-- cti:bars -->

| Mes | Reclamaciones |
|---|---|
| 2025-09 | 8 |
| 2025-10 | **17** |
| 2025-11 | 10 |
| 2025-12 | 5 |
| 2026-01 | 3 |

**Diecisiete de las cuarenta y tres —el 40 %— caben en octubre de 2025**, y
desde ahí cae de forma monótona hasta apagarse. No hay un segundo pico, no hay
reinicio y no hay el patrón de hueco-y-vuelta que `CTI-2026-066` midió en otra
marca. **Es una curva de operación que se agota, no de operación que pausa.**

**La acotación que esta cartera se debe a sí misma**, y que aquí vale doble: lo
que se mide es **publicación**, no operación. `CTI-2026-045` documentó seis
veces que la ausencia en una fuente no es retirada del adversario. Lo que
podemos afirmar es que **esta marca no publica desde enero de 2026**; lo que no
podemos afirmar es que las personas detrás hayan parado (`KJ-8`, `G-5`).

## E-2. Perú, y por qué es el único foco regional que admite lectura

<!-- cti:detalle -->

| País | Entradas | % |
|---|---|---|
| Estados Unidos | 9 | 20,9 % |
| India | 8 | 18,6 % |
| Turquía | 6 | 14,0 % |
| **Perú** | **4** | **9,3 %** |
| *(sin país declarado)* | *3* | *7,0 %* |
| Corea del Sur | 2 | 4,7 % |
| Reino Unido · Australia · Indonesia · Tailandia · Bulgaria · Malasia · Catar · Egipto · Emiratos · **México** · Senegal | 1 cada uno | 2,3 % |

**Perú es el cuarto país del expediente y el único de Latinoamérica con más de
una entrada.** Las cuatro son:

| Víctima | Sector | Sitio | Ordinal | Fecha de ataque |
|---|---|---|---|---|
| **Superintendencia Nacional de Fiscalización Laboral** (SUNAFIL) | Gobierno | A | 31 | 2025-11-12 |
| **Carvimsa** | Manufactura *(agroindustria azucarera)* | A | 26 | 2025-11-13 |
| **Agrícola Cerro Prieto** | Agricultura y alimentación | A | 38 | 2025-12-23 |
| **Autoridad Nacional del Agua** (`ana.gob.pe`) | Gobierno | B | **40** | **2026-01-08** |

**Dos patrones, y los dos son del mismo tipo.** Los cuatro objetivos peruanos
se reparten en **dos organismos reguladores del Estado** y **dos empresas
agroindustriales de exportación**; y **tres de los cuatro están en el primer
sitio en una franja de seis semanas**, mientras el cuarto es de las últimas
reclamaciones de la vida del actor, ya en el segundo sitio.

**La Autoridad Nacional del Agua merece una frase aparte** porque es el
objetivo de este expediente con mayor consecuencia potencial: es el organismo
que administra el recurso hídrico de un país donde la agricultura de
exportación depende de riego, **y las otras dos víctimas peruanas no estatales
son exactamente agricultura de exportación con riego tecnificado**. No tenemos
evidencia de que la secuencia fuera intencionada y **no la presentamos como
tal**; se consigna porque la coincidencia sectorial es observable y porque el
orden temporal —primero el regulador laboral y las agroindustrias, al final el
regulador del agua— es compatible con reconocimiento previo y es igualmente
compatible con azar en `n`=4 (`G-6`).

## E-3. Chile: el cero, y qué licencia

<!-- cti:note type="warn" -->

> **El cero chileno de este expediente es un cero, no una laguna, pero se mide
> sobre cuarenta de cuarenta y tres entradas.** Las tres restantes no declaran
> país y las tres llevan el nombre censurado. Dos de ellas se destaparon más
> tarde —una resultó estadounidense— y **una sigue sin destapar catorce meses
> después**: la del ordinal 5 del primer sitio (`Anexo C`, fila 7). Por eso `KJ-5` dice *muy probable* y no
> *casi con certeza*: queda una entrada que no se puede descartar por nombre.

**Lo que el cero licencia**, y no es nada: la prioridad de este actor en la
cola de trabajo de esta cartera es **la más baja de los huecos pendientes por
victimología**, y el motivo por el que se escribió este expediente es el
instrumento de `X-1` y no el adversario.

**Lo que el cero NO licencia:** concluir que el sector no es objetivo. Los dos
organismos peruanos tienen homólogos chilenos evidentes —la **Dirección General
de Aguas** y la **Dirección del Trabajo**—, y la lectura prudente no es «este
actor viene a por ellos», que sería invención, sino **«un actor de extorsión
seleccionó dos reguladores sectoriales del Estado en un país vecino en el mismo
trimestre»**, que es un dato de contexto para esas instituciones y nada más.
Queda como `I-2`.

## E-4. Una marca viva en un mapa y muerta en los datos

<!-- cti:detalle -->

**Un mapa comercial de actores fechado el 01-12-2026 lista a BLACKSHRANTAC
entre sus actores.** La medición de este informe, del día siguiente, dice que
**no publica desde el 16-01-2026**: diez meses y medio.

**Eso no es un error del mapa necesariamente**, y conviene ser justo: un mapa
de actores puede listar deliberadamente marcas históricas, y la permanencia de
una marca en un catálogo de seguimiento es defendible mientras no se sepa si
los operadores volverán. **Lo que sí es un problema es consumir ese mapa como
lista de amenazas vigentes sin comprobar la última actividad de cada entrada**,
porque el mapa no publica ese campo.

**La contramedida es barata y esta cartera ya la tiene montada:** una consulta
por marca al histórico devuelve la última fecha de ataque, y el ciclo de
vigilancia diaria lo hace ya para la cartera propia. Queda como `I-3`:
**aplicarla a todas las entradas del mapa antes de volver a usarlo para
priorizar.**

## E-5. El estado de la literatura pública, que es casi su ausencia

<!-- cti:detalle -->

Se consultaron tres páginas el **02-12-2026**. **Una cargó.**

**La que cargó** es una entrada de glosario de un proveedor de seguridad, de
unas **ciento cuarenta palabras**, con autoría nominal y fecha de actualización
declarada. Afirma **doble extorsión** —*«encrypting victim systems while
threatening to leak stolen data»*— **sin citar muestra, informe ni víctima**:
es la descripción del modelo de negocio del género, no un hallazgo sobre este
actor. Presenta el acceso inicial como **sospecha** explícita. **No contiene
ningún indicador de ningún tipo.** No cita ningún identificador ATT&CK. No
cuenta víctimas, ni da fecha de inicio ni de fin; dice que el grupo *«emergió
este año»* y su propia fecha de actualización no encaja con eso.

**Las dos que no cargaron** devolvieron, respectivamente, un **403** —fallo
permanente— y **tiempo de espera agotado en dos intentos**. **Se declaran como
brecha de colección** (`G-3`) y **no** como páginas sin contenido: no las hemos
leído y no decimos qué dicen.

<!-- cti:note type="info" -->

> **Por qué esto se escribe en el nivel estratégico y no en una nota al pie.**
> Un expediente cuya única literatura es una entrada de glosario sin fuentes
> **no admite la estructura habitual de esta cartera**, en la que el nivel
> táctico y técnico se construyen sobre análisis publicado y la medición propia
> los corrobora. Aquí **la medición propia es casi todo**, y decirlo por
> adelantado es lo que permite al lector calibrar el resto. Es también la razón
> de que la tabla de técnicas tenga dos filas: **las dos que sostiene nuestra
> propia observación**, ni una más.

---
# NIVEL OPERACIONAL

## O-1. Dos sitios a la vez, y las tres pruebas de que no son espejos

<!-- cti:detalle -->

Las cuarenta y tres reclamaciones llevan enlace a **dos direcciones de servicio
oculto distintas**, y ocho no llevan enlace:

| Sitio | Dirección | Entradas | Primera observación | Última | Ordinales vistos | Máximo |
|---|---|---|---|---|---|---|
| **A** | `b2ykcy2gcug4gnccm6hnrb5xapnresmyjjqgvhafaypppwgo4feixwyd.onion` | 22 | 2025-09-20 | 2025-12-23 | 20 | **38** |
| **B** | `jvkpexgkuaw5toiph7fbgucycvnafaqmfvakymfh5pdxepvahw3xryqd.onion` | 13 | 2025-10-13 | 2026-01-08 | 13 | **41** |
| — | *(sin enlace)* | 8 | 2025-09-17 | 2026-01-20 | — | — |

La hipótesis barata es que **B es la mudanza de A**: el actor pierde el sitio,
levanta otro y renumera. **Las tres pruebas la descartan, y son independientes
entre sí.**

### O-1.1 Primera prueba: cero víctimas comunes

De las 22 víctimas del sitio A y las 13 del sitio B, **ninguna aparece en los
dos**. Un espejo con renumeración produciría **el mismo conjunto de víctimas en
distinto orden**; el conjunto es disjunto. Una mudanza con catálogo abandonado
también produciría disjunción, y por eso hace falta la tercera prueba.

### O-1.2 Segunda prueba: el mismo ordinal lleva víctimas distintas

Tres ordinales aparecen en los dos sitios, **y en cada caso la víctima es
otra**:

| Ordinal | Sitio A | Sitio B |
|---|---|---|
| **4** | Organismo tributario de Senegal · 2025-09-25 | Empresa de seguridad de Corea del Sur · 2025-10-17 |
| **5** | Entrada censurada · 2025-09-26 | Aseguradora de Emiratos · 2025-10-16 |
| **6** | Fabricante mexicano de electrónica · 2025-10-10 | Distribuidor de Catar · 2025-10-20 |

**Esto es lo que descarta el espejo de forma limpia.** Dos vistas del mismo
catálogo no pueden asignar el número 4 a dos organizaciones de dos continentes.
**Son dos series de numeración independientes**, lo que implica dos catálogos.

### O-1.3 Tercera prueba: setenta y un días de solapamiento

El sitio A se observa del **20-09** al **23-12-2025**; el sitio B, del **13-10**
al **08-01-2026**. **Se solapan setenta y un días**, y en ese intervalo los dos
reciben entradas nuevas: **A suma catorce y B suma once**. **Una mudanza no deja
el sitio viejo publicando catorce objetivos nuevos durante dos meses y medio.**

<!-- cti:note type="info" -->

> **Por qué importa para algo más que para este expediente.** Un agregador que
> trate las dos direcciones como el mismo sitio —o que las trate como el mismo
> actor sin distinguir el catálogo— **mezcla dos numeraciones y produce la
> cifra equivocada en `O-2.3`**. Y eso no es hipotético: el cálculo ingenuo da
> **73 %** de cobertura y el correcto **42 %**, treinta y un puntos de
> diferencia (`Anexo B`).

## O-2. El contador del adversario como regla de medir

### O-2.1 Qué es exactamente

<!-- cti:detalle -->

El enlace de reclamación de este actor tiene esta forma:

```
http://b2ykcy2gcug4gnccm6hnrb5xapnresmyjjqgvhafaypppwgo4feixwyd.onion/targets/26
http://jvkpexgkuaw5toiph7fbgucycvnafaqmfvakymfh5pdxepvahw3xryqd.onion/targets/40
```

El número final es **el identificador que el propio sitio asigna a cada
objetivo**. Si es un contador secuencial, entonces **su valor máximo observado
es un límite inferior del número de objetivos que el actor ha publicado**, y
ese límite **no depende de nuestra colección ni de la del agregador**: lo fija
el adversario.

### O-2.2 La prueba de que es un contador y no un identificador cualquiera

<!-- cti:detalle -->

**La comprobación es la monotonía contra la fecha de ataque.** Si el número se
asigna al publicar, los ordinales bajos deben llevar fechas tempranas.

| Sitio | Pares consecutivos | Inversiones de fecha | Monotonía |
|---|---|---|---|
| **A** | 21 | 5 | **76 %** |
| **B** | 12 | 3 | **75 %** |

**Tres de cada cuatro pares respetan el orden, y las inversiones tienen una
explicación observable:** se concentran en los **lotes publicados el mismo
día**. En el sitio A, los ordinales 25 a 30 llevan todos fecha **13-11-2025** y
el 31 lleva **12-11**; dentro de un lote el orden interno es arbitrario, y eso
produce inversiones de un día sin romper el contador.

Valoramos **muy probable** *(80–95 %)* que sea un contador secuencial de
publicación. **Lo que no podemos descartar** es que alguno de los dos sitios
reiniciara su numeración en algún momento, lo que haría que el límite inferior
de `KJ-3` fuera **todavía más bajo** de lo real: el error, si existe, va en la
dirección de subestimar al adversario.

### O-2.3 Aplicado: cuánto se ve

<!-- cti:stats -->

| Medida | Valor |
|---|---|
| Entradas que el agregador publica | **43** |
| Entradas tras colapsar sufijos legales duplicados | **40** |
| **Víctimas distintas reales** | **36** |
| Ordinales distintos observados | **33** |
| Víctimas sin ordinal observable | **3** |
| **Objetivos declarados por los contadores (38 + 41)** | **≥ 79** |
| **Cobertura por ordinal** | **33 / 79 = 42 %** |
| **Cobertura por víctima** | **36 / 79 = 46 %** |
| **Inflación del recuento publicado** | **43 vs 36 = +19 %** |
| **Déficit frente al catálogo declarado** | **36 vs 79 = −54 %** |

**Los dos caminos de cálculo reconcilian exactamente**, y eso es la
comprobación interna que da confianza al número: 33 ordinales distintos más 3
víctimas sin ordinal son **36**, que es el mismo 36 al que llega la vía
independiente de colapsar duplicados y peldaños de la escalera.

**Los ordinales que faltan, uno por uno.** En el sitio A faltan **dieciocho** de
treinta y ocho —`7`, `8`, `9`, `10`, `11`, `12`, `14`, `15`, `16`, `17`, `18`,
`19`, `20`, `21`, `22`, `23`, `24` y `35`—, con **un hueco corrido del 7 al 24**
roto sólo por el 13. En el sitio B faltan **veintiocho** de cuarenta y uno,
incluido todo el tramo del 25 al 39. **Cada ausencia es un objetivo que el actor
numeró y que no está en ningún recuento público.**

**El hueco corrido del sitio A merece una lectura aparte, porque tiene fechas y
no es ruido aleatorio.** El ordinal 6 se observa el **10-10-2025** y el 25 el
**13-11**; entre los dos el sitio numeró **dieciocho objetivos y la fuente vio
uno**, el 13, el 31-10. Y lo decisivo: **en ese mismo intervalo la fuente estaba
capturando el sitio B con normalidad** —ocho de sus trece entradas son del 13-10
al 31-10—. De modo que el déficit **no es una caída general de la recolección
sino un hueco específico del sitio A**, concentrado en treinta y cuatro días.
Eso lo hace **potencialmente recuperable** por quien tenga archivo de ese
intervalo, y es `I-4`.

## O-3. La escalera de destape

<!-- cti:detalle -->

**Cinco de las cuarenta y tres entradas llevan el nombre de la víctima
censurado con asteriscos**, y en dos casos el histórico conserva la secuencia
completa de destape:

<!-- cti:timeline -->

| Fecha | Nombre publicado | Ordinal |
|---|---|---|
| 2025-09-26 | `Sta***** Fib**.com` | 3 |
| 2025-10-02 | `S*** F***.com` | 3 |
| 2025-10-04 | `Standard Fiber` *(Estados Unidos)* | 3 |
| 2025-09-17 | `kli******erg.in` | — |
| 2025-09-18 | `klingLnberg.in` | — |
| 2025-09-20 | `Klinglnberg india pvt ltd` *(India)* | 1 |

**El mecanismo es una cuenta atrás pública.** El actor publica primero una
silueta del nombre, suficiente para que la víctima se reconozca y para que
nadie más la identifique; luego destapa más; luego el nombre completo. En el
caso estadounidense el recorrido dura **ocho días**; en el indio, **tres**.

**Y dos nunca llegaron arriba.** La entrada de ordinal 5 del sitio A, del
26-09-2025, y una entrada turca del 17-09-2025 **siguen censuradas** —sus
nombres literales, en la tabla de arriba y en el `Anexo C`—. La
lectura tentadora es que **pagaron**, y es sólo una de varias:

| Lectura | A favor | En contra |
|---|---|---|
| **Pagaron o negociaron** | Es el resultado que el mecanismo busca | No tenemos ninguna confirmación, y el actor no publica estado de negociación |
| **El actor perdió interés** | Ocurre, y `n`=2 | No explica por qué sí destapó las otras tres |
| **El sitio cayó antes del plazo** | El sitio A deja de recibir entradas el 23-12 | Las dos censuradas son de septiembre, tres meses antes |
| **Nuestra colección no vio el destape** | **Es la más probable de las tres alternativas**, dado que la cobertura es del 42 % (`KJ-3`) | — |

**Por eso `KJ-4` valora la lectura de pago como *posible* y no más**, y por eso
la cuarta fila de esa tabla está marcada: **la propia subcobertura que este
informe mide es la explicación competidora más fuerte de su propia
observación.** Es la clase de salvedad que un expediente que presume de
instrumento tiene la obligación de hacerse a sí mismo.

<!-- cti:note type="warn" -->

> **Consecuencia directa para cualquier recuento de víctimas de esta fuente.**
> Un raspado que indexe por nombre de víctima **cuenta tres víctimas donde hay
> una** cada vez que captura los tres peldaños. No es un defecto del agregador:
> es que **el nombre no es una clave estable** mientras la extorsión está en
> curso. **La clave estable es el ordinal**, y sólo ocho marcas de 227 lo
> publican (`KJ-9`).

## O-4. Las fechas: una es medida y la otra es nuestra

<!-- cti:detalle -->

| Medida | Valor |
|---|---|
| Entradas con fecha de ataque | **43 de 43** |
| Entradas con fecha de observación | **43 de 43** |
| **Entradas en que las dos coinciden al día** | **36 de 43 = 83,7 %** |
| Entradas con desfase real | **7** |

**El 83,7 % de coincidencia es más alto que el 66,3 % que `CTI-2026-062` midió
sobre los 9.778 registros de aquel expediente**, y apunta en el mismo sentido:
**la fecha de ataque de esta fuente es, en la gran mayoría de los casos, la
fecha de observación copiada**. No es una medida independiente.

**Los siete desfases son los informativos**, y se parten en dos grupos:

| Víctima | País | Fecha de ataque | Observación | Desfase |
|---|---|---|---|---|
| Organismo tributario | Senegal | 2025-09-25 | 2025-09-29 | 4 d |
| **SUNAFIL** | **Perú** | **2025-11-12** | **2025-11-21** | **9 d** |
| `PKT QS` | Reino Unido | 2026-01-16 | 2026-01-20 | 4 d |
| `Cabinets 2000 Inc` | EE. UU. | 2025-10-15 | **2026-01-20** | **97 d** |
| `ETC Companies` | EE. UU. | 2025-10-19 | **2026-01-20** | **93 d** |
| `HexaCream Dental Laboratory` | Tailandia | 2025-11-28 | **2026-01-20** | **53 d** |
| `SCHNEIDER PROTOTYPING INDIA` | India | 2025-12-20 | **2026-01-20** | **31 d** |

**Los cuatro últimos comparten la misma fecha de observación —el 20-01-2026—
y ninguno tiene enlace de reclamación.** Junto con `PKT QS`, son **cinco
entradas recogidas el mismo día con fechas de ataque repartidas en tres
meses**. Eso no es una tanda de publicaciones del actor: **es un evento de
recolección**, y es lo que sostiene `KJ-7`.

**La consecuencia práctica es una fecha que circula y es falsa.** Quien tome la
última observación de esta fuente como fecha de cese del actor escribirá
**20-01-2026**; la última fecha de ataque es **16-01-2026**. Cuatro días de
error en este caso, **y la dirección no es predecible**: un evento de
recolección tardío empuja la fecha hacia delante, y una entrada que la fuente
nunca ve la empuja hacia atrás.

## O-5. ¿Se fue la marca a algún sitio?

### O-5.1 La prueba de catálogo, y su resultado

<!-- cti:detalle -->

Cruzados los **39 nombres normalizados** del expediente contra el censo
completo de 2025 y 2026 —**17.942 registros, 227 marcas**—, **ninguna otra
marca reclama ninguna de estas víctimas**. Cero.

**El control positivo, en los mismos datos y con el mismo normalizador**, es el
par que `CTI-2026-055` documentó como sucesión real:

| Par | Víctimas de A | Víctimas de B | Comunes | Lectura |
|---|---|---|---|---|
| `eldorado` → `blacklock` | 111 | 62 | **47** | **Sucesión de catálogo**, concordante con `CTI-2026-055` |
| `blackshrantac` → *(cualquiera)* | 39 | — | **0** | **Sin sucesión de catálogo** |

**El instrumento detecta un positivo cuando lo hay**, así que el cero es un
cero.

### O-5.2 El control que evitó publicar una conclusión falsa

<!-- cti:note type="warn" -->

> **Esta sección documenta un error que estuvo a punto de entrar en este
> informe, y la comprobación de dos minutos que lo detuvo.**
>
> Al reproducir los once pares de `CTI-2026-055` sobre el **histórico
> completo** —para comprobar si el eje de catálogo depende de la ventana de
> observación—, **nueve de los once dieron cero víctimas comunes** donde aquel
> informe había medido entre el 89 % y el 100 %. La conclusión que se insinuaba
> era llamativa: *«el solapamiento de catálogo es un artefacto de la ventana»*.
>
> **Era falsa.** Los nueve ceros corresponden **exactamente** a los nueve
> nombres que **no figuran en el catálogo de 434 marcas** del proveedor:
> `hiveleak`, `killsecurity`, `ransomedvc`, `bashe`, `ragroup`,
> `dunghill_leak`, `unsafeleak`, `ransomblog_noname` y `soul`. **El endpoint
> por grupo responde sólo al nombre canónico y devuelve lista vacía para los
> demás.** Los nueve ceros eran **nueve consultas fallidas**, no nueve
> catálogos vacíos.
>
> **La comprobación es el control de existencia del nombre**, y cuesta una
> consulta: pedir el catálogo de marcas y verificar que el nombre está antes de
> interpretar su respuesta. **Es el mismo error de familia que `CTI-2026-045`
> documentó seis veces** —la ausencia en una fuente no es la ausencia del
> fenómeno—, aquí aplicado a un nombre en vez de a un indicador.

**Dato lateral que el control deja, y que vale:** los nueve nombres ausentes
son **exactamente los segundos miembros de los pares que `CTI-2026-055`
identificó como registro duplicado**. De modo que **la duplicación de aquel
informe vive en las etiquetas de las entradas y no en el índice de marcas del
proveedor**. No podemos decir que el proveedor deduplicara su catálogo a raíz
de nada, porque no medimos su catálogo entonces; lo que podemos decir es
**dónde vive la duplicación**, y eso ya es útil para quien ingiera esa fuente.

### O-5.3 Y lo que la prueba no alcanza

**El eje de catálogo mide sucesión de catálogo y no identidad de operador**, y
ese límite lo estableció ayer `CTI-2026-066` `KJ-3`. Aplicado aquí:

- **Lo que queda refutado:** que alguna marca del censo heredara, republicara o
  reutilizara las víctimas de BLACKSHRANTAC. `casi con certeza`.
- **Lo que no queda tocado:** que las personas que operaron esta marca estén
  hoy operando otra con catálogo nuevo. **Un operador que cierra una marca
  tiene todas las razones para no republicar lo viejo**, de modo que el cero es
  **compatible con la continuidad de operador** y no la mide.

Valoramos esa continuidad **posible** *(40–60 %)*, que es el grado honesto para
una ausencia de evidencia en las dos direcciones, y queda como `G-5`. **Lo que
la decidiría no es este eje**: sería un alias de foro, un reutilizado de
infraestructura o un artefacto compartido en una muestra, y no tenemos ninguno
de los tres.

---
# NIVEL TÁCTICO

## T-1. Victimología: qué eligió, en la medida en que se puede decir

<!-- cti:detalle -->

| Sector *(etiqueta de la fuente)* | Entradas | % |
|---|---|---|
| Manufactura | **12** | 27,9 % |
| Tecnología | 8 | 18,6 % |
| *(sin determinar)* | 6 | 14,0 % |
| Servicios financieros | 4 | 9,3 % |
| **Gobierno y defensa** | **3** | 7,0 % |
| Comercio minorista y electrónico | 3 | 7,0 % |
| Servicios profesionales | 3 | 7,0 % |
| Agricultura y alimentación · Salud · Energía y suministros · Otros | 1 cada uno | 2,3 % |

**La lectura prudente es que no hay especialización sectorial.** Manufactura y
tecnología suman el 46 %, que es aproximadamente lo que suman en la población
general de víctimas de extorsión; y **el 14 % sin sector determinar** —que
incluye las entradas censuradas— limita cualquier inferencia fina.

**Lo que sí admite lectura es el tamaño.** Entre las cuarenta y tres hay
despachos de abogados de dos y tres socios (`TENAX Law Group PC`, `The Matlusky
Firm LLC`), preparadores de impuestos (`CCI Tax Pros, Inc`, `MultistateTax
Inc`), una carpintería (`Cabinets 2000`) y un laboratorio dental
(`HexaCream Dental Laboratory`), junto a tres organismos estatales y una
empresa de seguridad coreana cotizada. **Es la mezcla de un actor que toma lo
que encuentra**, no la de uno que selecciona por capacidad de pago.

**Y un dato que conviene no sobreinterpretar:** tres de las cuarenta y tres son
organismos del Estado —Senegal, Perú (dos)— y **los tres están en el tercio
superior de la vida del actor**. Con `n`=3 no se sostiene ninguna afirmación
sobre intención, y se consigna como observación.

## T-2. Mapa MITRE ATT&CK

<!-- cti:detalle -->

**Esta tabla tiene dos filas y eso no es un descuido: es el estado real de la
evidencia.** No hay muestra pública, no hay análisis de binario, no hay aviso
oficial y la única literatura legible no cita ni un identificador (`KJ-11`).
**Las dos técnicas que siguen son las dos que nuestra propia observación de los
sitios de filtración sostiene**, y ninguna de las dos está por debajo de la capa
de impacto y de desarrollo de recursos. Lo que falta está en §14 como brecha
declarada, **no rellenado con lo que suele hacer el género**.

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Impact | T1657 | Financial Theft | **Observación propia:** 43 reclamaciones de extorsión en dos sitios de filtración, con mecanismo de presión por destape progresivo del nombre documentado en `O-3`. La extorsión es el único efecto del que tenemos evidencia directa |
| Resource Development | T1583 | Acquire Infrastructure | **Observación propia:** dos servicios ocultos de Tor operados **simultáneamente** durante setenta y un días, con numeración independiente y conjuntos de víctimas disjuntos (`O-1`). Es infraestructura adquirida y mantenida por el actor, medida en nuestros propios datos |

**Las dos están verificadas contra ATT&CK Enterprise v20.1 (1.158 técnicas) por
estado de revocación**, no por existencia del identificador. La diferencia
importa y la cartera la aprendió por las malas: **una técnica revocada sigue
existiendo como identificador**, de modo que comprobar que existe no detecta
nada. El control positivo de la comprobación es `T0812`, que el catálogo marca
**revocada** y remite a `T1694.001`; el instrumento la detecta, así que la
verificación de estas dos filas vale.

## T-3. Lo que no se puede decir de la capa técnica, y por qué se dice así

<!-- cti:note type="warn" -->

> **No sabemos si este actor cifraba.** La única literatura legible afirma doble
> extorsión —cifrado más amenaza de filtración—, pero **lo afirma sin citar
> muestra, informe ni víctima**, y es la descripción genérica del modelo de
> negocio del género. Y hay una segunda afirmación en contra, cuya
> procedencia hay que declarar con cuidado: **un resultado de búsqueda atribuye
> a otro sitio de seguimiento la descripción de este actor como extorsión SIN
> cifrado**, es decir robo de datos sin programa cifrador. **Esa página no se ha
> leído**, de modo que lo que consta aquí es que **existe una contradicción
> entre descripciones de proveedor**, no el contenido de la segunda. **Las dos
> son de proveedor, ninguna trae evidencia, y se contradicen.** Esta cartera
> **no elige entre dos fuentes sin evidencia**: lo deja como `G-1` y no lo
> escribe en ninguna tabla.

**El vector de acceso inicial corre la misma suerte.** La única mención pública
lo da como **sospecha** explícita —credenciales comprometidas, suplantación de
identidad o servicios remotos expuestos—, que es la lista de las tres
posibilidades por defecto de cualquier operación de extorsión y por tanto **no
informa nada sobre ésta**. Queda como `G-2`.

**Y una consecuencia de esto que vale para toda la cartera.** Un expediente
puede ser valioso sin capa técnica, **si dice con precisión qué hueco tiene**.
Lo que no puede hacer es **rellenar el hueco con el perfil del género** y
presentarlo como caracterización del actor, porque entonces el lector recibe
una ficha que parece específica y es un promedio. **Este informe prefiere la
tabla de dos filas.**

---

# NIVEL TÉCNICO

## X-1. El instrumento, reproducible paso a paso

<!-- cti:detalle -->

**Lo que sigue es todo lo que hace falta para repetir la medición de `KJ-2` y
`KJ-3` sobre cualquier marca**, y por eso se escribe completo en vez de
describirse.

### X-1.1 Paso uno: traer el histórico y extraer el contador

El enlace de reclamación de cada entrada lleva, cuando el sitio numera, la
forma `//<servicio-oculto>.onion/<ruta>/<ordinal>`. **Hay que capturar el
servicio oculto y el ordinal por separado**, porque de ese par depende todo lo
demás:

```python
RE = re.compile(r"//([a-z2-7]{16,70})\.onion/([a-z/_-]*?)(\d{1,6})(?:[/?#]|$)", re.I)
# grupo 1 = servicio oculto · grupo 2 = ruta · grupo 3 = ORDINAL
```

### X-1.2 Paso dos: agrupar POR SITIO y no por marca

**Éste es el paso donde se cometen los errores**, y cuesta treinta y un puntos
en este expediente (`Anexo B`). El cálculo correcto es:

```
objetivos_declarados = Σ  max(ordinales del sitio s)        para cada sitio s
objetivos_vistos     = Σ  |ordinales distintos del sitio s|  para cada sitio s
cobertura            = objetivos_vistos / objetivos_declarados
```

**Lo que NO se puede hacer** es unir todos los ordinales de la marca y dividir
por el máximo global: eso supone una sola serie de numeración, y si hay dos
sitios con series independientes **el resultado sale inflado** porque el
denominador se queda en el máximo de uno de los dos.

### X-1.3 Paso tres: colapsar los duplicados, en dos pasadas distintas

**Primera pasada, mecánica.** Normalizar el nombre de la víctima quitando
acentos, sufijos legales y puntuación: colapsa `Cabinets 2000, LLC` con
`Cabinets 2000 Inc` y `PVT. LTD` con `PVT LTD`. En este expediente, **43 → 40**.

**Segunda pasada, que ningún normalizador hace.** Los peldaños de la escalera
de destape **tienen nombres distintos a propósito** y sólo el ordinal los une.
El procedimiento es: **agrupar por `(sitio, ordinal)` y quedarse con el nombre
más largo del grupo**. En este expediente, **40 → 36**.

**Y la comprobación interna que valida el resultado:** contar por el otro
camino —ordinales distintos más víctimas sin ordinal— y verificar que da el
mismo número. Aquí **33 + 3 = 36**. Si los dos caminos no coinciden, hay un
error en uno de los dos.

### X-1.4 Paso cuatro: el control que no se puede saltar

**Antes de interpretar una lista vacía, comprobar que el nombre existe.** El
endpoint por grupo responde sólo al nombre canónico; un nombre que la fuente no
reconoce devuelve **lista vacía, no error**. La consulta al catálogo de marcas
cuesta una petición y separa «catálogo vacío» de «nombre inexistente»
(§O-5.2). **Sin este control, nueve de once pares de prueba dan un cero falso.**

## X-2. La trampa de agrupar dos contadores

<!-- cti:detalle -->

**Aplicado a BLACKSHRANTAC, el cálculo ingenuo y el correcto difieren en
treinta y un puntos:**

| Cálculo | Ordinales vistos | Denominador | Cobertura |
|---|---|---|---|
| **Ingenuo** *(una sola serie)* | 30 distintos de la unión | 41 *(máximo global)* | **73 %** |
| **Correcto** *(por sitio)* | 20 + 13 = 33 | 38 + 41 = **79** | **42 %** |

**El ingenuo se equivoca dos veces en la misma dirección:** pierde los
ordinales que coinciden entre los dos sitios —el 4, el 5 y el 6, que son seis
objetivos distintos contados como tres— y **se queda con 41 como denominador
cuando el adversario declaró 79**.

**De las ocho marcas medibles, BLACKSHRANTAC es la única con dos sitios**, de
modo que para las otras siete el cálculo ingenuo y el correcto coinciden
exactamente. **Eso no hace la trampa irrelevante: la hace invisible**, porque
quien implemente el cálculo ingenuo lo verá funcionar en siete de ocho casos.

## X-3. Qué hacer con las dos direcciones de servicio oculto

<!-- cti:note type="warn" -->

> **Estas dos direcciones NO son bloqueables y publicarlas en una lista de corte
> no haría nada.** Un servicio oculto de Tor **no se resuelve por DNS
> ordinario** y no aparece en el tráfico de una red salvo que alguien dentro
> esté usando Tor. Añadirlas a un cortafuegos de nombres es ruido, y añadirlas
> a una lista de reputación es peor, porque **la operación no publica desde
> enero de 2026** y un indicador de una operación apagada sólo consume atención.

**Para qué sirven entonces, que es lo que justifica publicarlas:**

1. **Reproducir la medición.** Son la clave de agrupación de `X-1.2` y sin
   ellas el cálculo no se puede repetir.
2. **Vigilancia del propio nombre.** Una organización que encuentre su nombre
   en una de las dos direcciones sabe **en qué sitio y con qué ordinal** está,
   lo que da la fecha de publicación y el peldaño de la escalera en que quedó.
3. **Detectar un regreso.** Si alguna de las dos vuelve a recibir entradas,
   `KJ-7` y `KJ-8` cambian a la vez. Es `I-5`.

## X-4. Lo poco que hay para detección, dicho sin inflar

<!-- cti:detalle -->

**No hay huella de ejecución de este actor en esta cartera.** Ni fichero, ni
extensión, ni nota de rescate, ni resumen criptográfico, ni dirección de mando y
control, ni CVE. **Nada de eso existe públicamente** (`KJ-11`) y esta cartera no
tiene muestra.

**Lo único accionable es de nivel de proceso, no de red**, y conviene decir de
qué nivel es:

| Qué | Para qué sirve | Qué NO es |
|---|---|---|
| **Vigilar el propio nombre y dominio en los dos servicios ocultos de `X-3`** | Enterarse de una publicación en el peldaño de silueta, **antes del destape completo** (`O-3`) | No es detección de intrusión: cuando esto salta, el robo ya ocurrió |
| **Alertar de la aparición del propio dominio en el campo `domain` del agregador**, para cualquier marca | La vía más barata de aviso temprano que existe para una organización pequeña | No requiere acuerdo con nadie ni infraestructura propia |
| **Contar por `(sitio, ordinal)` y no por nombre** en cualquier tablero que use esta fuente | Evita triplicar víctimas en curso de negociación (`O-3`) | Sólo aplica a las ocho marcas de `KJ-9` |

**La fila de en medio es la recomendación operativa real de este expediente**, y
no sale del actor sino de haberlo medido: la escalera de destape da a la víctima
**entre tres y ocho días** entre la silueta y el nombre completo, y quien vigile
su propio dominio en el agregador los aprovecha. Para las otras organizaciones
—las que descubren la filtración cuando el nombre ya está entero— **esos días
existieron y nadie los miró**.

---
## 14. Brechas de inteligencia y requisitos de colección

<!-- cti:detalle -->

**Brechas.**

**`G-1`. No sabemos si este actor cifraba.** Las dos descripciones de proveedor
disponibles se contradicen —doble extorsión frente a robo sin cifrado— y
**ninguna aporta evidencia**. Sin muestra ni análisis no se puede decidir, y
esta cartera no elige entre dos fuentes vacías (`T-3`). **Es la brecha que más
limita el valor defensivo del expediente.**

**`G-2`. No sabemos cómo entraba.** El único vector publicado es una sospecha
que enumera las tres posibilidades por defecto del género, de modo que **no
informa**. Sin esto, el expediente no tiene nivel de prevención.

**`G-3`. Dos de las tres páginas de literatura no se pudieron leer** —403
permanente y tiempo de espera agotado en dos intentos—. **Se declara como
brecha de colección y no como ausencia de contenido**: no sabemos qué dicen.
Una de las dos es un sitio de seguimiento de incidentes industriales, y si
documenta el caso de la autoridad del agua peruana **cambiaría `E-2`**.

**`G-4`. Los cuarenta y seis objetivos que el actor numeró y nadie vio.**
Dieciocho del sitio A y veintiocho del sitio B. Para el sitio A el hueco está
**acotado en el tiempo** —treinta y cuatro días entre el 10-10 y el 13-11-2025—
y por tanto es el único recuperable con archivo de ese intervalo (`I-4`).

**`G-5`. No sabemos si los operadores siguen activos bajo otra marca.** El eje
de catálogo da cero y **mide otra cosa** (`O-5.3`). Lo decidiría un alias de
foro, un reutilizado de infraestructura o un artefacto compartido en muestra, y
no tenemos ninguno de los tres.

**`G-6`. La secuencia sectorial peruana no está decidida.** Dos agroindustrias
de riego y dos reguladores —uno de ellos el del agua, al final— es compatible
con reconocimiento previo y es igualmente compatible con azar en `n`=4. **No
hay forma de decidirlo con esta fuente.**

**`G-7`. La identidad de una víctima sigue sin resolver.** La entrada de
ordinal 5 del sitio A lleva catorce meses censurada, **y es la razón por la que
el cero chileno de `KJ-5` se valora como *muy probable* y no como *casi con
certeza***.

**`G-8`. No sabemos si alguno de los dos sitios reinició su numeración**, lo que
haría que el límite inferior de setenta y nueve fuera **todavía más bajo de lo
real**. El error, si existe, va en la dirección de subestimar al adversario.

**Requisitos de colección.**

**`I-1`. Implantar el conteo por `(sitio, ordinal)` en el utillaje de la
cartera, para las ocho marcas que lo permiten.** Es el requisito con mayor
relación entre valor y coste de este expediente: **corrige a la vez la
inflación por escalera de destape y la subcobertura**, y el procedimiento está
escrito completo en `X-1`. **Una de las ocho marcas es `global secret group`,
que `CTI-2026-066` documentó ayer**, de modo que el primer efecto es sobre un
expediente propio (`Anexo D`).

**`I-2`. Hacer llegar a la Dirección General de Aguas y a la Dirección del
Trabajo la observación de `E-3`**, con su acotación intacta: **un actor de
extorsión seleccionó dos reguladores sectoriales del Estado en Perú en el mismo
trimestre**, y eso es contexto, no advertencia sobre ellas. **El requisito
incluye no exagerarlo.**

**`I-3`. Comprobar la última fecha de ataque de todas las entradas del mapa
comercial de actores antes de volver a usarlo para priorizar.** Este expediente
demuestra que el mapa puede listar una marca con diez meses y medio de
silencio, y **el mapa no publica ese campo** (`E-4`). La consulta es una por
marca y el ciclo de vigilancia ya la hace para la cartera propia.

**`I-4`. Buscar archivo del sitio A entre el 10-10 y el 13-11-2025**, que es
donde están dieciocho de los cuarenta y seis objetivos perdidos. Es el único
tramo del déficit que está acotado.

**`I-5`. Vigilar las dos direcciones de servicio oculto por si vuelven a
recibir entradas.** Si cualquiera de las dos revive, **`KJ-7` y `KJ-8` cambian a
la vez** y el expediente pasa de histórico a vigente.

**`I-6`. Reintentar la página de seguimiento de incidentes industriales**, que
falló por tiempo de espera y no por rechazo. Si documenta el caso de la
autoridad del agua, es la primera fuente independiente del expediente sobre una
víctima concreta.

**`I-7`. Repetir la medición de cobertura de `KJ-10` dentro de noventa días
sobre las ocho marcas.** Si la cobertura media sube, el déficit era retardo de
ingesta; si se mantiene en torno al 74 %, es estructural. **Hoy no se puede
distinguir**, y la distinción decide si el número sirve para corregir
recuentos.

---

# ANEXOS

## Anexo A. Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | `b2ykcy2gcug4gnccm6hnrb5xapnresmyjjqgvhafaypppwgo4feixwyd.onion` | **Sitio de filtración A.** 22 entradas, del 20-09 al 23-12-2025, ordinales 1 a 38. **Contador independiente del sitio B** (`O-1.2`) | Alta como observación del agregador | **Histórica**: sin entradas nuevas desde el 23-12-2025 | ⚠ **NO bloquear: es un servicio oculto y no se resuelve por DNS ordinario.** Vigilancia del propio nombre y reproducción de la medición (`X-3`) |
| artefacto | `jvkpexgkuaw5toiph7fbgucycvnafaqmfvakymfh5pdxepvahw3xryqd.onion` | **Sitio de filtración B.** 13 entradas, del 13-10-2025 al 08-01-2026, ordinales 4 a 41. **Cero víctimas en común con el sitio A** | Alta como observación del agregador | **Histórica**: sin entradas nuevas desde el 08-01-2026 | ⚠ **NO bloquear**, por lo mismo. Vigilancia del propio nombre (`X-3`) |
| artefacto | **Extracción del ordinal del enlace de reclamación: servicio oculto, ruta y ordinal por separado** *(expresión literal en el bloque de código de `X-1.1`)* | **Instrumento de medición del catálogo del adversario.** La captura separada del servicio oculto es lo que permite el cálculo por sitio de `X-1.2`, sin el cual la cobertura sale inflada en treinta y un puntos | Alta: validada sobre 486 reclamaciones de ocho marcas | Estructural | **Instrumento de medición. NO es un indicador de compromiso y no entra en ningún agregado plano** |
| pattern | **Agrupar por `(servicio oculto, ordinal)` y conservar el nombre más largo del grupo** | **El único procedimiento que colapsa los peldaños de la escalera de destape** (`O-3`), que ningún normalizador de nombres detecta porque los nombres son distintos a propósito | Alta | Estructural | Corrección de recuentos |
| pattern | **Aparición del dominio propio en el campo de dominio de víctima de un agregador de sitios de filtración** | **Aviso temprano más barato que existe.** La escalera de destape da entre tres y ocho días entre la silueta y el nombre completo (`X-4`) | Alta como mecanismo; depende de la cobertura del agregador | Estructural | **Detección y respuesta.** Aplicable a cualquier marca, no sólo a ésta |
| artefacto | **`blackshrantac`: 43 entradas = 36 víctimas = 46 % de ≥79 objetivos declarados** | **Resultado de la medición de catálogo** (`KJ-2`, `KJ-3`). Las dos vías de cálculo reconcilian en 36 | Alta para el límite inferior; moderada para el total real (`G-8`) | **Revisar a los 90 días** (`I-7`) | **Sustituir el recuento de 43 en cualquier tablero o comparación** |
| artefacto | **`blackshrantac` → *(ninguna marca)*: 0 víctimas comunes sobre 17.942 registros y 227 marcas** | **Sucesión de catálogo REFUTADA** (`KJ-8`). Control positivo en los mismos datos: `eldorado` → `blacklock` da 47 comunes. **NO refuta identidad de operador** (`O-5.3`) | Alta para la medición | Sin caducidad | **No fusionar este expediente con ningún otro en los recuentos** |
| artefacto | **Cobertura del agregador en las ocho marcas con contador: 42 %, 68 %, 69 %, 69 %, 79 %, 80 %, 86 %, 100 %** | **Media y mediana del 74 % sobre 486 reclamaciones.** Siete de ocho por debajo del 100 %, ninguna por encima: el déficit es asimétrico (`KJ-10`) | Alta para las ocho medidas; moderada para extrapolar | **Revisar a los 90 días** (`I-7`) | **Usar como orden de magnitud del déficit, NUNCA como factor de corrección** (`KJ-10`) |

<!-- cti:note type="info" -->

> **Higiene del paquete legible por máquina, y una contradicción que la
> compuerta detuvo en este mismo informe.** Las dos direcciones de servicio
> oculto se escribieron primero con tipo `domain`, que es lo que esta cartera
> usa para las treinta y una direcciones de sitio de filtración de informes
> anteriores. **La regla `R7` de la compuerta lo bloqueó, y tenía razón:** el
> tipo `domain` envía el valor al agregado `ioc_url.txt`, **que es una lista de
> bloqueo**, mientras la columna de acción permitida de estas dos filas dice
> **no bloquear**. **La fila se contradecía a sí misma**, y el argumento con que
> se había justificado —que una dirección de servicio oculto no puede colisionar
> con infraestructura legítima, luego el coste de listarla es sólo atención— es
> cierto y **no viene al caso**: lo que la regla vigila no es el daño a un
> tercero sino la **coherencia entre el tipo y la acción**, porque es el tipo, y
> no la prosa de la columna, lo que viaja al agregado.
>
> **Las dos llevan ahora tipo `artefacto`**, que es además el tipo correcto por
> lo que son: **evidencia e instrumento de medición de una operación apagada**,
> no indicadores sobre los que actuar. Con `artefacto` llegan a
> `ioc_index.csv` **con su contexto y su advertencia** y no llegan a ninguna
> lista plana.
>
> **La diferencia con `CTI-2026-066` es real y conviene no borrarla:** allí las
> cinco direcciones de sitio de filtración llevan `domain` y **sí** entran en el
> agregado, porque su columna de acción dice *vigilancia del propio nombre* y
> advierte de que no son resolubles, **sin prohibir el bloqueo**. Aquí la
> prohibición es expresa porque la operación está apagada, y **un indicador de
> una operación apagada en una lista de corte sólo consume atención**. **El tipo
> tiene que seguir a la acción, no al parecido del valor.**

## Anexo B. La cobertura de las ocho marcas que publican contador

**Esta tabla no lleva marcador de extracción**, de modo que sus cifras **no
llegan al índice de indicadores ni a ningún agregado plano por construcción**,
y no por acierto en la elección del tipo. Son recuentos de catálogos de
terceros y **no son indicadores de nada**.

| Marca | Sitios | Cálculo ingenuo | **Cálculo por sitio** | Diferencia |
|---|---|---|---|---|
| `direwolf` | 1 | 68 % (98/145) | **68 %** | +0 pp |
| `spacebears` | 1 | 69 % (86/125) | **69 %** | +0 pp |
| `global secret group` | 1 | 79 % (33/42) | **79 %** | +0 pp |
| `vortex` | 1 | 80 % (37/46) | **80 %** | +0 pp |
| **`blackshrantac`** | **2** | **73 % (30/41)** | **42 % (33/79)** | **−31 pp** |
| `obscura` | 1 | 86 % (12/14) | **86 %** | +0 pp |
| `curious worm` | 1 | 69 % (11/16) | **69 %** | +0 pp |
| `crazyhunter` | 1 | 100 % (10/10) | **100 %** | +0 pp |

**Tres lecturas, en orden de importancia.**

**Primera: siete de ocho están por debajo del 100 % y ninguna por encima.** Si
el déficit fuera ruido de colección simétrico, habría marcas con cobertura
aparente superior al 100 % por renumeración o por entradas duplicadas. No hay
ninguna. **El sesgo tiene un signo.**

**Segunda: el caso de una sola marca con dos sitios es el que esconde la
trampa.** Para siete de las ocho, el cálculo ingenuo y el correcto coinciden al
punto. **Eso hace que un error de implementación pase siete pruebas de ocho.**

**Tercera, y es la que toca a esta cartera:** `global secret group` está en la
lista con **59 entradas y 33 ordinales de un máximo de 42**. `CTI-2026-066`,
emitido ayer, usó la cifra de 59. **Ninguna de sus conclusiones depende de ese
número** —la desambiguación descansa en cero víctimas comunes, cero sitios
comunes y actividad simultánea, y las tres aguantan—, pero **la cifra de 59
sobra respecto al conteo por ordinal** y queda anotada en el `Anexo D`.

## Anexo C. Las cuarenta y tres entradas, con sitio y ordinal

Ordenadas por fecha de ataque. **`A` y `B` son los dos sitios de `O-1`; el
guion significa que la entrada no llevaba enlace de reclamación.**

| # | Víctima | País | Sector | Sitio | Ord. | Ataque | Observado |
|---|---|---|---|---|---|---|---|
| 1 | `alt******.tr` | TR | — | — | — | 2025-09-17 | 2025-09-17 |
| 2 | `kli******erg.in` | IN | — | — | — | 2025-09-17 | 2025-09-17 |
| 3 | `klingLnberg.in` | IN | — | — | — | 2025-09-18 | 2025-09-18 |
| 4 | Klinglnberg India Pvt Ltd | IN | Manufactura | A | 1 | 2025-09-20 | 2025-09-20 |
| 5 | Altaş | TR | Manufactura | A | 2 | 2025-09-20 | 2025-09-20 |
| 6 | General Directorate of Taxes and Estates | SN | Gobierno | A | 4 | 2025-09-25 | 2025-09-29 |
| 7 | `Ak** Me***` | **??** | — | A | 5 | 2025-09-26 | 2025-09-26 |
| 8 | `Sta***** Fib**.com` | **??** | Manufactura | A | 3 | 2025-09-26 | 2025-09-26 |
| 9 | `S*** F***.com` | **??** | — | A | 3 | 2025-10-02 | 2025-10-02 |
| 10 | Standard Fiber | US | Manufactura | A | 3 | 2025-10-04 | 2025-10-04 |
| 11 | Falco Electronics | **MX** | Tecnología | A | 6 | 2025-10-10 | 2025-10-10 |
| 12 | Altas Temizlik | TR | Minorista | B | 8 | 2025-10-13 | 2025-10-13 |
| 13 | Cabinets 2000 Inc | US | Manufactura | — | — | 2025-10-15 | **2026-01-20** |
| 14 | Gulf Warranties LLC | AE | Minorista | B | 5 | 2025-10-16 | 2025-10-16 |
| 15 | SK shieldus | KR | Tecnología | B | 4 | 2025-10-17 | 2025-10-17 |
| 16 | ETC Companies | US | Servicios prof. | — | — | 2025-10-19 | **2026-01-20** |
| 17 | Al Ahly Leasing & Factoring | EG | Financiero | B | 11 | 2025-10-20 | 2025-10-20 |
| 18 | Cabinets 2000, LLC | US | Manufactura | B | 10 | 2025-10-20 | 2025-10-20 |
| 19 | Computer World W.L.L | QA | Tecnología | B | 6 | 2025-10-20 | 2025-10-20 |
| 20 | Eligibility Tracking Calculators | US | Tecnología | B | 19 | 2025-10-28 | 2025-10-28 |
| 21 | ApleNet Co., Ltd | KR | Tecnología | B | 21 | 2025-10-30 | 2025-10-30 |
| 22 | TENAX Law Group PC | US | Servicios prof. | B | 15 | 2025-10-31 | 2025-10-31 |
| 23 | CyPark Resources Berhad | MY | Energía | B | 22 | 2025-10-31 | 2025-10-31 |
| 24 | The Matlusky Firm LLC | US | Servicios prof. | A | 13 | 2025-10-31 | 2025-10-31 |
| 25 | CCI Tax Pros, Inc | US | Financiero | B | 14 | 2025-10-31 | 2025-10-31 |
| 26 | **Superintendencia Nacional de Fiscalización Laboral** | **PE** | **Gobierno** | A | 31 | 2025-11-12 | 2025-11-21 |
| 27 | M&BM, Inc | BG | Otros | A | 25 | 2025-11-13 | 2025-11-13 |
| 28 | simsekas, Inc | TR | Manufactura | A | 29 | 2025-11-13 | 2025-11-13 |
| 29 | **Carvimsa** | **PE** | Manufactura | A | 26 | 2025-11-13 | 2025-11-13 |
| 30 | MultistateTax Inc | US | Financiero | A | 27 | 2025-11-13 | 2025-11-13 |
| 31 | Newgen Digitalwork | IN | Tecnología | A | 30 | 2025-11-13 | 2025-11-13 |
| 32 | libertyshoes, Inc | IN | Minorista | A | 28 | 2025-11-13 | 2025-11-13 |
| 33 | HexaCream Dental Laboratory | TH | Salud | — | — | 2025-11-28 | **2026-01-20** |
| 34 | Badan Pengelola Keuangan Haji | ID | Financiero | A | 32 | 2025-11-29 | 2025-11-29 |
| 35 | Rasen Insaat Ve Yatirim Ticaret | TR | Manufactura | A | 33 | 2025-11-29 | 2025-11-29 |
| 36 | VFM Systems & Services | IN | Tecnología | A | 36 | 2025-12-14 | 2025-12-14 |
| 37 | demilac, Inc | TR | Manufactura | A | 34 | 2025-12-15 | 2025-12-15 |
| 38 | Netstar Australia PTY Ltd | AU | Tecnología | A | 37 | 2025-12-17 | 2025-12-17 |
| 39 | SCHNEIDER PROTOTYPING INDIA PVT LTD | IN | Manufactura | — | — | 2025-12-20 | **2026-01-20** |
| 40 | **Agrícola Cerro Prieto** | **PE** | Agricultura | A | 38 | 2025-12-23 | 2025-12-23 |
| 41 | SCHNEIDER PROTOTYPING INDIA PVT. LTD | IN | Manufactura | B | 41 | 2026-01-08 | 2026-01-08 |
| 42 | **Autoridad Nacional del Agua** | **PE** | **Gobierno** | B | **40** | **2026-01-08** | 2026-01-08 |
| 43 | `PKT QS` | GB | — | — | — | **2026-01-16** | **2026-01-20** |

**Las filas 1 a 3 y 8 a 10 son peldaños de escalera** y no víctimas
independientes: las filas 2, 3 y 4 son el mismo objetivo indio y las filas 8, 9
y 10 el mismo estadounidense. **Las filas 13 y 18 son la misma carpintería**, y
**las filas 39 y 41 el mismo fabricante indio**. De ahí 43 → 36 (`X-1.3`).

## Anexo D. El método: cuando el recuento de un tercero es la única cifra que hay

<!-- cti:detalle -->

**Esta cartera lleva tres expedientes diciendo que los recuentos de un sitio de
filtración no son medidas.** `CTI-2026-062` lo demostró con las fechas —el
66,3 % de los registros tienen fecha de ataque idéntica al día de observación—
y `cti-recuentos-no-son-medidas` enumeró los tres mecanismos de distorsión:
desagregación por fichero o filial, agregación por marca propia de los
afiliados, y duplicación de índice. **Lo que faltaba era una regla de medir.**

**La aportación de este expediente es que, a veces, la regla la publica el
adversario.** Un sitio de filtración que numera sus objetivos está declarando
el tamaño de su propio catálogo, y ese número **no pasa por nuestra colección**
ni por la del agregador. Es la única cifra del género que no es un recuento de
lo que alguien consiguió ver.

### D.1 Los tres límites de la regla, en orden de gravedad

**Primero: alcanza al 3,5 % de las marcas.** Ocho de 227. **Y ninguna de las
tres que concentran la victimología chilena está entre ellas** (`KJ-9`). Para
Qilin, LockBit y Clop el problema de `CTI-2026-062` **sigue abierto**, y este
expediente no lo cierra: lo acota.

**Segundo: el límite inferior puede estar muy por debajo del real.** Si un
sitio reinicia su numeración —al mudarse, al rehacer el portal— el máximo
observado deja de ser el total (`G-8`). El error va siempre en la dirección de
**subestimar** al adversario, lo que es la dirección prudente para un
denominador y la imprudente para un titular.

**Tercero, y es el que se puede implementar mal sin notarlo: el cálculo tiene
que ser por sitio.** De las ocho marcas medibles, **siete tienen un solo
sitio**, de modo que una implementación que agrupe todos los ordinales de la
marca **da el resultado correcto en siete de ocho casos** y se equivoca en
treinta y un puntos en el octavo (`X-2`). **Un error que pasa siete de ocho
pruebas es peor que uno que falla siempre.**

### D.2 Lo que la regla permite afirmar, y lo que no

| Se puede afirmar | No se puede afirmar |
|---|---|
| **«El actor numeró al menos N objetivos»** | «El actor atacó exactamente N organizaciones» |
| **«El recuento público cubre X % de lo que el actor numeró»** | «Multiplicando el recuento público por 1/X se obtiene el verdadero» |
| **«Estas dos entradas son el mismo objetivo»**, cuando comparten sitio y ordinal | «Estas dos entradas son objetivos distintos» cuando tienen ordinales distintos en sitios distintos |
| **«El déficit de cobertura tiene un signo»**, con ocho casos y siete por debajo | «El déficit es del 26 % en general», que extrapola de ocho a 227 |

**La segunda fila es la importante** y es la que `KJ-10` guarda expresamente:
**no se puede corregir un recuento con un factor**, porque `KJ-2` y `KJ-3`
demuestran que el mismo expediente **sobra un 19 % y falta un 54 % a la vez**.
Un factor único arregla una de las dos y empeora la otra.

### D.3 Dos anotaciones sobre expedientes propios

**Sobre `CTI-2026-066`, emitido ayer.** Usó la cifra de **59 reclamaciones**
para `global secret group`. El conteo por ordinal de esa marca da **33
ordinales de un máximo de 42** sobre esas 59 entradas, de modo que **la cifra
de 59 sobra** respecto al catálogo numerado. **Ninguna conclusión de aquel
informe depende de ese número**: la desambiguación entre las dos marcas
«Global» descansa en cero víctimas comunes, cero sitios comunes y actividad
simultánea, y las tres aguantan con cualquier recuento. **Se anota para que la
cifra no se reutilice como si fuera un censo**, y se recoge en `I-1`.

**Sobre `CTI-2026-055`.** La reproducción de sus once pares sobre el histórico
completo **no fue concluyente y conviene decir por qué**, porque el resultado
parcial es tentador. De los once pares, **nueve no se pudieron medir**: el
segundo nombre de cada uno no figura en el catálogo de marcas del proveedor
(§O-5.2). **De los dos que sí resolvieron, los dos bajan mucho su solapamiento
al pasar de la ventana de 184 días al histórico completo** —`blacklock`/
`eldorado` del 96 % al 37 % de Jaccard, y `j`/`l group` del 100 % al 35 %—,
porque la ventana **recorta el catálogo exclusivo de cada marca sin recortar
las víctimas comunes**: en el par documentado, las comunes son **47 en los dos
cálculos**. Eso sugiere que **la ventana infla el Jaccard**, y en la dirección
que más afecta a las sucesiones, cuyo predecesor tiene la mayor parte del
catálogo fuera. **Pero son dos casos y no se publica como hallazgo.** Lo que se
publica es que **aquel informe declara su ventana de 184 días en su propio
anexo de fuentes**, de modo que sus cifras son internamente consistentes; lo
que no lleva marca de ventana son **los umbrales de su `KJ-2`** —«un alias
comparte el 90 % o más del catálogo»—, escritos como si fueran independientes
de la ventana. **Queda como sugerencia y no como corrección**, y la medición
que la decidiría necesita un endpoint que acepte nombres no canónicos.

## Anexo E. Léxico de probabilidad y grados de fuente

| Expresión | Banda |
|---|---|
| casi con certeza | ≥ 99 % |
| muy probable | 80–95 % |
| probable | 55–80 % |
| posible | 40–60 % |
| poco probable | 20–45 % |
| casi imposible | ≤ 1 % |

**Grados de fuente (OTAN).** Fiabilidad `A`–`F`, de completamente fiable a no
evaluable; credibilidad `1`–`6`, de confirmada a no evaluable. En §3.3 cada
fuente lleva su par. **La entrada de glosario que es toda la literatura de este
actor lleva `D4`**, y lo lleva por no citar fuente primaria ni aportar
indicador, no por el prestigio de quien la publica.

## Anexo F. Qué cambiaría este informe

| Si apareciera… | Cambia |
|---|---|
| **Una muestra del cifrador, o la confirmación de que no había cifrado** | `G-1` cerrada; `T-2` pasa de dos filas a una caracterización real; **es el hallazgo que más valor añadiría** |
| **Entradas nuevas en cualquiera de los dos sitios** | `KJ-7` y `KJ-8` cambian a la vez; el expediente pasa de histórico a vigente (`I-5`) |
| **Una víctima chilena, incluido el destape de la entrada censurada de `G-7`** | `KJ-5` de cero medido a primer caso; `G-7` cerrada; se reordena la prioridad |
| **Archivo del sitio A entre el 10-10 y el 13-11-2025** | Recupera hasta dieciocho de los cuarenta y seis objetivos perdidos; **`KJ-3` se mide mejor sin cambiar de sentido** (`I-4`) |
| **Un alias de foro, infraestructura reutilizada o artefacto compartido con otra marca** | `G-5` decidible; **`KJ-8` NO cambia**, porque mide otra cosa (`O-5.3`) |
| **Un ordinal observado por encima de 38 en el sitio A o de 41 en el B** | El límite inferior de `KJ-3` sube y la cobertura baja |
| **Un reinicio de numeración documentado en cualquiera de los dos sitios** | `G-8` confirmada; **el método de `X-1` necesita un paso más** |
| **Que la cobertura media de las ocho marcas suba a los noventa días** | El déficit de `KJ-10` era retardo de ingesta y no estructural; **el número deja de servir como orden de magnitud** (`I-7`) |

## Anexo G. Relación con el resto de la cartera

| Informe | Qué comparte | Qué aporta este expediente a aquél |
|---|---|---|
| **`CTI-2026-062`** | La tesis de que los recuentos de un sitio de filtración no son medidas | **La regla de medir que aquel informe no tenía**, con su alcance acotado al 3,5 % de las marcas (`KJ-9`, `Anexo D`) |
| **`CTI-2026-066`** | El límite del eje de catálogo, aplicado aquí sin cambios | **Una anotación de precisión sobre su cifra de 59**, que no toca ninguna de sus conclusiones (`Anexo D.3`) |
| **`CTI-2026-055`** | El método de tres ejes y su control positivo | **El control de existencia del nombre canónico**, sin el cual nueve de sus once pares dan un cero falso al reproducirlos (§O-5.2); y una sugerencia sobre la ventana de sus umbrales |
| **`CTI-2026-045`** | La regla de que la ausencia en una fuente no es la ausencia del fenómeno | **Un séptimo caso, en otra forma**: aquí la lista vacía era un nombre no reconocido, no un catálogo vacío (§O-5.2) |
| **`CTI-2026-065`** | La verificación de técnicas por estado de revocación y no por existencia | **Segunda aplicación del control positivo `T0812` → `T1694.001`**, esta vez sobre una tabla de dos filas |

## Anexo G.2 Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.0** | **2026-12-02** | **Emisión inicial.** Nace como informe de hueco por proporción latinoamericana —cinco entradas de cuarenta y tres, el 11,6 %— y la medición cambia el objeto: **el actor lleva casi once meses sin publicar, su relevancia chilena es cero y toda su literatura pública cabe en ciento cuarenta palabras sin fuentes**. Lo que queda es **un instrumento**: los dos sitios de filtración de este actor numeran sus objetivos, y ese contador es la primera regla de medir de esta cartera que no depende de la colección propia ni de la del agregador. **Aplicado, dice que el recuento público se equivoca en las dos direcciones a la vez:** las 43 entradas son **36 víctimas** —tres sufijos legales duplicados y cuatro peldaños de una escalera de destape que ningún normalizador de nombres detecta— y los contadores declaran **al menos 79 objetivos**, de modo que lo público cubre el **46 %**. Las dos vías de cálculo reconcilian en 36, que es la comprobación interna del resultado. **Tres hallazgos de apoyo:** los dos sitios **no son espejos** —cero víctimas comunes, el mismo ordinal con víctimas distintas y setenta y un días de solapamiento—; la **fecha de fin que circula, el 20-01-2026, es un evento de colección** y no de actividad, porque ese día entraron cinco entradas sin enlace con fechas de ataque repartidas en tres meses; y la **escalera de destape** da a la víctima entre tres y ocho días de aviso que nadie mira. **Y un error propio detenido a tiempo, en §O-5.2:** al reproducir los once pares de `CTI-2026-055` sobre el histórico completo, nueve dieron cero y la conclusión que se insinuaba —«el solapamiento de catálogo es un artefacto de la ventana»— **era falsa**: los nueve ceros son los nueve nombres que no figuran en el catálogo de 434 marcas del proveedor, y el endpoint devuelve lista vacía para un nombre que no reconoce. **Séptimo caso de la cartera del mismo error de familia.** La tabla ATT&CK tiene **dos filas, y es deliberado** (`T-3`) | Célula CTI |

## Anexo H. Hipótesis de caza

**Advertencia previa, y es seria: este expediente NO aporta hipótesis de caza de
intrusión**, porque no hay huella de ejecución publicada ni muestra propia
(`G-1`, `G-2`). Lo que sigue son **hipótesis de detección de exposición** y de
corrección de medición, y conviene no confundirlas con lo primero.

| # | Hipótesis | Cómo se comprueba | Qué decide |
|---|---|---|---|
| **H-1** | **Mi organización está publicada en un sitio de filtración y todavía en el peldaño de silueta** | Buscar el dominio propio, y las siluetas plausibles de su nombre, en el campo de dominio y de víctima de un agregador de reclamaciones | **Da entre tres y ocho días** antes del destape completo (`O-3`, `X-4`) |
| **H-2** | **Nuestro tablero de víctimas está contando peldaños de escalera como víctimas distintas** | Agrupar por `(servicio oculto, ordinal)` y comparar el recuento con el de nombres distintos | En este expediente, **43 frente a 36**. Si la diferencia es cero, el tablero ya agrupa bien |
| **H-3** | **Nuestro recuento de víctimas de una de las ocho marcas con contador está incompleto en más de un cuarto** | Calcular cobertura por sitio con el procedimiento de `X-1.2` | **Siete de ocho marcas dan menos del 100 %**, con media del 74 % (`Anexo B`) |
| **H-4** | **Hemos implementado el cálculo de cobertura agrupando por marca y no por sitio** | Probarlo contra `blackshrantac`, que es el único caso de dos sitios | Si da **73 %** en vez de **42 %**, la implementación agrupa mal (`X-2`) |
| **H-5** | **Estamos tomando la última observación de un agregador como fecha de cese de un actor** | Comparar la última fecha de observación con la última fecha de ataque, y mirar si varias entradas comparten el día de observación | Aquí **cinco entradas comparten el 20-01-2026** con tres meses de dispersión: es colección (`KJ-7`) |
| **H-6** | **Hemos interpretado una lista vacía de un endpoint por grupo como catálogo vacío** | Pedir el catálogo de marcas del proveedor y comprobar que el nombre consultado está en él | **Nueve de once pares de prueba fallan este control** (§O-5.2) |
| **H-7** | **Un mapa comercial de actores que usamos para priorizar incluye marcas sin actividad reciente** | Consultar la última fecha de ataque de cada marca del mapa | Esta marca lleva **diez meses y medio** y el mapa la lista (`E-4`, `I-3`) |
