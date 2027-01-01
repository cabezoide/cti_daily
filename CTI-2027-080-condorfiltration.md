---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2027-080"
version: "1.0"
tipo: "Perfil de operación sin atribuir"
foco_regional: "Chile como objetivo principal: 91,7 % de las cuentas atacadas · comercio y banca"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "UNK_CondorFiltration"
fecha: "2027-01-01"
caduca: "2027-04-01"
distribucion: "Una sola fuente primaria, Proofpoint, leída en original. Las organizaciones chilenas atacadas NO se nombran: Proofpoint no lo hace y los nombres que circulan en medios secundarios no se han podido comprobar. La ubicación de la dirección usada tras el acceso es medición propia del 01-01-2027 y corrige a la fuente. Los rangos de Amazon NO deben bloquearse."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2027-080
## UNK_CondorFiltration probó contraseñas contra más de cinco mil cuentas chilenas y entró por las que nadie usaba
### Tras entrar en una gran cadena de comercio se conectó desde Santiago, de modo que un filtro por país no lo habría detenido

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2027-080` |
| Versión | **1.0 — 2027-01-01** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación sin atribuir |
| Actor | **`UNK_CondorFiltration`**, nombre provisional de Proofpoint. Nadie lo ha identificado |
| Lo que la distingue | **Se concentra en Chile y sólo consigue entrar por cuentas sin dueño**: las que se crearon para un proceso y nadie volvió a mirar |
| Foco regional | **Chile: 5.238 de 5.714 cuentas atacadas, el 91,7 %.** Una cadena de comercio y varias entidades financieras |
| Horizonte | Del 21-07 al 16-08-2026. **Sin actividad publicada después** |
| Caducidad | **2027-04-01 (90 días)** |
| Origen de los datos | Proofpoint (09-2026), leído en original; medición propia de geolocalización, registro y rangos de Amazon |
| Relación con otros informes | `CTI-2026-076`: otra operación contra Chile, también de julio de 2026. **Sin indicadores en común**, comprobado. `CTI-2026-019`: actores que abusan de identidades de aplicación en la misma plataforma |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **UNK_CondorFiltration atacó cuentas de Microsoft 365 de organizaciones chilenas durante casi cuatro semanas de 2026.** Hizo 32.825 intentos contra 5.714 cuentas de 28 organizaciones, y más de nueve de cada diez cuentas eran chilenas. Valoramos **casi con certeza** *(≥99 %)* que Chile fue el objetivo buscado y no un resultado casual. **Confianza: alta** para el reparto, que sale de registros; es una sola fuente. *Base:* §O-1, Proofpoint. *Consecuencia:* es una de las pocas operaciones publicadas con Chile en el centro, y debe leerse como alerta y no como contexto.

**KJ-2.** **Sólo entró por cuentas de servicio abandonadas.** Cayeron siete, todas en la misma cadena de comercio, sin uso humano previo y probablemente con la contraseña de fábrica. Contra cuentas personales no consta ningún éxito. Valoramos **muy probable** *(80–95 %)* que compartieran contraseña, porque seis cayeron en siete minutos. **Confianza: moderada**: la contraseña no se publicó. *Base:* §O-2. *Consecuencia:* la pregunta útil no es si los empleados tienen buenas contraseñas, sino **cuántas cuentas activas no tienen dueño**.

**KJ-3.** **El atacante continuó desde una dirección situada en Santiago, no en Alemania como se publicó.** Cinco servicios de geolocalización y la declaración del propio operador de red la ubican en Chile. Valoramos **muy probable** *(80–95 %)* que también estuviera allí en agosto. **Confianza: alta** para hoy; **moderada** para agosto, porque la medición es posterior. *Base:* §X-1, medición propia. *Consecuencia:* **una regla que permita el acceso sólo desde Chile no lo habría frenado**. Buscar accesos desde Alemania, tampoco lo encontraría.

**KJ-4.** **Pudo registrar un segundo factor propio en una cuenta robada.** El portal de Azure le pidió dar de alta uno, señal de que la cuenta no tenía. Veinte minutos después ya navegaba por el portal de Microsoft 365 y por SharePoint. Valoramos **posible** *(40–60 %)* que completara ese registro. **Confianza: baja**: ninguna fuente lo confirma ni lo descarta. *Base:* §O-3, inferencia propia. *Consecuencia:* cambiar la contraseña puede no bastar; hay que **revisar y borrar los métodos de autenticación** de esas cuentas.

**KJ-5.** **El segundo factor cerró la única puerta que lo tenía.** Cincuenta segundos después de entrar probó la conexión remota de la empresa y fue rechazado. Con la misma cuenta accedió sin obstáculo a lo que no lo exigía. Valoramos **muy probable** *(80–95 %)* que sin ese control hubiera alcanzado la red interna. **Confianza: moderada**, por apoyarse en una sola cuenta. *Base:* §O-3. *Consecuencia:* la protección existía; faltaba aplicarla a todas las cuentas y a todas las aplicaciones.

**KJ-6.** **No fue una prueba de seguridad autorizada.** La herramienta se creó para eso, pero nadie contrata una auditoría simultánea de 28 organizaciones, varias de ellas bancos competidores. Valoramos **muy probable** *(80–95 %)* que sea actividad maliciosa. **Confianza: moderada.** *Base:* §E-2. *Consecuencia:* quien encuentre rastros de esas fechas debe abrir un incidente, después de preguntar si hubo una prueba propia.

**KJ-7.** **Su objetivo final se desconoce, y vender el acceso es la explicación más sencilla.** No hay extorsión, fraude ni filtración conocida que se le atribuya. Valoramos **probable** *(55–80 %)* un fin económico, por los sectores elegidos. **Confianza: baja.** *Base:* §E-2. *Consecuencia:* una organización afectada debe suponer que **otro actor puede usar ese acceso meses después**.

**KJ-8.** **Repetirá el método, aquí o en otro país, porque le resulta barato.** La herramienta es pública, la infraestructura se alquila por horas y siete cuentas bastaron. Valoramos **probable** *(55–80 %)* otra oleada contra organizaciones chilenas en los próximos seis meses, suya o de un imitador. **Confianza: baja.** *Base:* §E-1 y §T-1. *Consecuencia:* conviene tener la regla `D-1` activa antes, no después; la firma que lo delató es un valor que puede cambiar en un minuto.

> **Qué cambiaría estos juicios.** Cuatro hechos: **(1)** que una víctima diga si se registró un segundo factor ajeno, que decidiría `KJ-4`; **(2)** una filtración o un cifrado que empiece por una de esas cuentas; **(3)** un aviso de la ANCI o de otra autoridad chilena; **(4)** una segunda fuente con telemetría propia.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

Entre julio y agosto de 2026 alguien probó contraseñas contra más de cinco mil cuentas de Microsoft 365, **casi todas de organizaciones chilenas**. Empezó por bancos, calló dos semanas y volvió contra una gran cadena de comercio. Allí entró.

No engañó a ningún empleado ni usó un fallo desconocido. **Encontró siete cuentas que no eran de nadie**: las que gestionaban avisos, pagos a proveedores o un punto de venta. Conservaban la contraseña inicial, no tenían segundo factor y ninguna persona las usaba, así que nadie notó el acceso.

Con esas cuentas abrió correo, conversaciones y archivos. En una fue más lejos: probó la red privada de la empresa, donde el segundo factor lo detuvo, y recorrió después el portal de Azure y SharePoint.

La publicación original dice que esa segunda fase llegó desde Alemania. **No es así: la dirección está en Santiago.** El error viene de leer la ficha postal del proveedor, que es alemana, en lugar de la ubicación del equipo. Para quien defiende cambia una medida muy extendida: permitir sólo accesos desde Chile no sirve contra quien alquila una salida en Chile.

**El remedio es barato.** No hace falta comprar nada: hay que listar las cuentas sin dueño, cerrarlas o ponerles uno, y exigir segundo factor sin excepciones.

<!-- cti:cards -->

| Decisión que se pide | Por qué | Plazo |
|---|---|---|
| **Listar las cuentas activas sin dueño y deshabilitar las que no se usen** | Es la única vía por la que consta que entró (`KJ-2`) | `15 días` |
| **Exigir segundo factor o bloquear el inicio interactivo en todas, también las de servicio** | Detuvo al atacante donde existía (`KJ-5`) | `30 días` |
| **Buscar hacia atrás, del 21-07 al 16-08-2026, con las reglas de §X-3** | 28 organizaciones atacadas; no todas lo sabrán (`KJ-1`) | `7 días` |

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde

1. ¿Qué hizo esta operación en Chile y por dónde entró? §O-1 y §O-2.
2. ¿Qué controles lo frenaron y cuáles no habrían servido? §O-3 y §X-1.
3. ¿Cómo saber si una organización fue atacada? §X-3.

### 3.2 Qué no responde

- **No dice quién es** (`G-1`), ni qué buscaba (`G-2`).
- **No acredita que se llevara información.** Proofpoint ve un patrón compatible con la descarga automática y advierte que los registros no lo prueban.
- **No nombra a las organizaciones.** Algún medio secundario lo hace; no se pudo comprobar.

### 3.3 Una sola fuente, y lo que eso implica

Todo lo publicado deriva de **Proofpoint**. Hay una decena de notas que lo repiten: no son confirmaciones. No se encontró ningún aviso de una autoridad chilena (`G-4`).

Proofpoint ve los inicios de sesión de quienes son sus clientes o pasan por sus sistemas. **Las 28 organizaciones son las que pudo ver, no necesariamente todas las atacadas.**

### 3.4 Lo que no cuadra en la publicación

<!-- cti:table highlight="Santiago" -->

| Dato publicado | Qué se observa | Efecto |
|---|---|---|
| Nodo de VPN **alemán** | La dirección está en **Santiago** | Importante: cambia una medida (`KJ-3`) |
| Una entidad financiera con 110 cuentas en la tabla y **114** en el texto | No se explica | Menor |
| El relato habla de dos bancos y de «otra» entidad financiera; la tabla sólo lista dos | O son tres, o una se cuenta dos veces | Menor. Se escribe «varias entidades» |
| Más de la mitad de los intentos contra un banco fueron a 57 cuentas de **directivos** | Son la mitad de las cuentas. **Cada una recibió unos 14 intentos, los mismos que las demás** | No hubo más insistencia con ellos. Lo llamativo es que **la lista ya venía cargada de directivos** |

### 3.5 Veredicto

<!-- cti:table highlight="ALTA" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile** | **ALTA**, como objetivo directo | `KJ-1` |
| **Sectores** | **ALTA** para comercio y banca | §O-1 |
| **Compromiso de cuentas** | **CONFIRMADO por el proveedor**: siete | `KJ-2` |
| **Robo de datos** | **PROBABLE, no demostrado** | §O-3 |
| **Salida desde Alemania** | **DESCARTADA** | `KJ-3` |
| **Identidad y motivo** | **DESCONOCIDOS** | `KJ-7` |
| **Actividad** | **SIN DATOS** desde el 16-08-2026 | `G-3` |

---

# NIVEL ESTRATÉGICO

## E-1. El coste para cada lado

<!-- cti:table highlight="Siete" -->

| | Para el atacante | Para la organización |
|---|---|---|
| Herramienta | Gratuita y pública | — |
| Infraestructura | Direcciones de Amazon alquiladas por uso | No se pueden bloquear: las usan miles de servicios legítimos |
| Esfuerzo | 32.825 intentos automáticos | Revisar cuentas creadas durante años |
| Resultado | **Siete** cuentas, el 0,23 % de las atacadas en esa cadena | Correo, conversaciones y archivos de procesos internos al alcance |

**Un 99,8 % de fracaso le bastó.** Por eso no sirve medir la higiene de contraseñas por el promedio: el resultado lo decide la peor cuenta.

## E-2. Quién puede ser

<!-- cti:cards -->

| Hipótesis | Argumento | Etiqueta |
|---|---|---|
| **H1 — Delincuencia que busca acceso para usarlo o venderlo** | Comercio y banca; prueba de la conexión remota a los cincuenta segundos | `Probable · 55–80 %` |
| **H2 — Espionaje o encargo concreto** | Lista de objetivos con muchos directivos y foco en un país | `Poco probable · 20–45 %` |
| **H3 — Prueba de seguridad autorizada** | La herramienta se creó para eso | `Muy improbable · 5–20 %` |

**La misma herramienta no significa el mismo actor.** Proofpoint la vio antes en otra campaña, `UNK_SneakyStrike`, que alcanzó unas 80.000 cuentas repartidas por el mundo. Aquí el reparto es el contrario, y mantiene los nombres separados. Con razón: cualquiera puede descargarla.

## E-3. Decisiones

| # | Decisión | A quién | Coste | Contra qué |
|---|---|---|---|---|
| **1** | **Inventario de cuentas sin dueño.** Deshabilitar las que lleven noventa días sin uso | Identidad | Bajo | La única entrada que le funcionó |
| **2** | **Sustituir las cuentas de servicio con contraseña por identidades de aplicación** | Identidad · Desarrollo | Medio | La contraseña misma |
| **3** | **Segundo factor en todas las cuentas y aplicaciones, sin excepciones** | Identidad | Bajo | El uso de la contraseña robada |
| **4** | **Restringir desde dónde se puede registrar un segundo factor** | Identidad | Bajo | Que el intruso registre el suyo (`KJ-4`) |
| **5** | **No dar por segura una conexión por venir de Chile.** Exigir dispositivo gestionado | Identidad | Medio | La salida por Santiago (`KJ-3`) |
| **6** | **Cambiar el proceso de alta**: contraseña aleatoria por cuenta, caducidad y responsable con nombre | Operaciones · RR. HH. | Bajo | Que vuelva a ocurrir |

**La 1 y la 3 habrían evitado las siete.** La 4 suele olvidarse: si una cuenta no tiene segundo factor, el primero que entra con la contraseña elige cuál será.

---

# NIVEL OPERACIONAL

## O-1. La campaña en cifras

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `32.825` | Intentos de inicio de sesión | Del 21-07 al 16-08-2026 |
| `5.714` | Cuentas distintas | **5.238 chilenas** |
| `28` | Organizaciones | No se publica cuántas son chilenas |
| `1.487` | Direcciones de origen, todas de Amazon | Unos 22 intentos por dirección: **poco para que salte un límite por dirección** |
| `7` | Cuentas comprometidas | Todas en la misma cadena de comercio |

<!-- cti:table highlight="Cadena de comercio" -->

| Objetivo | Cuentas | Intentos | Intentos por cuenta | Comprometidas |
|---|---|---|---|---|
| **Cadena de comercio** | 3.038 | 25.715 | 8,5 | **7** |
| Entidad financiera 1 | 1.873 | 3.776 | 2,0 | No consta |
| Entidad financiera 2 | 110 | 1.536 | **14,0** | No consta |
| Otras organizaciones chilenas | 217 | 464 | 2,1 | No consta |
| Fuera de Chile | 476 | 1.334 | 2,8 | No consta |

La cuarta columna es cálculo propio. **«No consta» no es «no»**: Proofpoint escribe «N/A» en esas filas.

**Una lectura que la tabla original no hace.** Contra la primera entidad hubo mucha anchura y poca insistencia; contra la segunda, al revés. Son dos formas distintas de atacar, y la segunda indica que alguien eligió a quién.

<!-- cti:timeline -->

| Fecha | Hecho | Fuente |
|---|---|---|
| 2026-07-21 a 24 | Primera oleada, de 100 a 120 cuentas al día, contra dos bancos chilenos | Proofpoint |
| 2026-07-26 a 28 | Segunda oleada, contra otra entidad financiera. Pico de unas 1.520 cuentas el día 27 | Proofpoint |
| 2026-07-29 a 08-12 | **Silencio** | Proofpoint |
| 2026-08-13 a 16 | Tercera oleada, contra la cadena de comercio. Pico de unas 1.560 cuentas el **sábado 15, festivo en Chile** | Proofpoint · calendario |
| 2026-08-14 y 15 | **Caen las siete cuentas** | Proofpoint |
| 2026-09-22 | Publicación del análisis | Proofpoint |

**El pico en sábado y festivo** pudo ser casual: es una sola observación. Pero quien revise sus turnos de guardia debería contarlo.

## O-2. Por qué esas siete

Las siete cuentas tenían cuatro cosas en común: nombre previsible por su función, contraseña que nadie cambió, ausencia de segundo factor y **ningún inicio de sesión legítimo anterior** en el periodo visible. Servían para gestionar avisos, aprobar pagos a proveedores, operar un punto de venta y atender solicitudes.

La última característica es también la mejor defensa. **Una cuenta que nunca ha iniciado sesión y de pronto lo hace es una alerta casi sin falsos positivos**, y no depende de la herramienta ni de la dirección que use el atacante.

## O-3. Veintiséis minutos dentro de una cuenta

Proofpoint publica la secuencia de una de ellas. La hora chilena se añade aquí.

<!-- cti:table highlight="Rechazado" -->

| Hora UTC | Hora de Chile | Qué hizo | Resultado |
|---|---|---|---|
| 18:41:41 | 14:41 | Acierta la contraseña desde Amazon | Entra |
| 18:42:30 | 14:42 | Prueba la red privada de la empresa, **ya desde Santiago** | **Rechazado** por el segundo factor o la regla de acceso |
| 18:43:29 | 14:43 | Portal de Azure | El sistema le **pide registrar** un segundo factor |
| 19:03:59 | 15:03 | Portal de Microsoft 365 | Entra |
| 19:07:23 | 15:07 | SharePoint | Entra |
| 19:07:35 | 15:07 | Solicita un permiso para consultar datos | Solicitado |

**Entre la tercera fila y la cuarta hay veinte minutos sin explicar.** Hay dos lecturas: que registrara un segundo factor propio y siguiera, o que lo dejara y entrara en aplicaciones que no lo pedían. La diferencia importa mucho a quien limpie la cuenta, y se resuelve mirando un solo registro: el de métodos de autenticación añadidos entre las 18:43 y las 19:04 UTC.

**El paso a la conexión remota tardó cincuenta segundos.** A esa velocidad ya conocía la dirección: había estudiado a la empresa antes.

---

# NIVEL TÁCTICO

## T-1. Cómo trabaja

<!-- cti:stages title="De la lista de correos a los archivos" dwell="next" -->

| Etapa | Qué hace | Dónde se ve |
|---|---|---|
| **1 · Lista** | Comprueba qué cuentas existen mediante Teams, unas 300 por segundo | Casi invisible para la víctima |
| **2 · Contraseñas** | Prueba pocas por cuenta, repartidas entre muchas direcciones de Amazon | **Registro de inicios de sesión**: un cliente de Teams de 2020 |
| **3 · Descarga** | Abre Office, Teams y OneDrive desde la misma infraestructura | Accesos de una cuenta que nunca entraba |
| **4 · Exploración a mano** | Pasa a una salida de VPN en Santiago y prueba red privada, Azure y SharePoint | Dos redes distintas en menos de un minuto |

El paso de la 3 a la 4 es el momento en que una persona releva al programa. **Cambiar de Amazon a otra red en cincuenta segundos no lo hace ningún usuario.**

## T-2. Mapa MITRE ATT&CK

**[P]** observado por Proofpoint en la campaña. **[T]** función de la herramienta, sin confirmar en Chile.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Reconocimiento | T1589.002 | Gather Victim Identity Information: Email Addresses | Lista de cuentas, con muchos directivos en un banco [P] |
| Desarrollo de recursos | T1588.002 | Obtain Capabilities: Tool | TeamFiltration, herramienta pública [P] |
| Desarrollo de recursos | T1583.007 | Acquire Infrastructure: Serverless | Pasarelas de Amazon para cambiar de dirección [T]; los rangos publicados son compatibles, medición propia |
| Descubrimiento | T1087.004 | Account Discovery: Cloud Account | Comprobación de cuentas por Teams [T] |
| Acceso a credenciales | T1110.003 | Brute Force: Password Spraying | 32.825 intentos contra 5.714 cuentas [P] |
| Acceso inicial | T1078.004 | Valid Accounts: Cloud Accounts | Siete cuentas de servicio [P] |
| Mando y control | T1090 | Proxy | Salida de VPN comercial en Santiago [P]; ubicación, medición propia |
| Movimiento lateral | T1021.007 | Remote Services: Cloud Services | Azure, Microsoft 365 y SharePoint con la misma cuenta [P] |
| Descubrimiento | T1538 | Cloud Service Dashboard | Portal de Azure [P] |
| Recolección | T1114.002 | Email Collection: Remote Email Collection | Acceso a Office compatible con descarga automática [P] |
| Recolección | T1213.002 | Data from Information Repositories: Sharepoint | SharePoint en una cuenta [P] |
| Recolección | T1213.005 | Data from Information Repositories: Messaging Applications | Conversaciones de Teams [T] |
| Recolección | T1530 | Data from Cloud Storage | OneDrive en varias cuentas [P] |

La herramienta puede también **sustituir archivos de OneDrive por versiones maliciosas**. No consta que lo hiciera aquí, pero quien limpie una de estas cuentas debe revisar el historial de versiones.

---

# NIVEL TÉCNICO

## X-1. La dirección «alemana» está en Santiago

Medición propia del 01-01-2027 sobre `149.88.104[.]19`. **No se contactó con ella.**

<!-- cti:table highlight="Santiago" -->

| Fuente | Qué dice |
|---|---|
| Lista de ubicaciones que publica el propio operador, Datacamp | El bloque `149.88.104[.]0/24` está en **Santiago**, Región Metropolitana |
| Nombre del bloque en el registro, desde el 05-12-2023 | `CDNEXT-SCL-CG`. SCL es el código del aeropuerto de **Santiago** |
| MaxMind, ipinfo, ip-api, ipwho.is y AbuseIPDB | **Chile**, cinco de cinco |
| Shodan | 622 respuestas en el bloque, todas en **Santiago** |
| Ficha del bloque mayor en el servidor del revendedor | Oficina en Fráncfort, **Alemania** |

**De la última fila sale el error**: es la dirección postal de la empresa, no la del equipo.

La medición es de enero y la campaña de agosto. El nombre del bloque, fijado en 2023, hace poco probable un traslado entre medias, pero no lo excluye.

**La dirección es compartida, y eso limita su valor.** AbuseIPDB recoge ataques automáticos desde ella los días 10 y 11 de agosto, antes de que cayera ninguna cuenta. Pueden ser de otro cliente de la misma VPN. Encontrarla en un registro es motivo para mirar, no para concluir.

## X-2. Los rangos de Amazon, mejor acotados

Proofpoint publica tres rangos, uno de ellos con 65.536 direcciones. **Bloquearlos cortaría servicios legítimos.** Cotejados con la lista oficial de Amazon del 01-01-2027:

- Los tres pertenecen a **una sola región**, la del norte de California (`us-west-1`). La herramienta puede rotar entre regiones; lo publicado no muestra esa rotación.
- Dentro de ellos hay **diez bloques asignados a API Gateway**, el servicio que usa la herramienta para cambiar de dirección. Suman 2.112 direcciones.
- La dirección del acceso documentado, `3.101.157[.]240`, **está en uno de esos diez**.

Un empleado no inicia sesión desde una pasarela de Amazon. **Como señal de alerta, el servicio es mucho más preciso que el rango**, y vale también si el atacante cambia de región: Amazon publica la lista completa y actualizada.

## X-3. Lógica de detección

<!-- cti:detections -->

**D-1 · CRÍTICO — Cuenta dormida que despierta**

```
SigninLogs | where ResultType == 0
| join kind=leftanti (SigninLogs | where TimeGenerated between (ago(120d) .. ago(1d)) | where ResultType == 0
    | distinct UserPrincipalName) on UserPrincipalName
