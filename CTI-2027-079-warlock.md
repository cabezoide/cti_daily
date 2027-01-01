---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2027-079"
version: "1.0"
tipo: "Perfil de operación de extorsión"
foco_regional: "Países de habla hispana y portuguesa, con Latinoamérica incluida · ninguna víctima chilena conocida · SharePoint sin soporte expuesto en Chile, medido"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "Warlock · Storm-2603 · GOLD SALEM · Longlegs"
fecha: "2027-01-01"
caduca: "2027-05-01"
distribucion: "Symantec, Check Point y Microsoft se leyeron en original; Sophos y CISA, mediante lectura asistida, y se dice. Symantec no nombra a las víctimas ni sus países. La exposición chilena, el censo de reclamaciones y el estado del dominio de mando son medición propia del 01-01-2027. Las organizaciones con SharePoint expuesto NO se identifican."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2027-079
## Warlock sigue entrando por SharePoint un año después, y ahora golpea a países de habla hispana y portuguesa
### En un operador de infraestructura crítica tardó nueve días en pasar de la primera puerta trasera al cifrado de al menos 33 equipos

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2027-079` |
| Versión | **1.0 — 2027-01-01** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión |
| Actor | **Warlock**, programa de cifrado y marca. Quien lo opera se llama `Storm-2603` para Microsoft, GOLD SALEM para Sophos y Longlegs para Symantec |
| Lo que la distingue | **Roba las claves con que SharePoint firma sus datos.** Quien las tiene sigue entrando aunque el servidor se actualice después |
| Foco regional | **Al menos cuatro víctimas recientes** en países de habla hispana y portuguesa de Europa, África y Latinoamérica. Chile: ninguna conocida |
| Horizonte | Actividad desde marzo de 2025. **Último ataque documentado, 31-07-2026** |
| Caducidad | **2027-05-01 (120 días)** |
| Origen de los datos | Symantec (01-10-2026), Microsoft (07-2025 y 06-2026), Check Point (07-2025), Sophos (2025) y CISA (07-2026); medición propia de exposición, censo, hashes y dominios |
| Relación con otros informes | `CTI-2026-015`: Qilin usa el mismo tipo de programa para cegar la defensa. `CTI-2026-061`: DragonForce aprovecha el mismo controlador vulnerable, `CVE-2025-1055`. `CTI-2026-077`: otra marca que trae su propio controlador |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **Warlock ha atacado al menos a cuatro organizaciones de habla hispana o portuguesa en unos dos meses de 2026.** Son una empresa de agua, un proveedor de telecomunicaciones, un gobierno regional y una universidad, repartidos entre Europa, África y Latinoamérica. Valoramos **casi con certeza** *(≥99 %)* que los ataques ocurrieron. **Confianza: moderada**, porque hay una sola fuente primaria y no nombra países. *Base:* §O-1, Symantec. *Consecuencia:* servicios básicos, administración regional y universidades deben considerarse dentro de su campo de acción.

**KJ-2.** **La concentración en estos idiomas se explica mejor por oportunidad que por encargo.** Busca servidores SharePoint expuestos y sin actualizar, y antes golpeó en Estados Unidos, Japón, Rusia o Taiwán. Symantec deja abiertas las dos lecturas. Valoramos **probable** *(55–80 %)* que elija por vulnerabilidad y no por país. **Confianza: baja.** *Base:* §E-1. *Consecuencia:* lo que decide si una organización chilena es objetivo es **tener un SharePoint propio accesible desde internet**, no su sector ni su tamaño.

**KJ-3.** **Actualizar SharePoint no expulsa a Warlock si ya robó las claves del servidor.** Con ellas fabrica peticiones que el servidor acepta como auténticas. Valoramos **casi con certeza** *(≥99 %)* que el acceso sobrevive al parche mientras no se cambien. **Confianza: alta**, porque lo describen Symantec y Microsoft y lo recoge CISA en su guía. *Base:* §X-1. *Consecuencia:* el orden es **parchear, buscar y limpiar la intrusión, y después rotar las claves**. Rotarlas con el intruso dentro le entrega las nuevas.

**KJ-4.** **El SharePoint expuesto en Chile es poco y casi todo es irreparable con un parche.** De 22 respuestas observadas fuera de la red de Microsoft, 21 son de las versiones 2007, 2010 y 2013, que ya no reciben correcciones. Valoramos **muy probable** *(80–95 %)* que la mayoría no pueda protegerse actualizando sin cambiar de versión. **Confianza: moderada**: es lo que declara cada servidor, y no se probó ninguno. *Base:* §X-2, medición propia. *Consecuencia:* para esos servidores la decisión no es parchear, es **retirarlos de internet**.

**KJ-5.** **Warlock deja unos nueve días para detectarlo, y sólo unas dos horas al final.** En el caso documentado la primera puerta trasera es del 22-07-2026 y el cifrado del 31-07-2026. La herramienta que apaga la defensa llegó a 40 equipos en unas dos horas. Valoramos **probable** *(55–80 %)* que otros ataques suyos ofrezcan también días de margen. **Confianza: baja**, porque el plazo procede de un único caso. *Base:* §O-2. *Consecuencia:* hay que vigilar la carpeta de plantillas de SharePoint y las cuentas nuevas, no esperar al cifrado.

**KJ-6.** **Su base en China es una valoración de Microsoft con confianza moderada, no un hecho establecido.** Sophos examinó casos propios y declaró que no tenía pruebas suficientes para corroborarla. Symantec sí lo une a grupos de ese origen. Valoramos **probable** *(55–80 %)* que tenga miembros en China. **Confianza: baja**, y no hay evidencia pública de dirección estatal. *Base:* §E-2. *Consecuencia:* debe tratarse como extorsión, con plan de recuperación, sin descartar que además se lleven información.

**KJ-7.** **Warlock atacó en 2026 mientras su escaparate público seguía quieto.** El censo suma 78 reclamaciones, todas entre junio y noviembre de 2025, y ninguna posterior al 06-11-2025. Valoramos **muy probable** *(80–95 %)* que su actividad real esté subestimada por quien sólo mire sitios de filtración. **Confianza: moderada**, porque también puede fallar la recogida del censo. *Base:* §O-3, medición propia. *Consecuencia:* la ausencia de reclamaciones chilenas **no indica ausencia de ataques**.

**KJ-8.** **El dominio de mando más citado de Warlock ya no puede atribuirse al grupo.** Fue registrado de nuevo el 19-05-2026 y hoy apunta a un servidor de Japón que responde en cientos de puertos. Valoramos **muy probable** *(80–95 %)* que lo tenga un tercero. **Confianza: moderada.** *Base:* §X-3, medición propia. *Consecuencia:* una conexión a ese dominio es grave si es **anterior a mayo de 2026**; una posterior exige investigar el equipo, pero no prueba control del grupo.

> **Qué cambiaría estos juicios.** Cuatro hechos: **(1)** que Symantec o una víctima identifique un país latinoamericano; **(2)** una víctima chilena; **(3)** una reclamación nueva en su sitio, que rompería el silencio de `KJ-7`; **(4)** una acusación judicial o un segundo proveedor con pruebas propias sobre el origen.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

Warlock se hizo conocido en julio de 2025, cuando explotó fallos de SharePoint que aún no tenían corrección. Un año después sigue usando la misma puerta. **Entre julio y septiembre de 2026 atacó al menos a cuatro organizaciones de países de habla hispana y portuguesa**, dos de ellas de servicios básicos.

Su método es metódico. Instala una página oculta en el servidor, copia las claves internas de SharePoint y con ellas vuelve a entrar cuando quiere. Después crea cuentas con nombres que parecen propios del producto, abre un túnel con un editor de programación firmado por Microsoft y recorre la red. Cuando está listo apaga la protección de decenas de equipos en unas dos horas y **deja que el propio dominio de Windows reparta el programa de cifrado**.

Hay dos ideas equivocadas que conviene evitar. La primera, que basta con actualizar: quien ya robó las claves conserva el acceso. La segunda, que el grupo está parado porque su sitio no publica nada desde noviembre de 2025: los ataques conocidos son posteriores.

**En Chile no se conoce ninguna víctima.** Lo que sí hay son servidores viejos a la vista. De 22 respuestas de SharePoint observadas desde internet, 21 corresponden a versiones que ya no reciben correcciones. Son pocas, y por eso el problema es abordable: se trata de retirarlas, no de un programa de años.

<!-- cti:cards -->

| Decisión que se pide | Por qué | Plazo |
|---|---|---|
| **Saber si la organización tiene un SharePoint propio accesible desde internet, y de qué versión** | Es la condición que convierte en objetivo (`KJ-2`) | `7 días` |
| **Retirar de internet las versiones 2007, 2010 y 2013** | No hay parche que las proteja (`KJ-4`) | `15 días` |
| **En las versiones vigentes: parchear, buscar intrusión y rotar las claves, en ese orden** | El parche solo no expulsa a nadie (`KJ-3`) | `15 días` |

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde

1. ¿Quién es Warlock y por qué importa ahora a la región? §E-1 y §O-1.
2. ¿Está expuesto Chile? §X-2.
3. ¿Qué medidas lo detienen y cuáles sólo lo parecen? §E-3.

### 3.2 Qué no responde

- **No dice en qué países están las cuatro víctimas.** Symantec no lo publica (`G-1`).
- **No afirma que los servidores chilenos sean vulnerables ni que estén comprometidos.** Se leyó la versión que declaran; no se probó nada.
- **No identifica a los dueños de esos servidores.** Se dan cifras agregadas.
- **No valora si pagar sirve.** Ninguna fuente leída analiza el descifrador (`G-4`).

### 3.3 Fuentes

| Fuente | Qué aporta | Límite |
|---|---|---|
| **Symantec**, 01-10-2026 | Las cuatro víctimas recientes y una intrusión completa, hora a hora | No nombra países. No confirma el fallo de entrada: dice «probablemente» |
| **Microsoft**, 07-2025 | El nombre `Storm-2603`, la atribución y los primeros indicadores | Tiene año y medio |
| **Microsoft**, 06-2026 | Un caso en que dos intrusos distintos coincidieron en la misma red | El resumen público no trae indicadores |
| **Check Point**, 07-2025 | El programa de control propio y un caso latinoamericano anterior | **Lista sus hashes sin decir qué es cada uno** |
| **Sophos**, 2025 | Varios incidentes de 2025 y duda expresa sobre el origen | Lectura asistida, parte de ella resumida |
| **CISA**, 07-2026 | Fallos nuevos de SharePoint y orden de las medidas | No menciona a Warlock |

### 3.4 Dos contradicciones entre proveedores

**Qué es propio del grupo.** En junio de 2026 Microsoft encontró en una misma red la carga lateral de bibliotecas y puertas traseras a medida, y las asignó a un **segundo intruso** porque son técnicas «no asociadas con Storm-2603». Otros dos proveedores dicen lo contrario:

<!-- cti:table highlight="Sí" -->

| Técnica | Check Point, 2025 | Symantec, 2026 | Microsoft, 2026 |
|---|---|---|---|
| Carga lateral de bibliotecas | **Sí**, para lanzar el cifrado | **Sí**, desde el servidor SharePoint | No asociada al grupo |
| Puerta trasera a medida | **Sí**, el programa que llama AK47 C2 | No la describe | No asociada al grupo |

Microsoft puede tener pruebas que no publica. Pero **con lo que es público, ese criterio no basta para separar a dos actores**: quien lo aplique en un incidente propio puede dar por ajena una parte de la intrusión de Warlock y dejarla sin limpiar.

**De quién es la actividad.** Microsoft no encontró vínculos con otros actores chinos conocidos. Symantec sí lo enlaza con `CL-CRI-1040`, CamoFei y ChamelGang. §E-2 lo desarrolla.

### 3.5 Veredicto

<!-- cti:table highlight="ALTA" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — victimología** | **NINGUNA conocida** | `KJ-7` |
| **Relevancia para Chile — exposición** | **ALTA** para quien tenga SharePoint propio en internet; nula para quien sólo use el de Microsoft 365 | `KJ-4` |
| **Relevancia para Latinoamérica** | **ALTA** | `KJ-1` |
| **Ataque «exclusivo» a hispanohablantes y lusófonos** | **NO SOSTENIDO.** Lo dice un medio secundario; Symantec habla de concentración | `KJ-2` |
| **Origen en China** | **PROBABLE, disputado** | `KJ-6` |
| **Dirección estatal** | **SIN EVIDENCIA pública** | `KJ-6` |
| **Actividad** | **EN CURSO hasta el verano de 2026**; sin casos públicos posteriores | `KJ-7` |

---

# NIVEL ESTRATÉGICO

## E-1. ¿Por qué estos países?

<!-- cti:cards -->

| Hipótesis | Argumento | Etiqueta |
|---|---|---|
| **H1 — Oportunidad** | Entra por servidores expuestos sin actualizar. Sus 78 reclamaciones de 2025 cubren 34 países | `Probable · 55–80 %` |
| **H2 — Encargo o preferencia** | Cuatro víctimas seguidas con idiomas afines, dos de ellas de servicios críticos | `Poco probable · 20–45 %` |

Cuatro casos son muy pocos para distinguirlas. Además son los casos **que Symantec pudo ver**: su clientela y su telemetría influyen en el resultado. Hay un precedente regional: Check Point encontró material de un ataque de abril de 2025 contra una organización latinoamericana, subido a un servicio público con el nombre `Evidencia.rar`.

**Para quien defiende, las dos hipótesis llevan a la misma medida**: no tener un SharePoint sin soporte a la vista.

## E-2. El origen, y quién lo sostiene

<!-- cti:table highlight="moderada" -->

| Proveedor | Qué dice | Con qué fuerza |
|---|---|---|
| **Microsoft** | Actor con base en China. Sin vínculos con otros actores chinos conocidos | Confianza **moderada** |
| **Symantec** | Actor de nexo chino, unido a grupos anteriores | Lo afirma sin dar grado |
| **Check Point** | Lo estudia junto a grupos chinos; el controlador que usa es de una empresa china | No atribuye por su cuenta |
| **Sophos** | **Pruebas insuficientes para corroborarlo** | Duda expresa |

Que use un controlador de un fabricante chino no prueba el origen: cualquiera puede descargarlo. **No hay acusación judicial ni declaración de ningún gobierno** en lo que se ha podido leer.

## E-3. Decisiones

| # | Decisión | A quién | Coste | Contra qué |
|---|---|---|---|---|
| **1** | **Retirar de internet todo SharePoint 2007, 2010 o 2013** | Infraestructura | Medio | La entrada. No hay parche posible |
| **2** | **Poner las versiones vigentes detrás de un acceso con autenticación previa** | Redes | Medio | La entrada, también con fallos futuros |
| **3** | **Parchear, buscar la intrusión y después rotar las claves de máquina** | Plataforma · Seguridad | Bajo | El regreso con claves robadas |
| **4** | **Activar la inspección de contenido de peticiones (AMSI) en modo completo** | Plataforma | Bajo | La explotación del fallo |
| **5** | **Bloquear el túnel de VS Code donde nadie programa** | Ingeniería de puesto | Bajo | El acceso remoto encubierto |
| **6** | **Activar la lista de controladores vulnerables de Windows** | Ingeniería de puesto | Bajo | El apagado de la defensa |
| **7** | **Alertar de cualquier ejecutable nuevo en la carpeta compartida SYSVOL** | Seguridad | Bajo | El reparto del cifrado |
| **8** | **Mantener una copia de seguridad fuera del dominio** | Operaciones | Medio | El daño, si falla lo anterior |

**La 1 y la 2 quitan la puerta; la 7 es la última oportunidad.** Las organizaciones que sólo usan SharePoint en Microsoft 365 no tienen este problema: los fallos afectan a las instalaciones propias.

**Una fecha que revisar.** El soporte extendido de SharePoint 2016 y 2019 terminó el 14-07-2026, el mismo día en que CISA publicó su aviso. CISA los cuenta entre las versiones afectadas que tienen corrección. Quien los use debe confirmar con Microsoft si recibirá las siguientes: **la única versión instalable con soporte pleno es la de suscripción**.

---

# NIVEL OPERACIONAL

## O-1. Lo que se sabe de las víctimas recientes

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `4` | Organizaciones atacadas, como mínimo, en unos dos meses | Agua, telecomunicaciones, gobierno regional y universidad |
| `3` | Continentes | Europa, África y Latinoamérica. **Sin reparto publicado** |
| `40` | Equipos a los que llegó la herramienta que apaga la defensa, como mínimo | Un solo operador de infraestructura crítica, en unas dos horas |
| `33` | Equipos cifrados, como mínimo | El mismo caso |
| `0` | Víctimas chilenas conocidas | Fuentes leídas y censo propio |

## O-2. Nueve días, paso a paso

La intrusión que documenta Symantec en un operador de infraestructura crítica:

<!-- cti:timeline -->

| Fecha | Hecho | Fuente |
|---|---|---|
| 2026-07-22 | **Primera puerta trasera** en la carpeta de plantillas de SharePoint. Ese mismo día CISA incorporó `CVE-2026-50522` a su lista de fallos explotados; **nada demuestra que fuera el usado** | Symantec · CISA |
| 2026-07-24 | Reconocimiento desde un segundo servidor y primeros programas cargados con ejecutables legítimos | Symantec |
| 2026-07-27 | Prueba de que el servidor ejecuta sus órdenes, contra un servicio público de verificación | Symantec |
| 2026-07-28 | **Uso de las claves robadas** para ejecutar código. Descarga tres paquetes en noventa minutos | Symantec |
| 2026-07-28 y 29 | Añade la cuenta `SPSEPRDSetup` a los administradores de tres equipos, instala el túnel de VS Code y recorre la red | Symantec |
| 2026-07-30 | Casi sin actividad | Symantec |
| 2026-07-31 | **De madrugada apaga la defensa y cifra**, repartiendo el programa por SYSVOL | Symantec |

**Las dos mejores ocasiones para verlo fueron el 22 y el 28.** Un fichero nuevo en una carpeta que casi nunca cambia, y una cuenta de dominio que aparece como administradora en tres equipos en unas horas. Ninguna de las dos exige una herramienta especial.

## O-3. Su escaparate no mide su actividad

<!-- cti:table highlight="2025" -->

| Mes en que se observó | Reclamaciones |
|---|---|
| Junio de **2025** | 19 |
| Agosto de **2025** | 31 |
| Septiembre de **2025** | 11 |
| Noviembre de **2025** | 17 |
| Diciembre de 2025 a diciembre de 2026 | **0** |

Publica por lotes, de modo que los meses vacíos no son pausas. Pero trece meses sin una sola entrada, con cuatro ataques confirmados dentro, sí dicen algo: **o las víctimas pagan antes, o el grupo ya no publica, o el sitio ha cambiado y el censo no lo sigue** (`G-3`).

Del conjunto, sólo dos entradas figuran con país latinoamericano: una de Ecuador y otra de Bolivia. Diez no declaran país. Otra figura como española y su dominio es portugués. Se buscó Chile por país, por dominio y por texto, sin resultado. Sophos advierte además de que las cifras de datos vendidos que publica el grupo son probablemente exageradas o inventadas.

---

# NIVEL TÁCTICO

## T-1. Cómo avanza

<!-- cti:stages title="De SharePoint al cifrado de la red" dwell="next" -->

| Etapa | Qué hace | Dónde se ve |
|---|---|---|
| **1 · Entrada** | Explota un fallo de SharePoint y deja una página oculta en varias carpetas de versión a la vez | **Fichero `.aspx` nuevo en `LAYOUTS`** |
| **2 · Claves** | Copia las claves de máquina y firma con ellas sus peticiones | `w3wp.exe` lanza `cmd.exe` o PowerShell |
| **3 · Programas** | Los carga con ejecutables legítimos y los baja de servicios de almacenamiento públicos | `msiexec` con una dirección de internet |
| **4 · Permanencia** | Cuenta con nombre de producto, añadida a administradores. Túnel de VS Code como servicio | Cambios de grupo local · `code-insiders.exe` en un servidor |
| **5 · Extensión** | NetExec para explorar y probar credenciales | Muchos accesos desde el servidor web |
| **6 · Ceguera** | Controlador firmado y vulnerable que termina la protección | **Agentes de seguridad que dejan de responder a la vez** |
| **7 · Cifrado** | Copia el programa en SYSVOL y el dominio lo reparte | Ejecutables nuevos en `SYSVOL` |

En otros casos usó piezas distintas para lo mismo: Velociraptor —herramienta legítima de investigación forense—, Cloudflare, Zoho Assist y directivas de grupo. **Cambia de herramienta; no cambia de secuencia.**

## T-2. Mapa MITRE ATT&CK

Entre corchetes, la fuente: **[S]** Symantec, **[M]** Microsoft, **[C]** Check Point, **[H]** Sophos.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Acceso inicial | T1190 | Exploit Public-Facing Application | Fallos de SharePoint instalado en la propia organización [S][M] |
| Ejecución | T1059.001 | Command and Scripting Interpreter: PowerShell | Escritura de la página oculta y carga del componente usado para ejecutar código [S] |
| Persistencia | T1505.003 | Server Software Component: Web Shell | `layout2sp.aspx` en 2026 [S]; `spinstall0.aspx` en 2025 [M] |
| Persistencia | T1505.004 | Server Software Component: IIS Components | Componente .NET cargado en el servidor web, en 2025 [M] |
| Persistencia | T1098.007 | Account Manipulation: Additional Local or Domain Groups | `SPSEPRDSetup` añadida a administradores locales [S] |
| Persistencia | T1136.002 | Create Account: Domain Account | Cuentas nuevas de administrador local y de dominio [M] |
| Persistencia | T1543.003 | Create or Modify System Process: Windows Service | Túnel de VS Code instalado como servicio [S] |
| Escalada de privilegios | T1068 | Exploitation for Privilege Escalation | Controladores firmados y vulnerables, entre ellos K7RKScan, `CVE-2025-1055` [S][C][H] |
| Sigilo | T1574.001 | Hijack Execution Flow: DLL | Bibliotecas maliciosas junto a ejecutables legítimos [S][C] |
| Sigilo | T1036.010 | Masquerading: Masquerade Account Name | Cuenta que imita las de instalación de SharePoint [S] |
| Sigilo | T1218.007 | System Binary Proxy Execution: Msiexec | Instalación silenciosa de paquetes remotos [S] |
| Sigilo | T1070.004 | Indicator Removal: File Deletion | Borrado de ficheros de preparación [S] |
| Degradación de defensas | T1685 | Disable or Modify Tools | Herramienta que termina la protección, en al menos 40 equipos [S]; Defender desactivado por el registro [M] |
| Degradación de defensas | T1484.001 | Domain or Tenant Policy Modification: Group Policy Modification | Reparto del cifrado por directiva de grupo en 2025 [M] |
| Acceso a credenciales | T1552.004 | Unsecured Credentials: Private Keys | Claves de máquina de ASP.NET [S][M] |
| Acceso a credenciales | T1003.001 | OS Credential Dumping: LSASS Memory | Volcado de credenciales en casos de 2025 [H] |
| Descubrimiento | T1087.002 | Account Discovery: Domain Account | `net user /domain` [S] |
| Descubrimiento | T1482 | Domain Trust Discovery | `nltest /domain_trusts` [S] |
| Descubrimiento | T1033 | System Owner/User Discovery | `whoami` [S][M] |
| Movimiento lateral | T1570 | Lateral Tool Transfer | Programas copiados por recurso compartido y por SYSVOL [S] |
| Mando y control | T1219.001 | Remote Access Tools: IDE Tunneling | `code-insiders.exe tunnel` [S]; VS Code en 2025 [H] |
| Mando y control | T1071.004 | Application Layer Protocol: DNS | Variante de AK47 C2 que oculta órdenes en consultas DNS [C] |
| Mando y control | T1071.001 | Application Layer Protocol: Web Protocols | Variante HTTP de AK47 C2 [C] |
| Mando y control | T1105 | Ingress Tool Transfer | Paquetes desde catbox y Wasabi [S] |
| Impacto | T1486 | Data Encrypted for Impact | Warlock; en 2025 también LockBit Black, a veces juntos [S][C] |
| Impacto | T1657 | Financial Theft | Extorsión con plazo de 12 a 14 días y venta de datos [H] |

---

# NIVEL TÉCNICO

## X-1. Por qué el parche no basta

SharePoint firma parte de los datos que intercambia con el navegador, y confía en lo que lleva su firma. La clave está en el servidor. **Warlock la copia y desde entonces puede firmar lo que quiera**, incluida una orden que el servidor ejecutará.

El parche cierra el fallo que permitió copiarla. No cambia la clave. De ahí el orden que da CISA:

1. **Parchear** y comprobar que la instalación terminó bien.
2. **Buscar y eliminar** páginas ocultas, componentes ajenos y programas que recojan claves.
3. **Rotar las claves de máquina** y reiniciar el servicio web.

Invertir el 2 y el 3 es el error más caro: el intruso que sigue dentro copia la clave nueva.

**Fallos implicados.** ToolShell son cuatro, de 2025: `CVE-2025-49704`, `CVE-2025-49706`, `CVE-2025-53770` y `CVE-2025-53771`. Symantec cree que el grupo los conserva y que suma otros más recientes, sin decir cuáles. El catálogo de CISA recoge ocho fallos de SharePoint añadidos en 2026; **sólo en uno, `CVE-2026-45659`, marca uso conocido en campañas de cifrado**, y no dice de quién. Quien parcheó según el aviso de julio debe revisar también `CVE-2026-65660`, añadido el 25-09-2026.

## X-2. SharePoint expuesto en Chile

Medición propia del 01-01-2027 sobre datos de Shodan. **No se contactó con ningún servidor.**

<!-- cti:table highlight="Sin soporte" -->

| Versión declarada | Respuestas | Estado |
|---|---|---|
| 12.0 — SharePoint 2007 | 8 | **Sin soporte** desde 2017 |
| 14.0 — SharePoint 2010 | 3 | **Sin soporte** desde 2021 |
| 15.0 — SharePoint 2013 | 10 | **Sin soporte** desde 2023 |
| 16.0 — la compilación corresponde a SharePoint 2019 | 1 | Con correcciones en 2026; soporte extendido terminado el 14-07-2026 |
| **Total**, en 18 direcciones | **22** | **21 sin soporte desde hace años** |

Otras cinco respuestas pertenecen a la red de Microsoft y se excluyen. Como referencia regional, con el mismo método: Brasil 222, México 125 y Perú 33, sin depurar.

**Tres límites.** La cifra es un suelo: no incluye servidores que ocultan la cabecera o sólo responden a su nombre de dominio. Alguno puede ser un señuelo. Y que una versión no tenga soporte significa que nadie publica si le afectan los fallos nuevos, **no que se haya comprobado que le afecten**.

**Hay un detalle que aconseja no confiarse.** La orden que Symantec reproduce escribe la página oculta en la carpeta `14`, la de SharePoint 2010, dentro de una serie que prueba varias versiones a la vez.

## X-3. Infraestructura e indicadores, revisados

<!-- cti:table highlight="tercero" -->

| Objeto | Qué se publicó | Estado el 01-01-2027 |
|---|---|---|
| `updatemicfosoft[.]com` | Dominio de mando en 2025 | **Registrado de nuevo el 19-05-2026**, en Japón. Hoy es, muy probablemente, de un tercero |
| `microsfot[.]org` | Dominio del grupo | Sin registro |
| `65.38.121[.]198` | Servidor de mando en julio de 2025 | Sigue en el mismo tipo de alojamiento, BL Networks. Sin denuncias desde julio de 2025 |
| `micfosoft[.]com` | **Aparece en el texto de Check Point, no en su lista** | Dominio aparcado. Parece una errata: le falta `update`. **No se publica como indicador** |

**Los hashes de Check Point llegan sin etiqueta.** Son 21 distintos, aunque la lista trae 22 líneas porque uno se repite. El propio informe describe programas legítimos dentro de los paquetes, como 7-Zip o PsExec. Cinco coinciden con los de Microsoft, que sí los describe. **Los otros 16 no se han podido identificar** en tres servicios públicos, y por eso se ofrecen sólo para búsqueda.

**Un hash de Symantec está mal descrito.** El que etiqueta como «Malicious DLL» y empieza por `206f27ae` figura en MalwareBazaar como `NSecKrnl`, un **controlador firmado por una empresa china** y conocido por ser vulnerable. Bloquearlo sigue siendo correcto, pero como controlador.

## X-4. Lógica de detección

<!-- cti:detections -->

**D-1 · CRÍTICO — Página nueva en las plantillas de SharePoint**

```
file.create AND file.extension == "aspx"
AND file.path CONTAINS "\\web server extensions\\" AND file.path CONTAINS "\\template\\layouts\\"
AND NOT process.name IN ("msiexec.exe","psconfig.exe","psconfigui.exe")
```

→ Aislar el servidor. Esa carpeta sólo cambia al instalar o actualizar.

**D-2 · CRÍTICO — SharePoint ejecuta órdenes**

```
parent_process.name == "w3wp.exe"
AND process.name IN ("cmd.exe","powershell.exe","msiexec.exe","nltest.exe","net.exe","whoami.exe")
```

→ Tratar las claves de máquina como robadas y seguir §X-1.

**D-3 · CRÍTICO — Ejecutable nuevo en SYSVOL**

```
file.create AND file.path CONTAINS "\\SYSVOL\\" AND file.extension IN ("exe","dll","msi","sys")
```

→ Llamada inmediata, de día o de noche. Después de esto quedan minutos.

**D-4 · ALTO — Túnel de VS Code en un servidor**

```
process.name IN ("code.exe","code-insiders.exe","code-tunnel.exe") AND process.command_line CONTAINS "tunnel"
AND host.role == "server"
```

→ Cortar y preguntar. Vigilar también el nombre original del fichero: pueden renombrarlo.

**D-5 · ALTO — Instalación silenciosa desde internet**

```
process.name == "msiexec.exe" AND process.command_line MATCHES "/i\s+\"?https?://"
```

→ Revisar el paquete. En servidores casi nunca es legítimo.

**D-6 · ALTO — Varios sensores callan a la vez**

```
count(host WHERE agente_seguridad.ultimo_latido > 10 min) >= 5 EN 30 min
```

→ Medirlo **desde fuera** de los equipos. En el caso documentado, 40 cayeron en unas dos horas.

> ⬛ **Son plantillas sin probar contra muestras.** Microsoft publica consultas propias en su análisis de 2025.

---

## 14. Brechas de inteligencia y requisitos de colección

| Id | Brecha | Efecto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | País de las cuatro víctimas | `KJ-1`, `KJ-2` | Comunicado de víctimas o consulta a Symantec | **Alta** |
| **G-2** | Qué fallo usó en julio de 2026 | §X-1 | Informe de respuesta a incidentes | **Alta** |
| **G-3** | Por qué no publica desde noviembre de 2025 | `KJ-7` | Segunda fuente de rastreo | Media |
| **G-4** | Si el descifrador funciona | Decisión de pago | Análisis de muestra | Alta |
| **G-5** | Identidad de 16 hashes de Check Point | Anexo A | VirusTotal, cuya cuota se agotó el día de la medición | Media |
| **G-6** | SharePoint chileno que no declara versión o sólo responde por nombre | `KJ-4` es un suelo | Consulta sectorial | **Alta** |

**Disparadores de reevaluación.** `I-1`: víctima chilena. `I-2`: país latinoamericano identificado. `I-3`: nueva reclamación en su sitio. `I-4`: fallo nuevo de SharePoint atribuido al grupo. `I-5`: acusación judicial o segundo proveedor con pruebas del origen.

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| sha256 | `116ca4e88a1bcebb6c0da7fb431c8eca7b8ef3f9767194820c56091972ccac2c` | Warlock, campaña de 2026. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `155fb1cbdaea12c83ba92d18c88cf38bbc42bb684f913ca0bc26fcf115426a55` | Warlock, campaña de 2026. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `6d07f1232dc59b84038fd0b2e75fdd3d5b825882bb0dba9e6724b7b0823fa3ad` | Warlock, campaña de 2026. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `8b58f7811a2a2f2a5024220490473774f02759dd2dd904b5b9fabfbaae37125f` | Warlock, campaña de 2026. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `8ce8d8270ee9de02644530b8dd7fa78973b4a3b80f121e2c5f45ae68cce196f9` | Warlock, campaña de 2026. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `73c5268256c9da5488cd9e2b79013060ac321c7e54129344dc7b51e268af36ea` | Herramienta que termina la protección. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `1edb2c0b537cd95bbd5fc16321b4c38a6adf325ccc7b588ad6acc980b0463b60` | Biblioteca maliciosa. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `27b7591cf9e1283010ca98fa5dbe970a73fee0d8cde277639924c144718db7c0` | Biblioteca maliciosa. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `c46825fcc0d1bf7a8b192facb176d6bf916c9dccfd6fa994be691e3b0e585f4e` | Biblioteca maliciosa. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `e14240bac8277b0f6dd4d29ab5da20d246bcccae647e5fe8d19cdae7fe471b20` | Biblioteca maliciosa. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `fb3846c9ac53d1b841ada3a6b1091153fea41a169cb44fe0084097d1f4d45984` | Biblioteca maliciosa. Symantec | Alta | — | Bloqueo y retrohunt |
| sha256 | `ae9f7fce57c7b928e659dccf0e00fa79cd9cd61a106f18d4e03f92dc3a03c295` | Controlador vulnerable usado por el grupo. Symantec no dice cuál | Alta | — | Bloqueo por política de controladores |
| sha256 | `206f27ae820783b7755bca89f83a0fe096dbb510018dd65b63fc80bd20c03261` | Controlador vulnerable `NSecKrnl`, según MalwareBazaar. Symantec lo describe como biblioteca maliciosa | Alta | — | Bloqueo por política de controladores |
| artefacto | `37f94fe1b4a106f02b6f74a69cbc05e69c17406f688beef4c9a045ffcbd2e65e` · `9ceb01f8bf7d6dba2ae07f5bd6070de3ec67b5eb01f969b0ba85e74564fb83a7` · `aaff04d84ef85353966aa4af186ff1254b72c068f33f802417b29dc23fb9f192` · `e3204b05e2f3a29bb6e6fcc21dda77d7cd31dfa755c21da0aa8661b5619ee0a1` · `eea631b5f7125239db0811e4682c2316ead69f9822e02d94fb5d8bf0d2faebed` · `f7269f80f81e99d06a590d7ab374e12fdf7e5f55a02c2a46c342d670f8519fdf` | SHA-256 que Symantec sólo llama «sospechosos». Pueden incluir ejecutables legítimos usados para la carga lateral | Media | — | Búsqueda. NUNCA bloqueo automático |
| url | `https://litter.catbox[.]moe/6f5tdt.msi` | Paquete descargado el 28-07-2026 | Alta | 90 días | Bloqueo de la URL completa; NO del dominio base |
| url | `https://s3.wasabisys[.]com/fortifs/vamd64.msi` | Paquete descargado el 28-07-2026 | Alta | 90 días | Bloqueo de la URL completa; NO del dominio base |
| domain | `xn8xyt-drop.s3.wasabisys[.]com` | Depósito de almacenamiento creado para la campaña | Alta | 180 días | Bloqueo de este nombre completo |
| servicio | `litter.catbox[.]moe` | Servicio público de intercambio. Symantec lo lista como indicador; lo usa también gente ajena | Alta | — | Alerta si lo consulta un servidor. NUNCA bloqueo automático |
| filename | `layout2sp.aspx` | Página oculta de 2026 | Alta | 180 días | Búsqueda en todas las carpetas `LAYOUTS` |
| filename | `spinstall0.aspx` | Página oculta de 2025, con variantes numeradas | Alta | 180 días | Búsqueda en todas las carpetas `LAYOUTS` |
| filename | `doexeloc.dll` | Biblioteca cargada con `doexe.exe` | Alta | 180 días | Detección por contexto |
| filename | `how to restore your files.txt` | Nota de rescate de 2026 | Alta | 180 días | Detección de creación masiva |
| filename | `How to decrypt my data.log` | Nota de rescate de 2025; también con extensión `.txt` | Alta | 180 días | Detección de creación masiva |
| pattern | `*.x2anylock` | Extensión de archivos cifrados en 2025 | Alta | 180 días | Detección de creación masiva |
| artefacto | Cuenta de dominio `SPSEPRDSetup` | Añadida a administradores locales. **Nombre parecido al de cuentas legítimas de SharePoint** | Alta | 180 días | Búsqueda en grupos de administradores |
| artefacto | Clave XOR `VHBD@H` | Cifra las órdenes de AK47 C2 | Alta | 180 días | Regla de análisis de muestras |
| sha256 | `24480dbe306597da1ba393b6e30d542673066f98826cc07ac4b9033137f37dbf` | AK47 C2, variante HTTP. Microsoft lo llama «web shell»; es un ejecutable | Alta | — | Bloqueo y retrohunt |
| sha256 | `c27b725ff66fdfb11dd6487a3815d1d1eba89d61b0e919e4d06ed3ac6a74fe94` | AK47 C2, variante DNS. Microsoft lo llama «web shell»; es un ejecutable | Alta | — | Bloqueo y retrohunt |
| sha256 | `b5a78616f709859a0d9f830d28ff2f9dbbb2387df1753739407917e96dadf6b0` | Variante DNS, según Microsoft y Check Point | Alta | — | Bloqueo y retrohunt |
| sha256 | `1eb914c09c873f0a7bcf81475ab0f6bdfaccc6b63bf7e5f2dbf19295106af192` | Variante DNS, según Microsoft y Check Point | Alta | — | Bloqueo y retrohunt |
| sha256 | `4c1750a14915bf2c0b093c2cb59063912dfa039a2adfe6d26d6914804e2ae928` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `83705c75731e1d590b08f9357bc3b0f04741e92a033618736387512b40dab060` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `f54ae00a9bae73da001c4d3d690d26ddf5e8e006b5562f936df472ec5e299441` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `b180ab0a5845ed619939154f67526d2b04d28713fcc1904fbd666275538f431d` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `6753b840cec65dfba0d7d326ec768bff2495784c60db6a139f51c5e83349ac4d` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `7ae971e40528d364fa52f3bb5e0660ac25ef63e082e3bbd54f153e27b31eae68` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `567cb8e8c8bd0d909870c656b292b57bcb24eb55a8582b884e0a228e298e7443` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `445a37279d3a229ed18513e85f0c8d861c6f560e0f914a5869df14a74b679b86` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `ffbc9dfc284b147e07a430fe9471e66c716a84a1f18976474a54bee82605fa9a` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `6b273c2179518dacb1218201fd37ee2492a5e1713be907e69bf7ea56ceca53a5` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `c2c1fec7856e8d49f5d49267e69993837575dbbec99cd702c5be134a85b2c139` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `6f6db63ece791c6dc1054f1e1231b5bbcf6c051a49bad0784569271753e24619` | Puerta trasera para IIS, 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| sha256 | `62881359e75c9e8899c4bc9f452ef9743e68ce467f8b3e4398bebacde9550dea` | `xd.exe`, proxy inverso que conectaba con el servidor de mando de 2025. Microsoft | Alta | — | Bloqueo y retrohunt |
| herramienta | `d6da885c90a5d1fb88d0a3f0b5d9817a82d5772d5510a0773c80ca581ce2486d` | SharpHostInfo, herramienta pública de exploración | Alta | — | Alerta. Puede usarla un equipo de pruebas autorizado |
| artefacto | `f711b14efb7792033b7ac954ebcfaec8141eb0abafef9c17e769ff96e8fecdf3` · `035998b724044d20d583fffa393907c7fef11ad8b93b4d423ad8cb8e53f248b7` · `abb0fa128d3a75e69b59fe0391c1158eb84a799ddb0abc55d2d6be3511ef0ea1` · `3b013d5aec75bf8aab2423d0f56605c3860a8fbd4f343089a9a8813b15ecc550` · `dbf5ee8d232ebce4cd25c0574d3a1ab3aa7c9caf9709047a6790e94d810377de` · `0f4b0d65468fe3e5c8fb4bb07ed75d4762e722a60136e377bdad7ef06d9d7c22` · `f01675f9ca00da067bdb1812bf829f09ccf5658b87d3326d6fddd773df352574` · `8f58da414ec4cdad2f6ac86c19e0a806886c63cfdf1fbbb5a0713dce8a0164c5` | SHA-256 de Check Point **publicados sin descripción**, primera mitad. Pueden incluir programas legítimos | Baja | — | Búsqueda. NUNCA bloqueo automático |
| artefacto | `aa25646ea17ae33285203c225386304de1fe4155be44bb86deb154b87b47e3fb` · `eaec6b1b23c4450d1d0a7d409d3f21e8a4a171a9e9b82bb8ef2c05a2f7435e9c` · `257fed1516ae5fe1b63eae55389e8464f47172154297496e6f4ef13c19a26505` · `ceec1a2df81905f68c7ebe986e378fec0805aebdc13de09a4033be48ba66da8b` · `55a246576af6f6212c26ef78be5dd8f83e78dd45aea97bb505d8cee1aeef6f17` · `aca888bbb300f75d69dd56bc22f87d0ed4e0f6b8ed5421ef26fc3523980b64ad` · `f06fe1c3e882092a23002bed3e170da7b64e6b4475acdedea1433a874b10afdf` · `7c31d43b30bda3a891f0332ee5b1cf610cdc9ecf772cea9b073ac905d886990d` | SHA-256 de Check Point **publicados sin descripción**, segunda mitad. Pueden incluir programas legítimos | Baja | — | Búsqueda. NUNCA bloqueo automático |
| artefacto | `updatemicfosoft[.]com` | Dominio de mando en 2025, con los subdominios `update` y `msupdate`. **Registrado de nuevo el 19-05-2026** | Alta hasta mayo de 2026 | Caducado | Retrohunt de 2025-03-01 a 2026-05-18 |
| artefacto | `microsfot[.]org` | Dominio del grupo según Check Point. Sin registro el 01-01-2027 | Media | Caducado | Retrohunt de 2025-03-01 a 2025-12-31 |
| artefacto | `65.38.121[.]198` | Servidor de mando en julio de 2025. Microsoft | Media | Caducado | Retrohunt de 2025-06-01 a 2025-12-31 |
| cve | `CVE-2025-49704` | ToolShell. SharePoint | Alta | — | Actualización, búsqueda y rotación de claves |
| cve | `CVE-2025-49706` | ToolShell. SharePoint | Alta | — | Actualización, búsqueda y rotación de claves |
| cve | `CVE-2025-53770` | ToolShell. SharePoint | Alta | — | Actualización, búsqueda y rotación de claves |
| cve | `CVE-2025-53771` | ToolShell. SharePoint | Alta | — | Actualización, búsqueda y rotación de claves |
| cve | `CVE-2025-1055` | K7RKScan: termina procesos protegidos | Alta | — | Bloqueo del controlador |

