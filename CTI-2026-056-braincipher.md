---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-056"
version: "1.2"
tipo: "Perfil de operación de extorsión"
foco_regional: "Chile cero · Latinoamérica 15 de 165 reclamaciones"
niveles: ["Estratégico", "Operacional"]
autor: "Célula CTI"
actor: "BrainCipher"
fecha: "2026-11-19"
caduca: "2027-01-26"
distribucion: "BrainCipher reclamó 59 víctimas entre el 19-05 y el 19-11-2026, no 432: esa cifra, que lo situaba segundo del semestre, contaba nombres de fichero. Está activo, con 50 reclamaciones en diciembre de 2026, y tiene víctimas reclamadas en Latinoamérica, ninguna chilena. Las cifras del 19-11-2026 proceden de una fuente que ya no responde a la consulta y no son reverificables. Para uso operativo, el expediente de referencia es CTI-2026-075. No se reproduce ningún nombre de víctima. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-056

## BrainCipher reclamó 59 víctimas en el semestre, no 432: lo que se contaba eran nombres de fichero

### Sigue activo, con cincuenta reclamaciones en diciembre, y sí tiene víctimas latinoamericanas en su catálogo, ninguna chilena

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-056` |
| Versión | 1.2 — 2026-12-27 |
| Tipo | Perfil de operación de extorsión |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Fecha de emisión | 2026-11-19 |
| Caducidad | 2027-01-26 · **revalidación parcial**, véase `O-6` |
| Niveles | Estratégico · Operacional |
| Actor | BrainCipher · Brain Cipher |
| Entradas en la ventana | 432 en la fuente original, casi todas ficheros · **59 reclamaciones** en ransomware.live para las mismas fechas |
| Estado al 2026-12-27 | **Activo**: 165 reclamaciones en total, 50 de ellas en diciembre; la última, del 23-12-2026 |
| Infraestructura | **86 servicios ocultos · 10 disponibles · uno solo es el sitio de filtración** (27-12-2026) |
| Relevancia regional | **15 reclamaciones latinoamericanas de 165** · 0 Chile |
| Expediente de referencia | `CTI-2026-075`, para cualquier uso operativo |
| Autor | Célula CTI |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** **BrainCipher reclamó 59 víctimas entre el 19 de mayo y el 19 de noviembre de 2026, no las 432 que lo situaban segundo del semestre.** De aquellas 432 entradas, **429 llevaban por título un nombre de archivo**: series como `aws.part07.rar` a `aws.part18.rar`, cadenas como `SQL` o rutas como `1.outlooks/`. Valoramos **casi con certeza** *(≥99 %)* que el 432 no cuenta víctimas. **Confianza: alta.** *Base:* medición propia del 19-11-2026 sobre cti.fyi, y recuento del 27-12-2026 sobre el histórico de ransomware.live **para las mismas fechas**, donde ninguno de sus 165 títulos es un nombre de fichero (`E-1.2`). *Consecuencia:* cualquier comparación de volumen que incluya el 432 está contaminada; la cifra citable es 59, y son reclamaciones del adversario, no víctimas confirmadas.

**KJ-2.** **Amazon no es víctima de este actor, aunque una consulta por país y sector la devolviera como tal.** El enriquecimiento automático de cti.fyi asignó el dominio **`aws.amazon.com`** a entradas tituladas `aws.partNN.rar`, con una puntuación de confianza de **0,95**. Valoramos **casi con certeza** *(≥99 %)* que es un falso positivo. **Confianza: alta.** *Base:* los propios títulos y la ausencia de Amazon en las 165 reclamaciones del histórico al 27-12-2026. **Corregido en v1.2:** la versión anterior extendía este juicio a otros cinco dominios, y **dos de ellos sí son reclamaciones del actor**, publicadas en mayo y julio de 2026. *Consecuencia:* quien descartara esos dominios siguiendo la versión 1.1 debe volver a revisarlos (`E-2`).

**KJ-3.** **Lo que sí se puede afirmar del actor es que publica el contenido, no sólo el nombre de la víctima, y eso es una diferencia de modelo.** La estructura de las entradas —series de volúmenes de archivo numerados consecutivamente, nombres de tablas, rutas de buzones— indica que el sitio expone el **inventario de lo exfiltrado** fichero a fichero. Valoramos **muy probable** *(80–95 %)* esta lectura. **Confianza: moderada**, porque se infiere de los títulos y no de la lectura del sitio. *Consecuencia:* para una víctima de este actor, **el perjuicio no se negocia sobre una amenaza sino sobre un índice publicado** (`O-2`).

**KJ-4.** **Su infraestructura rota deprisa alrededor de un único sitio de filtración que no cambia.** El actor suma **86 servicios ocultos, 10 de ellos disponibles**: nueve almacenes de ficheros y el sitio de filtración, el mismo al que apuntan sus 165 reclamaciones. De las seis direcciones que figuraban activas en noviembre, **sólo una sigue disponible**. Valoramos **casi con certeza** *(≥99 %)* los recuentos en su fecha. **Confianza: alta.** *Base:* inventario de ransomware.live leído el 27-12-2026; la v1.1 ya retiró la afirmación de que ninguna dirección lleva prefijo legible. *Consecuencia:* una lista de almacenes caduca en semanas; **la dirección que conviene vigilar es la del sitio de filtración** (`O-3`).

**KJ-5.** **El actor sí reclama víctimas en Latinoamérica: 15 de 165, y ninguna es chilena.** Son seis en México, cuatro en Brasil, tres en Argentina, una en Colombia y una en Venezuela. **Queda refutada la ausencia latinoamericana** que este informe daba por probable en su versión 1.0. Valoramos **muy probable** *(80–95 %)* que la ausencia chilena sea real. **Confianza: moderada**: 159 de 165 entradas traen país y 164 traen dominio, ninguno bajo `.cl`, pero siete de las quince nacionalidades descansan sólo en el campo de país. *Base:* recuento propio del 27-12-2026 (`E-3`). *Consecuencia:* para Chile sigue siendo prioridad baja por victimología; para una filial en México, Brasil o Argentina, no.

**KJ-6.** **BrainCipher es probablemente una marca más de un operador que cambia de nombre: Group-IB lo vincula con EstateRansomware, SenSayQ y RebornRansomware.** Se apoya en notas de rescate con las mismas frases, direcciones de correo compartidas entre las otras marcas y sitios con las mismas tecnologías. Su análisis asocia además las notas del actor a muestras detectadas como LockBit y su descifrador de Linux a una variante de Babuk. Valoramos **probable** *(55–80 %)* el operador común. **Confianza: moderada**: es una sola fuente, de agosto de 2024, y habla de creencia y no de prueba. *Base:* Group-IB, leído en original el 27-12-2026 (`O-1.1`). *Consecuencia:* corrige la v1.1, que daba el perfil por no corroborado en ningún punto. La explotación de **CVE-2023-28252 sigue sin corroborar**: Group-IB no la menciona (`X-1`).

**KJ-7.** **En el semestre medido el actor ocupa el puesto 23 por reclamaciones, no el segundo; en diciembre, en cambio, ha subido al quinto.** Sus 59 reclamaciones de mayo a noviembre quedan muy lejos de las 698 del primero. En diciembre lleva **50**, casi tantas como en los seis meses anteriores. Valoramos **casi con certeza** *(≥99 %)* ambas posiciones en esa fuente. **Confianza: alta** como recuento de reclamaciones. *Base:* fichero anual de ransomware.live leído el 27-12-2026, con 5.816 entradas en la ventana. *Consecuencia:* **la prioridad que se le asigne debe basarse en su aceleración actual** y no en un puesto semestral que nunca tuvo (`E-4`).

---

## 2. Resumen ejecutivo

**BrainCipher es una operación de extorsión activa desde 2024 y en plena aceleración: 50 de sus 165 reclamaciones son de diciembre de 2026.** En noviembre se la situó como segundo actor del semestre, con 432 entradas. No lo era. Una fuente que sí cuenta organizaciones le atribuye **59 reclamaciones** en esas mismas fechas, lo que la deja en el puesto 23.

**La diferencia la explica su forma de publicar.** El actor expone los ficheros robados en almacenes separados de su sitio de filtración, y cti.fyi contó cada fichero como si fuera una víctima. De 432 entradas, 429 eran nombres de archivo. Su enriquecimiento automático llegó a asignar el dominio de Amazon a un archivo comprimido llamado `aws.part12.rar`.

**Dos afirmaciones de este informe eran erróneas y se corrigen.** El actor sí tiene víctimas reclamadas en Latinoamérica —15, sobre todo en México, Brasil y Argentina—, aunque ninguna chilena. Y dos de los dominios que se señalaron como falsos positivos son reclamaciones reales del actor.

**Existe además un análisis primario que faltaba.** Group-IB publicó en agosto de 2024 que las mismas personas estarían detrás de EstateRansomware, SenSayQ y RebornRansomware. Para un equipo de respuesta, eso significa que una nota de rescate con otro nombre puede ser del mismo operador.

Para decisiones operativas, el expediente de referencia es `CTI-2026-075`. Éste se conserva porque documenta por qué no debe citarse la cifra de 432 y cómo detectar ese error en otros actores (`Anexo D`).

---

## 3. Alcance y limitaciones

### 3.1 Qué se midió y cómo

Las 432 entradas proceden de la consulta de entradas con descubrimiento posterior al 19 de mayo de 2026, paginada, en la API de cti.fyi el 19 de noviembre. La clasificación de un título como nombre de fichero se hizo con un criterio explícito y conservador: extensión de archivo conocida, patrón de volumen numerado, o terminación en barra. El criterio está en `Anexo F` y es reproducible.

### 3.2 Lo que este informe no puede decir

- **No sabemos cuántas víctimas tiene este actor en el semestre.** Hay 59 reclamaciones en esas fechas; las víctimas que pagan no se publican, y ninguna reclamación se ha verificado.
- **Las 432 entradas originales ya no se pueden volver a comprobar.** La fuente respondió `403` el 27-12-2026. Todo lo que dependa sólo de ella conserva su fecha del 19-11-2026.
- **No se leyó el sitio de filtración.** No hay acceso a la red oscura en este entorno. Todo procede de los metadatos del rastreador.
- **No se verificó ninguna reclamación contra la víctima.**
- **El perfil del actor está corroborado sólo en parte**: el vínculo con LockBit sí, la CVE no. Véase `KJ-6` y `Anexo B`.

### 3.3 Higiene

No se reproduce ningún nombre de víctima. Por eso la versión 1.2 **retira del texto los dos dominios** que resultaron ser reclamaciones reales. **Y no se reproduce ningún nombre de fichero que identifique a una persona física**: en el conjunto del semestre hay seis entradas de ese tipo repartidas entre cinco actores, y la regla de `CTI-2026-049` se aplica igual aquí. Los nombres de fichero que sí se citan —`aws.part07.rar`, `SQL`, `1.outlooks/`— son genéricos y necesarios para documentar el artefacto.

### 3.4 Veredicto por nivel

| Nivel | Veredicto | Motivo |
|---|---|---|
| Estratégico | **Utilizable como advertencia** | El artefacto está medido; el actor no |
| Operacional | **Utilizable** | Infraestructura y catálogo medidos el 27-12-2026; reclamaciones sin verificar |
| Táctico | **No evaluable** | Sin TTP observados por esta célula |
| Técnico | **Hipótesis únicamente** | La CVE del perfil, sin corroborar |

---

# NIVEL ESTRATÉGICO

## E-1. Cuatrocientas treinta y dos entradas, ocho días

**Medición del 19-11-2026, no reverificable.** La comparación con datos actuales está en `E-1.2`.

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `432` | Entradas en la ventana | **Segundo puesto del semestre** |
| `429` | **De ellas, nombres de fichero** | **99 %** (`KJ-1`) |
| `3` | Entradas que podrían ser víctimas | El suelo, no la cifra |
| `8` | **Días con actividad en 184** | 142 y 133 en dos de ellos |
| `0` | Entradas con fecha de publicación | **De 432. Único en el lote** |
| `34` | Entradas con país (8 %) | `KJ-5` |
| `59` | **Reclamaciones en las mismas fechas, según ransomware.live** | Puesto 23, no segundo (`KJ-7`) |
| `54` | Sitios registrados · **6 activos** | La infraestructura más extensa del lote |

La distribución diaria es la primera señal de que algo no cuadra:

| Fecha | Entradas |
|---|---|
| 2026-09-04 | 20 |
| **2026-09-05** | **142** |
| 2026-09-11 | 13 |
| 2026-09-15 | 31 |
| **2026-09-18** | **133** |
| 2026-09-22 | 20 |
| 2026-10-19 | 26 |
| 2026-11-15 | 47 |

Ninguna operación de extorsión publica ciento cuarenta y dos víctimas en un día y nada durante los seis días siguientes. Lo que se publicó el 5 de septiembre fue **un volcado**, y el rastreador lo contó fichero a fichero.

### E-1.1 La prueba, en los propios títulos

Las primeras veinte entradas del 4 de septiembre incluyen la serie `aws.part07.rar` a `aws.part18.rar` —doce entradas consecutivas que son los volúmenes de un único archivo partido—, más `SQL` y `1.outlooks/`. **Doce entradas, un archivo.**

Aplicado el criterio de `Anexo F` a las 432: **429 son nombres de fichero (99,3 %)**.

El mismo artefacto afecta a otros actores de la fuente, aunque con mucha menor intensidad: `Panzer` (17 de 35, 49 %), `incransom` (8 de 248, 3 %), `Booba Project` (4 de 129, 3 %) y `hellcat` (2 de 2). En el semestre completo son **460 entradas de 5.144 (8,9 %)**. En este actor está concentrado casi todo el efecto.

### E-1.2 La corroboración independiente

Un segundo agregador —CTIWatch, evaluado en `CTI-2026-054` `§O-8`— mantiene
ficha de este actor y le atribuye, **en el mismo día de consulta**, una cifra de
víctimas **muy por debajo** de las 432 entradas:

| Fuente | Cifra | Qué cuenta |
|---|---|---|
| cti.fyi, entradas del semestre | **432** | **Ficheros publicados** (`KJ-1`) |
| CTIWatch, cabecera de ficha | 110 | Víctimas, todo el historial |
| CTIWatch, prosa de la misma ficha | **64** | Víctimas, todo el historial |
| **ransomware.live, mismas fechas** (27-12-2026) | **59** | **Reclamaciones, por organización** |
| ransomware.live, todo el historial (27-12-2026) | 165 | Reclamaciones, 163 dominios distintos |

Las dos cifras de CTIWatch **se contradicen entre sí** —defecto sistemático de
esa fuente, presente en seis de seis fichas comprobadas— y por eso no se adopta
ninguna como recuento. **La cifra que resuelve la comparación es la de
ransomware.live**, porque cubre exactamente la misma ventana: 59 frente a 432.

**En diciembre el ritmo ha cambiado.** El actor lleva 50 reclamaciones en el mes, frente a 17
en noviembre y 9 en octubre. Las tandas más recientes son del 15 y del 22 de diciembre.

## E-2. Qué dominios eran falsos, y cuáles no

> **Corrección de la versión 1.2.** Este apartado declaraba falsas a todas las organizaciones
> asociadas a nombres de fichero. Cotejados los dominios con el histórico de ransomware.live
> el 27-12-2026, **dos de ellos son reclamaciones del propio actor**, con ficha en su sitio de
> filtración, publicadas en mayo y julio de 2026. La asignación automática acertó en esos dos
> casos. No se nombran, porque son reclamaciones sin confirmar.

El proceso de enriquecimiento de la fuente recibe un título y devuelve nombre canónico, dominio, país, sector, un resumen en prosa y una puntuación de confianza. Cuando el título es una organización, funciona. **Cuando el título es un nombre de fichero, no se abstiene: infiere.**

| Dominio asignado como víctima | Entradas | Qué se sabe al 27-12-2026 |
|---|---|---|
| `officefiles.com` | 8 | Sin reclamación en el histórico |
| `studiodata.com` | 5 | Sin reclamación en el histórico |
| *(dominio retirado)* | 5 | **Reclamación real del actor**, publicada en 2026 |
| *(dominio retirado)* | 4 | **Reclamación real del actor**, publicada en 2026 |
| **`aws.amazon.com`** | **4** | **Las entradas `aws.partNN.rar`** |
| `managers-share.com` | 3 | Sin reclamación en el histórico |
| `studiodata.it` | 1 | Sin reclamación en el histórico |
| `studioadviser.com` | 1 | Sin reclamación en el histórico |

**El caso de Amazon es el que mejor ilustra el mecanismo.** El enriquecedor leyó `aws.part12.rar`, reconoció la cadena «aws», y concluyó que la víctima era Amazon Web Services: dominio `aws.amazon.com`, país Estados Unidos, sector Tecnología, confianza **0,95**. La cadena «aws» en el nombre de un fichero comprimido indica, como mucho, que el contenido procede de una cuenta de AWS **de la víctima real** — y ni eso es seguro.

Esto conecta con una medición de `CTI-2026-054` `§O-5`: la puntuación de confianza de esta fuente vale 0,95 en el 77,9 % de los registros, y correlaciona con **cuántos campos están poblados**, no con si son correctos. Aquí se ve por qué eso importa: **el registro de Amazon tiene los tres campos duros poblados y los tres son falsos**, y aun así recibió la puntuación alta.

> **La lección transferible, y es incómoda:** un enriquecedor automático que nunca se abstiene mezcla aciertos y errores sin señalar cuáles son. **Descartarlos en bloque es el mismo error que aceptarlos en bloque**: hay que cotejar cada dominio con una segunda fuente.

## E-3. Relevancia regional: quince reclamaciones, ninguna chilena

| Medición sobre ransomware.live, 27-12-2026 | Valor |
|---|---|
| Entradas con país | **159 de 165 (96 %)** |
| Entradas con dominio | **164 de 165** |
| **Latinoamérica** | **15 (9,1 %)**: México 6, Brasil 4, Argentina 3, Colombia 1, Venezuela 1 |
| De ellas, con dominio nacional que confirma el país | 6 |
| **Chile** | **0** por país y **0** dominios `.cl` |
| Mayor concentración | Estados Unidos 68, Canadá 20, Reino Unido 13 |

**La versión 1.0 no vio ninguna de estas quince** porque su fuente sólo traía país en el 8 % de
las entradas. El pre-mortem de `O-5` señalaba ese punto como el más débil del informe, y lo era.

**La ausencia chilena sí se sostiene ahora**, con un límite: un cliente chileno afectado a
través de una filial extranjera, con dominio genérico, no aparecería en este recuento.

## E-4. Decisiones que este informe pide

1. **Retirar la cifra de 432 de cualquier comparación de volumen** del semestre, y rehacer el recuento de los diez primeros con el filtro de `Anexo D`.
2. **Retirar `aws.amazon.com` de cualquier lista de organizaciones comprometidas** que lo recibiera por esta vía, y **volver a revisar los demás dominios** si se descartaron siguiendo la versión 1.1: dos eran reclamaciones reales (`E-2`).
3. **Subir la vigilancia de este actor mientras dure el ritmo de diciembre**, sobre todo en filiales de México, Brasil y Argentina. Para operaciones sólo en Chile, la prioridad sigue siendo baja.
4. **Buscar también las otras marcas del operador.** Una nota de rescate de EstateRansomware, SenSayQ o RebornRansomware puede ser del mismo grupo (`O-1.1`).

---

# NIVEL OPERACIONAL

## O-1. Identificación

| Campo | Valor | Procedencia |
|---|---|---|
| Nombre | BrainCipher · Brain Cipher | Títulos de sus propios sitios |
| Primera nota de rescate | **16-06-2024** | Group-IB |
| Actividad de sus operadores | Al menos desde abril de 2024 | Group-IB |
| Primera entrada en la ventana | 2026-09-04 | Medición propia |
| Última reclamación | **2026-12-23** | Medición propia del 27-12-2026 |
| Linaje | Notas asociadas a muestras detectadas como LockBit; en Linux, variante de Babuk | Group-IB. El perfil de ransomware.live concreta «constructor filtrado de LockBit Black» |
| Modelo declarado | Doble extorsión, exfiltración previa al cifrado | **Perfil de proveedor** |
| Sitios | 86 registrados · 10 disponibles | Medición propia del 27-12-2026 |

### O-1.1 Las otras marcas del mismo operador

Group-IB relaciona cuatro nombres por el parecido de sus notas de rescate, por los correos de contacto y por la tecnología de sus sitios:

| Marca | Vínculo descrito por Group-IB |
|---|---|
| EstateRansomware | Primeros rastros en abril de 2024. Comparte correo de contacto con un grupo sin nombre que a su vez lo comparte con SenSayQ |
| SenSayQ | Nota de estilo similar, y sitios de soporte y de filtración con la misma pila de tecnologías y los mismos scripts |
| BrainCipher | Desde el 16-06-2024. Correo de soporte en el mismo proveedor que SenSayQ |
| RebornRansomware | Desde julio de 2024, con notas de formato similar y contacto por Tox |

**Límite:** el vínculo con BrainCipher es de estilo y tecnología; el correo idéntico lo comparten las otras marcas entre sí, no con él. Group-IB observó también que los datos de la mayoría de las víctimas que siguió **no llegaron a publicarse**, y dudó de que el robo fuera siempre real. Ese análisis es de 2024 y no describe necesariamente la operación actual.

## O-2. Qué se deja ver del modelo

La única observación propia y sustantiva sobre el comportamiento de este actor es **la forma de sus entradas**, y dice algo que vale la pena.

Un sitio de filtración típico publica una ficha por organización: nombre, descripción, tamaño de los datos, plazo, capturas. Este sitio publica, además, **el inventario de ficheros**. Las series de volúmenes numerados consecutivamente, las cadenas que son nombres de tabla —`SQL`—, las rutas que son carpetas de buzón —`1.outlooks/`— son la estructura de un listado de contenido.

Consecuencia para una víctima: **lo que está publicado no es una afirmación sobre lo robado, es un índice de lo robado**. Eso cambia tres cosas. La reclamación es verificable por la propia víctima en minutos, comparando nombres de fichero con su propio sistema de archivos. La presión no depende de la credibilidad del actor. Y el alcance de la exfiltración se puede acotar desde fuera, lo que normalmente es imposible.

Y consecuencia para el analista: **un sitio que publica inventario produce mucho más ruido de recuento que uno que publica fichas**, que es exactamente el artefacto de `E-1`.

## O-3. Infraestructura

**Al 27-12-2026 constan 86 servicios ocultos**: 80 almacenes de ficheros (9 disponibles), 5 portales de negociación (ninguno disponible) y **un único sitio de filtración, disponible**. Las 165 reclamaciones apuntan a él.

En noviembre la otra fuente registraba cincuenta y cuatro direcciones, seis activas. Un mes después **sólo queda disponible una de las seis**:

| Dirección | Última exploración en noviembre | Estado al 27-12-2026 |
|---|---|---|
| `6ft2dfh26wm3w44orpjcgviutvfp25ez2iyh5ego5egvfmifrws7vvqd.onion` | 2026-11-18 | **Disponible** |
| `dkeqrg3fxrijolpgpbsmk6eacare4bg5awrracxdiestki2onyz5bnyd.onion` | 2026-11-19 | No disponible |
| `emdnfl2fv32jhssxcbxlo6dzg2at4d7qbw2md6inz63qzdfgyln5cwyd.onion` | 2026-11-19 | No disponible |
| `lhsxojxowgtwdqlryl72d2v5cpgqv3sll4d47yyqdisersigvfbl5uid.onion` | 2026-11-19 | No disponible |
| `mejouwrwja4iou7myj34rqi7cixyhn7vsa42e2n2dhxzc5mmkiaki3yd.onion` | 2026-11-18 | No disponible |
| `rpoeu7zimfpwxbwmjmjyprqaprtvkj3ykfczhbc4x3voydopffn337id.onion` | 2026-10-26 | No disponible |

### O-3.1 La rotación es por bloques

Las fechas de última exploración de los cuarenta y ocho sitios inactivos se agrupan: **ocho el 22 de agosto, catorce el 24 de octubre, cinco el 5 de noviembre**, y el resto el 19 de noviembre. Eso no es desgaste progresivo: es **sustitución por tandas**.

Los ocho más antiguos conservan título descriptivo —«BrainCipher Dataleak», «Brain Cipher Client Area», «BrainCipher Storage», y uno literalmente «Not Found»— mientras que los cuarenta y seis posteriores no tienen título. La lectura más económica es que los primeros corresponden a una generación anterior de la operación, con portal de negociación y almacenamiento separados, y los posteriores a una infraestructura de rotación rápida sin estructura declarada.

**Y hay un detalle que importa a quien bloquee por dirección:** el sitio titulado «BrainCipher Dataleak» —el principal de la generación antigua— aparece como disponible con estado inactivo y fecha de exploración de hoy. Es uno de los casos del defecto de contradicción de campos documentado en `CTI-2026-054` `§O-7.1`, que afecta al 31 % de los sitios de este lote. **Resuelto en v1.2:** la otra fuente lo da por disponible el 27-12-2026 y es el que recibe las 165 reclamaciones. Era, y sigue siendo, el sitio de filtración vigente.

### O-3.2 El contraste con krybit

Dos de los cinco portales de negociación del actor empiezan por `brain`; ninguno de sus almacenes lleva prefijo legible. En cambio, `krybit` tiene cuatro sitios activos y los cuatro empiezan por `krybit` o `krybie` (`CTI-2026-057`). Son dos decisiones opuestas sobre lo mismo:

- **Prefijo legible**: cuesta cómputo, facilita que la víctima encuentre el sitio correcto y evita suplantaciones, **y hace al actor cazable por patrón**.
- **Dirección aleatoria con rotación por bloques**: no es cazable por patrón, no sirve para reconocimiento de marca, **y obliga al actor a publicar la dirección por otro canal cada vez que rota**.

Este actor usa las dos: prefijo legible donde la víctima debe encontrarlo, y direcciones aleatorias que rotan donde aloja los datos.

## O-4. Clasificación

Aplicando el triaje de `CTI-2026-042` `Anexo D`, el actor cumple **cuatro criterios de siete**: tiene sitio de filtración con contenido publicado, tiene infraestructura propia y extensa, tiene continuidad temporal desde 2024 según el perfil del proveedor, y tiene portal de cliente separado en su generación antigua —lo que responde al criterio más discriminante del método, cómo contacta la víctima: **portal, luego operación y no herramienta**—. Con el análisis de Group-IB cumple un quinto, el de análisis primario. Falla en muestra pública identificada y en víctima confirmada dentro de esta cartera.

**Clase: marca con operación**, con 165 reclamaciones al 27-12-2026.

## O-5. Hipótesis y pre-mortem

**H-1.** *Las 429 entradas-fichero corresponden a menos de veinte organizaciones.* **Probable** *(55–80 %)*. Apoyo: ocho días de actividad, dos con más de 130 entradas, y series de volúmenes consecutivos. En contra: no se puede contar sin leer el sitio.

**H-2.** *El artefacto es del rastreador y no del sitio.* **Muy probable** *(80–95 %)*. Apoyo: otros cuatro actores del semestre presentan el mismo patrón en menor grado, lo que apunta a un criterio de extracción y no a un comportamiento de este actor.

**H-3.** *Las supuestas víctimas de `E-2` son todas falsas.* **REFUTADA en v1.2.** Dos son reclamaciones reales del actor. El caso de Amazon sí es un falso positivo.

**H-4.** *El actor sigue operativo.* **CONFIRMADA en v1.2.** Cincuenta reclamaciones en diciembre, la última del día 23.

### Pre-mortem

*La versión 1.0 avisaba de que, si se equivocaba, sería en `KJ-5`, y así fue*: había ya doce reclamaciones latinoamericanas que no podía ver.

*Si esta versión se equivoca, será en `KJ-6`.* El vínculo entre marcas descansa en una sola fuente de 2024, y las notas de rescate se copian entre grupos.

*El segundo modo de fallo es `H-2`.* Si el inventario de ficheros lo publica el sitio con una ficha por fichero —es decir, si el actor realmente presenta cada archivo como una entrada—, entonces el rastreador estaría representando fielmente el sitio y el artefacto sería de interpretación nuestra, no de extracción. La comprobación exige leer el sitio (`I-1`).

## O-6. Qué se ha revalidado y qué no

| Juicio | Estado al 27-12-2026 |
|---|---|
| `KJ-1`, `KJ-7` | **Revalidados** con una segunda fuente y la misma ventana de fechas |
| `KJ-2` | **Corregido**: se mantiene para Amazon y se retira para dos dominios |
| `KJ-3` | **Sin revalidar.** Nadie ha leído el sitio; es coherente con los 80 almacenes de ficheros |
| `KJ-4` | **Actualizado** con el inventario actual |
| `KJ-5` | **Refutado** en lo latinoamericano; **reforzado** en lo chileno |
| `KJ-6` | **Modificado** con un análisis primario |
| Cifras del 19-11-2026 | **No reverificables**: la fuente responde `403` |

---

# NIVEL TÉCNICO

## X-1. Lo único accionable, y es una hipótesis

El perfil del proveedor atribuye a este actor la explotación de **CVE-2023-28252**, una elevación de privilegios en el controlador CLFS de Windows. No está corroborado: el análisis de Group-IB no la menciona. No se emite como hecho.

Se traslada como **hipótesis de caza** por tres razones: es una vulnerabilidad con parche disponible desde abril de 2023, es de elevación local —lo que la sitúa después del acceso inicial y antes del cifrado, el momento donde la detección tiene más valor—, y es barata de comprobar en un inventario de parches.

**Acción permitida:** verificar el estado del parche. **Acción no permitida:** atribuir a este actor una explotación observada de esa CVE sobre la base de este informe.

El resto del perfil declarado —cifrado dinámico de nombres de API, bloqueos antidepuración, terminación de Windows Defender, variante para Linux, uso de corredores de acceso inicial, adjuntos de suplantación dirigida— **no genera ninguna acción** porque no lleva ni un indicador asociado ni una referencia.

## X-2. Mapa MITRE ATT&CK

Las cinco técnicas proceden del perfil de ransomware.live, de grado `D4`. Se han comprobado una
a una contra ATT&CK 20.1: existen y están vigentes. El 27-12-2026 el perfil declara las mismas
cinco.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento declarado |
|---|---|---|---|
| Ejecución | T1204.002 | Malicious File | Ejecución de un fichero malicioso por el usuario. **Declarado por la fuente `D4`**, no observado. La fuente lo rotula con el nombre de la técnica padre |
| Sigilo | T1070.004 | File Deletion | Autoborrado tras la ejecución. **Declarado `D4`**, no observado |
| Descubrimiento | T1083 | File and Directory Discovery | Enumeración de directorios antes de cifrar. **Declarado `D4`**, no observado |
| Degradación de defensas | T1685 | Disable or Modify Tools | Desactivación de la protección integrada de Windows. **Declarado `D4`**, no observado. Sustituye a la revocada `T1562.001` |
| Impacto | T1486 | Data Encrypted for Impact | Cifrado como medio de extorsión. **Declarado `D4`**, no observado |

**Sólo el cifrado (`T1486`) tiene respaldo en una fuente primaria**: Group-IB lo describe en sus
notas de rescate. Las otras cuatro filas no están corroboradas, y ninguna es de acceso inicial:
esa brecha sigue abierta.


---

## 14. Brechas de inteligencia y requisitos de colección

**G-1. No sabemos cuántas víctimas reales hay tras las 59 reclamaciones del semestre.**
→ **I-1.** Lectura del sitio de filtración activo, agrupando ficheros por organización. Requiere acceso a la red oscura. **Disparador:** cualquier tanda nueva de más de veinte entradas.

**G-2 (CERRADA en 1.2).** Había víctimas latinoamericanas reclamadas: 15 al 27-12-2026 (`E-3`).
→ **I-2.** Contrastar el catálogo con el otro rastreador de la cartera, que puebla el país con más frecuencia. **Hecho.** Nuevo disparador: una reclamación con país Chile o dominio `.cl`.

**G-3 (PARCIAL en 1.2). La CVE de `X-1` y el acceso inicial siguen sin corroborar.** El linaje sí tiene ya fuente primaria.
→ **I-3.** Buscar análisis primario de proveedor con muestra y referencias. **Disparador:** antes de emitir cualquier juicio técnico.

**G-4. No sabemos si el artefacto de granularidad es del rastreador o del sitio.** Es `H-2`, y decide de quién es el error.
→ **I-4.** Comparar una entrada-fichero con la ficha correspondiente en el sitio.

**G-5. Setenta y seis direcciones no disponibles podrían reactivarse.** La rotación por bloques lo hace plausible.
→ **I-5.** Vigilancia periódica del inventario. **Disparador:** reactivación de cualquiera de las de la generación antigua.

---

# ANEXOS

## Anexo A — Indicadores

### A.1 — Infraestructura activa

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | `6ft2dfh26wm3w44orpjcgviutvfp25ez2iyh5ego5egvfmifrws7vvqd.onion` | **Disponible el 27-12-2026.** Sirvió las 142 entradas del 05-09 | Alta | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `dkeqrg3fxrijolpgpbsmk6eacare4bg5awrracxdiestki2onyz5bnyd.onion` | **No disponible el 27-12-2026** | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `emdnfl2fv32jhssxcbxlo6dzg2at4d7qbw2md6inz63qzdfgyln5cwyd.onion` | **No disponible el 27-12-2026** | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `lhsxojxowgtwdqlryl72d2v5cpgqv3sll4d47yyqdisersigvfbl5uid.onion` | **No disponible el 27-12-2026** | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `mejouwrwja4iou7myj34rqi7cixyhn7vsa42e2n2dhxzc5mmkiaki3yd.onion` | **No disponible el 27-12-2026** | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `rpoeu7zimfpwxbwmjmjyprqaprtvkj3ykfczhbc4x3voydopffn337id.onion` | **No disponible el 27-12-2026** | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `nxetaioe4eelwhdwagi3ikv6ee6tttwvnqikalgkrslz7bwvuwqzdeqd.onion` | Sirvió 62 entradas. **Inactivo**, puede volver (`G-5`) | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `ltxnzpfvmr3c3rcbw5x4q2ejy6fmbp7kc35oql3gooyydg7belfmnyad.onion` | Sirvió 47 entradas. Inactivo | Alta como registro | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `vkvsgl7lhipjirmz6j5ubp3w3bwvxgcdbpi3fsbqngfynetqtw4w5hyd.onion` | **El sitio de filtración vigente**, «Brain Cipher Dataleak». Disponible el 27-12-2026; recibe las 165 reclamaciones | **Alta** | 90 días | **Vigilancia. NO bloquear: servicio oculto** |
| artefacto | `mybmtbgd7aprdnw2ekxht5qap5daam2wch25coqerrq2zdioanob34ad.onion` | **«Brain Cipher Client Area»**: el portal de negociación. Inactivo desde 08-2026 | Alta como registro | Histórico | **Análisis. NO bloquear: servicio oculto** |
| artefacto | **86 direcciones registradas · 10 disponibles** | `O-3`. **El bloqueo por dirección no sirve** | Alta | 90 días | Análisis |
| email | `brain.support[@]cyberfear.com` | Correo de soporte en las notas de rescate del actor, según Group-IB (2024) | Moderada, por antigüedad | Histórico | Búsqueda en notas de rescate y correo |
| email | `qn.support[@]cyberfear.com` | Correo de SenSayQ y de un grupo sin nombre que Group-IB vincula al mismo operador (2024) | Moderada, por antigüedad | Histórico | Búsqueda en notas de rescate y correo |
| pattern | **Nota de rescate que empieza por «Dear managers»** e incluye «If you’re reading this, it means your systems have been hacked» | Fórmula de las notas del actor, compartida en parte por sus otras marcas (Group-IB, 2024) | Moderada | Histórico | Identificación en respuesta a incidentes |

### A.2 — Falsos positivos a retirar

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`aws.amazon.com` NO es víctima de este actor** | El enriquecedor lo infirió de `aws.partNN.rar` con confianza 0,95 (`E-2`) | **Alta** | Sin caducidad | **Retirar si entró en alguna lista** |
| artefacto | **`officefiles.com`, `studiodata.com`, `studiodata.it`, `managers-share.com`, `studioadviser.com`: sin reclamación del actor** | No figuran en el histórico al 27-12-2026. **Otros dos dominios que aquí se descartaban sí son reclamaciones** (`E-2`) | Moderada | 90 días | **No ingerir como víctimas** |
| artefacto | **La cifra de 432 entradas no es un recuento de víctimas** | 429 son nombres de fichero (`KJ-1`). **En las mismas fechas ransomware.live registra 59 reclamaciones** (`E-1.2`) | Alta | Sin caducidad | **No citar en comparaciones de volumen** |
| pattern | **Título de entrada con forma `nombre.partNN.rar` o extensión de archivo** | **El detector del artefacto** (`Anexo D`), un minuto de coste | Alta como método | Sin caducidad | **Filtrar antes de contar** |
| artefacto | **0 de 432 entradas con fecha de publicación** | Único del lote, y consecuencia de `KJ-1`: un fichero no tiene fecha de publicación | Alta | Sin caducidad | **Señal secundaria del artefacto** |

### A.3 — Victimología, con su salvedad

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **432 entradas · 429 ficheros · 3 posibles víctimas · 8 días** | La anatomía del artefacto | Alta como recuento | 90 días | Medición |
| cartera | **165 reclamaciones · 15 en Latinoamérica · 0 en Chile** | Medición del 27-12-2026 (`E-3`) | Alta como recuento | 30 días | Medición |
| cartera | **73 de 432 con captura (17 %) · 43 con dominio (10 %)** | El perfil probatorio más pobre del lote, y por la misma causa | Alta como recuento | 90 días | Medición |
| cartera | **Portal de cliente separado del sitio de filtración** en la generación antigua | Criterio 1 del triaje de `CTI-2026-042`: **portal ⇒ operación, no herramienta** | Moderada | Histórico | Clasificación |
| cve | **CVE-2023-28252** (CLFS, elevación local) | **Hipótesis de caza, no hecho.** Sin corroborar (`X-1`) | **Baja** | Hasta corroboración | **Verificar parche. No atribuir** |

## Anexo B — Fuentes y valoración

| # | Fuente | Grado | Qué aportó | Salvedad |
|---|---|---|---|---|
| 1 | API de cti.fyi, entradas y ficha de grupo, 2026-11-19 | **Medición propia** sobre datos de proveedor | Las 432 entradas, los 54 sitios, los recuentos | Evaluada en `CTI-2026-054`. **El artefacto de este informe es un séptimo defecto de esa fuente** |
| 2 | Ficha de perfil del grupo, misma fuente | **Proveedor, con indicio de redacción sintética** | El linaje LockBit 3.0, la CVE de `X-1`, el origen indonesio | **No corroborada en ningún punto.** Registro textual y caracteres de espacio fino indican generación automática |
| 3 | `CTI-2026-054` §O-5 y §O-7.1 | Propio | El comportamiento de la puntuación de confianza y la contradicción de campos de estado | — |
| 4 | `CTI-2026-042` Anexo D | Propio | El triaje de `O-4` | — |
| 5 | `CTI-2026-049` | Propio | La regla de higiene sobre nombres de fichero con datos de persona física (`§3.3`) | — |
| 6 | **CTIWatch**, ficha pública del actor, consultada el 2026-11-19 | Proveedor, **con prosa generada automáticamente declarada por la propia fuente** | **La corroboración independiente del orden de magnitud** de `E-1.2`: 64–110 víctimas frente a 432 entradas | **Sus dos cifras se contradicen entre sí.** No se adopta ninguna como recuento, sólo el orden de magnitud. Evaluada en `CTI-2026-054` `§O-8`. Su `robots.txt` prohíbe el uso de la API: se consultó la página pública |
| 7 | **ransomware.live**, histórico del grupo, fichero anual e inventario de sitios, 2026-12-27 | **Medición propia** sobre datos de proveedor | Las 59 y 165 reclamaciones, el puesto semestral, la lectura regional y el estado de los sitios | Registra lo que el adversario reclama; el país se asigna de forma automática |
| 8 | **Group-IB**, [«Deciphering the Brain Cipher Ransomware»](https://www.group-ib.com/blog/brain-cipher-ransomware/), 14-08-2024 | **B-2.** Primaria, leída en original | Primera nota, linaje, correos y vínculo con otras tres marcas | Tiene más de dos años. **Ya estaba publicado cuando se emitió la versión 1.0, que no lo localizó** |

## Anexo C — Léxico de probabilidad y confianza

ICD 203. **Casi con certeza** ≥99 % · **muy probable** 80–95 % · **probable** 55–80 % · **posible** 40–60 % · **improbable** 20–45 % · **muy improbable** 5–20 %. La **confianza** califica la base de prueba. En este informe las mediciones del artefacto llevan confianza alta; **`KJ-6` es hoy el juicio más frágil**, por descansar en una sola fuente de 2024.

## Anexo D — Cómo detectar que un recuento de víctimas está contando ficheros

Un minuto de coste, y resuelve el caso.

**Paso 1 — Mirar los títulos, no el total.** Diez títulos al azar bastan. Si alguno tiene extensión de archivo, o termina en barra, o es una cadena como `SQL`, sospechar.

**Paso 2 — Buscar series numeradas.** `nombre.part01.rar`, `.part02`, `.part03`. **Es la firma inequívoca**: ninguna organización se llama así, y una serie de doce volúmenes es un archivo, no doce víctimas.

**Paso 3 — Comparar entradas con días de actividad.** Cuatrocientas treinta y dos entradas en ocho días no es actividad: es volcado. Un actor real reparte.

**Paso 4 — Comprobar la cobertura de la fecha de publicación.** Un fichero no tiene fecha de publicación. **Cero de 432 es una señal potentísima**, y es gratis de mirar.

**Paso 5 — Desconfiar del enriquecimiento, sobre todo cuando está completo.** Si el enriquecedor ha asignado dominio, país y sector a un título que es un nombre de fichero, **no los aceptes ni los descartes sin cotejarlos** con una segunda fuente: en este caso Amazon era falso y otros dos dominios eran correctos (`E-2`).

> **El paso más barato es el cuarto y el más concluyente el segundo.** Y la conclusión general va más allá de esta fuente: **un recuento de víctimas es un recuento de fichas, y una ficha no siempre es una víctima.** La cartera ya había tropezado con lo contrario —un actor que publica varias fichas de la misma víctima, en `CTI-2026-050`—; éste es el caso simétrico y mucho más grave, porque multiplica por cien en lugar de por dos.

## Anexo E — Marcos de referencia empleados

ICD 203. Escala de Almirantazgo con los grados propios de la cartera. TLP 2.0 y PAP. Triaje de actor nuevo de `CTI-2026-042` `Anexo D`. Escala de prueba de ocho niveles de `CTI-2026-048` `Anexo D`, aplicada al perfil de proveedor de `KJ-6`. CVE y CVSS para `X-1`. **En v1.0 no se emitió mapa ATT&CK**, por no haber ni una técnica observada. **En v1.1 se emite en `X-2`**, con las cinco técnicas que la fuente declara verificadas contra el catálogo oficial y marcadas una a una como no observadas.

## Anexo F — Paquete legible por máquina

| Medición | Procedimiento |
|---|---|
| Entradas | `GET /api/v1/posts?group=BrainCipher&since=2026-05-19&limit=500` |
| Infraestructura | `GET /api/v1/groups/BrainCipher` → `locations[]` |
| Criterio de nombre de fichero | Expresión regular sobre el título: extensión en `{rar,zip,7z,pdf,png,jpg,txt,sql,csv,xls,doc,tar,gz,bak,eml,msg,pst,vmdk,iso}`, o patrón `\.part\d+\.(rar\|zip\|7z)$`, o `\.z\d{2}$`, o terminación en `/` |
| Resultado | **429 de 432** |
| Falsos positivos | Agrupar `enriched_metadata.domain` sobre las entradas que cumplen el criterio |

## Anexo G — Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.2** | **2026-12-27** | **Revalidación parcial** (`O-6`), con el histórico y el inventario de ransomware.live y un análisis primario de Group-IB. La fuente original responde `403`. **La caducidad pasa a 2027-01-26.** Se cierra `G-2` y se atiende en parte `G-3` | **`KJ-1` y `KJ-7` se confirman con cifra propia**: 59 reclamaciones y puesto 23, frente a 432 y segundo. **`KJ-2` se corrige**: dos dominios declarados falsos son reclamaciones reales. **`KJ-5` se refuta**: hay 15 reclamaciones latinoamericanas; Chile sigue en cero. **`KJ-6` se modifica**: probable operador común con EstateRansomware, SenSayQ y RebornRansomware. `KJ-4` se actualiza a 86 servicios ocultos. `KJ-3` no se revalida |
| 1.1 | 2026-12-14 | **Corrección y remisión.** `CTI-2026-075` remide a este actor sobre el histórico completo por grupo de otra fuente —138 reclamaciones frente a la ventana semestral de 432 entradas— y pasa a ser el expediente de referencia. **La caducidad NO se extiende: sigue en 2026-12-19, porque ningún juicio de esta versión se ha revalidado; han sido sustituidos** | **Se retira la afirmación de `KJ-4` sobre el prefijo legible**, refutada. **Se reinterpreta el recuento de sitios de `KJ-4`**: de los 70 que hoy figuran, 65 son almacenes de ficheros y uno solo es el sitio de filtración, lo que da la causa estructural de `KJ-1`. **Se refuerza `KJ-5`**, que pasa de confianza baja a alta al medirse sobre 137 dominios y no sobre un campo de país poblado al 8 % **Y se emite por primera vez el mapa ATT&CK en `X-2`**, con las cinco técnicas de la fuente verificadas vigentes en v20.1 y marcadas como no observadas **Y las diez direcciones de servicio oculto del `Anexo A` pasan de tipo `domain` a `artefacto`**: como `domain` llegaban a `ioc_url.txt`, que se consume como lista de bloqueo, y bloquear un servicio oculto no produce efecto porque no se resuelve por DNS |
| 1.0 | 2026-11-19 | Emisión inicial. **El expediente se abrió para perfilar al segundo actor del semestre y acabó documentando por qué no lo es.** Incluye la corroboración independiente de `E-1.2`, incorporada el mismo día desde una cuarta fuente | — |

## Anexo H — Realimentación del consumidor

**Para cualquier uso operativo de este actor, el expediente de referencia es `CTI-2026-075`.**

Este informe se corrige si se recibe: una víctima que confirme el incidente; una reclamación con país Chile, que cambiaría `KJ-5`; una muestra o un análisis de 2026, que permitiría actualizar `KJ-6`; o la corroboración de la CVE de `X-1`.
