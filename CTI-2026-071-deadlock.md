---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-071"
version: "1.2"
tipo: "Perfil de operación de extorsión"
foco_regional: "Chile con CERO víctimas medidas, corregido el 06-12-2026 · Latinoamérica 13 de 116, la SEGUNDA proporción del lote"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "DEADLOCK · DeadLock · `Deadlock`"
fecha: "2026-12-02"
caduca: "2027-01-31"
distribucion: "Actualizado el 2026-12-23 con el primer incidente de este actor que la propia organización afectada reconoce, una universidad pública argentina que no figura en su sitio de filtración (`KJ-12`, §O-4.2). **CORRECCIÓN MAYOR del 06-12-2026 (v1.1): este actor NO tiene víctimas chilenas. Las dos que la v1.0 publicaba en su título, en su `KJ-5` y en su veredicto de relevancia describen, según el campo de descripción de la MISMA entrada del censo que las etiqueta de chilenas, una empresa de Bucaramanga (Colombia) y un fabricante de tuberías de Indonesia.** La proporción latinoamericana baja de 15 de 116 (12,9 %) a 13 de 116 (11,2 %), y con ella cae la afirmación de que es la mayor del lote: `CTI-2026-072` mide 14,6 % y es la mayor. **La misma lectura refuerza `KJ-3`: una tercera entrada etiquetada de argentina es española, de modo que el bloque del 10-07-2026 es 61 % europeo y no 59 %, y la frase del fabricante que `KJ-3` corrige queda aún mejor descrita como instantánea del volcado.** Se añade `KJ-11` con el alcance medido del defecto en el censo entero. Caducidad NO extendida: no se han revalidado los juicios técnicos. Elaborado con el análisis de malware de un fabricante de sistema operativo del 10-08-2026 leído en original, más CUATRO MEDICIONES PROPIAS fechadas el 02-12-2026: el histórico completo por grupo (116 entradas), las tres señales de fechado habituales aplicadas a la vez, el solape cruzado contra las 227 marcas del censo y los históricos de otros tres actores, y la telemetría viva de espejos. **Este actor operó once meses antes de tener sitio donde publicar —cifrador visto en julio de 2025, sitio estrenado en junio de 2026—, de modo que su primer bloque grande es acumulado por construcción, y ninguna de las tres señales de relleno habituales decide ese día.** **La frase geográfica del fabricante —«más de la mitad de las víctimas en Europa»— describe ese volcado y no la operación en curso: el bloque es 59 % europeo y el resto de sus reclamaciones el 33 %.** **El catálogo público declara DOS espejos donde el fabricante publica CINCO: la telemetría de tercero está incompleta en un 60 % para este actor.** **Y su cero de solape con los dos ecosistemas que el fabricante nombra NO refuta esa afirmación: es la firma esperada de un afiliado que despliega un segundo cifrador.** La colección se disparó al revisar un mapa de priorización de un proveedor comercial de inteligencia; ese mapa NO se cita como fuente y ninguna afirmación se apoya en él, conforme a `CTI-2026-031` §B.1, y el nombre propietario con que ese proveedor rotula a este actor NO se reproduce. **ADVERTENCIA: las dos direcciones de contrato y los seis puntos de acceso a la cadena de bloques del `Anexo A` NO son bloqueables: los puntos de acceso son infraestructura pública compartida por toda la red.** Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-071
## DEADLOCK: el cifrador que guarda su sitio en una cadena de bloques pública, y el volcado de sesenta y cuatro que ningún instrumento decidía
### Ninguna víctima chilena —las dos que se le atribuían son colombiana e indonesia—, la segunda proporción latinoamericana del lote, y once meses operando antes de tener sitio donde publicar

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-071` |
| Versión | **1.2 — 2026-12-23** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión |
| Actor | **`DEADLOCK`**. El catálogo no le declara alias. **Y no es exactamente un grupo:** el fabricante que lo analizó dice que su cifrador *«lo despliegan varios grupos»*, de modo que la marca designa un **programa de cifrado compartido** y no un equipo |
| Lo que la distingue | **Guarda la dirección de su servidor de conversación y el contenido de su blog de filtraciones en dos contratos de una cadena de bloques pública.** No hay dominio que incautar: el contenido se lee con una llamada de sólo lectura a cualquiera de seis puntos de acceso públicos. En este mismo lote hay un actor cuyo sitio **sí** fue incautado, y los dos juntos son el argumento de §E-4 |
| Foco regional | **Chile: CERO víctimas medidas.** Las dos que la v1.0 contaba son, por la descripción de su propia entrada, colombiana e indonesia (`KJ-5`, `KJ-11`). **Latinoamérica: 13 de 116 (11,2 %), la SEGUNDA proporción del lote tras el 14,6 % de `CTI-2026-072`.** Y el cifrador **se autodestruye en sistemas con idioma ruso, de la Comunidad de Estados Independientes y algunos de Oriente Medio: el español NO está excluido** |
| Horizonte | **Operativo: campaña viva y joven.** Primera entrada el 15-06-2026, última el 01-12-2026. **Cinco meses y medio de sitio**, sobre once meses previos de operación sin él |
| Caducidad | **2027-01-31 (60 días), NO extendida por la v1.1 ni por la v1.2:** los dos cambios son de victimología y no revalidan ningún juicio técnico. Las dos direcciones de contrato de §X-3 son permanentes por naturaleza de la cadena; lo que caduca es el reparto geográfico de §O-4 |
| Origen de los datos | **Análisis de malware de un fabricante de sistema operativo del 10-08-2026, leído en original**, más **cuatro mediciones propias del 02-12-2026**: histórico por grupo (116 entradas), los tres instrumentos a la vez, solape cruzado contra 227 marcas más tres históricos completos, y telemetría de espejos |
| Relación con otros informes | **Aporta el cuarto discriminante de fechado**, que decide lo que `CTI-2026-068`, `CTI-2026-069` y `CTI-2026-070` dejaban indecidible. **Conecta con `CTI-2026-047`**: el fabricante atribuye el despliegue a un afiliado de los dos ecosistemas que aquel informe cubre, y §O-5 mide qué se espera de eso. Comparte una víctima con `CTI-2026-014`, una con `CTI-2026-042` y una con `CTI-2026-046` |
| Paquete legible por máquina | Las tablas `cti:ioc` del `Anexo A` alimentan `ioc_index.csv`. **Dos direcciones de contrato con tipo `artefacto` y acción «prohibido bloquear»**, cinco dominios y espejos, un `sha256`, los nombres de nota como `filename` y las conductas del cifrador como `pattern`. **Los seis puntos de acceso a la cadena van con prohibición expresa de bloqueo** y se explica por qué en §A.5 |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **El 55 % de sus reclamaciones —64 de 116— entró en una ventana de veintitrés minutos el 10-07-2026, y ninguna de las tres señales de relleno habituales se pronuncia sobre ese día.** El 10-07-2026 entraron **64 de las 116 entradas, el 55 %**, en una ventana de 23 minutos. El instrumento de la tasa de `CTI-2026-068` no se activa: **0,046 entradas por segundo**. El de las fechas de `CTI-2026-069` es **ciego**: el **100 %** de las 64 lleva la fecha de ataque al valor por omisión. El de los duplicados de `CTI-2026-070` da **cero**: los 64 dominios son nuevos. Valoramos **casi con certeza** *(≥99 %)* que sea el caso exacto que la brecha `G-1` de `CTI-2026-069` describía como indetectable, porque se han aplicado los tres y ninguno habla. **Confianza: alta.** *Base:* §O-3, medición propia del 02-12-2026. *Consecuencia:* hacía falta un discriminante que no saliera del censo, y es `KJ-2`.

**KJ-2.** **Operó once meses sin sitio donde publicar —cifrador visto en julio de 2025, sitio estrenado en junio de 2026—, de modo que su primer bloque grande es acumulado por construcción.** La fuente abierta sitúa la primera observación del cifrador en **julio de 2025** y el estreno del sitio de filtración en **junio de 2026**: **once meses de operación sin sitio donde publicar.** Un actor que estrena sitio tras once meses de actividad **no tiene más opción que volcar acumulado**, y por eso el primer bloque grande es retrospectivo por construcción, sin que haga falta leerlo en ninguna fecha. Tres señales propias lo confirman: el bloque cae **25 días después** del alta de la marca y no en ella —así que no es ingesta del agregador—; **ninguno** de sus 64 dominios estaba publicado antes —así que no es republicación—; y el **98 %** trae enlace de reclamación frente al **37 %** del resto del expediente. Valoramos **muy probable** *(80–95 %)* que el bloque sea volcado de acumulado del propio actor. **Confianza: moderada-alta.** *Base:* §O-3.1. *Consecuencia de método:* **el hueco entre la fecha de primera observación del actor y la fecha de estreno de su sitio es un dato que hay que buscar SIEMPRE antes de leer el primer bloque grande de un expediente**, y no está en el censo: está en la fuente abierta.

**KJ-3.** **Y de ahí sale una corrección a la frase geográfica del propio fabricante.** Su análisis afirma, a julio de 2026, *«más de la mitad de las víctimas reclamadas en Europa»*. Medido: el bloque del 10-07-2026 es **59 % europeo**, y el resto del expediente —las 52 entradas de los cinco meses siguientes— es **33 %**, con Estados Unidos subiendo de 3 a 8. Valoramos **casi con certeza** *(≥99 %)* las dos proporciones, y **muy probable** *(80–95 %)* que la frase del fabricante describa el acumulado volcado y no la operación en curso. **Confianza: alta para la medición, moderada-alta para la lectura.** *Base:* §O-4. *Consecuencia:* quien tome «más de la mitad en Europa» como perfil actual del actor está leyendo **la instantánea de un volcado de un día**. El perfil de los cinco meses posteriores es distinto y más repartido.

**KJ-4.** **No hay dominio que incautar, y eso está diseñado así.** El fabricante documenta **dos contratos** en una cadena de bloques pública: uno guarda la dirección del servidor de conversación con la víctima y otro **guarda las entradas del blog de filtraciones del actor**. La página de recuperación que se deja en el equipo cifrado lee los dos con llamadas de **sólo lectura** contra **seis puntos de acceso públicos**, sin necesidad de monedero. Su propia frase es que así evita *«infraestructura basada en dominios que puede ser incautada o retirada»*. Valoramos **casi con certeza** *(≥99 %)* el diseño, porque las direcciones de contrato están publicadas y son verificables por cualquiera. **Confianza: alta.** *Base:* §X-3. *Consecuencia:* **la contramedida clásica —incautar el sitio— no se puede aplicar a la parte del sistema que está en la cadena**, y §E-4 desarrolla qué queda.

**KJ-5.** **Este actor no ha reclamado ninguna víctima chilena, y su cifrador sigue sin excluir el español.** Las dos entradas que la v1.0 de este informe daba por chilenas describen, en el campo de descripción de la misma entrada que las etiqueta de Chile, **una empresa de Bucaramanga (Colombia)** y **un fabricante de tuberías de Indonesia**; ninguna de las dos lleva dominio `.cl`. El reparto corregido deja Chile en **cero** y Colombia en **dos**. Lo que no cambia es el programa: el análisis del fabricante documenta que el cifrador **se autodestruye** al detectar identificadores de idioma ruso, de la Comunidad de Estados Independientes y algunos de Oriente Medio, y **el español no figura en la lista de exclusión**. Valoramos **casi con certeza** *(≥99 %)* que las dos reclamaciones no sean chilenas, porque las dos descripciones son explícitas y proceden de la propia fuente que las etiquetó mal, y **casi con certeza** *(≥99 %)* la lista de exclusión, que es del análisis en original. **Confianza: alta.** *Base:* §O-4.1 y §T-1, remedición propia del 06-12-2026. *Consecuencia:* la región sigue dentro del alcance por diseño del programa —nada en él la evita—, pero **esa afirmación ya no se apoya en ninguna víctima chilena, sino sólo en la lista de exclusión y en el 11,2 % latinoamericano**, y la relevancia chilena de §3.5 baja de MEDIO a BAJO.

**KJ-6.** **El catálogo público declara dos espejos donde el fabricante publica cinco: la telemetría de tercero está incompleta en un 60 % para este actor.** El catálogo registra un servicio oculto y un dominio de Internet abierta. El análisis del fabricante nombra esos dos **más tres dominios de Internet abierta que el catálogo no tiene**. Valoramos **casi con certeza** *(≥99 %)* la discrepancia, porque son dos listas publicadas y comparables. **Confianza: alta.** *Base:* §X-4. *Consecuencia:* quien vigile a este actor **sólo** por la telemetría del agregador está ciego a tres quintas partes de sus puntos de publicación. Es una medida concreta de un límite que esta cartera venía afirmando en general.

**KJ-7.** **El cero de solape con los dos ecosistemas que el fabricante nombra NO refuta su afirmación: es la firma que cabe esperar.** El fabricante dice que el cifrador *«lo despliegan varios grupos, entre ellos un afiliado de los ecosistemas de Lynx e INC»*. Medido contra los catálogos de esas dos marcas —291 y 695 dominios—: **cero víctimas comunes**. Valoramos **probable** *(55–80 %)* que el cero sea **compatible y no contradictorio**, porque un afiliado que despliega un segundo cifrador lo hace **sobre víctimas distintas**: si usara las mismas, estaría cobrando dos veces por la misma intrusión. **Confianza: moderada.** *Base:* §O-5. *Consecuencia de método, y es el tercer sentido del cero de solape que esta cartera registra:* ya no son sólo «no hay sucesión de catálogo» y «marca nueva del mismo operador». El tercero es **«el mismo afiliado con dos cifradores»**, y los tres producen el mismo cero. **El cero de solape no distingue entre ellos y nunca debe leerse como ausencia de relación.**

**KJ-8.** **Los veredictos de gravedad caducan, y hay uno medible.** En junio de 2026, con el
sitio recién estrenado y unas ochenta entradas, un proveedor calificó la amenaza de
**probablemente baja**. Cinco meses después el expediente tiene **116 entradas**, la segunda
proporción latinoamericana del lote y un análisis de fabricante de sistema
operativo dedicado a su cifrador. Valoramos **casi con certeza** *(≥99 %)* el contraste de
cifras. **Confianza: alta.** *Base:* §E-5. *Consecuencia:* un veredicto de gravedad emitido en
el **primer mes** de un sitio de filtración mide el sitio, no al actor —que llevaba once meses
operando (`KJ-2`)—. La caducidad se fija en sesenta días por esta razón, y el caso da la medida
de por qué.

**KJ-9.** **El recuento público se queda corto y las tres cifras de proveedor están por debajo de nuestro histórico.** Las fuentes consultadas dan «más de 80» (julio de 2026), 96 (agosto) y entre 111 y 115 (otoño). Nuestro histórico por grupo del 02-12-2026 tiene **116 entradas y 109 dominios distintos**, con sólo **6** entradas sin dominio y **5** sin país —la mejor completitud de los cuatro expedientes del lote—. Valoramos **casi con certeza** *(≥99 %)* las cifras propias. **Confianza: alta.** *Base:* medición propia del 02-12-2026 sobre el histórico por grupo, frente a tres cifras de cobertura de grado `C3`. *Consecuencia:* por una vez el recuento no plantea problema de duplicados —la duplicación interna es de **una** entrada sobre 110, el 0,9 %— y el intervalo de víctimas distintas es estrecho: **entre 109 y 115**.

**KJ-10.** **El cifrador está diseñado para no llamar la atención de la vigilancia de rendimiento, y eso es una pérdida de detección.** El análisis documenta **limitación por recursos**: el cifrado se pausa cuando el uso de memoria pasa del **29 %** o la carga de procesador del **70 %**. Valoramos **casi con certeza** *(≥99 %)* el dato, que es del análisis en original. **Confianza: alta.** *Base:* §T-1, análisis del fabricante leído en original. *Consecuencia defensiva:* la señal clásica de un cifrado en curso —un equipo al cien por cien de procesador— **este cifrador la evita a propósito**. Quien dependa de alertas de rendimiento para detectar cifrado no verá este. Lo que sí deja: borrado de registros de sucesos, vaciado de la papelera y **desactivación de los servicios de copia de seguridad y de instantáneas**, que son tres señales anteriores al cifrado.

**KJ-11.** **Dos de cada veinticinco reclamaciones que este actor y sus pares presentan como de un país prioritario describen una organización de otro país.** Medido sobre el censo de 2026 completo: de **661 entradas etiquetadas con uno de los seis países prioritarios, 57 —el 8,6 %— llevan una descripción que nombra un país distinto**. El reparto: México 11,6 %, Perú 11,6 %, Argentina 9,3 %, **Chile 8,3 %**, Colombia 7,7 %, Brasil 6,0 %. Para Chile son **al menos 6 de 48**, y dos de esas seis son las de este expediente. El discriminante más barato es el cruce de dos campos: de las 48 entradas etiquetadas de Chile, **13 tienen a la vez dominio `.cl` y descripción que nombra Chile** —y ninguna de ésas ha fallado—, mientras que **17 no tienen ni lo uno ni lo otro** y es en ese cuadrante donde están todas las fallidas encontradas. Valoramos **casi con certeza** *(≥99 %)* las seis de Chile, porque cada una se lee en su propia descripción, y **probable** *(55–80 %)* que el 8,6 % sea un suelo y no el valor verdadero: la prueba sólo busca una lista cerrada de gentilicios y no vio a Indonesia hasta que se amplió. **Confianza: alta para los casos, moderada para la tasa.** *Base:* §X-6, medición propia del 06-12-2026 sobre las 10.155 entradas del censo de 2026. *Consecuencia de método:* **antes de usar una reclamación como nacional hay que leer la descripción de la misma entrada, y no sólo su campo de país** — y esta cartera lo había hecho mal en dos informes publicados, éste y `CTI-2026-014`.

**KJ-12.** **DEADLOCK cifró en diciembre de 2026 los sistemas centrales de la Universidad Tecnológica Nacional argentina, incluidas las copias de seguridad accesibles por red, y no la ha publicado como víctima.** La universidad detectó el ataque el 07-12-2026 y reconoció acceso no autorizado a sus servidores principales y cifrado de sistemas y bases de datos. Se recuperó con **copias en cinta, desconectadas de la red**, sin contactar con el atacante. El 23-12-2026 el expediente público del actor sigue en **116 entradas, la última del 01-12-2026, y la universidad no está entre ellas**. Valoramos **casi con certeza** *(≥99 %)* el ataque, que la institución declaró, y **muy probable** *(80–95 %)* que el cifrador fuera DEADLOCK: lo afirman fuentes cercanas a la recuperación, por la nota hallada en los equipos, y no el comunicado. **Confianza: alta para el hecho, moderada para la marca.** *Base:* §O-4.2. *Consecuencia:* **contra este actor la copia que cuenta es la que no se alcanza desde la red**, y su sitio de filtración no sirve para saber a quién ha atacado en la región.

> **Qué cambiaría estos juicios.** Cuatro falsadores: **(1)** que aparezca una víctima compartida con cualquiera de los dos ecosistemas nombrados, lo que convertiría `KJ-7` en afirmación positiva en vez de compatibilidad; **(2)** que la fecha de primera observación del cifrador se corrija y resulte posterior al estreno del sitio, lo que derrumbaría `KJ-2` y con él el cuarto discriminante; **(3)** que los contratos de la cadena dejen de responder, lo que indicaría que la infraestructura sí era alcanzable; **(4)** que la proporción latinoamericana caiga a cero en los próximos dos meses, lo que haría de `KJ-5` una coincidencia del volcado; **(5)** que alguna de las seis entradas chilenas descartadas en `KJ-11` resulte ser de una filial chilena de la empresa extranjera que su descripción nombra, lo que devolvería la reclamación al país sin que la descripción estuviera mal.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

DEADLOCK trae un problema de medición antes que un perfil: **el 55 % de sus entradas se publicó
el mismo día**, y las tres señales que distinguen un bloque del adversario de uno del agregador
**no dicen nada** sobre él. El de la tasa no se activa porque el bloque tardó veintitrés
minutos. El de las fechas es ciego porque las sesenta y cuatro entradas llevan la fecha de
ataque al valor por omisión. El de los duplicados da cero porque los sesenta y cuatro dominios
son nuevos. Es, exactamente, la brecha que el informe de ayer declaró indetectable.

**Lo que lo decide no está en el censo.** Está en una pregunta que ningún instrumento hacía:
**¿cuándo existió el sitio de filtración?** La fuente abierta sitúa la primera observación
del cifrador en julio de 2025 y el estreno del sitio en junio de 2026. **Once meses operando
sin dónde publicar.** Un actor en esa situación no tiene más opción que volcar acumulado
cuando por fin estrena, de modo que el primer bloque grande es retrospectivo **por
construcción**, sin necesidad de leer ninguna fecha. Tres señales propias lo confirman y
§O-3.1 las detalla.

De paso, eso corrige una frase del propio fabricante que analizó el cifrador. Dice, a julio
de 2026, que más de la mitad de las víctimas están en Europa. **Medido: el bloque de ese mes
es 59 % europeo, y los cinco meses posteriores son el 33 %**, con Estados Unidos subiendo de
tres a ocho. La frase describe el volcado, no la operación. Quien la tome como perfil actual
está leyendo la instantánea de un día.

**Del actor en sí, lo que importa es que no tiene sitio que incautar.** Guarda la dirección
de su servidor de conversación y **el contenido de su blog de filtraciones** en dos contratos
de una cadena de bloques pública, y la página de recuperación que deja en el equipo cifrado
los lee con llamadas de sólo lectura contra seis puntos de acceso públicos. Su diseñador lo
dice sin rodeos: así se evita *«infraestructura basada en dominios que puede ser incautada»*.

**Y en este mismo lote hay un actor cuyo sitio sí fue incautado.** Los dos informes son las
dos mitades de un argumento: la incautación de infraestructura funciona contra quien tiene
infraestructura que incautar, y hay quien ya ha dejado de tenerla. §E-4 desarrolla qué queda
cuando la contramedida clásica no aplica, y la respuesta no es cómoda.

**Para Chile este actor no tiene ninguna víctima.** Las dos que la versión anterior de este
informe le atribuía resultaron ser colombiana e indonesia al leer la descripción de su propia
entrada (`KJ-5`, `KJ-11`). Queda un dato de diseño que conviene leer despacio: el cifrador
**se autodestruye** al detectar idioma ruso, de la Comunidad de Estados Independientes y
algunos de Oriente Medio. **El español no está en esa lista.** La proporción latinoamericana
de este actor es del 11,2 %, la segunda de los cuatro del lote, y no hay nada en el programa
que desaliente a la región.

Queda un apunte sobre fiabilidad de fuentes que esta cartera tendrá que recordar. **El
catálogo público que alimenta nuestra vigilancia declara dos puntos de publicación de este
actor; el fabricante publica cinco.** Tres de cada cinco no están en la telemetría que
usamos. Y en junio de 2026, cuando el sitio llevaba un mes, un proveedor calificó la amenaza
de probablemente baja — un veredicto que medía el sitio y no al actor, que llevaba once meses
trabajando.

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

1. **¿Qué decide un bloque que los tres instrumentos no deciden?** El hueco entre la primera
   observación del actor y el estreno de su sitio. §O-3.1.
2. **¿Qué se hace contra un actor sin infraestructura incautable?** §E-4.
3. **¿Cuántas víctimas chilenas y con qué perfil regional, una vez descontadas las que el censo etiqueta mal?** §O-4 y §X-6.
4. **¿Qué fiabilidad tiene la telemetría de espejos que usamos a diario?** §X-4.

### 3.2 Qué NO responde

- **No da vector de acceso inicial.** El análisis del fabricante no lo trata y ninguna otra
  fuente de grado suficiente lo da. `G-1`. Es la brecha más grave del informe.
- **No verifica ninguna reclamación de víctima.** Y las dos que daba por chilenas no lo son: `KJ-5`, `G-3`.
- **No decide si hay un grupo detrás o varios.** El fabricante dice que el cifrador lo
  despliegan varios; cuántos y cuáles, no se sabe. `G-2`.
- **No publica dirección IP alguna**: el análisis del fabricante no publica ninguna.
- **No examinó la muestra.** Todo lo técnico de §T-1 viene del análisis publicado.

### 3.3 Fuentes y grados

<!-- cti:table highlight="propia" -->

| Fuente | Tipo | Cred. | Info. | Nota |
|---|---|---|---|---|
| **Análisis de malware de un fabricante de sistema operativo, 10-08-2026, leído en original** | Fabricante con telemetría propia | **B** | **2** | Fuente fundacional de §T-1, §X-3 y de `KJ-4`, `KJ-7`, `KJ-10`. Publica direcciones de contrato verificables de forma independiente, lo que eleva su comprobabilidad |
| **Medición propia — histórico por grupo**, 02-12-2026 | Propia | **A** | **1** | 116 entradas. Base de `KJ-1`, `KJ-3`, `KJ-5`, `KJ-9` |
| **Medición propia — los tres instrumentos**, 02-12-2026 | Propia | **A** | **1** | Base de `KJ-1` |
| **Medición propia — solape cruzado**, 02-12-2026 | Propia | **A** | **1** | Contra 227 marcas más tres históricos completos. Base de `KJ-7` |
| **Medición propia — telemetría de espejos**, 02-12-2026 | Propia | **A** | **1** | Base de `KJ-6` |
| Catálogo de grupos del agregador público | OSINT agregado | **D** | **4** | Fecha de alta y dos espejos. **Es la fuente que `KJ-6` mide incompleta** |
| **Prensa especializada argentina** (Dark News, reproducida por Clarín y por una facultad de la propia universidad), 18-12-2026 | OSINT | **B** | **2** | Base de `KJ-12`. Cita los comunicados fechados de la institución; la marca del cifrador procede de fuentes sin nombre. **Los comunicados no se leyeron en original** |
| Cobertura y rastreadores sobre fechas de estreno y recuentos | OSINT | **C** | **3** | Base del hueco de once meses de `KJ-2` y de las tres cifras de `KJ-9`. **Discrepan entre sí** sobre la fecha de primera observación |
| Valoración de gravedad de un proveedor, junio de 2026 | OSINT | **C** | **3** | Se cita **sólo** para `KJ-8`, que es un juicio sobre caducidad de veredictos y no sobre el proveedor |
| `CTI-2026-068`, `069`, `070` | Propia (cartera) | **A** | **1** | Los tres instrumentos que aquí se aplican y resultan insuficientes |

### 3.4 Lo que esta cartera hizo distinto esta vez

**Se admitió que los instrumentos propios no bastaban, en vez de forzar una lectura.** El
bloque de sesenta y cuatro podía haberse declarado «publicación del actor» por descarte,
que es lo que los tres instrumentos sugieren si uno no mira el hueco. Se buscó un dato fuera
del censo y se encontró.

**Se midió una afirmación del fabricante en vez de reproducirla.** «Más de la mitad en
Europa» era citable tal cual. Medida, resulta ser cierta del volcado y falsa de los cinco
meses siguientes, y ese matiz cambia cómo se prioriza.

**Se midió la fuente que esta cartera usa a diario.** `KJ-6` no habla del actor: habla de
nuestra propia telemetría, y dice que para este actor le faltan tres de cinco puntos de
publicación.

### 3.5 Veredicto

<!-- cti:table highlight="MEDIO" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — victimología** | **BAJO** *(era MEDIO en la v1.0)* | **Cero víctimas chilenas medidas:** las dos que se contaban son colombiana e indonesia. `KJ-5`, `KJ-11` |
| **Relevancia para Latinoamérica** | **MEDIO-ALTO** *(sin cambio)* | **11,2 %, la segunda proporción del lote** tras `CTI-2026-072`, y sin exclusión de idioma español en el programa. El descuento de dos entradas no cambia la casilla. `KJ-5` |
| **Actividad actual** | **ALTA** | Última entrada el 01-12-2026, cinco meses y medio de sitio |
| **Resistencia a la incautación** | **ALTA, y por diseño** | Contenido del blog y dirección del servidor en contratos de cadena pública. `KJ-4` |
| **Detectabilidad del cifrado por rendimiento** | **BAJA, y por diseño** | Limitación deliberada al 29 % de memoria y 70 % de procesador. `KJ-10` |
| **Fiabilidad del expediente público** | **MEDIA**: un bloque del 55 % que los tres instrumentos no deciden, resuelto por fuera | `KJ-1`, `KJ-2` |
| **Completitud del expediente** | **ALTA**: 6 entradas sin dominio y 5 sin país de 116 | `KJ-9`. La mejor del lote |
| **Fiabilidad de nuestra telemetría para este actor** | **BAJA: faltan 3 de 5 espejos** | `KJ-6` |
| **Conocimiento del vector de acceso** | **NULO** | `G-1`. Ninguna fuente de grado suficiente lo da |
| **Aporte metodológico a la cartera** | **ALTO** | Cuarto discriminante de fechado y el tercer sentido del cero de solape. `KJ-2`, `KJ-7` |

---

# NIVEL ESTRATÉGICO

## E-1. Qué clase de cosa es esto, que no es exactamente un grupo

<!-- cti:detalle -->

El análisis del fabricante contiene una frase que obliga a cambiar el vocabulario de todo el
informe: el cifrador *«lo despliegan varios grupos, entre ellos un afiliado de los
ecosistemas de Lynx e INC»*.

De modo que **la marca no designa un equipo, designa un programa de cifrado que varias manos
usan.** Las consecuencias son concretas y conviene enumerarlas porque cambian cómo se lee
todo lo demás:

- **El vector de acceso inicial no tiene por qué ser uno.** `G-1` no es sólo que no lo
  sepamos: es que **puede no existir una respuesta única**, igual que ocurría con el programa
  de afiliados de `CTI-2026-070`.
- **El reparto geográfico puede cambiar sin que cambie nada técnico**, por entrada de un
  operador nuevo con su propia cartera de objetivos.
- **La víctima colombiana y la víctima polaca pueden no tener nada que ver entre sí** más que
  el programa que les cifró los ficheros.
- **Y la atribución a un afiliado de otros dos ecosistemas no se refuta con el solape de
  catálogo** (`KJ-7`, §O-5).

## E-2. La infraestructura que no se puede incautar

<!-- cti:detalle -->

Dos contratos en una cadena de bloques pública, con sus direcciones publicadas por el
fabricante y verificables por cualquiera:

<!-- cti:table highlight="blog de filtraciones" -->

| Contrato | Qué guarda | Cómo se lee |
|---|---|---|
| Delegado de conversación | **La dirección del servidor** de conversación con la víctima | Llamada de sólo lectura, sin monedero |
| **Blog** | **Las entradas del blog de filtraciones del actor**: títulos, cuerpos, marcas de tiempo, direcciones de imagen y enlaces de adjunto | Ídem, con parámetros de desplazamiento y límite |

Y seis puntos de acceso públicos a la cadena, cualquiera de los cuales sirve.

Lo que esto consigue, en orden de gravedad:

1. **El contenido del sitio de filtraciones no vive en un servidor.** Incautar el dominio no
   retira las publicaciones: siguen en la cadena, legibles por cualquiera con una llamada.
2. **La dirección del servidor de conversación se puede cambiar sin tocar nada del lado de la
   víctima.** La página de recuperación que quedó en el equipo cifrado lee la dirección nueva
   en la siguiente llamada.
3. **No hace falta monedero ni transacción para leer.** La víctima —y el investigador— no
   necesitan interactuar con la cadena de forma observable.
4. **Los seis puntos de acceso son infraestructura pública compartida.** Bloquearlos
   rompería cualquier otro uso legítimo de esa red, y es la razón de la prohibición expresa
   del `Anexo A`.

<!-- cti:note type="warn" -->

> **Lo que esto NO significa, y hay que decirlo para no exagerar.** No significa que el actor
> sea intocable. Significa que **una pieza concreta de su sistema —la publicación y el
> encaminamiento de la conversación— es resistente a la contramedida clásica**. Sigue
> teniendo operadores, sigue cobrando, sigue necesitando un acceso inicial y sigue dejando
> rastro en el equipo de la víctima. Lo que ha dejado de tener es **un sitio que apagar**.

## E-3. El contraste con el otro actor del lote, que es el argumento de verdad

<!-- cti:table highlight="incautado" -->

| | **Este actor** | **El actor de `CTI-2026-073`** |
|---|---|---|
| Publicación | Contrato en cadena pública | Servicio oculto convencional |
| Estado de su sitio hoy | **En pie, y el contenido no depende de él** | **Incautado**, con el título del propio sitio diciéndolo |
| Última entrada en el censo | **01-12-2026** | **18-09-2026** |
| Efecto medible de la acción policial | **no aplica** | **Silencio de dos meses y medio** |

**La incautación de infraestructura funciona. Lo demuestra el otro informe de este lote, con
una medición independiente: el actor dejó de publicar.** Y este expediente muestra la
respuesta del otro lado: mover la publicación a un sustrato que no se puede incautar.

Valoramos **probable** *(55–80 %)* que el diseño de este actor sea una respuesta deliberada
a la eficacia demostrada de las incautaciones, porque el propio fabricante cita la
resistencia a la retirada como propósito declarado del diseño. **Confianza: moderada.**

## E-4. Qué queda cuando no hay sitio que apagar

<!-- cti:detalle -->

Cinco medidas, ordenadas por lo que efectivamente queda alcanzable:

1. **Las tres señales anteriores al cifrado**, que el cifrador sí deja (`KJ-10`): **borrado
   de registros de sucesos**, **vaciado de la papelera** y, sobre todo, **desactivación de
   los servicios de copia de seguridad, de instantáneas de volumen y de virtualización**. Esa
   tercera es la de mayor rendimiento: un servicio de copia que se detiene sin ventana de
   mantenimiento es un suceso raro y accionable.
2. **No depender de la vigilancia de rendimiento.** `KJ-10`: el cifrado se pausa al 29 % de
   memoria o 70 % de procesador **a propósito**. El equipo no se va a poner al cien por cien.
3. **Vigilar los dos nombres de nota de rescate** del `Anexo A`, que son fijos salvo el
   identificador de víctima. La variante en página aparece en **raíces de unidad y en el
   escritorio**, que son sitios que un inventario de ficheros revisa barato.
4. **Vigilar llamadas de sólo lectura a los seis puntos de acceso de la cadena desde
   servidores**, no bloquearlas. En una estación de desarrollo pueden ser normales; en un
   servidor de ficheros no lo son. **Es señal, no indicador.**
5. **Y el acceso inicial, que es lo que no sabemos** (`G-1`). Mientras no haya fuente, las
   medidas de `CTI-2026-070` §E-4 —inventario de acceso remoto perimetral, auditoría de
   cuentas administrativas, cierre del escritorio remoto al exterior— son las que cubren el
   espacio por defecto, y cuestan lo mismo.

## E-5. Los veredictos de gravedad caducan, y aquí hay la medida

<!-- cti:timeline -->

| Momento | Qué se sabía | Qué se dijo o se mide |
|---|---|---|
| **Julio de 2025** | Primera observación del cifrador | Sin sitio de filtración: **once meses invisible** |
| **Junio de 2026** | Estreno del sitio, primer mes | Un proveedor califica la amenaza de **«probablemente baja»** |
| **10-07-2026** | Volcado de **64 entradas** en 23 minutos | El 55 % del expediente, de golpe |
| **Julio de 2026** | ~80 entradas | Análisis de fabricante: *«más de la mitad en Europa»* — cierto **del volcado** |
| **Agosto de 2026** | 96 entradas | Análisis técnico del cifrador publicado |
| **02-12-2026** | **116 entradas, 109 dominios, 2 dadas por chilenas** | Se publicó como la mayor proporción latinoamericana del lote |
| **06-12-2026** | **Las 2 chilenas resultan colombiana e indonesia** | **Chile queda en cero; la proporción latinoamericana baja al 11,2 % y pasa a ser la segunda** |

**El veredicto de junio no estaba equivocado: estaba fechado.** Medía un sitio de un mes de
antigüedad, y el actor llevaba once meses trabajando sin él. Es la razón estructural por la
que esta cartera pone caducidad explícita a cada informe, y el caso da el orden de magnitud:
**cinco meses bastaron para pasar de «probablemente baja» a 116 entradas y un
análisis de fabricante dedicado** — aunque ninguna de esas entradas sea chilena.

---

# NIVEL OPERACIONAL

## O-1. Cinco meses y medio de sitio, once meses de nada

<!-- cti:detalle -->

Ventana del expediente: **15-06-2026 → 01-12-2026**. El alta de la marca en el catálogo es
el **15-06-2026**, el mismo día de la primera entrada. **Pero la primera observación del
cifrador es de julio de 2025**, once meses antes, y ahí está la clave de todo §O-3.

<!-- cti:note type="warn" -->

> **La trampa que este caso enseña.** En `CTI-2026-070` la coincidencia entre alta de la
> marca, primera entrada y estreno del sitio permitió declarar el expediente limpio. **Aquí
> las tres primeras coinciden igual de bien y el expediente NO es limpio**, porque la cuarta
> fecha —la de primera actividad del actor— está once meses antes.
>
> De modo que la comprobación de coherencia de `CTI-2026-070` `KJ-4` **es necesaria pero no
> suficiente**: hay que añadirle *«¿y cuándo empezó a operar el actor, según fuente ajena al
> censo?»*. Sin esa cuarta fecha, los dos expedientes parecen igual de sanos.

## O-2. El expediente en cifras

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Entradas | **116** |
| Dominios distintos | **109** |
| Sin dominio | **6** |
| Sin país | **5** |
| Duplicación interna | **1 entrada (0,9 %)** |
| **Víctimas distintas: intervalo** | **entre 109 y 115** |
| Latinoamérica | **13 (11,2 %)** *(15 etiquetadas, 2 descontadas por `KJ-11`)* |
| Chile | **0** *(2 etiquetadas, las 2 descontadas)* |
| Espejos: catálogo / fabricante | **2 / 5** |

## O-3. El bloque de sesenta y cuatro, y los tres instrumentos que callan

<!-- cti:table highlight="ciego" -->

| Instrumento | Origen | Resultado | Por qué |
|---|---|---|---|
| Tasa de escritura | `CTI-2026-068` | **negativo** | 64 entradas en **1.396 s** → **0,046 /s**, veinte veces por debajo del umbral |
| Fechas de ataque | `CTI-2026-069` | **CIEGO** | **100 %** de las 64 con la fecha al valor por omisión. El campo no lleva información |
| Duplicados anteriores | `CTI-2026-070` | **negativo** | **0 de 60** dominios publicados antes por esta marca |

Tres instrumentos, ninguna lectura. Y el bloque es **el 55 % del expediente**: no es un
detalle que se pueda dejar sin decidir.

### O-3.1 El cuarto discriminante

<!-- cti:detalle -->

> **Cuando la primera observación del actor precede en meses al estreno de su sitio de
> filtración, el primer bloque grande publicado tras el estreno es acumulado por
> construcción.**

No hace falta leer ninguna fecha de ataque: **el actor no pudo publicar antes porque no tenía
dónde.** Aquí el hueco es de **once meses** —julio de 2025 a junio de 2026— y el bloque cae
veinticinco días después del estreno.

Y tres señales propias del censo lo corroboran, cada una descartando una alternativa:

<!-- cti:table highlight="98 %" -->

| Señal medida | Valor | Qué alternativa descarta |
|---|---|---|
| El bloque cae **25 días después** del alta de la marca, no en ella | 2026-06-15 vs 2026-07-10 | **No es ingesta del agregador** (`CTI-2026-069` exigía coincidencia con el alta) |
| **Cero** dominios del bloque publicados antes por esta marca | 0 de 60 | **No es republicación de catálogo** (`CTI-2026-070`) |
| **98 %** del bloque trae enlace de reclamación, frente al **37 %** del resto | 63 de 64 vs 19 de 52 | **El bloque tiene páginas propias**: es contenido publicado, no registro inventado |

<!-- cti:note type="info" -->

> **La tercera señal invierte otra vez la intuición, igual que en `CTI-2026-069` §O-3.** El
> bloque retrospectivo es, en cobertura de enlace, **dos veces y media más completo** que la
> recolección de los cinco meses posteriores. Ya es la segunda vez que un volcado resulta ser
> el mejor dato del expediente, de modo que conviene fijar la regla: **un bloque detectado
> como acumulado se le invalida la FECHA y se le conserva todo lo demás, que puede ser lo
> mejor que hay.**

## O-4. Geografía: el volcado no es la operación

<!-- cti:table highlight="59 %" -->

| | Bloque del 10-07-2026 | Los cinco meses siguientes |
|---|---|---|
| Entradas | 64 | 52 |
| **Europa** | **39 (61 %)** | **17 (33 %)** |
| Estados Unidos | 3 (5 %) | **8 (15 %)** |
| Latinoamérica | 9 (14 %) | 4 (8 %) |
| Resto del mundo | 13 (20 %) | 23 (44 %) |

**La afirmación del fabricante —«más de la mitad en Europa», a julio de 2026— describe la
columna izquierda.** Es correcta sobre el acumulado volcado e incorrecta sobre los cinco
meses posteriores, donde Europa cae al tercio y Estados Unidos se multiplica por dos y medio.

> **Esta tabla cambió con la v1.1, y en dos sentidos opuestos.** La misma lectura del campo de
> descripción que vacía la casilla chilena mueve `www.optimalcaresa.com` de Argentina a España:
> es europea, está en el bloque, y por tanto **el bloque sube de 38 a 39 europeas, del 59 % al
> 61 %**. La corrección que destruye `KJ-5` **refuerza `KJ-3`**. Las filas de la v1.0 además no
> sumaban los totales —61 de 64 y 50 de 52, porque las entradas sin país quedaban fuera de las
> cuatro categorías—; ahora suman, con las cinco sin país contadas en «resto del mundo».

### O-4.1 Chile: ninguna, y por qué la v1.0 dijo dos

Este actor **no ha reclamado ninguna organización chilena**. El censo etiquetaba dos
entradas como chilenas y las dos lo son por error de la fuente, que su propia descripción
desmiente:

| Dominio | Etiqueta del censo | Lo que dice la descripción de **esa misma entrada** | Dominio nacional |
|---|---|---|---|
| `vinilon.com` | Chile · manufactura | *«one of the leading manufacturers and distributors of pipe systems in **Indonesia**»* | no, `.com` |
| `www.hasltda.com` | Chile · tecnología | *«a technology provider based in **Bucaramanga, Colombia**»* | no, `.com` |

No hace falta ninguna fuente externa para verlo: **la contradicción está dentro de la misma
entrada del mismo fichero**. El reparto latinoamericano corregido queda así: México 4,
Brasil 3, Argentina 3, **Colombia 2**, Uruguay 1 — **trece de 116, el 11,2 %**. Dejan de ser
latinoamericanas `vinilon.com` (Indonesia) y `www.optimalcaresa.com` (España, etiquetada
de Argentina), y cambian de país `www.hasltda.com` (a Colombia) y `coopebis.coop` (de
Costa Rica a Colombia).

> **Y cae una segunda afirmación, que ya era falsa antes de esta corrección.** La v1.0
> decía «la mayor proporción latinoamericana del lote». **`CTI-2026-072` mide 14,6 % y se
> publicó el mismo día diciendo lo mismo de sí mismo**: dos informes del mismo lote
> reclamaban el primer puesto, y 14,6 % era mayor que 12,9 % ya entonces. Con el 11,2 %
> corregido, el orden del lote es `CTI-2026-072` 14,6 %, **este informe 11,2 %**,
> `CTI-2026-073` 8,7 % y `CTI-2026-070` 8,1 %.

Ninguna reclamación de este expediente está verificada con la organización afectada
(`G-3`), y eso sigue valiendo para las once que sí son latinoamericanas.

### O-4.2 Argentina: el ataque que el sitio de filtración no cuenta *(añadido en la v1.2)*

| Fecha | Hecho | Fuente |
|---|---|---|
| 07-12-2026, 20:00 | La universidad detecta el ataque, en un fin de semana largo | Comunicado, citado por prensa |
| 08-12-2026 | Primer comunicado: acceso no autorizado a los servidores principales y cifrado de sistemas y bases de datos. Empieza la restauración | Ídem |
| 09-12-2026 | La posible extracción de datos sigue en investigación | Ídem |
| 17-12-2026 | Pagos y trámite de títulos operan con normalidad | Fuentes cercanas a la recuperación |
| 23-12-2026 | **La universidad no aparece entre las 116 entradas del actor** | Medición propia |

El cifrado alcanzó la gestión académica, la administración y recursos humanos, el servicio
de ficheros y el control de accesos, y con ellos el trabajo de las treinta facultades que
dependen del Rectorado. **Las copias accesibles por red también quedaron cifradas; las cintas, no.**
Se desconoce si hubo robo de datos y si se pidió rescate.

La ausencia en el sitio admite tres lecturas que hoy no se pueden separar: que no hubiera
extracción de datos, que la publicación esté pendiente, o que lo desplegara un operador que no
publica allí —el fabricante ya advirtió que varios grupos usan este cifrador (`G-2`)—.

> **Las «dos víctimas en Chile» han vuelto a circular, y siguen sin serlo.** La misma cobertura
> cita a un especialista que atribuye a DEADLOCK cinco víctimas argentinas, dos chilenas y tres
> brasileñas. Las dos chilenas coinciden en número con las que el censo etiqueta mal: una es
> colombiana y la otra indonesia (§O-4.1). Entre las argentinas figura además la que el censo
> sitúa por error en Argentina y es española. **`KJ-5` no cambia: Chile sigue en cero.**

## O-5. El tercer sentido del cero de solape

<!-- cti:detalle -->

El fabricante atribuye el despliegue a *«un afiliado de los ecosistemas de Lynx e INC»*,
los dos cubiertos por `CTI-2026-047`. La prueba de solape de `CTI-2026-055` aplicada a esas
dos marcas:

<!-- cti:table highlight="0" -->

| Marca | Dominios suyos | Víctimas comunes con este actor |
|---|---|---|
| El ecosistema primero nombrado | 291 | **0** |
| El ecosistema segundo nombrado | 695 | **0** |

**Cero y cero.** Y ese cero **no refuta al fabricante**: lo esperado de un afiliado que
despliega un segundo cifrador es que lo haga **sobre víctimas distintas**, porque usar las
mismas significaría cobrar dos veces por la misma intrusión.

<!-- cti:note type="warn" -->

> **Tercer sentido del cero de solape, y con esto la cartera tiene los tres apuntados.**
>
> | Situación | ¿Qué solape produce? |
> |---|---|
> | Dos operaciones sin relación | **cero** |
> | Mismo operador que levanta marca nueva tras abandonar la vieja (`CTI-2026-055`, `066`) | **cero**, con solapamiento temporal como firma positiva |
> | **Mismo afiliado desplegando un segundo cifrador** | **cero**, y es lo esperado |
>
> **Los tres dan cero.** De modo que la prueba de catálogo **nunca** permite concluir
> «sin relación»: sólo permite refutar la sucesión de catálogo. Es el límite que
> `CTI-2026-066` `KJ-3` estableció, aquí con un tercer caso que lo confirma.

Lo que sí mide el solape, en las tres víctimas que comparte:

| Marca | Víctima | ¿Quién publicó primero? |
|---|---|---|
| El actor de `CTI-2026-046` | `donjon.com.sg` | **el otro** (2026-03-05 vs 2026-06-15) |
| El actor de `CTI-2026-042` | `cpasch.com` | **el otro** (2025-12-03 vs 2026-07-10) |
| El actor de `CTI-2026-014` | `grupolider-ao.com` | **este actor** (2026-07-10 vs 2026-09-21) |

Tres víctimas sobre 109 dominios, el **2,8 %**, y reparto de primacía dos a uno en contra.
Nada de esto sostiene una relación: es el ruido de fondo normal del censo.

---

# NIVEL TÁCTICO

## T-1. El cifrador, según el análisis del fabricante

<!-- cti:note type="info" -->

> Todo este epígrafe es **grado `B2`**: análisis de malware de un fabricante de sistema
> operativo con telemetría propia, publicado el 10-08-2026 y **leído en original**. Esta
> cartera no ha examinado la muestra. Lo que eleva su comprobabilidad por encima de lo
> habitual es que **publica dos direcciones de contrato de una cadena pública**, que
> cualquiera puede consultar sin permiso de nadie.

<!-- cti:stages -->

| Etapa | Lo documentado |
|---|---|
| **Lenguaje** | Cifrador escrito en **Rust** |
| **Configuración** | Bloque de configuración **descifrado por XOR con clave de 8 octetos** |
| **Exclusión geográfica** | **Se autodestruye** al detectar identificadores de idioma **ruso, de la Comunidad de Estados Independientes y algunos de Oriente Medio**. **El español NO está excluido** |
| **Preparación** | **Borra los registros de sucesos**, **vacía la papelera** y **desactiva los servicios de instantáneas de volumen, de copia de seguridad y de virtualización** |
| **Cifrado** | **XChaCha20** para el contenido del fichero; **Curve25519 por intercambio de claves Diffie-Hellman más XSalsa20-Poly1305** para envolver la clave; generación aleatoria por la interfaz criptográfica del sistema |
| **Limitación deliberada** | **Pausa el cifrado si la memoria pasa del 29 % o el procesador del 70 %** |
| **Renombrado** | `<nombre>.<identificador>.dlock` |
| **Notas** | `HOW_RECOVER.<identificador>.txt` en cada directorio, **sólo en la segunda pasada**; y `RECOVERY_CHAT.<identificador>.html` en **raíces de unidad y escritorios** |
| **Página de recuperación** | Autocontenida: conversación, blog de filtraciones y explorador de ficheros, todo alimentado desde la cadena de bloques |
| **Conversación con la víctima** | Red de mensajería descentralizada, con el prefijo `05` como identificador de cuenta, encaminada por un servidor cuya dirección sale de la cadena |

<!-- cti:note type="warn" -->

> **Tres detalles de este cifrador que no se parecen a nada más en la cartera.**
>
> **La limitación por recursos es una pérdida de detección, no una cortesía.** Un cifrador
> ordinario pone el equipo al cien por cien y eso **avisa**. Éste se detiene al 29 % de
> memoria. Quien tenga su detección de cifrado apoyada en alertas de rendimiento **no verá
> este**, y eso es `KJ-10`.
>
> **La nota de texto sólo se deja en la segunda pasada.** Significa que durante la primera
> pasada hay ficheros cifrados **sin ninguna nota al lado**, lo que retrasa el momento en que
> alguien entiende qué está ocurriendo.
>
> **La lista de exclusión de idiomas sitúa a Latinoamérica dentro del alcance por diseño.**
> No es que el actor prefiera la región: es que **no hay nada en el programa que la evite**,
> al contrario de lo que ocurre con los idiomas excluidos. Con el 11,2 % medido, las dos
> cosas encajan — y encajan igual de bien sin ninguna víctima chilena, porque la lista de
> exclusión es una propiedad del programa y no del reparto de víctimas.

## T-2. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Stealth | T1480.001 | Execution Guardrails: Environmental Keying | Análisis `B2`: autodestrucción por identificador de idioma. **Asignación nuestra**, verificada vigente en v20.1 |
| Defense Impairment | T1685.005 | Clear Windows Event Logs | Análisis `B2`: borrado de registros de sucesos. **Asignación nuestra.** `T1070.001` está **REVOCADA** en v20.1 y la sustituye ésta, en una táctica que la v20 creó |
| Stealth | T1140 | Deobfuscate/Decode Files or Information | Análisis `B2`: configuración por XOR de 8 octetos. **Asignación nuestra**, verificada vigente |
| Impact | T1489 | Service Stop | Análisis `B2`: desactivación de copia, instantáneas y virtualización. **Asignación nuestra**, verificada vigente |
| Impact | T1490 | Inhibit System Recovery | Análisis `B2`: instantáneas de volumen desactivadas. **Asignación nuestra**, verificada vigente |
| Impact | T1486 | Data Encrypted for Impact | Análisis `B2`: XChaCha20 más Curve25519, extensión `.dlock`. **Asignación nuestra**, verificada vigente |
| Command and Control | T1102 | Web Service | Análisis `B2`: contratos leídos por llamada a puntos de acceso públicos de la cadena. **Asignación nuestra**, verificada vigente |
| Command and Control | T1573 | Encrypted Channel | Análisis `B2`: red de mensajería descentralizada. **Asignación nuestra**, verificada vigente |
| Command and Control | T1090.002 | Proxy: External Proxy | Análisis `B2`: servidor delegado cuya dirección vive en la cadena. **Asignación nuestra**, verificada vigente |
| Exfiltration | T1567 | Exfiltration Over Web Service | Inferida de la publicación en el blog. **Asignación nuestra**, verificada vigente |

<!-- cti:note type="warn" -->

> **Las diez asignaciones son NUESTRAS, no del fabricante.** Su análisis **no publica ni un
> identificador ATT&CK**, de modo que esta tabla traduce sus hallazgos técnicos al catálogo.
> Eso tiene dos consecuencias que hay que declarar:
>
> **La técnica es grado `B2` —viene del análisis—, pero la ASIGNACIÓN es nuestra y por tanto
> opinable.** Otro analista podría mapear la limitación por recursos o el aplazamiento de la
> nota a técnicas distintas, y no se equivocaría.
>
> **Y la verificación cazó una revocada en nuestra propia asignación, que es exactamente para
> lo que existe.** El borrado de registros de sucesos se escribe desde hace años como
> `T1070.001`; en v20.1 **está REVOCADA** y la sustituye `T1685.005`, que además vive en una
> **táctica nueva que la v20 creó** y que no existía en las versiones anteriores. Corregida en
> la tabla. Las diez quedan vigentes, cero obsoletas, y la táctica canónica en las diez. Y la táctica es la canónica en las diez,
> porque al asignarlas nosotros hemos usado el catálogo directamente — que es, de paso, el
> único modo de que la familia `G7.6` no tenga nada que decir.
>
> **Y una ausencia que importa:** no hay **ni una** técnica de acceso inicial, de ejecución
> ni de movimiento lateral, porque el análisis no las trata. Es `G-1` visto desde la matriz,
> y es la mitad que falta de este expediente.

---

# NIVEL TÉCNICO

## X-1. El cuarto discriminante, en forma reproducible

<!-- cti:detalle -->

**Entradas necesarias:** (a) la fecha de alta de la marca en el catálogo del agregador;
(b) la fecha de la primera entrada del histórico; (c) **la fecha de primera observación del
actor según fuente ajena al censo**; (d) la fecha de estreno de su sitio de filtración, si la
hay.

**Lectura:**

<!-- cti:table highlight="acumulado por construcción" -->

| Situación | Lectura del primer bloque grande |
|---|---|
| (c) ≈ (d) ≈ (a) ≈ (b) | Expediente limpio. Caso de `CTI-2026-070` |
| **(c) precede a (d) en meses** | **El primer bloque tras (d) es acumulado por construcción.** Caso de este informe |
| (a) = (b) pero (c) desconocida | **Indecidible.** No se puede declarar limpio: falta la cuarta fecha |

**Y es el punto incómodo:** el dato (c) **no está en el censo**. Hay que buscarlo en fuente
abierta, con el grado que tenga. Aquí es `C3` y las fuentes discrepan, de modo que `KJ-2`
sale **muy probable** y no casi seguro.

**Consecuencia para los expedientes ya publicados:** la comprobación de coherencia de
`CTI-2026-070` `KJ-4` **es necesaria y no suficiente**. Los 57 informes de la cartera habría
que repasarlos con la cuarta fecha, y es `I-1`.

## X-2. Los tres instrumentos aplicados, para el registro

| Día | n | % del expediente | Tasa | % por omisión | % >90 d | % republicado | Veredicto |
|---|---|---|---|---|---|---|---|
| **2026-07-10** | **64** | **55 %** | 0,046 /s | **100 %** | 0 % | **0 %** | **acumulado, por §X-1** |
| 2026-07-25 | 10 | 9 % | por debajo | 90 % | 0 % | 0 % | publicación normal |
| 2026-06-15 | 10 | 9 % | por debajo | **0 %** | 0 % | 0 % | publicación normal, día de alta |

## X-3. La infraestructura en cadena de bloques

<!-- cti:table highlight="blog" -->

| Elemento | Valor | Naturaleza |
|---|---|---|
| Contrato de delegado de conversación | `0x8EF7c3e531d871D3B9D559722DE77EB1dEc19dAe` | **Permanente.** Guarda la dirección del servidor |
| Selector de función | `0x933a9ce8` | — |
| **Contrato de blog** | `0x757984507c82c8dA1d3969c535dB5706eEE6426C` | **Permanente.** Guarda **las publicaciones del sitio de filtraciones** |
| Selector de función | `0xd4070542` | Acepta desplazamiento y límite |
| Método de lectura | Llamada de sólo lectura, **sin monedero** | — |
| Puntos de acceso públicos | **Seis**, listados en el `Anexo A` | **Infraestructura pública compartida** |

<!-- cti:note type="warn" -->

> **Por qué las dos direcciones de contrato van con tipo `artefacto` y no como indicador
> bloqueable.** No son infraestructura del actor en el sentido habitual: son **entradas en un
> registro público distribuido**. No se pueden retirar, no se pueden bloquear y no apuntan a
> ningún anfitrión. Lo que sí son es **observables de forma permanente y por cualquiera**, lo
> que las convierte en la mejor fuente de vigilancia de este actor que existe — mejor que
> cualquier espejo, porque no se puede caer.
>
> **Y por qué los seis puntos de acceso llevan prohibición EXPRESA de bloqueo.** Son los
> puntos de entrada públicos de una red entera. Bloquearlos en una organización rompería
> cualquier otro uso legítimo de esa cadena, que es la misma razón por la que `CTI-2026-069`
> prohibió bloquear siete herramientas legítimas de administración remota. **La regla `R7`
> aplicada a infraestructura pública compartida.**

## X-4. La telemetría que usamos, medida

<!-- cti:table highlight="NO" -->

| Punto de publicación | ¿En el catálogo que vigilamos? | ¿En el análisis del fabricante? |
|---|---|---|
| Servicio oculto principal | **sí** | sí |
| Dominio de Internet abierta primero | **sí** | sí |
| Dominio de Internet abierta segundo | **NO** | sí |
| Dominio de Internet abierta tercero | **NO** | sí |
| Dominio de Internet abierta cuarto | **NO** | sí |

**Dos de cinco.** La telemetría que alimenta la vigilancia diaria de esta cartera tiene, para
este actor, el **40 %** de sus puntos de publicación conocidos.

<!-- cti:note type="info" -->

> **Esto no es una queja contra el agregador: es una medida de su cobertura, y hacía falta.**
> La vigilancia diaria de esta cartera consulta ese catálogo todos los días y trata su lista
> de ubicaciones como el conjunto de puntos del actor. **Para este actor le faltan tres de
> cinco.** La consecuencia práctica: **cuando un análisis de fabricante publica espejos, hay
> que cruzarlos contra el catálogo y anotar los que falten**, porque la vigilancia no los va
> a encontrar sola. Es `I-4`.
>
> Y un detalle de telemetría que conviene registrar: el dominio de Internet abierta que el
> catálogo **sí** tiene aparece marcado como **disponible** mientras su propio título
> registra un **error de resolución de nombre**. El comprobador dice que responde y el
> contenido dice que no se resuelve. Es la clase de contradicción interna que esta cartera ya
> tiene apuntada: **un campo de disponibilidad de tercero no es una comprobación propia.**

## X-5. Qué buscar

1. **¿Se ha detenido algún servicio de copia de seguridad, de instantáneas o de
   virtualización sin ventana de mantenimiento?** La señal de mayor rendimiento del informe,
   y es **anterior** al cifrado.
2. **¿Se han borrado registros de sucesos?** Ídem, anterior al cifrado.
3. **¿Existen ficheros `RECOVERY_CHAT.<identificador>.html` en raíces de unidad o
   escritorios?** Es detección tardía pero muy barata de buscar.
4. **¿Hay ficheros con extensión `.dlock`?** Inequívoco y tardío.
5. **¿Hay llamadas a puntos de acceso de la cadena de bloques desde servidores?** **Señal, no
   indicador**: en una estación de desarrollo es normal.
6. **¿Hay tráfico a la red de mensajería descentralizada desde la red corporativa?** Ídem.
7. **Y lo que NO sirve: vigilar el procesador al cien por cien.** `KJ-10`.

---

## X-6. La prueba de los dos campos, en forma reproducible

<!-- cti:detalle -->

El censo da, para cada entrada, un campo `country` y un campo `description` escrito por
quien recolecta. **Los dos se pueden contradecir, y cuando lo hacen el que miente es el
campo de país.** La prueba cuesta una lectura del fichero que ya se descarga a diario:

```
1 · tomar las entradas cuyo campo de país es uno de los seis prioritarios
2 · buscar en su descripción el nombre del país etiquetado; si aparece, la entrada pasa
3 · si no aparece, buscar el nombre de CUALQUIER otro país
4 · si aparece otro y no el propio, la entrada está en disputa: decide la descripción
5 · comprobar el dominio: un dominio nacional del país etiquetado la devuelve al país
```

| Medida sobre el censo de 2026 | Valor |
|---|---|
| Entradas del censo | **10.155** |
| Etiquetadas con uno de los seis países prioritarios | **661** |
| **En disputa por su propia descripción** | **57 (8,6 %)** |
| Por país: México | 19 de 164 (**11,6 %**) |
| Perú | 5 de 43 (**11,6 %**) |
| Argentina | 10 de 107 (**9,3 %**) |
| **Chile** | **4 de 48 (8,3 %)** |
| Colombia | 5 de 65 (**7,7 %**) |
| Brasil | 14 de 234 (**6,0 %**) |

**El cruce de dos campos para Chile**, que es el instrumento barato:

| | La descripción nombra Chile | No lo nombra |
|---|---|---|
| **Dominio `.cl`** | **13 — ninguna ha fallado** | 16 — descripción vacía o `N/A`, el dominio las sostiene |
| **Otro dominio** | 2 — aceptables | **17 — el cuadrante de riesgo** |

**Las seis del cuadrante de riesgo que se pudieron resolver, y las seis están mal etiquetadas:**
una empresa de Bucaramanga, un fabricante indonesio de tuberías, una distribuidora de
Dosquebradas, una corporación española de logística, un operador de franquicias con sede en
Tampa y un condominio de Honolulú. **Dos son de este expediente y una de `CTI-2026-014`.**
Las once restantes del cuadrante tienen la descripción vacía y **no se pueden decidir con
esta prueba** (`G-9`).

> **Los dos errores de la prueba, declarados.** *Falso positivo:* una descripción puede
> nombrar otro país sin que la entrada esté mal etiquetada —`syachile.cl` menciona el origen
> peruano de su fundador y es chilena; `diviso.pe` es limeña y menciona Chile por sus
> operaciones—. **El discriminante es si el gentilicio califica a la organización o a una
> persona o a una operación.** *Falso negativo:* la prueba sólo encuentra los países que
> lleva en la lista, y la primera versión de esta medición **no vio a `vinilon.com` porque
> no tenía Indonesia**. De ahí que el 8,6 % se publique como suelo.

## 14. Brechas y necesidades de información

### 14.1 Brechas (G-*)

| Id | Brecha | Efecto |
|---|---|---|
| **G-1** | **El vector de acceso inicial es desconocido.** El análisis del fabricante no lo trata y ninguna otra fuente de grado suficiente lo da. **No hay ni una técnica de acceso inicial, de ejecución ni de movimiento lateral en §T-2** | Es la brecha más grave. Sin ella, la defensa de §E-4 sólo puede actuar **después** del acceso |
| **G-2** | **No se sabe cuántos grupos despliegan este cifrador ni quiénes.** El fabricante dice «varios» y nombra uno por su ecosistema de origen | `KJ-7`. Afecta a toda lectura del reparto geográfico y sectorial |
| **G-3** | **Ninguna de las 116 reclamaciones está verificada** con la organización afectada ni por fuente independiente. **El único ataque reconocido por su víctima es el de `KJ-12`, y no está en el sitio** | `KJ-5`. Registramos la reclamación, no el hecho. Las dos que se daban por chilenas ni siquiera eran chilenas |
| **G-4** | **La fecha de primera observación del cifrador —el dato del que depende `KJ-2`— es de grado `C3` y las fuentes discrepan** | Si esa fecha se corrige, el cuarto discriminante se cae con ella. Es el eslabón débil del informe |
| **G-5** | **No se ha consultado el contenido de los dos contratos.** Las direcciones están publicadas y la consulta es trivial, pero esta cartera no la ha hecho | Dejaría medir el número real de publicaciones del actor **independientemente del agregador**, y cerraría `KJ-9` de verdad |
| **G-6** | **Los tres espejos que el catálogo no tiene no se han comprobado** por nosotros | `KJ-6`. Sabemos que faltan en la telemetría, no si responden |
| **G-7** | **La muestra no se ha examinado.** Todo §T-1 es del análisis publicado | Grado `B2` declarado. Las diez asignaciones ATT&CK son nuestras y opinables |
| **G-8** | **No se sabe si el silencio latinoamericano posterior al volcado es real.** Nueve de las trece latinoamericanas están en el bloque | Si las cuatro posteriores en cinco meses son el ritmo verdadero, la proporción del 11,2 % está inflada por el acumulado |

| **G-9** | **De las 48 entradas chilenas del censo de 2026, 17 no tienen ni dominio `.cl` ni descripción que nombre Chile, y sólo 6 de ellas se han podido resolver.** Las once restantes tienen la descripción vacía o un `N/A` | `KJ-11`. El 8,6 % medido es un suelo: no se sabe cuántas de esas once son chilenas de verdad |

### 14.2 Necesidades de información (I-*)

| Id | Necesidad | Por qué |
|---|---|---|
| **I-1** | **Repasar los 57 informes de la cartera con la CUARTA fecha** —primera observación del actor según fuente ajena al censo—, no sólo con la coincidencia de alta y primera entrada | §X-1. La comprobación de `CTI-2026-070` `KJ-4` es necesaria y **no suficiente**, y este expediente lo demuestra |
| **I-2** | **Consultar los dos contratos de la cadena** y contar las publicaciones reales del actor | `G-5`. Es la única vía de recuento **independiente del agregador** que esta cartera ha encontrado en 58 informes, y el sustrato no se puede caer |
| **I-3** | **Buscar un informe de respuesta a incidentes que dé el acceso inicial** | `G-1`. Sin él, la mitad del expediente falta |
| **I-4** | **Cruzar sistemáticamente los espejos que publique cualquier análisis de fabricante contra el catálogo que vigilamos, y anotar los que falten** | `KJ-6`: para este actor falta el 60 %. La vigilancia diaria no los encuentra sola |
| **I-5** | **Remedir la proporción latinoamericana en febrero de 2027**, excluyendo el bloque | `G-8`. Decide si el 11,2 % es el ritmo o el acumulado |
| **I-9** | **Pasar la prueba de dos campos de `KJ-11` por las reclamaciones nacionales de los 60 informes de la cartera**, empezando por los que apoyan un juicio en una sola víctima chilena | `KJ-11`. Dos informes publicados ya la habían usado mal; no se sabe cuántos más |
| **I-6** | **Revisar toda referencia a `T1070.001` en los 57 informes anteriores** | Está **revocada** en v20.1 y es una de las escrituras más comunes en informes de extorsión. Ya apareció en nuestra propia asignación de §T-2 |
| **I-7** | **Vigilar si otras marcas adoptan publicación en cadena de bloques** | §E-3. Si el diseño se copia, la incautación de infraestructura pierde eficacia de forma general |
| **I-8** | **Comprobar si la limitación por recursos aparece en otros cifradores** de la cartera | `KJ-10`. Si se generaliza, hay que retirar las alertas de rendimiento de la lista de detecciones útiles |

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:note type="warn" -->

> **ADVERTENCIA DOBLE.**
>
> **Los seis puntos de acceso a la cadena de bloques NO SON BLOQUEABLES.** Son los puntos de
> entrada públicos de una red entera, usados por cualquier aplicación legítima que lea esa
> cadena. Llevan tipo `artefacto` y acción «prohibido bloquear» por la regla `R7`, por el
> mismo criterio con que `CTI-2026-069` protegió siete herramientas legítimas.
>
> **Las dos direcciones de contrato tampoco son bloqueables**, por una razón distinta: no
> apuntan a ningún anfitrión. Son entradas de un registro distribuido. Lo que sí son es
> **observables permanentemente y por cualquiera**, y en eso son la mejor fuente de vigilancia
> de este actor que existe.

### A.1 Infraestructura en cadena de bloques — NO BLOQUEABLE

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `0x8EF7c3e531d871D3B9D559722DE77EB1dEc19dAe` (contrato de delegado de conversación, selector `0x933a9ce8`) | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR** —no apunta a anfitrión alguno—. **Vigilancia permanente recomendada:** guarda la dirección del servidor de conversación y el sustrato no se puede retirar | Análisis de fabricante `B2` del 10-08-2026, leído en original |
| `0x757984507c82c8dA1d3969c535dB5706eEE6426C` (contrato de blog, selector `0xd4070542`) | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** **Vigilancia permanente:** guarda las publicaciones del sitio de filtraciones. Es la vía de recuento independiente de `I-2` | Ídem |
| `polygon-rpc[.]com` | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Punto de acceso público de la red | Ídem |
| `polygon-bor-rpc.publicnode[.]com` | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Ídem | Ídem |
| `polygon.drpc[.]org` | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Ídem | Ídem |
| `polygon-pokt.nodies[.]app` | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Ídem | Ídem |
| `1rpc[.]io/matic` | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Ídem | Ídem |
| `polygon.meowrpc[.]com` | `artefacto` | 2026-08-10 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Ídem | Ídem |

### A.2 Puntos de publicación del actor

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `deadblogdbdu5wprek7wa2o4ce7rnt6u6ntqeud3hzjjcveosgpsqqqd[.]onion` | `domain` | 2026-06-15 | 2026-12-02 | **Vigilancia autorizada.** Servicio oculto, **responde** en la medición del 02-12-2026 | Catálogo público y análisis `B2`. **En las dos listas** |
| `deadlock.liveblog365[.]com` | `domain` | 2026-06-15 | 2026-12-02 | **Bloqueo y vigilancia autorizados.** Marcado disponible por el catálogo mientras su título registra error de resolución: **contradicción interna, no comprobada por nosotros** | Catálogo público y análisis `B2`. **En las dos listas** |
| `dlock.liveblog365[.]com` | `domain` | 2026-08-10 | 2026-08-10 | **Bloqueo y vigilancia autorizados.** **NO está en el catálogo que vigilamos** (`KJ-6`). Estado no comprobado por nosotros | **Sólo** análisis `B2` |
| `deadlockblog.great-site[.]net` | `domain` | 2026-08-10 | 2026-08-10 | **Bloqueo y vigilancia autorizados. NO está en el catálogo.** Estado no comprobado | **Sólo** análisis `B2` |
| `deadlockblog.medianewsonline[.]com` | `domain` | 2026-08-10 | 2026-08-10 | **Bloqueo y vigilancia autorizados. NO está en el catálogo.** Estado no comprobado | **Sólo** análisis `B2` |

### A.3 Muestra

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `a1fdf65020ce4a0f0940c793c6425baf8a0b994ec48b9baaf72788661a9d29f4` | `sha256` | 2026-08-10 | 2026-08-10 | **Bloqueo y búsqueda retrospectiva autorizados.** Único hash publicado | Análisis `B2`. **Procede de la sección de indicadores que no se leyó en original**, y por eso lleva salvedad en §A.5 |

### A.4 Artefactos y conductas del cifrador

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `HOW_RECOVER.<identificador>.txt` | `filename` | 2026-08-10 | 2026-12-02 | Búsqueda en sistemas de ficheros. **Sólo se deja en la segunda pasada** | Análisis `B2` |
| `RECOVERY_CHAT.<identificador>.html` | `filename` | 2026-08-10 | 2026-12-02 | Búsqueda en **raíces de unidad y escritorios**. Barato de inventariar | Análisis `B2` |
| Extensión `.dlock` tras un identificador de víctima | `pattern` | 2026-08-10 | 2026-12-02 | Respuesta a incidente. Inequívoco y tardío | Análisis `B2` |
| **Detención de servicios de copia, instantáneas o virtualización sin ventana de mantenimiento** | `pattern` | 2026-08-10 | 2026-12-02 | **Investigación inmediata. Es la señal de mayor rendimiento del informe y es ANTERIOR al cifrado** | Análisis `B2` |
| Borrado de registros de sucesos y vaciado de papelera | `pattern` | 2026-08-10 | 2026-12-02 | Investigación. Anterior al cifrado | Análisis `B2` |
| Tráfico a red de mensajería descentralizada con prefijo de cuenta `05` desde red corporativa | `pattern` | 2026-08-10 | 2026-12-02 | **Señal, no indicador.** Investigar según contexto del anfitrión | Análisis `B2` |
| **Cifrado que se pausa al 29 % de memoria o 70 % de procesador** | `pattern` | 2026-08-10 | 2026-12-02 | **NO es detectable: es la AUSENCIA de la señal clásica.** Se publica para que nadie confíe en alertas de rendimiento | Análisis `B2`, `KJ-10` |

### A.5 Salvedades y lo que no se publica

- **El hash de §A.3 y tres de los cinco dominios de §A.2 proceden de la parte del análisis
  que no se leyó en original**, sino de un extracto. Se publican con esa salvedad explícita.
  Las dos direcciones de contrato, los seis puntos de acceso, los nombres de nota y los
  parámetros de cifrado **sí** son del texto leído en original.
- **No se publica ninguna dirección IP**, porque el análisis no publica ninguna.
- **No se publican los 109 dominios de víctima.** Son víctimas, no infraestructura.
- **No se publica ninguna técnica de acceso inicial**, porque no hay fuente (`G-1`).

## Anexo B — El expediente en bruto

| Magnitud | Valor |
|---|---|
| Entradas | 116 |
| Dominios distintos | 109 |
| Sin dominio | 6 |
| Sin país | 5 |
| Duplicación interna | 1 (0,9 %) |
| Ventana del sitio | 2026-06-15 → 2026-12-01 |
| **Primera observación del cifrador** | **julio de 2025** (grado `C3`) |
| **Hueco sin sitio de filtración** | **once meses** |
| Alta de la marca en el catálogo | 2026-06-15 |
| Bloque mayor | **64 entradas (55 %) el 10-07-2026** |
| Latinoamérica | 13 (11,2 %) *(15 etiquetadas)* |
| Chile | **0** *(2 etiquetadas, las 2 descontadas en §X-6)* |
| Espejos: catálogo / fabricante | **2 / 5** |

## Anexo C — Latinoamérica

| País | Entradas | ¿En el bloque del 10-07? |
|---|---|---|
| México | 4 | 3 |
| Brasil | 3 | 3 |
| Argentina | 3 | 2 |
| **Colombia** | **2** | **0** |
| Uruguay | 1 | 1 |
| **Chile** | **0** | **0** |
| **Total** | **13** | **9** |

**Nueve de las trece están en el volcado**, que es la base de la brecha `G-8`: las cuatro
restantes en cinco meses pueden ser el ritmo verdadero.

> **Esta tabla es la corregida de la v1.1.** La v1.0 publicaba quince entradas con Chile 2 y
> Costa Rica 1. Se descuentan `vinilon.com` (Indonesia) y `www.optimalcaresa.com` (España), y
> cambian de país `www.hasltda.com` (Chile → Colombia) y `coopebis.coop` (Costa Rica →
> Colombia). El método está en §X-6.

## Anexo D — Glosario de probabilidad y grados de fuente

| Término | Rango |
|---|---|
| Casi con certeza | ≥ 99 % |
| Muy probable | 80–95 % |
| Probable | 55–80 % |
| Posible | 40–60 % |
| Poco probable | 20–45 % |
| Casi imposible | ≤ 1 % |

Grados OTAN: credibilidad **A** (fiable) a **F** (no evaluable); información **1**
(confirmada) a **6** (no evaluable). `B2` para análisis de fabricante con telemetría propia;
`C3` para cobertura y rastreadores; `D4` para agregadores sin fuente primaria.

## Anexo E — Reproducibilidad

| Qué | Cómo |
|---|---|
| Histórico del actor | Punto final de histórico por grupo del agregador. **No el fichero anual** |
| Los tres instrumentos | `CTI-2026-068` §X-1, `CTI-2026-069` §X-1, `CTI-2026-070` §X-1 |
| **El cuarto discriminante** | **§X-1 de este informe.** Requiere un dato que NO está en el censo |
| Solape cruzado | Primera fecha por dominio y marca, censo completo más cuatro históricos |
| Telemetría de espejos | Campo de ubicaciones del catálogo, cruzado contra la lista del fabricante |
| Las dos direcciones de contrato | Verificables por cualquiera con una llamada de sólo lectura a cualquiera de los seis puntos de acceso. **No hecho por nosotros** (`G-5`) |
| Verificación ATT&CK | Utillaje propio contra v20.1. **Cazó `T1070.001` revocada en nuestra propia asignación** |

## Anexo F — Los cuatro discriminantes de fechado de la cartera

| # | Instrumento | Qué mide | Qué NO ve | Informe |
|---|---|---|---|---|
| 1 | **Tasa de escritura** | Ráfaga del agregador, >1 entrada/s. Hueco vacío de ×46 | Ingesta lenta y paginada | `CTI-2026-068` |
| 2 | **Fechas de ataque** | Cero por omisión + >50 % con más de 90 días + día = alta de marca | **Ciego** si la fecha está al valor por omisión | `CTI-2026-069` |
| 3 | **Duplicados anteriores** | Republicación del propio catálogo. 209 de 217 racimos en cero | Primera publicación de contenido nuevo | `CTI-2026-070` |
| **4** | **Hueco entre actor y sitio** | **Volcado de acumulado por construcción** | Nada, pero **el dato no está en el censo**: hay que buscarlo fuera, con el grado que tenga | **`CTI-2026-071`** |

**Los cuatro son necesarios y ninguno basta.** Este expediente es la prueba: el bloque del
55 % atraviesa los tres primeros sin que ninguno hable, y lo decide el cuarto.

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
| **1.2** | **2026-12-23** | **Primer ataque de este actor reconocido por su víctima: una universidad pública argentina que no está en su sitio de filtración.** Se añade `KJ-12` y §O-4.2 con la cronología, la recuperación desde cinta y la comprobación de que el expediente sigue en 116 entradas. Se deja constancia de que la prensa repite las dos víctimas chilenas que la v1.1 retiró; `KJ-5` no cambia. `G-3` se precisa. **Las cifras del censo no se tocan**, porque este caso no figura en él. **Caducidad NO extendida:** no se revalidó ningún juicio técnico |
| **1.1** | **2026-12-06** | **CORRECCIÓN MAYOR: este actor no tiene víctimas chilenas.** La vigilancia del 06-12-2026 leyó el campo de descripción de las dos entradas que la v1.0 publicaba como chilenas en su título, su `KJ-5`, su cabecera, su veredicto de §3.5 y sus anexos B y C: una se describe como empresa de Bucaramanga (Colombia) y la otra como fabricante de tuberías de Indonesia, y ninguna lleva dominio `.cl`. **La contradicción estaba dentro de la misma entrada del mismo fichero y la v1.0 no leyó ese campo.** Chile pasa de 2 a 0 y la relevancia chilena de §3.5 de MEDIO a BAJO. La proporción latinoamericana pasa de 15 de 116 (12,9 %) a 13 de 116 (11,2 %) al descontar además `www.optimalcaresa.com` (España, etiquetada de Argentina) y recolocar `coopebis.coop` (Costa Rica → Colombia). **Cae también la afirmación «la mayor proporción latinoamericana del lote», que ya era falsa el día de la emisión: `CTI-2026-072` mide 14,6 % y se publicó el mismo 02-12-2026 afirmando lo mismo de sí mismo.** En sentido contrario, la misma lectura **refuerza `KJ-3`**: el bloque del 10-07-2026 sube del 59 % al 61 % europeo, y las filas de §O-4 ahora suman sus totales, que en la v1.0 no sumaban. Se añaden `KJ-11` con el alcance del defecto medido sobre las 10.155 entradas del censo —57 de 661 entradas de país prioritario, el 8,6 %, un suelo—, §X-6 con la prueba reproducible de dos campos y sus dos errores declarados, la brecha `G-9` y la necesidad `I-9`. **Caducidad NO extendida:** no se revalidó ningún juicio técnico |
| **1.0** | **2026-12-02** | Primera emisión. Diez juicios. **Cuarto discriminante de fechado**, que decide un bloque del 55 % del expediente que los tres instrumentos anteriores declaran indecidible, y que exige un dato ajeno al censo. Tercer sentido del cero de solape: el mismo afiliado con dos cifradores. Medición de la cobertura de nuestra propia telemetría: dos espejos de cinco. Corrección medida de la frase geográfica del fabricante: el volcado es 59 % europeo y los cinco meses posteriores el 33 %. Diez asignaciones ATT&CK propias, con `T1070.001` cazada revocada en la verificación |

## Anexo H — Relación con el resto de la cartera

| Informe | Relación |
|---|---|
| **`CTI-2026-073`** | **Es la otra mitad del argumento de §E-3.** Aquel actor fue incautado y dejó de publicar; éste diseñó su publicación para que no se pueda incautar |
| **`CTI-2026-070`** | Su comprobación de coherencia resulta **necesaria y no suficiente** (§O-1): aquí las tres primeras fechas coinciden igual de bien y el expediente no es limpio |
| **`CTI-2026-069`** | Su brecha `G-1` se cierra sólo a medias: el instrumento 3 no bastaba y hacía falta el cuarto discriminante |
| **`CTI-2026-047`** | El fabricante atribuye el despliegue a un afiliado de los dos ecosistemas que aquel informe cubre. **§O-5 mide cero solape y explica por qué eso no lo refuta** |
| `CTI-2026-055` y `CTI-2026-066` | Aportan la prueba de catálogo y su límite; este informe añade el **tercer** sentido del cero |
| `CTI-2026-046`, `CTI-2026-042`, `CTI-2026-014` | Comparten una víctima cada uno; primacía dos a uno en contra de este actor |
| **`CTI-2026-014`** | **Y además comparte el defecto de `KJ-11`:** una de sus nueve reclamaciones chilenas describe una empresa colombiana. Las dos correcciones salieron de la misma lectura el 06-12-2026 |
| **`CTI-2026-072`** | **Es quien de verdad tiene la mayor proporción latinoamericana del lote** —14,6 % frente al 11,2 % de este informe—, y su única reclamación chilena **sí** pasa la prueba de los dos campos de §X-6 |

---

*Fin de `CTI-2026-071` v1.1. `TLP:CLEAR` · `PAP:WHITE`. Diez juicios. El cuarto discriminante
de fechado de la cartera, y el primero cuyo dato decisivo no está en el censo sino en
preguntar cuándo existió el sitio. Un actor que guarda su blog de filtraciones en una cadena
de bloques pública y por tanto no tiene sitio que apagar — y en el mismo lote, otro al que se
lo apagaron.*