## Anexo B — Fuentes y valoración

| Fuente | Disciplina | Fiab. | Cred. | Notas |
|---|---|---|---|---|
| **Symantec y Carbon Black**, «Warlock Ransomware Attackers Hit Water and Telecom Operators», 01-10-2026, https://www.security.com/threat-intelligence/warlock-ransomware-critical-infrastructure | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Única primaria sobre 2026. Un hash mal descrito (§X-3) |
| **Microsoft**, «Disrupting active exploitation of on-premises SharePoint vulnerabilities», 22-07-2025 y actualización del 23, https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/ | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Base de la atribución |
| **Microsoft**, «One intrusion, two cyberattackers», 22-06-2026, https://www.microsoft.com/en-us/security/blog/2026/06/22/one-intrusion-two-cyberattackers-uncovering-parallel-threat-activity/ | OSINT comercial | **B** | **3** | Leído el resumen público, no el informe completo. Contradicho en parte (§3.4) |
| **Check Point Research**, «Before ToolShell», 31-07-2025, https://research.checkpoint.com/2025/before-toolshell-exploring-storm-2603s-previous-ransomware-operations/ | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Hashes sin describir y una errata de dominio |
| **Sophos**, dos análisis de GOLD SALEM, 2025, https://www.sophos.com/en-us/blog/gold-salem-tradecraft-for-deploying-warlock-ransomware | OSINT comercial · TECHINT | **B** | **3** | **Lectura asistida, con parte resumida.** Por eso no se transcriben sus indicadores |
| **CISA**, «CISA Urges SharePoint Hardening After New Exploitations», 14-07-2026, revisada el 26-08-2026, https://www.cisa.gov/news-events/alerts/2026/07/14/cisa-urges-sharepoint-hardening-after-new-exploitations | Oficial | **A** | **1** | Lectura asistida. No menciona a Warlock |
| **Microsoft**, ciclo de vida de SharePoint, 01-01-2027, https://learn.microsoft.com/en-us/lifecycle/products/sharepoint-server-2019 | Dato del fabricante | **A** | **1** | Fechas de fin de soporte de 2007, 2010, 2013, 2016 y 2019 |
| **CISA**, catálogo de vulnerabilidades explotadas, 01-01-2027 | Oficial | **A** | **1** | Descargado y consultado en original |
| **Medición propia** — censo público de reclamaciones, 78 entradas, 01-01-2027 | Propia | **A** | **2** | Base de `KJ-7`. Lo que contienen las entradas es palabra del actor |
| **Medición propia** — Shodan, cabecera de versión de SharePoint, 01-01-2027 | Propia | **B** | **2** | Base de `KJ-4`. Dato pasivo |
| **Medición propia** — registro y resolución de dominios, 01-01-2027 | Propia | **A** | **1** | Base de `KJ-8` |
| **MalwareBazaar, ThreatFox y CIRCL hashlookup**, 01-01-2027 | Telemetría comunitaria | **B** | **3** | Identificación de hashes. Conocían cuatro |
| **Aviatrix**, 01-10-2026 | OSINT | **D** | **4** | Origen de «exclusivamente». Resume a Symantec, añade pérdidas sin fuente y no se usa |

