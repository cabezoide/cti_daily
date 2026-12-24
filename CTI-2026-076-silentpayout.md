---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-076"
version: "1.0"
tipo: "Perfil de operación sin atribuir"
foco_regional: "Chile como centro · Argentina, Honduras, Perú, México, Colombia, Brasil y Uruguay con grados de evidencia muy distintos"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "Operador de Silent Payout · Operation Silent Payout"
fecha: "2026-12-23"
caduca: "2027-03-23"
distribucion: "Se apoya en UNA fuente primaria, el análisis de Hunt.io del 03-12-2026 sobre tres directorios que el propio operador dejó abiertos, leído en original. No hay confirmación pública de ninguna organización afectada ni de la autoridad chilena. No se nombra a ninguna empresa afectada, aunque la fuente nombre a varias, ni se reproduce ningún dato personal, credencial o código. El estado de la infraestructura es medición propia del 23-12-2026."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-076
## Silent Payout ordenó 249 millones de pesos chilenos en menos de una hora con el certificado de pago de otra empresa
### Un mismo operador leyó códigos de un solo uso desde tres pasarelas SMS, suplantó a Correos de Chile y preparó una herramienta para tomar cuentas de ClaveÚnica

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-076` |
| Versión | **1.0 — 2026-12-23** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación sin atribuir |
| Actor | Operador sin identificar. «Silent Payout» es el nombre que Hunt.io da a la operación, no una marca que él use |
| Lo que la distingue | **No atacó a los bancos: atacó lo que los bancos y sus clientes dan por bueno.** El mensajero que entrega el código, el certificado que identifica al pagador y la consola que recupera la identidad digital |
| Foco regional | **Chile es el centro.** Hay acceso demostrado en Argentina y una orden internacional aceptada desde Honduras; en el resto de países, intentos o preparación |
| Horizonte | Actividad documentada entre mayo y septiembre de 2026. **No consta detención ni cese** |
| Caducidad | **2027-03-23 (90 días)**, o antes si se cumple cualquier disparador de §14 |
| Origen de los datos | Análisis de Hunt.io leído en original; búsqueda de confirmaciones públicas; medición propia de DNS y encaminamiento del 23-12-2026 |
| Relación con otros informes | `CTI-2026-078`: otro actor que también roba la identidad del pagador en lugar de su dinero, en Brasil. **Sin relación demostrada entre ambos** (§O-5) |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **El operador consiguió que un proveedor chileno de mensajería de pagos aceptara 49 órdenes por 249 millones de pesos, unos 265.000 dólares, a nombre de una empresa a la que había robado el certificado.** Las órdenes salieron en menos de una hora, desde el 24-07-2026, hacia 44 empresas. Valoramos **muy probable** *(80–95 %)* que ocurriera como se describe, porque cada orden aceptada lleva un identificador de transacción del proveedor. **Confianza: moderada**, por ser fuente única. *Base:* §O-2, registro del propio operador analizado por Hunt.io. *Consecuencia:* la aceptación prueba que la orden entró en el sistema de pagos, **no que el dinero se liquidara ni que no se recuperase**.

**KJ-2.** **El certificado de cliente identificó a la empresa, y nada más comprobó si era ella quien pagaba.** Con el certificado y su clave privada, el proveedor vio a un cliente legítimo. No hizo falta vulnerar al banco ni engañar a una persona. Valoramos **muy probable** *(80–95 %)* que cualquier empresa que ordene pagos por interfaz con el certificado guardado en un servidor de aplicación tenga el mismo riesgo. **Confianza: alta** para el mecanismo, que es una propiedad del diseño. *Base:* §T-1, cadena quinta. *Consecuencia:* el control que falta es una segunda aprobación fuera del sistema que emite la orden, con límites por importe, frecuencia y beneficiario nuevo.

**KJ-3.** **Tres pasarelas SMS que usan bancos, administradoras de pensiones y comercios chilenos entregaron al operador el texto íntegro de los códigos de un solo uso.** En la primera fabricó una sesión de administrador válida hasta 2030 con una clave de firma escrita en el código; en la segunda dejó un acceso remoto; en la tercera usó credenciales robadas. Valoramos **muy probable** *(80–95 %)* que el código por SMS deba tratarse como legible por terceros mientras no se acredite lo contrario. **Confianza: moderada.** *Base:* §T-1, cadenas primera y segunda. *Consecuencia:* el problema no lo resuelve el banco endureciendo su aplicación: está en un proveedor que quizá no figura en su lista de críticos.

**KJ-4.** **El operador construyó y desplegó una herramienta para cambiar el correo de recuperación de una cuenta de ClaveÚnica, y no se sabe si la usó.** Funcionaba desde un bot de Telegram, con credenciales robadas de personal con acceso a una consola del Registro Civil, y se conectaba a través de un servidor ajeno comprometido para ocultar su origen. Valoramos **posible** *(40–60 %)* que se usara contra personas reales. **Confianza: baja**, porque no hay registro de ejecuciones. *Base:* §O-3. *Consecuencia:* quien controla ese correo puede pedir el restablecimiento de la clave que abre impuestos, salud y pensiones. **La capacidad está documentada; el daño, no.**

**KJ-5.** **El phishing de Correos de Chile recogió al menos 983 tarjetas y 79 códigos, y su dominio seguía activo en el DNS el 23-12-2026.** El panel guardaba 23.259 registros de sesiones, que son visitas y no víctimas. Valoramos **probable** *(55–80 %)* que el dominio pueda volver a servir la página, porque conserva la resolución veinte días después de publicarse el caso. **Confianza: moderada.** *Base:* §O-3 para las cifras; §X-2, medición propia, para el estado. *Consecuencia:* es el único indicador de este caso con valor preventivo hoy: hay que bloquearlo y pedir su retirada.

**KJ-6.** **La mayor parte de lo que se le atribuye fuera de Chile son intentos, no robos.** Sólo dos resultados pasan de ahí: la ejecución de órdenes dentro del entorno de un banco argentino, con una transferencia de prueba de mil pesos argentinos cuyo resultado se desconoce, y una orden internacional en dólares aceptada por la pasarela de un banco hondureño. En el procesador de pagos regional hubo acceso, pero **212 intentos de aprobar pagos y ninguno aprobado**. Valoramos **muy probable** *(80–95 %)* que la cifra de «nueve países» describa alcance y no daño. **Confianza: alta** para la distinción, que la propia fuente hace. *Base:* §O-4. *Consecuencia:* citar nueve países como nueve países robados es un error que ya circula.

**KJ-7.** **Nada de esto exigió una vulnerabilidad desconocida.** Claves escritas en el código, contraseñas reutilizadas, un certificado al alcance de una aplicación web, fallos públicos desde 2021 y una marca de «entorno de pruebas» que saltaba un control en producción. Valoramos **muy probable** *(80–95 %)* que otro grupo pueda repetirlo sin capacidad especial. **Confianza: alta.** *Base:* §T-1 y §X-1. *Consecuencia:* la prevención es barata y conocida; lo que falta es exigirla a los proveedores.

**KJ-8.** **No se sabe quién es, y las pistas disponibles sólo apuntan a que trabaja en español.** Hay cadenas en español en sus programas y un conocimiento detallado de los medios de pago chilenos. Valoramos **probable** *(55–80 %)* que sea un operador hispanohablante con experiencia previa en el mercado chileno, y **no evaluada** su nacionalidad. **Confianza: baja.** *Base:* §O-5. *Consecuencia:* no hay base para vincularlo con ningún grupo conocido, y hacerlo desviaría la investigación.

> **Qué cambiaría estos juicios.** Cuatro hechos: **(1)** que la empresa pagadora, el proveedor o un banco confirmen cuánto se liquidó y cuánto se recuperó, lo que movería `KJ-1`; **(2)** que el Registro Civil o la autoridad de ciberseguridad informen de cambios no autorizados en ClaveÚnica, lo que convertiría `KJ-4` en daño; **(3)** que una segunda fuente analice los mismos directorios, porque hoy todo depende de una; **(4)** que aparezca infraestructura nueva con las mismas herramientas.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

En julio de 2026 alguien ordenó 49 pagos por **249 millones de pesos** en nombre de una empresa chilena de logística y comercio electrónico. No entró en su banco. Entró en su aplicación web, encontró el certificado con el que la empresa se identifica ante su proveedor de pagos, y lo usó. El proveedor vio a su cliente de siempre y aceptó las órdenes, varias en el mismo segundo. **Terminó en menos de una hora.**

Se conoce porque el operador cometió un error elemental: dejó tres carpetas de trabajo abiertas en internet. La empresa Hunt.io recuperó de ellas más de 2.200 ficheros entre mayo y septiembre, avisó a los equipos nacionales de respuesta de los países implicados y publicó el caso el 3 de diciembre.

El robo es la parte más vistosa. **La más importante para una organización chilena es otra.** El mismo operador había tomado tres pasarelas de mensajería que entregan códigos de un solo uso por cuenta de bancos, administradoras de pensiones y comercios. Leía los códigos sin tocar el teléfono de nadie. Y tenía lista una orden para cambiar el correo de recuperación de cualquier cuenta de ClaveÚnica a partir de un RUT; no se sabe si llegó a usarla.

Las tres cosas comparten un rasgo. El banco, la persona y el Estado confiaban en un intermediario —un mensajero, un certificado, una consola interna— que nadie vigilaba como si fuera crítico. **Silent Payout robó la confianza, no la contraseña.**

Conviene no exagerar el alcance. La operación tocó nueve países, pero en casi todos hay intentos fallidos o herramientas sin resultado. Contra el procesador de pagos regional hizo 212 intentos de aprobar pagos y no consiguió ninguno. Tampoco se sabe si los 249 millones se liquidaron por completo o si una parte se recuperó.

Ninguna de las organizaciones afectadas ha confirmado públicamente los hechos, y al 23 de diciembre no se ha encontrado un pronunciamiento oficial chileno. Todo descansa en una sola fuente, competente y transparente sobre sus límites.

<!-- cti:cards -->

| Decisión que se pide | Por qué | Plazo |
|---|---|---|
| **Exigir una segunda aprobación fuera de línea para todo pago por interfaz** a beneficiario nuevo o por encima de un umbral | Es lo único que habría detenido los 49 pagos (`KJ-2`) | `30 días` |
| **Dejar de aprobar pagos y recuperar cuentas con código por SMS** | Tres pasarelas chilenas lo entregaban en claro (`KJ-3`) | `90 días` |
| **Incluir a la pasarela SMS y al proveedor de pagos entre los terceros críticos** | Hoy suelen quedar fuera (`KJ-3`, `KJ-7`) | `45 días` |

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde

1. ¿Qué robó realmente esta operación y qué sólo intentó? §O-2 y §O-4.
2. ¿Qué debe cambiar una organización chilena que paga, cobra o envía códigos? §E-3.
3. ¿Cómo se detecta en registros propios? §X-3.

### 3.2 Qué no responde

- **No identifica al operador** (`G-2`).
- **No acredita la liquidación** de los pagos ni su recuperación (`G-1`).
- **No nombra a las organizaciones afectadas.** La fuente oculta a la mayoría y nombra a algunas plataformas; aquí se omiten todas, porque ninguna ha confirmado nada y el nombre no cambia ninguna medida. Las excepciones son Correos de Chile, que es la marca suplantada, y los servicios públicos ClaveÚnica y Registro Civil, sin los cuales `KJ-4` no sería accionable.

### 3.3 Fuentes y sus límites

Hay **una** fuente primaria. Una decena de medios ha publicado el caso, pero todos citan a Hunt.io: **son una sola fuente repetida**. Su base es sólida, porque trabaja con ficheros y registros del propio operador, y distingue en cada hallazgo entre lo confirmado, lo intentado y lo preparado. Tiene tres límites que conviene recordar:

- **Ve lo que el atacante anotó**, no lo que ocurrió en las víctimas.
- **Oculta nombres**, de modo que nadie externo puede contrastar cada caso.
- **Vende la plataforma** con la que hizo el hallazgo.

Se buscaron expresamente desmentidos, confirmaciones y pronunciamientos oficiales el 23-12-2026. No se encontró ninguno. **La ausencia no confirma ni desmiente nada**: las organizaciones avisadas pueden estar gestionándolo sin publicidad.

### 3.4 Dos discrepancias dentro de la propia fuente

| Punto | Qué dice | Cómo se trata aquí |
|---|---|---|
| Número de países | «Nueve países» en el resumen; «doce hallazgos en ocho países» en la tabla de detalle | Se cita «nueve» sólo como alcance declarado. La tabla de §O-4 enumera lo que se puede distinguir |
| Orden internacional desde Honduras | La interpreta como «aceptada para su proceso». El código que aparece, `ACSC`, significa en la norma ISO 20022 que **el cargo en la cuenta del ordenante se completó** | Podría ser un resultado más grave de lo que la fuente afirma. No se eleva el juicio, porque el código procede de una nota del operador y no de un registro del banco (`G-5`) |

### 3.5 Veredicto

<!-- cti:table highlight="ALTA" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile** | **ALTA** | Pagos, códigos, identidad digital y una marca nacional suplantada en la misma operación |
| **Robo de 249 millones de pesos** | **ÓRDENES ACEPTADAS; liquidación sin confirmar** | `KJ-1` |
| **Lectura de códigos SMS** | **SOSTENIDO por la fuente**, con salida real en el historial del operador | `KJ-3` |
| **Toma de cuentas de ClaveÚnica** | **CAPACIDAD, no hecho** | `KJ-4` |
| **«Robó en nueve países»** | **NO SOSTENIDO** | `KJ-6` |
| **Autoría** | **DESCONOCIDA** | `KJ-8` |
| **Confirmación independiente** | **NINGUNA** | §3.3 |
| **Actividad actual** | **SIN DATOS desde septiembre**; el dominio de phishing sigue en el DNS | `KJ-5` |

---

# NIVEL ESTRATÉGICO

## E-1. Qué cambia para una organización chilena

El fraude de pagos en la región se ha entendido durante años como un problema del cliente: alguien instala un troyano o entrega su clave. **Aquí el cliente no hizo nada.** El fallo estuvo en tres intermediarios, y en los tres casos la organización perjudicada había delegado una decisión de confianza sin controlarla.

<!-- cti:cards -->

| Confianza delegada | Cómo se rompió | Quién la tenía por crítica |
|---|---|---|
| **«El código llegó al teléfono del cliente»** | El texto se leía en el panel de la pasarela que lo enviaba | `Casi nadie` |
| **«La orden viene con el certificado de la empresa»** | El certificado y su clave estaban al alcance de la aplicación web | `El proveedor de pagos, no la empresa` |
| **«El cambio se hizo desde la consola interna»** | Credenciales de personal y un servidor intermedio que ocultaba el origen | `El organismo, desde dentro` |

**La consecuencia es contractual antes que técnica.** Una organización puede tener su propia casa en orden y perder igualmente, porque el punto débil está en un proveedor al que nunca pidió pruebas de cómo guarda sus claves.

## E-2. Exposición por tipo de organización

<!-- cti:table highlight="Directa" -->

| Si su organización… | Exposición | Qué comprobar primero |
|---|---|---|
| Ordena pagos por interfaz con certificado propio | **Directa** | Dónde está la clave privada y quién puede leerla |
| Envía códigos por una pasarela SMS | **Directa** | Si el proveedor guarda el texto de los mensajes y quién lo ve |
| Presta servicios de mensajería o de pagos | **Directa** | Claves de firma en el código; marcas de «pruebas» aceptadas en producción |
| Acepta ClaveÚnica como prueba de identidad | Indirecta | Si un cambio reciente del correo de recuperación genera alguna alerta |
| Recibe un pago inesperado de una empresa desconocida | Indirecta | **Pudo ser una de las 44 cuentas destinatarias.** Avisar al banco antes de devolver nada |

Las 44 empresas que recibieron dinero son pequeñas y medianas, de construcción, comercio, logística y servicios. **No se sabe si eran cómplices, cuentas prestadas o terceros que ignoraban el origen**, y no debe presumirse ninguna de las tres cosas.

## E-3. Decisiones

| # | Decisión | A quién | Coste | Qué habría evitado |
|---|---|---|---|---|
| **1** | **Segunda aprobación por un canal que el sistema emisor no controle**, para beneficiario nuevo, importe alto o ráfaga | Tesorería · Pagos | Medio | Los 49 pagos |
| **2** | **Límites en el proveedor de pagos**: número de órdenes por minuto, importe diario y lista de beneficiarios | Tesorería, con el proveedor | Bajo | 47 de las 49 órdenes eran idénticas, de cinco millones |
| **3** | **Sacar la clave privada del servidor de aplicación** y guardarla en un módulo o servicio que firme sin entregarla | Seguridad · Desarrollo | Medio | El robo del certificado. **No basta por sí sola**: véase `CTI-2026-078` |
| **4** | **Sustituir el SMS** por aplicación autenticadora o llave física en aprobación de pagos y recuperación de cuentas | Identidad | Medio | La cadena de lectura de códigos |
| **5** | **Pedir a la pasarela SMS tres pruebas**: que enmascara el código al guardarlo, que sus claves de firma son únicas y rotan, y que registra quién consulta mensajes | Compras · Riesgo de terceros | Bajo | Las tres pasarelas |
| **6** | **Avisar al personal del correo de recuperación de ClaveÚnica**: revisarlo hoy y no aprobar cambios no solicitados | Comunicaciones · Personas | Muy bajo | Reduce el daño de `KJ-4` |

**Si sólo se puede hacer una este mes, la segunda.** No requiere cambiar ningún sistema propio.

---

# NIVEL OPERACIONAL

## O-1. Cronología

<!-- cti:timeline -->

| Fecha | Hecho | Fuente |
|---|---|---|
| 2026-05-29 | Hunt.io detecta la primera carpeta abierta: herramientas contra pasarelas SMS y de pago | Hunt.io |
| 2026-07-24 | **Empiezan a aceptarse las órdenes de pago** tras varios intentos rechazados por errores de formato | Registro del operador |
| 2026-07-30 | Segunda carpeta: 1.201 ficheros, con los bots de pago y el phishing | Hunt.io |
| 2026-09-05 | Tercera carpeta: 979 ficheros, con la intrusión en el procesador de pagos | Hunt.io |
| 2026-12-03 | Publicación del caso, tras avisar a los equipos nacionales de respuesta | Hunt.io · prensa |
| 2026-12-23 | **El dominio de phishing sigue resolviendo.** Sin confirmaciones públicas de afectados | Medición propia · búsqueda propia |

## O-2. El robo, orden por orden

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `54` | Intentos de pago registrados | Los primeros fallaron por errores del operador: cabeceras, tipo de cuenta, un RUT mal formado |
| `49` | Órdenes aceptadas con identificador de transacción | Dos de 7 millones y 47 de 5 millones de pesos |
| `249` | Millones de pesos ordenados | Unos 265.000 dólares. **La suma cuadra con el detalle**: 14 más 235 |
| `44` | Empresas destinatarias | Cinco recibieron más de una orden, como máximo |

**Los intentos fallidos son la oportunidad perdida.** El operador aprendió a formar la orden equivocándose contra el sistema real. Varios rechazos por errores de formato, a nombre de un cliente que ya operaba con el servicio, son una señal que casi nadie vigila y que llegó **antes** del robo.

## O-3. Las otras tres líneas de negocio

**Códigos de un solo uso.** Un único programa reunía las tres pasarelas y permitía elegir cuál leer. El historial del operador conserva salidas con códigos reales de instituciones financieras chilenas. La primera pasarela daba acceso a diez combinaciones de empresa y área; la tercera, a 19 organizaciones, entre ellas administradoras de pensiones, una sanitaria y una fundación. Aparte, una cuenta robada en un agregador internacional servía para buscar códigos de 42 marcas globales.

**Phishing de Correos de Chile.** La página pedía tarjeta y códigos con el pretexto de una entrega. Cada dato llegaba al operador por Telegram en el momento. **983 tarjetas y 79 códigos** es lo que consta como reenviado.

**Identidad digital.** El bot aceptaba órdenes de sólo dos usuarios. Permitía consultar fotografías de cédula y datos de inscripción a partir del RUT, y cambiar el correo de recuperación de ClaveÚnica. Un comentario del propio operador explica que pasaba por un servidor ajeno para que el Registro Civil viera esa dirección y no la suya.

**Otros datos expuestos en las carpetas:** 1.027 cuentas de un proveedor de pagos, con las semillas de su segundo factor, y 11.102 fichas de clientes de una plataforma de punto de venta. **Quien haya usado ese proveedor de pagos debe regenerar el segundo factor**, no sólo cambiar la contraseña: con la semilla, el código se calcula.

## O-4. Qué pasó realmente en cada país

<!-- cti:table highlight="aceptadas|demostrado" -->

| País | Lo que consta | Lo que no consta |
|---|---|---|
| **Chile** | 49 órdenes **aceptadas**; lectura de códigos; phishing con tarjetas; un control de direcciones que se saltaba marcando la orden como «de pruebas» | Liquidación; uso de la herramienta de ClaveÚnica |
| **Argentina** | Acceso **demostrado** al entorno de un banco y consulta de la red interbancaria | Resultado de una transferencia de prueba de mil pesos argentinos |
| **Honduras** | Orden internacional en dólares **aceptada** según las notas del operador; una transferencia local rechazada | Importe y destino |
| **México** | Bot de retiros operativo | Ningún retiro confirmado |
| **Colombia · Perú** | Intento de transferencia de 31.000 pesos colombianos; bots contra carteras y bancos | Ningún resultado |
| **Brasil** | Capacidad de falsificar avisos de pago | Ninguna víctima concreta |
| **Uruguay** | Reconocimiento | Ningún avance |
| **Grecia** | Uso de credenciales robadas de un comercio como puente hacia el procesador | Acceso efectivo |

**El procesador de pagos regional merece nota aparte**, porque es donde el operador llegó más hondo sin cobrar. Suplantó administradores en el entorno de certificación, capturó un testigo de supervisor y dejó un bot listo para disparar pagos en cuanto apareciera uno con permiso suficiente. De **212 respuestas a sus intentos de aprobación, 194 fueron error 400, nueve 401, una 403 y ocho fallos**. Capturó 78 códigos de un solo uso y no pudo emplear ninguno, porque la aprobación exigía además un supervisor. **Es la demostración de que una segunda autorización funciona.**

## O-5. Hipótesis de autoría

| Hipótesis | A favor | En contra | Estado |
|---|---|---|---|
| **H1 — Un solo operador o equipo pequeño** | Mismo proxy, misma credencial falsificada en dos servidores y el mismo estilo de bots | La fuente lo infiere; no hay identidad | `Probable · 55–80 %` |
| **H2 — Varios actores que comparten servidor** | Variedad de objetivos y países | La reutilización de credenciales entre líneas | `Poco probable · 20–45 %` |
| **H3 — Vinculado a los grupos brasileños de fraude de pagos** | Ambos roban la identidad del pagador | Idioma, herramientas e infraestructura distintos; **ningún indicador en común** con `CTI-2026-078`, comprobado | `Remoto · 5–15 %` |
| **H4 — Participación de alguien con acceso interno en Chile** | Credenciales de personal y conocimiento fino de los medios de pago | Las mismas credenciales se obtienen por robo, y la fuente no lo plantea | `Sin evidencia suficiente` |

**Pre-mortem.** Si este análisis se equivoca, será probablemente porque: **(1)** los pagos se bloquearon o devolvieron y el daño real fue mucho menor; **(2)** la fuente única leyó como hecho una nota del operador que era un deseo; o **(3)** ClaveÚnica ya tenía un control que impedía el cambio y la herramienta nunca funcionó.

---

# NIVEL TÁCTICO

## T-1. Las cinco cadenas

<!-- cti:stages title="Del secreto escrito en el código al pago aceptado" dwell="next" -->

| Etapa | Qué hizo | Dónde se corta |
|---|---|---|
| **1 · Pasarela SMS** | Contraseña robada, clave de firma recuperada y sesión de administrador fabricada para todos los clientes | Clave única por entorno; permisos comprobados en base de datos y no en la sesión |
| **2 · Códigos y phishing** | Tres pasarelas en un programa; página falsa de Correos de Chile | Enmascarar el código al guardarlo |
| **3 · Procesador de pagos** | Fallos de 2021, orquestador de datos expuesto y credenciales de base de datos | Aislar servicios internos y el servicio de metadatos de la nube |
| **4 · Log4Shell** | Un sistema sin identificar respondió tres veces a su servidor. **No obtuvo control de ninguno** | Bloquear salidas no autorizadas desde servidores |
| **5 · Pago** | Clave de sesión de la aplicación, sesión de empleado, certificado y clave privada, orden de pago | **Segunda aprobación y límites** |

## T-2. Mapa MITRE ATT&CK

La fuente publica su propia tabla. Se han corregido tres filas: asignaba la lectura de códigos a una técnica de interceptación de funciones del sistema, el uso de un contenedor ajeno a la de desplegar uno nuevo, y el control saltado en producción a un cortafuegos de nube.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Reconocimiento | T1595 | Active Scanning | Sondeo de servicios internos, orquestadores y extensiones de base de datos |
| Desarrollo de recursos | T1587.001 | Develop Capabilities: Malware | 39 variantes de bots de pago controlados por Telegram |
| Desarrollo de recursos | T1583.001 | Acquire Infrastructure: Domains | Dominio que imita a Correos de Chile |
| Acceso inicial | T1190 | Exploit Public-Facing Application | Fallos públicos de 2021 en servicios expuestos e inclusión de ficheros en un generador de PDF |
| Acceso inicial | T1078 | Valid Accounts | Credenciales de personal de pasarelas, bancos y Registro Civil |
| Ejecución | T1609 | Container Administration Command | Órdenes dentro de un contenedor de un banco argentino con una configuración robada |
| Persistencia | T1505.003 | Server Software Component: Web Shell | Acceso remoto en la segunda pasarela y servidor intermedio hacia la consola del Registro Civil |
| Acceso a credenciales | T1552.001 | Unsecured Credentials: Credentials In Files | Claves de firma y secretos de aplicación en código y configuración |
| Acceso a credenciales | T1552.004 | Unsecured Credentials: Private Keys | **Certificado de cliente y clave privada de la empresa pagadora** |
| Acceso a credenciales | T1606.001 | Forge Web Credentials: Web Cookies | Sesiones de administrador y de empleado fabricadas con la clave de firma |
| Acceso a credenciales | T1111 | Multi-Factor Authentication Interception | Lectura de códigos de un solo uso en tres pasarelas |
| Acceso a credenciales | T1552.005 | Unsecured Credentials: Cloud Instance Metadata API | Intentos de obtener credenciales temporales de la nube |
| Mando y control | T1090.002 | Proxy: External Proxy | Servicio comercial de proxy rotatorio en las tres carpetas |
| Exfiltración | T1567 | Exfiltration Over Web Service | Tarjetas, códigos y confirmaciones reenviados a Telegram |
| Impacto | T1657 | Financial Theft | 49 órdenes aceptadas por 249 millones de pesos |

---

# NIVEL TÉCNICO

## X-1. Los fallos que lo hicieron posible

| Fallo | Dónde | Corrección |
|---|---|---|
| Clave de firma con un valor de prueba, escrita en el código | Primera pasarela SMS | Generar una por entorno; rotarla si ha estado en un repositorio |
| Permiso de administrador aceptado porque lo dice la sesión | Primera pasarela SMS | Comprobar el permiso en el servidor en cada petición |
| Enmascaramiento sólo en pantalla | Primera pasarela SMS | Guardar el mensaje ya enmascarado |
| Servidor de origen accesible sin pasar por la protección web | Primera pasarela SMS | Aceptar sólo tráfico de la capa de protección |
| Certificado de pago legible por la aplicación | Empresa pagadora | Módulo de firma, o servicio separado con identidad propia |
| Marca `sandbox` aceptada en producción | Plataforma de pagos | Entornos con credenciales distintas; rechazar la marca en producción |
| Semillas del segundo factor junto a las contraseñas | Proveedor de pagos | Cifrarlas con una clave ajena a la base de datos |

## X-2. Estado de la infraestructura el 23-12-2026

Medición propia, por consulta de DNS y de encaminamiento. **No se visitó ninguna página del operador ni se descargó nada.**

| Objeto | Estado | Lectura |
|---|---|---|
| Dominio de phishing | **Resuelve**, a través de Cloudflare | Puede reactivarse; es bloqueable y denunciable |
| Servidor de origen del phishing | Prefijo anunciado por el AS 142036 | Alojamiento alquilado |
| Servidor de herramientas | Prefijo anunciado por el AS 39287 | Ídem. **Que se anuncie el prefijo no dice que siga siendo suyo** |
| Servidor de bots y de la intrusión | Prefijo anunciado por el AS 197959 | Ídem |

Las direcciones que devuelve el dominio son de borde de Cloudflare, compartidas con miles de sitios. **No se incluyen como indicador.**

## X-3. Lógica de detección

<!-- cti:detections -->

**D-1 · CRÍTICO — Ráfaga de órdenes de pago**

```
eventos = ordenes_pago WHERE estado == "aceptada" AND canal == "interfaz"
ALERTA SI count(eventos, por ordenante, 10 min) > 3 x su máximo histórico
       O count_distinct(beneficiario NUEVO, 1 h) >= 3