| where TimeGenerated > ago(1d)
```

→ Descartar altas recientes. **Es la regla que sobrevive a un cambio de herramienta.** Exige 120 días de registros en el área de trabajo.

**D-2 · CRÍTICO — La firma de TeamFiltration**

```
union SigninLogs, AADNonInteractiveUserSignInLogs
| where UserAgent has "Teams/1.3.00.30866" and UserAgent has "Electron/8.5.1"
| summarize intentos=count(), cuentas=dcount(UserPrincipalName), exitos=countif(tostring(ResultType)=="0") by bin(TimeGenerated,1d)
```

→ Ejecutar hacia atrás desde el 01-07-2026. Cualquier éxito es un incidente. Que no haya resultados **no descarta nada**: el valor se cambia en la configuración.

**D-3 · ALTO — Inicio de sesión desde una pasarela de Amazon**

```
SigninLogs | where ipv4_is_in_any_range(IPAddress, <bloques API_GATEWAY de ip-ranges.json>)
```

→ Actualizar la lista a diario. Excluir integraciones propias conocidas.

**D-4 · ALTO — Segundo factor registrado en una cuenta sin dueño**

```
AuditLogs | where OperationName has_any ("registered security info","Update user")
| where tostring(TargetResources[0].userPrincipalName) in (<cuentas de servicio>)
```

→ Borrar el método, cerrar sesiones y revisar todo lo que hizo la cuenta.

**D-5 · MEDIO — Salto de red en menos de dos minutos**

```
misma cuenta: éxito desde AS de Amazon Y cualquier intento desde otro AS EN 120 s
```

→ Aplicar también a la red privada: en este caso el rechazo allí fue la señal más clara.

> ⬛ **Son plantillas sin probar contra datos reales.** Validar nombres de tabla y columnas en cada entorno.

## X-4. Si se encuentra una cuenta afectada

1. **Deshabilitarla**, no sólo cambiar la contraseña.
2. Cerrar sesiones y permisos emitidos.
3. **Borrar los métodos de autenticación** y comprobar cuándo se añadió cada uno.
4. Revisar aplicaciones autorizadas, reglas de correo y versiones de archivos de OneDrive.
5. Buscar **otras cuentas creadas por el mismo proceso**: si comparten contraseña, comparten riesgo.

---

## 14. Brechas de inteligencia y requisitos de colección

| Id | Brecha | Efecto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | Quién opera | `KJ-7` | Segunda fuente o investigación penal | Media |
| **G-2** | Qué hizo con los accesos | `KJ-7` | Vigilar ventas de accesos y filtraciones del sector | **Alta** |
| **G-3** | Actividad después del 16-08-2026 | `KJ-8` | Regla `D-2` en organizaciones chilenas | **Alta** |
| **G-4** | Si las organizaciones fueron avisadas | `KJ-1` | Consulta a la ANCI | **Alta** |
| **G-5** | Si registró un segundo factor | `KJ-4` | Registro de auditoría de la víctima | **Alta** |
| **G-6** | Ubicación de la dirección en agosto | `KJ-3` | Histórico de geolocalización | Baja |

**Disparadores de reevaluación.** `I-1`: nueva oleada contra Chile. `I-2`: incidente público de comercio o banca con entrada por cuenta de servicio. `I-3`: aviso oficial. `I-4`: atribución por cualquier proveedor. `I-5`: aparición de la misma dirección en otro caso.

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| useragent | `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Teams/1.3.00.30866 Chrome/80.0.3987.165 Electron/8.5.1 Safari/537.36` | Valor fijo de TeamFiltration. Identifica la **herramienta, no al actor** | Alta | 180 días | Alerta y retrohunt desde 2026-07-01 |
| artefacto | `149.88.104[.]19` | Salida de VPN comercial en Santiago, usada tras el acceso. Proofpoint la sitúa en Alemania. **Compartida con usuarios ajenos** | Media | 30 días | Retrohunt de 2026-07-21 a 2026-08-31. NUNCA bloqueo |
| artefacto | `3.101.157[.]240` | Origen del acceso documentado. Pasarela de Amazon, de uso compartido | Media | Caducado | Retrohunt de 2026-08-13 a 2026-08-16. NUNCA bloqueo |
| servicio | `3.101.0[.]0/16` | Rango de Amazon publicado por Proofpoint. Contiene servicios ajenos | Baja | Caducado | Correlación con inicios de sesión. NUNCA bloqueo |
| servicio | `18.144.76[.]0/24` | Rango de Amazon publicado por Proofpoint | Baja | Caducado | Correlación con inicios de sesión. NUNCA bloqueo |
| servicio | `13.52.201[.]0/24` | Rango de Amazon publicado por Proofpoint, asignado entero a API Gateway | Media | Caducado | Correlación con inicios de sesión. NUNCA bloqueo |

## Anexo B — Fuentes y valoración

| Fuente | Disciplina | Fiab. | Cred. | Notas |
|---|---|---|---|---|
| **Proofpoint**, «Spraying in the Andes», 22-09-2026, actualizada el 24, https://www.proofpoint.com/us/blog/threat-insight/Spraying-in-the-Andes-TeamFiltration-Returns | OSINT comercial · TECHINT | **B** | **2** | Leída en original. **Única primaria.** Ubicación de una dirección corregida (§X-1); dos cifras sin conciliar (§3.4) |
| **Proofpoint**, «Attackers Unleash TeamFiltration», 11-06-2025, https://www.proofpoint.com/us/blog/threat-insight/attackers-unleash-teamfiltration-account-takeover-campaign | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Funcionamiento de la herramienta y campaña anterior |
| **Medición propia** — geolocalización y registro de la dirección, 01-01-2027 | Propia | **A** | **1** | Base de `KJ-3` |
| **Datacamp**, lista de ubicaciones, https://network.cdn77.com/geolocation-feed | Dato del operador | **A** | **2** | Lo declara quien opera la red |
| **Amazon**, rangos de direcciones, 01-01-2027, https://ip-ranges.amazonaws.com/ip-ranges.json | Dato del operador | **A** | **1** | Base de §X-2 |
| **AbuseIPDB** y **ThreatFox**, 01-01-2027 | Telemetría comunitaria | **C** | **3** | Denuncias sobre la dirección; ThreatFox no la conoce |
| **Dark Reading** y una decena de notas, 09-2026 | OSINT | **C** | **3** | Repiten a Proofpoint. Dark Reading rechazó la lectura. No cuentan como corroboración |

## Anexo C — Lo que no se publica, y por qué

- **Los nombres de las organizaciones atacadas.** Ninguna lo ha reconocido en lo que se ha podido leer.
- **Los identificadores de aplicación que lista Proofpoint.** Son los de Teams, Office o SharePoint, iguales en todo el mundo: como indicador no distinguen nada.

## Anexo D — Cómo comprobar dónde está una dirección

«País de la dirección» puede significar tres cosas distintas, y sólo una sirve para decidir:

1. **Dónde está registrada la empresa.** Es lo que dan muchas fichas. No dice dónde está el equipo.
2. **Dónde declara el operador que está el bloque.** Muchas redes publican una lista de ubicaciones; su enlace figura en el registro.
3. **Dónde la sitúan los servicios de geolocalización.** Conviene mirar más de uno, sabiendo que suelen copiar la lista anterior.

Si 1 contradice a 2 y 3, **valen 2 y 3**. Y una pista barata: los nombres de bloque suelen llevar códigos de aeropuerto.

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.0** | **2027-01-01** | Primera emisión. Ocho juicios. Corrige la ubicación de la dirección usada tras el acceso, de Alemania a Santiago, y con ella la utilidad de filtrar por país; señala el posible registro de un segundo factor ajeno y acota los rangos de Amazon | Célula CTI |

*Fin de `CTI-2027-080` v1.0. `TLP:CLEAR` · `PAP:WHITE`.*
