---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-063"
version: "1.1"
tipo: "Perfil de operación sin atribuir"
foco_regional: "Global · lectura para Latinoamérica y Chile"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
actor: "SCKit · conjunto de herramientas sobre ConnectWise ScreenConnect"
fecha: "2026-11-21"
caduca: "2027-01-22"
autor: "Célula CTI"
distribucion: "Elaborado sobre el aviso de Microsoft Threat Intelligence del 13-11-2026 y el centro de avisos de ConnectWise, los dos leídos en original y completos en la versión 1.1, más los análisis de Huntress y Blackpoint y medición propia de resolución DNS y titularidad, repetida el 23-12-2026. **Advertencia de uso: cuatro de las siete direcciones a las que resuelven los dominios publicados por Microsoft son de Cloudflare y NO deben bloquearse** —van en el Anexo A con tipo artefacto y marca NUNCA bloqueo—. **Uno de los relés ha cambiado de dirección desde la versión 1.0.** Difusión libre conservando la atribución de las fuentes y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-063
## SCKit: el parche llevaba dos meses publicado y la campaña entró por otra puerta
### Dos oleadas sobre instancias ScreenConnect de proveedores gestionados, un gusano que nadie ha visto propagarse, unos relés que cambian de alojador, y cuatro direcciones de Cloudflare en la lista de indicadores

