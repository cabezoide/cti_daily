---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-069"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "Estados Unidos en víctimas · **CORREGIDO en v1.1: Latinoamérica está en este expediente, pero como INFRAESTRUCTURA DE RETRANSMISIÓN y no como víctima** — cinco de las diez direcciones que sirven el sitio de filtración son líneas residenciales de AR, EC, MX y PA · el cero de víctimas sigue siendo estructural"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "SILENT RANSOM GROUP · SRG · Luna Moth · Chatty Spider · UNC3753 · `SilentRansomGroup`"
fecha: "2026-12-02"
caduca: "2027-02-01"
distribucion: "Elaborado con DOS documentos oficiales del FBI leídos en original —el aviso a la industria `20250523-001` del 23-05-2025 y la alerta `FLASH-20260526-01` del 26-05-2026— más CUATRO MEDICIONES PROPIAS fechadas el 02-12-2026: el histórico completo de las tres marcas del catálogo cuyo nombre contiene «silent», la calibración de una señal de detección de relleno por fechas sobre el censo completo de 2025 y 2026, el cruce de la fecha de alta de las 227 marcas con su mayor día de publicación, y la verificación de las nueve técnicas del aviso oficial contra ATT&CK Enterprise v20.1 por estado de revocación. **Un tercio de su catálogo —72 entradas de un solo día— es relleno retrospectivo del agregador y no publicación suya, y se escribió tan despacio que la tasa de publicación no lo distingue de una publicación genuina; lo delatan las fechas.** **Su ausencia latinoamericana no es casualidad de muestreo: el vector exige una llamada telefónica en inglés y, desde 2025, una persona físicamente en el edificio.** **Y el aviso oficial sobre él NO publica ni una dirección IP ni un hash: publica siete herramientas legítimas de administración remota con una salvedad explícita de que su uso no debe atribuirse sin evidencia analítica, que es el modelo correcto.** La colección se disparó al revisar un mapa de priorización de un proveedor comercial de inteligencia; ese mapa NO se cita como fuente y ninguna afirmación de este informe se apoya en él —es disparador de colección, no evidencia—, conforme a `CTI-2026-031` §B.1, y el nombre propietario con que ese proveedor rotula a este actor NO se reproduce: todos los alias del encabezado son de los dos documentos oficiales. **ADVERTENCIA: las siete herramientas del `Anexo A` son software legítimo de administración remota. NO son indicadores bloqueables y llevan tipo `artefacto` por esa razón.** Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-069
## SILENT RANSOM GROUP: el actor que entra andando por la puerta, y el tercio de su catálogo que es relleno retrospectivo
### Cero víctimas latinoamericanas en 222 reclamaciones porque el vector no escala, un tercio del catálogo fechado por el agregador y no por el actor, y un aviso oficial que se niega a publicar indicadores inservibles

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-069` |
| Versión | **1.0 — 2026-12-02** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión |
| Actor | **`SILENT RANSOM GROUP`** (`SRG`). Los dos documentos oficiales dan los mismos tres alias: **Luna Moth**, **Chatty Spider** y **UNC3753**. En el agregador, la marca `SilentRansomGroup`, con **Luna Moth** como nombre alternativo. Descrito como **equipo procedente de Conti** |
| Lo que la distingue | **Su ausencia regional se explica por el vector y no por el azar**: el acceso exige una llamada telefónica en inglés y, en su rama de reserva, **una persona dentro del edificio**. No cifra nada: se lleva los datos y extorsiona con ellos |
| Foco regional | **Estados Unidos, y casi en exclusiva:** 140 de las 152 entradas que declaran país (**92 %**). Seis alemanas, tres británicas, dos canadienses, una rusa. **Cero latinoamericanas. Cero chilenas.** Y §E-3 argumenta que ese cero es **estructural** |
| Horizonte | **Operativo: campaña viva y en aceleración.** Última entrada el 02-12-2026; los cuatro últimos meses completos dan 20, 18, 30 y 34 entradas, el tramo más activo de su historia |
| Caducidad | **2027-02-01 (61 días).** El aviso oficial vigente tiene seis meses y describe un cambio de táctica fechado en «primavera de 2026»; el próximo cambio invalida §T-1 sin tocar §O-2 |
| Origen de los datos | **Dos documentos oficiales del FBI leídos en original** (`20250523-001` y `FLASH-20260526-01`) más **medición propia cuádruple**: el histórico completo de las **tres** marcas con «silent» en el nombre (222 + 6 + 15 registros); la calibración del instrumento de §O-2 sobre **238 racimos** del censo completo de 2025-2026; el cruce de la **fecha de alta de las 227 marcas** con su mayor día de publicación; y las **nueve técnicas** del aviso verificadas contra **ATT&CK v20.1, 1.158 técnicas** |
| Relación con otros informes | **Corrige `CTI-2026-068`, publicado hoy:** su instrumento de tasa **NO detecta** el relleno de este actor, y aquí va el segundo que sí. **Recupera automáticamente un hallazgo de `CTI-2026-064`** que aquel informe había establecido a mano, y eso es su control positivo. **Invierte el resultado de higiene de `CTI-2026-068`**: aquel aviso oficial publicaba 107 direcciones sin salvedad, éste publica **cero** y una salvedad explícita. Aplica la prueba de catálogo de `CTI-2026-055` a tres marcas homónimas |
| Paquete legible por máquina | Las tablas `cti:ioc` del `Anexo A` alimentan `ioc_index.csv`. **Las siete herramientas de administración remota llevan tipo `artefacto` y el único dominio del aviso lleva `domain`**, porque es el sitio de filtración del actor y su acción permitida **sí** autoriza el bloqueo; el tipo sigue a la acción en las dos direcciones. Las señales de conducta del aviso van como `pattern`. **No hay ni una dirección IP ni un hash en este informe, porque el aviso oficial no publica ninguno** |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **El 32 % de su catálogo —72 entradas el 06-05-2025— es relleno retrospectivo, y se escribió tan despacio que la tasa de publicación no lo distingue de una publicación genuina.** `CTI-2026-068` §O-2 estableció que un racimo marca-día con tasa superior a una entrada por segundo es una escritura del agregador. El mayor racimo de este actor —**72 entradas el 06-05-2025, el 32 % de todo su expediente**— se escribió en **18 minutos**, a **0,067 entradas por segundo**, noventa veces por debajo del umbral. El instrumento lo clasifica como publicación. **Y es relleno.** Valoramos **casi con certeza** *(≥99 %)* que aquel instrumento tenga un falso negativo sistemático ante **un recolector que pagina despacio**, porque la tasa mide la velocidad de escritura y no el origen del contenido. **Confianza: alta.** *Base:* medición propia del 02-12-2026 sobre el histórico completo. *Consecuencia:* la tarea `I-1` de aquel informe se amplía: **no basta pasar el instrumento de la tasa**, hay que pasar los dos.

**KJ-2.** **Cuatro señales independientes lo delatan: cero por ciento de fecha de ataque por omisión frente al 83 % del resto de su histórico, el 57 % declarando ataques de más de noventa días antes, casi tres años de fechas dentro de un solo día, y ese día coincide con el alta de la marca en el agregador.** El bloque del 06-05-2025 presenta: **cero por ciento** de entradas con la fecha de ataque por omisión, frente al **83 %** en el resto del histórico del mismo actor; el **57 %** declarando un ataque de más de noventa días antes, con retardo mediano de **112 días**; fechas de ataque que van del **07-06-2022 al 15-04-2025**, casi tres años dentro de un solo día de publicación; y la coincidencia exacta del día con **la fecha de alta de la marca en el catálogo del agregador**. Valoramos **casi con certeza** *(≥99 %)* que el bloque sea la ingesta del contenido acumulado del sitio el día en que el agregador lo incorporó, porque las cuatro señales son independientes entre sí y apuntan al mismo sitio. **Confianza: alta.** *Base:* §O-2, con la calibración de §O-2.2.

**KJ-3.** **La misma señal, aplicada al censo completo, señala el volcado retrospectivo de `shinyhunters` del 03-10-2025, que ya se había establecido a mano por inspección del caso.** Aplicado al censo completo, señala `shinyhunters` el **03-10-2025** con 34 entradas, el **59 %** de más de noventa días y **cero por ciento** de fecha por omisión. La cronología de `CTI-2026-064` ya dice de ese día, literalmente, *«Alta del sitio de filtración en el agregador, con volcado retrospectivo de 45 entradas»*, establecido por inspección del caso. Valoramos **casi con certeza** *(≥99 %)* que el instrumento reproduzca sin conocimiento del caso un hallazgo que exigió trabajo manual, porque la coincidencia es exacta en marca y día. **Confianza: alta.** *Base:* cruce de §O-2.3 con la cronología publicada de `CTI-2026-064`. *Consecuencia:* es la validación más fuerte disponible para un instrumento de este tipo —un positivo conocido e independiente— y es lo que `CTI-2026-068` §O-2 no tenía.

**KJ-4.** **Y destapa que la ingesta retrospectiva no es un accidente: ocurre en veintiuna de las doscientas veintisiete marcas del censo.** Cruzando la fecha de alta de cada marca con su mayor día de publicación, **veintiuna marcas (9,2 %) tienen su día más grande de todo el censo justo el día en que el agregador las incorporó**. De ellas, **tres** presentan además la firma completa de `KJ-2` —cero por omisión y más de la mitad del racimo con más de noventa días—: este actor, `L Group` y `shinyhunters`. Las dieciocho restantes fallan una de las dos condiciones, casi siempre porque su fecha de ataque está al valor por omisión en más del 70 % y entonces **el instrumento no puede hablar**. Valoramos **casi con certeza** *(≥99 %)* el recuento de veintiuna, y **probable** *(55–80 %)* que la cifra verdadera de ingestas retrospectivas sea mayor y el instrumento sólo vea las marcas cuyo sitio mostraba fechas reales. **Confianza: alta para el recuento, moderada para la cifra verdadera.** *Base:* §O-2.4.

**KJ-5.** **El relleno de este actor es los MEJORES datos de su expediente, lo que invierte la intuición y hay que decirlo.** En el bloque del 06-05-2025, el **94 %** de las entradas trae dominio y el **99 %** trae país. En el resto del histórico, **29 %** y **54 %**. Es exactamente lo contrario de lo que `CTI-2026-068` midió en el otro actor, donde el bloque de relleno tenía el 80 % de las entradas sin país. Valoramos **casi con certeza** *(≥99 %)* la asimetría, y **muy probable** *(80–95 %)* que la explicación sea que el sitio mostraba fichas completas cuando se recolectó en bloque y la recolección incremental posterior captura menos. **Confianza: alta para la medición, moderada para la causa.** *Consecuencia de método:* **una ingesta en bloque no implica datos degradados.** Lo que implica es que la FECHA no sirve; los demás campos pueden ser mejores que la media del expediente, y descartar el bloque entero sería perder la mitad buena del dato.

**KJ-6.** **Este actor no tiene una sola víctima latinoamericana en 222 reclamaciones, y el cero es estructural, no de muestreo.** Las 152 entradas que declaran país dan **140 Estados Unidos (92 %)**, seis Alemania, tres Reino Unido, dos Canadá y una Rusia. Cero en toda Latinoamérica y cero en Chile. El motivo está en el vector, que los dos documentos oficiales describen igual: **una llamada telefónica en la que el actor se hace pasar por el departamento de informática de la víctima**, y si eso falla, **el envío de una persona físicamente a la sede** para insertar un dispositivo de almacenamiento. Valoramos **muy probable** *(80–95 %)* que la ausencia regional sea consecuencia del vector —que exige dominio del idioma, conocimiento de las convenciones internas de la víctima y, en su rama de reserva, **presencia física**— y no de un sesgo de colección. **Confianza: moderada-alta.** *Base:* los dos avisos del FBI más el recuento propio. *Consecuencia:* es el contraste exacto con `CTI-2026-068`, cuyo vector es un escáner sin idioma y alcanza **cincuenta y ocho países**.

**KJ-7.** **La relevancia chilena de este actor es la más baja medible, y por una razón que se puede usar: su vector no es exportable sin rehacerlo.** No es sólo que no haya víctimas: es que **el vector no es exportable sin rehacerlo**. Un operador que quisiera alcanzar Chile tendría que llamar en español, conocer cómo se identifica el soporte informático chileno, y —en la rama que el FBI documenta desde abril de 2025— **poner a alguien dentro de un edificio en Chile**. Valoramos **probable** *(55–80 %)* que este actor no alcance a Chile en el horizonte de este informe, y **posible** *(40–60 %)* que la técnica sea copiada por un actor hispanohablante, que es el riesgo real. **Confianza: moderada.** *Base:* los dos avisos oficiales del FBI para el vector, y el recuento propio del 02-12-2026 para el cero regional. *Consecuencia defensiva, y es la única de este informe:* lo que protege contra esto **no es un bloqueo ni una firma**, es un **procedimiento de verificación de identidad del soporte informático**, y eso sí es exportable y sí hace falta en Chile.

**KJ-8.** **El aviso oficial de este actor no publica ni una dirección IP ni un hash, y sí una salvedad explícita de no atribución sobre las siete herramientas legítimas que nombra.** `FLASH-20260526-01` publica **un** dominio, el del sitio de filtración; **siete** herramientas legítimas de administración remota; y una salvedad explícita: *«el uso de estas herramientas no debe atribuirse como malicioso sin evidencia analítica que respalde que se usan por indicación de, o bajo control de, los actores de SRG»*. El aviso de 2025 ya decía que son *«indicaciones potenciales, pero no definitivas»*. Compárese con `AA23-158A`, medido en `CTI-2026-068`: **107 direcciones, ninguna salvedad, y doce pertenecientes a infraestructura de tercero legítimo**. Valoramos **casi con certeza** *(≥99 %)* el contraste, porque son los dos documentos leídos en original. **Confianza: alta.** *Consecuencia:* la cartera tiene ahora **un modelo publicado de cómo debe redactarse la sección de indicadores de un aviso cuando el actor usa herramientas legítimas**, y es este.

**KJ-9.** **Las nueve técnicas del aviso están vigentes, las nueve.** Verificadas contra v20.1 por estado de revocación y con control positivo: `T1566`, `T1598.004`, `T1219`, `T1078`, `T1560`, `T1530`, `T1567`, `T1052.001` y `T1657`. Cero revocadas, cero obsoletas. Valoramos **casi con certeza** *(≥99 %)* el resultado, porque es consulta directa al catálogo. **Confianza: alta.** *Base:* §T-2. *Consecuencia:* un aviso de mayo de 2026 mapea limpio contra el catálogo de diciembre de 2026, mientras uno de junio de 2023 arrastra una referencia muerta (`CTI-2026-068` juicio KJ-13). **La caducidad del mapa ATT&CK de un aviso es función de su edad, no de su calidad**, y tres años es suficiente para que algo se revoque. **Pero hay un tercer modo de desviación que no depende de la edad:** tres de las nueve filas del aviso —`T1598.004`, `T1219` y `T1078`— **asignan una táctica que no es la canónica del catálogo**, y la tabla de §T-2 las normaliza. Valoramos **casi con certeza** *(≥99 %)* la desviación, detectada por la familia `G7.6` de nuestra compuerta. *Consecuencia:* **quien ingiera la tabla de un aviso tal cual hereda la desviación en una de cada tres filas**, y eso no se arregla esperando a que el aviso sea nuevo.

**KJ-10.** **El recuento de víctimas de este actor no es computable, y por una vez el censo público se queda CORTO en vez de largo.** De las 222 entradas, **111 no traen dominio**, de modo que el número de víctimas distintas está entre **108** —los dominios distintos observados— y **219**, y no se puede estrechar. Y el aviso de 2025 del FBI añade la vuelta de tuerca: dice que el actor es *«inconsistente en el uso del sitio y no siempre cumple con publicar los datos de la víctima»*. Valoramos **muy probable** *(80–95 %)* que el número real de víctimas de este actor sea **mayor** que cualquier cifra derivable del censo público. **Confianza: moderada-alta.** *Base:* medición propia más la declaración oficial. *Consecuencia:* es el caso inverso al de `CTI-2026-067`, donde el recuento público sobraba, y al de `CTI-2026-068`, donde sobraba por duplicados. **Aquí falta, y lo dice la fuente oficial, no nuestra inferencia.**

**KJ-11.** **Hay TRES marcas distintas en el catálogo cuyo nombre contiene «silent», y la prueba de catálogo las separa sin ambigüedad.** `SilentRansomGroup` (222 entradas, viva), `silent` (6 entradas, del 23-04 al 21-06-2025, muerta) y `SilentVault` (15 entradas, del 19-11 al 25-11-2026, una semana). Aplicada la prueba de `CTI-2026-055`: **cero víctimas comunes en las tres parejas**. Y `silent` **se solapa en el tiempo** con `SilentRansomGroup` —abril a junio de 2025—, que es la firma de operaciones simultáneas distintas y no de sucesión. Valoramos **casi con certeza** *(≥99 %)* que sean tres operaciones sin relación de catálogo. **Confianza: alta** para la separación de catálogo, **no evaluada** para identidad de operador, que es el límite que `CTI-2026-066` `KJ-3` puso al método. *Base:* §O-1.

**KJ-12.** **Su sitio de filtración está en la Internet abierta, sin Tor, y aun así el censo sólo registra el enlace en 58 de 222 entradas.** Las 58 reclamaciones con enlace apuntan todas al mismo dominio, **sin ni un servicio oculto**. Un sitio accesible sin Tor debería recolectarse mejor que uno oculto, no peor. Valoramos **probable** *(55–80 %)* que la carencia sea del agregador y no del actor, y **posible** *(40–60 %)* que refleje la inconsistencia de publicación que declara el FBI. **Confianza: baja-moderada**, y por eso es `G-4` y no un juicio firme. *Base:* medición propia del 02-12-2026 sobre los 222 enlaces de reclamación del histórico, más el nombre del sitio en `FLASH-20260526-01`. *Consecuencia:* el instrumento contador de `CTI-2026-067` tampoco alcanza aquí, porque el enlace no numera, y **la vía de la paginación propia sí sería posible en este caso precisamente porque el sitio es abierto**. Es `I-3`.

**KJ-13 (nuevo en v1.1).** **El sitio de filtración no ha caído: está detrás de flujo rápido de DNS, y por eso un catálogo que lo consulta una vez lo declara caído.** El parte del 09-12-2026 registró `business-data-leaks.com` como «sitio que ha caído». Medido el mismo día: el dominio **responde HTTP 200 con el título `LEAKED DATA`** y 3.222 octetos, su estado registral es `ok`, y resuelve a **diez direcciones `A` simultáneas con TTL de 110 segundos**, cuyo orden rota en cada consulta sobre un conjunto estable —tres consultas separadas devolvieron las mismas diez—. Valoramos **casi con certeza** *(≥99 %)* las mediciones y **muy probable** *(80–95 %)* que la declaración de caída del catálogo sea artefacto de una resolución única contra un conjunto rotatorio. **Confianza: alta.** *Base:* §O-5.1, medición propia reproducible. *Consecuencia:* **es el séptimo modo en que un canal de telemetría de tercero no mide lo que parece**, y el inverso exacto del de `CTI-2026-073`: allí el catálogo decía «disponible» y el título de la página decía que había sido incautada; **aquí el catálogo dice «caído» y la página sirve su catálogo de filtraciones**. El control es el mismo en los dos casos —**leer el título junto con el estado**— y aquí hay que añadirle uno: **reintentar antes de declarar caído un sitio con TTL corto y respuesta múltiple**.

**KJ-14 (nuevo en v1.1). CORRIGE EL ENCUADRE REGIONAL DE ESTE INFORME.** **Latinoamérica sí está en este expediente, pero del lado de la infraestructura: cinco de las diez direcciones que sirven el sitio de filtración son líneas residenciales de la región.** La versión 1.0 concluyó que el cero latinoamericano era estructural y se predecía desde el vector, y **ese juicio sobre las víctimas no se mueve**. Lo que se añade es otra cosa: de las diez direcciones, **`181.46.198.86` (AR) está en un rango cuyo objeto de registro se llama literalmente `Telecentro S.A. - Clientes Residenciales`**, **`186.101.193.110` (EC) en `Clientes NETLIFE Quito gepon - zona 1`** —una red de acceso de fibra al hogar—, **`187.223.233.9` (MX) en espacio de consumo de `Uninet`**, **`190.31.157.41` (AR)** y **`190.141.201.76` (PA, `Cable Onda`)**; fuera de la región, **`176.45.161.71` está en `Riyadh-Residential-Fixed-Broadband` (SA)**, más `212.112.110.243` (KG), `63.143.98.185` (JM), `95.86.30.3` (MK) y `211.202.224.10` (KR). **Y no son sólo respuestas de DNS: las tres latinoamericanas comprobadas sirven el sitio.** Con la cabecera `Host` del dominio, las tres devuelven **HTTP 200 y los mismos 3.222 octetos** que el dominio. Valoramos **casi con certeza** *(≥99 %)* la titularidad y las respuestas, y **muy probable** *(80–95 %)* que sean equipos de consumo comprometidos y no servidores contratados, porque **tres de los diez objetos de rango declaran «residencial» en su propio nombre**. **Confianza: alta.** *Base:* §O-5.1, registro regional más petición con cabecera `Host`. *Consecuencia:* este expediente entra en **el eje del trayecto** de esta cartera —la región como infraestructura de retransmisión y no como objetivo—, y es el caso más limpio de ese eje, porque **el registro lo dice solo**.

**KJ-15 (nuevo en v1.1).** **Las diez direcciones NO son bloqueables, y el dominio sí: es la regla `R1` en su forma más pura.** Bloquear esas diez direcciones **no corta al adversario** —el conjunto rota con TTL de 110 segundos— y **sí corta a hogares y a abonados de fibra de cuatro países de la región**, que son terceros damnificados y no parte de la operación. El indicador útil sigue siendo **el nombre de dominio**, que `A.1` ya publica con bloqueo autorizado y que no cambia. Valoramos **casi con certeza** *(≥99 %)* el razonamiento, porque descansa en la titularidad medida y en la rotación medida. **Confianza: alta.** *Base:* §A.5. *Consecuencia:* las diez van al `Anexo A` con tipo `artefacto` y **prohibición expresa de bloqueo**, igual que los prefijos objetivo de `CTI-2026-044` §X-4; **ninguna entra en `ioc_ipv4.txt`**. Y la detección correcta no es una lista: es **la pregunta de si un equipo de la red resuelve ese dominio**, que `X-4` ya tenía planteada en forma de pregunta.

> **Qué cambiaría estos juicios.** Cuatro falsadores: **(1)** que aparezca una víctima latinoamericana o chilena, lo que no refutaría `KJ-6` —un caso aislado cabe— pero sí obligaría a reabrir `KJ-7` si llega acompañada de llamada en español; **(2)** que se encuentre en el censo un racimo con la firma completa de `KJ-2` que sea demostrablemente publicación real del adversario y no ingesta, lo que refutaría el instrumento; **(3)** que el agregador publique su método de alta de marca y contradiga la lectura de `KJ-4`; **(4)** que el actor empiece a cifrar, lo que invalidaría la clasificación de §E-1 y el modelo de extorsión entero.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

SILENT RANSOM GROUP se presenta con la etiqueta más sosa posible: 219 víctimas, cero
latinoamericanas, prioridad chilena nula. Lo interesante aparece a los diez minutos de medir.

**El instrumento que esta cartera publicó esta misma tarde no detecta el relleno de este
actor.** `CTI-2026-068` estableció que una ráfaga de escritura del agregador se delata por
la tasa: más de una entrada por segundo. El mayor bloque de este actor —setenta y dos
entradas, el 32 % de su expediente— se escribió en dieciocho minutos, a 0,067 entradas por
segundo. El instrumento dice «publicación». Y es relleno: cuatro señales independientes lo
prueban, incluida la que lo decide, que el día del bloque **es la fecha de alta de la marca
en el catálogo del agregador**.

Así que aquí va el segundo instrumento, que mira el contenido en vez de la velocidad: **qué
proporción del racimo declara un ataque de más de noventa días antes, y qué proporción
lleva la fecha de ataque al valor por omisión.** Calibrado sobre los 238 racimos del censo,
la mediana es cero por ciento y el percentil 95 es el 21 %. Este bloque da **57 %, con cero
por ciento de valor por omisión**.

**Y tiene un control positivo que no hemos elegido nosotros.** Aplicado al censo completo,
el instrumento señala a otro actor un día concreto de octubre de 2025 — y la cronología de
`CTI-2026-064`, escrita hace una semana, ya dice de ese día que fue el alta del sitio con
volcado retrospectivo, establecido entonces a mano. **El instrumento recupera solo lo que
antes costó trabajo.** Eso es lo que `CTI-2026-068` no tenía y es la diferencia entre una
observación y una herramienta.

De paso, el cruce destapa algo más grande: **veintiuna de las doscientas veintisiete marcas
del censo tienen su día de publicación más grande de toda su historia justo el día en que
el agregador las incorporó.** No es un accidente de un actor: es cómo funciona la fuente.

**Sobre el actor en sí, lo relevante es por qué su cero regional es distinto de los demás
ceros de esta cartera.** No es un cero de muestreo. Los dos documentos oficiales del FBI
—uno de 2025 y uno de mayo de 2026, leídos en original— describen un vector que consiste en
una llamada telefónica en la que el operador se hace pasar por el departamento de
informática de la víctima, y que cuando eso falla **manda a una persona a la sede** a
insertar un dispositivo de almacenamiento diciendo que necesita hacer una copia. Ese vector
no escala a otro idioma ni a otro continente sin rehacerlo. El contraste con el informe de
ayer es exacto: aquel actor usa un escáner, no tiene idioma, y aparece en cincuenta y ocho
países; éste tiene que entrar andando por la puerta, y aparece casi sólo en uno.

La consecuencia defensiva para Chile es la única de este informe, y no es técnica: **lo que
para esto sirve es un procedimiento de verificación de identidad del soporte informático**,
y eso sí es exportable — el riesgo chileno real no es este actor, es que alguien copie la
técnica en español.

Queda un hallazgo que conviene leer junto al de ayer. **El aviso oficial de este actor no
publica ni una dirección IP ni un hash.** Publica un dominio —el sitio de filtración—,
siete herramientas legítimas de administración remota, y la advertencia explícita de que su
uso no debe atribuirse como malicioso sin evidencia analítica. Ayer esta cartera midió un
aviso oficial que publicaba ciento siete direcciones sin ninguna salvedad, doce de ellas de
infraestructura de tercero legítimo. **Los dos son del mismo emisor. Éste está bien hecho**,
y ahora la cartera tiene el modelo escrito.

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

1. **¿Es suficiente el instrumento de fechado publicado hoy?** No, y el falso negativo es
   de clase: ante un recolector que pagina despacio, la tasa no ve nada.
2. **¿Qué lo detecta entonces?** El contenido del racimo en vez de su velocidad, con la
   calibración de §O-2.2 y el control positivo de §O-2.3.
3. **¿Por qué este actor no tiene víctimas latinoamericanas?** Porque su vector exige
   idioma y, en su rama de reserva, presencia física. §E-3.
4. **¿Puede un aviso oficial publicar indicadores sin causar daño?** Sí, y éste es el
   ejemplo. §X-3.

### 3.2 Qué NO responde

- **No afirma cuántas víctimas tiene este actor.** `KJ-10`: el recuento no es computable y
  la fuente oficial dice que el sitio no lo refleja todo.
- **No decide si las tres marcas con «silent» comparten operador.** Sólo que no comparten
  catálogo. Es el límite que `CTI-2026-066` `KJ-3` estableció para el método.
- **No reconstruye ninguna intrusión.** Las nueve técnicas de §T-2 son del aviso oficial;
  esta cartera no ha observado ninguna operación de este actor.
- **No mide exposición.** Y aquí no es una brecha: **no hay producto que contar.** El vector
  es una persona al teléfono. El censo de exposición de `CTI-2026-065` no tiene objeto
  aplicable, y decirlo es más honesto que medir algo tangencial.
- **No cuantifica la proporción de bufetes**, pese a que los dos avisos la afirman. §T-1
  explica por qué nuestra prueba independiente no puede, y es un motivo interesante.

### 3.3 Fuentes y grados

<!-- cti:table highlight="propia" -->

| Fuente | Tipo | Cred. | Info. | Nota |
|---|---|---|---|---|
| **Aviso oficial `FLASH-20260526-01`**, FBI, 26-05-2026, **leído en original** | Oficial | **A** | **1** | Fuente fundacional. Base del vector, de los alias, de las nueve técnicas, de las siete herramientas y de la salvedad de `KJ-8` |
| **Aviso oficial `20250523-001`**, FBI, 23-05-2025, coordinado con la agencia de ciberseguridad, **leído en original** | Oficial | **A** | **1** | Base de la cronología del cambio de táctica —la rama presencial está documentada **desde abril de 2025**, no desde 2026— y de la declaración de `KJ-10` sobre la inconsistencia de publicación |
| **Medición propia — histórico de las tres marcas**, 02-12-2026 | Propia | **A** | **1** | 222 + 6 + 15 registros. Base de `KJ-5`, `KJ-6`, `KJ-10`, `KJ-11`, `KJ-12` |
| **Medición propia — calibración del segundo instrumento**, 02-12-2026 | Propia | **A** | **1** | 238 racimos del censo completo. Base de `KJ-2` y de la distribución de §O-2.2 |
| **Medición propia — cruce de fecha de alta de 227 marcas**, 02-12-2026 | Propia | **A** | **1** | Base de `KJ-4`: veintiuna marcas con su mayor día en su fecha de alta |
| Catálogo MITRE ATT&CK Enterprise v20.1 | Oficial | **A** | **1** | Verificación de §T-2 por estado de revocación, con control positivo |
| Catálogo de grupos del agregador público | OSINT agregado | **D** | **4** | De aquí salen el nombre canónico, el alternativo, la fecha de alta de cada marca y la descripción de las tres. La de este actor dice «equipo procedente de Conti» **sin citar fuente**, de ahí el grado |
| `CTI-2026-064`, cronología publicada | Propia (cartera) | **A** | **1** | Es el **control positivo** de `KJ-3`. Se usa exactamente para una cosa: comprobar que el instrumento recupera un hallazgo previo e independiente |
| Cobertura especializada de los dos avisos | OSINT | **C** | **3** | Se usó para **localizar** los documentos oficiales y **no sostiene ninguna afirmación**. Dos cifras de rescate que circulan en esa cobertura se atribuyen allí a un proveedor y **no al FBI**; no se reproducen |

### 3.4 Lo que esta cartera hizo distinto esta vez

**Se corrigió un instrumento propio a las pocas horas de publicarlo, y en un informe
aparte.** La alternativa era enmendar `CTI-2026-068` en silencio. No se hizo: aquel informe
dijo lo que medía y lo midió bien; lo que le faltaba era una clase de relleno que sus datos
no contenían. Dejarlo en pie con su límite documentado aquí vale más que reescribirlo, y es
la misma decisión que `CTI-2026-045` v1.9 tomó con sus cifras.

**Se buscó el control positivo antes de publicar el instrumento nuevo.** El criterio que
`CTI-2026-068` §X-1.4 impuso —si no aparece el hueco, no publicar la detección— aquí no se
podía cumplir, porque la distribución del segundo instrumento es **continua y sin hueco**
(§O-2.2). De modo que se exigió otra cosa en su lugar: **que el instrumento recuperase un
positivo ya establecido por otra vía.** Lo hace, y es `KJ-3`.

**Se dijo que no hay nada que medir cuando no lo hay.** El censo de exposición no se aplicó.
No porque fallara, como en `CTI-2026-068`, sino porque **el vector de este actor no tiene
superficie técnica que contar**. Un informe que midiera «anfitriones con herramientas de
administración remota expuestos en Chile» habría producido una cifra grande, impresionante
y sin relación con esta amenaza.

### 3.5 Veredicto

<!-- cti:table highlight="MUY BAJO" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — victimología** | **MUY BAJO** | Cero víctimas en 222 reclamaciones. `KJ-6` |
| **Relevancia para Chile — estructural** | **MUY BAJO, y con causa identificada** | El vector exige idioma y presencia física; no escala sin rehacerse. `KJ-7` |
| **Relevancia para Chile — por imitación de la técnica** | **MEDIO, y es el único riesgo real** | La suplantación del soporte informático **sí** es exportable al español. `KJ-7`, `I-5` |
| **Relevancia para Latinoamérica** | **MUY BAJO** | Cero entradas en toda la región |
| **Actividad actual** | **ALTA y en aceleración** | 20, 18, 30 y 34 entradas en los cuatro últimos meses completos; última el 02-12-2026 |
| **Calidad del expediente público** | **ALTA** | Dos documentos oficiales del mismo emisor, un año de distancia, con cronología explícita del cambio de táctica |
| **Calidad de la sección de indicadores del aviso** | **ALTA, y es el modelo** | Cero direcciones, cero hashes, salvedad explícita de no atribución. `KJ-8` |
| **Fiabilidad del censo público para este actor** | **COMPROMETIDA en el fechado y CORTA en el recuento** | 32 % del expediente es ingesta retrospectiva; 111 de 222 sin dominio; la fuente oficial dice que el sitio no lo refleja todo. `KJ-2`, `KJ-10` |
| **Aporte metodológico a la cartera** | **ALTO** | Segundo instrumento con control positivo, y la medida de que la ingesta retrospectiva afecta a 21 de 227 marcas. `KJ-3`, `KJ-4` |

---

# NIVEL ESTRATÉGICO

## E-1. Un actor que no cifra, y por qué eso lo cambia todo

<!-- cti:detalle -->

El aviso oficial lo dice en una línea que merece citarse: los actores de este grupo
*«conducen operaciones de robo de datos y extorsión **sin recurrir al cifrado de rescate
tradicional**»*, y *«buscan acceso rápido, exfiltración inmediata y extorsión mediante
amenaza de divulgación pública o venta»*.

Las consecuencias, en orden de importancia defensiva:

- **No hay cifrado, así que no hay momento de descubrimiento.** La víctima de un cifrador
  se entera cuando los ficheros dejan de abrirse. La víctima de este actor se entera
  **cuando recibe el correo de extorsión**, y no antes, porque el aviso declara que las
  campañas *«dejan pocos artefactos en las máquinas comprometidas»*.
- **No hay copia de seguridad que salve.** Restaurar no devuelve la confidencialidad.
- **No hay familia de criptovirus que detectar.** Y por eso el aviso no publica hashes: no
  hay implante propio que firmar. Lo que hay es software legítimo usado por quien no debe.
- **La detección tiene que ser de conducta**, y el aviso lo asume: sus nueve señales son
  todas de conducta o de procedimiento, ninguna es un valor que cargar en un sistema.

## E-2. La cronología del vector, que los dos avisos permiten reconstruir

<!-- cti:timeline -->

| Período | Qué hacía |
|---|---|
| **Desde 2022** | Activo. Correos de llamada de retorno **suplantando cuotas de suscripción** de empresas conocidas, con importes pequeños *«menos propensos a generar sospecha inmediata»*. La víctima llama para cancelar y recibe un enlace que descarga software de acceso remoto |
| **Desde primavera de 2023** | **Objetivo consistente: bufetes estadounidenses**, por *«la naturaleza altamente sensible de los datos del sector legal»* |
| **Desde abril de 2025** | **Cambio de táctica**: llamada directa suplantando al departamento de informática de la propia víctima, y **envío de una persona en persona** a insertar un dispositivo de almacenamiento |
| **23-05-2025** | Aviso a la industria `20250523-001` del FBI, coordinado con la agencia de ciberseguridad |
| **Desde primavera de 2026** | La sesión remota pasa a ser el **primer** intento y la visita física la **rama de reserva**: *«Si ese intento falla, SRG envía a un actor a la ubicación de la víctima»* |
| **26-05-2026** | Alerta `FLASH-20260526-01`. Añade dos herramientas a la lista, nombra el sitio de filtración y **endurece la salvedad de no atribución** |

<!-- cti:note type="info" -->

> **Una corrección a la lectura que circula.** La cobertura especializada presenta la rama
> presencial como novedad de 2026. **El aviso de 2025 ya la describe**, y la fecha es «abril
> de 2025». Lo que cambia en 2026 no es la existencia de la visita física: es **su posición
> en la secuencia**. En 2025 se lee como vía principal; en 2026, como lo que se hace cuando
> la sesión remota no sale. Eso es un dato de madurez operativa —el camino caro se reserva
> para cuando el barato falla— y sólo se ve leyendo los dos documentos en original.

## E-3. El cero latinoamericano, y por qué este cero es distinto de los demás

<!-- cti:bars title="Las 152 entradas que declaran país" -->

| País | Entradas |
|---|---|
| **Estados Unidos** | **140** |
| Alemania | 6 |
| Reino Unido | 3 |
| Canadá | 2 |
| Rusia | 1 |
| **Toda Latinoamérica** | **0** |

Noventa y dos por ciento en un solo país. Se han publicado muchos ceros latinoamericanos, y
casi todos venían con la misma salvedad: *un cero medido es ausencia de hallazgo, no prueba de
ausencia*. **Este lleva una salvedad más débil, y la diferencia está en el vector.**

<!-- cti:stages -->

| Etapa del vector | Qué exige | ¿Escala a Chile? |
|---|---|---|
| Correo de llamada de retorno | Pretexto creíble en el idioma de la víctima | **Sí, con traducción** |
| Llamada suplantando al soporte informático | **Hablar inglés como el soporte de la víctima**, conocer cómo se identifica ese soporte y qué pide | **No sin rehacerlo** |
| Sesión de escritorio remoto concedida por el empleado | Que el empleado crea al que llama | Depende de la anterior |
| **Visita física a la sede** | **Una persona dentro del edificio**, con pretexto operativo verosímil | **No. Es una restricción geográfica dura** |
| Exfiltración y correo de extorsión | Nada específico del país | Sí |

**Las dos etapas centrales son las que no viajan.** Una operación que use este vector sobre
Chile no es la misma operación con otra lista de objetivos: es una operación nueva, con
gente que habla español de Chile y, en la rama de reserva, con alguien capaz de entrar en
una oficina de Santiago. Valoramos **muy probable** *(80–95 %)* que la ausencia regional sea
consecuencia de esto y no de nuestra ceguera.

<!-- cti:note type="warn" -->

> **Lo que esto NO permite concluir, y es importante.** Que Chile esté a salvo de la
> técnica. La **técnica** —suplantar al soporte informático por teléfono para que un
> empleado conceda acceso remoto— **es trivialmente exportable al español**, y no requiere
> nada de este actor: ni su infraestructura, ni sus herramientas, ni su sitio. Lo que no
> escala es **este grupo**; lo que escala es **su idea**.
>
> De modo que el veredicto chileno de §3.5 tiene dos filas y no una: **MUY BAJO** por este
> actor, **MEDIO** por imitación de la técnica. Y la contramedida de las dos es la misma y
> no es técnica (§E-4).

## E-4. La única consecuencia defensiva chilena de este informe, y no es un bloqueo

<!-- cti:detalle -->

Contra un vector que consiste en una llamada telefónica, no hay indicador que cargar. El
aviso oficial lo reconoce al recomendar, entre sus medidas, *«desarrollar y comunicar
políticas sobre cuándo y cómo el departamento de informática de la empresa se autenticará
ante los empleados»*.

Esa frase es la pieza transferible de todo el expediente, y conviene desarrollarla porque
es la respuesta a la pregunta que un lector chileno tiene derecho a hacer —«¿y a mí qué me
importa este actor?»—:

1. **Una contraseña de verificación en el sentido inverso.** La organización define cómo el
   soporte informático se identifica ante el empleado, no al revés. Sin eso, el empleado no
   tiene forma de distinguir una llamada legítima de ésta.
2. **Una regla sobre concesión de acceso remoto.** Que ningún empleado pueda conceder una
   sesión interactiva a partir de una llamada entrante, nunca, sin canal de verificación
   aparte.
3. **Una regla sobre presencia física.** Que nadie que se presente como soporte informático
   acceda a un equipo sin verificación previa. Es la medida que el aviso de 2025 pone
   primera: *«verificar las credenciales de todos los individuos que accedan a los espacios
   de la firma»*.
4. **Inventario de qué herramientas de administración remota están autorizadas**, para que
   la instalación de una que no esté en la lista sea un suceso detectable. Las siete del
   `Anexo A` son todas legítimas; **lo anómalo no es la herramienta, es que aparezca**.

Las cuatro son de procedimiento y ninguna cuesta licencia. Y las cuatro sirven igual contra
cualquier imitador hispanohablante, que es el riesgo chileno real.

## E-5. El recuento que se queda corto, por una vez

<!-- cti:detalle -->

Tres informes seguidos han demostrado que los recuentos de sitios de filtración **sobran**:
`CTI-2026-067` midió 43 entradas que eran 36 víctimas, `CTI-2026-068` midió 1.304 entradas que
eran 1.268 dominios. Aquí ocurre lo contrario y hay que decirlo con la misma claridad.

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Entradas en el histórico | **222** |
| Dominios distintos observados | **108** |
| Entradas **sin dominio alguno** | **111** |
| Dominios repetidos | 3 |
| **Víctimas distintas: cota inferior y superior** | **entre 108 y 219** |

La mitad del expediente no identifica a quién se refiere, de modo que el intervalo no se
puede estrechar con los datos del censo. Y el aviso oficial de 2025 cierra la cuestión
desde la otra dirección: el actor *«es inconsistente en el uso del sitio y no siempre cumple
con publicar los datos de la víctima»*.

**Un actor que no siempre publica produce un censo que subestima.** Valoramos **muy
probable** *(80–95 %)* que el número real de víctimas sea mayor que 219, y esa afirmación no
descansa en nuestra inferencia sino en una declaración del emisor oficial. Para la cartera
es el tercer sentido en que un recuento de sitio de filtración no es una medida, y el único
en que **falla por defecto**.

---

# NIVEL OPERACIONAL

## O-1. Tres marcas con el mismo nombre, separadas por la prueba de catálogo

<!-- cti:detalle -->

El catálogo del agregador tiene **tres** marcas cuyo nombre contiene «silent», y la lista de
huecos de esta cartera llevaba meses sin poder decidir a cuál se refería. La prueba de
catálogo de `CTI-2026-055` lo resuelve en una consulta.

<!-- cti:table highlight="0" -->

| Pareja | Víctimas comunes | De catálogos de |
|---|---|---|
| `SilentRansomGroup` vs `silent` | **0** | 108 y 6 |
| `SilentRansomGroup` vs `SilentVault` | **0** | 108 y 0 |
| `silent` vs `SilentVault` | **0** | 6 y 0 |

Y las tres ventanas temporales, que es la segunda pata del método:

| Marca | Entradas | Primera | Última | Estado |
|---|---|---|---|---|
| **`SilentRansomGroup`** | **222** | 2025-05-06 | **2026-12-02** | **Viva**, y es la de este informe |
| `silent` | 6 | 2025-04-23 | 2025-06-21 | Muerta tras dos meses |
| `SilentVault` | 15 | 2026-11-19 | 2026-11-25 | Una semana; **ninguna de sus 15 entradas trae dominio** |

**`silent` se solapa en el tiempo con este actor** —abril a junio de 2025 contra mayo de
2025 en adelante— y no comparte ni una víctima. Por el método de `CTI-2026-055` eso es la
firma de **dos operaciones simultáneas distintas**, no de una sucesión de marca. Y la
descripción que el catálogo da de `silent` es la de otro modelo de negocio: dice que evita
negociaciones públicas, cifra lo mínimo y **vende la información a competidores**.

<!-- cti:note type="info" -->

> **El límite, que `CTI-2026-066` nos enseñó a declarar.** Lo que estas tres consultas
> separan es el **catálogo**, no el operador. Que tres marcas no compartan ni una víctima
> refuta que una herede el catálogo de otra; **no refuta que detrás haya la misma gente**.
> Para este expediente da igual —ninguna afirmación depende de ello— pero se escribe porque
> la tentación de leer «cero solape» como «sin relación» es exactamente el error que aquel
> informe documentó.
>
> **`SilentVault` merece una nota aparte:** quince entradas en una semana y **cero
> dominios**, lo que la hace invisible a cualquier prueba de catálogo. No es que no solape:
> es que **no se puede comprobar**. Queda como `G-5`.

## O-2. El segundo instrumento de detección de relleno

### O-2.1 Por qué hace falta: el falso negativo del primero

<!-- cti:detalle -->

`CTI-2026-068` §O-2 publicó esta regla: *un racimo marca-día de n≥3 con sello de hora real
cuya tasa supere una entrada por segundo es una escritura del agregador.* Calibrada sobre
1.893 racimos con un hueco vacío de factor 46, detecta sin ambigüedad las ráfagas de un
recolector que escribe un bloque de golpe.

El mayor racimo de este actor la atraviesa sin activarla:

<!-- cti:table highlight="publicación" -->

| Magnitud | Valor |
|---|---|
| Entradas | **72** (el 32 % de todo el expediente) |
| Ventana | **1.079 segundos** (18,0 minutos) |
| Tasa | **0,067 entradas/s** |
| Umbral del primer instrumento | 1,0 entradas/s |
| **Veredicto del primer instrumento** | **publicación** |

Noventa veces por debajo del umbral. **Y es relleno.** El fallo no es de calibración —el
umbral está bien donde está, porque el hueco de aquel censo estaba vacío—: es que **la tasa
mide con qué velocidad escribió el recolector, no de dónde salió el contenido.** Un
recolector que recorre un sitio paginado con pausa de cortesía produce setenta y dos
entradas en dieciocho minutos, que es indistinguible por tasa de un día de publicación
normal.

### O-2.2 El enunciado y su calibración

<!-- cti:detalle -->

> **Un racimo marca-día es ingesta retrospectiva cuando (a) ninguna de sus entradas lleva la
> fecha de ataque al valor por omisión, y (b) más de la mitad del racimo declara un ataque de
> más de noventa días antes del día de publicación.**

La condición (a) es el discriminante fino. `CTI-2026-046` §O-3.1 estableció que el campo de
fecha de ataque se rellena por omisión con el día de observación en el 66,3 % del censo. **Un
racimo con cero por omisión es un racimo cuyas fechas alguien puso una por una**, y la única
razón para hacerlo es que el sitio las mostrara. La condición (b) dice que eran viejas.

Calibración sobre los **238 racimos de n≥10** del censo completo de 2025 y 2026:

<!-- cti:bars title="Porcentaje del racimo con ataque declarado más de 90 días antes del día de publicación" -->

| Tramo | Racimos |
|---|---|
| 0 % | 191 |
| 1–5 % | 8 |
| 5–10 % | 22 |
| 10–25 % | 8 |
| 25–50 % | 4 |
| **50–75 %** | **3** |
| **75–90 %** | **1** |
| **90–100 %** | **1** |

Mediana **0 %**, percentil 75 **0 %**, percentil 90 **9 %**, percentil 95 **21 %**, máximo
**93 %**. El bloque de este actor da **57 %**, con **0 %** de valor por omisión y retardo
mediano de **112 días**.

<!-- cti:note type="warn" -->

> **Este instrumento NO tiene hueco vacío, y por eso no se publica como el primero.**
> `CTI-2026-068` §X-1.4 impuso la regla: si entre los racimos normales y la detección no hay
> un hueco, no hay instrumento, hay un umbral elegido a dedo. **Aquí la distribución es
> continua**: del 25 % al 93 % hay cinco racimos repartidos sin discontinuidad.
>
> De modo que este instrumento es **un indicador graduado, no una prueba binaria**, y se
> publica declarándolo. Lo que lo salva de ser arbitrario es otra cosa: **tiene un control
> positivo independiente** (§O-2.3). Un umbral sin hueco y sin control positivo no se
> publica; con control positivo, se publica diciendo lo que es.
>
> **La formulación que primero probé y descarté** fue la dispersión bruta de fechas de
> ataque dentro del día —máximo menos mínimo—. Daba `babuk2` con 670 días de dispersión y el
> **98 %** de sus entradas al valor por omisión: la dispersión entera la producía **una
> entrada atípica de sesenta**. Un estadístico de rango es inservible aquí; hay que contar
> proporciones.

### O-2.3 El control positivo, que la cartera ya tenía escrito

<!-- cti:detalle -->

Aplicado al censo completo sin filtrar por marca ni conocer ningún caso, el instrumento
señala cinco racimos por encima del 50 %, **todos con cero por ciento de valor por omisión**:

<!-- cti:table highlight="2025-10-03" -->

| Marca | Día | n | % con ataque >90 d | Retardo mediano | ¿El día es la fecha de alta de la marca? |
|---|---|---|---|---|---|
| `orion` | 2026-08-05 | 14 | 93 % | 281 d | no (alta: 2026-01-14) |
| `L Group` | 2026-08-07 | 26 | **88 %** | 464 d | **SÍ** |
| `lockbit5` | 2025-12-26 | 52 | 73 % | 233 d | no (alta: 2025-12-04) |
| `lockbit5` | 2025-12-07 | 37 | 62 % | 235 d | no (alta: 2025-12-04) |
| **`shinyhunters`** | **2025-10-03** | **34** | **59 %** | **95 d** | **SÍ** |

La última fila es el control. **La cronología de `CTI-2026-064`, publicada hace una semana,
ya dice de ese día exactamente esto:** *«Alta del sitio de filtración en el agregador, con
volcado retrospectivo de 45 entradas»*, con base «medición propia». Aquel informe lo
estableció inspeccionando el caso. **Este instrumento lo recupera sin saber que el caso
existe.**

Valoramos **casi con certeza** *(≥99 %)* que eso valide el instrumento, porque un positivo
conocido, independiente y anterior es la mejor prueba disponible para un indicador sin hueco
de separación.

<!-- cti:note type="info" -->

> **Y las tres filas que NO coinciden con la fecha de alta dicen otra cosa, igual de útil.**
> `orion` y los dos racimos de `lockbit5` tienen la firma de contenido —cero por omisión,
> mayoría de ataques viejos— **pero caen 3, 22 y 203 días después del alta de su marca**. Eso
> no es ingesta retrospectiva del agregador: es, con toda probabilidad, **publicación
> retardada del propio adversario**, que es exactamente lo que `CTI-2026-068` §O-4 midió como
> conducta normal de un actor de extorsión —retardos de 11 a 79 días—.
>
> **El instrumento, por tanto, no distingue por sí solo ingesta de extorsión lenta.** Lo que
> las distingue es la tercera señal: **la coincidencia con la fecha de alta de la marca.** Y
> por eso el enunciado de §O-2.2 identifica «ingesta retrospectiva» sólo cuando esa
> coincidencia se da, y en los demás casos se queda en «contenido antiguo publicado de
> golpe», que es una descripción y no un diagnóstico.

### O-2.4 El hallazgo grande: veintiuna marcas de doscientas veintisiete

<!-- cti:detalle -->

Si la coincidencia con la fecha de alta es la señal decisiva, la pregunta siguiente es
cuántas marcas la presentan. Cruzando, para las 227 marcas del censo, el día de su racimo
más grande con su fecha de alta en el catálogo:

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Marcas del censo | **227** |
| **Marcas cuyo mayor racimo (n≥10) cae EN su fecha de alta** | **21 (9,2 %)** |
| De ellas, con la firma completa de §O-2.2 | **3** |
| De ellas, con más del 70 % de fecha por omisión —el instrumento no puede hablar— | **6** |

**Para una de cada once marcas del censo, el día de publicación más grande de toda su
historia es el día en que el agregador la incorporó.** Eso no es una anomalía de un actor:
es cómo funciona la fuente, y cualquier análisis que tome el mayor día de una marca como
pico de actividad del adversario está, en una de cada once marcas, midiendo el calendario
del recolector.

Las tres con firma completa son este actor, `L Group` y `shinyhunters`. Las dieciocho
restantes caen por una de dos razones, y conviene separarlas: seis porque su campo de fecha
de ataque está al valor por omisión en más del 70 % —y entonces **el instrumento es ciego,
no negativo**—, y doce porque sus ataques declarados son recientes, lo que es compatible con
que el sitio fuera nuevo cuando se dio de alta.

### O-2.5 La confirmación incidental de la regla `R7`

<!-- cti:note type="info" -->

> Medido al calibrar: el bloque de este actor tiene **72 entradas en el histórico por grupo**
> y **40 en el fichero anual** del censo. Es la regla `R7` de la vigilancia diaria —«el
> fichero anual no es el universo»— con una cifra concreta: **el anual contiene el 56 % del
> bloque**. Quien reproduzca este instrumento sobre el fichero anual verá el racimo más
> pequeño y con el porcentaje distinto, y **podría quedarse por debajo del 50 %**. Se
> consigna porque es la diferencia entre detectar y no detectar.

## O-3. El relleno como los mejores datos del expediente

<!-- cti:detalle -->

`CTI-2026-068` midió un bloque de ingesta con el **80 %** de sus entradas sin país, y de ahí
salía naturalmente la idea de que una ingesta en bloque degrada el dato. **Aquí ocurre lo
contrario, y con margen amplio.**

<!-- cti:table highlight="94 %" -->

| | Bloque del 06-05-2025 | Resto del histórico |
|---|---|---|
| Entradas | 72 | 150 |
| Con dominio | **68 (94 %)** | 43 (**29 %**) |
| Con país | **71 (99 %)** | 81 (**54 %**) |
| Con fecha de ataque distinta de la de publicación | **72 (100 %)** | 25 (**17 %**) |

El bloque de relleno es, en los tres campos, **entre dos y seis veces más completo** que la
recolección incremental de los dieciocho meses siguientes. Valoramos **muy probable**
*(80–95 %)* que la causa sea que el recolector leyó fichas completas al recorrer el sitio en
bloque y capta menos en las pasadas incrementales. **Confianza: moderada** para la causa.

<!-- cti:note type="warn" -->

> **La consecuencia de método, y corrige una lectura que `CTI-2026-068` invitaba a hacer.**
> Un racimo de ingesta retrospectiva **no es dato malo que haya que descartar**: es dato
> cuya **FECHA** no sirve. Los demás campos pueden ser los mejores del expediente, como aquí.
>
> La regla correcta es por tanto más fina de lo que parecía ayer: **detectado un racimo de
> ingesta, se invalida su fecha y se conserva todo lo demás.** Descartar el bloque entero
> habría costado aquí el 61 % de los dominios y el 47 % de los países de todo el expediente.

## O-4. Victimología: lo que se puede decir y lo que no

<!-- cti:detalle -->

Los dos avisos oficiales afirman que el objetivo consistente desde la primavera de 2023 son
**los bufetes estadounidenses**, y el de 2025 añade una frase que resulta ser la clave de
por qué no podemos confirmarlo con nuestra propia prueba: *«la mayoría de las víctimas de
SRG son bufetes **o empresas con convenciones de nombre similares**»*.

El reparto sectorial que el censo declara:

<!-- cti:bars title="Sector declarado, 222 entradas" -->

| Sector | Entradas |
|---|---|
| Servicios profesionales | 110 |
| Sin determinar | 61 |
| Servicios financieros | 42 |
| Hostelería | 3 |
| Energía y servicios públicos | 2 |
| Manufactura | 2 |
| Tecnología | 1 |
| Comercio | 1 |

La mitad en servicios profesionales, que es compatible. Pero nuestra prueba independiente
—buscar marcas léxicas de bufete en el dominio de la víctima— **da sólo 16 de las 111
entradas con dominio, el 14 %**, muy por encima de la tasa base pero muy por debajo del
83 % que resulta de buscar en el texto descriptivo del propio agregador.

<!-- cti:note type="warn" -->

> **La discrepancia no es un error de medición: es el fenómeno que el FBI nombra.** Los
> bufetes estadounidenses **no se llaman «law»**: se llaman por los apellidos de sus socios,
> concatenados. Una prueba léxica que busque «law», «legal» o «attorney» es ciega a la
> inmensa mayoría de ellos **por construcción**, y el 14 % que encuentra son precisamente los
> que sí llevan la palabra.
>
> Y eso ilumina la frase del aviso: si la convención de nombre es «apellido más apellido»,
> entonces **«empresas con convenciones de nombre similares»** significa empresas que
> *parecen* bufetes por el nombre. Lo cual sugiere —y es inferencia nuestra, **posible**
> *(40–60 %)*, no afirmación del FBI— que **la lista de objetivos se construye por patrón de
> nombre** y no por sector verificado. Si es así, explicaría a la vez la concentración
> sectorial y los falsos positivos sectoriales que el propio aviso admite.
>
> **Lo que se publica, por tanto, es el 14 % como cota inferior comprobada y la afirmación
> oficial como lo que es: afirmación oficial.** No se publica una cifra de bufetes, porque la
> única que podríamos dar sale de la clasificación del agregador y no de medición propia. Es
> `G-3`.

## O-5. El sitio de filtración, en la Internet abierta

<!-- cti:detalle -->

El aviso de 2026 nombra el sitio: un dominio **en la Internet abierta**, no un servicio
oculto. Nuestra medición lo confirma y añade una rareza:

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Entradas con enlace de reclamación | **58 de 222 (26 %)** |
| Dominios distintos en esos enlaces | **1** |
| **Enlaces a servicio oculto de Tor** | **0** |

Un sitio accesible sin Tor es más fácil de recolectar que uno oculto, de modo que cabría
esperar **mejor** cobertura de enlaces que en los actores con sitio en Tor, no peor. Y sin
embargo sólo una de cada cuatro entradas trae enlace.

Dos lecturas, y no las podemos separar: o es carencia del agregador —**probable**
*(55–80 %)*— o refleja la inconsistencia de publicación que el FBI declara, es decir que
muchas víctimas del censo nunca tuvieron página —**posible** *(40–60 %)*—. Queda como `G-4`.

<!-- cti:note type="info" -->

> **Pero abre una vía de colección que esta cartera no tiene en ningún otro expediente.** El
> instrumento contador de `CTI-2026-067` no sirve aquí, porque estos enlaces no numeran. La
> alternativa que aquel informe dejó escrita —*«la vía para los demás no es el contador sino
> la paginación del propio sitio, y eso exige recolección propia que esta cartera no hace»*—
> **es practicable en este caso concreto**, porque el sitio no está en Tor y su paginación es
> accesible con una petición ordinaria. Es `I-3`, y es el único actor de los 55 del que se
> puede decir.

## O-5.1 La medición del 9 de diciembre de 2026: el sitio no cayó, y quién lo sirve *(añadida en la versión 1.1)*

El parte del día registró el dominio como **sitio caído**. Lo que se midió a continuación dice
otra cosa.

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Respuesta del dominio | **HTTP 200**, 3.222 octetos |
| **Título de la página** | **`LEAKED DATA`** |
| Estado registral | `ok` |
| Direcciones `A` simultáneas | **10** |
| **TTL** | **110 segundos** |
| Conjunto en tres consultas separadas | **el mismo; sólo rota el orden** |
| Latinoamericanas de las diez | **5** |

### O-5.1.1 Quién sirve el sitio

<!-- cti:table highlight="Clientes Residenciales" -->

| Dirección | País | Objeto de registro | ¿Sirve el sitio? |
|---|---|---|---|
| `181.46.198.86` | **AR** | **`Telecentro S.A. - Clientes Residenciales`** | **HTTP 200, 3.222 octetos** |
| `186.101.193.110` | **EC** | **`Clientes NETLIFE Quito gepon - zona 1`** | **HTTP 200, 3.222 octetos** |
| `187.223.233.9` | **MX** | `Uninet S.A. de C.V.`, espacio de consumo | **HTTP 200, 3.222 octetos** |
| `190.31.157.41` | **AR** | `Apolo - Gold Telecom` | no comprobada |
| `190.141.201.76` | **PA** | `Cable Onda` | no comprobada |
| `176.45.161.71` | SA | **`Riyadh-Residential-Fixed-Broadband`** | no comprobada |
| `212.112.110.243` | KG | `AKNET Educational and Science` | no comprobada |
| `63.143.98.185` | JM | `DIGICEL` | no comprobada |
| `95.86.30.3` | MK | `INEL` | no comprobada |
| `211.202.224.10` | KR | sin respuesta del registro | no comprobada |

**Tres de los diez objetos de registro declaran «residencial» en su propio nombre**, y es la
clase de dato que no admite interpretación: no lo deduce el analista, lo escribió el operador al
registrar el rango.

<!-- cti:note type="warn" -->

> **Lo que esto prohíbe.** Bloquear estas diez direcciones **no corta al adversario**, porque el
> conjunto rota con 110 segundos de TTL, **y sí corta a hogares y abonados de fibra de cuatro
> países de la región**. Van al `Anexo A.5` con prohibición expresa. **El indicador bloqueable
> sigue siendo el nombre de dominio**, que no ha cambiado.

### O-5.1.2 Qué queda del disparador `I-3`

`I-3` pedía intentar la paginación propia del sitio, por ser el único de los cincuenta y seis
accesible sin Tor. **Queda parcialmente ejecutado y mejor acotado:** el sitio responde a una
petición ordinaria, de modo que la vía **es practicable**; y ahora se sabe por qué cualquier
recolección contra él será intermitente —**el flujo rápido hace fallar una fracción de los
intentos**—, de modo que el procedimiento necesita reintento y no una sola pasada. `G-2` y `G-4`
siguen abiertas.

---

# NIVEL TÁCTICO

## T-1. La cadena de ataque, según los dos documentos oficiales

<!-- cti:stages -->

| # | Etapa | Lo que dice el aviso |
|---|---|---|
| **1** | **Contacto** | Llamada directa al empleado, o correo que **le urge a llamar él** a un número controlado por el actor. El actor se presenta como **empleado del departamento de informática de la propia víctima** |
| **2** | **Persuasión** | Estando al teléfono, dirige al empleado para que **conceda acceso a una sesión de escritorio remoto** |
| **3** | **Reserva, si falla el paso 2** | **Envía a una persona a la sede** de la víctima a insertar un dispositivo de almacenamiento, diciéndole que necesita *«crear una imagen del dispositivo o un fichero de respaldo»* para atender los efectos del correo de suplantación |
| **4** | **Escalada** | *«Escalan privilegios mínimamente»*. Si el equipo no tiene privilegios de administrador, el aviso de 2025 precisa que usan **la versión portable** de la herramienta de copia |
| **5** | **Exfiltración** | Copia segura sobre SSH, o una copia **oculta o renombrada** de la herramienta de sincronización. También **a plataformas de almacenamiento en nube corporativas**. En la rama presencial, **a un disco externo o memoria USB** |
| **6** | **Extorsión** | Correo amenazando con vender o publicar. **Llamadas a empleados y a CLIENTES** de la víctima para presionar a negociar |
| **7** | **Publicación** | Sitio en la Internet abierta. El aviso de 2025 advierte que **son inconsistentes y no siempre publican** |

<!-- cti:note type="warn" -->

> **Tres detalles de esta cadena que no se parecen a nada más en esta cartera.**
>
> **El paso 3 es una restricción física, y es lo que hace este expediente raro.** Ningún otro
> de los 55 informes describe un vector que exija presencia corporal. Tiene una consecuencia
> defensiva que no es informática —el control de acceso al edificio— y una consecuencia
> analítica: **el alcance geográfico del actor está acotado por donde puede poner gente.**
>
> **El paso 6 llama a los clientes de la víctima.** Para un bufete, eso significa llamar a
> los clientes del bufete, que es presión de una naturaleza distinta: no amenaza con publicar
> los datos, amenaza con **destruir la relación profesional** antes de publicar nada.
>
> **El paso 5 usa el almacenamiento en nube de la propia víctima como destino.** La
> exfiltración no sale necesariamente de la organización en el primer salto, lo que la vuelve
> invisible a cualquier control que vigile el perímetro y no el uso interno.

## T-2. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Acceso inicial | T1566 | Phishing | `FLASH-20260526-01`, verificada vigente en v20.1 |
| Reconocimiento | T1598.004 | Phishing for Information: Spearphishing Voice | `FLASH-20260526-01`, verificada vigente |
| Mando y control | T1219 | Remote Access Tools | `FLASH-20260526-01`, verificada vigente |
| Acceso inicial | T1078 | Valid Accounts | `FLASH-20260526-01`, verificada vigente |
| Recolección | T1560 | Archive Collected Data | `FLASH-20260526-01`, verificada vigente |
| Recolección | T1530 | Data from Cloud Storage | `FLASH-20260526-01`, verificada vigente |
| Exfiltración | T1567 | Exfiltration Over Web Service | `FLASH-20260526-01`, verificada vigente |
| Exfiltración | T1052.001 | Exfiltration over USB | `FLASH-20260526-01`, verificada vigente |
| Impacto | T1657 | Financial Theft | `FLASH-20260526-01`, verificada vigente |
| **Mando y control** | **T1568.001** | **Dynamic Resolution: Fast Flux DNS** | **Medición propia del 09-12-2026** (`KJ-13`): diez direcciones `A` simultáneas con TTL de 110 s sobre un conjunto estable que rota. Verificada vigente en v20.1 |
| **Mando y control** | **T1090.002** | **Proxy: External Proxy** | **Medición propia del 09-12-2026** (`KJ-14`): tres direcciones residenciales sirven el sitio con la cabecera `Host`, HTTP 200 y 3.222 octetos idénticos. Verificada vigente en v20.1 |

<!-- cti:note type="info" -->

> **Las nueve, vigentes.** Verificado el 02-12-2026 contra ATT&CK Enterprise **v20.1, 1.158
> técnicas**, por estado de revocación y no por existencia, con control positivo de una
> técnica revocada conocida. **Cero revocadas, cero obsoletas.**
>
> El contraste con `CTI-2026-068` juicio KJ-13 es instructivo: aquel aviso, de junio de 2023,
> arrastraba una referencia que v20.1 ha revocado. Éste, de mayo de 2026, mapea limpio. **La
> caducidad del mapa ATT&CK de un documento es función de su edad, no de su calidad**, y tres
> años bastan para que algo se mueva. Cualquier informe de esta cartera que cite técnicas de
> un aviso de más de dos años debe reverificarlas antes de usarlas.
>
> **TRES de las nueve filas del aviso están bajo una táctica que no es la canónica, y la
> tabla de arriba las normaliza.** Se consigna porque el identificador es del emisor oficial
> pero la táctica no coincide con el catálogo, y la compuerta de esta cartera lo detecta:
>
> | Técnica | Táctica en el aviso | Táctica en v20.1 | Aquí |
> |---|---|---|---|
> | `T1598.004` | «Resource Development / Social Engineering» | Reconnaissance | **Reconocimiento** |
> | `T1219` | «Execution» | Command and Control | **Mando y control** |
> | `T1078` | «Credential Access» | Stealth, Persistence, Privilege Escalation, Initial Access | **Acceso inicial** |
>
> Ninguna de las tres afecta a la validez de los identificadores, que son los nueve correctos
> y vigentes. Pero **un aviso oficial que asigna tácticas a mano se desvía del catálogo en una
> de cada tres filas**, y quien ingiera su tabla tal cual hereda la desviación. Es un tercer
> modo de caducidad de un mapa ATT&CK, además de la revocación y el renombrado: **la
> asignación de táctica nunca fue canónica.** Se detecta con la familia `G7.6` de la
> compuerta, y conviene pasarla sobre todo informe que copie una tabla ajena.

## T-3. Las siete herramientas, y por qué no son indicadores

<!-- cti:detalle -->

El aviso de 2026 nombra siete herramientas de administración remota y la de 2025 cinco de
ellas. Son, todas, **software comercial legítimo**:

| Herramienta | ¿En el aviso de 2025? | ¿En el de 2026? |
|---|---|---|
| Zoho Assist | sí | sí |
| Syncro | sí | sí |
| AnyDesk | sí | sí |
| Splashtop | sí | sí |
| Atera | sí | sí |
| **Quick Assist** | no | **sí (nuevo)** |
| **RustDesk** | no | **sí (nuevo)** |

Y las dos de exfiltración: la copia segura sobre SSH y la herramienta de sincronización,
esta última *«oculta o renombrada»*, que es el único detalle de la cadena que sí constituye
una anomalía detectable: **un binario de sincronización con nombre cambiado no tiene uso
legítimo.**

<!-- cti:note type="warn" -->

> **La salvedad del aviso, que esta cartera debería citar cada vez que publique una lista de
> herramientas.** Dice, literalmente: *«El uso de estas herramientas no debe atribuirse como
> malicioso sin evidencia analítica que respalde que se usan por indicación de, o bajo
> control de, los actores de SRG.»*
>
> Y el de 2025, un año antes: *«se aconseja a los defensores de red tratar lo siguiente como
> indicaciones potenciales, pero no definitivas, de actividad de SRG.»*
>
> **Esto es exactamente la regla `R7` de la compuerta de esta cartera** —una fila cuya acción
> prohíbe el bloqueo no puede llevar un tipo que alimente una lista de bloqueo—, escrita por
> el emisor oficial antes de que nosotros la implementáramos. Las siete filas del `Anexo A`
> llevan tipo `artefacto` por esta razón y no por una decisión nuestra.

---

# NIVEL TÉCNICO

## X-1. El instrumento, en forma reproducible

<!-- cti:detalle -->

**Entrada:** el histórico por grupo de una marca, o el censo completo.
**Agrupación:** por par (marca, día de publicación).
**Filtro previo obligatorio:** descartar del cómputo las entradas cuyo sello de publicación
sea exactamente medianoche sin microsegundos. Son **186 en el censo (1,04 %)** y carecen de
hora conocida; `CTI-2026-068` §O-2.3 documenta que no filtrarlas produce 141 detecciones
falsas en el instrumento de la tasa. Aquí no afectan al conteo de fechas, pero el filtro se
mantiene para que los dos instrumentos operen sobre el mismo universo.

**Los dos estadísticos, por racimo de n≥10:**

1. `p_omision` = proporción de entradas con fecha de ataque **igual** al día de publicación.
2. `p_viejo` = proporción de entradas con fecha de ataque **anterior en más de 90 días** al
   día de publicación.

**Lectura:**

<!-- cti:table highlight="ingesta retrospectiva" -->

| Condición | Lectura |
|---|---|
| `p_omision` > 0,70 | **El instrumento es ciego.** No negativo: ciego. El campo no lleva información en este racimo |
| `p_omision` = 0 **y** `p_viejo` > 0,50 **y** el día **no** es la fecha de alta de la marca | **Contenido antiguo publicado de golpe.** Descripción, no diagnóstico: compatible con extorsión retardada del adversario (§O-2.3) |
| `p_omision` = 0 **y** `p_viejo` > 0,50 **y** el día **es** la fecha de alta de la marca | **Ingesta retrospectiva del agregador.** Se invalida la fecha del racimo y **se conserva todo lo demás** (§O-3) |
| resto | Sin indicio |

**Calibración publicada:** 238 racimos de n≥10 del censo de 2025-2026. `p_viejo` tiene
mediana 0, percentil 90 = 0,09, percentil 95 = 0,21, máximo 0,93. Cinco racimos por encima
de 0,50, los cinco con `p_omision` = 0.

**Límite declarado:** la distribución **no tiene hueco vacío**, a diferencia del instrumento
de la tasa. El umbral de 0,50 está elegido por el percentil, no por una discontinuidad. Lo
que sostiene el instrumento es el control positivo de §O-2.3, no la forma de la
distribución, y esa diferencia debe acompañar a toda cita de esta regla.

## X-2. Lo que los dos instrumentos cubren juntos

<!-- cti:table highlight="SÍ" -->

| Caso | ¿Lo ve el instrumento de la tasa (`CTI-2026-068`)? | ¿Lo ve el de las fechas (este informe)? |
|---|---|---|
| Ráfaga de escritura del agregador, 122 entradas en 3,67 s | **SÍ** (33,2 entradas/s) | **no** — 120 de 122 con fecha por omisión: ciego |
| Ráfaga de escritura, 66 entradas en el mismo segundo | **SÍ** (≈66.000 entradas/s) | **no** — mismo motivo |
| **Ingesta paginada, 72 entradas en 18 minutos** | **no** (0,067 entradas/s) | **SÍ** (`p_viejo` = 0,57, `p_omision` = 0) |
| Ingesta paginada, 34 entradas, caso de `CTI-2026-064` | **no** | **SÍ** (`p_viejo` = 0,59, `p_omision` = 0) |
| Marca cuyo sitio no mostraba fechas | no | **ciego** |

**Los dos son necesarios y ninguno basta.** El de la tasa ve escrituras rápidas con fechas
inútiles; el de las fechas ve ingestas lentas con fechas reales. Son complementarios porque
**miden cosas distintas**, y el caso de `CTI-2026-068` demuestra que un racimo puede activar
uno y ser invisible al otro en **las dos direcciones**.

**Lo que ninguno cubre:** la ingesta lenta de un sitio que no mostraba fechas de ataque. Ese
caso es, con los datos del censo, **indetectable**, y se declara como `G-1`.

## X-3. El aviso oficial bien hecho, para que conste

<!-- cti:detalle -->

`CTI-2026-068` midió `AA23-158A` y encontró que doce de sus 106 direcciones pertenecían a
infraestructura de tercero legítimo, las doce en su lista «de alta confianza», y que 103 de
106 no tenían reputación adversa hoy. La conclusión de aquel informe era que *«el aviso avisa
(o no) y la ingesta no lee»*. Conviene publicar el contraejemplo del mismo emisor:

<!-- cti:table highlight="0" -->

| | `AA23-158A` (06-2023) | `FLASH-20260526-01` (05-2026) |
|---|---|---|
| Direcciones IP publicadas | **107** | **0** |
| Hashes publicados | varios | **0** |
| Dominios publicados | varios | **1**, el sitio del actor |
| Herramientas legítimas nombradas | sin distinguir | **7, explícitamente marcadas** |
| Salvedad de no atribución | **ninguna** | **explícita y literal** |
| Direcciones de tercero legítimo en la lista | **12** | **no aplica** |
| Referencias ATT&CK revocadas hoy | **1** | **0** |

El segundo documento no publica nada ingerible **porque no hay nada ingerible que publicar**,
y en lugar de rellenar la sección con lo que tenía a mano, explica qué buscar y advierte de
qué no concluir. **Es el modelo**, y esta cartera lo adopta como criterio: si un actor opera
con herramientas legítimas, la sección de indicadores se redacta así.

## X-4. Qué buscar, en forma de pregunta y no de valor

<!-- cti:detalle -->

Dado que no hay indicadores bloqueables, la detección se escribe como preguntas al entorno:

1. **¿Se ha instalado en los últimos treinta días alguna de las siete herramientas del
   `Anexo A` en un equipo donde no estaba autorizada?** No es una firma: es un inventario
   contra una lista blanca.
2. **¿Existe algún binario de sincronización de ficheros con nombre distinto del canónico?**
   Es la única anomalía de la cadena con valor discriminante propio.
3. **¿Hay conexiones salientes de copia segura sobre SSH desde estaciones de trabajo de
   usuario final?** Desde un servidor es normal; desde el portátil de un abogado, no.
4. **¿Ha habido volúmenes anómalos de carga a las cuentas de almacenamiento en nube de la
   propia organización?** El paso 5 usa el destino legítimo de la víctima.
5. **¿Se ha conectado algún dispositivo de almacenamiento masivo no inventariado?** Es la
   rama presencial, y es la única pregunta de esta lista que un control técnico responde
   limpiamente.
6. **¿Tiene la organización un procedimiento por el que el soporte informático se autentique
   ante el empleado, y lo conocen los empleados?** No es detección: es la medida que §E-4
   identifica como la única transferible, y su ausencia es la vulnerabilidad real.

---

## 14. Brechas y necesidades de información

### 14.1 Brechas (G-*)

| Id | Brecha | Efecto |
|---|---|---|
| **G-1** | **La ingesta lenta de un sitio que no mostraba fechas de ataque es indetectable** con los dos instrumentos de la cartera. Es el hueco que queda tras §X-2 | Las seis marcas de §O-2.4 con más del 70 % de fecha por omisión pueden ser ingestas y no se puede saber |
| **G-2** | **El número de víctimas de este actor no es computable.** 111 de 222 entradas sin dominio; intervalo 108–219 sin estrechar | `KJ-10`. Y la cota superior tampoco es techo, porque el FBI dice que no siempre publican |
| **G-3** | **No tenemos medida propia de la proporción de bufetes.** La prueba léxica da el 14 % y es ciega por construcción (§O-4); el 83 % sale de la clasificación del agregador y no es medición nuestra | La afirmación central de los dos avisos queda apoyada sólo en los avisos |
| **G-4** | **No sabemos si la cobertura del 26 % de enlaces es carencia del agregador o inconsistencia del actor** | `KJ-12`. Afecta a cualquier recuento derivado del sitio |
| **G-5** | **`SilentVault` es incomprobable**: sus quince entradas no traen ni un dominio, de modo que la prueba de catálogo no puede ejecutarse contra ella | §O-1. No es «no solapa»: es «no se puede saber» |
| **G-6** | **Cero infraestructura propia conocida.** No hay ni una dirección IP, ni un hash, ni un dominio de operación en ninguna de las dos fuentes oficiales | Ningún pivote técnico es posible. Es consecuencia del modelo del actor, no de nuestra colección |
| **G-7** | **La atribución «procedente de Conti» no está corroborada.** Viene del catálogo del agregador, grado `D4`, sin fuente citada; ninguno de los dos avisos oficiales la menciona | No se usa para nada en este informe y no se publica como afirmación |
| **G-8** | **No se ha verificado si el actor ha cambiado de táctica desde mayo de 2026.** El aviso vigente tiene seis meses y describe un cambio semestral | Es el motivo de la caducidad corta de §0 |

### 14.2 Necesidades de información (I-*)

| Id | Necesidad | Por qué |
|---|---|---|
| **I-1** | **Pasar LOS DOS instrumentos sobre los 56 informes de la cartera**, no sólo el de la tasa. Amplía la tarea `I-1` de `CTI-2026-068`, que ahora se sabe insuficiente | `KJ-1`. Ya hay dos hallazgos nuevos sin buscarlos: `L Group` y los dos racimos de `lockbit5` |
| **I-2** | **Revisar los dos racimos de `lockbit5` de diciembre de 2025** (73 % y 62 % de ataques viejos, cero por omisión, **no** en su fecha de alta). Es el actor de mayor proporción regional de la cartera | Si es extorsión retardada, la ventana de aviso a víctimas chilenas de aquel informe cambia |
| **I-3** | **Intentar la paginación propia del sitio de este actor**, que es el único de los 56 accesible sin Tor. Resolvería `G-2` y `G-4` a la vez | §O-5. Es la vía que `CTI-2026-067` dejó escrita como impracticable y aquí sí es practicable |
| **I-4** | **Construir y difundir el procedimiento de autenticación del soporte informático** de §E-4, en español, como producto defensivo propio | Es la única consecuencia chilena accionable de este expediente, y cubre también al imitador |
| **I-5** | **Vigilar la aparición de la técnica en español.** Un correo de suscripción falsa o una llamada de soporte suplantado en castellano es el indicador temprano del riesgo real para Chile | `KJ-7`. El riesgo no es este actor, es su idea |
| **I-6** | **Preguntar al agregador por su procedimiento de alta de marca**, o localizar su documentación | Confirmaría o refutaría `KJ-4` directamente, y afecta a 21 de 227 marcas del censo |
| **I-7** | **Reverificar las técnicas ATT&CK de todo informe de la cartera que cite un aviso de más de dos años** | `KJ-9`: el de 2023 arrastra una revocada, el de 2026 no. Es sistemático y comprobable |
| **I-9** | **Pasar la familia `G7.6` de la compuerta sobre todo informe de la cartera que copie una tabla ATT&CK ajena**, no sólo sobre los que la escriben de cero | `KJ-9`: tres de nueve filas de un aviso oficial de 2026 asignan táctica no canónica. La desviación se hereda al ingerir |
| **I-8** | **Medir si las seis marcas ciegas de §O-2.4 tienen alguna otra señal** —por ejemplo completitud de campos, como en §O-3— que permita decidirlas | Cerraría `G-1`, que es el hueco declarado del método |

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:note type="warn" -->

> **ADVERTENCIA, Y ES LA RAZÓN DE SER DE ESTE ANEXO.** De las ocho filas de herramienta de
> este anexo, **las ocho son software legítimo** y llevan tipo `artefacto` para que **no
> alcancen ninguna lista de bloqueo**. Lo exige la regla `R7` de la compuerta de esta cartera
> y, antes que ella, lo exige el propio aviso oficial: *«el uso de estas herramientas no debe
> atribuirse como malicioso sin evidencia analítica que respalde que se usan por indicación
> de, o bajo control de, los actores de SRG»*.
>
> **No hay ni una dirección IP ni un hash en este anexo, porque no existen en las fuentes.**
> `G-6`.

### A.1 Infraestructura del actor

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `business-data-leaks[.]com` | `domain` | 2026-05-26 | 2026-12-02 | **Bloqueo y vigilancia autorizados.** Es el sitio de filtración del actor, nombrado por el aviso oficial, y sigue recibiendo reclamaciones | `FLASH-20260526-01`; 58 de las 222 reclamaciones del censo apuntan a él, medición propia del 02-12-2026 |

### A.5 Las diez direcciones que sirven el sitio · ⚠ **NINGUNA ES BLOQUEABLE** *(añadido en la versión 1.1)*

> **Se publican como inventario y como pivote de caza, no como lista de bloqueo.** Tres de los
> diez objetos de registro dicen «residencial» en su propio nombre: son terceros damnificados.
> **El indicador bloqueable de este actor sigue siendo el dominio de `A.1`.**

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `181.46.198.86` · `190.31.157.41` | `artefacto` | 2026-12-09 | 2026-12-09 | ⚠ **NUNCA bloqueo.** Líneas residenciales argentinas; la primera en un rango llamado `Clientes Residenciales`. **Sólo inventario y notificación al operador** | Medición propia, `KJ-14` |
| `186.101.193.110` | `artefacto` | 2026-12-09 | 2026-12-09 | ⚠ **NUNCA bloqueo.** Rango `Clientes NETLIFE Quito gepon - zona 1`, fibra al hogar en Ecuador. **Sólo inventario y notificación** | Medición propia, `KJ-14` |
| `187.223.233.9` | `artefacto` | 2026-12-09 | 2026-12-09 | ⚠ **NUNCA bloqueo.** Espacio de consumo de `Uninet` en México. **Sólo inventario y notificación** | Medición propia, `KJ-14` |
| `190.141.201.76` | `artefacto` | 2026-12-09 | 2026-12-09 | ⚠ **NUNCA bloqueo.** `Cable Onda`, Panamá. **Sólo inventario** | Medición propia, `KJ-14` |
| `176.45.161.71` · `212.112.110.243` · `63.143.98.185` · `95.86.30.3` · `211.202.224.10` | `artefacto` | 2026-12-09 | 2026-12-09 | ⚠ **NUNCA bloqueo.** Las cinco de fuera de la región; la primera en un rango llamado `Riyadh-Residential-Fixed-Broadband`. **Sólo inventario** | Medición propia, `KJ-14` |
| **Resolución a diez direcciones con TTL de 110 s** | `pattern` | 2026-12-09 | 2026-12-09 | **El indicador de conducta, y el duradero**: respuesta múltiple con TTL corto sobre conjunto rotatorio. **Caza en registros de DNS recursivo**, que es donde se ve sin depender de ninguna dirección | Medición propia, `KJ-13` |
| **Una resolución única que falla NO es un sitio caído** | `pattern` | 2026-12-09 | — | **Control de colección obligatorio**: reintentar antes de declarar caído un sitio con TTL corto y respuesta múltiple. El catálogo lo declaró caído el mismo día en que servía su portada | Medición propia, `KJ-13` |

### A.2 Herramientas legítimas — NO BLOQUEABLES

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `Zoho Assist` | `artefacto` | 2025-05-23 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Inventariar y alertar sólo si aparece donde no está autorizada | En los dos avisos oficiales |
| `Syncro` | `artefacto` | 2025-05-23 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Igual que la anterior | En los dos avisos oficiales |
| `AnyDesk` | `artefacto` | 2025-05-23 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Igual que la anterior | En los dos avisos oficiales |
| `Splashtop` | `artefacto` | 2025-05-23 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Igual que la anterior | En los dos avisos oficiales |
| `Atera` | `artefacto` | 2025-05-23 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Igual que la anterior | En los dos avisos oficiales |
| `Quick Assist` | `artefacto` | 2026-05-26 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Componente del propio sistema operativo; bloquearla rompe soporte legítimo | Añadida en `FLASH-20260526-01` |
| `RustDesk` | `artefacto` | 2026-05-26 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Igual que las anteriores | Añadida en `FLASH-20260526-01` |
| `WinSCP` | `artefacto` | 2025-05-23 | 2026-05-26 | **PROHIBIDO BLOQUEAR.** Cliente de copia segura de uso general. El aviso de 2025 precisa que usan **la versión portable** cuando no hay privilegios | En los dos avisos oficiales |

### A.3 Señales de conducta

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| Binario de sincronización de ficheros **oculto o renombrado** respecto de su nombre canónico | `pattern` | 2025-05-23 | 2026-05-26 | **Investigación inmediata.** Es la única anomalía de la cadena con valor discriminante propio: un binario de sincronización renombrado no tiene uso legítimo | En los dos avisos oficiales |
| Llamada entrante no solicitada de quien afirma pertenecer al departamento informático de la propia organización | `pattern` | 2025-05-23 | 2026-05-26 | Verificación por canal aparte antes de conceder nada | En los dos avisos oficiales |
| Persona no identificada en la sede que solicita acceso a un equipo afirmando ser soporte informático | `pattern` | 2025-05-23 | 2026-05-26 | Verificación de credenciales según §E-4. **Es la rama presencial** | En los dos avisos oficiales |
| Conexión de dispositivo de almacenamiento masivo no inventariado, con copia masiva posterior | `pattern` | 2025-05-23 | 2026-05-26 | Investigación. Único control técnico limpio contra la rama presencial | `FLASH-20260526-01` |
| Correo de cobro de **cuota de suscripción pequeña** que pide llamar a un número para cancelar | `pattern` | 2025-05-23 | 2026-05-26 | Bloqueo del remitente y aviso al personal. Es el pretexto histórico y sigue listado | En los dos avisos oficiales |
| Carga anómala a almacenamiento en nube **de la propia organización** desde estación de usuario final | `pattern` | 2026-05-26 | 2026-05-26 | Investigación. El destino legítimo de la víctima es el destino de exfiltración | `FLASH-20260526-01` |
| Llamada o correo a **clientes** de la organización afirmando que sus datos fueron robados | `pattern` | 2025-05-23 | 2026-05-26 | Tratar como indicio de compromiso ya consumado, no como fraude a terceros | En los dos avisos oficiales |

### A.4 Lo que NO se publica, y por qué

<!-- cti:detalle -->

- **Ni una dirección IP ni un hash**, porque **no existen en ninguna de las dos fuentes
  oficiales**. Esto no es una carencia de este informe: es `G-6`, y es consecuencia del modelo
  del actor, que no desplegó implante propio del que extraer firmas.
- **Los 108 dominios de víctima del censo.** Son **víctimas**, no infraestructura del actor.
  Publicarlos como indicador sería un error de clase y además las expondría.
- **Las dos cifras de rescate** que circulan en la cobertura especializada. Esa cobertura las
  atribuye a un proveedor, **no al FBI**, y los dos documentos oficiales no dan ninguna cifra.
  No se reproducen.

## Anexo B — Las tres marcas con «silent», en bruto

| Marca | Entradas | Dominios distintos | Sin dominio | Primera | Última | Víctimas comunes con este actor |
|---|---|---|---|---|---|---|
| **`SilentRansomGroup`** | **222** | **108** | **111** | 2025-05-06 | 2026-12-02 | — |
| `silent` | 6 | 6 | 0 | 2025-04-23 | 2025-06-21 | **0** |
| `SilentVault` | 15 | **0** | **15** | 2026-11-19 | 2026-11-25 | **0** (incomprobable, `G-5`) |

## Anexo C — El bloque del 06-05-2025 frente al resto

| Magnitud | Bloque | Resto |
|---|---|---|
| Entradas | 72 | 150 |
| Ventana de escritura | 1.079 s | — |
| Tasa | 0,067 /s | — |
| Con fecha de ataque por omisión | **0 (0 %)** | 125 (**83 %**) |
| Con ataque declarado >90 d antes | **41 (57 %)** | pocas |
| Retardo mediano declarado | **112 d** | — |
| Fecha de ataque más antigua | **2022-06-07** | — |
| Fecha de ataque más reciente | 2025-04-15 | — |
| Con dominio | **68 (94 %)** | 43 (29 %) |
| Con país | **71 (99 %)** | 81 (54 %) |
| Presentes en el fichero anual del censo | **40 (56 %)** | — |

## Anexo D — Glosario de probabilidad y grados de fuente

| Término | Rango |
|---|---|
| Casi con certeza | ≥ 99 % |
| Muy probable | 80–95 % |
| Probable | 55–80 % |
| Posible | 40–60 % |
| Poco probable | 20–45 % |
| Casi imposible | ≤ 1 % |

Grados de fuente OTAN: credibilidad **A** (fiable) a **F** (no evaluable); información **1**
(confirmada) a **6** (no evaluable). `D4` se reserva para agregadores automáticos y páginas
de proveedor sin fuente primaria.

## Anexo E — Reproducibilidad

| Qué | Cómo |
|---|---|
| Histórico de las tres marcas | Punto final de histórico por grupo del agregador, una consulta por marca |
| Censo de calibración | Ficheros anuales de 2025 y 2026, 17.958 registros |
| Fechas de alta de las 227 marcas | Punto final de catálogo de grupos, campo de fecha de alta |
| Los dos estadísticos | §X-1, con el filtro previo obligatorio de medianoche sin microsegundos |
| Verificación ATT&CK | Utillaje propio contra v20.1, por estado de revocación, con control positivo |
| Los dos avisos oficiales | Extraídos del documento original en formato portátil, no de la cobertura |

## Anexo F — Dos documentos oficiales, un año de distancia

| | `20250523-001` | `FLASH-20260526-01` |
|---|---|---|
| Fecha | 23-05-2025 | 26-05-2026 |
| Tipo | Aviso a la industria, coordinado con la agencia de ciberseguridad | Alerta |
| Alias dados | Luna Moth, Chatty Spider, UNC3753 | **los mismos tres** |
| Actividad desde | 2022 | 2022 |
| Bufetes desde | primavera de 2023 | primavera de 2023 |
| Rama presencial | **sí, «abril de 2025»**, como vía principal | sí, **como rama de reserva** |
| Herramientas listadas | 5 | **7** |
| Mapa ATT&CK | **no** | **sí, 9 técnicas** |
| Sitio nombrado | no (sólo «sitio públicamente disponible») | **sí** |
| Declara inconsistencia de publicación | **sí** | no |
| Salvedad de no atribución | «potenciales, pero no definitivas» | **endurecida y explícita** |

## Anexo G — Control

### G.1 Compuertas

| Compuerta | Resultado |
|---|---|
| Consistencia de juicios y referencias | pendiente de ejecución |
| Higiene de indicadores (`R7`, `R8`) | pendiente de ejecución |
| Alineamiento ATT&CK (`G7`) | pendiente de ejecución |
| Enriquecimiento | pendiente de ejecución |

### G.2 Control de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| **1.1** | **2026-12-09** | **El sitio que el catálogo dio por caído está vivo, y quien lo sirve son líneas residenciales de la región.** `KJ-13`: el parte del día registró `business-data-leaks.com` como sitio caído y el dominio **responde HTTP 200 con el título `LEAKED DATA`**, estado registral `ok` y **diez direcciones `A` simultáneas con TTL de 110 segundos** que rotan sobre un conjunto estable; **es el séptimo modo en que un canal de telemetría de tercero no mide lo que parece, y el inverso exacto del de `CTI-2026-073`** —allí «disponible» con título de incautación, aquí «caído» sirviendo su portada—, con el control nuevo de **reintentar antes de declarar caído un sitio con TTL corto y respuesta múltiple**. `KJ-14` **corrige el encuadre regional del propio informe**: el cero de víctimas latinoamericanas sigue siendo estructural y no se toca, **pero cinco de las diez direcciones que sirven el sitio son líneas residenciales de AR, EC, MX y PA**, y **tres de los diez objetos de registro dicen «residencial» en su propio nombre** —`Telecentro S.A. - Clientes Residenciales`, `Clientes NETLIFE Quito gepon - zona 1` y `Riyadh-Residential-Fixed-Broadband`—; **las tres latinoamericanas comprobadas sirven el sitio**, con la cabecera `Host` devuelven HTTP 200 y los mismos 3.222 octetos, de modo que son retransmisión y no sólo respuesta de DNS, y el expediente entra en **el eje del trayecto** de la cartera. `KJ-15`: **las diez NO son bloqueables y el dominio sí** —bloquearlas no corta al adversario, porque el conjunto rota cada 110 segundos, y sí corta a hogares de cuatro países—, de modo que van a `A.5` con prohibición expresa y **ninguna entra en `ioc_ipv4.txt`**. Se añaden §O-5.1 con sus dos apartados, `A.5` y **dos filas a la matriz ATT&CK, `T1568.001` y `T1090.002`, las dos verificadas vigentes en v20.1**. El disparador **`I-3` queda parcialmente ejecutado**: el sitio es accesible con petición ordinaria, de modo que la paginación propia es practicable, y ahora se sabe que exige reintento; `G-2` y `G-4` siguen abiertas. **Caducidad NO extendida**, sigue en 2027-02-01: se corrige un encuadre y se añade infraestructura, **y no se revalida ningún juicio de capacidad** |
| **1.0** | **2026-12-02** | Primera emisión. Doce juicios. Segundo instrumento de detección de relleno del censo, con calibración sobre 238 racimos y control positivo recuperado de `CTI-2026-064`. Autocorrección del alcance del instrumento de `CTI-2026-068`, publicado el mismo día. Medida de que 21 de 227 marcas tienen su mayor día de publicación en su fecha de alta. Desambiguación de las tres marcas con «silent». Lectura estructural del cero latinoamericano a partir del vector. Contraste de higiene entre dos avisos del mismo emisor oficial. Tercer modo de desviación de un mapa ATT&CK: la asignación de táctica no canónica, en tres de las nueve filas del aviso |

## Anexo H — Relación con el resto de la cartera

| Informe | Relación |
|---|---|
| **`CTI-2026-068`** | **Lo corrige en alcance.** Su instrumento de tasa no detecta este caso (`KJ-1`); §X-2 establece que los dos son complementarios. **Y le da la vuelta en higiene**: aquel aviso oficial publicaba 107 direcciones sin salvedad, éste publica cero y una salvedad explícita (`KJ-8`, §X-3) |
| **`CTI-2026-064`** | **Es el control positivo de este informe.** Su cronología ya registraba a mano el caso que el instrumento nuevo recupera solo (`KJ-3`) |
| `CTI-2026-067` | Su instrumento contador no alcanza aquí, pero la vía alternativa que dejó escrita —paginación propia— **sí es practicable en este caso**, por ser el único actor con sitio fuera de Tor (`I-3`) |
| `CTI-2026-066` | De él viene el límite que §O-1 declara: cero solape refuta sucesión de catálogo, no identidad de operador |
| `CTI-2026-055` | Aporta la prueba de catálogo aplicada a las tres marcas homónimas |
| `CTI-2026-046` | Aporta la medida del 66,3 % de fecha de ataque por omisión, que es la base del discriminante `p_omision` de §X-1 |
| `CTI-2026-065` | Su censo de exposición **no se aplica**, y por una razón distinta de la de `CTI-2026-068`: aquí no hay producto que contar (§3.2) |
| `CTI-2026-045` | Precedente de la decisión de §3.4: corregir en informe aparte en vez de reescribir en silencio |
| Informes de `lockbit5` | `I-2`: dos de sus racimos activan el instrumento sin estar en su fecha de alta, lo que apunta a extorsión retardada en el actor de mayor proporción regional de la cartera |

---

*Fin de `CTI-2026-069` v1.0. `TLP:CLEAR` · `PAP:WHITE`. Doce juicios, de los cuales **uno
corrige un informe de esta misma cartera publicado hoy** y **uno queda validado por un
hallazgo que esta cartera había establecido a mano hace una semana**. Cero indicadores
bloqueables publicados, porque no existen. Y un veredicto chileno que por una vez tiene causa
y no sólo cifra: este actor no llega a Chile porque su vector no viaja — pero su idea sí.*
