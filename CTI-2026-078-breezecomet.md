---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-078"
version: "1.0"
tipo: "Perfil de actor"
foco_regional: "Brasil como único país con víctimas · Paraguay y Venezuela con sitios públicos usados de apoyo · ninguna evidencia sobre Chile"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "Breeze Comet · UNC5669"
fecha: "2026-12-23"
caduca: "2027-04-22"
distribucion: "Se apoya en el análisis de Google y Mandiant, leído en original, y en los de Trend Micro y Unit 42 sobre actividad que se solapa. CrowdStrike y Axur se citan de segunda mano, y se dice. Los sitios municipales comprometidos son VÍCTIMAS: no se publican como indicador ni se nombran. El estado de los dominios es medición propia del 23-12-2026."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-078
## Breeze Comet no roba cuentas: entra en el banco y ordena las transferencias desde dentro
### El grupo brasileño envió cientos de pagos fraudulentos en menos de dos días tras llegar a la aplicación financiera, y ya usa sitios públicos de Paraguay y Venezuela

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-078` |
| Versión | **1.0 — 2026-12-23** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de actor |
| Actor | **Breeze Comet**, nombre de Google; antes `UNC5669`. Se solapa con *Plump Spider* de CrowdStrike y con `SHADOW-AETHER-064` de Trend Micro. **Solaparse no es ser lo mismo** (§3.4) |
| Lo que la distingue | **Ataca a la institución y no al cliente.** Busca el certificado con que un banco firma sus órdenes de pago y las envía él |
| Foco regional | **Brasil.** Uso de sitios municipales comprometidos en Paraguay y Venezuela. Sin evidencia sobre Chile |
| Horizonte | Actividad desde 2024 según Google, y desde septiembre de 2023 según CrowdStrike. **Un dominio de mando seguía resolviendo el 23-12-2026** |
| Caducidad | **2027-04-22 (120 días)** |
| Origen de los datos | Google y Mandiant, Trend Micro y Unit 42, leídos en original; medición propia de DNS y encaminamiento |
| Relación con otros informes | `CTI-2026-076`: mismo tipo de robo, contra una empresa chilena. **Sin indicadores en común**, comprobado (§O-4) |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **Breeze Comet penetra en instituciones con acceso al sistema de pagos brasileño y emite transferencias como si fuera una de ellas.** En un caso investigado por Mandiant lanzó dos oleadas de cientos de transacciones entre 24 y 48 horas después de alcanzar la aplicación financiera. Valoramos **casi con certeza** *(≥99 %)* que ése es su modo de operar. **Confianza: alta.** *Base:* §O-2, Google y Mandiant. *Consecuencia:* el fraude no se ve en el comportamiento del cliente, que es donde miran casi todos los sistemas antifraude.

**KJ-2.** **El plazo para detenerlo es de uno o dos días, y empieza cuando toca la aplicación de pagos.** Antes hay fases largas y ruidosas: exploración del directorio, búsqueda de certificados, túneles y cuentas nuevas. Valoramos **muy probable** *(80–95 %)* que una institución que vigile esas fases lo detecte antes del pago. **Confianza: moderada**, porque el plazo procede de un solo caso. *Base:* §O-2 y §X-3. *Consecuencia:* conviene invertir en ver la búsqueda de certificados, no en acelerar la respuesta al fraude consumado.

**KJ-3.** **Lo que busca es el certificado de cliente y su clave, no contraseñas de usuarios.** Sus programas rastrean ficheros y variables en busca de credenciales de autenticación mutua y de palabras del negocio de pagos en portugués. Valoramos **casi con certeza** *(≥99 %)*. **Confianza: alta.** *Base:* §T-1. *Consecuencia:* un certificado guardado como fichero en un servidor de aplicación es el punto de fallo. Moverlo a un módulo de hardware **impide copiarlo, pero no impide usarlo desde dentro**: hace falta además control sobre lo que se firma.

**KJ-4.** **Chile no figura entre sus objetivos, y el método no se traslada tal cual.** Depende de la red y de los formatos del sistema brasileño. Valoramos **poco probable** *(20–45 %)* que ataque a una institución chilena en los próximos seis meses. **Confianza: moderada.** *Base:* §E-2: ninguna de las tres fuentes primarias menciona a Chile. *Consecuencia:* debe leerse como modelo de amenaza y no como alerta. La excepción son las filiales y proveedores que operan en Brasil, cuya exposición es directa.

**KJ-5.** **La técnica ya se ha empleado en Chile, por otro actor.** En julio de 2026 un operador distinto usó el certificado robado de una empresa chilena para ordenar 49 pagos. Valoramos **probable** *(55–80 %)* que el robo de identidad del pagador se extienda por la región con independencia de este grupo. **Confianza: moderada.** *Base:* §O-4. *Consecuencia:* los controles de §E-3 se justifican por ese precedente, aunque Breeze Comet nunca salga de Brasil.

**KJ-6.** **Se apoya en sitios de gobiernos locales para que su tráfico parezca de confianza.** Desde mediados de 2025 aloja ahí programas y puntos de mando, primero en Brasil y después en Paraguay, Venezuela, Nigeria y Ghana. Google lo interpreta como posible intención de expandirse. Valoramos **posible** *(40–60 %)* esa intención: también se explica porque los sitios municipales son fáciles de comprometer en cualquier lugar. **Confianza: baja.** *Base:* §O-3. *Consecuencia:* **ningún dominio gubernamental debe estar exento de inspección**, y el chileno no es una excepción.

**KJ-7.** **Los nombres publicados por cuatro proveedores describen actividad que se solapa, y ninguno ha demostrado que sea un solo grupo.** Google usa la palabra «overlaps», solapamiento, para dos de ellos. El enlace técnico firme es otro: Trend Micro y Unit 42 describen la misma herramienta y el mismo servidor. Valoramos **probable** *(55–80 %)* que se trate de un mismo grupo o de equipos que comparten recursos. **Confianza: moderada.** *Base:* §3.4. *Consecuencia:* no deben sumarse sus víctimas ni mezclarse sus indicadores sin decir de quién proceden.

**KJ-8.** **La inteligencia artificial le da velocidad, no capacidades nuevas.** Las tres fuentes ven programas escritos con modelos de lenguaje, y Unit 42 observó nueve versiones de una misma herramienta en dos horas. Las técnicas siguen siendo conocidas. Valoramos **muy probable** *(80–95 %)* que eso acorte la vida útil de los indicadores de fichero. **Confianza: alta.** *Base:* §T-1. *Consecuencia:* detectar por comportamiento; los hashes del Anexo A sirven para buscar en el pasado.

> **Qué cambiaría estos juicios.** Cuatro hechos: **(1)** una víctima fuera de Brasil, que rompería `KJ-4`; **(2)** que un sitio público chileno aparezca alojando sus programas; **(3)** que un proveedor demuestre identidad entre los nombres, o la descarte; **(4)** una operación policial brasileña con personas identificadas.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

El delito financiero brasileño se conocía por atacar a los clientes: troyanos en el teléfono, páginas falsas, engaños por teléfono. **Breeze Comet hace otra cosa. Entra en la institución y ordena los pagos desde dentro.**

Para lograrlo necesita cuatro cosas: llegar a la red que une a las instituciones financieras del país, tener el certificado con que una de ellas firma sus órdenes, controlar varias cuentas internas y entender cómo se aprueba una transferencia. Obtiene la última observando. Cuando las reúne, actúa deprisa: en un caso documentado, cientos de transacciones en dos oleadas, entre uno y dos días después de llegar a la aplicación financiera.

Entra por donde puede. Prueba contraseñas comunes, llama haciéndose pasar por soporte técnico, aprovecha servidores sin actualizar y ha llegado a **conectar un aparato propio a la red de una tienda**. Una vez dentro usa programas hechos a medida, al menos seis, y varias vías de acceso a la vez por si le cierran una.

El dinero acreditado públicamente es poco: Google habla de al menos un robo de decenas de miles de dólares. **No debe confundirse con el daño total, que se desconoce.**

Para una organización chilena, la lectura correcta es doble. No hay ninguna señal de que este grupo mire a Chile. Pero el delito que practica **ya ocurrió aquí**, en julio, a manos de otro operador que no comparte con él ni herramientas ni servidores. Dos actores sin relación han llegado a la misma conclusión: es más rentable robar la identidad de quien paga que la de quien cobra.

<!-- cti:cards -->

| Decisión que se pide | Por qué | Plazo |
|---|---|---|
| **Localizar todos los certificados con que la organización ordena pagos, y quién puede leerlos** | Es lo primero que busca (`KJ-3`) | `15 días` |
| **Exigir control sobre lo que se firma**, no sólo sobre la clave | Un módulo de hardware no distingue una orden legítima de una falsa (`KJ-3`) | `90 días` |
| **Retirar la confianza automática en dominios de gobierno** | Los usa como escondite (`KJ-6`) | `15 días` |

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde

1. ¿Cómo convierte este grupo una intrusión en dinero? §O-2.
2. ¿Afecta a Chile? §E-2.
3. ¿Qué control lo detiene y cuál sólo lo parece? §E-3.

### 3.2 Qué no responde

- **No identifica a sus miembros** (`G-3`).
- **No cuantifica el robo total** (`G-1`).
- **No nombra los sitios públicos comprometidos.** Google los publica como indicadores; son organismos atacados, y bloquearlos perjudicaría a sus ciudadanos. Se describe el patrón y se dan los nombres de fichero.

### 3.3 Fuentes

| Fuente | Qué aporta | Límite |
|---|---|---|
| **Google y Mandiant** | Respuesta a incidentes en víctimas. **La única que ha visto el fraude** | El plazo y las oleadas se apoyan en lo informado por un cliente y un tercero |
| **Trend Micro** | Tareas delegadas a un agente de inteligencia artificial; herramientas de túnel | Describe su propio clúster |
| **Unit 42** | Entrada por correo con currículum; nueve versiones en dos horas | Ídem. Su otro clúster, sobre México, **es distinto** |
| **CrowdStrike y Axur** | Antigüedad, origen brasileño, llamadas, intento de captar empleados | **No leídas en original.** Se conocen por Google y The Hacker News |

### 3.4 Cuatro nombres, y qué une a cada uno

<!-- cti:table highlight="Técnico" -->

| Nombre | Quién lo usa | Qué lo une a Breeze Comet | Fuerza |
|---|---|---|---|
| `UNC5669` | Google | Es el nombre anterior del mismo grupo | **Identidad** |
| *Plump Spider* | CrowdStrike | Google declara solapamiento | Declarado, sin detalle |
| `SHADOW-AETHER-064` | Trend Micro | Google declara solapamiento y le atribuye la entrada por JBoss | Declarado, con un punto concreto |
| `CL-CRI-1163` | Unit 42 | **Google no lo menciona.** Lo une The Hacker News. Pero comparte con Trend Micro la herramienta SockTz y el servidor `167.148.195[.]53` | **Técnico**, con Trend Micro; indirecto con Google |

Se han comparado los indicadores de las cuatro publicaciones: **los de Google no coinciden con ninguno de los de Trend Micro ni de Unit 42.** Tampoco los programas: Google describe seis que los otros no citan, y viceversa. Puede deberse a que vieron fases o víctimas distintas. En todo caso, **el solapamiento con Google descansa en su palabra**.

Hay un cuarto clúster que conviene no confundir. `CL-CRI-1131`, que Trend Micro llama `SHADOW-AETHER-040`, ataca a organizaciones de México y otros países y sus operadores hablan español. **Ambos proveedores lo separan de éste.**

### 3.5 Veredicto

<!-- cti:table highlight="ALTA" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — como objetivo** | **BAJA** | `KJ-4` |
| **Relevancia para Chile — como modelo de ataque** | **ALTA** | `KJ-5` |
| **Relevancia para filiales y proveedores en Brasil** | **ALTA**, exposición directa | §E-2 |
| **Relevancia para Latinoamérica** | **MEDIA** | Sitios de apoyo en dos países; ninguna víctima financiera fuera de Brasil |
| **Fraude consumado** | **CONFIRMADO** por respuesta a incidentes | `KJ-1` |
| **Monto total** | **DESCONOCIDO** | `G-1` |
| **Expansión internacional** | **POSIBLE, no demostrada** | `KJ-6` |
| **Infraestructura** | **PARCIALMENTE ACTIVA** el 23-12-2026 | §X-2 |

---

# NIVEL ESTRATÉGICO

## E-1. El cambio que representa

<!-- cti:table highlight="institución" -->

| | Fraude bancario habitual en la región | Breeze Comet |
|---|---|---|
| A quién ataca | Al cliente | A la **institución** |
| Qué roba | Contraseña, tarjeta, código | El certificado que firma órdenes |
| Dónde se ve | En la sesión del cliente | En servidores internos y en la cola de pagos |
| Escala | Muchas víctimas, poco importe cada una | Una víctima, cientos de órdenes |
| Quién responde | Antifraude | **Seguridad y tesorería a la vez** |

**La última fila es la que suele fallar.** El equipo antifraude mira clientes y el de seguridad mira equipos. Una orden correcta, firmada con el certificado correcto y enviada desde el servidor correcto no pertenece a ninguno de los dos.

## E-2. Qué significa para Chile

**A favor de la calma.** Ninguna de las fuentes primarias menciona a Chile. El grupo ha invertido años en un sistema concreto, con palabras de búsqueda en portugués y formatos brasileños, y ese conocimiento no se exporta sin esfuerzo.

**En contra.** Las transferencias inmediatas y los pagos por interfaz también existen en Chile, y se apoyan en el mismo tipo de certificado. El precedente de julio demuestra que aquí el eslabón débil puede ser **la empresa que ordena los pagos**, que suele estar menos protegida que un banco.

| Si su organización… | Exposición |
|---|---|
| Tiene filial, procesador o proveedor de pagos en Brasil | **Directa** |
| Ordena pagos por interfaz con certificado propio | Por método, no por actor |
| Es un comercio con red accesible en tiendas | Por método: el aparato conectado sirve en cualquier país |
| Administra un sitio público municipal o regional | Como escondite de terceros |

## E-3. Decisiones

| # | Decisión | A quién | Coste | Qué detiene |
|---|---|---|---|---|
| **1** | **Inventario de certificados de pago**: dónde están, quién los lee, cuándo caducan | Seguridad · Tesorería | Bajo | Permite todo lo demás |
| **2** | **Separar quien firma de quien pide firmar.** El servicio de firma comprueba beneficiario, importe y frecuencia antes de firmar | Arquitectura · Pagos | Alto | El uso del certificado desde dentro |
| **3** | **Conciliación en minutos**: comparar órdenes emitidas con órdenes originadas en el sistema de negocio | Tesorería | Medio | Una orden sin origen se detecta en la primera, no en la número cien |
| **4** | **Control de acceso a la red en tiendas y sucursales** | Redes | Medio | El aparato conectado |
| **5** | **Confirmar por otro canal toda petición de soporte** que pida instalar algo | Mesa de ayuda | Bajo | Las llamadas y mensajes |
| **6** | **Inspeccionar descargas desde dominios de gobierno** como cualquier otra | Redes | Muy bajo | El escondite |

**Un control que parece suficiente y no lo es:** guardar la clave en un módulo de hardware. Impide llevársela, y es recomendable. Pero este grupo trabaja **desde dentro** y con cuentas válidas: puede pedir al módulo que firme. Sin la decisión 2, el módulo firmará.

---

# NIVEL OPERACIONAL

## O-1. Evolución

<!-- cti:timeline -->

| Fecha | Hecho | Fuente |
|---|---|---|
| 2023-09 | Inicio de actividad de *Plump Spider* | CrowdStrike, vía The Hacker News |
| 2024 | Primeras intrusiones investigadas. Contraseñas comunes, llamadas de falso soporte y programas comerciales de acceso remoto | Google |
| 2025 | **Aparatos conectados a redes de tiendas.** Contenedores maliciosos para robar secretos de nube | Google |
| 2025-06 | Empieza a usar sitios municipales brasileños comprometidos. Google sólo precisa «mediados de 2025» | Google |
| 2025-11 | Un falso soporte guía a la víctima por WhatsApp para ejecutar un programa de reconocimiento | Axur, vía The Hacker News |
| 2026-02 | Entrada mediante correo con un currículum | Unit 42, `CL-CRI-1163` |
| 2026-04 | Servidores JBoss y tareas delegadas a un agente de inteligencia artificial | Trend Micro, `SHADOW-AETHER-064` |
| 2026-09 | Google publica el perfil con el nombre Breeze Comet | Google |
| 2026-12-23 | **Un dominio de mando sigue resolviendo a su servidor** | Medición propia |

## O-2. Del acceso al dinero

<!-- cti:stages title="Los cuatro requisitos y la ventana de cobro" dwell="next" -->

| Etapa | Qué hace | Qué deja a la vista |
|---|---|---|
| **1 · Entrar** | Contraseñas comunes, falso soporte, servidor sin actualizar, currículum o aparato conectado | Instalación de acceso remoto; equipo desconocido en la red |
| **2 · Afianzarse** | Varias puertas traseras y una VPN legítima a la vez | Cuentas de servicio nuevas; regla de cortafuegos nueva |
| **3 · Buscar el certificado** | Rastrea ficheros, variables y sistemas de integración continua | **Lectura masiva de configuraciones con términos de pagos** |
| **4 · Entender el proceso** | Estudia cómo se aprueban las transferencias y qué revisa el antifraude | Consultas a bases de datos y documentos internos |
| **5 · Cobrar** | Dos oleadas de cientos de órdenes, en 24 a 48 horas | Órdenes sin operación de negocio que las origine |
| **6 · Borrar** | Elimina registros de eventos y sus propios directorios | El vacío en el registro |

**Las etapas 2 a 4 son la oportunidad.** Google insiste en que el grupo se beneficia de entornos con poca visibilidad.

## O-3. Sitios públicos como escondite

El grupo aloja programas en sitios de municipios y organismos locales, con nombres que imitan comprobantes de pago o documentos de la autoridad financiera. También los usa como intermediarios de mando. La ventaja es doble: el filtro de reputación confía en el dominio y la víctima también.

**La lectura de Google —posible expansión— compite con otra más simple.** Un sitio municipal mal mantenido sirve igual esté en Paraguay o en Ghana, y alojar algo allí no exige interés por ese país. Lo que decidiría entre ambas es ver **a quién** se dirigía lo alojado. Unos nombres de fichero en portugués señalan a víctimas brasileñas; el resto de los publicados no permite saberlo (`G-2`).

## O-4. ¿Tiene relación con el caso chileno?

<!-- cti:table highlight="Ninguno" -->

| Punto de comparación | Breeze Comet | Operación de `CTI-2026-076` |
|---|---|---|
| Idioma | Portugués | Español |
| Cómo llega al certificado | Intrusión en la red y búsqueda interna | Un fallo en la aplicación web |
| Herramientas | Programas compilados a medida | Scripts y bots de Telegram |
| Destino del dinero | No publicado | 44 empresas |
| Indicadores en común | **Ninguno**, con ninguna de las cuatro publicaciones | **Ninguno** |

**No hay relación demostrada. Lo que comparten es la idea**, y eso es más inquietante que un parentesco: dos grupos llegaron a ella por separado.

**Pre-mortem.** Si este análisis se equivoca, será probablemente porque: **(1)** los cuatro nombres describen a grupos distintos y el perfil mezcla conductas; **(2)** la expansión ya había empezado y los sitios de Paraguay y Venezuela eran su primera fase; o **(3)** el caso de las 24 a 48 horas es excepcional y suele permanecer mucho más tiempo antes de cobrar.

---

# NIVEL TÁCTICO

## T-1. Herramientas

<!-- cti:table highlight="Google" -->

| Nombre | Lenguaje | Función | Fuente |
|---|---|---|---|
| **COBALTSPIN** | Rust | Túnel inverso por WebSocket hacia la red financiera. No deja persistencia, a propósito | Google |
| **REALBREEZE** | No publicado | Fuerza bruta contra el directorio | Google |
| **LIGHTPAINT** | Java | Instala una VPN legítima, SoftEther, y abre el cortafuegos | Google |
| **MILDFROST** | Java | Recibe órdenes por DNS. Vía de reserva | Google |
| **KICKPLATE** | Nim | Se hace pasar por la herramienta de actualización de Windows | Google |
| **BOATBEAM** | Go | Falso servidor web en el puerto 443. Sólo responde a una cookie concreta | Google |
| **POW** | JSP y Python | Túnel dentro de peticiones web, con cabeceras propias | Trend Micro |
| **SockTz** | Go | Túnel inverso; la versión 9 añade ejecución de órdenes | Trend Micro y Unit 42 |

A ellas se suman programas públicos: XWorm, Impacket, Netcat, Chisel, ADRecon y AnyDesk. **Tantas puertas traseras y túneles para un mismo objetivo** indican que cuenta con perder alguna: expulsarlo exige encontrar todas antes de actuar.

## T-2. Mapa MITRE ATT&CK

**[G]** Google; **[T]** Trend Micro, `SHADOW-AETHER-064`; **[U]** Unit 42, `CL-CRI-1163`.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Desarrollo de recursos | T1588.007 | Obtain Capabilities: Artificial Intelligence | Programas de reconocimiento y despliegue generados con modelos de lenguaje [G][T][U] |
| Desarrollo de recursos | T1584.006 | Compromise Infrastructure: Web Services | Sitios municipales y un WordPress usados como alojamiento y relé [G][T][U] |
| Acceso inicial | T1200 | Hardware Additions | Aparatos conectados a redes de tiendas [G] |
| Acceso inicial | T1566.004 | Phishing: Spearphishing Voice | Falso soporte que pide instalar acceso remoto [G] |
| Acceso inicial | T1566.001 | Phishing: Spearphishing Attachment | Correo con un currículum [U] |
| Acceso inicial | T1190 | Exploit Public-Facing Application | Servidores JBoss sin actualizar [T] |
| Ejecución | T1059.001 | Command and Scripting Interpreter: PowerShell | Herramientas ejecutadas en memoria [G] |
| Ejecución | T1610 | Deploy Container | Contenedores maliciosos en Kubernetes para robar secretos [G] |
| Persistencia | T1136.002 | Create Account: Domain Account | Cuentas `svcbackup` y `svcmon` [T] |
| Persistencia | T1547.009 | Boot or Logon Autostart Execution: Shortcut Modification | Accesos directos en carpetas de inicio [G] |
| Persistencia | T1053.005 | Scheduled Task/Job: Scheduled Task | Tareas que se ejecutan como sistema [G] |
| Degradación de defensas | T1484.001 | Domain or Tenant Policy Modification: Group Policy Modification | Retira a los administradores de una restricción de inicio de sesión [T] |
| Degradación de defensas | T1685 | Disable or Modify Tools | Desactiva la protección en tiempo real de Windows Defender [G] |
| Degradación de defensas | T1686 | Disable or Modify System Firewall | Regla que admite todo el tráfico de la VPN [G] |
| Degradación de defensas | T1685.005 | Disable or Modify Tools: Clear Windows Event Logs | Borra registros, incluido el de VPN [G] |
| Sigilo | T1036.005 | Masquerading: Match Legitimate Resource Name or Location | KICKPLATE y BOATBEAM imitan componentes de Microsoft [G] |
| Acceso a credenciales | T1110.003 | Brute Force: Password Spraying | Contra accesos externos y por SSH [G][T] |
| Acceso a credenciales | T1552.004 | Unsecured Credentials: Private Keys | **Búsqueda de certificados y claves de pago** [G] |
| Acceso a credenciales | T1552.001 | Unsecured Credentials: Credentials In Files | Secretos en integración continua y configuración [G][T] |
| Descubrimiento | T1046 | Network Service Discovery | Exploración de recursos compartidos internos [G][T] |
| Movimiento lateral | T1021.001 | Remote Services: Remote Desktop Protocol | Con cuentas de servicio robadas [G] |
| Movimiento lateral | T1021.002 | Remote Services: SMB/Windows Admin Shares | Ejecución de órdenes por recursos compartidos [G][T] |
| Movimiento lateral | T1550.002 | Use Alternate Authentication Material: Pass the Hash | Con hashes robados, para desplegar puertas traseras [T] |
| Mando y control | T1090 | Proxy | COBALTSPIN, POW y SockTz [G][T][U] |
| Mando y control | T1071.004 | Application Layer Protocol: DNS | MILDFROST [G] |
| Mando y control | T1219 | Remote Access Tools | AnyDesk y otros comerciales [G] |
| Exfiltración | T1567 | Exfiltration Over Web Service | Secretos pegados en un bloc de notas público [G] |
| Impacto | T1657 | Financial Theft | Cientos de transferencias fraudulentas [G] |

---

# NIVEL TÉCNICO

## X-1. El certificado como objetivo

En la autenticación mutua, el servicio de pagos comprueba quién llama por el certificado que presenta. **Comprueba posesión, no intención.** Quien dispone de la clave es la institución a todos los efectos, y la orden que envía es indistinguible de una auténtica en el protocolo.

De ahí que haya tres preguntas distintas, que suelen darse por una:

| Pregunta | Control | ¿Frena a Breeze Comet? |
|---|---|---|
| ¿Puede copiarse la clave? | Módulo de hardware | Sólo el robo de la clave |
| ¿Desde dónde puede usarse? | Restricción por origen | No, si opera desde el servidor autorizado |
| **¿Qué se permite firmar?** | Reglas de negocio en el servicio de firma, y conciliación | **Sí** |

## X-2. Estado de la infraestructura el 23-12-2026

Medición propia por DNS y encaminamiento. Los tres servidores y los dos dominios proceden de Trend Micro y pertenecen a `SHADOW-AETHER-064`.

| Objeto | Estado |
|---|---|
| `cloudservbr[.]com` | **Resuelve a `209.99.185[.]221`, el mismo servidor que Trend Micro publicó en mayo.** Siete meses después, la pareja sigue intacta |
| `infra-telemetry[.]com` | Resuelve a través de Cloudflare: oculta su origen |
| `209.99.185[.]221` y `209.99.185[.]223` | Prefijo anunciado por el AS 402253 |
| `167.148.195[.]53` | Prefijo anunciado por el AS 207043 |

**Que un dominio conserve su servidor tras publicarse no prueba que siga en uso**, pero lo hace bloqueable con provecho.

## X-3. Lógica de detección

<!-- cti:detections -->

**D-1 · CRÍTICO — Orden de pago sin origen**

```
ordenes_enviadas LEFT JOIN operaciones_negocio ON id_operacion
WHERE operaciones_negocio.id IS NULL
ALERTA en la primera; RETENER a partir de la tercera en 10 min
```

→ Es el único control que no depende de cómo entró.

**D-2 · CRÍTICO — Búsqueda de material de pagos**

```
file.read.count > 200 en 10 min AND process NOT IN (<copia, antivirus, indexador>)
AND file.extension IN ("pfx","p12","pem","key","jks","env","yaml","properties")
```

→ Completar con líneas de órdenes que contengan `boleto`, `cnab` o `remessa`; en Chile, los términos equivalentes del sistema propio.

**D-3 · ALTO — VPN que nadie instaló**

```
process.name IN ("vpnclient.exe","vpnserver.exe","vpnbridge.exe") AND host NOT IN (<autorizados>)
OR firewall.rule.added AND rule.action == "allow" AND rule.program CONTAINS "vpn"
```

→ SoftEther es legítimo. La alerta es su presencia sin inventario.

**D-4 · ALTO — Cuentas de servicio nuevas con privilegios**

```
event.id == 4720 AND user.name MATCHES "svc(backup|mon).*"
OR event.id IN (4728, 4732) AND el miembro se creó hace menos de 24 h
```

→ Verificar con el equipo de directorio en minutos.

**D-5 · MEDIO — Cabeceras del túnel POW**

```
http.request.method == "POST" AND http.request.headers CONTAINS_ALL ("X-Act","X-Sid")
AND url.path ENDS_WITH ".jsp"
```

→ Muy específica. Coste casi nulo en un proxy inverso.

**D-6 · MEDIO — Descarga ejecutable desde un sitio de gobierno**

```
url.domain MATCHES "\.(gov|gob|go)\.[a-z]{2}$" OR url.domain ENDS_WITH ".gob.cl"
AND file.extension IN ("exe","zip","msi","jar","bat")
```

→ No bloquear el dominio. Analizar el fichero.

> ⬛ **Son plantillas sin probar contra muestras.** Google publica reglas propias en su análisis; conviene tomarlas de la fuente.

---

## 14. Brechas de inteligencia y requisitos de colección

| Id | Brecha | Efecto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | Monto total robado y número de víctimas | No se puede dimensionar | Autoridad brasileña, o nuevas publicaciones | Media |
| **G-2** | A quién se dirigía lo alojado en Paraguay y Venezuela | `KJ-6` | Análisis de los ficheros alojados | **Alta** |
| **G-3** | Identidad de los miembros | — | Investigación penal | Baja |
| **G-4** | Si los cuatro nombres son un grupo | `KJ-7` | Leer CrowdStrike y Axur en original; nuevos cruces | Alta |
| **G-5** | Qué proveedores brasileños atienden a organizaciones chilenas | §E-2 no se puede cuantificar | Consulta interna de terceros | **Alta** |

**Disparadores de reevaluación.** `I-1`: víctima financiera fuera de Brasil. `I-2`: sitio público chileno en sus indicadores. `I-3`: detenciones. `I-4`: un proveedor fusiona o separa los nombres. `I-5`: `cloudservbr[.]com` cambia de servidor.

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `cloudservbr[.]com` | Mando de `SHADOW-AETHER-064`. **Activo en DNS el 23-12-2026** | Alta | 90 días | Bloqueo y retrohunt desde 2026-02-01 |
| domain | `infra-telemetry[.]com` | Mando de `SHADOW-AETHER-064`. Tras Cloudflare: bloquear el nombre, no la dirección | Alta | 90 días | Bloqueo y retrohunt desde 2026-02-01 |
| ipv4 | `209.99.185[.]221` | Mando de `SHADOW-AETHER-064` | Alta | 60 días | Bloqueo y retrohunt desde 2026-02-01 |
| ipv4 | `209.99.185[.]223` | Mando de `SHADOW-AETHER-064` | Media | 60 días | Bloqueo y retrohunt desde 2026-02-01 |
| ipv4 | `167.148.195[.]53` | Alojó SockTz y cientos de scripts. **Citado por Trend Micro y Unit 42** | Alta | 60 días | Bloqueo y retrohunt desde 2026-02-01 |
| sha256 | `3b22605244dbace8f0c07c2c599f88c4b831bb07e9998b869a5da2759d27ceec` | COBALTSPIN | Alta | — | Bloqueo y retrohunt |
| sha256 | `2214907e696bad85bde1d90c943ef66e413d7a5c6d7596ced25b74441200439a` | REALBREEZE | Alta | — | Bloqueo y retrohunt |
| sha256 | `c0db6ddd6222d02ad7490399d33c61ded0076f0037409dc8498924458646d78a` | MILDFROST | Alta | — | Bloqueo y retrohunt |
| sha256 | `6d4012e0dd3b56a3e52857734fa0d582cdf3c56f0e5decc8005c882d1d1c6ceb` | BOATBEAM | Alta | — | Bloqueo y retrohunt |
| sha256 | `f139b4ca15feffb7a6633ec1a431c5c604b397576b56b5c863ae8fe4fa14db4f` | KICKPLATE | Alta | — | Bloqueo y retrohunt |
| sha256 | `51fdd83b3737add7f3832bd0ad0b56863c0a8f7cf9bcc16fd787d1ae4b403ce6` | XWorm usado por el grupo | Alta | — | Bloqueo y retrohunt |
| sha256 | `d2aa40cc53b40c6e76ac0677c4a54387b3f27ee94c85d9b2c3a3d66aeef92a66` | XWorm usado por el grupo | Alta | — | Bloqueo y retrohunt |
| sha256 | `447e3a131e62bd33b1297739a7b959a92358a97f58554469044636a3c4f244e8` | XWorm usado por el grupo | Alta | — | Bloqueo y retrohunt |
| sha256 | `a38b2cf8beff32a276eed8783723ecf8cc53d7dc88669e1b998dddc4db6fe996` | Muestra de `CL-CRI-1163`. Unit 42 no indica a qué programa corresponde | Media | — | Bloqueo y retrohunt |
| sha256 | `87bf8bc8b4a2cf34f0af1afe161f123a3d200e77f6c6f41b81bf6ae66ee172ec` | Muestra de `CL-CRI-1163`. Unit 42 no indica a qué programa corresponde | Media | — | Bloqueo y retrohunt |
| filename | `socktz_v9.exe` | Versión 9 de SockTz | Media | 90 días | Detección por contexto |
| filename | `ComprovantePDF.exe` | Señuelo de comprobante de pago | Media | 90 días | Detección por contexto |
| filename | `COAF-POLICIAFEDERAL.exe` | Señuelo que imita a la autoridad brasileña | Alta | 90 días | Bloqueo por nombre en pasarela de correo y web |
| artefacto | Cuentas `svcbackup` y `svcmon` | Creadas en el directorio por `SHADOW-AETHER-064`. **Nombres verosímiles**: comprobar antes de actuar | Media | 180 días | Búsqueda en el directorio |
| artefacto | Cabeceras `X-Act`, `X-Sid`, `X-Host` y `X-Port` juntas | Túnel POW | Alta | 180 días | Detección en proxy inverso |
| herramienta | SoftEther VPN | Producto legítimo que instala LIGHTPAINT | Alta | — | Inventario. NUNCA bloqueo automático |
| herramienta | AnyDesk | Producto legítimo usado tras el falso soporte | Alta | — | Inventario. NUNCA bloqueo automático |
| servicio | `dontpad[.]com` | Bloc de notas público usado para sacar secretos | Alta | — | Alerta desde servidores. NUNCA bloqueo automático en listas compartidas |

## Anexo B — Fuentes y valoración

| Fuente | Disciplina | Fiab. | Cred. | Notas |
|---|---|---|---|---|
| **Google Threat Intelligence y Mandiant**, sobre Breeze Comet, https://cloud.google.com/blog/topics/threat-intelligence/financially-motivated-threat-actor-breeze-comet-targets-brazil/ | OSINT comercial · respuesta a incidentes | **A** | **2** | Leída en original. Base del perfil |
| **Trend Micro**, «Vibe Hacking», mayo de 2026, https://www.trendmicro.com/en_us/research/26/e/vibe-hacking-two-ai-augmented-campaigns-target-government-and-financial-sectors-in-latin-america.html | OSINT comercial · TECHINT | **B** | **2** | Leída en original. **La lista completa de indicadores que enlaza no estaba disponible**: se usan los del cuerpo |
| **Unit 42**, sobre uso de inteligencia artificial contra organizaciones latinoamericanas, 03-09-2026 | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Sólo se usa `CL-CRI-1163` |
| **The Hacker News**, https://thehackernews.com/2026/09/breeze-comet-executes-hundreds-of.html | OSINT | **B** | **3** | Única base para unir `CL-CRI-1163` y para lo que dicen CrowdStrike y Axur |
| **Medición propia**, DNS y encaminamiento, 23-12-2026 | Propia | **A** | **1** | Base de §X-2 |
| **Comparación propia** de indicadores entre las publicaciones, 23-12-2026 | Propia | **A** | **2** | Direcciones, dominios y hashes. Base de §3.4 y §O-4 |

## Anexo C — Lo que no se publica, y por qué

- **Los sitios gubernamentales comprometidos**, de seis países. Son víctimas y prestan servicio. Un bloqueo por dominio castigaría a sus ciudadanos.
- **Los indicadores de `CL-CRI-1131` y `SHADOW-AETHER-040`**, que figuran en las mismas páginas. Pertenecen a otro actor.
- **Las reglas de Google.** Se remite a la fuente, que las mantiene.

## Anexo D — Tres palabras que no significan lo mismo

Los perfiles regionales suelen presentar como sinónimos los nombres de distintos proveedores. Conviene separar:

| Palabra | Qué afirma | Qué permite hacer |
|---|---|---|
| **«Antes llamado»** | El mismo proveedor renombró al mismo grupo | Tratar los nombres como uno |
| **«Se solapa con»** | Hay elementos comunes; no se afirma identidad | Usar los indicadores de ambos **diciendo de quién son** |
| **«También conocido como»** | Identidad. Suele añadirla la prensa | Buscar quién la demostró. A menudo, nadie |

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.0** | **2026-12-23** | Primera emisión. Ocho juicios sobre un grupo que ordena pagos desde dentro de instituciones brasileñas. Separa los cuatro nombres publicados por la fuerza de lo que los une, comprueba que no comparte indicadores con el caso chileno de `CTI-2026-076` y mide que uno de sus dominios conserva el servidor publicado siete meses antes | Célula CTI |

*Fin de `CTI-2026-078` v1.0. `TLP:CLEAR` · `PAP:WHITE`.*