> **Regla de oro del producto:** todo párrafo debe responder a un requisito de
> inteligencia (PIR) y habilitar una decisión. Si un párrafo no cambia lo que
> alguien va a hacer, va al anexo o se borra.

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-063` |
| Versión / fecha | `1.1` — emitido el 2026-11-21, revalidado el 2026-12-23 |
| Caduca | 2027-01-22 (30 días: infraestructura en movimiento) |
| Tipo de producto | Perfil de operación sin atribuir |
| Niveles cubiertos | Estratégico · Operacional · Táctico · Técnico |
| Foco regional | Global, con lectura para Latinoamérica y Chile |
| Marcado de difusión | `TLP:CLEAR` · `PAP:WHITE` |
| Requisitos atendidos | `PIR-03` (capacidades adversarias que degradan nuestros controles), `PIR-05` (riesgo de terceros y cadena de suministro), `PIR-07` (superficie expuesta a Internet), `PIR-09` (indicadores tempranos de campaña) |
| Consumidor primario | CISO · Jefatura de SOC · Gestión de proveedores · Responsable de herramientas de administración remota |
| Base de colección | Cuatro fuentes de primera mano: Microsoft Threat Intelligence, ConnectWise, Huntress y Blackpoint. **Medición propia** de resolución DNS y titularidad, 22-11-2026 02:36 UTC y **24-12-2026 02:33 UTC** (noche del 23 en Chile). **Sin telemetría propia de endpoint** |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** **El gusano existe como código y nadie lo ha visto propagarse** *(modificado en 1.1)*. La cobertura describe la campaña como *malware tipo gusano que se propaga entre proveedores*, pero Microsoft escribe sobre su propio diagrama: *«The dashed path describes the toolkit's propagation design, not a confirmed sequence of infections»*. **Tres fuentes más coinciden ahora:** Huntress informa de que el intento de tomar la consola falló en todos los registros recuperados que revisó, Blackpoint no observó propagación con éxito, y ConnectWise recoge lo mismo. Blackpoint además **ejecutó la cadena recuperada contra un cliente actual**: el equipo infectado encoló la transferencia y el del técnico no la pidió ni la ejecutó. Valoramos **muy probable** *(80–95 %)* que la capacidad exista en el código y **muy improbable** *(5–20 %)* que se ejecutara con éxito en las oleadas observadas. **Confianza: moderada**, porque ConnectWise declara que no tiene visibilidad dentro de los entornos de sus socios y los clientes sin actualizar siguen expuestos. *Base:* cuatro fuentes de primera mano, §O-2. *Consecuencia:* una respuesta dimensionada para contener un gusano activo gasta en el sitio equivocado; lo que hay que cerrar es el acceso a la consola, no la propagación lateral.

**KJ-2.** **El parche existía desde hacía dos meses, y la campaña no entró por donde el parche cierra** *(modificado en 1.1)*. Hay **dos vulnerabilidades y no una**. `CVE-2026-84869` está en el cliente de ScreenConnect, se corrigió en la versión **26.6.5 el 8 de septiembre de 2026** y bloquea la transferencia de extremo a técnico. La de la entrada es **`CVE-2026-127063`**, del 12 de noviembre, en la extensión de terceros **RMM+**: un secreto de API estático por defecto que permite enviar órdenes a los equipos gestionados. **No tiene versión corregida; la única mitigación es desactivarla.** ConnectWise declara que no encontró evidencia de que el acceso inicial usara una vulnerabilidad de ScreenConnect. Valoramos **muy probable** *(80–95 %)* que parchear el cliente sin desactivar las extensiones deje la puerta de entrada abierta. **Confianza: alta** en que son dos problemas separados; **moderada** en que RMM+ fuera la entrada en todos los casos, que las fuentes dan por sospecha fundada. *Omisión corregida:* `CVE-2026-84869` **figura en el catálogo de vulnerabilidades explotadas de CISA desde el 11 de septiembre de 2026**, dos meses antes de esta campaña y por incidentes ajenos a ella; la versión 1.0 no lo decía. *Base:* avisos de ConnectWise, registros CVE y catálogo KEV leídos en original.

**KJ-3.** **Cuatro de las siete direcciones a las que resuelven los indicadores publicados son de Cloudflare, y bloquearlas corta a terceros.** De los cinco dominios que Microsoft publica, dos —`ns.mo7sen[.]dev` y `cdn007-digitaldownloads[.]com`— resuelven a direcciones de Cloudflare con uso declarado *Content Delivery Network* y en lista blanca de AbuseIPDB. **Medido el 22-11-2026 y otra vez el 24-12-2026 UTC: son las mismas cuatro direcciones.** El dominio raíz `payproofkit[.]com` añade otras dos de Cloudflare si alguien lo resuelve en vez del subdominio publicado. Valoramos **casi con certeza** *(≥99 %)* que una ingesta que resuelva los dominios del aviso y bloquee el resultado provoque un corte propio. **Confianza: alta.** *Base:* medición propia reproducible, §X-1. *Consecuencia:* es el mismo fallo que `CTI-2026-044` documentó en el aviso `AA26-293A`, repetido en otro aviso y a diez días de distancia (`Anexo D`).

**KJ-4.** **La infraestructura propia del actor ya no está concentrada: sus relés han ido saliendo de DataWagon hacia otros alojadores** *(refutado y reescrito en 1.1; la versión 1.0 sostenía lo contrario)*. Huntress vio los dos relés de DNS dinámico en `185.99.255.28`, de DataWagon, el 11 de noviembre. El 22 de noviembre medimos uno de ellos en `124.198.131.155`, de 1337 Services. El 24 de diciembre UTC el otro está en **`130.94.16.184`, de Light Node Limited**. La segunda oleada usó además `185.241.211.197`, también de 1337 Services. **Son cinco direcciones en tres alojadores**, y sólo `155.94.150.39` sigue en DataWagon con un dominio del expediente apuntándole. Valoramos **muy probable** *(80–95 %)* que el actor siga manteniendo esta infraestructura: alguien cambió el destino de un relé después del 22 de noviembre. **Confianza: alta para las resoluciones, moderada para la lectura.** *Base:* medición propia en dos fechas y análisis de Huntress. *Consecuencia:* **bloquear por nombre y no sólo por dirección**; ninguna de las cinco ha pasado a infraestructura compartida, así que conservan la acción de bloqueo, con revisión a treinta días (`X-1`).

**KJ-5.** **Los tres dominios registrados comparten el mismo par de servidores de nombres de Cloudflare, y uno de ellos queda ahora unido a los relés.** `mo7sen[.]dev`, `payproofkit[.]com` y `cdn007-digitaldownloads[.]com` delegan los tres en `achiel.ns.cloudflare.com` y `pola.ns.cloudflare.com`, **sin cambios el 24-12-2026 UTC**, y los tres se registraron con la propia Cloudflare: el 6 de marzo, el 23 de abril y el 7 de septiembre de 2026. Cloudflare asigna el par **por cuenta**, aunque muchas cuentas comparten cada par, de modo que es indicio y no prueba. **Dato nuevo (modificado en 1.1):** la dirección actual del relé `newnewnew[.]gotdns[.]org` figura en Shodan con el nombre `new.payproofkit[.]com`, lo que enlaza por primera vez los relés con los dominios registrados. Valoramos **probable** *(55–80 %)* que los tres dominios se gestionen desde una sola cuenta. **Confianza: moderada.** *Base:* medición propia y comportamiento documentado de la plataforma; no hemos verificado la asignación con el proveedor. *Consecuencia:* es la señal más duradera del expediente —un dominio se quema en días, una cuenta sobrevive— y es la que conviene vigilar (`I-2`).

**KJ-6.** **La cifra de «400 entornos» no mide compromisos; la de Huntress sí mide equipos afectados, y la versión 1.0 la descartó por error** *(modificado en 1.1)*. ConnectWise comunica alrededor de **400 entornos de socios con al menos una de las extensiones instalada**, y su aviso, ya leído en original, dice *«not confirmed compromises»*. En cambio, los **288 equipos de 48 organizaciones** del 11 de noviembre y los **205 equipos de 41 organizaciones** del día 13 son **recuento de Huntress sobre sus propios clientes**, publicado en su análisis: una fuente de primera mano, no una cifra de prensa. Valoramos **casi con certeza** *(≥99 %)* que citar «400 entornos comprometidos» sea incorrecto. **Confianza: alta.** *Base:* los dos análisis. *Consecuencia:* el primero es un denominador de exposición; los segundos son un **suelo** de impacto, el de un solo proveedor. **No deben sumarse**: no consta si las dos oleadas comparten organizaciones (`CTI-2026-046` §O-3.1).

**KJ-7.** **Lo que esta campaña ataca no es un producto, es una relación de confianza.** El acceso se obtiene en la consola del proveedor gestionado y se ejerce sobre los extremos de sus clientes, que no tienen forma de distinguirlo de una intervención legítima de soporte: el agente es el mismo, el canal es el mismo y el técnico es el mismo. Valoramos **muy probable** *(80–95 %)* que una organización que subcontrata administración remota no tenga hoy telemetría propia para detectarlo. **Confianza: moderada.** *Base:* inferencia a partir de la arquitectura descrita, sin telemetría propia que lo mida. **No se ha medido tampoco en la versión 1.1**; la apoya que el propio fabricante declare no tener visibilidad de lo ocurrido tras el acceso inicial. *Consecuencia:* la decisión que habilita este informe es contractual antes que técnica (§E-3, `E-b`).

**KJ-8.** **Hubo una segunda oleada el 13 de noviembre, con infraestructura nueva y contra instalaciones propias, y la versión 1.0 no la recogía** *(nuevo en 1.1)*. Huntress contó 205 equipos en 41 organizaciones; Blackpoint la describe dirigida a instancias **locales**, donde ConnectWise no puede desactivar las extensiones. Cambian el cliente, que se presenta como `Windows Update Agent`, el relé `007.from-ak[.]com` y la dirección `185.241.211.197`. El instalador lleva la marca **`c=ExploitedNOTUSA`**, donde la primera llevaba `Exploited` y un número. Valoramos con **posibilidad real** *(45–55 %)* que la marca separe objetivos de fuera de Estados Unidos: es la lectura literal, pero **ninguna fuente la explica ni publica países**. **Confianza: alta para la oleada, baja para el significado de la marca.** *Base:* análisis de Huntress y Blackpoint. *Consecuencia:* **quien tenga ScreenConnect en servidor propio es hoy el más expuesto**, y es la primera señal, débil, de que la campaña no se limita a Estados Unidos (`E-4`, `G-3`).

---

## 2. Resumen ejecutivo

> **Qué cambia en la versión 1.1.** Hubo una **segunda oleada** el 13 de noviembre contra
> instalaciones propias (`KJ-8`), la entrada tiene **CVE propio y sin corrección**
> (`KJ-2`), y los relés del actor **han cambiado de alojador** (`KJ-4`). La campaña sigue sin
> atribución y sin víctimas publicadas en la región.

El 11 de noviembre de 2026 ConnectWise comunicó que un actor estaba accediendo sin
autorización a instancias de **ScreenConnect alojadas en la nube** pertenecientes a
proveedores de servicios gestionados. El 13 de noviembre Microsoft confirmó la actividad
y publicó el análisis de un conjunto de herramientas al que llama **SCKit**, que el
atacante despliega desde la consola comprometida hacia los extremos de los clientes del
proveedor.

Tres cosas de este expediente no coinciden con cómo se ha contado.

**La primera es el gusano.** La cobertura lo describe como malware de propagación
automática entre proveedores. Microsoft dice explícitamente que el recorrido de
propagación de su diagrama es el **diseño** del conjunto de herramientas y no una
secuencia de infecciones confirmada. La diferencia no es de matiz: cambia dónde hay que
gastar la respuesta.

**La segunda es el parche.** `CVE-2026-84869` está corregido desde el 8 de septiembre en
ScreenConnect 26.6.5, dos meses antes de la campaña. Pero ese arreglo bloquea la
transferencia del extremo hacia el técnico, no la entrada. La entrada que ambas fuentes
describen es otra: una extensión, **RMM+ 1.0.31 y 1.0.32**, que aceptaba una clave de
acceso vacía cuando no se había configurado ninguna, y que desde el 12 de noviembre tiene
identificador propio, `CVE-2026-127063`, sin versión corregida. Una organización que actualice el
cliente y deje las extensiones puestas se queda con la puerta abierta.

**La tercera la encontramos nosotros.** De los cinco dominios que Microsoft publica como
indicadores, **cuatro de las siete direcciones a las que resuelven son de Cloudflare**.
Están en lista blanca y su uso declarado es red de distribución de contenidos. Una
ingesta que resuelva los dominios del aviso y bloquee el resultado no corta al adversario:
corta a quien comparta ese frente. Es exactamente el fallo que esta cartera documentó en
el aviso conjunto `AA26-293A` hace apenas un mes, y la segunda vez que lo vemos en un
aviso de primer nivel.

Descontado Cloudflare, la infraestructura propia conocida son **cinco direcciones en tres
alojadores** —DataWagon, 1337 Services y Light Node—, y esas sí se bloquean, con revisión a
treinta días: **los dos relés de DNS dinámico han cambiado de dirección desde el 11 de
noviembre**. Los tres dominios registrados comparten el mismo par de servidores de nombres de
Cloudflare, que es la señal más duradera que deja el expediente.

---

## 3. Alcance y limitaciones

**3.1 Qué cubre.** Las dos oleadas comunicadas entre el 11 y el 16 de noviembre de 2026 contra
instancias de ConnectWise ScreenConnect de proveedores gestionados, el conjunto de
herramientas SCKit que se despliega desde ellas, y la higiene de los indicadores
publicados.

**3.2 Qué NO cubre.** No es un perfil de actor: **ninguna de las fuentes nombra a un
actor ni propone atribución**, y este informe no la inventa. No evalúa el resto del
catálogo de ConnectWise ni otras plataformas de administración remota, aunque §E-3 señala
por qué el problema no es exclusivo de ésta.

**3.3 Limitaciones de la colección.**

**(i) Sin telemetría propia de endpoint.** Todo lo que este informe dice sobre
comportamiento en el extremo es lectura de un análisis ajeno.

**(ii) El aviso de Microsoft se leyó entero en la versión 1.1.** La 1.0 sólo alcanzó tres
cuartas partes del texto. **La tabla de hashes que consignaba estaba completa en sus quince
SHA-256**; faltaban la asignación de los tres SHA-1 y los dos identificadores de cliente, que
la 1.0 descartó por proceder de un resumen automático y que **sí están en el original**.

**(iii) El aviso de ConnectWise se leyó en original en la versión 1.1**, con todas sus
actualizaciones hasta la última, del 16 de noviembre. Confirma la cifra de 400, su salvedad y
los nombres de las extensiones. **El análisis de Huntress se leyó mediante un extractor
automático**, porque el sitio rechaza la descarga directa: doce de sus hashes coinciden con los
de Microsoft, y los tres que sólo publica Huntress se marcan con confianza moderada.

**(iv) La medición propia son dos momentos, no una serie.** Las resoluciones DNS y las
titularidades se tomaron el **22-11-2026 a las 02:36 UTC** y el **24-12-2026 a las 02:33 UTC**.
No sabemos en qué fecha intermedia cambió cada destino. La
infraestructura detrás de Cloudflare puede cambiar sin que el dominio cambie, y los dos
dominios de DNS dinámico pueden reapuntar en minutos.

**(v) La asignación de servidores de nombres por cuenta en Cloudflare** es comportamiento
documentado de la plataforma, no una confirmación del proveedor. `KJ-5` se apoya en eso y
por eso es *probable* y no *casi cierto*.

**3.4 Lo que se buscó y no se encontró, repetido el 23-12-2026.** No hay en ninguna de las fuentes: nombre de
actor, atribución geográfica, motivación declarada, nota de rescate, cifrado de datos, ni
víctima nombrada. Tampoco análisis nuevos de diciembre que aporten datos propios: el único
localizado, de Acronis, resume los de noviembre. No hemos encontrado ningún informe de tercero que documente una
propagación de extremo a técnico **ejecutada con éxito**.

### 3.5 Lo que el requisito afirmaba, y lo que las fuentes sostienen

<!-- cti:table highlight="Veredicto" -->

| Afirmación de partida | Veredicto | En qué se apoya |
|---|---|---|
| «Un gusano se propaga entre proveedores gestionados» | **No sostenida** | Microsoft describe el recorrido como *diseño*, no como secuencia confirmada (`KJ-1`) |
| «El CVE del producto es la vía de entrada» | **Refutada** | La corrección de `CVE-2026-84869` bloquea la propagación; la entrada descrita es la extensión RMM+, con CVE propio (`KJ-2`) |
| «400 entornos comprometidos» | **Refutada** | Son entornos con la extensión instalada, y el aviso dice que no equivale a compromiso (`KJ-6`) |
| «288 equipos en 48 organizaciones» | **Sostenida** *(cambiado en 1.1)* | Recuento de Huntress sobre sus clientes, publicado por la propia Huntress (`KJ-6`) |
| «Los indicadores del aviso son bloqueables» | **Refutada para cuatro de siete** | Resuelven a Cloudflare, en lista blanca y uso CDN (`KJ-3`) |
| «Parchear ScreenConnect resuelve la exposición» | **No sostenida** | Hay que actualizar el cliente de técnico **y** desactivar las extensiones; son acciones distintas (`KJ-2`, `E-a`) |
| «Es una campaña de extorsión» | **Sin base** | Ninguna fuente menciona cifrado, nota ni sitio de filtración |

---

# NIVEL ESTRATÉGICO

### Para: CISO · Comité de Riesgo · Gestión de proveedores · Horizonte: semanas–meses

## E-1. Por qué esto importa aunque no uses ScreenConnect

El objeto atacado no es un producto: es la **relación de confianza** con quien administra
tus equipos. Un proveedor gestionado mantiene un agente privilegiado y permanente en los
extremos de sus clientes, y ese agente está diseñado precisamente para que las acciones
remotas sean indistinguibles del trabajo legítimo de soporte. Cuando el atacante opera
desde la consola del proveedor, la víctima observa exactamente lo que observaría un
martes cualquiera.

La consecuencia es incómoda y conviene decirla sin rodeos: **la organización cliente no
suele tener forma propia de detectar esto**, porque ha subcontratado justo la capa desde
la que se detectaría (`KJ-7`).

## E-2. La ventana de dos meses, que es el dato de gestión

<!-- cti:timeline -->

| Fecha | Suceso |
|---|---|
| `2026-09-08` | ConnectWise publica la corrección de `CVE-2026-84869` en ScreenConnect 26.6.5 |
| `2026-09-11` | **CISA la incluye en su catálogo de vulnerabilidades explotadas**, con plazo hasta el 14 de septiembre |
| `2026-11-11` | ConnectWise comunica acceso no autorizado a instancias en la nube de proveedores gestionados |
| `2026-11-12` | ConnectWise cifra en unos **400 entornos de socios** los que tienen al menos una extensión instalada, y advierte que no equivale a compromisos |
| `2026-11-12` | Se publica **`CVE-2026-127063`** para la extensión RMM+, sin versión corregida |
| `2026-11-13` | **Segunda oleada**, contra instalaciones propias: 205 equipos en 41 organizaciones según Huntress (`KJ-8`) |
| `2026-11-13` | Microsoft confirma la actividad y publica el análisis de SCKit. ConnectWise desactiva preventivamente tres integraciones más |
| `2026-11-16` | ConnectWise da por terminada su investigación; las acciones de protección siguen siendo obligatorias |
| `2026-11-22` | Medición propia de resolución y titularidad (`§X-1`) |
| `2026-12-23` | Segunda medición: un relé más ha cambiado de alojador. ConnectWise no ha vuelto a actualizar el aviso |

**Sesenta y cuatro días** entre el parche y el inicio de la campaña. Esa es la ventana
real de decisión, y es la cifra que un comité de riesgo debe mirar: no cuánto tardó el
proveedor en corregir, sino cuánto tardó el parque en aplicarlo. **Con una precisión de la
versión 1.1:** la nube se actualizó sola; el retraso es de los clientes de técnico y de las
instalaciones propias. Y esa ventana mide la exposición a la propagación, no a la entrada,
que no tenía corrección ni la tiene hoy.

Y hay un matiz operativo que explica buena parte del retraso, porque Microsoft lo señala
expresamente: **actualizar la consola en la nube no actualiza los clientes de técnico**.
Son dos acciones, y la segunda se olvida.

## E-3. Decisiones

<!-- cti:accordion critical="E-a" -->

| Ref | Decisión | Por qué | Plazo |
|---|---|---|---|
| **E-a** | **Exigir al proveedor gestionado constancia escrita de dos cosas por separado:** versión del cliente de técnico ≥ 26.6.5 **y** extensiones RMM+ desactivadas. **Primero, a quien tenga ScreenConnect en servidor propio** | Son controles distintos contra problemas distintos; el parche no cubre la entrada (`KJ-2`) | 7 días |
| **E-b** | **Incorporar al contrato con proveedores de administración remota la obligación de notificar incidentes en su propia plataforma**, con plazo, y el derecho a exigir registros de sesión | Hoy la organización cliente depende de que el proveedor quiera contarlo (`KJ-7`) | 60 días |
| **E-c** | **Inventariar qué proveedores tienen agente privilegiado permanente** en nuestros extremos, y con qué producto | Sin inventario no hay forma de responder a la pregunta «¿nos afecta?» en menos de una semana | 30 días |
| **E-d** | **No bloquear las direcciones del aviso sin resolver su titularidad.** Cuatro de siete son Cloudflare | Un corte propio por ingesta ingenua (`KJ-3`) | Inmediato |
| **E-e** | Revisar si el contrato permite que el proveedor instale extensiones de terceros en la consola sin aprobación | La vía de entrada fue una extensión, no el producto | 60 días |

## E-4. Lectura regional

Ninguna de las fuentes nombra países ni víctimas, de modo que **no hay dato regional
que reportar** y no se va a fabricar uno. Lo que sí es específico de la región es la
estructura del mercado: la administración de sistemas subcontratada a proveedores
pequeños y medianos es la norma en buena parte del tejido empresarial latinoamericano, y
esos proveedores rara vez tienen un equipo de seguridad propio que aplique un parche de
septiembre antes de noviembre. **La exposición regional es plausible y no está medida**,
y así se consigna (`G-3`).

**Repetido el 23-12-2026:** la búsqueda por Chile, México, Brasil, Colombia y Argentina no
devolvió víctimas, y la búsqueda de alertas de la ANCI, el CSIRT chileno y otros organismos
públicos de la región no devolvió ninguna sobre esta campaña. **Eso no prueba que no existan.** Lo único nuevo
que apunta fuera de Estados Unidos es la marca `ExploitedNOTUSA` de la segunda oleada, cuya
interpretación es abierta (`KJ-8`).

---

# NIVEL OPERACIONAL

### Para: Jefatura de SOC · Respuesta a incidentes · Horizonte: días–semanas

## O-1. La cadena, con lo que está confirmado y lo que no

<!-- cti:stages title="Cadena observada" dwell="next" -->

| Etapa | Qué ocurre | Estado |
|---|---|---|
| 01 · Acceso a la consola | Acceso no autorizado a instancias de ScreenConnect en la nube de proveedores gestionados. Microsoft describe un fallo de autenticación en la extensión **RMM+ 1.0.31 y 1.0.32**, que aceptaba clave vacía si no se había configurado ninguna (`CVE-2026-127063`) | **Confirmado** como actividad. ConnectWise cerró su investigación el 16 de noviembre **sin confirmar** la entrada: queda como abuso sospechado de las extensiones |
| 02 · Despliegue al extremo | Desde la consola, instalación de clientes de acceso remoto no autorizados en los extremos de los clientes del proveedor, con `sc.msi` descargado a `C:\Windows\Temp\` | **Confirmado** |
| 03 · Preparación | Extracción del paquete a `%TEMP%\SCKitBundle` y del payload a `%TEMP%\SCKit\trapkit\payload`; recuperación de decodificador, paquete y utilidad desde `ns.mo7sen[.]dev/EadF.php` con parámetros `p=1`…`p=6` y el `MachineGuid` del equipo | **Confirmado** |
| 04 · Persistencia | Scripts en `C:\ProgramData\RelayTrap`, valor `RelayTrapLiteAlert` en la clave `Run` de máquina, y tarea programada que arranca un vigilante con `-PollSeconds 10` | **Confirmado** |
| 05 · Degradación de defensas | Exclusiones plantadas en la clave de rutas excluidas de Microsoft Defender para las copias del MSI y el instalador | **Confirmado** |
| 06 · Hacia el técnico | Transferencia del extremo hacia la estación del técnico de soporte, con el objetivo declarado de alcanzar sus sesiones | **DISEÑO, no confirmado** (`KJ-1`) |

## O-2. Por qué la etapa 06 es la que hay que leer con cuidado

Es la etapa que da titulares y la única que la fuente marca como no observada. Microsoft
escribe que *«the dashed path describes the toolkit's propagation design, not a confirmed
sequence of infections»*, y en la misma página dice haber identificado que el gusano
*«targets IT support technician workstations»* — identificar un objetivo en el código no
es observar que lo alcanzó.

Hay además una asimetría que refuerza la lectura prudente: ConnectWise afirma que el
arreglo de `CVE-2026-84869`, publicado en septiembre, **bloquea** esa transferencia. Si la
corrección llevaba dos meses disponible y el mecanismo depende de ella, el conjunto de
extremos donde la propagación podía funcionar era el de los clientes sin actualizar, que
es un subconjunto y no el parque.

**Y desde la versión 1.1 hay prueba directa, no sólo cautela.** Blackpoint montó la cadena y
el cliente de técnico actual no pidió el fichero ni lo ejecutó. Huntress y Blackpoint, con
telemetría de clientes distintos, no han visto que funcionara. **El límite:** la prueba es
contra un cliente corregido; en uno anterior a 26.6.5 la vulnerabilidad es real y CISA la
considera explotada.

**Lo que cambia en la práctica:** la prioridad no es cazar propagación lateral entre
proveedores. Es (a) cerrar el acceso a la consola, (b) encontrar los clientes de acceso
remoto no autorizados ya instalados, y (c) revocar sesiones de técnico, que es lo que el
diseño perseguía aunque no conste que lo lograra.

## O-3. Hipótesis consideradas

| Hipótesis | Evaluación | Estado |
|---|---|---|
| H1 — Es una operación de extorsión en fase previa al cifrado | Ninguna fuente menciona cifrado, nota de rescate ni sitio de filtración. El conjunto de herramientas está orientado a acceso y persistencia | `Posible, sin evidencia` |
| H2 — El objetivo final son las sesiones del técnico, para alcanzar a muchos clientes desde una credencial | Es lo que el diseño del kit persigue según la fuente, y explica la arquitectura observada | `Probable` |
| H3 — La campaña es obra del mismo actor que preparó la infraestructura en julio | BleepingComputer informa de un fichero por lotes subido a VirusTotal el 25-07-2026 que referencia un identificador de cliente luego vinculado a SCKit. **No verificado por nosotros ni por la fuente primaria.** Es compatible con ello que `cdn007-digitaldownloads[.]com` se registrara el 06-03-2026 | `Sin resolver` |
| H4 — Se trata de explotación oportunista de instancias expuestas, sin selección de víctima | Coherente con un denominador de 400 entornos, con dos oleadas de decenas de organizaciones en minutos y con una entrada por secreto por defecto, pero nada lo sostiene positivamente | `Posible` |

## O-4. Lo que una organización cliente puede preguntar hoy

Tres preguntas que no exigen telemetría propia y que el proveedor debe poder responder
por escrito en 48 horas:

1. ¿Qué versión tiene **cada** cliente de técnico, no la consola? *(Microsoft advierte que actualizar la consola no actualiza los clientes.)*
2. ¿Estuvieron instaladas en algún momento las extensiones **Labtech Plus, RMM Plus, RMM+, RMM Plus Password Link o RMM+ Password Link**, y cuándo se desactivaron?
3. ¿Se han revocado las sesiones web de ScreenConnect **y las del proveedor de identidad**, desde un equipo limpio, y se han rotado las credenciales? *(Cambiar la contraseña no invalida una sesión ya robada.)*

---

# NIVEL TÁCTICO

### Para: Ingeniería de detección · Threat hunting · Horizonte: días

## T-1. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Desarrollo de recursos | T1583.001 | Acquire Infrastructure: Domains | Tres dominios registrados —`mo7sen[.]dev`, `payproofkit[.]com`, `cdn007-digitaldownloads[.]com`— delegados en el **mismo par de servidores de nombres de Cloudflare** (`KJ-5`) |
| Acceso inicial | T1199 | Trusted Relationship | Acceso a los extremos del cliente **a través de la consola del proveedor gestionado**, por un canal que la víctima no puede distinguir del soporte legítimo |
| Acceso inicial | T1078.001 | Valid Accounts: Default Accounts | Secreto por defecto en la API de la extensión RMM+ 1.0.31/1.0.32 (`CVE-2026-127063`, CWE-1392). **Vía sospechada, no confirmada por ConnectWise.** *(En 1.0 era T1078 sin subtécnica)* |
| Mando y control | T1219 | Remote Access Tools | Instalación de clientes **ScreenConnect no autorizados** apuntando a servidor propio; la herramienta es legítima y el abuso está en la instancia |
| Sigilo | T1218.007 | System Binary Proxy Execution: Msiexec | Paquete `sc.msi` descargado a `C:\Windows\Temp\` e instalado |
| Ejecución | T1059.001 | Command and Scripting Interpreter: PowerShell | `Stage0Loader.ps1`, `Panel-Lateral.ps1`, `TrapWatch.ps1`, `Lite-Alert.ps1` y un script temporal `%TEMP%\k<32-hex>.ps1` |
| Persistencia | T1547.001 | Boot or Logon Autostart: Registry Run Keys | Valor **`RelayTrapLiteAlert`** en la clave `Run` de ámbito de máquina |
| Ejecución · Persistencia | T1053.005 | Scheduled Task/Job: Scheduled Task | Tarea que arranca el vigilante con `-PollSeconds 10`. ConnectWise y Huntress dan su nombre: **`TrapWatch`** |
| Degradación de defensas | T1685 | Disable or Modify Tools | Exclusiones de ruta plantadas en la clave de exclusiones de Microsoft Defender para las copias del MSI y el instalador |
| Degradación de defensas · Persistencia | T1112 | Modify Registry | Escritura en `Run`, en exclusiones de Defender y lectura de `Cryptography\MachineGuid` |
| Descubrimiento | T1082 | System Information Discovery | `MachineGuid` de `HKLM\SOFTWARE\Microsoft\Cryptography` usado como identificador del equipo en las peticiones |
| Descubrimiento | T1012 | Query Registry | Lectura del registro para obtener el identificador anterior |
| Acceso a credenciales | T1539 | Steal Web Session Cookie | **Objetivo declarado del diseño**: las sesiones autenticadas de los técnicos de soporte. Huntress vio fallar el intento en todos los registros revisados (`KJ-1`) |
| Mando y control | T1071.001 | Application Layer Protocol: Web Protocols | Peticiones HTTP a `ns.mo7sen[.]dev/EadF.php` con parámetros `p=1` a `p=6` y el `MachineGuid` |
| Mando y control | T1105 | Ingress Tool Transfer | Recuperación escalonada de decodificador, paquete, script y utilidad desde el mismo punto |
| Mando y control | T1568 | Dynamic Resolution | Tres relés sobre **DNS dinámico**: `newnewnew[.]gotdns[.]org`, `soxnewwork[.]homedns[.]org` y, en la segunda oleada, `007.from-ak[.]com` |
| Sigilo | T1036.004 | Masquerading: Masquerade Task or Service | **Segunda oleada, Huntress:** el servicio del cliente se llama `Windows Update Agent` |
| Sigilo | T1027.004 | Obfuscated Files or Information: Compile After Delivery | **Microsoft:** `RelayTrap.exe` se compila en el equipo con el compilador de C# de .NET |
| Sigilo | T1140 | Deobfuscate/Decode Files or Information | **Microsoft:** paquete descifrado con AES-256-CBC y clave derivada del `MachineGuid` |
| Mando y control | T1090.001 | Proxy: Internal Proxy | **Segunda oleada, Huntress:** `netsh portproxy` de `127.0.0.1:88` hacia `185.241.211[.]197:80` |
| Sigilo | T1036 | Masquerading | El cliente de acceso remoto instalado es ScreenConnect legítimo; lo ilegítimo es a qué servidor apunta |

## T-2. Hipótesis de caza

| Ref | Hipótesis | Dónde mirar | Por qué funciona |
|---|---|---|---|
| **H-1** | Hay un cliente de ScreenConnect instalado que apunta a un servidor que no es el de nuestro proveedor | Inventario de servicios y configuración de los agentes ScreenConnect; relés y servidores configurados | **Es la detección de más valor del expediente.** El binario es legítimo y firmado; lo anómalo es el destino |
| **H-2** | Existe la carpeta `C:\ProgramData\RelayTrap`, un valor `RelayTrapLiteAlert` en `Run`, una tarea `TrapWatch` o un servicio `Windows Update Agent` que ejecuta `UpdateConnect.ClientService.exe` | Sistema de ficheros y registro | Artefactos de persistencia con nombre propio, triviales de buscar y específicos |
| **H-3** | Alguien ha añadido exclusiones de ruta a Defender que nadie documentó | Clave de exclusiones de rutas de Defender, comparada con la línea base de configuración | Una exclusión no autorizada es señal con independencia de esta campaña |
| **H-4** | Hay tareas programadas con intervalo de sondeo de 10 segundos creadas en la ventana del 11 al 16 de noviembre | Inventario de tareas con fecha de creación | El intervalo es inusualmente corto para una tarea legítima |
| **H-5** | Un equipo resolvió alguno de los seis dominios del `Anexo A` | Registros de DNS recursivo | **Funciona aunque las direcciones cambien**, que es justo lo que las vuelve inútiles (`KJ-3`) |
| **H-6** | Una sesión de técnico se usó desde una dirección o un horario que no cuadra | Registros de autenticación de ScreenConnect y del proveedor de identidad | Es lo que el diseño perseguía; conviene mirarlo aunque no conste que se lograra |

**H-5 merece una nota:** cazar por **dominio** en los registros de DNS es superior a cazar
por dirección en este expediente. Las direcciones de dos de los cinco dominios que publica
Microsoft son de Cloudflare y no identifican nada, y **los dos relés de DNS dinámico ya han
cambiado de dirección**: quien sólo bloqueó `185.99.255.28` en noviembre no corta hoy ninguno
de los dos (`KJ-4`).

---

# NIVEL TÉCNICO

### Para: Ingeniería de detección · TIP/SIEM · Vida útil: días–semanas

## X-1. Medición propia: qué hay detrás de cada indicador publicado

Resolución y titularidad tomadas el **22-11-2026 a las 02:36 UTC** — es decir, la noche del 21 en hora de Chile, que es la fecha de emisión de este informe. La marca se da en UTC porque es la que permite reproducir la consulta. El método es
reproducible con `dig` y una consulta de titularidad; se detalla en el `Anexo D`.

<!-- cti:table highlight="Acción" -->

| Dominio publicado | Resuelve a | Titular | Acción |
|---|---|---|---|
| `ns.mo7sen[.]dev` | `104.21.17.120`, `172.67.176.189` | **Cloudflare** (CDN, lista blanca) | Bloquear el **dominio**; **NUNCA** las direcciones |
| `cdn007-digitaldownloads[.]com` | `104.21.41.192`, `172.67.166.210` | **Cloudflare** (CDN, lista blanca) | Bloquear el **dominio**; **NUNCA** las direcciones |
| `sc.payproofkit[.]com` | `155.94.150.39` | DataWagon LLC (EE. UU.) | Bloquear dominio y dirección |
| `newnewnew[.]gotdns[.]org` | `185.99.255.28` | DATAWAGON (Reino Unido) | Bloquear dominio y dirección |
| `soxnewwork[.]homedns[.]org` | `124.198.131.155` | 1337 Services GmbH | Bloquear dominio y dirección |

La tabla anterior es la del 22 de noviembre y se conserva como referencia. **La vigente es ésta**
*(añadida en 1.1)*, tomada el **24-12-2026 a las 02:33 UTC** contra dos resolutores, `1.1.1.1` y
`8.8.8.8`, con idéntico resultado:

<!-- cti:table highlight="Cambio" -->

| Dominio | Resuelve a | Titular | Cambio | Acción |
|---|---|---|---|---|
| `ns.mo7sen[.]dev` | `104.21.17.120`, `172.67.176.189` | **Cloudflare** | Ninguno | Bloquear el **dominio**; **NUNCA** las direcciones |
| `cdn007-digitaldownloads[.]com` | `104.21.41.192`, `172.67.166.210` | **Cloudflare** | Ninguno | Bloquear el **dominio**; **NUNCA** las direcciones |
| `sc.payproofkit[.]com` | `155.94.150.39` | DataWagon LLC | Ninguno | Bloquear dominio y dirección |
| `newnewnew[.]gotdns[.]org` | **`130.94.16.184`** | **Light Node Limited** | **Antes `185.99.255.28`** | Bloquear dominio y dirección nueva |
| `soxnewwork[.]homedns[.]org` | `124.198.131.155` | 1337 Services GmbH | Ninguno | Bloquear dominio y dirección |
| `007.from-ak[.]com` | `185.241.211.197` | 1337 Services GmbH | **Dominio nuevo**, segunda oleada | Bloquear dominio y dirección |

**`185.99.255.28` se queda sin ningún dominio del expediente apuntándole.** Sigue siendo de
DataWagon, no ha pasado a infraestructura compartida ni a otro titular, y Microsoft, Huntress y
ConnectWise la publican como servidor del actor: **conserva el bloqueo, con revisión el
2027-01-22**, y su valor principal pasa a ser la búsqueda retrospectiva. Un tercer resolutor,
`9.9.9.9`, que filtra dominios maliciosos, **niega los seis nombres**: quien lo use ya está
cubierto en ese punto.

**Cuatro de las siete direcciones de los cinco dominios de Microsoft son de Cloudflare.** Las
dos que publica directamente como indicadores —`185.99.255.28` y `155.94.150.39`— son de
alojamiento dedicado y sí se bloquean; el problema aparece cuando alguien resuelve los
dominios y añade el resultado a la misma lista. Eso es un `N1` de libro
(`tools/cti_enriquecer.py`), y esa herramienta vuelve a marcar las cuatro el 23-12-2026.

**Y la señal duradera:** los tres dominios registrados delegan en el mismo par de
servidores de nombres, `achiel.ns.cloudflare.com` y `pola.ns.cloudflare.com`. Cloudflare
asigna ese par por cuenta.

## X-2. Lógica de detección prioritaria

```
# 1 · Agente ScreenConnect que apunta a un servidor que no es el nuestro
#     Ajustar la lista blanca al relé legítimo del proveedor.
DeviceProcessEvents
| where FileName =~ "ScreenConnect.ClientService.exe"
   or ProcessCommandLine has_any ("ScreenConnect", "ConnectWiseControl")