## Anexo C — Lo que no se publica, y por qué

- **Los dueños de los SharePoint chilenos expuestos.** La lista serviría igual para atacar que para avisar.
- **Los nombres que el grupo reclama en su sitio.** Ninguno se ha podido contrastar.
- **Los indicadores de Sophos.** No se leyeron en el texto original; un carácter mal copiado produce un indicador que no detecta nada. Conviene tomarlos de la fuente.
- **Cuatro direcciones que Microsoft lista en 2025** sin atribuirlas a este grupo en concreto.

## Anexo D — Cómo usar una lista de hashes que no dice qué es cada uno

1. **Cruzarla con otra fuente que sí describa.** Aquí resolvió cinco de 21.
2. **Leer el cuerpo del informe.** Si habla de programas legítimos dentro del paquete, la lista puede contenerlos.
3. **Consultar servicios de ficheros conocidos.** Que no aparezca no prueba que sea malicioso.
4. **Lo que siga sin nombre se busca, no se bloquea.** El coste de bloquear 7-Zip o PsExec en toda la red lo paga quien defiende.
5. **Desconfiar también de la etiqueta.** Un hash descrito como biblioteca maliciosa era un controlador firmado.

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.0** | **2027-01-01** | Primera emisión. Ocho juicios. Descarta que el ataque sea exclusivo contra hispanohablantes, mide el SharePoint expuesto en Chile, retira del bloqueo un dominio que cambió de dueño y señala dos contradicciones entre proveedores | Célula CTI |

*Fin de `CTI-2027-079` v1.0. `TLP:CLEAR` · `PAP:WHITE`.*
