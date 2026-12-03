---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-070"
version: "1.0"
tipo: "Perfil de operación de extorsión doble + tercer dominio de validez del censo de exposición"
foco_regional: "Chile con DOS víctimas medidas, en energía y transporte · Latinoamérica 30 de 369"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "NIGHTSPIRE · NightSpire · `nightspire`"
fecha: "2026-12-02"
caduca: "2027-01-31"
distribucion: "Elaborado con CINCO MEDICIONES PROPIAS fechadas el 02-12-2026: el histórico completo por grupo (369 entradas, no el fichero anual); los TRES instrumentos de detección de relleno de la cartera aplicados a la vez; el solape cruzado contra las 227 marcas del censo; la telemetría viva de espejos del catálogo; y un censo de exposición de OCHO huellas distintas con el control obligatorio de país inexistente en las ocho. **La primera aportación es que el censo de exposición de `CTI-2026-065` SÍ funciona aquí, y con eso queda medido su tercer dominio de validez: vale con aparato de red que publica cadena de producto —dispersión de 1,8 entre huellas—, no vale con aplicación web (`CTI-2026-068`) y no hay nada que medir cuando el vector es una llamada (`CTI-2026-069`).** **La segunda es un negativo medido y no supuesto: el censo NO puede distinguir expuesto de vulnerable, porque el campo de versión está vacío en todo el mundo para este producto y el filtro de vulnerabilidad del buscador da CERO global.** **La tercera es que este expediente pasa los tres instrumentos sin activar ninguno, y era necesario comprobarlo antes de usar sus cifras.** La colección se disparó al revisar un mapa de priorización de un proveedor comercial de inteligencia; ese mapa NO se cita como fuente y ninguna afirmación de este informe se apoya en él —es disparador de colección, no evidencia—, conforme a `CTI-2026-031` §B.1, y el nombre propietario con que ese proveedor rotula a este actor NO se reproduce. **ADVERTENCIA: las diez herramientas del `Anexo A` son software legítimo y llevan tipo `artefacto`: no son indicadores bloqueables.** Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-070
## NIGHTSPIRE: entre dos mil cuatrocientos y cuatro mil trescientos aparatos expuestos en Chile, y el censo que no puede decir cuántos están al día
### Dos víctimas chilenas en energía y transporte, un expediente que pasa los tres instrumentos de la cartera sin activar ninguno, y el tercer dominio de validez de un método propio

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-070` |
| Versión | **1.0 — 2026-12-02** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión doble + tercer dominio de validez del censo de exposición |
| Actor | **`NIGHTSPIRE`**. El catálogo no le declara alias. Extorsión doble con cifrador propio escrito en Go, extensión `.nspire`, y programa de afiliados |
| Lo que la distingue | **Es el primer expediente de los cuatro últimos en el que hay algo concreto que parchear.** `CTI-2026-068` tenía vector de escáner sobre aplicación web y el censo de exposición falló; `CTI-2026-069` tenía vector de llamada telefónica y no había nada que contar. Éste tiene **un aparato de red, una vulnerabilidad en el catálogo oficial de explotadas y una cuenta de cuántos hay en Chile** |
| Foco regional | **Chile: DOS víctimas medidas**, una de energía y una de transporte, las dos de 2025. **Latinoamérica: 30 de 369 (8,1 %)**, con Brasil a la cabeza |
| Horizonte | **Operativo: campaña viva.** Última entrada el 30-11-2026. Veinte meses de actividad continua desde marzo de 2025 |
| Caducidad | **2027-01-31 (60 días).** El reparto de huellas de exposición de §X-2 cambia con cada pasada del buscador; el veredicto chileno de §E-3 no |
| Origen de los datos | **Cinco mediciones propias del 02-12-2026**: histórico completo por grupo (369 entradas); los **tres** instrumentos de relleno a la vez; solape cruzado contra 227 marcas; telemetría de **seis** espejos; y censo de exposición de **ocho huellas** con control en las ocho. Más el catálogo oficial de vulnerabilidades explotadas y las TTP declaradas por el agregador, con su grado |
| Relación con otros informes | **Cierra el método de `CTI-2026-065`**: su censo de exposición tiene ahora **tres dominios de validez medidos** y un cuarto imposible (§X-2). **Aplica los tres instrumentos de `CTI-2026-068` y `CTI-2026-069`** y los tres salen negativos, que es el resultado que había que comprobar. Usa la prueba de solape de `CTI-2026-055`. Comparte una víctima con `CTI-2026-014` y otra con `CTI-2026-057`, y en las dos **este actor publicó primero** |
| Paquete legible por máquina | Las tablas `cti:ioc` del `Anexo A` alimentan `ioc_index.csv`. **Diez herramientas legítimas con tipo `artefacto`**, un `cve`, la extensión del cifrador como `pattern` y **seis espejos de servicio oculto con su estado medido**. No hay direcciones IP ni hashes: ninguna fuente de grado suficiente publica ninguno |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **El censo de exposición de esta cartera SÍ funciona con este actor, y con ello quedan medidos sus tres dominios de validez.** Ocho huellas distintas para el mismo producto de red, con el control obligatorio de país inexistente **a cero en las ocho**. Las cuatro huellas que identifican el aparato dan entre **2.369 y 4.308** anfitriones en Chile: **dispersión de 1,8**. Compárese con `CTI-2026-068`, donde cinco huellas de una aplicación web dieron 27, 3, 0, 1 y 0 para el mismo producto, país y día. Valoramos **casi con certeza** *(≥99 %)* que el método sea válido para **aparato de red que publica cadena de producto en su anuncio de servicio** y no para texto en una página, porque la diferencia entre 1,8 y un orden de magnitud con ceros es estructural. **Confianza: alta.** *Base:* §X-2, medición propia del 02-12-2026. *Consecuencia:* la regla de `CTI-2026-068` se afina — no es «vale con protocolo en el cable», es **«vale cuando el propio servicio se nombra»**, y el banner de un aparato se nombra aunque hable por HTTP.

**KJ-2.** **Pero el censo NO puede decir cuántos de esos aparatos están al día, y el negativo está MEDIDO, no supuesto.** El campo de versión del buscador está **vacío en todo el mundo** para este producto: las consultas por rama 7.0, 7.2, 7.4 y 7.6 dan **cero global**, no cero chileno. Y el filtro de vulnerabilidad por identificador da **cero en el mundo** para la vulnerabilidad de este actor, con el indicador genérico de «tiene alguna vulnerabilidad» en 528 de 549.944 anfitriones, el **0,1 %**. Valoramos **casi con certeza** *(≥99 %)* que el censo mida **superficie de ataque y nunca estado de parche**, porque un cero mundial no es ausencia local sino campo inexistente. **Confianza: alta.** *Base:* §X-2.3, medición propia del 02-12-2026 con las seis consultas de rama y de identificador. *Consecuencia, y es la que importa:* las cifras de §X-2 **no son el número de aparatos vulnerables en Chile**. Son el número de aparatos alcanzables, y el vulnerable es un subconjunto que esta cartera no puede acotar. Quien convierta 4.308 en «4.308 objetivos» comete el error que este juicio existe para impedir.

**KJ-3.** **Hay dos víctimas chilenas medidas, y las dos están en sectores de servicio esencial.** `petroquim.cl`, clasificada en energía y servicios públicos, publicada el 10-06-2025; y `emotrans-chile.cl`, clasificada en transporte, publicada el 13-04-2025. Las dos de 2025 y ninguna en 2026. Valoramos **casi con certeza** *(≥99 %)* las dos reclamaciones, porque están en el histórico del propio actor con dominio y sector. **Confianza: alta** para la existencia de la reclamación, **no evaluada** para su veracidad —el actor afirma, nosotros registramos que lo afirma—. *Base:* §O-4. *Consecuencia:* este actor es el segundo de la cartera con dos chilenas sin informe previo, y el único de los cuatro de este lote cuyas dos víctimas están en infraestructura de servicio.

**KJ-4.** **Este expediente pasa los TRES instrumentos de relleno de la cartera sin activar ninguno, y comprobarlo era obligatorio antes de usar sus cifras.** El de la tasa de `CTI-2026-068`: ningún racimo supera una entrada por segundo. El de las fechas de `CTI-2026-069`: el racimo más cargado da **cero por ciento** de ataques declarados con más de noventa días. El de los duplicados de §O-3: **cero por ciento** de dominios republicados en los cuatro racimos de n≥10. Y la comprobación de coherencia que lo cierra: **la fecha de alta de la marca en el catálogo, 12-03-2025, coincide con el día en que la fuente abierta dice que se estrenó su sitio de filtración**, de modo que no hay nada anterior que rellenar. Valoramos **casi con certeza** *(≥99 %)* que el fechado de este expediente sea del actor y no del agregador. **Confianza: alta.** *Consecuencia:* es el primer expediente de la cartera que puede declarar su fechado limpio **con los tres instrumentos y una comprobación independiente**, y el contraste con los otros tres de este lote (§O-3) es lo que da sentido a haberlos pasado.

**KJ-5.** **El recuento no es computable, y la propia descripción del catálogo se queda corta.** De las 369 entradas, **100 no traen dominio** y 70 no traen país, de modo que las víctimas distintas están entre **261** y **361** sin poder estrecharse. Y la descripción que el agregador publica de este actor afirma «más de 250 víctimas», cuando su propio histórico tiene **369 entradas y 261 dominios distintos**. Valoramos **casi con certeza** *(≥99 %)* el intervalo, y **muy probable** *(80–95 %)* que la descripción esté simplemente desactualizada y no sea una corrección deliberada. **Confianza: alta para el intervalo, moderada para la causa.** *Base:* §E-5. *Consecuencia:* la ficha descriptiva de una marca y su histórico de reclamaciones son **dos productos distintos del mismo agregador**, y pueden discrepar en un 48 %. Citar la ficha cuando se dispone del histórico es un error evitable.

**KJ-6.** **La telemetría de espejos dice que tiene programa de afiliados, y lo dice el título de uno de sus propios servicios ocultos.** El catálogo registra **seis** espejos de sitio de filtración; **uno solo responde** hoy, titulado «Verify human». Y uno de los cinco caídos lleva por título, literalmente, **«RaaS Service Started»**. Valoramos **muy probable** *(80–95 %)* que opere como servicio para afiliados y no como equipo cerrado, porque el título es texto que el propio actor puso en su propia página. **Confianza: moderada-alta.** *Base:* §X-3, telemetría viva del 02-12-2026. *Consecuencia defensiva:* un programa de afiliados reparte vectores por operador, de modo que **la cadena de §T-1 describe lo observado y no lo único posible**, y el reparto geográfico puede cambiar por entrada de un afiliado nuevo sin que cambie nada del cifrador.

**KJ-7.** **No es un republicador: en las tres víctimas que comparte con otras marcas, publicó primero.** La prueba de solape contra las 227 marcas del censo da **dos marcas y tres víctimas** en total —dos con el actor de `CTI-2026-014` y una con el de `CTI-2026-057`—, y en las tres **la primera publicación es suya**. Su duplicación interna es de **8 entradas sobre 269 con dominio, el 2,2 %**. Valoramos **muy probable** *(80–95 %)* que sea reclamante original de su catálogo. **Confianza: moderada-alta.** *Base:* §O-5. *Consecuencia:* el contraste con `apt73` del mismo lote —38 % de un bloque republicado por la propia marca— sitúa a este actor en el extremo limpio de la escala, y la escala es el aporte de método de este lote.

**KJ-8.** **Las treinta y cinco técnicas que el agregador declara están vigentes, y dos de las treinta y cinco asignan una táctica que no es la canónica.** Verificadas contra v20.1 por estado de revocación: **cero revocadas, cero obsoletas**. Y la familia `G7.6` detecta dos desviaciones: la fuerza bruta declarada en acceso inicial cuando el catálogo la sitúa en acceso a credenciales, y la instrumentación de gestión declarada en movimiento lateral cuando el catálogo la sitúa en ejecución. Valoramos **casi con certeza** *(≥99 %)* los dos resultados. **Confianza: alta.** *Base:* §T-2. *Consecuencia:* la tasa de desviación de táctica es **2 de 35 (5,7 %)** en una ficha de agregador frente a **3 de 9 (33 %)** en el aviso oficial medido en `CTI-2026-069`. Es una muestra de dos, pero apunta a que **la desviación no correlaciona con el grado de la fuente**, y por tanto `G7.6` hay que pasarla a toda tabla copiada, venga de donde venga.

**KJ-9.** **El vector declarado tiene producto, identificador y catálogo oficial, lo que lo hace la primera amenaza accionable de los cuatro últimos informes.** La vía principal que la fuente abierta atribuye a este actor es la explotación de una omisión de autenticación en el sistema operativo de un aparato de red perimetral, con puntuación **9,6**, incorporada al **catálogo oficial de vulnerabilidades explotadas el 14-01-2025** y explotada como día cero desde noviembre de 2024. Afecta a dos ramas concretas del producto. Valoramos **probable** *(55–80 %)* que sea su vía principal —la atribución es de proveedor y hay reportes discrepantes que citan escritorio remoto expuesto— y **casi con certeza** *(≥99 %)* los datos de la vulnerabilidad, que son del catálogo oficial. **Confianza: moderada para el vector, alta para la vulnerabilidad.** *Consecuencia:* §E-4 da la única acción con ventaja temporal de este informe, y por una vez es una acción de parcheo y no de procedimiento.

**KJ-10.** **La discrepancia entre fuentes sobre el vector no se resuelve y se publica como tal.** Un proveedor lo da como vía principal; otro informe de respuesta a incidentes dice que el acceso solía venir por escritorio remoto expuesto; un tercer rastreador declara el vector **desconocido**. Valoramos **posible** *(40–60 %)* que coexistan las dos vías por tratarse de un programa de afiliados (`KJ-6`), que es la explicación que hace compatibles los tres reportes sin suponer que alguno miente. **Confianza: baja-moderada**, y por eso es `G-2` y no un juicio firme. *Base:* tres análisis de proveedor de grado `C3` que discrepan, más la ficha del agregador `D4`; ninguna fuente de grado A o B se pronuncia. *Consecuencia:* la defensa no puede elegir una de las dos; §E-4 cubre las dos porque **cuesta lo mismo**.

> **Qué cambiaría estos juicios.** Cuatro falsadores: **(1)** que el buscador empiece a publicar versión para este producto, lo que convertiría `KJ-2` en obsoleto y permitiría al fin acotar lo vulnerable; **(2)** que aparezca una víctima chilena de 2026, que no refutaría `KJ-3` pero reabriría el horizonte de §E-3; **(3)** que un informe de respuesta a incidentes de grado A o B contradiga el vector, lo que decidiría `KJ-10`; **(4)** que el actor deje de cifrar y pase a extorsión sin cifrado, lo que invalidaría §E-1 y acercaría su perfil al del informe anterior.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

Los tres informes anteriores de esta cartera terminaron, cada uno a su manera, sin nada que
parchear. Uno midió un actor cuyo vector era un escáner contra aplicaciones web y descubrió
que el censo de exposición no sirve para eso. El siguiente midió un actor cuyo vector era una
llamada telefónica y concluyó que no había superficie técnica que contar. **Éste sí la tiene,
y por eso el informe es, antes que un perfil de actor, el cierre de un método propio.**

El censo de exposición de `CTI-2026-065` llevaba dos informes sin poder aplicarse. Aquí se
aplica, con ocho huellas distintas para el mismo aparato de red y el control obligatorio de
país inexistente a cero en las ocho. **Las cuatro huellas que identifican el aparato dan
entre 2.369 y 4.308 anfitriones en Chile: una dispersión de 1,8.** Frente a los 27, 3, 0, 1,
0 que dio una aplicación web en el informe de hace dos días, eso es la diferencia entre un
instrumento y una anécdota.

De modo que el método tiene ahora tres dominios medidos y la regla se puede escribir con
precisión: **vale cuando el propio servicio se nombra en su anuncio**, y el banner de un
aparato se nombra aunque hable por HTTP. No vale cuando la huella es texto en una página.

**Y tiene un cuarto dominio que es imposible, con el negativo medido y no supuesto.** El
censo no puede decir cuántos de esos aparatos están al día: el campo de versión del buscador
está **vacío en todo el mundo** para este producto, y el filtro por identificador de
vulnerabilidad da **cero global**. Un cero mundial no es ausencia local: es campo
inexistente. Conviene subrayarlo porque es donde una cifra como 4.308 se convierte en
alarmismo si nadie lo dice: **son aparatos alcanzables, no aparatos vulnerables**, y el
subconjunto vulnerable esta cartera no lo puede acotar.

**Sobre el actor, lo primero fue comprobar que sus cifras se pueden usar.** Esta cartera ha
publicado en cuarenta y ocho horas tres instrumentos para detectar cuándo el censo público
está fechado por el agregador y no por el adversario. Aplicados los tres a este expediente,
**ninguno se activa**: ningún racimo escribe a más de una entrada por segundo, ninguno
declara ataques viejos, ninguno republica dominios. Y hay una comprobación independiente que
lo cierra: **la fecha en que el agregador dio de alta la marca coincide con el día en que la
fuente abierta dice que se estrenó el sitio de filtración**, así que no había nada anterior
que rellenar. Es el primer expediente de la cartera que puede declarar su fechado limpio con
los tres instrumentos a la vez.

Lo que queda del actor es un perfil de extorsión doble ordinario con dos detalles que
merecen nota. **Uno: tiene programa de afiliados, y lo dice el título que él mismo puso a uno
de sus servicios ocultos**, hoy caído. Eso importa porque un programa de afiliados reparte
vectores por operador y explica sin suponer mala fe que tres fuentes den tres vías de acceso
distintas. **Dos: no es un republicador.** Comparte tres víctimas con otras dos marcas de las
doscientas veintisiete del censo, y en las tres publicó primero; su duplicación interna es
del 2,2 %. En el mismo lote hay un actor cuyo bloque republica el 38 % de su propio catálogo
viejo, y tener los dos extremos medidos es lo que convierte la observación en escala.

**Para Chile hay dos víctimas, las dos de 2025, en energía y en transporte.** Ninguna en
2026. Y por una vez la consecuencia defensiva no es un procedimiento sino un parche con
identificador, fecha de catálogo oficial y dos ramas de producto concretas, que §E-4
desarrolla.

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

1. **¿Dónde vale el censo de exposición de esta cartera?** En aparato de red que se nombra;
   no en aplicación web. Tercer dominio medido. §X-2.
2. **¿Puede decir cuántos están sin parchear?** No, y el negativo está medido. §X-2.3.
3. **¿Se pueden usar las cifras de este expediente?** Sí: los tres instrumentos salen
   negativos y hay comprobación independiente. §O-3.
4. **¿Cuál es la exposición chilena y cuántas víctimas chilenas hay?** §X-2 y §O-4.

### 3.2 Qué NO responde

- **No dice cuántos aparatos chilenos son vulnerables.** `KJ-2`. Es el límite medido del
  instrumento y la frase más importante del informe.
- **No decide el vector de acceso inicial.** Tres fuentes dan tres cosas; `KJ-10` y `G-2`.
- **No verifica ninguna reclamación de víctima.** Registramos que el actor lo afirma.
- **No publica infraestructura de operación.** No hay direcciones ni hashes de grado
  suficiente en ninguna fuente consultada. `G-4`.
- **No reconstruye ninguna intrusión.** Las 35 técnicas de §T-2 son declaración del
  agregador, grado `D4`, y se publican con ese grado y verificadas de vigencia.

### 3.3 Fuentes y grados

<!-- cti:table highlight="propia" -->

| Fuente | Tipo | Cred. | Info. | Nota |
|---|---|---|---|---|
| **Medición propia — histórico por grupo**, 02-12-2026 | Propia | **A** | **1** | 369 entradas, **no** el fichero anual. Base de `KJ-3`, `KJ-5`, `KJ-7` |
| **Medición propia — los tres instrumentos**, 02-12-2026 | Propia | **A** | **1** | Base de `KJ-4` y de la escala de §O-3 |
| **Medición propia — censo de exposición de ocho huellas**, 02-12-2026 | Propia | **A** | **1** | Con control de país inexistente en las ocho. Base de `KJ-1` y `KJ-2` |
| **Medición propia — telemetría de espejos**, 02-12-2026 | Propia | **A** | **1** | Seis espejos con estado. Base de `KJ-6` |
| **Medición propia — solape cruzado contra 227 marcas**, 02-12-2026 | Propia | **A** | **1** | Base de `KJ-7` |
| **Catálogo oficial de vulnerabilidades explotadas** y ficha oficial de la vulnerabilidad | Oficial | **A** | **1** | Puntuación, ramas afectadas, fecha de incorporación. Base de `KJ-9` |
| Catálogo MITRE ATT&CK Enterprise v20.1 | Oficial | **A** | **1** | Verificación de §T-2 por revocación y por táctica canónica |
| **Ficha de grupo del agregador público** (descripción, herramientas, 35 técnicas, espejos) | OSINT agregado | **D** | **4** | De aquí salen las TTP de §T-1 y §T-2, **sin fuente primaria citada en la propia ficha**. Se publican con este grado y verificadas de vigencia |
| Análisis de proveedores de seguridad sobre el vector y el utillaje | OSINT | **C** | **3** | Tres fuentes, **y discrepan** entre sí sobre el acceso inicial. Sostiene `KJ-9` con el grado que le corresponde y genera `KJ-10` |
| `CTI-2026-065`, `CTI-2026-068`, `CTI-2026-069` | Propia (cartera) | **A** | **1** | Los instrumentos y el método de censo que aquí se aplican y se acotan |

### 3.4 Lo que esta cartera hizo distinto esta vez

**Se pasaron los tres instrumentos ANTES de usar una sola cifra del expediente.** Hasta
`CTI-2026-068` la cartera publicaba recuentos del censo y luego descubría que el fechado era
del agregador. Desde este informe el orden se invierte: primero se comprueba que el
expediente es limpio, y sólo después se cuenta. En este caso salió limpio; en el siguiente
del lote no.

**Se midió el límite del propio instrumento en vez de sólo su resultado.** Era cómodo
publicar «4.308 aparatos Fortinet expuestos en Chile» y dejarlo ahí. Lo que se publica es el
rango entre huellas, el control de las ocho, **y la demostración de que el estado de parche
es inalcanzable** — que es la mitad incómoda y la que impide que la cifra se use mal.

**Se dejó una discrepancia sin resolver en vez de elegir la fuente más conveniente.** Tres
fuentes dan tres vectores de acceso inicial. Se publica la discrepancia, se ofrece la
explicación que las hace compatibles —el programa de afiliados— y se marca como brecha.

### 3.5 Veredicto

<!-- cti:table highlight="MEDIO" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — victimología** | **MEDIO** | Dos víctimas medidas, en energía y transporte, las dos de 2025. `KJ-3` |
| **Relevancia para Chile — superficie expuesta** | **MEDIO-ALTO** | Entre 2.369 y 4.308 aparatos alcanzables. `KJ-1` |
| **Relevancia para Chile — superficie VULNERABLE** | **NO MEDIBLE** | Y es un límite del instrumento, no una ausencia de riesgo. `KJ-2` |
| **Relevancia para Latinoamérica** | **MEDIO** | 30 de 369 (8,1 %), Brasil 8, Colombia 4, México 4 |
| **Actividad actual** | **ALTA** | Última entrada el 30-11-2026; veinte meses continuos |
| **Fiabilidad del expediente público** | **ALTA, y comprobada con tres instrumentos** | `KJ-4`. Es el primero de la cartera que lo puede declarar así |
| **Calidad de la atribución de vector** | **BAJA** | Tres fuentes, tres vectores. `KJ-10`, `G-2` |
| **Accionabilidad defensiva** | **ALTA, y por primera vez en cuatro informes** | Vulnerabilidad con identificador, puntuación 9,6 y catálogo oficial. `KJ-9`, §E-4 |
| **Aporte metodológico a la cartera** | **ALTO** | Tercer dominio de validez del censo y un cuarto imposible medido. `KJ-1`, `KJ-2` |

---

# NIVEL ESTRATÉGICO

## E-1. Qué clase de operación es

<!-- cti:detalle -->

Extorsión doble clásica, que en este lote de cuatro informes es casi una rareza: cifra **y**
publica. El cifrador es propio, escrito en Go, con arquitectura modular, cifrado híbrido
—simétrico de 256 bits para el contenido y asimétrico de 2.048 para proteger la clave— y
añade la extensión `.nspire`. Todo ello según la ficha del agregador, grado `D4`, que es el
único sitio donde está descrito.

Dos rasgos de modelo de negocio que sí tienen consecuencia:

- **Plazos de rescate cortos.** La descripción del agregador habla de plazos de **dos días**.
  Si es cierto, comprime la ventana de decisión de la víctima hasta un punto en que no cabe
  una evaluación forense previa, lo que es presión por diseño.
- **Programa de afiliados.** `KJ-6`: uno de sus propios servicios ocultos se titula «RaaS
  Service Started». Eso significa que el operador de una intrusión concreta puede no ser
  quien escribió el cifrador, y de ahí la discrepancia de vectores de `KJ-10`.

## E-2. Veinte meses de actividad, y el reparto que importa

<!-- cti:bars title="Los países declarados, 369 entradas" -->

| País | Entradas |
|---|---|
| Estados Unidos | 98 |
| **Sin país declarado** | **70** |
| Turquía | 14 |
| India | 13 |
| España | 12 |
| Francia | 12 |
| Reino Unido | 11 |
| Taiwán | 11 |
| **Toda Latinoamérica** | **30** |

Y los sectores, que dan la lectura más útil:

<!-- cti:bars title="Sector declarado" -->

| Sector | Entradas |
|---|---|
| Manufactura | 63 |
| Sin determinar | 56 |
| Servicios profesionales | 41 |
| Tecnología | 40 |
| Sanidad | 32 |
| Comercio | 23 |

**Manufactura en primer lugar es coherente con el vector declarado.** Un aparato de red
perimetral en el borde de una planta industrial es, típicamente, el único punto de acceso
remoto y el que menos ventanas de mantenimiento tiene. No es prueba de nada, pero es la clase
de coincidencia que hace la atribución de `KJ-9` más plausible que las alternativas.

## E-3. Chile: dos víctimas, y las dos en servicio esencial

<!-- cti:timeline -->

| Fecha de publicación | Víctima | Sector declarado |
|---|---|---|
| **2025-04-13** | `emotrans-chile.cl` | **Transporte** |
| **2025-06-10** | `petroquim.cl` | **Energía y servicios públicos** |

Dos reclamaciones, con dos meses de separación, las dos en 2025 y ninguna en 2026. Sobre esto
hay que decir tres cosas con precisión distinta:

1. **Que el actor las reclamó es casi seguro** *(≥99 %)*: están en su histórico con dominio y
   sector.
2. **Que el compromiso ocurriera no lo verificamos.** Esta cartera no ha confirmado ninguna
   de las dos con la organización afectada ni con fuente independiente. `G-3`.
3. **Que el silencio de 2026 signifique desinterés por Chile es poco probable** *(20–45 %)*:
   con 8,1 % de reparto latinoamericano y 369 entradas, dos chilenas en veinte meses está
   dentro de lo que cabe esperar por azar, y un hueco de un año no distingue desinterés de
   casualidad.

<!-- cti:note type="warn" -->

> **Lo que sí merece atención, y no es la victimología.** Las dos víctimas chilenas están en
> transporte y en energía. Este actor no selecciona por sector —su reparto es ancho— pero el
> vector que se le atribuye **sí selecciona por arquitectura**: elige a quien tiene un
> concentrador de acceso remoto perimetral expuesto, y eso describe a buena parte de la
> infraestructura industrial y logística chilena.
>
> De modo que el riesgo chileno de este actor **no se lee en sus dos víctimas**, se lee en los
> miles de aparatos de §X-2. Y ahí la cifra importa, con la salvedad de `KJ-2` pegada a ella.

## E-4. La acción con ventaja temporal, y por primera vez en cuatro informes es un parche

<!-- cti:detalle -->

Los tres informes anteriores terminaron en medidas de procedimiento porque sus actores no
dejaban nada que parchear. Éste sí, y la acción es concreta:

1. **Inventariar los concentradores de acceso remoto perimetral propios** y su rama de
   versión. Es el paso que el censo de exposición **no puede dar por nadie** (`KJ-2`): sólo
   la organización sabe en qué rama está su aparato.
2. **Comprobar la rama contra las dos afectadas** por la vulnerabilidad de `KJ-9`, que están
   nombradas en el `Anexo A` con su intervalo exacto.
3. **Comprobar si existen cuentas administrativas creadas en el aparato que nadie reconozca.**
   La ficha declara creación de cuenta administrativa posterior a la explotación como
   mecanismo de persistencia: **el parche no la quita**. Parchear sin auditar cuentas deja al
   intruso dentro.
4. **Cubrir también la vía alternativa** —escritorio remoto expuesto con credenciales
   comprometidas y fuerza bruta—, porque `KJ-10` no permite elegir entre las dos y cerrar el
   escritorio remoto al exterior **cuesta lo mismo** que parchear.
5. **Vigilar la aparición de las diez herramientas del `Anexo A`** donde no estén autorizadas.
   Igual que en el informe anterior: **lo anómalo no es la herramienta, es que aparezca.**

Los puntos 1 a 3 tienen ventaja temporal real: la vulnerabilidad está en el catálogo oficial
desde enero de 2025, de modo que **quien siga expuesto hoy lleva veintitrés meses de
retraso**, y esa es la población que el actor cosecha.

## E-5. El recuento, y la ficha que se contradice con su propio histórico

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Entradas en el histórico por grupo | **369** |
| Dominios distintos | **261** |
| Entradas sin dominio | **100** |
| Entradas sin país | **70** |
| Duplicación interna | 8 entradas (**2,2 %**) |
| **Víctimas distintas: intervalo** | **entre 261 y 361** |
| **Lo que la ficha descriptiva del agregador afirma** | **«más de 250»** |

La ficha y el histórico son **dos productos distintos del mismo agregador** y discrepan en un
48 %. Valoramos **muy probable** *(80–95 %)* que la ficha esté desactualizada y no corregida.
*Consecuencia de método:* **cuando se dispone del histórico, la ficha no se cita.** Es una
regla barata y evita el caso contrario, que es citar «más de 250» en un informe fechado el
día en que el histórico dice 369.

---

# NIVEL OPERACIONAL

## O-1. Veinte meses, en forma de curva

<!-- cti:detalle -->

Ventana completa: **12-03-2025 → 30-11-2026**. El alta de la marca en el catálogo del
agregador es **12-03-2025**, el mismo día de la primera entrada, y la fuente abierta sitúa el
estreno del sitio de filtración en esa fecha. **Las tres coinciden**, y esa triple
coincidencia es la comprobación independiente de `KJ-4`: no hay período anterior del que
rellenar nada.

## O-2. Los cuatro racimos del expediente

<!-- cti:table highlight="0 %" -->

| Día | n | Tasa de escritura | % con fecha de ataque por omisión | % con ataque >90 d | % de dominios republicados |
|---|---|---|---|---|---|
| 2026-10-09 | 12 | por debajo del umbral | 8 % | **0 %** | **0 %** |
| 2026-07-27 | 12 | por debajo del umbral | 0 % | **0 %** | **0 %** |
| 2026-02-14 | 19 | 0,068 /s | 5 % | **0 %** | **0 %** |
| 2025-04-13 | 13 | por debajo del umbral | 0 % | **0 %** | **0 %** |

Ninguno de los cuatro activa ninguno de los tres instrumentos. El más cargado, el de febrero
de 2026, se escribió en 280 segundos a 0,068 entradas por segundo: **ritmo de recolección
normal, no ráfaga**.

## O-3. La escala que este lote hace posible

<!-- cti:detalle -->

El valor de haber pasado los tres instrumentos a cuatro actores el mismo día no está en los
cuatro resultados por separado: está en que ahora hay **una escala con los dos extremos
medidos**.

<!-- cti:table highlight="38 %" -->

| Actor del lote | Instrumento 1 (tasa) | Instrumento 2 (fechas) | Instrumento 3 (duplicados) | Lectura |
|---|---|---|---|---|
| **`nightspire`** (este informe) | negativo | negativo | **0 %** | **Expediente limpio.** Fechado del actor |
| `Deadlock` | negativo | **ciego** (100 % por omisión) | 0 % | Un racimo de 64 que es el **55 %** de su expediente y que **ningún instrumento decide por sí solo** |
| `killsec` | negativo | **ciego** (100 % por omisión) | 0 % | Tres racimos ciegos; el expediente se sostiene por otra vía |
| **`apt73`** | negativo | **ciego** (95 % por omisión) | **38 %** | **Republicación medida de su propio catálogo de 2024** en un bloque de 2026 |

**La fila de `apt73` es la que cierra la brecha `G-1` de `CTI-2026-069`**, que declaraba
indetectable la ingesta lenta de un sitio sin fechas. El instrumento 3 no usa la fecha de
ataque en absoluto —usa la identidad de la víctima contra el contenido anterior del propio
catálogo—, y por eso ve lo que los otros dos no pueden.

### O-3.1 El enunciado del tercer instrumento

> **Un racimo marca-día es republicación cuando una fracción apreciable de sus dominios ya
> había sido publicada por LA MISMA MARCA en una fecha ANTERIOR.**

Calibración sobre el censo completo, racimos con diez dominios o más: **209 de 217 están en
el 0 % exacto**. Mediana 0, percentil 90 **0**, percentil 95 **0**, percentil 99 **18 %**,
máximo **31 %**. Es la distribución más limpia de los tres instrumentos: **no hay que elegir
umbral, porque el 96 % de los racimos está en cero.**

Y en los cuatro históricos de este lote: tres actores en **0 %** exacto y `apt73` en **38 %**,
que es por encima del máximo observado en todo el censo.

<!-- cti:note type="warn" -->

> **Dos trampas del tercer instrumento, y la primera es grave.**
>
> **Exige el HISTÓRICO POR GRUPO, no el censo anual.** Los 23 duplicados de `apt73` son de
> **2024**, que queda fuera de la ventana del censo de 2025-2026. Medido sobre el censo, ese
> bloque da **0 %** y el instrumento no ve nada. Es la regla `R7` con la consecuencia más
> cara hasta ahora: **aplicar este instrumento sobre el fichero anual lo convierte en ciego
> para toda republicación de contenido anterior a la ventana**, que es precisamente el caso
> que busca.
>
> **Y la dirección importa.** Hay que comprobar que el duplicado sea **anterior**, no
> simplemente que exista. Un dominio que aparece dos veces porque el actor lo publicó y lo
> volvió a publicar al día siguiente no es republicación de catálogo. En `apt73` los 23
> duplicados son **23 anteriores y 0 posteriores**, y esa asimetría total es parte de la
> evidencia.

## O-4. Las dos chilenas, y lo que no se puede decir de ellas

<!-- cti:detalle -->

| Publicación | Dominio | Sector declarado | Verificación propia |
|---|---|---|---|
| 2025-04-13 | `emotrans-chile.cl` | Transporte | **ninguna** |
| 2025-06-10 | `petroquim.cl` | Energía y servicios públicos | **ninguna** |

Las dos aparecen en el racimo o el entorno de fechas en que el actor publicaba a ritmo
normal, de modo que **no están afectadas por ninguna de las tres patologías de fechado**: su
día de publicación es su día de publicación.

**No se ha contactado con ninguna de las dos organizaciones y no se ha buscado confirmación
independiente.** Es `G-3`, y se declara porque la tentación de tratar una reclamación de
sitio de filtración como hecho confirmado es exactamente lo que `CTI-2026-067` y
`CTI-2026-068` pasaron dos informes desmontando.

## O-5. No es un republicador: la prueba de solape

<!-- cti:detalle -->

Aplicada la prueba de `CTI-2026-055` contra las 227 marcas del censo más los históricos
completos de los otros tres actores de este lote:

<!-- cti:table highlight="primero" -->

| Marca con víctima común | Víctimas comunes | ¿Quién publicó primero? |
|---|---|---|
| El actor de `CTI-2026-014` | 2 | **`nightspire`, las dos** |
| El actor de `CTI-2026-057` | 1 | **`nightspire`** |
| **Total** | **3 de 261 dominios (1,1 %)** | **3 de 3 suyas** |

Tres víctimas compartidas sobre doscientos sesenta y un dominios, y en las tres la primera
publicación es suya. Valoramos **muy probable** *(80–95 %)* que sea reclamante original.

<!-- cti:note type="info" -->

> **Y una afirmación de fuente abierta que esta medición refuta.** Un análisis de proveedor
> sobre otro actor de este mismo lote sostiene que una minoría de sus publicaciones repite
> víctimas reclamadas antes por otros grupos, **y nombra a este actor entre ellos**. Medido:
> el solape entre las dos marcas es de **cero víctimas**. No es «una minoría»: es ninguna.
>
> Se consigna sin dramatismo —una afirmación de grado `C3` refutada por medición propia de
> grado `A1` es el curso normal de las cosas— pero se consigna, porque es la segunda vez en
> dos informes que una cifra de proveedor no sobrevive a la comprobación.

---

# NIVEL TÁCTICO

## T-1. La cadena declarada, con su grado pegado

<!-- cti:note type="warn" -->

> **Todo lo de este epígrafe es grado `D4`:** sale de la ficha de grupo del agregador
> público, que **no cita fuente primaria**, y de análisis de proveedor de grado `C3` que
> **discrepan entre sí** sobre el acceso inicial. Esta cartera no ha observado ninguna
> intrusión de este actor. Se publica porque es detallado y verificable de vigencia, no
> porque esté corroborado.

<!-- cti:stages -->

| # | Etapa | Lo declarado |
|---|---|---|
| **1** | **Acceso inicial — vía A** | Explotación de la omisión de autenticación del `Anexo A` en el aparato de red perimetral, que concede **privilegio de superadministrador sin credenciales** |
| **1'** | **Acceso inicial — vía B** | Credenciales de escritorio remoto comprometidas, **fuerza bruta** contra el inicio de sesión remoto y **agotamiento de segundo factor** |
| **1''** | **Acceso inicial — vía C** | Adjuntos maliciosos y descarga pasiva |
| **2** | **Persistencia en el aparato** | **Creación de cuenta administrativa** en el equipo perimetral tras la explotación. Es la etapa que el parche **no** deshace |
| **3** | **Persistencia en el anfitrión** | Tarea programada, creación y modificación de servicio, y claves de ejecución automática del registro |
| **4** | **Reconocimiento** | Barrido de red con escáner de direcciones, enumeración de procesos y de sistema, **indexado de ficheros con un buscador de escritorio** |
| **5** | **Credenciales** | Volcado de memoria del proceso de autenticación local y recolección de credenciales almacenadas |
| **6** | **Movimiento lateral** | Escritorio remoto, ejecución remota sobre comparticiones administrativas, instrumentación de gestión |
| **7** | **Recolección** | Recolección automatizada y **compresión con utilidad de archivo** |
| **8** | **Exfiltración** | Cliente de copia segura, herramienta de sincronización, y **subida a almacenamiento en nube de consumo**. La ficha documenta un caso de **1,5 TB** |
| **9** | **Impacto** | Cifrado híbrido, extensión `.nspire`, y publicación en sitio de filtración con **plazo de dos días** |

**Lo accionable de esta cadena no es el paso 1, es el paso 2.** La creación de una cuenta
administrativa en el aparato sobrevive al parche, de modo que una organización que parchee en
diciembre de 2026 un aparato comprometido en 2025 **sigue comprometida**. Es el punto 3 de
§E-4 y la razón de que el orden de las acciones importe.

## T-2. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Resource Development | T1587 | Develop Capabilities | Ficha del agregador `D4`, verificada vigente en v20.1 |
| Initial Access | T1190 | Exploit Public-Facing Application | Ficha `D4` + catálogo oficial de explotadas, verificada vigente |
| Initial Access | T1566 | Phishing | Ficha `D4`, verificada vigente |
| Execution | T1059 | Command and Scripting Interpreter | Ficha `D4`, verificada vigente |
| Execution | T1053 | Scheduled Task/Job | Ficha `D4`, verificada vigente |
| Execution | T1047 | Windows Management Instrumentation | Ficha `D4`; **la ficha la declara en movimiento lateral**, normalizada aquí |
| Execution | T1072 | Software Deployment Tools | Ficha `D4`, verificada vigente |
| Persistence | T1136 | Create Account | Ficha `D4`, verificada vigente. **Es la etapa que el parche no deshace** |
| Persistence | T1547 | Boot or Logon Autostart Execution | Ficha `D4`, verificada vigente |
| Persistence | T1547.001 | Registry Run Keys / Startup Folder | Ficha `D4`, verificada vigente |
| Privilege Escalation | T1068 | Exploitation for Privilege Escalation | Ficha `D4`, verificada vigente |
| Stealth | T1078 | Valid Accounts | Ficha `D4`, verificada vigente |
| Stealth | T1027 | Obfuscated Files or Information | Ficha `D4`, verificada vigente |
| Stealth | T1036 | Masquerading | Ficha `D4`, verificada vigente |
| Stealth | T1070 | Indicator Removal | Ficha `D4`, verificada vigente |
| Stealth | T1218 | System Binary Proxy Execution | Ficha `D4`, verificada vigente |
| Credential Access | T1003 | OS Credential Dumping | Ficha `D4`, verificada vigente |
| Credential Access | T1003.001 | LSASS Memory | Ficha `D4`, verificada vigente |
| Credential Access | T1110 | Brute Force | Ficha `D4`; **la ficha la declara en acceso inicial**, normalizada aquí |
| Credential Access | T1552 | Unsecured Credentials | Ficha `D4`, verificada vigente |
| Discovery | T1046 | Network Service Discovery | Ficha `D4`, verificada vigente |
| Discovery | T1057 | Process Discovery | Ficha `D4`, verificada vigente |
| Discovery | T1082 | System Information Discovery | Ficha `D4`, verificada vigente |
| Discovery | T1083 | File and Directory Discovery | Ficha `D4`, verificada vigente |
| Lateral Movement | T1021.001 | Remote Desktop Protocol | Ficha `D4`, verificada vigente |
| Lateral Movement | T1021.002 | SMB/Windows Admin Shares | Ficha `D4`, verificada vigente |
| Collection | T1119 | Automated Collection | Ficha `D4`, verificada vigente |
| Collection | T1560 | Archive Collected Data | Ficha `D4`, verificada vigente |
| Collection | T1560.001 | Archive via Utility | Ficha `D4`, verificada vigente |
| Command and Control | T1071 | Application Layer Protocol | Ficha `D4`, verificada vigente |
| Command and Control | T1573 | Encrypted Channel | Ficha `D4`, verificada vigente |
| Exfiltration | T1041 | Exfiltration Over C2 Channel | Ficha `D4`, verificada vigente |
| Exfiltration | T1048 | Exfiltration Over Alternative Protocol | Ficha `D4`, verificada vigente |
| Exfiltration | T1567.002 | Exfiltration to Cloud Storage | Ficha `D4`, verificada vigente |
| Impact | T1486 | Data Encrypted for Impact | Ficha `D4`, verificada vigente |

<!-- cti:note type="info" -->

> **Las treinta y cinco, vigentes.** Verificado el 02-12-2026 contra v20.1, 1.158 técnicas,
> por estado de revocación. **Cero revocadas, cero obsoletas.**
>
> **Y dos de las treinta y cinco declaran una táctica que no es la canónica** —`T1110` en
> acceso inicial y `T1047` en movimiento lateral—, normalizadas en la tabla de arriba con la
> desviación consignada en la columna de base. Eso da **5,7 %** de desviación en una ficha de
> agregador de grado `D4`, frente al **33 %** medido en `CTI-2026-069` sobre un aviso oficial
> de grado `A1`.
>
> **Muestra de dos, pero el signo es contraintuitivo y conviene anotarlo:** la desviación de
> táctica **no parece correlacionar con el grado de la fuente**. La consecuencia operativa es
> que `G7.6` hay que pasarla a **toda** tabla copiada, no sólo a las de fuente secundaria. Es
> `I-6`.

---

# NIVEL TÉCNICO

## X-1. El tercer instrumento, en forma reproducible

<!-- cti:detalle -->

**Entrada:** el **histórico por grupo** de una marca. **No el fichero anual** (§O-3.1).
**Agrupación:** por par (marca, día de publicación), con diez dominios o más.
**Estadístico:** proporción de los dominios del racimo cuya **primera** aparición en el
histórico de esa misma marca es **anterior** al día del racimo.
**Lectura:** el 96 % de los racimos del censo está en cero exacto; cualquier valor apreciable
es anómalo, y por encima del 31 % se sale del máximo observado.
**Comprobación obligatoria:** contar duplicados anteriores y posteriores por separado. Una
asimetría total —todo anterior, nada posterior— es parte de la evidencia; un reparto
equilibrado indica republicación inmediata y no de catálogo.

## X-2. El censo de exposición, sus tres dominios y el cuarto imposible

### X-2.1 Las ocho huellas

<!-- cti:table highlight="2369" -->

| Huella | Mundo | Chile | Control de país inexistente |
|---|---|---|---|
| Título de interfaz del aparato | 564.530 | **2.369** | **0** |
| Cadena de producto, nombre del aparato | 514.445 | **4.143** | **0** |
| Cadena de producto, nombre del fabricante | 549.944 | **4.308** | **0** |
| Nombre común del certificado | 272.561 | **2.673** | **0** |
| Huella de icono conocida | 132.058 | 1.008 | **0** |
| Puerto de gestión alternativo + título | 19.584 | 260 | **0** |
| Texto de página de inicio de sesión | 5.962 | 26 | **0** |
| Emisor del certificado del fabricante | **0** | 0 | **0** |

**Siete de las ocho válidas** —la última se descarta por el mismo criterio que descartó otra
en `CTI-2026-068`: una huella con **cero mundial** no es una medición, es una cadena que no
existe en la taxonomía del buscador—. Y **los ocho controles a cero**, que es el requisito
que `CTI-2026-065` impuso.

**Las cuatro huellas que identifican el aparato dan entre 2.369 y 4.308 en Chile: dispersión
de 1,8.** Las tres restantes miden subconjuntos más estrechos —un icono concreto, un puerto
concreto, un texto concreto— y su número menor es coherente, no contradictorio.

### X-2.2 El reparto regional

<!-- cti:bars title="Anfitriones alcanzables, con la huella de mayor volumen" -->

| País | Anfitriones |
|---|---|
| Estados Unidos | 85.354 |
| México | 18.873 |
| Brasil | 17.183 |
| Colombia | 4.863 |
| **Chile** | **2.369** |
| Argentina | 2.191 |
| Perú | 1.335 |

Chile queda en la mitad de la tabla regional, por detrás de Colombia y por delante de
Argentina. Nada de esto se traduce en riesgo sin el párrafo siguiente.

### X-2.3 El cuarto dominio, que es imposible, y el negativo está medido

<!-- cti:table highlight="0" -->

| Consulta | Mundo | Chile | Lectura |
|---|---|---|---|
| Rama de versión 7.0 | **0** | 0 | **Campo vacío**, no ausencia |
| Rama de versión 7.2 | **0** | 0 | **Campo vacío** |
| Rama de versión 7.4 | **0** | 0 | **Campo vacío** |
| Rama de versión 7.6 | **0** | 0 | **Campo vacío** |
| Filtro por identificador de la vulnerabilidad | **0** | 0 | **Campo vacío** |
| Indicador genérico de «tiene vulnerabilidad» | 528 | 6 | **0,1 %** de la población |

<!-- cti:note type="warn" -->

> **Un cero mundial es la prueba de que el campo no existe, y eso es una medición, no una
> suposición.** Si la rama 7.0 diera cero en Chile y mil en el mundo, podríamos decir que
> Chile no tiene aparatos en esa rama. Dando **cero en el mundo**, lo que dice es que el
> buscador **no publica versión para este producto**. Lo mismo con el filtro por
> identificador de vulnerabilidad: cero global.
>
> **Por tanto el censo de exposición de esta cartera mide superficie de ataque y NUNCA estado
> de parche, y ésa es su cuarta frontera.** El cuadro completo del método queda así:
>
> | Clase de objeto | ¿Vale el censo? | Medido en |
> |---|---|---|
> | Servicio que se nombra en su propio anuncio (protocolo industrial) | **sí** | `CTI-2026-065` |
> | **Aparato de red con cadena de producto** | **sí, dispersión 1,8** | **este informe** |
> | Aplicación web cuya huella es texto en una página | **no** (27/3/0/1/0) | `CTI-2026-068` |
> | Vector sin producto (llamada telefónica) | **no aplica** | `CTI-2026-069` |
> | **Estado de versión o de parche, cualquier objeto** | **IMPOSIBLE** | **este informe** |

## X-3. Telemetría de espejos

<!-- cti:table highlight="RaaS Service Started" -->

| Estado medido | Habilitado | Título declarado |
|---|---|---|
| **responde** | sí | Verify human — NightSpire |
| no responde | sí | NightSpire |
| no responde | sí | **RaaS Service Started** |
| no responde | no | Database — NightSpire |
| no responde | no | NightSpire |
| no responde | no | Database — NightSpire |

**Seis espejos, uno en pie.** El título del tercero es la base de `KJ-6`: el propio actor
rotuló un servicio oculto como servicio para afiliados.

<!-- cti:note type="info" -->

> **Y la salvedad que esta cartera aprendió a su costa:** que cinco de seis espejos no
> respondan **no significa que el actor esté degradado**. La ausencia en una telemetría de
> tercero no es retirada. La prueba está en que el actor publicó una víctima nueva el
> **30-11-2026**, con cinco de sus seis espejos ya caídos: **sigue operando y publicando por
> el que queda.** Un informe que hubiera leído «uno de seis» como declive se habría
> equivocado por dos días.

## X-4. Qué buscar

<!-- cti:detalle -->

1. **¿Existe en el aparato perimetral alguna cuenta administrativa que nadie reconozca?** Es
   la pregunta de mayor rendimiento del informe, porque sobrevive al parche.
2. **¿Qué rama de versión corre el aparato?** El censo no lo puede decir por nadie (`KJ-2`);
   la organización sí.
3. **¿Hay un buscador de escritorio de indexado de ficheros instalado en servidores?** En una
   estación de usuario es común; en un servidor de ficheros es señal de la etapa 4.
4. **¿Hay subidas de volumen anómalo a almacenamiento en nube de consumo?** La ficha documenta
   1,5 TB en un caso.
5. **¿Hay un binario de sincronización o de copia segura con nombre cambiado?** Igual que en
   `CTI-2026-069`: es la anomalía con valor discriminante propio.
6. **¿Hay ficheros con extensión `.nspire`?** Es detección tardía —el cifrado ya ocurrió—
   pero es inequívoca.

---

## 14. Brechas y necesidades de información

### 14.1 Brechas (G-*)

| Id | Brecha | Efecto |
|---|---|---|
| **G-1** | **El estado de parche de los 2.369–4.308 aparatos chilenos es inalcanzable** con el instrumento de esta cartera, y el negativo está medido | `KJ-2`. Es la frontera del método, no una laguna de colección |
| **G-2** | **El vector de acceso inicial no está decidido.** Tres fuentes dan explotación de la vulnerabilidad, escritorio remoto expuesto y «desconocido» | `KJ-10`. §E-4 cubre las dos primeras porque no se puede elegir |
| **G-3** | **Ninguna de las dos víctimas chilenas está verificada** con la organización afectada ni con fuente independiente | `KJ-3`. Registramos la reclamación, no el hecho |
| **G-4** | **Cero infraestructura de operación conocida:** ni una dirección IP, ni un hash, ni un dominio de mando y control en ninguna fuente de grado suficiente | Ningún pivote técnico posible. El `Anexo A` sólo publica herramientas legítimas, un identificador de vulnerabilidad y espejos |
| **G-5** | **Toda la cadena de §T-1 y las 35 técnicas de §T-2 son grado `D4`**, de una ficha de agregador que no cita fuente primaria | Verificadas de vigencia, no corroboradas. No se ha observado ninguna intrusión |
| **G-6** | **Los 70 registros sin país y los 100 sin dominio** impiden cerrar el recuento y pueden esconder víctimas chilenas | `KJ-5`. El intervalo 261–361 no se estrecha |
| **G-7** | **El plazo de dos días y el detalle del cifrador** vienen de la misma ficha `D4` y no están corroborados por análisis independiente de muestra | §E-1. Afecta a la presión que se atribuye al modelo |
| **G-8** | **No se ha comprobado si alguno de los aparatos expuestos en Chile pertenece a las dos víctimas** reclamadas | Cerraría el círculo entre §X-2 y §O-4, y no se ha intentado |

### 14.2 Necesidades de información (I-*)

| Id | Necesidad | Por qué |
|---|---|---|
| **I-1** | **Pasar los TRES instrumentos sobre los 56 informes anteriores de la cartera.** Amplía por segunda vez la tarea de `CTI-2026-068`, que empezó con uno | `KJ-4`, §O-3. El tercero ya ha producido un hallazgo en este lote sin buscarlo |
| **I-2** | **Repetir el censo de exposición de ocho huellas sobre los demás productos de la cartera**, ahora que el dominio de validez está acotado | `KJ-1`. Hay informes previos con cifras de una sola huella que conviene reexpresar como rango |
| **I-3** | **Buscar otra fuente de estado de versión** —anuncio de servicio completo, banner de inicio de sesión, o telemetría propia— que cubra `G-1` | Es la brecha de mayor valor defensivo de este informe |
| **I-4** | **Intentar la verificación de las dos víctimas chilenas** por fuente independiente | `G-3`. Son energía y transporte: si se confirman, cambia el veredicto sectorial |
| **I-5** | **Localizar un análisis de muestra independiente del cifrador** que corrobore o refute el detalle de §E-1 | `G-7`. Todo lo técnico del actor descansa hoy en una ficha `D4` |
| **I-6** | **Pasar la familia `G7.6` a toda tabla ATT&CK copiada de cualquier fuente, no sólo de fuente secundaria** | `KJ-8`: 5,7 % de desviación en una ficha `D4` frente al 33 % de un aviso `A1`. El signo es contraintuitivo |
| **I-7** | **Vigilar la entrada de afiliados nuevos** como explicación de cambios de reparto geográfico sin cambio de utillaje | `KJ-6`. Es el mecanismo por el que Chile podría pasar de dos víctimas a más sin que nada técnico cambie |
| **I-8** | **Cruzar los aparatos expuestos chilenos con los dominios de las dos víctimas** | `G-8`. Es barato y cerraría el único hueco de este informe que se puede cerrar sin fuente nueva |

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:note type="warn" -->

> **ADVERTENCIA.** De las filas de herramienta de este anexo, **todas son software legítimo**
> y llevan tipo `artefacto` para que **no alcancen ninguna lista de bloqueo**, por la regla
> `R7` de la compuerta de esta cartera y por el mismo criterio que `CTI-2026-069` tomó del
> aviso oficial: *el uso de una herramienta legítima no se atribuye sin evidencia analítica*.
>
> **No hay ni una dirección IP ni un hash**, porque ninguna fuente de grado suficiente publica
> ninguno (`G-4`).

### A.1 Vulnerabilidad explotada

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `CVE-2024-55591` | `cve` | 2024-11-01 | 2026-12-02 | **Parcheo prioritario y auditoría de cuentas administrativas del aparato.** Omisión de autenticación en el sistema operativo del aparato de red perimetral; concede superadministrador sin credenciales. Puntuación **9,6**. Afecta a las ramas **7.0.0–7.0.16** del sistema y **7.0.0–7.0.19** y **7.2.0–7.2.12** del delegado. **El parche no deshace la cuenta administrativa creada** | Ficha oficial de la vulnerabilidad y **catálogo oficial de vulnerabilidades explotadas, incorporada el 14-01-2025**. Explotada como día cero desde noviembre de 2024 |

### A.2 Espejos del sitio de filtración

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `nspire7lugml7ybqyjaaxtsgrs4qn3fcon3lrjbih6wamttvdm5ke4qd[.]onion` | `domain` | 2025-03-12 | 2026-12-02 | **Vigilancia autorizada; bloqueo sin efecto práctico** por ser servicio oculto. **Único espejo que responde** el 02-12-2026 | Telemetría del catálogo público, medición propia del 02-12-2026 |
| `nspiremkiq44zcxjbgvab4mdedyh2pzj5kzbmvftcugq3mczx3dqogid[.]onion` | `domain` | 2025-03-12 | 2026-12-02 | Vigilancia. **No responde** en la medición | Ídem |
| `nspirep7orjq73k2x2fwh2mxgh74vm2now6cdbnnxjk2f5wn34bmdxad[.]onion` | `domain` | 2025-03-12 | 2026-12-02 | Vigilancia. **No responde.** Es el titulado «RaaS Service Started», base de `KJ-6` | Ídem |
| `a2lyiiaq4n74tlgz4fk3ft4akolapfrzk772dk24iq32cznjsmzpanqd[.]onion` | `domain` | 2025-03-12 | 2026-12-02 | Vigilancia. **No responde** | Ídem |
| `nspireyzmvapgiwgtuoznlafqvlyz7ey6himtgn5bdvdcowfyto3yryd[.]onion` | `domain` | 2025-03-12 | 2026-12-02 | Vigilancia. **No responde** | Ídem |
| `nspirebcv4sy3yydtaercuut34hwc4fsxqqv4b4ye4xmo6qp3vxhulqd[.]onion` | `domain` | 2025-03-12 | 2026-12-02 | Vigilancia. **No responde** | Ídem |

### A.3 Herramientas legítimas — NO BLOQUEABLES

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `Everything` (buscador de escritorio, `Everything.exe`) | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Inventariar; su presencia en un **servidor** es la señal, no su existencia | Ficha del agregador `D4` y análisis de proveedor `C3` |
| `7-Zip` (incluida la versión `7z2408-x64.exe`) | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Utilidad de archivo de uso universal | Ídem |
| `WinSCP` (versión `6.3.7` citada) | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Vigilar conexiones salientes **desde estaciones de usuario final** | Ídem |
| `Rclone` | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** La anomalía es el **nombre cambiado**, no el programa | Ídem |
| `MEGAcmd` / almacenamiento en nube de consumo | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR** por sí mismo. Vigilar volumen de subida | Ídem. Un caso de **1,5 TB** documentado en la ficha |
| `PsExec` | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Herramienta de administración legítima | Ídem |
| `Advanced IP Scanner` | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Uso legítimo frecuente en soporte | Ídem |
| `Mimikatz` | `artefacto` | 2025-03-12 | 2026-12-02 | Detección agresiva razonable, pero **es herramienta pública de auditoría**: no se atribuye por sí sola | Ídem |
| `AnyDesk` | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Mismo criterio que en `CTI-2026-069` | Análisis de proveedor `C3` |
| `Chrome Remote Desktop` | `artefacto` | 2025-03-12 | 2026-12-02 | **PROHIBIDO BLOQUEAR.** Instalado **como servicio** es la señal | Ídem |

### A.4 Señales de conducta

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| Extensión `.nspire` en ficheros cifrados | `pattern` | 2025-03-12 | 2026-12-02 | Respuesta a incidente. **Detección tardía pero inequívoca** | Ficha del agregador `D4` |
| Cuenta administrativa no reconocida en el aparato de red perimetral | `pattern` | 2024-11-01 | 2026-12-02 | **Investigación inmediata.** Sobrevive al parche | Ficha `D4`, y es la base del punto 3 de §E-4 |
| Binario de sincronización o de copia segura con nombre distinto del canónico | `pattern` | 2025-03-12 | 2026-12-02 | Investigación. Sin uso legítimo | Ficha `D4` |
| Buscador de indexado de ficheros instalado en servidor | `pattern` | 2025-03-12 | 2026-12-02 | Investigación | Ficha `D4` |
| Plazo de rescate de dos días en la nota | `pattern` | 2025-03-12 | 2026-12-02 | Identificación del actor en respuesta a incidente | Ficha `D4`, `G-7` |

### A.5 Lo que NO se publica

- **Los 261 dominios de víctima.** Son víctimas, no infraestructura.
- **Las direcciones de los 2.369–4.308 aparatos chilenos.** Son terceros expuestos, no
  indicadores de compromiso, y publicarlos sería construir una lista de objetivos.
- **Direcciones IP y hashes:** no existen en ninguna fuente de grado suficiente (`G-4`).

## Anexo B — El expediente en bruto

| Magnitud | Valor |
|---|---|
| Entradas en el histórico por grupo | 369 |
| Dominios distintos | 261 |
| Sin dominio | 100 |
| Sin país | 70 |
| Duplicación interna | 8 entradas (2,2 %) |
| Ventana | 2025-03-12 → 2026-11-30 |
| Alta de la marca en el catálogo | **2025-03-12 (coincide con la primera entrada)** |
| Latinoamérica | 30 (8,1 %) |
| Chile | **2** |
| Racimos de n≥10 | 4 |
| Espejos declarados / en pie | 6 / **1** |

## Anexo C — Latinoamérica, entrada por entrada agregada

| País | Entradas |
|---|---|
| Brasil | 8 |
| Colombia | 4 |
| México | 4 |
| Argentina | 2 |
| Paraguay | 2 |
| Perú | 2 |
| **Chile** | **2** |
| Venezuela | 2 |
| Uruguay | 1 |
| Panamá | 1 |
| Ecuador | 1 |
| Costa Rica | 1 |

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
(confirmada) a **6** (no evaluable). `D4` se reserva para agregadores automáticos y páginas de
proveedor sin fuente primaria.

## Anexo E — Reproducibilidad

| Qué | Cómo |
|---|---|
| Histórico del actor | Punto final de histórico por grupo del agregador. **No el fichero anual** |
| Los tres instrumentos | `CTI-2026-068` §X-1, `CTI-2026-069` §X-1 y §X-1 de este informe |
| Censo de exposición | Ocho huellas, contador de anfitriones, **control de país inexistente en cada una** |
| Prueba del campo de versión | Consulta por rama; **un cero mundial invalida la consulta** |
| Telemetría de espejos | Campo de ubicaciones del catálogo de grupos, con estado y título |
| Solape cruzado | Primera fecha por dominio y marca sobre censo completo más los cuatro históricos |
| Verificación ATT&CK | Utillaje propio contra v20.1, por revocación y por táctica canónica |

## Anexo F — El método de censo de exposición, cuadro completo

| Clase de objeto | ¿Vale? | Dispersión entre huellas | Medido en |
|---|---|---|---|
| Servicio que se nombra en su anuncio (protocolo industrial) | **sí** | baja | `CTI-2026-065` |
| **Aparato de red con cadena de producto** | **sí** | **1,8** | **`CTI-2026-070`** |
| Aplicación web con huella de texto en página | **no** | 27/3/0/1/0 | `CTI-2026-068` |
| Vector sin producto | **no aplica** | — | `CTI-2026-069` |
| **Versión o estado de parche** | **imposible** | cero mundial | **`CTI-2026-070`** |

**Requisito transversal:** el control de país inexistente debe dar cero, y una huella con cero
mundial se descarta. En este informe: ocho controles a cero, una huella descartada de ocho.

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
| **1.0** | **2026-12-02** | Primera emisión. Diez juicios. Tercer dominio de validez del censo de exposición, con ocho huellas y control en las ocho, y el cuarto dominio declarado imposible con negativo medido. Tercer instrumento de detección de relleno, con calibración sobre 217 racimos del censo. Primer expediente de la cartera que pasa los tres instrumentos sin activar ninguno, con comprobación independiente por coincidencia de alta y estreno de sitio. Dos víctimas chilenas en energía y transporte. Refutación por medición de una afirmación de proveedor sobre solape de catálogo |

## Anexo H — Relación con el resto de la cartera

| Informe | Relación |
|---|---|
| **`CTI-2026-065`** | **Cierra su método.** El censo de exposición tiene ahora tres dominios de validez medidos y un cuarto imposible (`Anexo F`) |
| **`CTI-2026-068`** | Su instrumento de tasa se aplica aquí y sale negativo. **Y su hallazgo sobre aplicaciones web se completa**: la regla no es «protocolo en el cable», es «el servicio se nombra» |
| **`CTI-2026-069`** | Su instrumento de fechas se aplica y sale negativo. **Y su brecha `G-1` queda cerrada** por el tercer instrumento de §X-1, que no usa la fecha de ataque |
| `CTI-2026-055` | Aporta la prueba de solape de §O-5 |
| `CTI-2026-014` | Comparte dos víctimas; **este actor publicó primero las dos** |
| `CTI-2026-057` | Comparte una víctima; **este actor publicó primero** |
| `CTI-2026-071`, `CTI-2026-072`, `CTI-2026-073` | Los otros tres del mismo lote. La escala de §O-3 sólo existe porque los cuatro se midieron el mismo día |

---

*Fin de `CTI-2026-070` v1.0. `TLP:CLEAR` · `PAP:WHITE`. Diez juicios. Primer expediente de la
cartera que pasa los tres instrumentos de fechado sin activar ninguno, y primer informe en
cuatro que termina con algo concreto que parchear. Entre dos mil trescientos sesenta y nueve y
cuatro mil trescientos ocho aparatos alcanzables en Chile — y la mitad incómoda del hallazgo,
que es que ninguna herramienta de esta cartera puede decir cuántos de ellos están al día.*