```

→ Retener las siguientes hasta confirmación telefónica. Con la secuencia documentada habría saltado en los primeros segundos.

**D-2 · ALTO — Un cliente estable empieza a equivocarse**

```
ordenes_pago WHERE estado == "rechazada" AND motivo IN (esquema, cabecera, tipo_cuenta, identificador)
ALERTA SI count(1 h) >= 3 AND el ordenante no tuvo rechazos de esa clase en 30 días
```

→ Es la única señal **anterior** al robo. Requiere que el proveedor la comparta.

**D-3 · ALTO — Uso del certificado desde un origen nuevo**

```
autenticacion_mtls WHERE huella_certificado == <propia>
AND origen NOT IN (<direcciones de salida propias>)
```

→ Pedir al proveedor que rechace, no sólo que avise.

**D-4 · MEDIO — Sesión de duración imposible**

```
sesion WHERE (expiracion - emision) > 24 h OR rol_admin == true AND origen NOT IN (<administración>)
```

→ La credencial falsificada caducaba en 2030.

**D-5 · MEDIO — Lectura masiva de mensajes en la pasarela**

```
consulta_mensajes GROUP BY usuario, 1 h HAVING count_distinct(cliente) > 1
```

→ Un usuario que consulta mensajes de varios clientes es soporte o es un intruso. Se comprueba con una llamada.

> ⬛ **Son plantillas, no reglas probadas.** Los nombres de campo deben traducirse a cada sistema y calibrarse con 30 días de datos propios.

---

## 14. Brechas de inteligencia y requisitos de colección

| Id | Brecha | Efecto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | No se sabe cuánto se liquidó ni cuánto se recuperó | `KJ-1` queda en «órdenes aceptadas» | Confirmación de la empresa, el proveedor o el regulador | **Crítica** |
| **G-2** | Operador sin identificar | `KJ-8` | Segunda fuente, o investigación penal | Alta |
| **G-3** | No se sabe si la herramienta de ClaveÚnica se usó | `KJ-4` | Revisión de cambios de correo por el organismo responsable | **Crítica** |
| **G-4** | Fuente única | Toda la confianza queda en moderada | Análisis independiente de los mismos ficheros | Alta |
| **G-5** | El código `ACSC` de la orden hondureña puede indicar cargo completado | `KJ-6` podría quedarse corto | Registro del banco | Media |
| **G-6** | Sin telemetría propia: no sabemos si nuestras cuentas o proveedores están entre los afectados | §E-2 es una guía, no un diagnóstico | Preguntar por escrito a la pasarela SMS y al proveedor de pagos | **Crítica** |

**Disparadores de reevaluación.** `I-1`: una organización afectada confirma o desmiente. `I-2`: aviso de la autoridad chilena. `I-3`: el dominio de phishing deja de resolver o aparece otro con el mismo patrón. `I-4`: se publica una detención. `I-5`: un segundo proveedor describe herramientas coincidentes.

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `correos[.]cl-app[.]beer` | Phishing que suplanta a Correos de Chile. **Resolvía el 23-12-2026** | Alta | 90 días | Bloqueo, denuncia y retrohunt desde 2026-05-01 |
| ipv4 | `82.29.129[.]5` | Servidor de origen del phishing; AS 142036, alojamiento alquilado | Alta | 60 días | Bloqueo y retrohunt desde 2026-05-01 |
| ipv4 | `45.142.141[.]207` | Servidor de herramientas contra pasarelas SMS y de pago; AS 39287 | Alta | 60 días | Bloqueo y retrohunt desde 2026-05-01 |
| ipv4 | `206.206.103[.]117` | Servidor de bots, escucha de Log4Shell e intrusión en el procesador; AS 197959 | Alta | 60 días | Bloqueo y retrohunt desde 2026-05-01 |
| servicio | `proxy[.]proxiware[.]com` | Servicio comercial de proxy rotatorio usado en las tres carpetas. **No es del operador** | Alta | 90 días | Alerta por uso desde servidores propios. NUNCA bloqueo automático en listas compartidas |
| cve | `CVE-2021-44228` | Log4Shell. Tres conexiones reales de un sistema sin identificar | Alta | — | Parche y búsqueda de conexiones LDAP salientes |
| cve | `CVE-2021-29441` | Omisión de autenticación en Nacos. Intentado, sin éxito acreditado | Media | — | Parche |
| cve | `CVE-2021-43798` | Lectura de ficheros en Grafana. Intentado, sin éxito acreditado | Media | — | Parche |
| cve | `CVE-2021-39226` | Omisión de autenticación en Grafana. Intentado, sin éxito acreditado | Media | — | Parche |
| artefacto | Marca `"sandbox": true` en órdenes contra producción | Saltaba el control de direcciones en una plataforma de pagos | Alta | — | Rechazar en producción y buscar en registros |

## Anexo B — Fuentes y valoración

| Fuente | Disciplina | Fiab. | Cred. | Notas |
|---|---|---|---|---|
| **Hunt.io**, «Operation Silent Payout: Payment Fraud Across Latin America and Beyond», 03-12-2026, https://hunt.io/blog/operation-silent-payout-payment-fraud-latin-america | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Primaria y única. Distingue confirmado, intentado y preparado |
| **Medición propia** de DNS y encaminamiento, 23-12-2026 | Propia | **A** | **1** | Base de §X-2 |
| **Búsqueda propia** de confirmaciones y desmentidos, 23-12-2026 | Propia | **B** | **2** | Sin resultados. No equivale a inexistencia |
| Prensa y blogs que reproducen el caso, entre ellos SC World y un integrador chileno | OSINT | **C** | **3** | **Derivados de Hunt.io.** No suman corroboración; se usan sólo para la fecha de publicación |

## Anexo C — Lo que no se publica, y por qué

- **Nombres de organizaciones afectadas o destinatarias de pagos.** No han confirmado nada, y las destinatarias pueden ser terceros de buena fe.
- **Direcciones de servidores de víctimas** que la fuente menciona como objetivo: el servidor de la primera pasarela, el equipo de salto de la tercera y un relé de pagos. Publicarlas como indicador llevaría a bloquear a los atacados.
- **Claves, testigos y nombres de personas** que aparecen en las capturas de la fuente.

## Anexo D — Cómo leer un directorio de atacante sin exagerar

Un caso reconstruido con ficheros del agresor tiende a contarse por lo que éste quería hacer. Cuatro preguntas separan hecho de intención, y se han aplicado a cada fila de §O-4:

1. **¿Hay respuesta del otro lado?** Un identificador de transacción pesa más que un programa que lo pide.
2. **¿Quién escribió la prueba?** Un registro automático pesa más que una nota del operador.
3. **¿Se midió el fracaso?** Los 212 rechazos valen tanto como los 49 éxitos: dicen qué control funcionó.
4. **¿El verbo es del atacante o del analista?** «Capaz de», «diseñado para» y «dirigido a» no son «hizo».

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.0** | **2026-12-23** | Primera emisión. Ocho juicios sobre una operación de fraude con centro en Chile. Se separa lo aceptado —49 órdenes, 249 millones de pesos— de lo intentado en otros países, se corrigen tres asignaciones ATT&CK de la fuente y se mide que el dominio que suplanta a Correos de Chile seguía resolviendo | Célula CTI |

## Anexo H — Glosario

| Término | Significado |
|---|---|
| Certificado de cliente | Documento digital con que una empresa se identifica ante un servicio. Quien tiene también la clave privada **es**, para el servicio, esa empresa |
| Pasarela SMS | Empresa que envía mensajes masivos por cuenta de otras |
| Código de un solo uso | Clave temporal que confirma una operación |
| Semilla del segundo factor | Secreto con el que una aplicación calcula esos códigos |

*Fin de `CTI-2026-076` v1.0. `TLP:CLEAR` · `PAP:WHITE`.*