| where not(ProcessCommandLine has_any (<RELES_LEGITIMOS>))
```

```
# 2 · Persistencia con nombre propio
DeviceRegistryEvents
| where RegistryKey has @"\CurrentVersion\Run"
| where RegistryValueName =~ "RelayTrapLiteAlert"
```

```
# 3 · Exclusión de Defender añadida fuera de proceso de cambio
DeviceRegistryEvents
| where RegistryKey has @"Windows Defender\Exclusions\Paths"
| where ActionType == "RegistryValueSet"
```

```
# 4 · Resolución de los dominios del expediente (vale aunque cambien las IP)
DeviceNetworkEvents
| where RemoteUrl has_any ("mo7sen.dev", "payproofkit.com",
                           "cdn007-digitaldownloads.com",
                           "newnewnew.gotdns.org", "soxnewwork.homedns.org",
                           "007.from-ak.com")
```

**Detecciones del proveedor** que el aviso nombra y que conviene comprobar que están
activas: `Trojan:Win32/SuspScreenConnectDownload.EA` y
`Trojan:PowerShell/RelayPersist.FC!MTB`.

## X-3. Mitigaciones con efecto directo

1. **Actualizar cada cliente de técnico a 26.6.5 o posterior, uno a uno.** La consola no los actualiza.
2. **Mantener desactivadas** Labtech Plus, RMM Plus, RMM+, RMM Plus Password Link y RMM+ Password Link —**en servidor propio hay que hacerlo a mano: ConnectWise no puede**—, y revisar su historial de instalación.
3. **Investigar por un canal fuera de banda**, nunca a través de ScreenConnect. Si la consola está comprometida, el canal de respuesta también.
4. **Revocar sesiones** de ScreenConnect y del proveedor de identidad desde un equipo limpio, y rotar credenciales. Cambiar la contraseña no basta.
5. **No usar el script de limpieza del propio kit.**
6. **Conservar evidencia antes de limpiar**: registros de extensiones, de autenticación, de ejecución de comandos y del Toolbox.

---

## 14. Brechas de inteligencia y requisitos de colección

**G-1.** **CERRADA el 23-12-2026.** El aviso de ConnectWise se leyó en original en su centro de
avisos, y confirma lo que se le atribuía (§3.3-iii).

**G-2.** **CERRADA el 23-12-2026.** La tabla de hashes de Microsoft se leyó entera: los quince
SHA-256 estaban completos y los tres SHA-1 ya tienen fichero asignado (§3.3-ii).

**G-3.** **No hay dato de exposición regional.** Ninguna fuente nombra países, y la marca
`ExploitedNOTUSA` no basta para suplirlo (`KJ-8`). *Requisito:*
preguntar a los proveedores gestionados del entorno chileno si usan ScreenConnect y en qué
versión; es colección propia y barata.

**G-4.** **No hay ningún caso conocido de propagación al técnico, pero la visibilidad es
parcial.** Huntress y Blackpoint sólo ven a sus clientes y ConnectWise declara no ver lo que
ocurre dentro de los entornos de sus socios. Es la brecha que limita la confianza de `KJ-1`.

**G-5.** **No se ha conciliado la descripción de la entrada.** Huntress habla de una clave
**vacía** aceptada cuando no se configuró ninguna; el registro de `CVE-2026-127063`, de un
secreto **estático por defecto**. Pueden ser el mismo defecto contado de dos maneras.

**Disparadores de reevaluación.** Comprobados el 23-12-2026: **`I-1`, `I-3` e `I-4` no se han
cumplido**; `I-2` no se puede comprobar sin una fuente de DNS pasivo, que no tenemos; `I-5`, sin
coincidencias en los siete días de ThreatFox consultados.
`I-1`: **cualquier informe que documente una transferencia de extremo a técnico ejecutada con éxito** — convertiría `KJ-1` en refutado y cambiaría la prioridad de respuesta.
`I-2`: **aparición de un dominio nuevo delegado en `achiel.ns.cloudflare.com` + `pola.ns.cloudflare.com` con patrón de nombre similar** — confirmaría `KJ-5` y daría indicador anticipado.
`I-3`: atribución de la campaña a un actor con nombre, que hoy no existe en ninguna fuente.
`I-4`: aparición de cifrado o de sitio de filtración, que convertiría esto en una operación de extorsión y resolvería `H1`.
`I-5`: que alguna de las cinco direcciones de alojamiento aparezca en otra campaña —vigilable con `tools/cti_enriquecer.py`—.
`I-6` *(nuevo)*: **versión corregida de RMM+ o entrada de `CVE-2026-127063` en el catálogo de CISA**, donde no figura a 23-12-2026.

## 15. Qué se ha revalidado y qué NO, el 23-12-2026

<!-- cti:note type="warn" -->

> ⚠ **La caducidad se extiende sólo treinta días, hasta el 2027-01-22.** El juicio principal se
> sostiene con más fuentes que antes, pero la infraestructura se está moviendo: la próxima
> revisión debe empezar por repetir `X-1`.

| Juicio | Estado al 23-12-2026 | Cómo |
|---|---|---|
| `KJ-1` · gusano no confirmado | **REVALIDADO y reforzado** | Microsoft releído entero; Huntress, Blackpoint y ConnectWise coinciden; hay prueba de laboratorio |
| `KJ-2` · el parche no cubre la entrada | **MODIFICADO** | La entrada tiene CVE propio y sin corrección. Se añade el alta en CISA KEV del 11-09-2026 |
| `KJ-3` · cuatro direcciones de Cloudflare | **REVALIDADO** | `dig` y titularidad: las mismas cuatro. Corregido el recuento de dominios: son dos, no tres |
| `KJ-4` · concentración en DataWagon | **REFUTADO y reescrito** | Un relé pasó a Light Node; la segunda oleada usa 1337 Services |
| `KJ-5` · mismo par de servidores de nombres | **REVALIDADO** | Sin cambios. Enlace nuevo entre un relé y `payproofkit[.]com` |
| `KJ-6` · la cifra de 400 | **MODIFICADO** | Confirmada en original; las cifras de Huntress pasan de descartadas a válidas |
| `KJ-7` · relación de confianza | **NO REVALIDADO** | Sigue siendo inferencia sin medición. Apoyo indirecto de ConnectWise |
| `KJ-8` · segunda oleada | **NUEVO** | Huntress y Blackpoint |

**Lo que no se ha comprobado:** si los servidores del actor siguen respondiendo, porque no se
han contactado; el contenido actual de sus dominios; y en qué fecha cambió cada relé.

**Y una distinción que evita un error probable.** ConnectWise ha publicado en diciembre otros
avisos —la interrupción por las vulnerabilidades de Microsoft IIS y, el 21 de diciembre, la
posible exposición de credenciales de **Thread**, una integración de terceros—. **Ninguno se
relaciona con SCKit en la fuente.** El segundo repite, eso sí, el patrón de `KJ-7`: el riesgo
entra por la integración, no por el producto.


---

# ANEXOS

## Anexo A — Indicadores de compromiso

<!-- cti:note type="warn" -->

> ⚠ **Leer antes de usar.** **Cuatro de las siete direcciones a las que resuelven los
> dominios que publica Microsoft son de Cloudflare**, con uso declarado de red de
> distribución de contenidos y en lista blanca de AbuseIPDB. Van abajo con tipo
> `artefacto` y marca **NUNCA bloqueo**, y **no entran en ninguna lista plana**. Bloquear
> el **dominio** es correcto; bloquear su dirección corta a terceros. Es el mismo fallo
> que `CTI-2026-044` documentó en el aviso `AA26-293A`.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Acción |
|---|---|---|---|---|
| domain | `ns.mo7sen[.]dev` | Punto de recuperación de decodificador, paquete, script y utilidad (`/EadF.php`) | Alta | Bloqueo |
| domain | `sc.payproofkit[.]com` | Panel y fuente de instalador de ScreenConnect no autorizados | Alta | Bloqueo |
| domain | `cdn007-digitaldownloads[.]com` | Infraestructura de campaña; fuente de instalador configurada | Alta | Bloqueo |
| domain | `newnewnew[.]gotdns[.]org` | Relé de ScreenConnect asociado, sobre DNS dinámico | Alta | Bloqueo |
| domain | `soxnewwork[.]homedns[.]org` | Relé de ScreenConnect asociado, sobre DNS dinámico | Alta | Bloqueo |
| domain | `007.from-ak[.]com` | Relé de la **segunda oleada**, puerto 88, sobre DNS dinámico. Publicado por Huntress | Alta | Bloqueo |
| ipv4 | `185.99.255[.]28` | Servidor ScreenConnect no autorizado y fuente de instalador. DATAWAGON, Reino Unido. **Ningún dominio del expediente le apunta ya el 24-12-2026 UTC**; mismo titular | Moderada | Bloqueo con revisión el 2027-01-22; búsqueda retrospectiva |
| ipv4 | `155.94.150[.]39` | Panel no autorizado. DataWagon LLC, Estados Unidos. Sigue siendo el destino de `sc.payproofkit[.]com` | Alta | Bloqueo con revisión el 2027-01-22 |
| ipv4 | `124.198.131[.]155` | Destino de `soxnewwork[.]homedns[.]org` el 22-11 y el 24-12-2026 UTC. 1337 Services GmbH. **Medición propia, no publicada por la fuente** | Moderada | Bloqueo tras verificación |
| ipv4 | `130.94.16[.]184` | Destino de `newnewnew[.]gotdns[.]org` el 24-12-2026 UTC. Light Node Limited. **Medición propia, no publicada por la fuente** | Moderada | Bloqueo tras verificación, con revisión el 2027-01-22 |
| ipv4 | `185.241.211[.]197` | Servidor del cliente no autorizado de la **segunda oleada** y destino de `007.from-ak[.]com`. 1337 Services GmbH. Publicada por Huntress y Blackpoint | Alta | Bloqueo con revisión el 2027-01-22 |
| artefacto | `104.21.17[.]120` · `172.67.176[.]189` · `104.21.41[.]192` · `172.67.166[.]210` | **Cloudflare.** Destinos de `ns.mo7sen[.]dev` y `cdn007-digitaldownloads[.]com`. Uso declarado CDN, en lista blanca | Alta | **NUNCA bloqueo** |
| artefacto | `104.21.20[.]20` · `172.67.190[.]216` | **Cloudflare.** Destinos del dominio raíz `payproofkit[.]com` el 24-12-2026 UTC | Alta | **NUNCA bloqueo** |
| artefacto | `achiel.ns.cloudflare.com` · `pola.ns.cloudflare.com` | Par de servidores de nombres compartido por los tres dominios registrados. Cloudflare los asigna por cuenta (`KJ-5`) | Moderada | Caza y vigilancia; **NUNCA bloqueo** |
| sha256 | `61a672a13f03a9e81f573535ee92b1ed6cb7e848a33a06048865312d4e185ae2` | Paquete `sc.msi` | Alta | Bloqueo |
| sha256 | `8e6912deed82e80bb6bd66f73509d024b1f78b993515366d8317e69a97cff4f4` | ZIP de conjunto de herramientas preparado | Alta | Bloqueo |
| sha256 | `8cb5f48bbe70b5248db7f327f3d1ad6649df5c767d2a7e0711ee147fd92e06af` | `ToolboxRelayUploader.exe` | Alta | Bloqueo |
| sha256 | `94b93c649b0ae0281352da9d01761fa9195ab1e6ac7010af3b9ba1646355eb11` | `Panel-Lateral-free.ps1` | Alta | Bloqueo |
| sha256 | `7a9aca9fdd4dcc13fe497cabdb13ca1e5d6a529271c8aa495e5ca1c1c80271ec` | `Panel-Lateral.ps1` | Alta | Bloqueo |
| sha256 | `b93f10f30ee453d1e1c046fec9d141c41d7680be5cd46c3aeb3febe0f4953b4d` | Auxiliar `LabConfig.ps1` | Alta | Bloqueo |
| sha256 | `3c7a98f0fdb6235b8076319c74dc1085f7b349b6d750416dd0cadb07d7972ec4` | `RelayTrap.cs` | Alta | Bloqueo |
| sha256 | `d2ed7a7bf4f8ac9c7969e9b3a07ebd4dda0d858f372c876ac0a041611698de9a` | `TrapWatch.ps1` | Alta | Bloqueo |
| sha256 | `4a1dd3cd2ea14368afadf7e9dfdd63b104e3981ef8c85bbb6510919b810af04b` | `trapkit\install.ps1` | Alta | Bloqueo |
| sha256 | `cf50d73fa8117a758093b1344de41cd6a6ccddc645cdda1fa91a9264efe93956` | `Lite-Alert.ps1` | Alta | Bloqueo |
| sha256 | `81cc2baa35b798d6084bd078662fa29ff28df02c46c6ccdb2b43bde97d19f781` | `Stage0Loader.ps1` | Alta | Bloqueo |
| sha256 | `43b7a5e56f9e6c7b74e1ce2b7b5af63f383084625fcc2d3a5985fa1059e2db95` | `Run-Lateral-Full.bat` | Alta | Bloqueo |
| sha256 | `50659748723e906c8b3d3c0386bd4cf692f693a3e23639398c1a14d0c31fed61` | `runnew.cmd` | Alta | Bloqueo |
| sha256 | `5dd3a6ba806ac472663e243cfc1c034c534d5d9a42ec362c3dbf0f8d950148d0` | `Stop-LabTrap.bat` | Alta | Bloqueo |
| sha256 | `454c43d296b1276bde9a4f6ff1da2221cb35ccdb2fc7991bdd572e45bce12a8a` | `TRAP-PROOF.bat` | Alta | Bloqueo |
| sha1 | `0be01e7bd69cfdd222645d49bb5ad9961372fef2` | `sc.msi`. Asignado en la tabla final del aviso | Alta | Bloqueo |
| sha1 | `3f81c9c874a896c46e4bccea2fad2eaa3d9f2054` | ZIP de conjunto de herramientas preparado | Alta | Bloqueo |
| sha1 | `13ce33b19daee3963f7e15d461b191c38f6bc0d3` | `ToolboxRelayUploader.exe` | Alta | Bloqueo |
| sha256 | `c31e6f075cd77e01839aebce32ed35659a9ee962d102aca53040bb5e297410a9` | `Release-Machine.cmd`. **Sólo Huntress**, transcrito por extractor automático | Moderada | Retrohunt |
| sha256 | `deda7c30d798a19b6699a45fbcba503cf778594df9163c61c2f96bb2d2b9fb45` | `Recover-ExecutionPolicy.cmd`. Igual salvedad | Moderada | Retrohunt |
| sha256 | `0bd84c776dc01f784a617e73fc77b269f847fc4a062ffd489e4692869724bf08` | `Lab-context.json`. Igual salvedad | Moderada | Retrohunt |
| cve | `CVE-2026-127063` | Extensión de terceros RMM+: secreto de API por defecto (CVSS 9.3). **Vía de entrada sospechada. Sin versión corregida** | Alta | Desactivar la extensión |
| cve | `CVE-2026-84869` | Cliente de ScreenConnect anterior a 26.6.5 (CVSS 9.9). **En CISA KEV desde el 2026-09-11.** Es la vía de propagación, no la de entrada | Alta | Parcheo prioritario |
| artefacto | `2588ef5c15954b10` · `ed630cc2c873b091` | Identificadores de los clientes ScreenConnect no autorizados. Microsoft, ConnectWise y Huntress | Alta | Detección y caza |
| artefacto | Servicio `Windows Update Agent` con `UpdateConnect.ClientService.exe` | Cliente no autorizado de la segunda oleada | Alta | Detección y caza |
| artefacto | Operadores `Addmin` y `rmmserver` | Nombres asociados al atacante en los registros de ScreenConnect, según ConnectWise | Moderada | Caza |
| filepath | `C:\ProgramData\RelayTrap` | Directorio de scripts de persistencia | Alta | Detección y caza |
| filepath | `C:\Windows\Temp\sc.msi` | Instalador descargado | Alta | Detección |
| filepath | `%TEMP%\SCKitBundle` · `%TEMP%\SCKit\trapkit\payload` | Extracción del paquete y preparación del payload | Alta | Detección |
| artefacto | Valor `RelayTrapLiteAlert` en la clave `Run` de máquina | Persistencia con nombre propio | Alta | Detección y caza |
| artefacto | Tarea programada `TrapWatch`, con `-PollSeconds 10` | Vigilante de persistencia, ejecutado como SYSTEM | Alta | Detección y caza |
| pattern | `c=Exploited<N>` · `c=ExploitedNOTUSA` | Marca en la petición del instalador: primera y segunda oleada | Alta | Detección en egreso y línea de órdenes |
| pattern | `%TEMP%\k<32 hex>.ps1` | Script temporal del cargador | Moderada | Detección por patrón |
| pattern | `/EadF.php?p=1..6&m=<MachineGuid>` | Protocolo de recuperación escalonada | Alta | Detección en egreso |
| servicio | `gotdns.org` · `homedns.org` · `from-ak.com` | **Servicios legítimos de DNS dinámico** usados para los relés. Bloquear el dominio completo rompe a terceros | Alta | Bloqueo del subdominio concreto únicamente |
| herramienta | ConnectWise ScreenConnect | **Producto legítimo.** El abuso está en la instancia a la que apunta el cliente, no en el binario | Alta | Inventario, nunca bloqueo |

## Anexo B — Fuentes y valoración

| # | Fuente | Fecha | Admiralty | Nota |
|---|---|---|---|---|
| 1 | Microsoft Threat Intelligence, *SCKit abuses ScreenConnect…* | 2026-11-13 | **B1** | **Leída en original y completa** el 2026-12-23 (§3.3-ii) |
| 2 | ConnectWise, centro de avisos | 2026-11-11 a 16 | **B1** | **Leída en original** el 2026-12-23. Última actualización de este aviso: 2026-11-16 (§3.3-iii) |
| 3 | Medición propia de resolución DNS y titularidad | 2026-11-22 02:36 UTC y noche del 23-12-2026 en Chile (02:33 UTC del día siguiente) | **A1** | Reproducible; método en el `Anexo D` |
| 4 | Cobertura secundaria (BleepingComputer, Field Effect, Acronis) | 2026-11 a 12 | **C3** | Consultada para contraste |
| 5 | Huntress, *SCKit Worm Installs Rogue ScreenConnect Clients…*, `huntress.com/blog/sckit-worm-rogue-screenconnect` | 2026-11-11, actualizado el 13 | **B1** | **Leída mediante extractor automático**, no en bruto (§3.3-iii). Base de `KJ-6` y `KJ-8` |
| 6 | Blackpoint Cyber, *SCKit Turns Remote Support Into an Attack Platform*, `blackpointcyber.com/blog/screenconnect-attack-sckit/` | 2026-11 | **B1** | Leída en original. Prueba de laboratorio de `KJ-1` |
| 7 | CISA, catálogo de vulnerabilidades explotadas, versión 2026.12.23; NVD y repositorio de avisos de ConnectWise para los dos CVE | 2026-12-23 | **A1** | Leídos en original. Base de `KJ-2` |
| 8 | Shodan InternetDB, consulta pasiva de las cinco direcciones | 2026-12-23 | **B2** | Fecha de observación de la fuente no declarada. Enlace de `KJ-5` |


**B.1 — Lo que se consultó y no se reproduce.** «400+ entornos comprometidos» circula en
cobertura secundaria y contradice a su propia fuente (`KJ-6`). **La versión 1.0 incluía aquí
también los «288 equipos en 48 organizaciones», y era un error**: es el recuento de Huntress
sobre sus propios clientes.

## Anexo C — Léxico

Probabilidad y confianza se declaran por separado, según ICD 203. Probabilidad:
*casi con certeza* (≥99 %), *muy probable* (80–95 %), *probable* (55–80 %),
*posibilidad real* (45–55 %), *improbable* (20–45 %), *muy improbable* (5–20 %).
Confianza: *alta*, *moderada*, *baja*, y mide la calidad de la base, no la fuerza del juicio.

## Anexo D — Método: comprobar la higiene de los indicadores de un aviso antes de ingerirlos

**El problema.** Un aviso de primer nivel publica dominios y direcciones. La ingesta
resuelve los dominios y añade todo a la lista de bloqueo. Si alguno está detrás de una red
de distribución de contenidos, la lista corta a terceros y el fallo es **silencioso**:
nadie relaciona la caída de un servicio con la lista que se cargó anteayer.

**Es la segunda vez en un mes.** `CTI-2026-044` lo documentó en el aviso conjunto
`AA26-293A`, donde cuatro de nueve direcciones eran Cloudflare, GitHub y Google. Aquí son
cuatro de siete. **No es un descuido de un aviso concreto: es una propiedad de publicar
indicadores de infraestructura moderna.**

**El procedimiento, que cuesta dos minutos por aviso:**

1. **Resolver cada dominio** del aviso, no solo leer las direcciones que publica:
   `dig +short <dominio> A`. Las direcciones peligrosas suelen ser las que el aviso **no**
   lista, porque aparecen al resolver.
2. **Consultar la titularidad** de cada dirección resultante. Las tres señales que
   descalifican el bloqueo son: **lista blanca** del servicio de reputación, **uso
   declarado «Content Delivery Network»**, e **ISP en la lista de infraestructura
   compartida**. Ojo: *Data Center/Web Hosting* con puntuación cero **no** descalifica —
   describe cualquier servidor privado virtual, incluido el del adversario
   (`tools/cti_enriquecer.py`, regla `N1`).
3. **Separar en la tabla** lo bloqueable de lo que no, con tipo distinto. En esta cartera,
   `ipv4` entra en los agregados planos y `artefacto` no: el tipo es el mecanismo, no una
   etiqueta descriptiva.
4. **Consultar los servidores de nombres** (`dig +short <dominio> NS`). Si varios dominios
   del aviso comparten par, hay un vínculo de cuenta y una señal que dura más que
   cualquier dirección.
5. **Preferir la caza por dominio** en los registros de DNS recursivo. Sobrevive a la
   rotación de direcciones y no se contamina con la infraestructura compartida.

**El criterio que resume todo:** *una dirección detrás de una red de distribución de
contenidos no identifica a nadie.* El nombre sí.

## Anexo E — Marcos empleados

MITRE ATT&CK Enterprise v20.2 para los procedimientos; ICD 203 para el lenguaje
estimativo; código Admiralty para la valoración de fuentes.

## Anexo F — Paquete legible por máquina

Los indicadores de este informe se exportan a `ioc_index.csv` con su tipo, contexto,
confianza y acción permitida. Las entradas con tipo `artefacto`, `servicio` y
`herramienta` **no** entran en `ioc_ipv4.txt` ni en `ioc_url.txt` por diseño.

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| 1.1 | 2026-12-23 | **Revalidación con las fuentes primarias leídas completas y segunda medición de DNS y titularidad.** `KJ-4` **refutado**: la infraestructura no está concentrada en DataWagon; los dos relés han cambiado de alojador. `KJ-2` modificado: la entrada tiene CVE propio, `CVE-2026-127063`, sin corrección, y se añade el alta de `CVE-2026-84869` en CISA KEV, **anterior a la versión 1.0, que la omitía**. `KJ-6` modificado: las cifras de Huntress se habían descartado por error. `KJ-8` nuevo: segunda oleada del 13-11-2026. `KJ-1`, `KJ-3` y `KJ-5` revalidados; **`KJ-7` no revalidado**. Se cierran `G-1` y `G-2`. En el `Anexo A`: un dominio, dos direcciones, tres SHA-256, dos CVE e identificadores de cliente nuevos; ninguna dirección ha pasado a infraestructura compartida ni a otro titular, así que ninguna pierde el bloqueo, pero las de alojamiento llevan fecha de revisión. La caducidad se extiende treinta días | Célula CTI |
| 1.0 | 2026-11-21 | Emisión inicial. Establece tres cosas que la cobertura de la campaña no sostiene: que el gusano es **diseño y no propagación observada** (`KJ-1`), que el parche de septiembre **no cubre la vía de entrada** (`KJ-2`), y que la cifra de 400 entornos es un **denominador de exposición y no de compromiso** (`KJ-6`). Aporta medición propia de resolución y titularidad que encuentra **cuatro direcciones de Cloudflare entre los destinos de los indicadores publicados** (`KJ-3`), la concentración en DataWagon (`KJ-4`) y el par de servidores de nombres compartido (`KJ-5`). `Anexo D` con el procedimiento de higiene de indicadores de un aviso, que es la segunda vez que esta cartera lo necesita | Célula CTI |

## Anexo H — Realimentación del consumidor

Este informe cambia si aparece: una propagación de extremo a técnico documentada
(`I-1`), un dominio nuevo con el mismo par de servidores de nombres (`I-2`), o una
atribución con nombre (`I-3`). Quien observe cualquiera de las tres, que lo diga.
