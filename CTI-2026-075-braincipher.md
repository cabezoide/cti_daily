---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-075"
version: "1.2"
tipo: "Perfil de operación de extorsión"
foco_regional: "Chile CERO comprobado por tres vías · Latinoamérica 12 de 137 dominios (8,8 %), con México 4 y Argentina 3"
niveles: ["Estratégico", "Operacional", "Táctico"]
autor: "Célula CTI"
actor: "BrainCipher · Brain Cipher"
fecha: "2026-12-14"
caduca: "2027-02-12"
distribucion: "**Versión 1.2, del 2026-12-27.** Incorpora dos análisis de Group-IB de 2024: el que vincula a Brain Cipher con EstateRansomware, SenSayQ y RebornRansomware (`KJ-14`) y el que documenta una intrusión de EstateRansomware por una cuenta de VPN en desuso (`KJ-15`). Las técnicas y los indicadores de esa intrusión son de EstateRansomware y se presentan aparte. **Caducidad NO extendida.** — **EL HORARIO DE `KJ-1` SUPERA UNA PRUEBA FUERA DE MUESTRA, Y LA TERCERA VÍA DEL CERO CHILENO RESULTA SER MÁS DÉBIL DE LO QUE DECLARÓ, del 2026-12-16 (v1.1).** El actor publicó **22 reclamaciones el 15-12-2026**, dos días después de emitirse este informe y por tanto **fuera de la muestra con que se midió el patrón**: las 22 entraron entre las **18:21 y las 19:27 UTC** —sesenta y siete minutos—, que son las **dos horas de mayor densidad del catálogo**, y **ninguna de madrugada**. Sobre las 160 reclamaciones de hoy, la franja de 00:00 a 07:59 UTC sigue conteniendo **una sola entrada frente a 27,9 esperadas** por el ritmo de ingesta del propio recolector: **p ≈ 1,8 × 10⁻¹²**, y el incremento por sí solo da 0 de 22 frente a 3,83 esperadas (p = 0,015). **Y la corrección, que es sobre una afirmación propia:** la tercera vía con que `KJ-6` comprobó el cero chileno —buscar el país, su capital y el gentilicio en las descripciones— **no pudo examinar dos tercios del catálogo**, porque **104 de las 160 entradas (65,0 %) no tienen descripción utilizable**: 97 llevan el texto `[AI generated] N/A` y 7 están vacías. **El cero chileno se mantiene y se apoya en DOS vías, no en tres**; la vía del dominio queda intacta —159 de 160 entradas traen dominio y ninguno es chileno—. Se añaden **dos reclamaciones regionales del 15-12** —Brasil y México— **que ninguna de las otras dos vías corrobora**, y se desmiente la lectura fácil de **dos servicios ocultos nuevos en el catálogo**: los dos responden **no disponible y sin rótulo**, de modo que **no son puntos de publicación nuevos**. **Caducidad NO extendida.** — Elaborado el 14-12-2026 sobre el HISTÓRICO COMPLETO POR GRUPO —138 reclamaciones del 01-07-2024 al 09-12-2026—, no sobre la ventana semestral con la que se perfiló a este actor en noviembre. ADVERTENCIA DE LECTURA: el campo de fecha de ataque de este expediente NO es del adversario. En 127 de 133 entradas está escrito a menos de dos minutos del instante de ingesta del agregador, con mediana de dieciséis segundos, de modo que todo cálculo de retardo entre ataque y publicación para este actor mide el reloj del recolector. El defecto se midió sobre las 10.165 entradas del censo de 2026 y alcanza al 41,3 %, repartido de forma bimodal por marca. No se reproduce el nombre de ninguna víctima, ni el de ninguna persona física, ni los 136 dominios del catálogo: el Anexo F da el procedimiento para que cualquiera lo ejecute sobre su propio dominio. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-075
## BRAINCIPHER no ha publicado una sola víctima de madrugada en dos años y medio, y el horario que eso dibuja no es el del huso que su perfil le atribuye
### Tres reconstrucciones del sitio sobre la misma clave onion, una flota de sesenta y cinco almacenes de ficheros detrás de un único sitio de filtración, veintitrés reclamaciones en nueve días de diciembre mientras tres fichas comerciales lo dan por inactivo, y cero víctimas chilenas por tres vías

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-075` |
| Versión | **1.2 — 2026-12-27** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión |
| Actor | **`BrainCipher`**, también escrito **`Brain Cipher`**. Alta en el censo público el **01-07-2024** |
| Lo que lo distingue | **Publica en una ventana diaria de quince horas y deja nueve vacías.** En dos años y cinco meses, **una** de sus 138 reclamaciones entró entre las 00:00 y las 07:59 UTC, donde la proporción del censo predecía veinticuatro |
| Estado | **Activo y acelerando.** 94 de las 138 reclamaciones son de 2026, y **23 de los nueve primeros días de diciembre**, con 19 en una sola jornada |
| Infraestructura | **70 servicios ocultos registrados, de los que 65 son almacenes de ficheros, 4 portales de negociación y UNO es el sitio de filtración.** Las 138 reclamaciones apuntan a ese único sitio |
| Foco regional | **Chile: CERO**, comprobado por país, por dominio y por texto. **Latinoamérica: 12 de 137 dominios (8,8 %)**, con México 4 y Argentina 3. El centro es Norteamérica: 67 entradas entre Estados Unidos y Canadá |
| Caducidad | **2027-02-12 (60 días).** Lo que caduca antes es el ritmo de diciembre |
| Origen de los datos | **Siete mediciones propias del 14-12-2026**, enumeradas en §3.3 y reproducibles con el `Anexo E` |
| Relación con otros informes | **Sustituye como expediente de referencia a `CTI-2026-056`**, que midió a este actor sobre otra fuente y otra ventana, y cuyo juicio sobre el prefijo legible queda **refutado** aquí. La relación completa, en el `Anexo H` |
| Paquete legible por máquina | Las tablas `cti:ioc` del `Anexo A` alimentan `ioc_index.csv`. **Ninguna dirección entra en un agregado de bloqueo**: las cuatro que se publican son de una intrusión de abril de 2024 y sólo sirven para búsqueda retrospectiva |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **El actor concentra sus publicaciones en una ventana diaria de quince horas y no publica de madrugada.** De 138 reclamaciones repartidas en dos años y cinco meses, **una sola** entró en la franja de las 00:00 a las 07:59 UTC; la proporción de esa franja en el censo completo de 2026 predecía **24,1**. Valoramos **casi con certeza** *(≥99 %)* que el vacío nocturno no lo explica el ritmo de la fuente. **Confianza: alta.** *Base:* medición propia del 14-12-2026 sobre las 138 entradas del histórico por grupo, con control sobre las 10.551 del censo anual; prueba binomial de una cola, **p ≈ 9·10⁻¹¹**. *Consecuencia:* **la ventana de publicación acota el huso horario del operador, y el resultado no es compatible con una jornada diurna en el sudeste asiático**, que es el origen que su perfil comercial declara (`E-3`, `O-3`).

**KJ-2.** **La operación sigue viva y acelerando, en contra de lo que publican tres de las cinco fichas comerciales que la describen.** El actor acumula **94 de sus 138 reclamaciones en 2026** y **23 en los nueve primeros días de diciembre**, con **19 el día 8**. Una ficha lo da por inactivo desde principios de octubre, otra fija su primera aparición en enero de 2026 y una tercera cierra su recuento el 12 de octubre. Valoramos **casi con certeza** *(≥99 %)* que está activo. **Confianza: alta.** *Base:* histórico por grupo leído el 14-12-2026, con la reclamación más reciente fechada el 09-12-2026. *Consecuencia:* **despriorizar a este actor por una ficha de proveedor es despriorizarlo en su mes más activo** (`E-1`, `O-2`).

**KJ-3.** **Su infraestructura no es un enjambre de sitios de filtración: es un único sitio con una flota de almacenes detrás.** De los 70 servicios ocultos que el censo le atribuye, **65 están clasificados como almacenes de ficheros, 4 como portales de negociación y UNO como sitio de filtración**, y las **138 reclamaciones apuntan sin excepción a ese único sitio**. Valoramos **casi con certeza** *(≥99 %)* el reparto. **Confianza: alta.** *Base:* inventario de sitios del censo público y recuento propio de los puntos de reclamación de las 138 entradas. *Consecuencia:* **el adversario separa la publicación de la entrega**, de modo que retirar un almacén no borra la reclamación y retirar el sitio no borra los datos (`O-4`, `E-2`).

**KJ-4.** **El operador es el mismo desde julio de 2024, y lo prueba la clave del servicio oculto por encima de tres reconstrucciones del sitio.** El esquema de las direcciones de reclamación cambia por completo tres veces —un formato en 2024, otro distinto en 2025 y un tercero en 2026— mientras **las 138 entradas resuelven al mismo servicio oculto**. Valoramos **muy probable** *(80–95 %)* que haya continuidad de operador y no cesión de marca. **Confianza: moderada**, porque la posesión de la clave privada acredita control del servicio y no identidad de las personas. *Base:* extracción propia de los puntos de reclamación de las 138 entradas, agrupados por año. *Consecuencia:* **es una señal positiva de continuidad del tipo que esta cartera venía echando en falta**, y se obtiene sin tocar el catálogo de víctimas (`T-1`, `O-5`).

**KJ-5.** **El actor mantiene un portal de negociación cuya dirección lleva un prefijo escogido para leerse como el nombre de su marca.** Es uno de los cuatro portales, el prefijo ocupa sus cuatro primeros caracteres y el perfil del censo lo declara desde 2025. Valoramos **casi con certeza** *(≥99 %)* su existencia. **Confianza: alta.** *Base:* inventario de sitios leído el 14-12-2026, en el que ese portal figura con rótulo propio y estado no disponible. *Consecuencia:* **el actor invierte en que su marca se reconozca en la propia dirección**, lo que no hacía al empezar y encaja con el relanzamiento de 2025; queda con ello refutado el juicio contrario de `CTI-2026-056` (`T-2`, `Anexo G`).

**KJ-6.** **Chile no aparece en su catálogo, y esta vez la ausencia está medida y no supuesta.** Cero entradas con país Chile, **cero dominios bajo el dominio de primer nivel chileno** y cero menciones del país en descripciones y rótulos, sobre un catálogo en el que **137 de 138 entradas sí traen dominio**. Valoramos **muy probable** *(80–95 %)* que la ausencia sea real. **Confianza: alta**, frente a la confianza baja del expediente anterior, que midió sobre un campo de país poblado en el 8 % de las entradas. *Base:* tres cruces propios sobre el histórico completo. *Consecuencia:* **para una organización chilena este actor es prioridad baja por victimología**, lo que no cambia su exposición por los sectores que sí ataca (`O-6`).

**KJ-7.** **Su victimología es de servicios profesionales y sanidad en Norteamérica, no un reparto indiscriminado.** **38 de 138 entradas son servicios profesionales** —con bufetes de abogados en cabeza— y **18 sanidad**, y **67 de 138 están en Estados Unidos o Canadá**. Valoramos **probable** *(55–80 %)* que la concentración refleje selección y no sesgo de la fuente. **Confianza: moderada**, porque el sector lo asigna el agregador por enriquecimiento automático y **89 de 138 descripciones vienen vacías o con el valor nulo**. *Base:* recuento propio por sector y país sobre el histórico. *Consecuencia:* **el perfil de riesgo chileno pasa por el sector y no por el país**: un bufete o una clínica de la región comparte categoría con el 41 % de su catálogo (`O-6`, `E-4`).

**KJ-8.** **El actor publica dos magnitudes contables distintas, y por eso se le atribuyen a la vez 432 entradas y 138: la primera cifra cuenta los ficheros que expone y la segunda las víctimas que reclama.** La diferencia la produce su propia arquitectura de dos capas, la de `KJ-3`, y no un error de ninguna de las dos fuentes. Valoramos **muy probable** *(80–95 %)* esa reconciliación. **Confianza: moderada**, porque la fuente del recuento mayor no se ha podido releer hoy por falta de credencial y la reconciliación se apoya en la clasificación de sitios de la otra fuente. *Base:* comparación de los dos expedientes y del inventario de sitios. *Consecuencia:* **ninguna de las dos cifras es el número de víctimas del actor**, y la que se acerca por abajo es 136, el número de dominios distintos de su catálogo (`O-1`, `Anexo H`).

**KJ-9.** **La operación apenas deja artefactos públicos, y los pocos que hay son de 2024.** *(Modificado en v1.2.)* La consulta por término y el lote de siete días de la mayor fuente abierta —**15.979 indicadores**— devuelven **cero** valores atribuidos a este actor. Fuera de ella, Group-IB publicó un correo de contacto y el texto de su nota de rescate, y asoció sus notas a muestras detectadas como LockBit, **sin dar los hashes**. Valoramos **casi con certeza** *(≥99 %)* la ausencia en la fuente abierta. **Confianza: alta.** *Base:* consulta propia del 14-12-2026, con las cuatro coincidencias por subcadena examinadas y descartadas; Group-IB, leído el 27-12-2026. *Consecuencia:* **contra este actor no hay detección por indicador de red vigente**; lo aprovechable es la nota de rescate y el comportamiento de `KJ-15` (`G-1`, `T-1`).

**KJ-10.** **Lo que el censo publica como fecha de ataque de este actor es la hora en que el recolector escribió la entrada.** En **127 de 133 entradas con las dos fechas, la de ataque precede a la de descubrimiento en menos de dos minutos**, con mediana de **16,2 segundos** y ningún valor exactamente igual a cero. Valoramos **casi con certeza** *(≥99 %)* que ese campo no procede del adversario en este expediente. **Confianza: alta.** *Base:* medición propia sobre el histórico, con control sobre las 10.165 entradas del censo de 2026, donde el fenómeno alcanza al **41,3 %** y se reparte de forma bimodal por marca —catorce marcas al 100 % y ocho al 0 % entre las de veinte entradas o más—. *Consecuencia:* **cualquier retardo entre ataque y publicación calculado para este actor mide el reloj del agregador**, y el defecto alcanza a nueve expedientes más de esta cartera (`E-5`, `I-1`).

---

**KJ-11 (nuevo en v1.1).** **El horario de `KJ-1` ha pasado una prueba fuera de muestra: veintidós reclamaciones publicadas después de emitirse este informe cayeron todas en la hora punta y ninguna de madrugada.** El 15-12-2026, dos días después de la emisión, el actor publicó **22 reclamaciones en sesenta y siete minutos, entre las 18:21 y las 19:27 UTC**: diez en la hora de las 18 y doce en la de las 19, que son precisamente **las dos horas de mayor densidad de todo el catálogo** (32 y 37 entradas). Sobre las **160** reclamaciones de hoy, la franja de 00:00 a 07:59 UTC sigue conteniendo **una sola**, frente a las **27,9 esperadas** si el actor publicara al ritmo con que el recolector ingiere en general: **p ≈ 1,8 × 10⁻¹²**, frente al ≈9 × 10⁻¹¹ que la versión 1.0 calculó sobre 138. **Y el incremento vale por sí solo:** 0 nocturnas de 22 frente a 3,83 esperadas, **p = 0,015**, sin reutilizar ni una de las observaciones con que se formuló el patrón. Valoramos **casi con certeza** *(≥99 %)* que el vacío nocturno es del actor y no del recolector. **Confianza: alta**, y es la primera vez que este expediente puede decirlo sobre datos que no usó para construir la hipótesis. *Base:* §O-3.1, recuento propio sobre el histórico por grupo con el mismo control de ingesta de §O-3. *Consecuencia:* `I-4` pedía remedir la ventana dentro de sesenta días; **se ha podido remedir a los dos**, y el resultado es el mismo. La limitación de §O-3 se mantiene sin cambios: **el instante registrado es el del sondeo del recolector**, de modo que cada publicación ocurrió en la media hora anterior a su marca.

**KJ-12 (nuevo en v1.1).** **La tercera vía con que este informe comprobó el cero chileno no pudo examinar dos tercios del catálogo, porque dos tercios del catálogo no tienen descripción que examinar.** `KJ-6` declaró el cero «por país, por dominio y por texto». Medido el 16-12-2026 sobre las 160 entradas, el campo de descripción se reparte así: **97 (60,6 %) contienen literalmente `[AI generated] N/A`**, **7 (4,4 %) están vacías**, 44 (27,5 %) traen texto generado por máquina con contenido y **sólo 12 (7,5 %) traen texto que la fuente escribió**. **Sin texto utilizable: 104 de 160, el 65,0 %.** Valoramos **casi con certeza** *(≥99 %)* el recuento. **Confianza: alta.** *Base:* §O-6.1. *Consecuencia, y es una corrección de este informe sobre sí mismo:* **el cero chileno se sostiene sobre DOS vías y no sobre tres.** La vía que importa queda intacta y es la fuerte: **159 de las 160 entradas traen dominio y ninguno está bajo el dominio de primer nivel chileno**. La vía del país también. **La del texto no añade casi nada**, porque en dos de cada tres entradas no hay texto; y de las 56 que sí lo tienen, 44 las escribió un modelo de lenguaje. **La conclusión no cambia. El número de apoyos que la sostienen, sí.**

**KJ-13 (nuevo en v1.1).** **Las dos reclamaciones regionales de la tanda son exactamente la clase que este expediente había avisado que no se puede corroborar.** La tanda del 15-12 trae **una entrada con país Brasil y una con país México**, que elevan el recuento regional por campo de país de 12 a **14**. Pero ninguna de las dos la corrobora otra vía: **las dos llevan un dominio genérico y no un dominio de primer nivel nacional**, y **las dos tienen `[AI generated] N/A` por descripción**, de modo que el país descansa **sólo** en el campo que esta cartera midió que se equivoca en las dos direcciones. En el censo completo de 2026, **16 entradas de país prioritario no admiten ninguna comprobación cruzada —ni dominio nacional ni descripción— y seis de esas dieciséis son de esta marca**, que es la más representada de las doce implicadas. Valoramos **casi con certeza** *(≥99 %)* los recuentos, y **no emitimos juicio** sobre si las dos organizaciones son brasileña y mexicana: **no es comprobable con lo que hay**. **Confianza: alta** para la medición, **ninguna** para la nacionalidad de las dos. *Base:* §O-6.1. *Consecuencia:* el recuento latinoamericano de `KJ-6` **se mantiene en 12 dominios comprobados** y se anota por separado que hay **dos reclamaciones regionales más sin comprobar**. Sumarlas sería reproducir el error que §O-6 documenta.

**KJ-14 (nuevo en v1.2).** **Brain Cipher es probablemente una marca más de un operador que ya usó otros nombres: EstateRansomware, SenSayQ y RebornRansomware.** Group-IB lo sostiene por el parecido de las notas de rescate, por la misma tecnología en los sitios de SenSayQ y Brain Cipher y por correos compartidos entre las otras marcas. Sitúa a esas personas en activo **al menos desde abril de 2024**, y la primera nota de Brain Cipher, el 16-06-2024. Valoramos **probable** *(55–80 %)* el operador común. **Confianza: moderada**: es una sola fuente, de agosto de 2024, que habla de creencia, y ninguno de los correos compartidos es el de Brain Cipher. *Base:* §O-7. *Consecuencia:* **una nota de rescate firmada con otro de esos nombres puede ser del mismo grupo**. No contradice `KJ-4`, que mide la continuidad de la marca desde julio de 2024.

**KJ-15 (nuevo en v1.2).** **La única intrusión documentada de este entorno entró por una cuenta de VPN en desuso y pasó por el servidor de copias de seguridad antes de cifrar.** Ocurrió en abril de 2024 y Group-IB la atribuye a **EstateRansomware, no a Brain Cipher**. El intruso probó contraseñas contra una pasarela FortiGate, entró con una cuenta inactiva, saltó por escritorio remoto, dejó una puerta trasera y atacó un Veeam sin actualizar. Valoramos **muy probable** *(80–95 %)* esa secuencia y **no emitimos juicio** sobre si Brain Cipher la repite hoy. **Confianza: alta** en el caso, **baja** en su traslado al actor. *Base:* §O-7.1. *Consecuencia:* **cerrar cuentas de VPN en desuso, exigir segundo factor y actualizar Veeam cubre la única vía conocida**, y vale contra cualquier otro grupo.


## 2. Resumen ejecutivo

**BrainCipher es una operación de extorsión por publicación de datos que lleva activa desde julio de 2024 y que en diciembre de 2026 está en su momento de mayor actividad.** Reclama 138 víctimas en el censo público, de las que 94 corresponden a 2026 y 23 a los nueve primeros días de diciembre. Su catálogo se concentra en servicios profesionales y sanidad de Estados Unidos y Canadá, y **no incluye ninguna organización chilena**.

**Su rasgo más característico es un horario.** El actor publica entre las nueve de la mañana y las once de la noche UTC, con máximo entre las seis y las siete de la tarde, y **deja vacía toda la madrugada**: una sola de sus 138 reclamaciones entró entre medianoche y las ocho de la mañana UTC, cuando la proporción de esa franja en el conjunto del censo predecía veinticuatro. El vacío no lo explica el ritmo del recolector, porque el recolector sí ingiere de madrugada para otras marcas. Un horario de oficina tan marcado **acota el huso del operador y no encaja con el origen que le atribuye su propio perfil comercial**, que lo sitúa en el sudeste asiático.

**Su infraestructura está organizada en dos capas, y eso explica una confusión de recuento que arrastraba esta cartera.** El censo le atribuye setenta servicios ocultos, pero sólo uno es el sitio de filtración: los otros son sesenta y cinco almacenes de ficheros y cuatro portales de negociación. Las ciento treinta y ocho reclamaciones apuntan todas al mismo sitio. Cuando una fuente cuenta lo que hay publicado en los almacenes obtiene cientos de entradas, porque cuenta ficheros; cuando otra cuenta reclamaciones obtiene ciento treinta y ocho. **Ninguna de las dos cifras es el número de víctimas, y la más cercana es ciento treinta y seis, los dominios distintos.**

**El operador es el mismo desde el principio.** El formato de las direcciones con que publica cada reclamación cambia por completo tres veces —2024, 2025 y 2026 tienen esquemas distintos e incompatibles—, y sin embargo las ciento treinta y ocho resuelven al mismo servicio oculto. Reconstruir el sitio conservando la dirección exige conservar su clave privada, de modo que **las tres reconstrucciones acreditan control continuado**. Es la clase de señal positiva de continuidad que no depende del catálogo de víctimas.

**Para una organización chilena, la conclusión es doble y conviene no quedarse en la primera mitad.** Por victimología, el actor es prioridad baja: Chile no aparece en su catálogo por ninguna de las tres vías con que se ha comprobado, y Latinoamérica apenas suma doce de ciento treinta y siete dominios. Por sector, en cambio, **el 41 % de su catálogo son servicios profesionales y sanidad**, dos categorías en las que la región tiene organizaciones del mismo tamaño y perfil que las que sí ataca. La exposición no viene del país.

**Detrás de la marca hay probablemente un operador con más nombres.** Group-IB vincula a Brain Cipher con EstateRansomware, SenSayQ y RebornRansomware, y documentó cómo entró el primero en una organización en abril de 2024: por una cuenta de VPN que nadie usaba, y después por un servidor de copias de seguridad sin actualizar. No está demostrado que Brain Cipher actúe igual, pero **es la única pista publicada sobre su forma de entrar**.

**Lo que no se puede ofrecer es detección por indicadores vigentes.** La mayor fuente abierta de indicadores no tiene un solo valor atribuido a este actor —cero sobre un lote de 15.979—, no hay hashes publicados del actor, los de EstateRansomware son de 2024 y el único elemento accionable que su perfil comercial declara es una vulnerabilidad del controlador de registro común de Windows con parche desde abril de 2023, que se traslada como hipótesis de verificación y no como explotación observada. **La defensa pasa, por tanto, por el comportamiento y no por listas.**

**Una advertencia de lectura, porque afecta a cualquiera que vuelva a los datos de origen.** El campo que el censo publica como fecha de ataque de este actor no es del adversario: en ciento veintisiete de ciento treinta y tres entradas está escrito a menos de dos minutos del instante de ingesta, con mediana de dieciséis segundos. Medido sobre las 10.165 entradas de 2026, el fenómeno alcanza al 41,3 % y se reparte de forma bimodal por marca. **Quien calcule con ese campo el tiempo que el actor tardó en publicar a una víctima estará midiendo el reloj del recolector.**

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

1. **¿Está activo este actor y con qué ritmo?** Sí, y en aceleración: `KJ-2`, `O-2`.
2. **¿Afecta a Chile y a Latinoamérica?** Chile no, por tres vías; Latinoamérica el 8,8 %: `KJ-6`, `O-6`.
3. **¿Qué se puede saber de su operador sin muestra ni atribución?** Su horario y la continuidad de su clave: `KJ-1`, `KJ-4`, `O-3`, `T-1`.
4. **¿Cuántas víctimas tiene realmente?** Entre 136 y 138 reclamaciones; ninguna de las cifras mayores que circulan es un recuento de víctimas: `KJ-8`, `O-1`.
5. **¿Hay algo que detectar o bloquear?** No en red: `KJ-9`, `T-1`, `Anexo A`.

### 3.2 Qué NO responde

- **No dice cómo entra hoy.** Que cifra lo documentó Group-IB en 2024, pero sin publicar hashes del actor, y la única intrusión descrita es de otra marca del mismo entorno (`G-1`, `G-2`).
- **No atribuye nacionalidad.** La ventana horaria **acota** el huso y no lo determina, y un huso no es un país: ver `O-3`, donde se da el rango y se dice lo que excluye y lo que no.
- **No confirma ni una sola víctima.** Las 138 son reclamaciones del adversario; **ninguna lleva rescate ni volumen de datos declarado**, y sólo cinco tienen referencia de prensa (`G-3`).
- **No reverifica el recuento de 432 entradas** del expediente anterior: la fuente que lo produjo exige una credencial que hoy no está en el entorno (`G-5`).
- **No evalúa a `CipherForce`**, una marca con nombre parecido dada de alta en febrero de 2026. Se consultó y **no se encontró ninguna base para relacionarlas**; no se afirma ni relación ni ausencia de relación.

### 3.3 Fuentes y grados

<!-- cti:table highlight="Grado" -->

| # | Fuente | Qué aporta | Grado |
|---|---|---|---|
| F-1 | Censo público de extorsión · histórico por grupo | Las **138 reclamaciones** con sus dos fechas, dominio, país, sector y punto de publicación | **B2** |
| F-2 | Censo público de extorsión · inventario de sitios | Los **70 servicios ocultos** con tipo, rótulo y estado | **B2** |
| F-3 | Censo público de extorsión · fichero anual de 2026 | **10.551 entradas** usadas como control para el horario y para el campo de fecha | **B2** |
| F-4 | Perfil del actor publicado por la misma fuente | Derivación del constructor filtrado, variante para Linux, horquilla de rescate, moneda y **el portal con prefijo legible** | **D4** — prosa sin referencias; el portal **sí** se corrobora contra `F-2` |
| F-5 | Mayor repositorio abierto de indicadores | **Cero** valores atribuidos al actor en consulta por término y en lote de 15.979 | **B2** |
| F-6 | Catálogo MITRE ATT&CK v20.1, en caché local | Verificación de las cinco técnicas que `F-4` declara | **A1** |
| F-7 | Cinco fichas comerciales de actor localizadas por búsqueda | El estado de la literatura pública, y su contradicción | **D4** — tres de las cinco declaran su prosa generada automáticamente |
| F-8 | **Group-IB**, [«Deciphering the Brain Cipher Ransomware»](https://www.group-ib.com/blog/brain-cipher-ransomware/), 14-08-2024 | Primera nota, correo, familia de cifrado y vínculo con otras tres marcas | **B2** — primaria, leída en original; el vínculo es una valoración suya |
| F-9 | **Group-IB**, [«Patch or Peril: A Veeam vulnerability incident»](https://www.group-ib.com/blog/estate-ransomware/), 10-07-2024 | Respuesta a incidentes sobre una intrusión de EstateRansomware | **B2** — primaria. **No trata de Brain Cipher** |

**Lo que no se ha podido usar:** el rastreador con el que se construyó `CTI-2026-056` requiere una clave de licencia que no está en el entorno de hoy, y respondió con `A license key is required.` Eso impide reverificar las 432 entradas (`G-5`).

### 3.4 Las siete mediciones propias de este expediente

1. **Histórico completo por grupo** —138 entradas— frente a la ventana semestral del expediente anterior.
2. **Reparto horario y por minuto** de las 138, con **control sobre las 10.551 del censo anual** y prueba binomial.
3. **Diferencia en segundos** entre las dos fechas de cada entrada, con control sobre **10.165** y desglose por marca.
4. **Clasificación de los 70 servicios ocultos** por tipo, estado y rótulo, y recuento de los puntos de reclamación de las 138.
5. **Esquema de las direcciones de reclamación por año**, que es lo que revela las tres reconstrucciones.
6. **Cruce chileno por tres vías** —país, dominio de primer nivel y texto— y recuento latinoamericano por dominio distinto.
7. **Consulta de indicadores** por término y por lote, con examen individual de las coincidencias por subcadena.

### 3.5 Veredicto

<!-- cti:table highlight="Veredicto" -->

| Lo que se afirmaba de este actor | Quién | Veredicto |
|---|---|---|
| «Inactivo desde principios de octubre de 2026» | Ficha comercial de actor | **REFUTADO.** 23 reclamaciones en los nueve primeros días de diciembre |
| «Primera aparición en enero de 2026» | Ficha comercial de actor | **REFUTADO.** 26 reclamaciones en 2024, la primera el 01-07-2024 |
| «94 incidentes, el último el 12-10-2026» | Ficha comercial de actor | **DESFASADO.** El recuento es verosímil para su fecha de corte; hay 29 reclamaciones posteriores |
| «Ninguna de sus direcciones lleva prefijo legible» | **`CTI-2026-056` `KJ-4`, de esta cartera** | **REFUTADO.** Uno de los cuatro portales lo lleva (`KJ-5`) |
| «54 sitios registrados, 6 activos» | **`CTI-2026-056` `KJ-4`, de esta cartera** | **SUPERADO.** Hoy son 70 y 10, y la cifra sin el reparto por tipo induce a error (`KJ-3`) |
| «Sin relevancia regional medible, con la ausencia mal medida en origen» | **`CTI-2026-056` `KJ-5`, de esta cartera** | **CONFIRMADO Y REFORZADO.** La ausencia chilena se sostiene ahora sobre 137 dominios y no sobre un campo poblado al 8 % (`KJ-6`) |
| «429 de 432 entradas son nombres de fichero» | **`CTI-2026-056` `KJ-1`, de esta cartera** | **NO REVERIFICADO, Y EXPLICADO.** La fuente no es accesible hoy (`G-5`), pero el reparto de sitios de `KJ-3` da la causa estructural |
| «Deriva del constructor filtrado de LockBit Black» | Perfil de proveedor sin referencias | **PARCIALMENTE CORROBORADO.** Group-IB asocia la mayoría de sus notas a muestras detectadas como LockBit, y su descifrador de Linux a Babuk. No menciona el constructor filtrado |
| «Explota la vulnerabilidad del controlador CLFS de Windows» | Perfil de proveedor sin referencias | **NO CORROBORADO.** Se traslada como hipótesis de verificación de parche (`T-2`) |
| «Rescates de 150.000 a 1.000.000 de dólares en Monero» | Perfil de proveedor sin referencias | **NO CORROBORADO, y contradicho por el catálogo:** **0 de 138 entradas declaran rescate**. Group-IB recoge además una exigencia de **8 millones** en 2024, muy por encima de esa horquilla |
| «El origen operativo está en el sudeste asiático» | Perfil de proveedor sin referencias | **EN TENSIÓN CON LA MEDICIÓN.** La ventana horaria no es compatible con una jornada diurna en ese huso (`O-3`). Group-IB sitúa allí a varias de sus primeras víctimas —Indonesia, Filipinas, Tailandia— y **no atribuye origen** |

---

# NIVEL ESTRATÉGICO

## E-1. Un actor al que la literatura pública describe mal en las dos direcciones

La pregunta que abre este expediente no es si BrainCipher existe —lleva dos años y medio publicando— sino **por qué cinco fuentes comerciales que lo describen no coinciden en nada medible**. Una lo da por inactivo desde octubre; otra fija su primera aparición en enero de 2026; una tercera cierra su recuento el 12 de octubre con 94 incidentes; una cuarta lo sitúa con 82 víctimas en doce meses y pico de 17 en noviembre; la quinta fecha su primera observación el 1 de julio de 2024.

Las cinco se equivocan de forma distinta y **las dos primeras se equivocan en direcciones opuestas**: una lo apaga cinco meses antes de tiempo, la otra le borra año y medio de historia. La reclamación más reciente del catálogo es del **9 de diciembre de 2026** y la más antigua del **1 de julio de 2024**.

Esto importa estratégicamente por una razón concreta: **las fichas de actor son el instrumento con el que se despriorizan adversarios**, y tres de las cinco declaran en su propia página que su prosa la genera una tubería automática. Un responsable que consulte la primera ficha en diciembre concluirá que el actor cesó; estará mirando a un adversario que acaba de publicar diecinueve víctimas en una jornada.

La lección operativa es la misma que esta cartera ya había enunciado para los mapas comerciales de actores: **comprobar la última fecha de reclamación antes de usar una ficha para priorizar**. Cuesta una consulta.

## E-2. Qué tipo de operación es, y por qué la distinción cambia la respuesta

BrainCipher se presenta como extorsión por cifrado —su perfil declara variantes para Windows y Linux— pero **lo que se puede observar es una operación de publicación de datos**. La distinción no es académica: decide quién responde y con qué.

El dato que la sostiene es el de `KJ-3`. La infraestructura que el censo le atribuye no son setenta sitios de filtración sino **un sitio de filtración, cuatro portales de negociación y sesenta y cinco almacenes de ficheros**. Una operación que mantiene sesenta y cinco puntos de entrega y uno solo de publicación ha invertido su infraestructura **en que los datos se puedan descargar**, no en que la reclamación se pueda leer en muchos sitios.

Las consecuencias para una organización afectada son tres:

- **Retirar el sitio de filtración no retira los datos.** Los ficheros no están ahí.
- **Retirar un almacén no retira la reclamación**, ni los demás almacenes.
- **La negociación tiene su propio canal**, con cuatro portales, uno de ellos rotulado con la marca.

Y hay una consecuencia de medición, que es la que explica el desacuerdo entre los dos expedientes de esta cartera: **quien cuente el contenido de los almacenes contará ficheros**, y obtendrá cientos. Es exactamente lo que ocurrió en noviembre con la cifra de 432.

## E-3. El horario como dato estratégico, y hasta dónde llega

El hallazgo de `KJ-1` merece que se diga con precisión lo que permite y lo que no.

**Lo que permite.** Que el adversario tiene un ritmo de trabajo humano y regular. Con 138 observaciones repartidas en dos años y cinco meses, **una sola** cae en la franja de ocho horas que va de medianoche a las ocho de la mañana UTC. La misma franja recoge el 17,5 % de las 10.551 entradas del censo anual, de modo que el valor esperado era 24,1. No es una fluctuación: la probabilidad de observar uno o menos, si el actor siguiera el ritmo del censo, es de nueve diezmilmillonésimas.

**Lo que acota.** Un operador que trabaja de las nueve de la mañana a las once de la noche UTC y descansa de medianoche a las ocho está, casi con seguridad, en un huso en el que ese tramo es noche cerrada. Eso es compatible con Europa, África occidental y la franja atlántica americana, y **es difícil de conciliar con una jornada diurna en UTC+7**, donde las nueve de la mañana UTC son las cuatro de la tarde y la medianoche UTC son las siete de la mañana —es decir, el actor estaría empezando a trabajar a media tarde y parando justo cuando allí amanece—.

**Lo que no permite.** Decir de qué país es. Un huso no es una nacionalidad, un operador puede trabajar de noche deliberadamente, y una operación con afiliados puede repartir la publicación entre personas en husos distintos. **No se afirma origen.** Lo que se afirma es que el origen que la literatura comercial declara **no está respaldado por el único rastro de comportamiento que este expediente puede medir**, y que quien quiera sostenerlo tendrá que hacerlo con otra evidencia.

Hay además un detalle que conviene registrar sin interpretarlo de más: **el actor no publica entre las once y las dos de la tarde UTC** —cero entradas en tres horas consecutivas, con 24,8 esperadas—, lo que parte su jornada en dos bloques. Es compatible con una pausa de mediodía en un huso europeo y también con dos turnos; **no se elige entre las dos lecturas**.

## E-4. Qué significa para Chile, y por qué la respuesta tiene dos mitades

**La primera mitad es tranquilizadora y está medida.** Chile no aparece en el catálogo de este actor por ninguna de las tres vías con que se ha comprobado: ni una entrada con país Chile, ni un dominio bajo el dominio de primer nivel chileno, ni una mención del país en descripciones o rótulos. Y la comprobación es sólida precisamente porque **137 de 138 entradas traen dominio**: el cruce no depende del campo de país, que esta cartera ya ha documentado que miente en las dos direcciones.

**La segunda mitad es la que conviene no saltarse.** El 41 % del catálogo son **servicios profesionales y sanidad**, y dentro de servicios profesionales el patrón dominante son bufetes de abogados. Son dos categorías en las que la región tiene organizaciones del mismo tamaño, el mismo perfil tecnológico y la misma dependencia de terceros que las norteamericanas que sí están en el catálogo. **La ausencia de víctimas chilenas describe dónde ha atacado, no dónde puede atacar.**

La recomendación práctica que sale de ahí es de priorización y no de alarma: **un bufete o una organización sanitaria chilena no debe tratar este expediente como ajeno**, aunque su país no figure, y el resto de las organizaciones pueden situarlo con honestidad en prioridad baja.

## E-5. El coste de creerse una fecha

**Los campos de fecha de los censos públicos describen al observador con más frecuencia de la que se supone**, y este actor añade un caso más a esa serie.

Aquí el afectado es el campo que se publica como *fecha de ataque*, que es el que un analista usa para preguntarse cuánto tardó el adversario en publicar a una víctima tras comprometerla. Para este actor, **ese campo está escrito dieciséis segundos antes de la ingesta** en el 95 % de los casos. No hay retardo que medir: hay un reloj copiado.

Lo que convierte el caso en estratégico y no anecdótico es el control: medido sobre las 10.165 entradas de 2026 con las dos fechas, **el fenómeno alcanza al 41,3 %**, y se reparte de forma **bimodal** —hay marcas al 100 % y marcas al 0 %—, lo que indica que depende de si el sitio del actor publica fecha propia y no de un fallo general. **Nueve expedientes más de esta cartera tienen su actor en la clase afectada**, y la tarea de revisarlos queda abierta como `I-1`.

La regla que de aquí sale, y que se enuncia para reutilizarla: **antes de calcular un retardo con dos fechas de la misma fuente, hay que comprobar que no sean la misma fecha escrita dos veces.** La comprobación es restar y mirar la mediana en segundos, no en días: en días, el 97 % de este expediente aparece como «mismo día», que es un resultado verosímil y falso.

---

# NIVEL OPERACIONAL

## O-1. El expediente en cifras

<!-- cti:stats -->

| Cifra | Valor | Qué es exactamente |
|---|---|---|
| Reclamaciones | **138** | Entradas del histórico por grupo, 01-07-2024 → 09-12-2026 |
| Con dominio | **137** | Una entrada sin dominio en el campo de dominio |
| Dominios distintos | **136** | **Es la cota inferior del número de víctimas** |
| Duplicado interno | **1** | Un dominio mexicano reclamado dos veces, con dos puntos de publicación distintos |
| Reclamaciones de 2026 | **94** | El 68 % del total |
| Reclamaciones de diciembre | **23** | En nueve días, 19 de ellas el día 8 |
| Servicios ocultos registrados | **70** | 65 almacenes, 4 portales, **1 sitio de filtración** |
| Servicios que responden | **10** | El sitio de filtración y nueve almacenes |
| Entradas con rescate declarado | **0** | De 138 |
| Entradas con volumen de datos | **0** | De 138 |
| Entradas con captura de pantalla | **133** | El nivel de prueba más engañoso de la escala |
| Entradas con referencia de prensa | **5** | El 3,6 % |
| Descripciones vacías o nulas | **89** | El 64 % del catálogo |
| Indicadores de red públicos | **0** | Sobre un lote de 15.979 |

**La cifra que debe citarse es 136 dominios distintos**, y debe citarse como cota inferior. No es 432, que cuenta ficheros; no es 94, que es el recuento de una ficha con fecha de corte en octubre; y no es exactamente 138, porque hay un duplicado y una entrada sin dominio.

## O-2. La cronología, y el mes que la literatura se perdió

<!-- cti:chart title="Reclamaciones por mes de publicación" cap="2026 concentra 94 de las 138 reclamaciones del histórico. Diciembre está medido a nueve días." -->

| Mes | Reclamaciones |
|---|---|
| 2026-05 | 12 |
| 2026-06 | 7 |
| 2026-07 | 6 |
| 2026-08 | 8 |
| 2026-09 | 12 |
| 2026-10 | 9 |
| 2026-11 | 17 |
| 2026-12 | 23 |

El reparto por año es **26 en 2024, 18 en 2025 y 94 en 2026**. La operación no es nueva y no ha decaído: su año mayor es el último y su mes mayor es el que está en curso. **Diciembre lleva veintitrés reclamaciones en nueve días**, por encima del total de noviembre, que ya era el mes récord.

**El 8 de diciembre concentra diecinueve**, repartidas en tandas a lo largo de seis horas —tres hacia las tres de la tarde, tres hacia las cuatro, una a las cinco, ocho entre las seis y las siete, dos a las ocho—. Es una publicación masiva y no un goteo, y su firma temporal es la de un operador vaciando una cola, no la de diecinueve intrusiones simultáneas.

**Qué no se puede concluir de esa jornada.** Que hubiese diecinueve compromisos nuevos. El campo de fecha de ataque no sirve para fecharlos (`KJ-10`), las descripciones vienen vacías en el 64 % del catálogo y ninguna entrada declara volumen. **Lo que se sabe es cuándo se publicaron, no cuándo ocurrieron.**

## O-3. La ventana de publicación, medida contra su propio control

Es el hallazgo central y conviene exponer la medición entera, porque el control es lo que la hace valer.

<!-- cti:bars title="Reclamaciones por hora UTC: observadas frente a las esperadas según el censo completo" -->

| Hora UTC | Observadas | Esperadas | Razón |
|---|---|---|---|
| 00–07 | **1** | **24,1** | **×0,04** |
| 09 | 12 | 7,8 | ×1,54 |
| 10 | 10 | 6,6 | ×1,51 |
| 11–13 | **0** | **24,8** | **×0,00** |
| 14 | 5 | 8,6 | ×0,58 |
| 15 | 19 | 9,0 | ×2,12 |
| 16 | 10 | 7,5 | ×1,34 |
| 17 | 6 | 7,5 | ×0,80 |
| 18 | 22 | 9,2 | **×2,38** |
| 19 | 25 | 8,4 | **×2,97** |
| 20 | 11 | 6,4 | ×1,73 |
| 21 | 9 | 5,5 | ×1,64 |
| 22 | 6 | 4,8 | ×1,24 |
| 23 | 1 | 2,8 | ×0,36 |

**Cómo se calcula la columna de esperadas.** Se toma la proporción de cada hora en las 10.551 entradas del censo anual completo —que es el ritmo con que el recolector ingiere en general— y se multiplica por 138. Esa columna responde a la objeción decisiva: *¿y si el vacío nocturno fuese del recolector y no del actor?* El censo tiene **1.846 entradas** en la franja de medianoche a las ocho, de modo que el recolector sí ingiere de madrugada. El vacío es del actor.

**Por qué la franja de ocho horas y no otra.** Se eligió antes de mirar el resultado por ser la que el censo general marca como valle, y se mantiene porque el resultado no depende de la elección: la ampliación a nueve horas o su reducción a seis dan el mismo cero observado.

**La limitación que hay que declarar.** El instante registrado es el del sondeo del recolector, no el de la publicación. El sondeo es semihorario —**102 de 138 entradas caen en los minutos 20 a 24 o 50 a 57**, frente al 36,1 % del censo—, así que cada publicación ocurrió en la media hora anterior a su sello. Eso desplaza las horas hasta treinta minutos pero **no mueve una franja de ocho**. Lo que no se puede descartar por completo es que el recolector atienda a este sitio concreto con menos frecuencia de madrugada; en contra de esa hipótesis juega que las 138 entradas abarcan 892 días y que, si hubiera sondeo nocturno nulo, tampoco existiría la única entrada nocturna observada.

**El contenido de la franja activa.** El máximo está en las siete de la tarde UTC, con casi el triple de lo esperado, y el segundo en las seis. La jornada arranca a las nueve, se interrumpe tres horas y se reanuda a las dos o las tres de la tarde.

### O-3.1 La prueba fuera de muestra del 16-12-2026 *(añadida en la versión 1.1)*

`I-4` pedía remedir la ventana horaria dentro de sesenta días. El actor la hizo remedible a los dos: **22 reclamaciones el 15-12-2026**, todas posteriores a la emisión de este informe y por tanto ajenas a la muestra con que se formuló `KJ-1`.

| Medida | Versión 1.0 (14-12) | Versión 1.1 (16-12) |
|---|---|---|
| Reclamaciones en el histórico | 138 | **160** |
| En la franja 00:00–07:59 UTC | **1** | **1** |
| Esperadas en esa franja por el ritmo del recolector | 23,9 | **27,9** |
| Probabilidad binomial de ese resultado o menos | ≈9 × 10⁻¹¹ | **≈1,8 × 10⁻¹²** |

**La tanda, por sí sola.** Las 22 entraron entre las **18:21:01 y las 19:27:43 UTC** —sesenta y siete minutos—, repartidas en **diez en la hora de las 18 y doce en la de las 19**, que son las dos horas de mayor densidad del catálogo completo (32 y 37). Nocturnas: **0 de 22 frente a 3,83 esperadas**, **p = 0,015**. Es poco material para sostener un juicio por sí mismo, y no hace falta que lo sostenga: **lo que hace es no refutarlo, usando datos que la hipótesis no vio.**

> **La limitación de §O-3 no se toca.** El instante registrado sigue siendo el del sondeo del recolector y no el de la publicación, de modo que cada una de las 22 ocurrió **en la media hora anterior** a su marca. Lo que la prueba fuera de muestra elimina no es esa imprecisión, sino la sospecha de que el patrón fuese un artefacto de la muestra con que se descubrió.

### O-3.2 Los dos servicios ocultos que el parte da por nuevos, y por qué no lo son *(añadida en la versión 1.1)*

El parte de vigilancia del 16-12-2026 los lista como **«sitios de filtración nuevos»**. Leídos con el control que §O-4 dejó escrito —**el rótulo se lee junto al estado**—, no lo son:

| Servicio oculto | ¿Responde? | Rótulo |
|---|---|---|
| `braincgksuixxkpkme7zlpkh7u47oryxx574d74ws4eal4t2mxyahbqd[.]onion` | **No** | *(ninguno)* |
| `jemoyyiqder6u5h7qq2zo7e7fqbsujendbigb2jzmqdt7g5v2223qpyd[.]onion` | **No** | *(ninguno)* |

El censo de servicios ocultos del actor pasa de **70 a 72**, de los que **10 responden** y **uno solo lleva el rótulo del sitio de filtración**, el mismo `vkvsgl7…` de `A.1`. **Dos filas nuevas en un catálogo no son dos puntos de publicación nuevos**, y la palabra «nuevos» del parte describe la fecha de alta de la fila, no la aparición de un servicio. El primero de los dos **sí tiene el prefijo legible** que `KJ-5` documenta, lo que lo convierte en **marcador de vigilancia** —si algún día responde, `I-7` queda cumplido— y no en indicador.

## O-4. La arquitectura en dos capas

<!-- cti:table highlight="Tipo" -->

| Tipo de servicio | Cuántos | Responden | Con rótulo propio |
|---|---|---|---|
| Almacén de ficheros | **65** | 9 | 3 |
| Portal de negociación | **4** | 0 | 4 |
| Sitio de filtración | **1** | **1** | 1 |

**El único sitio de filtración responde**, y el rótulo que devuelve es el nombre de la marca seguido de la palabra que designa la filtración de datos. Las 138 reclamaciones apuntan a él sin excepción.

**Los cuatro portales de negociación no responden ninguno**, y los cuatro llevan rótulo propio: tres con la marca escrita junta y uno con la marca separada en dos palabras. **Uno de los cuatro lleva prefijo legible**, que es el juicio `KJ-5`.

**De los 65 almacenes, nueve responden.** Dos llevan por rótulo la palabra que designa el almacenamiento, precedida de la marca.

**Y hay una incoherencia de estado que conviene registrar como marcador de vigilancia y no como hallazgo:** uno de los almacenes tiene por rótulo guardado la expresión con que un servidor contesta que no encuentra el recurso. No es el nombre de un sitio: es la página de error que el rastreador capturó y guardó en el campo del título. **El rótulo de un espejo hay que leerlo junto con su estado**, porque un sitio marcado como disponible puede estar devolviendo un aviso de incautación; **aquí ocurre el caso simétrico**, un rótulo que describe un error y no un sitio. Dos servicios más figuran como disponibles estando marcados como deshabilitados, y veintisiete al revés.

## O-5. Tres reconstrucciones sobre la misma clave

El dato de `KJ-4` sale de mirar **cómo está escrita** cada dirección de reclamación, no a dónde apunta.

<!-- cti:timeline -->

| Año | Esquema del punto de publicación | Entradas |
|---|---|---|
| 2024 | Ruta de una letra seguida de una cadena larga y opaca | **26** |
| 2025 | Ruta de **otra** letra, mismo tipo de cadena | **18** |
| 2026 | Ruta de una **tercera** letra seguida del **dominio de la víctima en claro** | **94** |

Los tres esquemas son incompatibles entre sí: una dirección de 2024 no es interpretable por el sitio de 2026. **Y los tres cuelgan del mismo servicio oculto.**

**Qué acredita eso y qué no.** Conservar la dirección de un servicio oculto a través de una reconstrucción exige conservar su **clave privada**, porque la dirección se deriva de la clave pública. Tres reconstrucciones sin cambiar de dirección acreditan, por tanto, **control continuado del mismo material criptográfico desde julio de 2024**. Lo que no acreditan es identidad de personas: una clave se puede transferir, y un relevo de operador que recibiera la clave sería indistinguible desde fuera. Por eso `KJ-4` se emite como *muy probable* y con confianza moderada.

**Por qué merece la pena consignarlo.** La prueba habitual de continuidad de marca —el solapamiento de catálogos— mide sucesión de catálogo y no identidad de operador, y las señales **positivas** de continuidad escasean. Ésta es una: se obtiene del formato de una URL, no cuesta ninguna petición adicional y **es indiferente a que el adversario manipule su catálogo**.

**El tercer esquema tiene además una consecuencia práctica inmediata:** desde 2026 el punto de publicación **contiene el dominio de la víctima en claro**, de modo que una organización puede comprobar si figura en el catálogo sin descargar nada ni entrar en el sitio. El procedimiento está en el `Anexo F`.

## O-6. Victimología: dónde ataca y dónde no

<!-- cti:accordion critical="Servicios profesionales" regional="Latinoamérica" -->

| Sector | Entradas | Proporción |
|---|---|---|
| Servicios profesionales | **38** | 27,5 % |
| Sanidad | **18** | 13,0 % |
| Tecnología | 18 | 13,0 % |
| Industria | 12 | 8,7 % |
| Servicios financieros | 11 | 8,0 % |
| Otros | 9 | 6,5 % |
| Sin determinar | 8 | 5,8 % |
| Administración y defensa | 5 | 3,6 % |
| Agroalimentario | 5 | 3,6 % |
| Comercio minorista | 5 | 3,6 % |
| Educación | 3 | 2,2 % |
| Transporte | 3 | 2,2 % |
| Hostelería | 2 | 1,4 % |
| Energía y suministros | 1 | 0,7 % |

**Servicios profesionales y sanidad suman el 41 %.** Dentro del primero, el patrón que se repite en los rótulos de dominio es el bufete de abogados; conviene recordar que esta cartera ya midió, en otro expediente, que **una prueba léxica sobre nombres de bufete es ciega por construcción** porque muchos se llaman por apellidos de socios, de modo que la proporción real de bufetes es **igual o mayor** que la que se ve.

**El reparto geográfico** sitúa el centro en Norteamérica: **49 entradas en Estados Unidos y 18 en Canadá**, el 48,6 % entre las dos. Siguen Reino Unido con 12 y Alemania con 6. La presencia canadiense es desproporcionada para el tamaño del país y se concentra en diciembre: **nueve de las dieciocho canadienses son de los días 8 y 9**, en sanidad, educación y administración provincial.

**Latinoamérica: 12 dominios distintos de 137**, el 8,8 %. México 4 tras descontar el duplicado, Argentina 3, Brasil 3, Colombia 1 y Venezuela 1. Los sectores son industria, sanidad, servicios profesionales, financiero y tecnología. **La latinoamericana más reciente es mexicana, del 8 de diciembre de 2026**, y la primera es argentina, de agosto de 2024.

**Chile: cero, por las tres vías de `KJ-6`.** Y la ausencia se sostiene sobre un catálogo con dominio en el 99,3 % de sus entradas, que es lo que la separa del cero poco informativo del expediente anterior.

---

## O-7. Las otras marcas del operador, según Group-IB *(añadida en la versión 1.2)*

| Marca | Primeros rastros | Vínculo descrito |
|---|---|---|
| EstateRansomware | Abril de 2024 | Comparte un correo de contacto con un grupo sin nombre |
| Grupo sin nombre | — | Comparte otro correo con SenSayQ; su nota usa frases de la de Brain Cipher |
| SenSayQ | Junio de 2024 | Nota de estilo similar, y sitios de soporte y de filtración con los mismos scripts que los de Brain Cipher |
| **Brain Cipher** | **16-06-2024** | Correo de soporte en el mismo proveedor que SenSayQ, con otra dirección |
| RebornRansomware | Julio de 2024 | Nota de formato similar; sustituye el sitio en Tor por una cuenta de Tox |

**Dónde es fuerte y dónde no.** Los correos idénticos unen a las otras marcas entre sí. Con Brain Cipher el enlace es de redacción y de tecnología, y una nota o un sitio se pueden copiar. Group-IB cree que son las mismas personas, no lo prueba, y no explica los cambios de nombre.

**Tres datos más sobre el actor:**

- **Origen público de la marca.** Group-IB le atribuye el ataque del 20-06-2024 a un centro de datos del Estado indonesio, que afectó a unos 210 servicios. Pidió 8 millones de dólares y acabó entregando el descifrador gratis.
- **El robo de datos no siempre fue real.** En la mayoría de los casos que siguió, los datos no llegaron a publicarse, y dedujo que el actor no siempre roba lo que dice. Es una observación de 2024, con siete reclamaciones en el sitio; **no describe necesariamente la operación actual**.
- **El portal de las primeras notas empieza por `mybm`**, igual que uno de los del `Anexo A.1`. Group-IB oculta el resto, de modo que la coincidencia es de cuatro caracteres: indicio de que ese portal data de junio de 2024, no prueba.

### O-7.1 Cómo entró EstateRansomware en abril de 2024

Es un caso de respuesta a incidentes de Group-IB. **La víctima y el autor no son de Brain Cipher**; interesa porque el operador podría ser el mismo.

| Paso | Qué hizo |
|---|---|
| 1 · Entrada | Fuerza bruta contra la VPN SSL de una pasarela FortiGate y acceso con una **cuenta en desuso** |
| 2 · Salto | Escritorio remoto al servidor de respaldo, mediante un acceso directo ya guardado en la VPN que **no pedía más credenciales** |
| 3 · Permanencia | Puerta trasera llamada `svchost.exe`, lanzada a diario por una tarea programada, con túnel HTTP al puerto 30001 |
| 4 · Copias de seguridad | Intento de explotar `CVE-2023-27532` en un Veeam 9.5 sin actualizar; se activó `xp_cmdshell` y se creó la cuenta `VeeamBkp` |
| 5 · Reconocimiento | NetScan, AdFind y utilidades de NirSoft para extraer contraseñas |
| 6 · Cifrado | Desactivación de Windows Defender, despliegue de `LB3.exe` con PsExec y borrado de los registros de eventos |

Group-IB considera que la explotación de Veeam **probablemente tuvo éxito**, pero los registros no permitían confirmarlo. El parche existía desde marzo de 2023.

---

# NIVEL TÁCTICO

### O-6.1 La calidad del campo de descripción, y lo que eso le hace a la tercera vía *(añadida en la versión 1.1)*

`KJ-6` declaró el cero chileno «por país, por dominio y por texto». La tercera vía lee el campo de descripción. Medido el 16-12-2026 sobre las 160 entradas:

<!-- cti:table highlight="65,0|60,6|7,5" -->

| Qué contiene el campo de descripción | Entradas | % |
|---|---|---|
| **`[AI generated] N/A`** — generado por máquina y sin contenido | **97** | **60,6 %** |
| `[AI generated]` con texto | 44 | 27,5 % |
| **Vacío** | **7** | **4,4 %** |
| **Texto que la fuente escribió** | **12** | **7,5 %** |
| **Sin texto utilizable para un cruce** | **104** | **65,0 %** |

**Dos consecuencias y una regla.**

La primera, sobre este informe: **la tercera vía examinó, como mucho, 56 entradas de 160**, y de esas 56 el texto de 44 lo escribió un modelo de lenguaje a partir del dominio. **No es una tercera comprobación independiente: es una comprobación parcial sobre un campo derivado.** El cero chileno se mantiene —**159 de 160 entradas traen dominio y ninguno es `.cl`**, y ninguna entrada declara país chileno—, pero se apoya en **dos** vías.

La segunda, sobre las dos reclamaciones regionales de la tanda: **las dos tienen `[AI generated] N/A` y dominio genérico**, de modo que su país no lo corrobora nada. Se anotan aparte y **no se suman** a los 12 dominios latinoamericanos comprobados del `Anexo C`.

> **La regla, y se transfiere a toda la cartera.** El cruce del campo de país con la descripción —que esta cartera adoptó al medir que el país se equivoca en las dos direcciones— **tiene un punto ciego que hay que medir antes de usarlo**: en el censo completo de 2026, **913 entradas de 10.803 (8,5 %) llevan descripción declarada como generada por máquina**, 428 de ellas sin contenido, y **85 contienen el rechazo literal de un modelo de lenguaje** —«no tengo información verificada sobre esta empresa»— publicado como si fuera la descripción de la víctima. Entre las entradas de país prioritario, **16 no admiten ningún cruce**: ni dominio nacional ni descripción. **Para Chile el punto ciego es cero** —ninguna de las 49 entradas chilenas del censo de 2026 tiene descripción generada—, y por eso el cruce chileno de esta cartera sigue siendo válido; pero **eso había que comprobarlo y no suponerlo.**

## T-1. Lo que se puede decir de su modo de operar

Poco, y conviene decir por qué poco antes de decir qué.

**Lo que se observa directamente** es la capa de publicación: un sitio, cuatro portales, sesenta y cinco almacenes, un ritmo de trabajo de oficina y una cadencia de publicación que en diciembre llega a diecinueve reclamaciones en seis horas. De la capa de intrusión **no se observa nada**: el único informe de respuesta a incidentes localizado trata de EstateRansomware (`O-7.1`).

**Lo que el perfil comercial declara**, y que se traslada sin darlo por bueno: derivación del constructor filtrado de LockBit Black, variantes para Windows y Linux, autoborrado tras la ejecución, desactivación de la protección integrada de Windows, horquilla de rescate de 150.000 a un millón de dólares y pago en Monero. **Ninguna de esas afirmaciones lleva referencia.** Group-IB respalda en parte la primera y las variantes para Windows y Linux (`O-7`); otra la contradice el propio catálogo: **cero de 138 entradas declaran rescate**.

**Las dos cosas que sí se pueden usar tácticamente** son de higiene y no de detección:

1. **El punto de publicación de 2026 lleva el dominio de la víctima en claro**, de modo que la comprobación de exposición propia es inmediata y no requiere entrar en el sitio (`Anexo F`).
2. **La negociación tiene canal propio y separado**, con cuatro portales que hoy no responden. Una organización que reciba una nota de este actor debe esperar que el canal sea un servicio oculto distinto del sitio donde aparece su nombre.

**Qué comprobar en la propia red**, a partir de `O-7.1`. Vale contra cualquier grupo que entre por acceso remoto:

1. **Cuentas de VPN sin uso reciente:** deshabilitarlas, y exigir segundo factor en el resto.
2. **Accesos directos a escritorio remoto guardados en la pasarela:** retirar los que no pidan credenciales propias.
3. **Veeam Backup & Replication:** confirmar que `CVE-2023-27532` está corregida y aislar ese servidor.
4. **Alertas:** activación de `xp_cmdshell`, creación de una cuenta `VeeamBkp`, un `svchost.exe` fuera de `System32` y ejecutables en `C:\PerfLogs`.
5. **Notas de rescate que empiecen por «Dear managers»:** tratarlas como posible indicio de este operador, sea cual sea la marca que las firme.

## T-2. Mapa MITRE ATT&CK

El perfil de la fuente declara cinco técnicas. **Las cinco existen y están vigentes** en la versión 20.1 del catálogo, lo que es poco habitual en una ficha generada automáticamente y conviene reconocerlo: esta cartera ha documentado que los mapas de los avisos envejecen y que la desviación más difícil de ver es la táctica no canónica. **Aquí no hay ninguna**: los nombres de táctica que la ficha usa —los equivalentes a sigilo y a degradación de defensas— son los nombres nuevos que la reorganización de la versión 20 introdujo, no inventos.

<!-- cti:matrix -->

| Táctica | Técnica | Nombre canónico v20.1 | Base |
|---|---|---|---|
| Ejecución | T1204.002 | **Malicious File** | Declarada por `F-4` **(D4)**. La ficha la rotula «User Execution», que es el nombre de la técnica padre `T1204` y no el de esta subtécnica |
| Sigilo | T1070.004 | **File Deletion** | Declarada por `F-4` **(D4)**. Autoborrado tras la ejecución |
| Descubrimiento | T1083 | **File and Directory Discovery** | Declarada por `F-4` **(D4)** |
| Degradación de defensas | T1685 | **Disable or Modify Tools** | Declarada por `F-4` **(D4)**. Es la técnica que sustituye a la revocada `T1562.001` |
| Impacto | T1486 | **Data Encrypted for Impact** | Declarada por `F-4` y **respaldada por Group-IB** (`F-8`), que asocia sus notas a cifradores detectados como LockBit |

**Cuatro de las cinco filas son de grado D4 y sin corroborar; sólo el cifrado tiene una fuente primaria.** La tabla queda publicada porque el consumidor la va a encontrar igualmente en la fuente y conviene que la encuentre ya verificada; el actor **no** queda por ello acreditado como ejecutor de esas cuatro técnicas.

### T-2.1 Técnicas de EstateRansomware, no de Brain Cipher *(añadida en la versión 1.2)*

Proceden de `F-9`, un solo caso de abril de 2024. **No deben cargarse como técnicas de Brain Cipher.**

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Acceso inicial | T1133 | External Remote Services | VPN SSL con una cuenta en desuso |
| Acceso a credenciales | T1110 | Brute Force | Intentos previos contra esa cuenta. **Asignación propia**: Group-IB describe el hecho sin citar la técnica |
| Persistencia | T1053.005 | Scheduled Task | Ejecución diaria de la puerta trasera |
| Persistencia | T1136.001 | Local Account | Cuenta `VeeamBkp` |
| Persistencia | T1505.001 | SQL Stored Procedures | Activación de `xp_cmdshell` |
| Acceso a credenciales | T1555 | Credentials from Password Stores | Utilidades de NirSoft; intento con `veeam-creds` |
| Descubrimiento | T1018 | Remote System Discovery | NetScan |
| Descubrimiento | T1087.002 | Domain Account | AdFind |
| Movimiento lateral | T1021.001 | Remote Desktop Protocol | De la pasarela al servidor de respaldo, al de ficheros y al directorio activo |
| Ejecución | T1569.002 | Service Execution | PsExec |
| Mando y control | T1071.001 | Web Protocols | Túnel inverso por HTTP |
| Degradación de defensas | T1685 | Disable or Modify Tools | Defender Control. La fuente cita `T1562.001`, ya revocada |
| Degradación de defensas | T1685.005 | Clear Windows Event Logs | Borrado en todos los equipos afectados. La fuente cita `T1070.001`, ya revocada |
| Impacto | T1486 | Data Encrypted for Impact | `LB3.exe` |

**La única desviación encontrada es de nombre**, en la primera fila, y no afecta a la extracción automática porque el identificador es correcto.

**Y queda a la vista un asunto que no es de este actor:** la técnica revocada `T1562.001` sigue citada como vigente en **seis expedientes de esta cartera** —`CTI-2026-037`, `038`, `040`, `041`, `042` y `046`— sin mención de su sustituta. En los otros diez que la citan, la sustitución ya está escrita. Queda como `I-2`.

**Lo que no se mapea, y es lo que importa:** no hay ninguna técnica de **acceso inicial** en la tabla del actor. Ni la fuente la declara ni esta colección la observa; la de `T-2.1` es de otra marca. Es la brecha `G-2` y es la que impide convertir este expediente en detección.

---

## 14. Brechas y necesidades de información

### 14.1 Brechas (G-*)

| # | Brecha | Por qué no se tapa hoy |
|---|---|---|
| **G-1** **(PARCIAL en 1.2)** | **Ningún indicador de red ni hash atribuido a Brain Cipher.** Sí hay un correo y el texto de la nota, de 2024 | Group-IB dice haber visto muestras y no publica sus hashes; el lote de 15.979 indicadores devuelve cero. Los del `Anexo A.3` son de EstateRansomware |
| **G-2** **(PARCIAL en 1.2)** | **Vector de acceso inicial del actor desconocido.** Hay un caso documentado de otra marca del mismo entorno (`O-7.1`) | Trasladarlo a Brain Cipher exige aceptar `KJ-14`, que es sólo *probable*. Haría falta un informe de respuesta a incidentes sobre el propio actor |
| **G-3** | **Ninguna víctima confirmada.** Las 138 son reclamaciones | Cero entradas con rescate o volumen, cinco con prensa, y 133 con captura de pantalla, que es el nivel de prueba que más engaña |
| **G-4** | **El horario acota el huso y no el país**, y no se puede separar el operador único del reparto entre afiliados | Haría falta correlacionar la franja activa con el idioma de las notas o con el ritmo de los portales de negociación, que no responden |
| **G-5** | **El recuento de 432 entradas no se ha podido reverificar** | La fuente exige una credencial que hoy no está en el entorno. Mientras tanto, la reconciliación de `KJ-8` descansa en la clasificación de sitios y no en una relectura |
| **G-6** | **El 64 % de las descripciones del catálogo viene vacío**, de modo que el sector lo asigna un enriquecimiento automático | Es un límite de la fuente. Por eso `KJ-7` es *probable* y con confianza moderada, y no *muy probable* |
| **G-7** **(PARCIAL en 1.2)** | **El constructor filtrado sigue sin fuente primaria**, aunque el parentesco con LockBit ya la tiene | Group-IB habla de muestras «detectadas como LockBit». El nombre `LB3.exe` del caso de EstateRansomware es el que genera ese constructor: indicio, no prueba |

### 14.2 Necesidades de información (I-*)

| # | Qué hace falta | Para qué | Prioridad |
|---|---|---|---|
| **I-1** | **Pasar la resta de las dos fechas en segundos a los nueve expedientes de esta cartera cuyo actor está en la clase afectada** | Nueve informes pueden contener un retardo que mide el reloj del recolector | **1** |
| **I-2** | **Sustituir `T1562.001` por `T1685` en los seis expedientes que aún la citan como vigente** | Un mapa con una técnica revocada envía al defensor a una página retirada | **2** |
| **I-3** | **Incorporar al ciclo de vigilancia el rótulo de los servicios ocultos junto a su estado** | El caso simétrico de `O-4` —un rótulo que es una página de error— sólo se ve si se leen los dos campos | **2** |
| ~~**I-4**~~ **CUMPLIDO a los dos días, el 16-12-2026** | **Volver a medir la ventana horaria dentro de sesenta días, con las reclamaciones nuevas.** Las 22 de la tanda del 15-12 entraron **todas entre las 18:21 y las 19:27 UTC** y **ninguna de madrugada**: 0 de 22 frente a 3,83 esperadas, p = 0,015, **sin reutilizar una sola observación de la muestra original** (`KJ-11`, `O-3.1`). Queda pendiente la remedición a sesenta días, que ya no es una prueba del patrón sino de su estabilidad. | Si el reparto cambia, cambió el operador o su organización del trabajo. Es la prueba más barata de relevo | **3** |
| **I-5** | **Recuperar la credencial del rastreador de `G-5`** | Cerrar la reconciliación de `KJ-8` con una relectura y no con una inferencia | **3** |
| **I-6** | **Vigilar la aparición de una marca nueva con solape contra los 136 dominios** | Procedimiento de rebautizo ya establecido por esta cartera | **4** |
| **I-7** | **Comprobar si el portal con prefijo legible vuelve a responder** | Hoy no responde ninguno de los cuatro; que vuelva uno es señal de campaña de negociación activa. **Ampliado el 16-12-2026:** el catálogo suma un quinto servicio con prefijo legible, `braincgksu…`, **que tampoco responde** (`O-3.2`) | **4** |
| **I-8** *(nueva en 1.1)* | **Medir el punto ciego del cruce país↔descripción en cada expediente que lo use, antes de apoyarse en él** | **8,5 % del censo de 2026 lleva descripción declarada como generada por máquina** y 428 entradas no tienen contenido ninguno; en este actor son **104 de 160, el 65,0 %**. El cruce es válido para Chile —cero entradas chilenas afectadas— **y eso hay que comprobarlo por expediente, no suponerlo** (`KJ-12`, `O-6.1`) | **2** |

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:note type="warn" -->

> **De Brain Cipher no hay ni una dirección IP ni un hash.** La mayor fuente abierta de
> indicadores devuelve **cero** valores atribuidos a este actor, tanto en consulta por
> término como en el lote de **15.979** entradas de siete días (`KJ-9`, `G-1`). Lo que hay son
> cuatro puntos de publicación, un correo y marcadores de vigilancia.
>
> **Los indicadores de `A.3` son de EstateRansomware y de abril de 2024.** Van aparte para que
> nadie los atribuya a Brain Cipher. Sus direcciones IP llevan tipo `artefacto` y **no entran en
> ninguna lista de bloqueo**: son de alojamiento alquilado y ya pueden tener otro dueño.

### A.1 Puntos de publicación

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `vkvsgl7lhipjirmz6j5ubp3w3bwvxgcdbpi3fsbqngfynetqtw4w5hyd[.]onion` | `artefacto` | 2024-07-01 | 2026-12-14 | **Vigilancia autorizada. NO bloquear:** es un servicio oculto y el bloqueo no tiene efecto. Único sitio de filtración del actor; destino de las 138 reclamaciones | Medición propia del 14-12-2026 sobre el histórico por grupo y el inventario de sitios |
| `brain4zoadgr6clxecixffvxjsw43cflyprnpfeak72nfh664kqqriyd[.]onion` | `artefacto` | 2025 | 2026-12-14 | **Vigilancia autorizada. NO bloquear.** Portal de negociación con prefijo legible; **hoy no responde**. Su reaparición es señal de campaña activa (`I-7`) | Inventario de sitios, medición propia. Corrobora lo que `F-4` declaraba en prosa |
| `mybmtbgd7aprdnw2ekxht5qap5daam2wch25coqerrq2zdioanob34ad[.]onion` | `artefacto` | Posible 2024-06 (`O-7`) | 2026-12-14 | **Vigilancia autorizada. NO bloquear.** Portal de negociación rotulado con la marca escrita en dos palabras; no responde | Ídem |
| `cuuhrxbg52c5agytmtjpwfu7mrs4xtaitc4mukkiy2kqdxeqbcmuhaid[.]onion` | `artefacto` | — | 2026-12-14 | **Vigilancia autorizada. NO bloquear.** Almacén de ficheros rotulado con la marca; no responde. Representa la capa de entrega de `KJ-3` | Ídem |

### A.2 Marcadores de vigilancia, no indicadores de compromiso

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| Punto de publicación cuya ruta contiene el **dominio de la víctima en claro** | `pattern` | 2026-01 | 2026-12-09 | **Comprobación de exposición propia**, con el procedimiento del `Anexo F`. No requiere entrar en el sitio | Medición propia: 94 de 94 reclamaciones de 2026 siguen ese esquema |
| Rótulo de servicio oculto que es una **página de error** sobre un espejo del inventario | `pattern` | 2026-12-14 | 2026-12-14 | **Control de vigilancia, para CUALQUIER actor.** El rótulo se lee junto al estado: aquí describe un error y no un sitio (`O-4`, `I-3`) | Medición propia |
| **Diferencia menor de dos minutos** entre las dos fechas de una entrada de censo | `pattern` | 2024-07-01 | 2026-12-09 | **Control obligatorio antes de calcular cualquier retardo** entre ataque y publicación. 127 de 133 en este expediente; 41,3 % del censo de 2026 (`KJ-10`, `I-1`) | Medición propia con control sobre 10.165 entradas |
| Marca nueva con solape alto contra los **136** dominios de este expediente | `pattern` | — | — | **Vigilancia.** Procedimiento de rebautizo de esta cartera | Procedimiento establecido |

| `brain.support[@]cyberfear.com` | `email` | 2024-06-16 | 2024-08-14 | Búsqueda en notas de rescate y correo | Group-IB (`F-8`): correo de soporte de Brain Cipher |
| `qn.support[@]cyberfear.com` | `email` | 2024-06 | 2024-08-14 | Búsqueda en notas de rescate y correo. Es de SenSayQ, no de Brain Cipher | Group-IB (`F-8`): correo de SenSayQ y del grupo sin nombre, **no de Brain Cipher** |
| Nota de rescate que empieza por **«Dear managers»** | `pattern` | 2024-06-16 | 2024-08-14 | **Identificación en respuesta a incidentes** | Group-IB (`F-8`). Fórmula compartida por varias marcas del operador |

### A.3 Intrusión de EstateRansomware, abril de 2024 *(añadida en la versión 1.2)*

Publicados por Group-IB (`F-9`) y contrastados en VirusTotal el 27-12-2026.

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `107ec3a7ed7ad908774ad18e3e03d4b999d4690c` | `sha1` | 2024-04 | 2024-04 | Detección y bloqueo. Es de EstateRansomware, no de Brain Cipher | Cifrador de EstateRansomware, `LB3.exe`. **No consta en VirusTotal**: sólo lo respalda Group-IB |
| `5e460a517f0579b831b09ec99ef158ac0dd3d4fa` | `sha1` | 2024-04 | 2024-04 | Detección y bloqueo. Es de EstateRansomware, no de Brain Cipher | Puerta trasera `svchost.exe`. 14 detecciones en VirusTotal |
| `cb704d2e8df80fd3500a5b817966dc262d80ddb8` | `herramienta` | 2024-04 | 2024-04 | **Alerta y revisión.** Defender Control, utilidad pública; no atribuye | Defender Control, `DC.exe`: utilidad pública que usan muchos grupos. 52 detecciones |
| `77.238.245[.]11` puerto 30001 | `artefacto` | 2024-04 | 2024-04 | **NO bloquear por esta fuente.** Búsqueda retrospectiva en registros de 2024. Es de EstateRansomware | Mando y control de la puerta trasera |
| `149.28.106[.]252` · `149.28.99[.]61` · `45.76.232[.]205` | `artefacto` | 2024-04 | 2024-04 | **NO bloquear.** Búsqueda retrospectiva en registros de VPN de 2024. Es de EstateRansomware | Origen de los accesos con la cuenta en desuso |

### A.4 Lo que NO se publica

- **Los 136 dominios del catálogo.** Son víctimas, no infraestructura del adversario, y ninguna ha confirmado nada. El `Anexo F` da el procedimiento para que cada organización lo compruebe sobre el suyo.
- **Los 66 servicios ocultos restantes.** Publicar sesenta y seis direcciones que no responden y sobre las que la acción permitida es idéntica no añade capacidad de defensa y sí ruido al índice. Los cuatro de `A.1` son los que tienen rótulo propio y función identificada.
- **Ningún hash ni dirección de segunda mano atribuidos a Brain Cipher.** `G-1`. Los de `A.3` se copian del artículo original y con su atribución. Un carácter mal leído produce un indicador que no detecta nada.
- **Ninguna de las cuatro coincidencias por subcadena** halladas en el repositorio de indicadores: pertenecen a familias distintas y publicarlas como de este actor sería inventar infraestructura.

## Anexo B — El expediente en bruto

| Campo | Valor medido |
|---|---|
| Nombre en el censo | `BrainCipher`, sin nombre alternativo registrado |
| Alta en el censo | 2024-07-01 |
| Primera reclamación | 2024-07-01 |
| Última reclamación | 2026-12-09 |
| Días de vida observada | 892 |
| Reclamaciones | 138 |
| Dominios distintos | 136 |
| Países distintos | 30, más 5 entradas sin país |
| Sectores distintos | 14, incluido «sin determinar» |
| Servicios ocultos | 70 |
| Reparto por tipo | 65 almacenes · 4 portales · 1 sitio de filtración |
| Responden | 10 |
| Con rótulo propio | 8 de 70 |
| Entradas sin hora en la fecha de ataque | 9 de 138 |
| Entradas sin microsegundos en la fecha de publicación | 1 de 138 |

**Sobre las nueve entradas sin hora:** llevan la fecha de ataque a medianoche exacta, que es el valor por omisión que esta cartera ya documentó como causa de falsos positivos en el instrumento de la tasa de ingesta. **Se excluyen de cualquier cálculo horario**, y su exclusión no cambia ninguna conclusión de `O-3` porque las nueve caen dentro de la franja activa.

## Anexo C — Latinoamérica

| País | Dominios distintos | Sectores | Más reciente |
|---|---|---|---|
| México | **4** | Tecnología, industria ×2, financiero | 2026-12-08 |
| Argentina | **3** | Sanidad, servicios profesionales, industria | 2026-10-21 |
| Brasil | **3** | Industria, sanidad, servicios profesionales | 2026-09-29 |
| Colombia | 1 | Otros | 2025-05-05 |
| Venezuela | 1 | Servicios profesionales | 2024-08-17 |
| **Chile** | **0** | — | — |
| **Total** | **12 de 137 (8,8 %)** | | |

**El duplicado está en México:** un mismo dominio industrial reclamado el 13-11-2024 y de nuevo el 02-12-2024, con dos puntos de publicación distintos. Son dos entradas y una víctima, de modo que **el recuento mexicano es 4 y no 5**, y el latinoamericano 12 y no 13.

**La comprobación chilena, por tres vías:** cero entradas con el código de país chileno; cero dominios bajo el dominio de primer nivel chileno, sobre los 137 que traen dominio; y cero menciones del país, de su capital o del gentilicio en descripciones y rótulos. La tercera vía existe porque esta cartera midió que el campo de país se equivoca en las dos direcciones, y que el cruce con el dominio lo resuelve.

## Anexo D — Qué hacer con un campo de fecha que resultó ser el reloj del observador

**El método que este expediente tuvo que improvisar, generalizado para reutilizarlo.** Se aplica a cualquier censo que publique dos fechas por entrada.

**El problema.** Un censo publica, por cada entrada, una fecha de descubrimiento —cuándo la vio el recolector— y una fecha de ataque —cuándo dice el adversario que ocurrió—. La segunda parece del adversario y por eso se usa para medir retardos, husos horarios y campañas. **A veces es la primera, copiada.**

**Por qué no se ve.** Restando en días, una copia aparece como «mismo día», que es un resultado perfectamente verosímil: un adversario puede publicar el día del ataque. En este expediente, el 97 % de las entradas da cero días de retardo y nadie sospecharía nada. **La copia sólo se ve restando en segundos.**

**El procedimiento, en cuatro pasos:**

1. **Restar en segundos, no en días**, y mirar la mediana de los valores positivos menores de dos minutos. Si hay una moda clara en el rango de los segundos, el campo es un espejo.
2. **Comprobar que ningún valor sea exactamente cero.** Un cero exacto indicaría copia literal del mismo valor; un desfase pequeño y variable —aquí, de 0,35 a 115 segundos con mediana de 16,2— indica dos escrituras consecutivas en la misma transacción de ingesta. **El segundo caso es el difícil**, porque un cero exacto se detecta a ojo y un desfase de segundos parece un dato.
3. **Medir el alcance sobre el censo entero antes de anunciarlo.** Aquí: 41,3 % de 10.165 entradas de 2026.
4. **Mirar si el reparto por marca es bimodal.** Si lo es —marcas al 100 % y marcas al 0 %, como aquí—, el defecto depende de si el sitio de cada actor publica fecha propia, y entonces **es una propiedad de la pareja fuente-actor y no un fallo general**. Eso permite clasificar a cada actor en una de las dos clases y saber, antes de calcular, si su campo sirve.

**Qué se gana.** Saber que un cálculo es imposible vale más que hacerlo mal: este expediente **no publica** retardo entre compromiso y publicación, y dice por qué.

**Con qué se relaciona.** Es el defecto número cinco de la familia que esta cartera viene documentando sobre fechas derivadas, y el primero que afecta al campo que parecía más directamente del adversario. Los anteriores medían la ingesta; éste mide la escritura.

## Anexo E — Reproducibilidad

Todas las mediciones de este informe se obtienen de dos recursos públicos sin credencial y se reproducen con dos consultas y aritmética elemental:

| Medición | Recurso | Cálculo |
|---|---|---|
| Las 138 reclamaciones | Histórico por grupo del censo público | Recuento directo. **Hay que usar el nombre canónico de la marca**: un nombre no reconocido devuelve lista vacía, no error |
| Dominios distintos | Ídem | Normalizar a minúsculas y contar el conjunto |
| Reparto horario y control | Histórico por grupo + fichero anual de 2026 | Hora UTC de la fecha de descubrimiento; proporción por hora en el anual × 138 |
| Significación del vacío nocturno | Ídem | Binomial de una cola con la proporción del censo en la franja de ocho horas |
| El campo de fecha | Histórico + anual | Diferencia en segundos entre las dos fechas; agrupar por marca y contar la fracción menor de 120 s |
| Los 70 servicios | Catálogo de grupos del censo público | Leer tipo, estado y rótulo de cada entrada del inventario de sitios |
| Las tres reconstrucciones | Histórico por grupo | Extraer el segmento de ruta del punto de publicación y agrupar por año |
| Cruce chileno | Histórico por grupo | Tres filtros: código de país, sufijo del dominio y expresión regular sobre descripción y rótulo |
| Ausencia de indicadores | Repositorio abierto de indicadores | Consulta por término y lote de siete días; examinar a mano toda coincidencia por subcadena |
| Verificación ATT&CK | Catálogo local en caché | Una consulta por identificador |

**La advertencia de reproducción que más importa:** el histórico por grupo y el fichero anual **no son el mismo conjunto**. El anual es un subconjunto y se calcula sobre la fecha de descubrimiento. Las cifras de este informe salen del **histórico**, salvo la columna de esperadas de `O-3` y los controles de `KJ-10`, que salen del anual y lo dicen.

## Anexo F — Cómo comprobar si una organización figura en este catálogo

**Sin entrar en el sitio del adversario y sin descargar nada.** El procedimiento aprovecha que desde 2026 el punto de publicación lleva el dominio en claro (`O-5`).

1. **Pedir el histórico por grupo** del censo público para la marca, con su nombre canónico.
2. **Buscar el dominio propio** en el campo de dominio y, por separado, **dentro de la ruta del punto de publicación**. Los dos, porque una entrada de 2024 o 2025 no lleva el dominio en la ruta y podría llevarlo sólo en el campo.
3. **Buscar también los dominios de los proveedores** que custodien datos propios. En este catálogo, el 27,5 % son servicios profesionales: un bufete comprometido expone a sus clientes.
4. **Si hay coincidencia, no visitar el sitio.** La reclamación ya está publicada y la visita no añade información; lo que procede es activar la respuesta a incidentes y la notificación.
5. **Si no la hay, repetir la comprobación**, porque el catálogo creció un 68 % en 2026 y veintitrés entradas son de nueve días de diciembre.

**Lo que este procedimiento no dice:** si la organización fue comprometida. Dice si **el adversario la ha reclamado**. Son cosas distintas, y `G-3` recuerda que ninguna de las 138 está confirmada.

## Anexo G — Control

### G.1 Compuertas

| Compuerta | Resultado |
|---|---|
| Consistencia, veracidad, atribución e higiene de indicadores | Se consigna en el control de cambios tras la ejecución de cierre |
| Alineamiento ATT&CK | **Cinco de cinco técnicas vigentes** en v20.1, una con el nombre de su técnica padre (`T-2`) |
| Técnicas de EstateRansomware (`T-2.1`) | **Las catorce, vigentes** en v20.2, comprobadas el 27-12-2026 |
| Higiene de agregados | **Dos hashes de EstateRansomware entran en la lista de hashes**; ninguna dirección entra en la de bloqueo: servicios ocultos e IP van con tipo `artefacto` |

### G.2 Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.2** | **2026-12-27** | **Se incorporan dos análisis de Group-IB de 2024 que ya estaban publicados al emitirse este informe y no se localizaron.** Secciones `O-7`, `O-7.1` y `T-2.1`, comprobaciones defensivas en `T-1` e indicadores en `A.2` y `A.3`. **La caducidad no se extiende**: añadir una fuente no revalida las mediciones | **Nuevos `KJ-14`** (operador común con otras tres marcas, *probable*) **y `KJ-15`** (la intrusión documentada de EstateRansomware). **`KJ-9` se modifica**: hay artefactos públicos, pocos y de 2024. `G-1`, `G-2` y `G-7` pasan a parciales. La derivación de LockBit pasa de no corroborada a parcial |
| **1.1** | **2026-12-16** | **El horario supera una prueba fuera de muestra y la tercera vía del cero chileno resulta ser más débil de lo declarado.** `KJ-11`: las **22 reclamaciones del 15-12-2026** —posteriores a la emisión, y por tanto ajenas a la muestra que produjo `KJ-1`— entraron **todas entre las 18:21 y las 19:27 UTC**, en las dos horas de mayor densidad del catálogo, y **ninguna de madrugada**; sobre 160 reclamaciones la franja nocturna sigue en **una sola frente a 27,9 esperadas** (**p ≈ 1,8 × 10⁻¹²**), y el incremento vale solo (0 de 22 frente a 3,83; p = 0,015). **`I-4` queda cumplido a los dos días.** `KJ-12` **corrige una afirmación propia**: la tercera vía del cero chileno lee el campo de descripción, y **104 de las 160 entradas (65,0 %) no tienen texto utilizable** —97 son `[AI generated] N/A` y 7 están vacías, y sólo **12 traen texto que la fuente escribió**—, de modo que **el cero se apoya en DOS vías y no en tres**. La conclusión no cambia: **159 de 160 entradas traen dominio y ninguno es chileno**. `KJ-13`: las **dos reclamaciones regionales de la tanda** —Brasil y México— tienen **dominio genérico y descripción `[AI generated] N/A`**, de modo que su país no lo corrobora nada; **no se suman** a los 12 dominios latinoamericanos comprobados y se anotan aparte. **Y se desmonta la lectura fácil de dos «sitios de filtración nuevos» del parte** (`O-3.2`): los dos responden **no disponible y sin rótulo**, el censo de servicios ocultos pasa de 70 a 72 con **10 que responden y uno solo rotulado como sitio de filtración**, y **dos filas nuevas de catálogo no son dos puntos de publicación**. Brecha nueva de método en `I-8`: **medir el punto ciego del cruce país↔descripción antes de apoyarse en él** —8,5 % del censo de 2026 lleva descripción generada por máquina y 85 entradas publican el rechazo literal de un modelo como descripción de la víctima—, **con el resultado tranquilizador de que para Chile ese punto ciego es cero**. **Caducidad NO extendida**, sigue en 2027-02-12: se refuerza un juicio con datos fuera de muestra y se debilita la base de otro, **y no se revalida ningún juicio nuevo de capacidad** | `KJ-1` **reforzado**; `KJ-6` **conservado con una base menos**; `KJ-11`, `KJ-12` y `KJ-13` nuevos |
| 1.0 | 2026-12-14 | Emisión inicial, sobre el **histórico completo por grupo** y no sobre una ventana semestral | **Refuta dos juicios de `CTI-2026-056`:** el prefijo legible existe (`KJ-5`) y el reparto de infraestructura por tipo invalida la lectura de «54 sitios, 6 activos» (`KJ-3`). **Confirma y refuerza uno:** la ausencia chilena, que pasa de confianza baja a alta (`KJ-6`). **Y retira del uso el campo de fecha de ataque** para este actor (`KJ-10`) |

### G.3 Corrección de higiene en el mapa de relaciones

La relación entre este actor y la vulnerabilidad del controlador de registro común figuraba con grado de evidencia **propio**, que es el grado reservado a la medición reproducible de esta cartera. **No lo es:** la atribución procede de una ficha de proveedor sin referencias y el propio nodo de la vulnerabilidad lo dice en su ficha. **Pasa a grado `inferido`**, que es el que corresponde a una inferencia sin corroborar.

## Anexo H — Relación con el resto de la cartera

**Con `CTI-2026-056`, que es el expediente anterior sobre el mismo actor.** Este informe **lo sustituye como referencia** y no lo anula: `056` midió sobre un rastreador distinto y una ventana semestral, y su hallazgo central —que el recuento que circulaba contaba ficheros— **sigue en pie y aquí recibe su explicación estructural** (`KJ-3`, `KJ-8`). Dos de sus juicios quedan refutados y uno reforzado, según la tabla de `G.2`. `056` se revalidó en parte el 27-12-2026 con esta misma fuente y con el análisis de Group-IB; **los dos expedientes valoran igual el vínculo entre marcas** (`KJ-14` aquí, `KJ-6` allí).

**Con la serie sobre fechas derivadas.** Aporta el quinto defecto de la familia y el primero que afecta al campo que parecía del adversario (`Anexo D`).

**Con la serie sobre recuentos de sitio de filtración.** Aporta un sentido más en que un recuento no es una medida: **el que cuenta la capa equivocada de una infraestructura de dos capas**. No es inflación deliberada ni desagregación por filiales: es contar entregas en vez de reclamaciones.

**Con la serie sobre telemetría viva.** Aporta el caso simétrico del rótulo: esta cartera ya había establecido que un espejo disponible puede devolver un aviso de incautación; aquí un rótulo guardado **es una página de error** (`O-4`, `I-3`).

**Con la serie sobre continuidad de marca.** Aporta una señal positiva nueva y barata: **la permanencia de la dirección del servicio oculto a través de reconstrucciones del sitio** acredita control continuado de la clave, y se lee en el formato de una URL (`O-5`).

**Con el expediente sobre horarios de publicación.** No hay ninguno: **es la primera vez que esta cartera usa la distribución horaria de un catálogo como dato sobre el operador**, y por eso `O-3` publica el control junto a la medición.
