---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-044"
version: "1.14"
tipo: "Perfil de red de bots"
foco_regional: "Brasil · Chile · Latinoamérica"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
actor: "Redes de bots de DDoS y de proxy residencial · 39 comunidades"
fecha: "2026-11-19"
caduca: "2027-01-19"
autor: "Célula CTI"
distribucion: "**Actualizado el 2027-01-01 (v1.14): `Potassium` sigue activa, cambia de servidores cada pocos días y oculta su dirección real en el DNS.** Se añaden `KJ-39`, `KJ-40` y `KJ-41`, los análisis de Nokia Deepfield, Sophos y Arctic Wolf, nueve hashes y siete direcciones para bloqueo temporal. La regla de caza por puertos pasa de cubrir el 60,1 % de la familia al 93,0 %. `KATARU` no registra ataques nuevos desde el 31-12. Detalle en §O-3.16 y `A.19`. La caducidad no se extiende. — **Actualizado el 2026-12-31 (v1.13): `KATARU` vuelve a atacar Brasil.** La familia pasa de una a siete direcciones de mando y control, y 99 de sus últimos 100 ataques fueron contra Brasil (`KJ-37`). Se añaden cinco hashes y el análisis de Nozomi Networks, y `KJ-38`, sobre 31 direcciones de descarga, la mayoría probablemente de abonados, que no se bloquean por esa marca. Detalle en §O-3.15 y `A.18`. La caducidad no se extiende. — **Actualizado el 2026-12-29 (v1.12): se corrige `KJ-32`.** Tres direcciones llevan a la vez las familias `szjl` y `hotota`, y las dos se siguen confirmando: no es un relevo, como decía la versión 1.11. Se añaden `KJ-35`, sobre la caída del censo de 844 a 561 direcciones, y `KJ-36`, sobre la familia `Friendlyguy`, con §O-3.14 y `A.17`. La caducidad no se extiende. — **EL DISPARADOR `I-1` SE CUMPLE, DIECISIETE DÍAS DESPUÉS DE DECLARARSE, Y CIERRA `G-1` del 2026-12-16 (v1.11): una dirección del feed lleva por primera vez DOS comunidades de familia** —`101.47.50.177`, de `AS150436`—, **y las fechas por familia muestran que no es pertenencia simultánea sino un relevo**: el registro de `szjl` deja de reconfirmarse a las 03:34 UTC y el de `hotota` empieza a las 05:25 del mismo día, una hora y cincuenta y un minutos después. **El clasificador de la fuente SÍ admite dos familias por dirección, de modo que el cero solapamiento de `KJ-9` era del ecosistema y no del instrumento**, y `G-1` se cierra. Con ello va **una trampa de medición de la propia interfaz**: el agregado colapsa los dos registros en una sola fila con la primera observación más antigua y la última más reciente, **de modo que el relevo es invisible para quien no consulte familia a familia**. La versión añade además **la reconstitución de `Potassium` en `AS403005`** —de las 5 direcciones que `A.12` midió a **68 de sus 95**— y, con ella, **el refinamiento del discriminante de dispersión de `KJ-26`: el recuento por bloque NO separa las clases y la contigüidad dentro del bloque SÍ**, medido el mismo día sobre cinco poblaciones (borde de CDN 100 %, `cxfj` 40 %, `potassium` 23 %, `aigogo` 18 %, `szjl` 7 %). **No se reproduce el nombre de ninguna organización titular de una dirección.** Se mantiene PAP:WHITE y **la caducidad NO se extiende**. — **RECOMPUTACIÓN DE UNA CIFRA DE PORTADA del 2026-12-10 (v1.9): la infraestructura de control de este ecosistema en la región sigue siendo marginal —18 direcciones de 686, el 2,6 %—, y el 21,1 % que la fuente devuelve en crudo es en un 89,9 % borde de red de distribución en São Paulo**, los dos rangos `CDNEXT-SAO` que la versión 1.7 ya había apartado para la ingesta más uno de `CDN77-SAO`. De ahí la regla de método que esta versión deja escrita: **una exclusión decidida para no bloquear algo tiene que propagarse a toda proporción que ese algo contamina.** Añade además **la rotación de `Potassium` dentro de un mismo proveedor, fechada a la hora** —el par de Querétaro y Santiago de Chile se da de alta con un minuto de diferencia y deja de reconfirmarse con una hora de diferencia seis días después, el mismo día en que aparecen cinco direcciones en la región brasileña del proveedor—, con las tres ubicaciones **declaradas por el operador en su geofeed RFC 8805**, cuyo defecto en la fila mexicana se anota; **la explicación del residuo sin atribuir** —161 de 183 direcciones que ninguna familia reclama son borde de CDN del mismo operador, incluido un cuarto punto de presencia—; y **el caso espejo del discriminante de rango**: un sistema autónomo que se anuncia «Akamai Connected Cloud» cuyo objeto de rango dice `LINODE` y cuyas cinco direcciones son mando y control real, de modo que el nombre del ASN se equivoca en las dos direcciones. **No se reproduce el nombre de ninguna organización titular de una dirección**, ni el dominio chileno legítimo que `KJ-16` describe. Difusión libre conservando la atribución y las salvedades de §3. — **CORRECCIÓN DE UNA MEDICIÓN PROPIA del 2026-12-09 (v1.8): el puerto `7193` NO es constante en `Potassium`.** La versión 1.5 lo publicó como «el indicador duradero de la familia» midiendo **28 de 28** sobre una ventana de siete días; sobre el conjunto completo de **489 indicadores** del mismo reportante aparece en **122, el 24,9 %**, y la familia usa **22 puertos distintos**, de los que los cuatro primeros suman el 60,1 %. **Una regla de detección basada sólo en `7193` pierde tres cuartas partes de la familia.** La ventana de siete días es el defecto: la de hoy tiene **17 indicadores** y da el 47 %, la de noviembre tenía 28 y dio el 100 %. Se añaden además dos hallazgos del mismo día: **`SZJL` ha vuelto a `AS150436` Byteplus con 62 de sus 65 direcciones vivas, quince días después de abandonarlo**, con la huella de servicio de familia de proxy confirmada en 7 de 7; y **un TERCER punto de presencia de red de distribución, `CDNEXT-DAL`, con 20 direcciones que NO pertenecen a ninguna de las doce familias que la fuente sigue** —borde de CDN y cero atribución a la vez—, con un **discriminante nuevo que no necesita leer el nombre del rango: la dispersión**, porque un punto de presencia concentra (20 direcciones en 2 `/24`, con una racha de 12) y una flota de instancias alquiladas dispersa (43 direcciones en 43 `/24` distintos, una en cada uno). **CORRECCIÓN DE HIGIENE del 2026-12-06 (v1.7): siete direcciones que este informe publicó con acción «bloqueo por el feed» están dentro de rangos cuyo objeto de registro las identifica como punto de presencia de una red de distribución de contenido** —seis en `CDN77-SGP` y una en `CDN77-SAO`—, y las siete estaban en `ioc_ipv4.txt`, que es una lista de bloqueo. Su acción pasa a **caza y vigilancia, NO bloqueo**. El discriminante que lo destapa es nuevo y barato: **el nombre del ASN decía «Datacamp Limited» y no decía nada; el nombre del OBJETO DE RANGO del registro dice `CDN77-SGP`**. Medido sobre los 37 prefijos que este informe y `CTI-2026-045` publican: **2 prefijos y 7 de 89 direcciones**. Se añade además la medición del 06-12-2026 sobre el feed: **veinte direcciones de mando y control de `Aisuru` en AS14061 nueve meses después de la operación policial que la desarticuló, con el patrón de alojamiento intacto y una de ellas en el mismísimo `/20` que el reportante nombró en marzo**; **161 direcciones de la cadena de mando de un SDK comercial de proxy residencial, el 75 % de los candidatos del día, en dos `/24` perfectamente contiguos de un punto de presencia de CDN en São Paulo y un mes después de que su campaña fuera desarticulada**; **dos direcciones de AWS Global Accelerator, que es anycast compartido**; y **un desfase de 32 días entre la primera observación que declara el feed y la que declara el reportante original**. Difusión libre. Se mantiene PAP:WHITE. Actualizado el 2026-12-01 con tres bloques nuevos de `CXFJ` en tres sistemas autónomos y tres países —veinticuatro indicadores que el índice no tenía—, con la segunda medición del intervalo de diez días entre la avanzadilla y el bloque, que convierte el patrón de `A.10` en predictivo, y con el estado medido de tres disparadores declarados: `I-1` y `I-8` no cumplidos, `I-9` cumplido y sostenido (§A.11, `KJ-17`, §X-1.1). Elaborado con fuentes abiertas y con medición propia sobre una interfaz pública de consulta de telemetría. **La versión 1.5 añade dos cosas que cambian la instrucción regional: el puerto `7193` es constante en las 28 direcciones de `Potassium` que un segundo reportante publica —doce de ellas fuera del feed que este informe usa—, y una de las dos direcciones chilenas de `A.5` tiene HOY el dominio de una empresa chilena legítima resolviendo a ella. El bloqueo por dirección sigue siendo correcto; el bloqueo por nombre sería un error, y una coincidencia en registros anterior al 24-11 a las 02:36 UTC probablemente no sea tráfico de mando y control. El nombre de la empresa no se reproduce.** No contiene telemetría de la organización emisora ni datos de terceros. Difusión libre, conservando la atribución de las fuentes y las salvedades metodológicas de §3. Se mantiene PAP:WHITE para el feed BGP descrito en X-1 y X-2, que es de consumo público y cuyo propósito es precisamente el bloqueo; pero los prefijos OBJETIVO del Anexo A.4 llevan tipo artefacto y NO deben bloquearse bajo ninguna circunstancia: son víctimas, no infraestructura adversaria. A partir de la versión 1.3 el informe contiene además, en A.9, tres direcciones cuya acción permitida es SÓLO VIGILANCIA y expresamente NO bloqueo: una sola fuente las declara mando y control y cuatro fuentes independientes no tienen nada contra ellas (O-3.7). Quien ingiera A.9 como lista de bloqueo estará bloqueando por la palabra de un solo tercero."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-044
## Redes de bots activas: 33 familias, y el 85 % de la infraestructura pertenece a las siete que nunca lanzan un ataque
### Medición propia sobre telemetría en vivo, y un feed BGP defensivo operado desde Chile que ya tiene 176 pares

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-044` |
| Versión | **1.14 — 2027-01-01** *(emisión inicial 1.0 — 2026-11-19)* |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` *(con una excepción expresa: ver `A.4`)* |
| Tipo | Perfil de red de bots |
| Objeto | **No es un perfil de actor.** Es el ecosistema de 33 familias de redes de bots en seguimiento activo, la estructura económica que las separa en dos negocios distintos, y la fuente que permite medirlas |
| Foco regional | **Brasil** como objetivo dominante (80,2 % del flujo medido) · **Chile** como origen de la capacidad defensiva y como alojamiento residual de infraestructura adversaria — **y desde la versión 1.9, como una de TRES regiones comerciales del mismo proveedor entre las que una familia rota su presencia** (`KJ-28`) |
| Horizonte | Estratégico 6–18 meses · táctico días |
| Caducidad | **2027-01-19 (60 días, la más corta de la cartera).** Deliberado: este informe descansa en una medición de un sistema vivo, y sus proporciones envejecen en semanas. `G-2` explica por qué |
| Origen de los datos | **Medición propia** sobre la interfaz pública de consulta de `botnet.cl` (573 direcciones de mando y control, 2.500 eventos de ataque en una ventana de 97 minutos, 33 familias consultadas una a una, contadores acumulados verificados), **más seis fuentes externas independientes** para corroboración |
| Paquete legible por máquina | Las tablas `cti:ioc` del Anexo A alimentan `ioc_index.csv`. **Advertencia de higiene central de este informe, y es la inversa de la de `CTI-2026-040`:** las direcciones de mando y control de `A.2` y `A.3` llevan tipo `ipv4` y **sí** entran en los agregados planos, porque son infraestructura adversaria confirmada por la fuente; pero **los prefijos y los ASN objetivo de `A.4` llevan tipo `artefacto` y `asn` precisamente para que no entren**, porque son **redes víctima de operadores brasileños legítimos**. Una ingesta ingenua de esta fuente bloquearía a los atacados |
| Autor | Célula CTI |

<!-- cti:note type="warn" -->

> ⚠ **Lea esto antes de usar cualquier dato de este informe.** Este expediente
> mide un **sistema vivo** a través de la interfaz de consulta de un tercero.
> Eso le da una virtud que la cartera no tenía —datos primarios propios, no
> relato de proveedor— y tres defectos que no se pueden eliminar:
>
> 1. **Todo lo que medimos lo medimos a través de los ojos de otro.** No
>    tenemos sensores. Si `botnet.cl` no ve una familia, para este informe esa
>    familia no existe. Las 33 familias son **las 33 que esa fuente sigue**, no
>    las que hay.
> 2. **Las proporciones son de una ventana corta.** El flujo en vivo que
>    sostiene `KJ-1` y `KJ-5` son **97 minutos del 19 de noviembre de 2026**.
>    Una ventana de 97 minutos no es una medida del año. Se declara en cada
>    cifra y se trata en `G-2`.
> 3. **Y una de las conclusiones más llamativas puede ser un artefacto de
>    clasificación y no un hecho del mundo.** `KJ-9` —cero solapamiento de
>    infraestructura entre 33 familias— tiene dos lecturas incompatibles y
>    **este informe no puede decidir entre ellas**. Está escrito como pregunta,
>    no como hallazgo.

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** **Los objetivos están en la región y la infraestructura que los ataca no.** En una ventana en vivo de 97 minutos del 19-11-2026 (2.500 eventos únicos, medición propia), **el 80,2 % de los ataques observados tuvo por objetivo redes brasileñas** —2.006 de 2.500— y el resto se repartió entre Estados Unidos (9,4 %), China (6,9 %) y Qatar (1,8 %). Pero de las **573 direcciones de mando y control** que la fuente publicaba en el mismo momento, **sólo 12 están en Latinoamérica: el 2,1 %** —once en Brasil y una en Chile—, frente al 56,4 % en Estados Unidos, el 13,6 % en Singapur y el 9,4 % en Países Bajos. Valoramos **casi con certeza** *(≥99 %)* que esta asimetría sea real y no un artefacto de la fuente, porque es consistente en los dos conjuntos de datos, medidos por vías distintas. **Confianza: alta para la asimetría; moderada para las proporciones exactas**, que dependen de la ventana — **aunque en la versión 1.1 una segunda ventana independiente las sostuvo**: 572 eventos entre las 15:11 y las 15:31 dieron **Brasil al 76,9 %**, a 3,3 puntos de la primera medición (§O-3.5). *Consecuencia práctica:* **bloquear por geografía no sirve de nada aquí**, y el nodo infectado que genera el tráfico no está donde está el C2 ni donde está la víctima.

**KJ-2.** **El hallazgo central, y no lo esperábamos: el 85 % de la infraestructura de mando y control pertenece a las siete familias que no lanzan un solo ataque.** De las 572 direcciones atribuidas a una familia, **487 son de `CXFJ` (215), `Aigogo` (134), `LinkFog` (46), `SZJL` (46), `Hotota` (24), `Aisuru-Proxy` (13) y `Titan` (9)** — todas ellas **módulos de proxy residencial**, casi todos para Android, y **ninguna con un solo evento de ataque registrado**. Las familias ruidosas apenas tienen infraestructura: `Cereal2`, con 395.887 eventos acumulados, tiene **cero** direcciones vivas; `Liso`, la más activa de todas, tiene **diecisiete**. Valoramos **muy probable** *(80–95 %)* que esto refleje una diferencia estructural de modelo de negocio y no un sesgo de la colección. **Confianza: alta, y reforzada por una comprobación posterior que no esperábamos poder hacer:** los dos negocios **no comparten ni un bloque de direcciones**. De los 206 bloques `/24` que aloja esta infraestructura, **144 alojan familias de proxy, 62 alojan familias de DDoS y ninguno aloja las dos clases**; y a nivel de sistema autónomo, de los 57 ASN implicados **sólo 4 son usados por ambas**. **Dos huellas de alojamiento físicamente disjuntas son difíciles de explicar como un artefacto de etiquetado** (§O-3.4). **Recomputado el 22-11-2026, el reparto no sólo se mantiene: se acentúa** *(añadido en la versión 1.3)*. Sobre las 625 direcciones de hoy, **556 —el 89,0 %— pertenecen a las siete familias de proxy** frente al 85 % del 19-11, y el crecimiento viene casi entero de la migración de `SZJL` (`KJ-11`, `O-3.6`). **Y la separación se verificó además por una vía que no pasa por el clasificador de la fuente** (`KJ-12`, `O-3.7`), que es lo que rebaja `H-2`. *La lectura que importa:* **el recuento de mando y control no mide agresividad, mide modelo de negocio.** Un proxy residencial vende disponibilidad y necesita infraestructura estable y numerosa; una red de bots de DDoS necesita un punto de control desechable. **Quien priorice por número de direcciones priorizará exactamente al revés de lo que cree.**

**KJ-3.** **Tres familias de treinta y tres concentran el 90 % de toda la actividad registrada.** Los contadores acumulados —que verificamos que son recuentos reales de eventos y no identificadores con huecos (§O-3.2)— dan `Liso` 444.692, `Cereal2` 395.887 y `Potassium` 304.258: **1.144.837 eventos de un total aproximado de 1.269.333**, el 90,2 %. Las treinta familias restantes se reparten el 9,8 %, y **dieciséis de ellas no superan los 200 eventos en toda su historia registrada**. Valoramos **casi con certeza** *(≥99 %)* la concentración. **Confianza: alta.** *Consecuencia:* un programa de defensa que trate las 33 familias con igual atención gastará el 90 % de su esfuerzo en el 10 % del problema. **Es el mismo error de encuadre que `CTI-2026-042` encontró en un requisito de extorsión**, y aquí aparece en una lista de proveedor.

**KJ-4.** **El objetivo no es «Brasil»: son los proveedores de fibra pequeños y regionales de Brasil, y eso está corroborado por una fuente independiente nueve meses antes de nuestra medición.** En nuestra ventana, los veinte ASN más golpeados incluyen diecisiete operadores brasileños regionales —`Halver LTDA` (`AS274564`) con 550 eventos, `EGR NET`, `Speednet`, `GD NET`, `INETVIP`, `PARAOPEBANET`, `Fullnet`, `GOX`, `BHNET`, `YAS`, `Livenet`, `UNIVERSO FIBER`— y **ningún operador nacional brasileño**. A10 Networks midió lo mismo en febrero de 2026: **17.527 ataques en una semana en Brasil con cerca del 99 % concentrado en cinco ISP regionales de fibra**, dejando intactos a los grandes. Valoramos **muy probable** *(80–95 %)* que el patrón sea estable y de nueve meses de duración como mínimo. **Confianza: alta** — dos mediciones independientes, con métodos distintos, coinciden. *Por qué pasa:* `E-2.1` sostiene que es una elección de **eficiencia**, no de ideología.

**KJ-5.** **La forma del ataque derrota a la mitigación que funciona en escala humana: la mediana de duración es de cinco segundos.** De los 2.500 eventos medidos, **1.979 duraron 5 segundos** y 505 duraron 60; y el 23,2 % de los segundos observados contienen **dos o más ataques simultáneos**, con un máximo de **once eventos en un mismo segundo contra seis prefijos distintos del mismo operador**. A10 describió el mismo patrón en marzo de 2026 sobre 498.163 ataques —ráfagas cortas y repetidas contra múltiples subredes— y lo atribuyó a un servicio de alquiler o a un módulo que ejecuta un bucle configurado. Valoramos **muy probable** *(80–95 %)* que la ráfaga corta sea el modo normal de operación y no una excepción. **Confianza: alta, y reforzada en la versión 1.1**: la ventana independiente dio los pulsos de cinco segundos en el **82,4 %** de los eventos de `Liso`, frente al 79,2 % de la primera (§O-3.5). *Consecuencia operativa, y es la más importante del informe para un operador:* **un procedimiento que exige que una persona vea una alerta, confirme y active el desvío nunca llegará a tiempo.** Cinco segundos es menos que el tiempo de carga de un panel.

**KJ-6.** **Existe un activo defensivo regional, gratuito, ya desplegado y operado desde Chile, y nuestra medición actualiza la cifra que su operador publica.** `botnet.cl` ofrece un **feed BGP de blackhole** que anuncia una ruta `/32` por cada dirección de mando y control, con la comunidad `65535:666` (RFC 7999) y comunidades informativas de familia, antigüedad y fuente; con dos puntos de presencia —Chile y São Paulo—, sesión eBGP multisalto de sólo conexión, y plantillas de configuración publicadas para MikroTik, Juniper, Huawei y Cisco. En una charla de **NANOG 98** atribuida a Rodrigo Peña, de Bitred Group SpA, se afirmaba **«más de 100 ISP suscritos en dos meses»**; la interfaz pública declaraba el 19-11-2026 **176 pares establecidos distintos** en siete países, **71,6 % brasileños, 12,5 % chilenos y 11,4 % argentinos**. Valoramos **casi con certeza** *(≥99 %)* que el servicio exista y funcione como se describe, y **probable** *(55–80 %)* que la cifra de 176 sea de pares reales y no de intentos. **Confianza: alta para la existencia; moderada para la cifra.** *Y la observación incómoda:* **Brasil es a la vez el más atacado y el más defendido**; Chile, con 22 pares, está defendido muy por encima de su exposición medida.

**KJ-7.** **La infraestructura adversaria está concentrada en muy pocos proveedores de alojamiento, y eso la hace atacable por una vía que no es técnica.** De las 573 direcciones, **147 —el 25,7 %— están en un solo sistema autónomo**: `AS62610`, Zenlayer. Los cinco primeros concentran **322, el 56,2 %**: Zenlayer (147), GoCodeIT (58), Alibaba US Technology (45), Tube-Hosting (42) y CDS Global Cloud (30). Y hay **58 ASN distintos en total**, lo que significa que la mitad de todo el problema cabe en cinco interlocutores. Valoramos **casi con certeza** *(≥99 %)* la concentración medida. **Confianza: alta.** *Consecuencia:* la palanca de mayor rendimiento no es un bloqueo, es **una notificación de abuso bien documentada a cinco proveedores**; y, para quien tenga capacidad de política, la misma concentración que `CTI-2026-018` encontró en el abuso de dominios. **Remedición del 22-11-2026, y la estructura se mantiene pero los nombres cambian** *(añadido en la versión 1.3)*: sobre 625 direcciones, los cinco primeros son ahora Zenlayer (163), **`AS150436` Byteplus Pte. Ltd. (92), que el 19-11 no aparecía en el conjunto**, GoCodeIT (63), Tube-Hosting (43) y **DigitalOcean (32), que entra desde el eje de DDoS y no desde el de proxy** — **393 direcciones, el 62,9 %**, casi siete puntos más concentrado que el 56,2 % inicial. **Alibaba US Technology cae de 45 a 29** y sale de los cinco primeros. **La concentración no se ha disuelto: se ha reordenado en tres días**, y `O-3.6` explica por qué, que es lo que hace a este juicio menos tranquilizador de lo que parece. **Tercera remedición, 24-11-2026** *(añadida en la versión 1.4)*: el conjunto baja de **625 a 524 direcciones** —**101 menos, un 16,2 %, en dos días**— y **`AS150436` Byteplus, que el 22-11 era el segundo concentrador con 92 direcciones, hoy no tiene ninguna**. Los cinco primeros son Zenlayer (160), GoCodeIT (63), Tube-Hosting (43), DigitalOcean (34) y CDS Global Cloud (30): **330 de 524, el 63,0 %**, prácticamente la misma proporción que el 62,9 % de hace dos días **con un concentrador distinto dentro**. En paralelo, **`SZJL` cae de 115 direcciones a 3**. La estructura de concentración es, por tanto, **estable en forma e inestable en nombres a escala de días**, lo que confirma la reformulación de `I-6`: la métrica útil es el recuento vivo por familia, no el vaciado de un bloque.

**KJ-8.** **`Cereal2` enmudeció el 30 de octubre de 2026 tras 395.887 eventos y se quedó sin infraestructura, y el contexto sugiere que fue intervención y no abandono.** Su último evento registrado es del **2026-10-30 a las 11:02 UTC**; hoy tiene **cero direcciones de mando y control** vivas en el feed. En el mismo período, Cloudflare asocia una **acción policial de principios de 2026 contra cuatro grandes redes de bots de internet de las cosas —Aisuru, KimWolf, JackSkid y Mossad—** a una caída de los ataques por encima de 1 Tbps de 805 en el segundo trimestre a 251 en el tercero. Y nuestra propia medición es consistente: **`Aisuru-DDoS` tiene sólo 792 eventos acumulados**, una cifra ridícula para la red de bots a la que se atribuye el récord mundial de 31,4 Tbps. Valoramos **aproximadamente igual de probable** *(40–60 %)* que el silencio de `Cereal2` sea consecuencia directa de una acción externa, frente a una migración de marca. **Confianza: baja** — es una correlación temporal y nada más, y se consigna así expresamente. *Y la advertencia de la cartera:* `CTI-2026-040` y `CTI-2026-042` documentan cuatro casos en que **la marca se apaga y la capacidad sigue**. **El silencio de una familia no es su final; es el momento de buscar a la sucesora.**

**KJ-9.** **Ninguna de las 572 direcciones es compartida por dos familias, pero doce bloques `/24` sí lo son — y esa diferencia de granularidad es el hallazgo.** A nivel de dirección, el solapamiento es **cero**, lo que es llamativo porque **la propia documentación de la fuente prevé el caso** —«una dirección asociada a varias familias lleva todas las comunidades de familia que correspondan»— y no ocurre nunca; eso deja abiertas dos lecturas, **(a)** compartimentación real o **(b)** un clasificador que asigna una sola familia por dirección, y **la ambigüedad a ese nivel sigue sin resolverse** (`G-1`). **Pero al subir a granularidad de bloque, la medida sí dice algo:** de 206 bloques `/24`, **doce (5,8 %) alojan más de una familia**, y el reparto no es aleatorio: **once de los doce están en un mismo sistema autónomo, `AS62610`**, y los doce enfrentan siempre familias **del mismo negocio**. Dos emparejamientos destacan: **`Hotota` y `LinkFog` comparten seis bloques distintos** —el vínculo más fuerte entre dos familias que este informe puede ofrecer—, y **`Aisuru-DDoS` y `Eclipse` comparten uno** (`141.98.10.0/24`). Valoramos **probable** *(55–80 %)* que la coincidencia repetida de `Hotota` y `LinkFog` en seis bloques indique **un operador o un proveedor de alojamiento común**, y **poco probable** *(20–45 %)* que sea casualidad de un proveedor grande. **Confianza: moderada.** *Y la consecuencia de método:* **el solapamiento a nivel de `/32` no existe, pero el de `/24` sí y es medible — de modo que la unidad de análisis correcta en esta fuente es el bloque, no la dirección.*** **Y una corrección de la versión 1.3 que afecta a la mitad de este juicio:** `Eclipse` **ya no tiene ninguna dirección viva** en la fuente, y `141.98.10.0/24` aloja hoy **cinco direcciones que son todas de `Aisuru-DDoS`**. El **único solapamiento entre dos familias de DDoS deja de ser observable**, de modo que la conjetura de §O-3.4 sobre `Eclipse` como herramienta o prueba del mismo entorno **pierde su base observacional**: se conserva por trazabilidad, se degrada a conjetura histórica y pasa a `G-12`. **El vínculo `Hotota`↔`LinkFog` en seis bloques, que es la parte fuerte de este juicio, no está afectado.**

**KJ-10.** **Y el hallazgo metodológico, que es el que se transfiere a otros expedientes: la interfaz de esta fuente tiene un comportamiento por omisión que produce una conclusión falsa, y lo tuvimos delante.** La consulta de eventos **sin parámetros** devuelve, en silencio y sin aviso, **sólo los de `Cereal2`** —una familia muda desde el 30 de octubre— con su histórico congelado. Nuestra primera recolección fueron 1.400 eventos que parecían el flujo general y eran todos de esa familia: habríamos concluido que **`Cereal2` es el 100 % de la actividad** y que **su objetivo principal es un proveedor de alojamiento estadounidense**, dos afirmaciones falsas. El error se detectó porque la portada mostraba a `Liso` atacando en ese mismo minuto y los datos decían otra cosa. Valoramos **casi con certeza** *(≥99 %)* el comportamiento, verificado con cuatro consultas de control (§O-2.2). **Confianza: alta** —es reproducible a voluntad contra la interfaz, y se reprodujo— *(declaración añadida en la versión 1.3: las versiones 1.0 a 1.2 omitían la confianza de este juicio)*. *La lección, que es la de `O-2.2` de `CTI-2026-037` aplicada a una fuente automatizada:* **cuando los datos forman una historia limpia, hay que preguntarse qué pregunta se ha hecho realmente**, y el `Anexo D` da los cinco controles que lo comprueban en diez minutos.

**KJ-11.** **`SZJL` no perdió infraestructura cuando su proveedor principal se vació: la trasladó entera a otro proveedor en un solo día, y eso mide lo que vale la palanca de `E-5.6`.** Entre el 19 y el 22 de noviembre de 2026, `AS45102` —Alibaba (US) Technology— **cayó de 45 a 29 direcciones**, y su bloque `43.117.72.0/24`, que `A.2` publica como el pivote de caza de mayor densidad del expediente, **cayó de 43 a 20: un 53 %**. La lectura cómoda era una notificación de abuso eficaz. **No lo es:** el 21-11-2026 aparecieron de golpe **92 direcciones en `AS150436`, Byteplus Pte. Ltd. (Singapur), todas con la misma fecha de primera observación**, repartidas en cuatro bloques y concentradas en dos —`101.47.51.0/24` con 69 y `101.47.50.0/24` con 21—, y **las 92 pertenecen a `SZJL`**. La familia pasó de 46 a 115 direcciones: **no se replegó, se multiplicó por 2,5 mientras abandonaba el proveedor anterior.** Valoramos **muy probable** *(80–95 %)* que se trate de una migración deliberada de alojamiento y no de dos hechos independientes, porque las 92 direcciones comparten familia, fecha de alta y dos bloques contiguos. **Confianza: alta** para la medición —es reproducible contra la fuente—, **moderada** para la causa, que no está documentada por nadie. *Consecuencia, y es incómoda para `E-5.6`:* **el tiempo de reconstitución de este operador es de un día y el coste de cambiar de proveedor es, para él, casi nulo.** Una notificación de abuso que tarda semanas en tramitarse compite contra un adversario que rehace su huella en veinticuatro horas. **La notificación sigue valiendo, pero su rendimiento hay que medirlo en direcciones retiradas y no en bloques vaciados**, porque un bloque vaciado puede significar que el operador se ha ido a otro sitio más grande. **Esto cumple el disparador `I-6` con el resultado contrario al que `I-6` esperaba.**

**KJ-12.** **La separación entre los dos negocios se sostiene por una segunda vía independiente que no pasa por el clasificador de la fuente: la huella de servicio observada desde fuera.** `KJ-2` apoyaba la separación en que los dos negocios no comparten ni un bloque `/24`, y `H-2` planteaba que todo podía ser un sesgo del clasificador de binarios de la fuente. **El 22-11-2026 se comprobó por una vía que no depende ni del clasificador ni del bloque:** se consultó la huella de puertos y de banderas de servicio de **27 direcciones en Shodan** —tres por familia, seis familias de proxy y tres de DDoS—. El resultado separa las dos clases limpiamente: **ninguna de las nueve direcciones de las tres familias de DDoS** (`Liso`, `Potassium`, `SixSayven`) **lleva la etiqueta `proxy` ni expone un reto de autenticación de proxy**, y todas presentan el perfil de un servidor corriente (22, 80, 443) o de un dispositivo doméstico (23, 554, 4567); mientras que **once de las dieciocho direcciones de familias de proxy sí llevan la etiqueta `proxy`**, y tres familias exponen además el patrón que las identifica: **un abanico de puertos consecutivos, cada uno respondiendo `407 Proxy Authentication Required` con un reino de autenticación propio** — `CXFJ` en 12337–12406 con reino `Proxy`, `Aigogo` en 10000–10xxx con reino `proxy`, `Titan` en 8888–51001 con reino `Restricted`. Valoramos **probable** *(55–80 %)* que la huella de servicio sea un discriminante utilizable de las dos clases, con la salvedad de que **27 direcciones de 625 son una muestra pequeña y elegida por conveniencia** (`G-12`). **Confianza: moderada.** *Lo que esto hace con `H-2`:* una etiqueta de Shodan y un reino de autenticación HTTP **no los produce el clasificador de binarios de `botnet.cl`**, de modo que la coincidencia entre dos medidas independientes **baja `H-2` de «posibilidad real» a «poco probable»**, y lo hace sin necesidad del correo al operador que `G-1` pedía. *Y la consecuencia de método, que es la que se transfiere:* **cuando una fuente única clasifica, la verificación no tiene que ser una segunda fuente de inteligencia: puede ser una medición directa de la infraestructura que la fuente nombra.**

**KJ-13 (nuevo en v1.4).** **Lo residual en Chile no es el prefijo: es la dirección individual. El mismo `/19` de Santiago ha alojado mando y control de dos familias distintas en seis días.** La versión 1.0 publicó `64.176.16.182` como **la única** dirección chilena de 573, de `Liso`, con vida inferior a un día, y concluyó que la historia regional estaba en los objetivos y no en la infraestructura. **El 24-11-2026 aparecen dos direcciones chilenas más —`64.176.21.112` y `64.176.22.37`, ambas de `Potassium`—, y las tres están en el mismo prefijo: `64.176.0.0/19`.** La ubicación **no** viene del `country` del registro regional, que para todo el `/15` dice Estados Unidos porque describe a la empresa titular, sino del **geofeed RFC 8805 que el propio operador publica** y que asigna ese `/19` a `CL-RM, Santiago` —leído el 24-11-2026 a las 10:00 UTC, medición propia—. Valoramos **muy probable** *(80–95 %)* que la reaparición en el mismo `/19` refleje la región comercial del proveedor como punto de aprovisionamiento recurrente y no una coincidencia. **Confianza: moderada** —son tres direcciones en tres observaciones—. *Y lo que cambia en la práctica:* `Potassium` es, por la matriz de capacidades de la propia fuente y por la clasificación de `KJ-12`, **una familia de DDoS con ejecución remota de código**, no un nodo de proxy; de modo que **el objeto a vigilar en Chile pasa de ser una dirección caducada a ser un prefijo activo** (`A.5`), y la pregunta para un operador local deja de ser «¿tengo esta IP en mis registros?» para pasar a «¿tengo tráfico hacia este `/19`?».

**KJ-14 (nuevo en v1.4).** **La familia con más infraestructura del ecosistema ya no es ninguna de las tres que concentran la actividad, y aprovisionó dieciséis direcciones en un bloque nuevo en seis horas.** Medición propia del 24-11-2026: de las 524 direcciones vivas, **`CXFJ` tiene 230 —el 43,9 %—**, seguida de `Aigogo` con 138 (26,3 %) y `LinkFog` con 45; las tres familias que `KJ-3` identifica como el 90,2 % de los **eventos** —`Liso`, `Cereal2`, `Potassium`— suman hoy **36 direcciones, el 6,9 %**. Y **dieciséis de las direcciones de `CXFJ` entraron el 23-11-2026 entre las 09:53 y las 15:58 UTC en un solo `/24`**, `154.81.157.0/24` de `AS17497`, donde una diecisieteava llevaba desde el 13-11. Valoramos **casi con certeza** *(≥99 %)* el reparto medido, y **probable** *(55–80 %)* que el aprovisionamiento en seis horas sea una sola operación de despliegue. **Confianza: alta para el recuento; moderada para la interpretación.** *Consecuencia de encuadre, que es la misma advertencia de `KJ-3` por el otro lado:* **el que más ataca y el que más infraestructura tiene no son el mismo**, y un inventario de infraestructura ordenado por actividad de DDoS deja fuera al 93,1 % de las direcciones vivas. *Y consecuencia de método:* **un concentrador que entra completo en una jornada aparece una sola vez en un delta diario**, de modo que este hallazgo no lo da el parte: lo da la remedición de los agregados contra la fuente, que es lo que la versión 1.3 ya había aprendido.

**KJ-15 (nuevo en v1.5).** **El indicador duradero de `Potassium` no es ninguna de sus direcciones: es un puerto, y el inventario de esta cartera se queda corto en un 43 % para esa familia.** Medido el 24-11-2026 sobre el lote de siete días de ThreatFox —15.160 indicadores—: la familia aparece con **45 entradas en 28 direcciones distintas, y las 28 escuchan en el puerto `7193`**, con nueve puertos secundarios que varían por anfitrión (`15987`, `23789`, `27651`, `32876`, `38429`, `42061`, `50792`, `54123`). **Doce de esas 28 direcciones no están en el feed de `botnet.cl`** que este informe usa como fuente principal. Valoramos **casi con certeza** *(≥99 %)* las mediciones y **muy probable** *(80–95 %)* que `7193` sea el puerto de escucha por omisión de la familia y no una coincidencia de 28 anfitriones. **Confianza: alta.** *Base:* medición propia sobre la API del segundo reportante, reproducible (`Anexo F`). ⚠ *Y la acotación que la compuerta `N6` obliga a escribir:* ese reportante es **Nokia Deepfield**, la organización cuyo análisis de binario ya cita `CTI-2026-045`; es **un sensor independiente del feed chileno**, no una organización independiente de todo lo que esta cartera cita, y el grado de evidencia que aporta se mide en consecuencia. *Consecuencias, y son dos:* **(a)** para esta familia **el pivote de caza correcto es `puerto 7193` sobre cualquier dirección**, no la lista de direcciones, que rota; **(b)** el recuento de 524 direcciones vivas de `KJ-7` es **un suelo y no un techo**, porque una segunda fuente independiente conoce doce direcciones de una sola familia que la primera no tiene. *Y un dato de higiene de nombres:* en ese mismo lote, las etiquetas `potassium` y `woof` coocurren en **45 de 45** indicadores, y `jackskid` y `rctea` en **25 de 25**, siempre del mismo reportante — de modo que el segundo nombre de cada par es **un alias del reportante y no una familia distinta** (`CTI-2026-045` `KJ-15`).

**KJ-16 (nuevo en v1.5).** **Una de las dos direcciones chilenas que este informe publica como indicador de bloqueo tiene hoy el dominio de una empresa chilena legítima resolviendo a ella, y eso cambia tres instrucciones a la vez.** Medido el 24-11-2026: `64.176.21.112` —`Potassium`, publicada en `A.5`— es el destino actual de un dominio `.cl` cuyo titular es una empresa chilena **sin relación aparente con el adversario**; el histórico del escáner de servicios muestra que esa misma dirección servía el sitio web de esa empresa con su propio certificado hasta el **21-10** y `nginx` hasta el **10-11**, y el DNS pasivo registra **cuatro nombres distintos apuntando a ella en tres meses, dos de ellos `.cl`**. La dirección es hoy mando y control: el feed la ve desde el 24-11 a las 02:36 y el segundo reportante la publica con dos puertos de escucha. Los puertos `80` y `443` **no responden** (medido a las 21:0x UTC del 24-11). Valoramos **casi con certeza** *(≥99 %)* las observaciones y **muy probable** *(80–95 %)* que se trate de **una dirección de nube reciclada con un registro DNS que su antiguo inquilino dejó colgando**, frente a **poco probable** *(15–40 %)* que sea una máquina de la empresa comprometida: el servicio web desapareció antes de que apareciera el mando y control, y el prefijo rota inquilinos cada pocas semanas. **Confianza: moderada** — no se ha preguntado a la empresa y no se va a preguntar desde aquí. *Las tres instrucciones que cambian:*

1. **El bloqueo por dirección sigue siendo correcto** —es mando y control hoy— **pero un bloqueo por nombre de dominio sería un error**: alcanzaría a un tercero legítimo sin tocar al adversario.
2. **Una coincidencia en registros de flujo contra `64.176.21.112` anterior al 24-11-2026 02:36 UTC no es evidencia de mando y control**: lo más probable es que sea un usuario visitando un sitio web chileno legítimo. **Toda caza contra esta dirección tiene que llevar su ventana temporal**, igual que `CTI-2026-046` `O-3.1` exige la base de conteo en cualquier cifra de ventana corta.
3. **El nombre de la empresa y su dominio no se reproducen.** No ha confirmado nada, no es claramente víctima de nada, y publicarlo la señalaría de por vida en un documento `TLP:CLEAR`. **Se renuncia a la precisión y se dice que se renuncia**, con el precedente de `CTI-2026-049` y `CTI-2026-059`; quien necesite el nombre lo obtiene en un comando contra el histórico de certificados del `443` de esa dirección, y el `Anexo F` lo da.

*Y la lección que se transfiere a cualquier indicador de nube:* **antes de publicar una dirección de un proveedor de nube como indicador de bloqueo hay que mirar qué nombres apuntan a ella**, porque la dirección es del proveedor y la reputación que arrastra puede ser de otro (`Anexo D`, control 8).

**KJ-17 (nuevo en v1.6).** **`CXFJ` ha aprovisionado tres bloques nuevos en tres sistemas autónomos y tres países, y el patrón «avanzadilla y bloque» de `A.10` se ha repetido con el mismo intervalo de diez días: ahora es predictivo.** Medición propia del 01-12-2026 sobre el feed, con atribución de familia dirección a dirección: **`15.204.3.48–59`** —doce direcciones **perfectamente consecutivas**, `AS16276` OVH, **las doce con alta el 13-11 y las doce vivas diecinueve días después**—, **`152.233.68.132–137`** —seis consecutivas, `AS60068` Datacamp, también todas del 13-11— y **`178.107.58.58–62`** —cinco consecutivas, `AS204044` Packet Star, **las cinco con alta hoy, 01-12**, en un `/24` donde `178.107.58.162` llevaba desde el **21-11**—. **Ese último es el hallazgo: diez días entre la avanzadilla y el bloque, exactamente los mismos diez días que separaron a `154.81.157.73` (13-11) de las dieciséis de `154.81.157.0/24` (23-11)** (`A.10`). Valoramos **probable** *(55–80 %)* que una dirección aislada de esta familia en un `/24` sin presencia previa anticipe el aprovisionamiento del bloque en una o dos semanas. **Confianza: moderada** — son **dos** repeticiones del mismo intervalo, que es un patrón y no todavía una serie. *Y la medida que corrige una lectura fácil:* esta familia **ha bajado de 230 direcciones el 24-11 a 206 hoy** mientras el ecosistema subía de 524 a 535. **No es declive: es rotación** —pierde direcciones por un lado y aprovisiona bloques por otro—, que es la misma lección que `I-6` obligó a aprender con `SZJL` (`O-3.6`). **Lo que hay que vigilar es el recuento total de la familia, no el de un bloque ni el de un ASN** (`A.11`).


---

**KJ-18 (nuevo en v1.7).** **Siete direcciones que este expediente publicó como bloqueables están dentro de puntos de presencia de una red de distribución de contenido, y el nombre del sistema autónomo no lo decía.** Las seis de `152.233.68.132` a `.137`, publicadas el 01-12-2026 en `A.11` como mando y control de `CXFJ` con acción «bloqueo por el feed», están en un rango cuyo objeto de registro se llama **`CDN77-SGP`**; y `79.127.208.195` está en **`CDN77-SAO`**. Las siete figuraban en `ioc_ipv4.txt`, **que es una lista de bloqueo**, y las seis siguen vivas en el feed. El dato que lo destapa no es el nombre del sistema autónomo —«Datacamp Limited», que no dice nada— sino **el nombre del objeto de rango del registro, que dice CDN y dice la ciudad**. Medido sobre los 37 prefijos que este informe y `CTI-2026-045` publican como `ipv4`: **2 prefijos afectados y 7 direcciones de 89, el 7,9 %**. Valoramos **casi con certeza** *(≥99 %)* que los rangos estén así registrados, porque es consulta pública y reproducible, y **probable** *(55–80 %)* que las direcciones sean borde de CDN y no servidor dedicado del adversario: el mismo proveedor vende las dos cosas y el nombre del rango es indicio fuerte, no prueba. **Confianza: alta para el registro, moderada para el uso.** *Base:* §O-3.10, consulta RDAP del 06-12-2026 prefijo a prefijo. *Consecuencia, y es inmediata:* **la acción permitida de las siete baja a caza y vigilancia y salen del agregado de bloqueo**, porque bloquear un borde de CDN corta a terceros ajenos al caso; y la regla general que queda es **leer el nombre del objeto de rango, no el del sistema autónomo**, antes de marcar una dirección como bloqueable.

**KJ-19 (nuevo en v1.7).** **`Aisuru` tiene veinte direcciones de mando y control nuevas en el mismo proveedor nueve meses después de la operación policial que la desarticuló, y su patrón de alojamiento no ha cambiado en nada medible.** El 05-12-2026 aparecen **veinte direcciones** atribuidas a `Aisuru` con confianza 100, **las veinte en AS14061**, reportadas por el equipo de respuesta de un fabricante de red. Ese mismo reportante publicó en **marzo de 2026** —antes de la operación— **42 direcciones de `Aisuru` y 57 de `Kimwolf` en ese mismo AS14061**, y describió su patrón: coubicación en `/20` en seis casos y **ningún solapamiento de `/24`**. Reproducido sobre las veinte de hoy: **veinte `/24` distintos, cero solapamiento** —el patrón se mantiene exacto— y **un caso de coubicación en `/20`**; y **`206.189.106.9` cae dentro de `206.189.96.0/20`, que es literalmente el `/20` que aquel informe puso como ejemplo**. Valoramos **casi con certeza** *(≥99 %)* las veinte direcciones y la reproducción del patrón, y **probable** *(55–80 %)* que se trate de reconstitución de la misma operación y no de una familia homónima. **Confianza: alta para la medición, moderada para la lectura — y hay que decir por qué: el reportante de hoy y el de marzo son el MISMO, de modo que esto no es corroboración independiente sino la misma regla medida dos veces**, que es lo que hace válida la comparación y lo que impide usarla como confirmación. *Base:* §O-3.10, feed del 06-12-2026 cruzado con el informe del reportante de marzo de 2026. *Consecuencia:* **neutralizar casi mil servidores de mando y control no cambió la elección de proveedor ni la forma de repartir las direcciones**, y por una sola fuente las veinte van a `A.12` con acción de **vigilancia y NO bloqueo**, por la misma razón que las tres de `A.9`.

**KJ-20 (nuevo en v1.7).** **Tres cuartas partes de los candidatos a indicador de la jornada son la cadena de mando de un SDK comercial de proxy residencial, están en dos rangos contiguos de un punto de presencia de CDN en São Paulo, y su campaña fue desarticulada un mes antes.** De 212 candidatos nuevos del feed, **161 —el 75,5 %— son direcciones de AS212238 en `152.233.84.1` a `.101` y `95.177.96.193` a `.251`: dos tramos **perfectamente consecutivos y sin un hueco**, los dos registrados como **`CDNEXT-SAO`**. Un reportante las etiqueta `AppSalt` y `honeygain` en los puertos 5000 y 5001, y el análisis que un grupo de inteligencia de proveedor publicó el **02-11-2026** dice literalmente que *«AppSalt SDK is the residential proxy SDK owned by Honeygain, which is in turn owned by Oxylabs»* y describe la desarticulación de la red que lo distribuía en **más de 1,3 millones de decodificadores de televisión**. Ese análisis **no publica estas direcciones** y no menciona Brasil ni CDN. Valoramos **casi con certeza** *(≥99 %)* la contigüidad, el registro de los dos rangos y la cita, y **muy probable** *(80–95 %)* que sean pasarelas de proxy de un servicio comercial y no servidores de un adversario, por el nombre del rango, por la etiqueta de producto y porque el propio análisis dice que el servidor puede actualizar la lista de pasarelas. **Confianza: alta.** *Base:* §O-3.10. *Consecuencia, y es la de `R4` llevada al extremo:* **ninguna de las 161 es ingerible como dirección individual** —bloquearlas corta un punto de presencia de CDN que sirve a terceros en Brasil—, de modo que **el recuento de 212 candidatos del día se queda en unas cincuenta**, y la lectura de fondo sostiene `KJ-12` y §E-3: lo que más infraestructura ocupa en este ecosistema sigue siendo **el negocio de proxy, que aquí tiene dueño, marca y matriz conocidos**.

**KJ-21 (nuevo en v1.7).** **La fecha de primera observación que publica el feed es la suya propia, no la del ecosistema, y el desfase medido es de 32 días.** Las 161 direcciones de `KJ-20` figuran en el feed con primera observación el **04-12-2026 a las 19:25:59**, y el reportante original las publicó con primera observación el **02-11-2026**: **treinta y dos días**, que es además el día exacto en que se publicó el análisis de la desarticulación. Valoramos **casi con certeza** *(≥99 %)* el desfase, porque son dos marcas de tiempo publicadas y comparables, y **muy probable** *(80–95 %)* que el campo del feed sea un sello de ingesta propia y no una observación del ecosistema. **Confianza: alta.** *Base:* §O-3.10. *Consecuencia de método:* **una dirección que el parte diario presenta como «primera observación de hoy» puede llevar un mes documentada por otro**, de modo que esa fecha sirve para medir nuestra colección y **no** para fechar al adversario —es el quinto instrumento de fechado de la cartera y el primero que mide al sensor en vez de al objetivo—. Y el corolario incómodo: **presencia en el feed no es operación**, porque estas 161 entraron en él después de que su campaña fuera desarticulada.

**KJ-22 (nuevo en v1.8). CORRIGE `KJ-15`.** **El puerto `7193` no es constante en `Potassium`: es el más frecuente de veintidós, con el 24,9 %.** La versión 1.5 midió **28 de 28** sobre una ventana de siete días del mismo reportante y lo publicó como «el indicador duradero de la familia». Medido el 09-12-2026 sobre el conjunto completo que ese reportante devuelve para la familia —**489 indicadores**—: `7193` aparece en **122**, el **24,9 %**; le siguen `15987` con 73, `23789` con 55 y `27651` con 44, y **los cuatro primeros suman el 60,1 %**. Valoramos **casi con certeza** *(≥99 %)* las cifras, porque son una consulta reproducible. **Confianza: alta.** *Base:* §O-3.11, medición propia. *Consecuencia, y es inmediata:* **una regla de caza que busque sólo `7193` pierde el 75,1 % de la familia**, y la fila correspondiente de `A.5` queda corregida en `A.13` con el conjunto de cuatro puertos, ampliado a once en `A.19` (v1.14). **Y el juicio de `KJ-15` sobre el suelo de 524 direcciones no se mueve:** lo que se corrige es la constancia del puerto, no el déficit de inventario.

**KJ-23 (nuevo en v1.8).** **El defecto que produjo el error de `KJ-15` es la ventana de siete días, y se puede exhibir.** La ventana de siete días del 09-12-2026 contiene **17 indicadores** de la familia y en ella `7193` aparece en **8**, el 47 %, empatado con `50217`, que sobre el conjunto completo es el 1,6 %. La de noviembre contenía 28 y dio el 100 %. Valoramos **casi con certeza** *(≥99 %)* las dos mediciones y **muy probable** *(80–95 %)* que cualquier ventana de siete días de esta familia dé una proporción inestable, porque su cadencia de alta es irregular: **199 indicadores en agosto, 27 en septiembre, 169 en octubre, 49 en noviembre y 17 en diciembre**. **Confianza: alta.** *Base:* §O-3.11. *Consecuencia:* la regla `R3` de esta cartera —toda cifra de ventana corta lleva su base de conteo— **no basta cuando la cifra es una proporción**: hay que decir también **cuántos indicadores había en la ventana**, porque 28 de 28 y 122 de 489 son la misma familia y conclusiones opuestas.

**KJ-24 (nuevo en v1.8).** **`SZJL` ha vuelto al proveedor que abandonó, y lo ha hecho con casi toda su flota.** La versión 1.3 lo vio migrar a `AS150436` Byteplus con **92 direcciones de alta simultánea** el 21-11-2026, y la 1.4 lo vio caer a **cero** en dos días. El 09-12-2026 la familia tiene **65 direcciones vivas y 62 están otra vez en `AS150436`**, concentradas en dos `/24` —45 en `101.47.51.0/24` y 16 en `101.47.50.0/24`—. Y la huella de servicio concuerda con la clase: **7 de 7 direcciones muestreadas figuran etiquetadas como proxy en un escáner independiente**, con entre 19 y 24 puertos bajos consecutivos abiertos, que es la firma que `KJ-12` estableció para las familias de proxy. Valoramos **casi con certeza** *(≥99 %)* el recuento y la concentración, y **muy probable** *(80–95 %)* que sea la misma operación y no una coincidencia de proveedor. **Confianza: alta.** *Base:* §O-3.11, consulta por familia más muestreo en escáner independiente. *Consecuencia:* la reformulación de `I-6` que la versión 1.3 impuso —medir el total de direcciones vivas de la familia y no el vaciado de un bloque— **queda confirmada por el camino contrario**: el bloque se vació, la familia no cayó, y quince días después el bloque está otra vez lleno. **Un proveedor abandonado no es un proveedor perdido.**

**KJ-25 (nuevo en v1.8).** **Hay un tercer punto de presencia de red de distribución en el feed, y sus veinte direcciones no pertenecen a ninguna familia conocida.** Las 20 direcciones de `AS212238` del parte del 09-12-2026 están en dos rangos registrados los dos como **`CDNEXT-DAL`**, «CDNEXT Dallas» —después de `CDNEXT-SAO` de `KJ-20` y de `CDN77-SGP` y `CDN77-SAO` de `KJ-18`—, y al enumerar las **doce** familias que la fuente sigue **ninguna reclama ni una de las veinte**. Tres de tres muestreadas **no tienen expediente en el escáner independiente**. Valoramos **casi con certeza** *(≥99 %)* el registro de los rangos y la ausencia de atribución. **Confianza: alta.** *Base:* §O-3.11. *Consecuencia:* **borde de red de distribución y cero atribución a la vez es el caso más claro de no ingerir que este expediente ha encontrado**, y van a `A.13` con prohibición expresa de bloqueo.

**KJ-26 (nuevo en v1.8).** **Y hay un discriminante de borde de CDN que no necesita leer el nombre del rango: la dispersión.** Medido sobre los cuatro bloques mayores del parte del 09-12-2026: el punto de presencia **concentra** —20 direcciones en **2** `/24`, con una racha de **12 consecutivas**— y las flotas de instancias alquiladas **dispersan** —43 direcciones de `AS14061` en **43** `/24` distintos, una en cada uno, y 11 de `AS20473` en **11** `/24` distintos—. Valoramos **casi con certeza** *(≥99 %)* las cifras, y **probable** *(55–80 %)* que el patrón generalice, porque **los dos discriminantes coinciden en los cuatro bloques del día**: donde la dispersión dice CDN, el objeto de rango dice `CDNEXT`, y donde la dispersión dice instancia alquilada, el objeto de rango dice `DIGITALOCEAN` o `CONSTANT` sin marca de CDN. **Confianza: alta para la medición, moderada para la generalización.** *Base:* §O-3.11. *Consecuencia:* el discriminante de `KJ-18` —leer el objeto de rango— **gana un hermano más barato que se calcula sobre la propia lista de candidatos, sin una sola consulta al registro**: contar direcciones por `/24`. Sirve de criba previa; **el objeto de rango sigue siendo el que decide.**

**KJ-27 (nuevo en v1.9).** **La infraestructura de control de este ecosistema en la región sigue siendo marginal —18 direcciones de 686, el 2,6 %—, y lo que hoy la haría parecer diez veces mayor es un borde de red de distribución que este expediente ya había apartado por otro motivo.** El conjunto vivo del 10-12-2026 tiene **847 direcciones y 179 en países prioritarios: el 21,1 %**, frente al 2,1 % de `KJ-1`. De esas 179, **161 son borde de CDN en São Paulo** —160 en los dos rangos `CDNEXT-SAO` de `KJ-20` y una, `79.127.208.195`, en `79.127.208.0/24`, `CDN77-SAO`, de `KJ-18`—: el **89,9 %** de lo que la región aparenta. Descontadas, quedan **18 de 686, el 2,6 %**, con **Brasil 16, Chile 1 y México 1**. Valoramos **casi con certeza** *(≥99 %)* los tres recuentos, porque son una consulta reproducible cruzada con el objeto de rango de cada prefijo, y **muy probable** *(80–95 %)* que la asimetría de `KJ-1` siga siendo la lectura correcta: 2,6 % está a medio punto del 2,1 % que se midió sobre 573 direcciones hace tres semanas. **Confianza: alta.** *Base:* §O-3.12.1. *Consecuencia, y es de método antes que de defensa:* una exclusión decidida para la ingesta —«estas direcciones no se bloquean»— **tiene que propagarse a toda proporción que se calcule sobre la misma fuente**, porque el mismo bloque que `KJ-20` apartó del `Anexo A` por no ser adversario habría multiplicado por diez la cifra regional de portada de este informe sin tocar un solo indicador.

**KJ-28 (nuevo en v1.9).** **`Potassium` ha rotado su presencia regional dentro de un mismo proveedor, y la rotación se fecha a la hora.** En `AS20473` la familia tiene hoy **trece direcciones vivas**, y su historia es ésta: **el 03-12-2026 a las 23:27 y 23:28 UTC** aparecen dos, **con un minuto de diferencia**, una en Querétaro de México y otra en Santiago de Chile; **el 09-12-2026 entre las 09:54 y las 10:53** las dos dejan de reconfirmarse, **con una hora de diferencia**; y **ese mismo 09-12, entre las 02:49 y las 04:48**, aparecen **cinco en Osasco, São Paulo**, que siguen vivas. Las tres ubicaciones las declara el propio operador en su **geofeed RFC 8805**: `64.176.0.0/19,CL,CL-RM,Santiago`, `64.177.80.0/20,MX` y `216.238.96.0/19,BR,BR-SP,Osasco`. **Tras la rotación la familia no tiene ninguna dirección viva en Chile ni en México.** Valoramos **casi con certeza** *(≥99 %)* las marcas de tiempo y las tres asignaciones geográficas, y **probable** *(55–80 %)* que se trate de reaprovisionamiento deliberado y no de coincidencia, por el minuto que separa el alta del par y la hora que separa su silencio. **Confianza: alta para la medición, moderada para la intención.** *Base:* §O-3.12.2, geofeed del operador y consulta por familia. *Consecuencia:* `KJ-13` queda confirmado con mucha más fuerza y a la vez despojado de su lectura chilena — la unidad de observación correcta es el **prefijo de región comercial del proveedor**, y hay **tres en tres países**, de modo que lo que un operador chileno debe vigilar no es una dirección ni un país, sino el patrón de alta y baja de su proveedor; y los tres prefijos van a `A.14` como `artefacto` con **prohibición expresa de bloqueo**, porque son regiones comerciales completas.

**KJ-29 (nuevo en v1.9).** **El residuo que la fuente no sabe atribuir está explicado, y es casi todo borde de red de distribución.** De las **847** direcciones del conjunto, **183 no las reclama ninguna de las 32 familias** cuyo identificador responde, y **161 de esas 183 —el 88,0 %— son rangos registrados a nombre del mismo operador de CDN**: 160 en `CDNEXT-SAO` y una, `84.20.27.70`, en `84.20.27.0/24`, registrado **`CDNEXT-MIA`**, «CDNEXT Miami», que es el **cuarto** punto de presencia del expediente tras `CDNEXT-SAO`, `CDNEXT-DAL` y `CDN77-SGP`/`CDN77-SAO`. Y el discriminante de dispersión de `KJ-26` marca aquí su registro: **dos `/24` distintos y una racha de 101 direcciones consecutivas**, frente a las 12 del caso que lo estableció. Valoramos **casi con certeza** *(≥99 %)* el recuento y los registros. **Confianza: alta.** *Base:* §O-3.12.3. *Consecuencia:* la brecha `G-15` —«las direcciones sin atribuir podrían pertenecer a una familia que este expediente no conoce»— **recibe respuesta medida para su mayor parte y es negativa**: no son una familia desconocida, son el borde de un proveedor de contenido que no reclama nadie porque no es de nadie del ecosistema. La brecha se mantiene abierta **sólo para las 22 restantes**.

**KJ-30 (nuevo en v1.9).** **El nombre del sistema autónomo también produce exclusiones falsas, y no sólo inclusiones falsas: hay un proveedor que se llama como una CDN y cuyo rango no lo es.** `AS63949` se anuncia como **«Akamai Connected Cloud»** y aporta **cinco** candidatos del día; el objeto de rango más específico que los cubre dice **`NetName: LINODE`**, sin marca alguna de red de distribución, y las **cinco están atribuidas a `Potassium`**. Es el caso espejo de `KJ-18`, donde «Datacamp Limited» ocultaba un `CDN77-SGP`: allí el nombre del ASN produjo **siete bloqueos indebidos**, y aquí habría producido **cinco exclusiones indebidas de mando y control real**. Valoramos **casi con certeza** *(≥99 %)* el nombre del ASN, el del objeto de rango y la atribución de familia. **Confianza: alta.** *Base:* §O-3.12.4. *Consecuencia:* el discriminante de `KJ-18` queda establecido **en las dos direcciones** —el nombre del ASN no decide ni a favor ni en contra, y el objeto de rango decide en los dos sentidos—, y gana un tercer resultado posible que hay que saber leer: **el silencio.** `BYTEPLUS-SG` y `ZEN-BR`, «Zenlayer IP Block @SAO», no llevan marca de CDN **ni la desmienten**, y ante un objeto de rango mudo el veredicto honrado es *no establecido* y no *bloqueable*.

**KJ-31 (nuevo en v1.10).** **La fuente ha ampliado su censo de treinta y tres familias a treinta y siete, y tres de las cuatro nuevas no son redes de bots: son servicios comerciales de proxy residencial rastreados con su nombre de marca.** Suman **182 direcciones** —161 una de ellas, 18 otra y 3 la tercera— y **la mayor está alojada al 100 % en `AS212238`, que es el sistema autónomo que este expediente ya había declarado de no bloqueo en `KJ-20` y `KJ-25`**. Valoramos **casi con certeza** *(≥99 %)* el recuento y la atribución de familia. **Confianza: alta.** *Base:* enumeración propia del 14-12-2026 de las treinta y siete comunidades declaradas por la fuente, con consulta individual por familia. *Consecuencia, y es inmediata:* **tres de los cuarenta y siete candidatos a indicador del parte de ese día pertenecen a dos de esas marcas comerciales**, de modo que quien ingiera el parte sin filtrar propone bloquear un servicio legal de compartición de ancho de banda y el mayor proveedor comercial de proxies residenciales del mercado (`A.15`, `I-12`).

**KJ-32 (nuevo en v1.11; MODIFICADO en v1.12).** **Tres direcciones de mando y control llevan a la vez dos familias, `szjl` y `hotota`, y las dos se siguen confirmando: comparten máquinas.** La versión 1.11 vio un solo caso y lo leyó como un relevo; esa lectura se retira. En las tres, `szjl` vuelve a confirmarse horas después de que aparezca `hotota`. Valoramos **muy probable** *(80–95 %)* que las dos operaciones compartan servidores. Es una sola fuente. **Confianza: moderada.** *Base:* §O-3.14.1. *Consecuencia:* un registro de esas direcciones no se puede atribuir a una sola de las dos familias. Siguen en pie la doble atribución y el cierre de `G-1`. *Texto de la versión 1.11, conservado; no vale en lo que dice del relevo ni en su frase final:* **Una dirección de mando y control lleva por primera vez dos comunidades de familia, y las fechas por familia enseñan que las dos no la tienen a la vez: se la pasan.** `101.47.50.177`, de `AS150436` Byteplus, figura simultáneamente en la consulta de `szjl` y en la de `hotota`, y es **la primera de las 844 del conjunto, y de los cinco conjuntos medidos desde el 19-11-2026, que aparece en dos**. El detalle temporal es lo que la hace legible: como `szjl` entró el **21-11-2026 a las 10:05 UTC** —con las otras diecinueve direcciones de `101.47.50.0/24`, el día de la migración de `KJ-11`— y dejó de reconfirmarse el **16-12 a las 03:34**; como `hotota` aparece el mismo **16-12 a las 05:25**, **una hora y cincuenta y un minutos después**, y sigue viva. Y no viene sola: las otras dos direcciones que `hotota` tiene hoy en `AS150436` son también del 16-12. Valoramos **casi con certeza** *(≥99 %)* la doble atribución y las fechas, y **probable** *(55–80 %)* que se trate de una reasignación de la misma máquina entre dos operaciones de proxy y no de un error de etiquetado, porque las dos familias son de la misma clase de negocio y el relevo es ordenado. **Confianza: moderada** —es un caso de 844—. *Base:* §O-3.13.1, consulta por familia de las treinta y siete comunidades. *Consecuencia, y es la que `G-1` llevaba pidiendo desde la versión 1.0:* **el clasificador de la fuente sí es capaz de poner dos familias en una dirección**, de modo que el cero solapamiento que `KJ-9` midió cuatro veces **es una propiedad del ecosistema y no un límite del instrumento**. La lectura (a) de `KJ-9` —compartimentación real— queda en pie, y **la refuerza por el camino estrecho**: en el único caso en que dos familias tocan la misma dirección, tampoco la comparten.

**KJ-33 (nuevo en v1.11).** **`Potassium` ha rehecho su alojamiento en el proveedor donde este expediente la vio desaparecer, y lo ha hecho con las dos huellas de dispersión a la vez.** La versión 1.7 midió `AS403005` Blatant Technologies **cayendo de 11 a 5 direcciones**; hoy la familia tiene **95 direcciones y 68 están ahí**, en cinco bloques `/24` de los que tres concentran 26, 21 y 14. Pero **los otros quince bloques de la familia tienen exactamente una dirección cada uno**, que es la firma contraria. Y el registro de los rangos **no dice CDN en ninguno de los cuatro consultados** —`Secure-Internet-v4`, `Internetsecurity-UIP`, `Ghosty-24` y uno cuyo nombre de red es literalmente `TEST`—, de modo que el discriminante del objeto de rango acierta donde el de dispersión se habría equivocado. Valoramos **casi con certeza** *(≥99 %)* el recuento y el reparto, y **muy probable** *(80–95 %)* que sea aprovisionamiento deliberado de la misma familia y no coincidencia de proveedor. **Confianza: alta** para la medición, **moderada** para la causa. *Base:* §O-3.13.2, enumeración por familia más consulta de los objetos de rango en el registro regional. *Consecuencia:* **la misma familia exhibe las dos huellas de `KJ-26` al mismo tiempo**, de modo que la dispersión **no es una propiedad del operador** y no puede decidir sola una acción de bloqueo; lo que sí separa las clases es **la contigüidad dentro del bloque** (`KJ-34`).

**KJ-34 (nuevo en v1.11).** **El borde de red de distribución ocupa su bloque entero y seguido; las flotas alquiladas no, por mucho que concentren.** Medido el 16-12-2026 sobre cinco poblaciones del mismo conjunto y el mismo día: el borde de CDN de `AS212238` tiene **166 direcciones en tres bloques, con una racha de 101 consecutivas dentro de un bloque de 101 — el 100 %**; `cxfj` da el 40 %, `potassium` el 23 %, `aigogo` el 18 % y `szjl` **el 7 %, con 59 direcciones en un solo `/24` y una racha máxima de 4**. El recuento por bloque no ordena estas cinco poblaciones —`szjl` concentra más que `potassium` y no es borde de nada—, **y la contigüidad las ordena limpiamente**. Valoramos **muy probable** *(80–95 %)* que la contigüidad sea el discriminante utilizable de las dos clases de alojamiento, con la salvedad de que **son cinco poblaciones de un solo día** y de que una asignación en lote a un cliente grande produciría el mismo efecto. **Confianza: moderada.** *Base:* §O-3.13.3. *Consecuencia:* **el discriminante de `KJ-26` no se retira: se parte en dos y se conserva la mitad que mide.** Un punto de presencia recibe un rango y lo llena; un operador que alquila instancias dentro de un rango ajeno recibe direcciones sueltas, **aunque todas caigan en el mismo `/24`**.

**KJ-35 (nuevo en v1.12).** **El conjunto bajó de 844 a 561 direcciones en trece días, y la mayor parte de la caída no demuestra que nadie haya perdido infraestructura.** En una sola jornada, la del 26-12-2026, desaparecieron 182, y 160 de ellas estaban en dos bloques. Ocho familias que hoy están en cero llevan como última actualización las 20:26 o las 20:27 UTC de ese día. Valoramos **probable** *(55–80 %)* que fuera una depuración o un reinicio de la fuente y no una acción contra las redes. **Confianza: moderada.** *Base:* §O-3.14.2. *Consecuencia:* no se debe presentar esta caída como remediación, ni comparar proporciones de antes y después del 26-12 sin decirlo.

**KJ-36 (nuevo en v1.12).** **Hay una familia nueva para Android, `Friendlyguy`, y dos de sus cinco controladores están en bloques donde este expediente ya había medido a `Potassium`.** La fuente le atribuye doce métodos de ataque, proxy TCP y consola remota, y dice confirmar cada controlador por su firma. Valoramos **casi con certeza** *(≥99 %)* la coincidencia de bloques, y sólo una **posibilidad real** *(45–55 %)* de que haya relación entre los operadores: compartir alojador no la prueba. **Confianza: baja.** *Base:* §O-3.14.3; ninguna publicación externa encontrada con ese nombre. *Consecuencia:* se publican sus controladores en `A.17` y se vigila el solapamiento.

**KJ-37 (nuevo en v1.13, acotado en v1.14).** **`KATARU` volvió a atacar en diciembre, casi sólo contra Brasil.** Su último ataque registrado es del 31-12-2026 a las 21:39 UTC; veintiocho horas después no había otro, y es pronto para llamarlo pausa. La familia, que el 19-11-2026 llevaba ocho días sin atacar, pasa desde entonces de 4.904 a 10.632 eventos y de una a siete direcciones de mando y control, una de ellas en México. De sus últimos 100 ataques, 99 fueron contra Brasil y ninguno contra Chile. Valoramos **casi con certeza** *(≥99 %)* la reactivación y **muy probable** *(80–95 %)* que sea la familia que Nozomi Networks analizó en septiembre, que entra por Telnet con contraseñas débiles. **Confianza: alta** en la actividad, **moderada** en la identidad. *Base:* §O-3.15.1 y §O-3.15.2. *Consecuencia:* **deja de ser una familia residual**; un operador de la región debe cerrar Telnet y ADB en los equipos de sus abonados y buscar conexiones salientes al puerto TCP 6767.

**KJ-38 (nuevo en v1.13).** **La mayoría de las 31 direcciones de descarga de malware que entraron en la lista el 31-12-2026 son probablemente equipos de abonados comprometidos, no servidores del adversario.** Entraron en dos instantes exactos y casi todas pertenecen a operadores de acceso de Asia. Una excepción segura es `72.56.52.9`, que también es controlador de `KATARU`. Valoramos **probable** *(55–80 %)* esa lectura. **Confianza: baja**: se apoya en el tipo de red y no se ha examinado ningún equipo. *Base:* §O-3.15.3. *Consecuencia:* **llevar sólo la marca `dropper` no basta para bloquear**, y quien reciba las rutas de la fuente debe decidir aparte qué hace con la comunidad `64512:4039` (`X-2.1`).

**KJ-39 (nuevo en v1.14).** **`Potassium` sigue activa y cambia de servidores cada pocos días: bajar de 95 direcciones a nueve no la ha detenido.** Las nueve que tiene el 01-01-2027 aparecieron después del 17-12, y cinco dejaron de confirmarse antes de fin de año. Dos son del 1 de enero, en `AS218731`. Lanzó sus últimos 100 ataques en catorce minutos, ninguno contra los países prioritarios. Valoramos **casi con certeza** *(≥99 %)* que sigue operando y **muy probable** *(80–95 %)* que renueve sus controladores a propósito. **Confianza: moderada**: dos sensores ven los mismos nueve servidores, pero que el cambio sea deliberado es inferencia. *Base:* §O-3.16.1. *Consecuencia:* una lista fija de sus direcciones caduca en días; conviene cazarla por puertos (`KJ-41`).

**KJ-40 (nuevo en v1.14).** **`Potassium` esconde la dirección de su servidor en el DNS, y bloquear la que se ve ahí castiga a un tercero.** El bot intercambia las dos mitades de la dirección que recibe: si el DNS responde `132.198.176.65`, que es de una universidad, se conecta a `176.65.132.198`. Valoramos **casi con certeza** *(≥99 %)* el mecanismo en las muestras de marzo a mayo de 2026, y **probable** *(55–80 %)* que siga en uso. **Confianza: alta** en lo primero, **baja** en lo segundo: los análisis de octubre no lo mencionan. *Base:* §O-3.16.2. *Consecuencia:* **se bloquea el dominio, nunca la dirección que devuelve**, y se busca en los registros de flujo la dirección ya intercambiada.

**KJ-41 (nuevo en v1.14).** **`Potassium` ya no busca sólo cámaras y equipos Android: en octubre de 2026 se usó como carga en ataques contra servidores PHP.** Sophos y Arctic Wolf la hallaron en intentos de explotar `CVE-2026-109618` y `CVE-2026-109619`, conocidos como PHP2Shell. Ninguno de los dos demostró que llegara a instalarse por esa vía. Valoramos **casi con certeza** *(≥99 %)* los intentos y una **posibilidad real** *(45–55 %)* de que haya servidores infectados así. **Confianza: alta** en los intentos, **baja** en el resultado. *Base:* §O-3.16.3; ninguna fuente nombra víctimas en Chile ni en la región. *Consecuencia:* actualizar PHP a 8.5.12, 8.4.27, 8.3.36 u 8.2.35, y buscar salidas desde servidores web a los once puertos de `A.19`.


## 2. Resumen ejecutivo

Hay un ecosistema de **33 familias de redes de bots** en seguimiento activo, y la primera cosa que hay que entender es que **no son 33 cosas del mismo tipo**. Se parten en dos negocios con economías opuestas.

El negocio **ruidoso** es la denegación de servicio. Son 26 familias, concentran el 90 % de su actividad en tres de ellas, atacan en ráfagas de cinco segundos y **apuntan abrumadoramente a proveedores de fibra pequeños de Brasil**. Su infraestructura de control es **mínima y desechable**: la familia más activa del conjunto mantiene diecisiete direcciones, y la segunda más activa de la historia del feed no mantiene ninguna.

El negocio **silencioso** es el proxy residencial. Son siete familias, casi todas módulos para Android, **no lanzan un solo ataque**, y entre ellas tienen **el 85 % de toda la infraestructura de mando y control del ecosistema**. Su alojamiento está concentrado en nubes grandes y reputadas —65 % Estados Unidos, 15 % Singapur— porque lo que venden es **disponibilidad**, y un proxy que no responde no se cobra. Un día antes de la emisión de este informe, HUMAN Security publicó que los módulos de proxy de la operación BADBOX 3.0 inscriben dispositivos comprometidos en **once redes de proxy residencial distintas** sin que el dueño lo sepa: nuestra medición es la vista de esa misma economía desde la capa de red.

La consecuencia de juntar las dos mitades es contraintuitiva y es el hallazgo del informe: **el número de direcciones de mando y control de una familia no dice nada sobre lo peligrosa que es.** Dice a qué se dedica.

Para la región, el cuadro tiene una **asimetría dura**: los objetivos están aquí y la infraestructura no. Ocho de cada diez ataques observados van contra redes brasileñas; dos de cada cien direcciones de control están en Latinoamérica. Y los atacados no son los operadores nacionales, sino los regionales de fibra —diecisiete nombres propios en nuestra lista de veinte—, lo que una medición independiente de A10 Networks ya había encontrado nueve meses antes con cerca del 99 % de los ataques de una semana concentrados en cinco de ellos. La razón más probable no es ideológica sino de **eficiencia**: un operador regional tiene objetivos valiosos para quien vende ataques por encargo, poca capacidad de absorción, y a menudo ningún acuerdo previo de desvío con su tránsito.

Frente a eso hay algo que la cartera no suele poder decir: **existe una capacidad defensiva regional, es gratuita, está desplegada y se opera desde Chile.** `botnet.cl` publica un feed BGP de agujero negro con las direcciones de mando y control, con comunidades que permiten filtrar por familia y por antigüedad, dos puntos de presencia y plantillas listas para cuatro fabricantes de enrutadores. Su operador afirmaba más de cien ISP suscritos en dos meses; nuestra medición del 19 de noviembre contó **176 pares establecidos**, con Brasil al 71,6 % y Chile al 12,5 %. Es decir: **el país más atacado es también el que más se ha suscrito**, y la defensa está siguiendo a la amenaza con un retardo medible.

Además de la medición, hay dos cosas de método. La primera es una advertencia de higiene que
invierte la de `CTI-2026-040`: aquí las direcciones de control **sí** son indicadores legítimos
y entran en los agregados, pero **los prefijos objetivo no deben entrar jamás**, porque son
redes de operadores brasileños legítimos que están siendo atacados. Una ingesta ingenua de esta
fuente **bloquearía a las víctimas**. La segunda es el `Anexo D`: cinco controles para usar un
canal de telemetría continua como fuente de inteligencia, escritos porque **la interfaz de esta
fuente nos devolvió, en silencio, una respuesta a una pregunta que no habíamos hecho**, y
estuvimos a punto de publicarla.

---

## 3. Alcance y limitaciones

### 3.1 Qué cubre este informe

El ecosistema de las 33 familias que `botnet.cl` sigue, su partición en dos modelos de negocio, la estructura geográfica de objetivos e infraestructura, la forma táctica del ataque, la evaluación de la fuente, y el consumo del feed BGP que ofrece. Cubre además, en el `Anexo D`, el método de colección que el expediente obligó a desarrollar.

### 3.2 Qué NO cubre, y conviene decirlo antes de que alguien lo busque

| Fuera de alcance | Por qué |
|---|---|
| **Un perfil completo de cada una de las 33 familias** | Sería el error que `CTI-2026-042` documentó: tratar como comparables objetos que no lo son. `O-1` las **clasifica**; `KJ-3` explica por qué 30 de ellas no merecen un expediente. **`Liso` sí lo merece, y lo tiene aparte en `CTI-2026-045`** |
| **Análisis de las muestras de malware** | No tenemos muestras. Todo lo que este informe dice sobre capacidades de cada familia procede de la matriz publicada por la fuente, que **declara haberla obtenido de ingeniería inversa de binarios** («catorce manejadores de inundación», «diecinueve métodos», «las opciones numéricas suministradas resuelven a 10»). Es una afirmación de la fuente que **no verificamos** |
| **La atribución de las familias a personas u organizaciones** | La fuente no la ofrece y no la construimos. La única atribución de este informe es la de **la fuente misma** (`O-2`) |
| **El récord de 31,4 Tbps de Aisuru** | Está documentado por terceros y se cita como contexto en `KJ-8`, pero **no lo medimos** y las fuentes discrepan incluso en el mes |
| **La operación BADBOX** | Se cita como corroboración externa del eje de proxy residencial (`E-3`). Es un expediente propio que esta cartera no tiene y que `G-5` pide |
| **La identidad de los nodos infectados** | El feed publica **mando y control**, no víctimas infectadas. No sabemos qué dispositivos componen estas redes salvo por lo que la matriz de familias indica (Android, MIPS, ARM) |

### 3.3 Limitaciones de la colección

<!-- cti:note type="warn" -->

> ⚠ **Seis limitaciones, y las dos primeras afectan a casi todas las cifras.**
>
> 1. **Fuente única para los datos primarios.** Las 573 direcciones, los 2.500
>    eventos, los contadores y la matriz de capacidades vienen **todos** de
>    `botnet.cl`. La corroboración externa existe y es buena (`B-3` a `B-6`),
>    pero corrobora **el fenómeno**, no nuestras cifras. Si la fuente clasifica
>    mal, clasificamos mal.
> 2. **Ventana de 97 minutos.** El flujo en vivo que sostiene las proporciones
>    de `KJ-1`, `KJ-4` y `KJ-5` es de un único tramo del 19-11-2026, entre las
>    13:33 y las 15:11 UTC. **No es una medida del día, ni del mes.** Un
>    muestreo longitudinal quedó lanzado al cierre de este informe y su
>    resultado es material para la versión 1.1 (`G-2`).
> 3. **Las columnas de país y de método por familia de `O-1` proceden de los
>    últimos 100 eventos de cada familia**, no de su historia. Para `Liso` o
>    `Potassium` eso son minutos; para `Ouroboros`, con cuatro eventos en toda
>    su vida registrada, es toda su historia. **Las dos cosas están en la misma
>    tabla y no son comparables**: la columna lleva aviso.
> 4. **No vemos el volumen del ataque, sólo su existencia.** La fuente publica
>    objetivo, método y duración; **no publica bits por segundo ni paquetes por
>    segundo**. Por tanto este informe **no puede decir nada sobre la magnitud**
>    de ningún ataque, y cualquier lectura de «intensidad» a partir del número
>    de eventos sería un error (`I-3` del pre-mortem).
> 5. **La matriz de capacidades es de la fuente y no la verificamos.** Que
>    `Manta` descargue y ejecute un minero, o que `KATARU` se propague por ADB,
>    son **afirmaciones de un tercero** sobre binarios que no hemos visto.
> 6. **Y una limitación de nuestra propia honestidad: casi publicamos una
>    conclusión falsa.** Está documentada en `O-2.2` en lugar de borrada,
>    porque es el aporte más reutilizable del expediente.

### 3.4 Qué aporta sobre lo que ya había

| Aporte | Dónde |
|---|---|
| **La partición del ecosistema en dos negocios con economías opuestas**, medida: 85 % de la infraestructura en manos de las familias que no atacan | `KJ-2`, `E-3` |
| **La asimetría objetivo/infraestructura cuantificada**: 80,2 % de ataques contra Brasil frente a 2,1 % de infraestructura en la región | `KJ-1`, `E-2` |
| **La concentración de actividad medida con contadores verificados**: 90,2 % en tres familias de 33 | `KJ-3`, `O-1` |
| **Verificación propia de una afirmación pública del operador de la fuente**: «más de 100 ISP» → 176 pares establecidos medidos | `KJ-6`, `O-2.1` |
| **La concentración del alojamiento adversario**: 25,7 % en un ASN, 56,2 % en cinco | `KJ-7`, `A.3` |
| **La separación física del alojamiento entre los dos negocios**: 0 de 206 bloques `/24` compartidos, 4 de 57 ASN | `KJ-2`, `O-3.4` |
| **Doce bloques `/24` compartidos entre familias**, con `Hotota` y `LinkFog` coincidiendo en seis | `KJ-9`, `O-3.4` |
| **El comportamiento por omisión de la interfaz que produce una conclusión falsa**, con los controles que lo detectan | `KJ-10`, `O-2.2`, `Anexo D` |
| **La advertencia de higiene inversa**: en esta fuente los objetivos son víctimas y no deben entrar en los agregados | `A.4`, `X-4` |
| **Un método de cinco controles para usar telemetría continua como fuente de inteligencia** | `Anexo D` |

### 3.5 Veredicto sobre lo que se pedía comprobar

<!-- cti:table highlight="CORROBORADO|NO SOSTENIDO|SIN RESOLVER|propio" -->

| # | Elemento | Veredicto | Base |
|---|---|---|---|
| 1 | Existen redes de bots activas con telemetría pública consultable | **CORROBORADO** | 33 familias, 573 direcciones y un flujo en vivo medido el 19-11-2026 |
| 2 | La región es objetivo de esta actividad | **CORROBORADO, y más de lo esperado** | 80,2 % de los ataques de la ventana contra Brasil. Pero **contra operadores regionales, no nacionales** (`KJ-4`) |
| 3 | La región aloja infraestructura de estas redes | **NO SOSTENIDO como fenómeno relevante, con un matiz nuevo** | 12 de 573 direcciones, el 2,1 %. Existe —once en Brasil, **una en Chile**— pero es residual (`A.3`). **Matiz de la versión 1.4:** el 24-11-2026 aparecen **dos direcciones chilenas más, de otra familia y en el mismo `/19` de Santiago** que la de noviembre, de modo que lo residual no es el prefijo sino la dirección individual (`KJ-13`, `A.5`) |
| 4 | El número de direcciones de control indica la peligrosidad de una familia | **NO SOSTENIDO, y es el hallazgo del informe** | Indica el **modelo de negocio**. Las siete familias con más infraestructura no atacan nunca (`KJ-2`) |
| 5 | Las 33 familias son objetos comparables que merecen atención similar | **NO SOSTENIDO** | 90,2 % de la actividad en tres; dieciséis no llegan a 200 eventos históricos (`KJ-3`, `O-1`) |
| 6 | Hay una capacidad defensiva regional aprovechable | **CORROBORADO** | Feed BGP con 176 pares, dos puntos de presencia y plantillas para cuatro fabricantes (`KJ-6`, `X-1`, `X-2`) |
| 7 | La mitigación manual es viable frente a esta amenaza | **NO SOSTENIDO** | Mediana de cinco segundos por ataque; 23,2 % de los segundos con ataques simultáneos (`KJ-5`) |
| 8 | Las familias comparten infraestructura entre sí | **DEPENDE DE LA GRANULARIDAD — hallazgo propio** | **Cero** a nivel de dirección (ambigüedad sin resolver, `G-1`); **doce bloques `/24` de 206 sí**, con `Hotota` y `LinkFog` en seis (`KJ-9`, `O-3.4`) |
| 11 | Los dos modelos de negocio son operaciones separadas o líneas de un mismo operador | **SEPARADAS, con confianza alta — hallazgo propio** | **Ni un bloque `/24` de 206 aloja las dos clases**, y sólo 4 ASN de 57 (`O-3.4`) |
| 9 | `Cereal2` sigue activa | **NO SOSTENIDO** | Muda desde el 30-10-2026 y sin infraestructura viva. La causa, **sin establecer** (`KJ-8`) |
| 10 | La afirmación pública del operador sobre la adopción del feed | **CORROBORADO Y ACTUALIZADO (verificación propia)** | «Más de 100 ISP en dos meses» → **176 pares establecidos** medidos el 19-11-2026 (`O-2.1`) |

---

# NIVEL ESTRATÉGICO
### Para: Consejo, CISO, Riesgo, Arquitectura de red · Horizonte: 6–18 meses

## E-1. Qué es este ecosistema, y por qué no es «el problema del DDoS»

<!-- cti:cards -->

| Rasgo del ecosistema | Qué significa para nosotros | Etiqueta |
|---|---|---|
| **Son dos negocios, no uno.** 26 familias venden interrupción; 7 venden ancho de banda residencial ajeno | Exigen dos defensas distintas y dos interlocutores distintos. La primera es un problema de capacidad de red; **la segunda es un problema de confianza en el origen del tráfico que llega a nuestros servicios** | `01 · dos negocios` |
| **La infraestructura de control está donde se puede pagar con tarjeta**, no donde está la víctima: 56 % Estados Unidos, 14 % Singapur, 9 % Países Bajos | El bloqueo geográfico no sirve. El pivote útil es **el proveedor de alojamiento**, y ahí la concentración es extrema (`KJ-7`) | `02 · geografía irrelevante` |
| **El ataque dura cinco segundos y se repite** | Toda la doctrina de «detectar, confirmar, desviar» está mal dimensionada. Lo que funciona es **automático y preacordado**, no humano y reactivo | `03 · escala temporal` |
| **El objetivo preferido es el proveedor regional pequeño** | Si somos uno, somos el objetivo preferente y no un daño colateral. Si dependemos de uno, **nuestra disponibilidad depende de la capacidad de absorción de un tercero que probablemente no tiene desvío preacordado** | `04 · victimología` |
| **Las marcas se apagan y la capacidad persiste** | `Cereal2` pasó de 395.887 eventos a cero infraestructura en tres semanas. Organizar la defensa por nombre de familia es construir sobre el activo más desechable del adversario | `05 · volatilidad de marca` |
| **Y la mitad del problema cabe en cinco interlocutores comerciales** | Es la única palanca de este informe que no es técnica, y probablemente la de mayor rendimiento por unidad de esfuerzo | `06 · palanca` |

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `573` | Direcciones de mando y control publicadas el 19-11-2026 | En 58 ASN y 24 países |
| `487` | Las que pertenecen a familias que **nunca atacan** | El 85,1 % del total. **Es el hallazgo del informe** |
| `80,2 %` | Ataques de la ventana con objetivo en Brasil | 2.006 de 2.500 eventos |
| `2,1 %` | Direcciones de control alojadas en Latinoamérica | 12 de 573: once en Brasil, una en Chile |
| `90,2 %` | Actividad acumulada concentrada en tres familias | `Liso`, `Cereal2` y `Potassium`, de 33 |
| `25,7 %` | Direcciones de control en un solo sistema autónomo | `AS62610`. Los cinco primeros, el 56,2 % |
| `5 s` | Duración mediana de un ataque | 1.979 de 2.500 eventos. **Menos que cargar un panel** |
| `176` | Pares BGP establecidos del feed defensivo | 71,6 % Brasil · 12,5 % Chile · 11,4 % Argentina |
| `0` | Direcciones compartidas por dos familias, de 572 | **Y no sabemos si es del mundo o del clasificador** (`KJ-9`) |

**Lo que esto cambia respecto del encuadre habitual.** La conversación sobre redes de bots suele girar sobre **el récord de tráfico**: 31,4 Tbps, un titular, una cifra que crece cada trimestre. Esa conversación es irrelevante para casi todas las organizaciones, porque nadie que no sea un operador de tránsito va a absorber ni una décima parte de eso: **o hay desvío preacordado o no hay defensa, y el número exacto no cambia la decisión.**

La conversación que sí importa es la que este informe mide, y tiene dos mitades. La primera es que **la amenaza real para un proveedor regional no es el récord mundial sino la ráfaga de cinco segundos repetida mil veces al día**, que no sale en ningún titular porque no rompe ningún récord y sí degrada el servicio de forma continua. La segunda es que **la mayor parte de esta infraestructura no está haciendo DDoS en absoluto**: está vendiendo el ancho de banda residencial de dispositivos comprometidos, y eso llega a nuestras organizaciones **por la puerta de entrada, no por la de salida** — como tráfico de aspecto doméstico y reputación limpia contra nuestros portales de acceso.

## E-2. La asimetría: los objetivos están aquí y la infraestructura no

<!-- cti:chart title="Dónde están los objetivos (ventana de 97 min, 2.500 eventos)" cap="Medición propia del 19-11-2026, 13:33–15:11 UTC. Es una ventana corta: las proporciones envejecen, la asimetría no." -->

| País del objetivo | Eventos |
|---|---|
| `Brasil` | 2006 |
| `EE. UU.` | 235 |
| `China` | 172 |
| `Qatar` | 45 |
| `Hong Kong` | 17 |
| `Alemania` | 10 |

<!-- cti:chart title="Dónde está la infraestructura de control (573 direcciones)" cap="Mismo momento, otro conjunto de datos. Latinoamérica suma 12 direcciones: el 2,1 %." -->

| País del C2 | Direcciones |
|---|---|
| `EE. UU.` | 323 |
| `Singapur` | 78 |
| `Países Bajos` | 54 |
| `Alemania` | 32 |
| `Hong Kong` | 12 |
| `Brasil` | 11 |
| `Reino Unido` | 11 |

**Las dos gráficas son el mismo ecosistema en el mismo minuto, y no se parecen en nada.** Esa es la asimetría, y tiene tres consecuencias que conviene no confundir entre sí:

1. **Para la víctima**, significa que **el bloqueo por país es inútil y además peligroso**: el tráfico de ataque llega de dispositivos infectados repartidos por todo el mundo, y bloquear los países donde está el control no detiene ni un paquete del ataque, porque el control no es el que inunda.
2. **Para el defensor de red**, significa que **el punto de intervención es el canal de control y no el de ataque**. Un agujero negro sobre 573 direcciones `/32` no absorbe el ataque, pero **impide que el nodo infectado reciba la orden**, y eso sí escala. Es exactamente lo que hace el feed de `X-1`.
3. **Para quien hace política o notificación de abuso**, significa que **los interlocutores están en otra jurisdicción**, mayoritariamente Estados Unidos y Singapur, y que una vía nacional o regional de notificación no alcanza al 98 % del problema.

### E-2.1 Foco regional: por qué los proveedores regionales de fibra y no los nacionales

El dato más robusto de este informe no es nuestro: es la **coincidencia** de nuestra medición con la de A10 Networks nueve meses antes. Ellos, en una semana de febrero de 2026, contaron **17.527 ataques en Brasil con cerca del 99 % concentrado en cinco ISP regionales de fibra**, y constataron que los grandes operadores nacionales quedaron prácticamente intactos. Nosotros, en 97 minutos de noviembre, encontramos **diecisiete operadores regionales brasileños entre los veinte ASN más golpeados y ningún nacional**.

Dos mediciones, dos métodos, nueve meses de separación, el mismo resultado. **Eso convierte el patrón en un hecho estructural y no en una anécdota de una ventana.**

**Las cuatro explicaciones posibles, y cuál sostiene este informe:**

| Explicación | Argumento | Estado |
|---|---|---|
| **Eficiencia del atacante** | Un operador regional tiene **objetivos valiosos** —servidores de juego, clientes empresariales, su propia red de acceso—, **poca capacidad de absorción** y, muy a menudo, **ningún desvío preacordado con su tránsito**. Un ataque pequeño produce un efecto grande | **Retenida como principal.** *Probable (55–80 %)* |
| **Disponibilidad de objetivos** | Brasil tiene miles de sistemas autónomos de acceso, muchos más que cualquier otro país de la región: hay simplemente más objetivos de ese perfil | **Retenida como concurrente.** Explica el país, no el tamaño |
| **Alquiler por encargo contra servicios de juego** | La presencia de prefijos `/32` individuales y de puertos altos no estándar entre los objetivos (§`T-1`) es compatible con ataques contratados contra servidores de juego alojados en esas redes | **Retenida como parcial.** `CTI-2026-045` la desarrolla con los datos de `Liso` |
| **Represalia o competencia entre proveedores** | Existe un precedente documentado y grave: Krebs informó en abril de 2026 de un actor brasileño con acceso de raíz a la infraestructura de **una empresa de mitigación de DDoS**, que construyó una red de bots rastreando enrutadores inseguros; el director de la empresa atribuyó la actividad a un competidor | **Retenida como hipótesis que no podemos evaluar.** No hay confirmación independiente de la atribución a un competidor, y **nuestra medición no distingue motivación** |

> **Y una conexión con el expediente de `CTI-2026-037` que conviene anotar
> aunque los actores no tengan nada que ver.** El caso de Krebs implica
> **vulnerabilidades de enrutadores TP-Link** como vía de reclutamiento de
> nodos, y `CTI-2026-037` documentó a un servicio de inteligencia estatal
> secuestrando el DNS de enrutadores **de la misma marca y clase**. No hay
> vínculo entre los actores y no se insinúa ninguno. **Lo que hay es un
> hallazgo sobre el inventario: la misma clase de dispositivo, instalada por
> millones en hogares y pequeñas oficinas de la región, sirve a la vez de nodo
> de red de bots criminal y de punto de interceptación estatal.** Quien
> defienda ese parque no tiene dos problemas: tiene un problema con dos
> clientes.

### E-2.2 Chile: defendido por encima de su exposición, y con una dirección de control propia

| Dato chileno | Valor | Lectura |
|---|---|---|
| Ataques con objetivo en Chile en la ventana medida | **0 de 2.500** | **No concluir que Chile no es atacado.** Una ventana de 97 minutos no detecta un fenómeno de baja frecuencia. Es `G-3` |
| Direcciones de mando y control alojadas en Chile | **1 de 573** | `64.176.16.182`, en un proveedor de nube internacional con presencia local. Pertenece a `Liso` y se detalla en `CTI-2026-045` |
| Pares BGP chilenos del feed defensivo | **22 de 176 (12,5 %)** | **Segundo país del mundo en adopción**, muy por encima de su exposición medida |
| Punto de presencia del feed | **Chile** (`rbl1.botnet.cl`) | La capacidad se opera desde aquí |

**La lectura honesta de este cuadro es que Chile aparece en este expediente sobre todo como origen de capacidad defensiva, no como víctima.** Y eso puede ser cierto o puede ser un artefacto de nuestra ventana: la diferencia importa, porque **si es un artefacto, estamos declarando una ausencia que no hemos medido**. Es la razón de que el muestreo longitudinal de `G-2` sea la primera prioridad después de `G-1`, y de que la caducidad de este informe sean 60 días y no 90.

## E-3. El negocio silencioso: por qué el 85 % de la infraestructura no ataca a nadie

<!-- cti:bars title="Reparto de la infraestructura de mando y control por modelo de negocio (572 direcciones atribuidas)" -->

| Modelo | Direcciones |
|---|---|
| Proxy residencial puro (7 familias, 0 ataques) | 487 |
| DDoS y mixtas (26 familias) | 85 |

**El dato y su interpretación, por separado.** El dato es que siete familias —`CXFJ` 215, `Aigogo` 134, `LinkFog` 46, `SZJL` 46, `Hotota` 24, `Aisuru-Proxy` 13, `Titan` 9— suman **487 direcciones y cero eventos de ataque**, mientras las veintiséis restantes suman **85 direcciones y 1,27 millones de eventos**.

La interpretación es que **se trata de dos industrias con requisitos de infraestructura opuestos:**

| Dimensión | Proxy residencial | DDoS |
|---|---|---|
| **Qué vende** | Acceso continuado a direcciones residenciales de aspecto legítimo | Interrupción puntual |
| **Qué exige la infraestructura** | **Disponibilidad y capilaridad.** Cada nodo tiene que poder recibir y devolver tráfico de forma fiable y permanente | **Un punto de mando desechable.** Dar la orden y desaparecer |
| **Dónde se aloja** | Nubes grandes y reputadas: **65 % Estados Unidos, 15 % Singapur, 9 % Países Bajos** | **Más disperso y menos reputado**: Alemania al 27 %, con presencia de proveedores pequeños, Vietnam, Rusia, Rumanía |
| **Coste de perder una dirección** | **Alto**: interrumpe un servicio que se está cobrando | **Bajo**: se levanta otra |
| **Plataforma del nodo** | **Android**, mayoritariamente: decodificadores, televisores, tabletas baratas | IoT clásico (MIPS, ARM) y Android |
| **Visibilidad para la víctima** | **Ninguna.** El dueño del dispositivo no nota nada | Total, por definición |

**La corroboración externa es de un día antes de este informe y es muy buena.** HUMAN Security publicó el **18 de noviembre de 2026** su análisis de BADBOX 3.0: decodificadores Android de bajo coste que llegaron a generar del orden de **40.000 millones de solicitudes publicitarias diarias**, con **módulos de proxy que inscriben el dispositivo en once redes de proxy residencial distintas** sin consentimiento del dueño, y con vínculo del catálogo de software a un fabricante de electrónica mediante un lanzador instalado de fábrica.

**«Once redes de proxy residencial distintas» es, desde la capa de red, exactamente lo que medimos:** siete marcas de módulo de proxy, cada una con su propia infraestructura de control, **sin una sola dirección en común**, alimentándose plausiblemente del mismo parque de dispositivos. La cifra no coincide —ellos ven once redes de proxy, nosotros siete familias de módulo— y **no debe forzarse a coincidir**: son dos recuentos de cosas distintas, el suyo de redes comerciales de reventa y el nuestro de familias de código. Pero la **forma** del hallazgo es la misma.

> **Y la consecuencia defensiva, que es la que se suele pasar por alto.** El
> proxy residencial **no nos ataca: nos visita.** Llega a nuestros portales de
> acceso, a nuestros formularios de inicio de sesión y a nuestras pasarelas de
> pago como **tráfico doméstico de un operador legítimo del país que al
> adversario le convenga**, con reputación limpia y sin ninguno de los rasgos
> que delatan a un centro de datos. Es lo que hace fracasar las defensas
> basadas en reputación de dirección y en geografía, y es el mismo mecanismo
> que `CTI-2026-037` describió para `CovertNetwork-1658` en el contexto de un
> actor estatal. **La diferencia es el precio: aquí se alquila.**

## E-4. Tendencia y pronóstico a seis meses

<!-- cti:cards -->

| Escenario a 6 meses | Desarrollo esperado | Etiqueta |
|---|---|---|
| **Continuidad con rotación de marca** | Una o dos de las tres familias dominantes enmudece —como `Cereal2`— y otra ocupa su lugar sin que el volumen agregado baje. El parque de nodos no cambia de manos: cambia de panel | `Probable · 55–80 %` |
| **Crecimiento del eje de proxy a costa del de DDoS** | La proporción de infraestructura dedicada a proxy residencial sigue subiendo, porque es el negocio con ingreso recurrente y sin titular. El documentado giro de Aisuru de DDoS a proxy es el precedente | `Probable · 55–80 %` |
| **Desplazamiento del objetivo a otros países de la región** | El patrón brasileño se replica en Argentina, Colombia o Chile, donde también hay muchos operadores regionales de fibra con poca capacidad de absorción | `Posibilidad real · 40–60 %` |
| **Contracción real por acción policial** | Una intervención como la de principios de 2026 reduce el agregado de forma sostenida. **Precedente favorable** —805 → 251 ataques sobre 1 Tbps entre trimestres— **y precedente desfavorable**: el sucesor suele estar ya operando (`CTI-2026-040`) | `Poco probable · 20–45 %` |
| **Que esta fuente deje de estar disponible** | Es un servicio de una empresa pequeña, sin respaldo institucional declarado. **Si cierra, este informe pierde su base de datos entera** y la región pierde el feed. Es un riesgo de concentración de fuente, y está en `G-4` | `Posibilidad real · 40–60 %` |

## E-5. Decisiones que este informe pide al nivel estratégico

| # | Decisión | A quién | Coste | Por qué ahora |
|---|---|---|---|---|
| **1** | **Suscribir el feed BGP de agujero negro**, o evaluarlo formalmente y documentar la decisión de no hacerlo | Arquitectura de red · Operaciones | **Bajo**: dos sesiones eBGP y una política de importación. Plantillas publicadas para cuatro fabricantes (`X-2`) | Es la única medida de este informe que **reduce riesgo sin comprar nada**. Y 176 pares ya lo hicieron |
| **2** | **Negociar desvío ante DDoS con el tránsito ANTES de necesitarlo**, con activación automática | Arquitectura de red · Compras | Medio | **Cinco segundos de mediana** (`KJ-5`). Es la recomendación literal de A10 para este fenómeno, y la nuestra |
| **3** | **Si somos proveedor de acceso regional: asumir que somos objetivo preferente y no daño colateral** | Dirección · Riesgo | Cero decidirlo | Diecisiete operadores regionales entre los veinte más golpeados, y el 99 % de A10 en cinco de ellos |
| **4** | **Tratar el tráfico de proxy residencial como un riesgo de autenticación, no de red** | CISO · Identidad | Medio | `E-3`. Es tráfico doméstico con reputación limpia: **las defensas por dirección y por país no lo ven** |
| **5** | **No organizar la defensa por nombre de familia** | CTI · SOC | Cero | `Cereal2`: 395.887 eventos a cero infraestructura en tres semanas |
| **6** | **Dirigir notificación de abuso documentada a los cinco proveedores de alojamiento concentradores**, **y medir el resultado en direcciones vivas de la familia y no en bloques vaciados** | Legal · CTI | Bajo | El **62,6 %** de la infraestructura en cinco interlocutores (`KJ-7`). **Y la salvedad medida en la versión 1.3**: `SZJL` rehízo su huella, ampliada, en un proveedor nuevo **en un día** (`KJ-11`, `O-3.6`). La palanca sigue siendo la de mayor rendimiento; **lo que no sirve es la métrica ingenua**. El interlocutor nuevo, `AS150436` Byteplus, tiene equipo de abuso registrado en APNIC |
| **7** | **Revisar el parque de enrutadores y decodificadores de la organización y de sus trabajadores remotos** | TI · Seguridad | Medio | El nodo de estas redes es un dispositivo doméstico. **Y el mismo parque es objetivo estatal** (`E-2.1`) |
| **8** | **Asignar la atención de forma desigual y explícita entre las 33 familias** | CTI | Cero | 90,2 % de la actividad en tres. Repartir por igual es gastar el 90 % del esfuerzo en el 10 % del problema |

---

# NIVEL OPERACIONAL
### Para: Jefatura de SOC, Ingeniería de red, Threat Hunting, CTI · Horizonte: semanas

## O-1. Las 33 familias, clasificadas por lo que son y no por el orden en que la fuente las lista

<!-- cti:note type="warn" -->

> ⚠ **Cómo leer esta tabla, porque mezcla dos escalas que no son
> comparables.** La columna **«eventos acumulados»** es el contador histórico
> de la fuente y es homogénea: verificamos en §O-3.2 que dentro de una familia
> la secuencia es contigua, de modo que **es un recuento real de eventos**. En
> cambio las columnas **«objetivo principal»** y **«% región»** se calculan
> sobre **los últimos 100 eventos de cada familia**: para `Liso` eso son cuatro
> minutos de hoy, y para `Ouroboros` es su vida entera, porque tiene cuatro
> eventos en total. **Para las familias de menos de 100 eventos acumulados las
> dos últimas columnas describen toda su historia; para las grandes describen
> un instante.** No se deben comparar entre sí.

<!-- cti:table highlight="DOMINANTE|PROXY|MUDA|Brasil" -->

| Familia | Clase | Eventos acum. | C2 | Último evento | Objetivo principal (últimos 100) | % región |
|---|---|---|---|---|---|---|
| **`Liso`** | **DDoS — DOMINANTE** | **444.692** | 17 | **19-11 15:09** | **Brasil 86** | **86 %** |
| **`Cereal2`** | **DDoS — MUDA desde 30-10** | **395.887** | **0** | **30-10 11:02** | EE. UU. 71 · Brasil 25 | 25 % |
| **`Potassium`** | **DDoS — DOMINANTE** | **304.258** | 24 | 19-11 10:52 | EE. UU. 20 · P. Bajos 19 · Qatar 11 | 4 % |
| `SixSayven` | DDoS + proxy + RCE | 98.667 | 1 | 19-11 15:09 | **China 97** | 0 % |
| `BNETv2` | Puerta trasera Android | 9.947 | 2 | 19-11 14:57 | Alemania 19 · Qatar 17 · EE. UU. 17 | 1 % |
| `Kittenbotv18` | DDoS Android — muda desde 18-10 | 7.778 | **0** | 18-10 19:40 | **Irak 79** · Azerbaiyán 14 | 0 % |
| **`KATARU`** | DDoS Android + propagación ADB | 4.904 | 1 | 11-11 02:08 | **Brasil 100** | **100 %** |
| `Aisuru-DDoS` | DDoS + proxy + RCE | **792** | **31** | 19-11 15:04 | Hong Kong 44 · Alemania 28 · China 20 | 0 % |
| `Sarbot` | DDoS + proxy + RCE | 633 | 1 | 18-11 22:24 | Alemania 43 · EE. UU. 21 | 0 % |
| `SERVICER` | DDoS Android (19 métodos) | 497 | 1 | 18-11 21:40 | Qatar 38 · EE. UU. 34 | 1 % |
| `HelloBot` | DDoS + RCE | 300 | 1 | 19-11 13:31 | China 57 · Hong Kong 19 | 0 % |
| `MINIv3` | DDoS Android G11 + MIPS | 172 | 1 | 19-11 05:42 | EE. UU. 70 | 0 % |
| `Yerco` | DDoS (UDP/TCP/GRE) | 157 | 1 | 17-11 11:48 | EE. UU. 75 · R. Unido 19 | 1 % |
| `Tadashi` | DDoS + proxy + RCE | 108 | **0** | 07-10 17:55 | China 16 · Hungría 16 | 0 % |
| `KittyCattos` | DDoS MIPS (15 métodos) | 100 | **0** | 05-10 17:19 | EE. UU. 53 · Alemania 25 | 0 % |
| `Kyorij` | DDoS (UDP/TCP/GRE) | 90 | 1 | 16-11 12:12 | Vietnam 41 · India 18 | 0 % |
| `Wuming0` | DDoS ARM (10 manejadores) | 28 | **0** | 07-10 14:01 | China 24 | 0 % |
| `FF1` | DDoS Android (HTTP/2 sobre TLS) | 23 | **0** | 11-10 15:51 | Qatar 21 | 0 % |
| `Supercrone` | DDoS + proxy + RCE | 22 | 1 | 19-11 13:54 | China 9 · EE. UU. 5 | 0 % |
| `Manta` | DDoS + **minero** | 21 | **0** | 05-11 17:31 | Corea 8 · EE. UU. 6 | 0 % |
| `EZF3` | DDoS + RCE (guion horario) | 20 | **0** | 11-10 00:42 | EE. UU. 10 | 0 % |
| `Eclipse` | DDoS + RCE (orden UPDATE) | 18 | 1 | 16-11 18:48 | **Brasil 7** · China 4 | **39 %** |
| `XOR10` | DDoS + proxy + RCE | 12 | 1 | 10-11 09:27 | Alemania 7 | 0 % |
| `Ecstasy` | DDoS (defectos documentados) | 5 | **0** | 14-11 10:11 | Australia 2 | 0 % |
| `Ouroboros` | DDoS + RCE | 4 | **0** | 15-10 23:53 | EE. UU. 2 | 0 % |
| `SexyBot-linked` | DDoS ARM (14 manejadores) | **0** | **0** | — | — | — |
| **`CXFJ`** | **PROXY Android puro** | **0** | **215** | — | — | — |
| **`Aigogo`** | **PROXY Android puro (DTLS)** | **0** | **134** | — | — | — |
| **`LinkFog`** | **PROXY TCP** *(binario sin identificar)* | **0** | **46** | — | — | — |
| **`SZJL`** | **PROXY Android puro** | **0** | **46** | — | — | — |
| **`Hotota`** | **PROXY Android modular + RCE** | **0** | **24** | — | — | — |
| **`Aisuru-Proxy`** | **PROXY dedicado** | **0** | **13** | — | — | — |
| **`Titan`** | **PROXY Android puro (WebSocket)** | **0** | **9** | — | — | — |

### O-1.1 La clasificación en cuatro clases, que es lo que esta tabla sirve para producir

Aplicando el criterio de `CTI-2026-042` —clasificar antes de invertir— las 33 familias se reparten así:

| Clase | Cuántas | Cuáles | Qué merece |
|---|---|---|---|
| **Dominante activa** | **2** | `Liso`, `Potassium` | **Expediente propio.** `Liso` lo tiene: `CTI-2026-045`. **`Potassium` es la brecha `G-7`** |
| **Activa secundaria** | **7** | `SixSayven`, `BNETv2`, `Aisuru-DDoS`, `Sarbot`, `SERVICER`, `HelloBot`, `Supercrone` | **Seguimiento con umbral**: alerta si su contador crece por encima de su línea base |
| **Infraestructura de proxy** | **7** | `CXFJ`, `Aigogo`, `LinkFog`, `SZJL`, `Hotota`, `Aisuru-Proxy`, `Titan` | **Expediente conjunto, no siete.** Es un ecosistema, no siete actores (`E-3`), y es **`G-5`** |
| **Muda o residual** | **17** | `Cereal2`, `Kittenbotv18`, `KATARU`, `Tadashi`, `KittyCattos`, `Wuming0`, `FF1`, `Manta`, `EZF3`, `Ouroboros`, `Ecstasy`, `XOR10`, `Eclipse`, `Kyorij`, `Yerco`, `MINIv3`, `SexyBot-linked` | **Una línea en una lista de vigilancia.** Con **dos excepciones nombradas abajo** |

**Las dos excepciones, porque la regla ciega se equivocaría con ellas:**

- **`Cereal2` no es residual: es una familia grande que acaba de callarse.** Con 395.887 eventos acumulados y cero infraestructura viva, es el objeto más interesante de la lista de mudas, y lo que merece no es vigilancia pasiva sino **la búsqueda activa de su sucesora**, que es el método del `Anexo D` de `CTI-2026-040`.
- **`KATARU` es residual en volumen y máxima en relevancia regional**: 4.904 eventos, y **el 100 % de sus últimos 100 eventos tuvo objetivo en Brasil**. Es, además, la única familia de la lista cuya matriz de capacidades declara **propagación por ADB** —el puente de depuración de Android—, lo que la hace la candidata más plausible a crecer en un parque de decodificadores regional. **Merece seguimiento por encima de su volumen.** **Actualización de la versión 1.13: ya no es residual.** El 31-12-2026 tiene 10.632 eventos, siete controladores y ataques en curso, 99 de los últimos 100 contra Brasil (`KJ-37`, `O-3.15.1`).

## O-2. La fuente: qué es `botnet.cl`, quién la opera y cómo hay que valorarla

**Lo que es, descrito con sus propias funciones observadas:** un servicio que publica (a) un **flujo de observaciones de ataque en vivo** con objetivo, método, duración y prefijo afectado; (b) una **lista de direcciones de mando y control** con ASN, país y fechas de primera y última observación; (c) una **matriz de capacidades por familia** —DDoS, proxy residencial, ejecución remota de código— con descripciones que sólo pueden proceder de análisis de binarios; y (d) un **feed BGP de agujero negro** para consumir todo lo anterior como rutas.

**Quién la opera.** La agenda de **NANOG 98** recoge una charla titulada «Botnet.cl — Live Botnet Monitoring and BGP Feed» atribuida a **Rodrigo Peña, de Bitred Group SpA**, en la que se describe el uso de aprendizaje automático para descubrir redes de bots emergentes, seguir su actividad e identificar su infraestructura de control, y se afirma **«más de 100 ISP suscritos a nuestro feed BGP de agujero negro en dos meses»**.

**Y una salvedad que hay que poner por delante:** esa atribución procede de **un listado de ponentes de una conferencia, no del propio sitio**. No localizamos en `botnet.cl` una página de identificación de la entidad operadora, ni datos de contacto corporativo. **Es la única atribución que tenemos y se consigna con ese grado.** Para una fuente de la que depende un informe entero, es poco, y está en `G-4`.

### O-2.1 Verificación propia de la afirmación pública del operador

**Esta es la única parte de este informe en que verificamos a la fuente en lugar de usarla**, y el resultado es favorable:

| Afirmación | Dónde | Nuestra medición (19-11-2026) | Veredicto |
|---|---|---|---|
| «Más de 100 ISP suscritos en dos meses» | Agenda de NANOG 98 | **176 pares BGP establecidos distintos** en 7 países, con 2 nodos activos | **Corroborada y superada.** La interfaz declara el detalle por país: BR 126, CL 22, AR 20, US 4, MX 1, PY 1, VE 1 |
| Dos puntos de presencia | Página del feed | `rbl1.botnet.cl` → `38.7.199.217` (Chile) · `rbl2.botnet.cl` → `45.171.231.57` (São Paulo) | **Corroborada** por resolución directa |
| Uso de aprendizaje automático para descubrir familias | Agenda de NANOG 98 | **No verificable.** Es una afirmación sobre su método interno | **Sin evaluar** |
| Análisis de binarios por familia | Implícito en la matriz | **No verificable, pero el detalle es coherente con ello**: «catorce manejadores de inundación», «diecinueve métodos», «las opciones numéricas resuelven a 10», «defectos de la carga nativa documentados» | **Plausible, no verificada** |

> **Dos observaciones sobre la calidad de la fuente, y las dos son
> favorables, que es inusual en esta cartera.**
>
> La primera: **declara sus propias limitaciones por familia.** La matriz usa
> «**No** = no identificado en los binarios revisados» y «**Desconocido** =
> evidencia insuficiente» como valores distintos, y anota cosas como
> «binario del cliente aún no identificado» en `LinkFog` o «defectos de la
> carga nativa y limitaciones de HTTP permanecen documentados» en `Ecstasy`.
> **Una fuente que distingue «no lo hace» de «no lo sé» está haciendo el
> trabajo que esta cartera exige de sí misma.**
>
> La segunda: **la etiqueta de antigüedad del feed es una concesión contra su
> propio interés.** Publica una comunidad para «visto hace menos de 24 horas»
> y otra para «visto hace más de siete días», y **declara expresamente que
> entre 24 horas y siete días no se adjunta ninguna etiqueta**. Eso permite al
> suscriptor **descartar las entradas más viejas de su propio feed**, es decir,
> reducir su utilidad aparente. Una fuente que facilita que la filtres a la
> baja está más interesada en acertar que en parecer grande.

### O-2.2 El error que este informe estuvo a punto de publicar

**Lo que ocurrió, en orden.** La interfaz de consulta de eventos admite un parámetro de familia. Al recolectar, no lo usamos: pedimos la ruta sin parámetros y paginamos catorce veces, obteniendo **1.400 eventos** con su cursor de continuación, su contador de secuencia y su marca de agua. Todo tenía el aspecto del flujo general.

**El análisis de esos 1.400 eventos daba una historia limpia y coherente:** una sola familia, `Cereal2`, con el **81,9 % de sus objetivos en Estados Unidos** y un solo proveedor de alojamiento —`PEG TECH INC`, `AS398823`— recibiendo **1.136 de los 1.400 eventos**; duración mediana de 60 segundos; puerto 80 en el 85 % de los casos. De ahí salían dos conclusiones: que **`Cereal2` era la familia dominante del ecosistema** y que **el objetivo principal de esta actividad era un proveedor de alojamiento estadounidense**.

**Las dos son falsas.** La consulta sin parámetros devuelve, **en silencio y sin ningún aviso en la respuesta**, únicamente los eventos de `Cereal2` — una familia **muda desde el 30 de octubre** — con su histórico congelado. El flujo real de ese momento era otro: `Liso` con el 92,4 % de los eventos y **Brasil con el 80,2 % de los objetivos**.

**Cómo se detectó, y es lo menos tranquilizador del episodio:** no por una comprobación metódica, sino porque **la portada del sitio mostraba a `Liso` atacando a operadores brasileños en el mismo minuto en que nuestros datos decían que sólo había `Cereal2` atacando a un proveedor estadounidense**. Fue una contradicción visible, por casualidad, entre dos vistas del mismo servicio.

**La verificación posterior, con cuatro consultas de control:**

| Consulta | Eventos | Familias | Marca de agua | Ventana |
|---|---|---|---|---|
| sin parámetros | 100 | **`cereal2` 100** | 395.887 | 30-10, 10:39 → 11:02 |
| `family=all` | 100 | `liso` 96 · `sixsayven` 4 | **1.269.333** | **19-11, 15:05 → 15:09** |
| `family=liso` | 100 | `liso` 100 | 444.670 | 19-11, 15:05 → 15:09 |
| `family=all&limit=5` | 5 | `liso` 5 | 1.269.333 | 19-11, 15:09 |

**Las marcas de agua lo cierran:** 395.887 sin parámetros frente a 1.269.333 con `family=all`. La consulta por omisión estaba devolviendo **el 31 % del flujo**, y además el tramo congelado de una familia inactiva.

> **La lección, y es la razón de que este error esté escrito en lugar de
> borrado.** `O-2.2` de `CTI-2026-037` estableció que **cuando los hechos
> verificados forman una explicación elegante, ése es el momento de mayor
> riesgo de la colección**. Ese caso era un adversario y una fuente humana.
> **Este es el mismo fallo con una interfaz automatizada, y es peor en un
> sentido concreto: aquí no hubo ninguna señal de que faltara algo.** La
> respuesta era bien formada, paginaba, traía contadores crecientes y un
> cursor que funcionaba. **Un parámetro ausente no produce un error; produce
> una respuesta a otra pregunta.**
>
> Y hay un agravante que conviene asumir: **los datos falsos eran más
> interesantes.** «Una familia dominante atacando a un proveedor
> estadounidense» es una historia más limpia que «veintiséis familias de
> actividad desigual atacando a diecisiete operadores regionales
> brasileños». **La hipótesis cómoda venía incorporada en el valor por
> omisión de la interfaz**, y eso es exactamente la trampa que el `Anexo D`
> intenta cerrar.

## O-3. La medición: método y resultados

### O-3.1 Qué se recogió

| Conjunto | Volumen | Método | Para qué sirve |
|---|---|---|---|
| **Direcciones de mando y control** | **573** | Consulta del agregado completo | `KJ-1`, `KJ-7`, `A.2`, `A.3` |
| **C2 por familia** | 33 consultas, **572 atribuidas** | Una consulta por familia | `KJ-2`, `KJ-9`, `O-1` |
| **Flujo de eventos mezclado** | **2.500 únicos**, 97 min | 25 páginas con `family=all` y cursor | `KJ-1`, `KJ-4`, `KJ-5` |
| **Eventos por familia** | 33 × hasta 100 | Una consulta por familia | `O-1`, contadores acumulados |
| **Contigüidad de secuencia** | 800 eventos de `Liso` | 8 páginas de una sola familia | **Validación de `KJ-3`** (§O-3.2) |
| **Pares BGP** | 176, 7 países | Consulta del agregado de la tabla de clasificación | `KJ-6`, `O-5` |
| **Matriz de capacidades** | 33 familias × 3 ejes | Lectura de la página del feed | `O-1`, `E-3` |

**Y una decisión de conducta de la colección que conviene declarar:** todas las consultas se hicieron contra la **interfaz pública de consulta** del servicio, con cadencia baja, identificándonos con un agente de usuario genérico de cliente de investigación, **sin credenciales, sin eludir ningún control y sin acceder a nada que el sitio no sirva a cualquier visitante**. El muestreo longitudinal lanzado al cierre hace **una petición cada 90 segundos**. No se estableció sesión BGP con el feed.

### O-3.2 La validación que hace utilizable el `KJ-3`, y el error de diseño que tuvo antes

Los contadores acumulados son la base de la afirmación de que tres familias concentran el 90,2 % de la actividad. Antes de usarlos había que saber **si son recuentos de eventos o identificadores con huecos**.

**La primera prueba estuvo mal diseñada.** Tomamos los 2.500 eventos del flujo mezclado y comprobamos la contigüidad de su número de secuencia: salió un rango de 444.700 para 2.500 eventos, es decir **442.200 huecos**, y la conclusión aparente era que el contador no sirve.

**Era un error nuestro, no de los datos.** En el flujo mezclado **cada evento lleva la secuencia de su propia familia**, de modo que mezclar familias es mezclar espacios de numeración distintos: los huecos son inevitables y la prueba no mide nada.

**La prueba correcta, dentro de una sola familia:** 800 eventos consecutivos de `Liso`, secuencias de 443.929 a 444.728, **rango de exactamente 800 para 800 eventos: cero huecos**. Por tanto, dentro de una familia la secuencia es contigua y **el contador es un recuento real de eventos acumulados**. `KJ-3` se sostiene.

### O-3.3 Lo que midió el flujo en vivo

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `2.500` | Eventos únicos de la ventana | 97 minutos, 13:33–15:11 UTC del 19-11-2026 |
| `25,6` | Eventos por minuto, media | Cadencia sostenida, no un pico |
| `5` | Familias distintas observadas atacando | De 33 en seguimiento. `Liso` 92,4 %, `SixSayven` 5,9 % |
| `69` | ASN objetivo distintos | De los cuales 17 brasileños entre los 20 más golpeados |
| `258` | Prefijos objetivo distintos | El ataque se reparte por subredes del mismo operador |
| `550` | Eventos contra un solo operador | `Halver LTDA`, `AS274564`, Brasil |
| `23,2 %` | Segundos con dos o más ataques simultáneos | 580 de 985 segundos con actividad |
| `11` | Máximo de ataques en un mismo segundo | Contra **seis prefijos distintos del mismo operador** |

### O-3.5 Verificación en una segunda ventana independiente *(añadido en la versión 1.1)*

El control 5 del `Anexo D` —**medir dos ventanas separadas antes de afirmar una proporción**— era el único que la versión 1.0 **no pudo ejecutar antes de emitir**. El muestreo longitudinal lanzado al cierre lo permitió horas después, y **el resultado es favorable**:

| Medida | Ventana 1 *(13:33–15:11, 2.500 ev.)* | **Ventana 2** *(15:11–15:31, 572 ev.)* | **Ventana 3** *(15:31–15:45, 357 ev.)* |
|---|---|---|---|
| **Objetivos en Brasil (global)** | **80,2 %** | **76,9 %** | **73,1 %** |
| `Liso` sobre el total de eventos | 92,4 % | 92,1 % | **88,0 %** |
| **Objetivos de `Liso` en Brasil** | 86,9 % | 83,5 % | **83,1 %** |
| Pulsos de 5 s en `Liso` | 79,2 % | 82,4 % | **82,5 %** |
| Operador más atacado | `Halver LTDA` | `Halver LTDA` | **`Halver LTDA`** |
| Familias observadas atacando | 5 | 4 | 4 |

**Y las tres ventanas juntas enseñan algo que dos no enseñaban, que es la razón de haber añadido la tercera.** La proporción **global** de objetivos brasileños **desciende de forma monótona**: 80,2 → 76,9 → 73,1. Pero la proporción de objetivos brasileños **de `Liso`** se queda prácticamente clavada: 86,9 → 83,5 → 83,1. **Lo que se mueve no es la selección de objetivos de ninguna familia: es la mezcla de familias.** `Liso` baja del 92,4 % al 88,0 % del flujo, y el hueco lo ocupan `SixSayven` —que apunta a China— y `BNETv2`, de modo que **el agregado se desplaza sin que nadie cambie de conducta.**

> **La consecuencia de método, y es importante para cualquiera que use esta
> fuente: el agregado de este ecosistema es una media ponderada por una mezcla
> inestable, y por tanto es la cifra menos informativa que se puede extraer.**
> «El 80 % de los ataques van contra Brasil» es verdadero para una ventana y
> engañoso como caracterización, porque cambia cuando una familia sube o baja
> su ritmo. **La magnitud estable es la de cada familia por separado.** Es la
> misma lección que `KJ-3` daba desde otro ángulo —tres familias concentran el
> 90 %— y aquí se convierte en una instrucción: **medir por familia, no en
> agregado.**

**Qué sostiene esto y qué no.** Sostiene que **las proporciones por familia no eran un accidente de la ventana**: las de `Liso` se mueven menos de 3,8 puntos en tres mediciones y el operador más atacado es el mismo en las tres. **No sostiene** que sean la medida del mes: **las dos ventanas son del mismo día y de la misma tarde**, separadas por minutos, no por días. Un fenómeno con ciclo diario o semanal seguiría invisible.

**Y una observación sobre la honestidad del control:** el tramo 15:11–15:31 es **estrictamente posterior** a la primera ventana y no comparte un solo evento con ella, lo que se verificó por identificador. Si se hubiera usado el acumulado completo de la serie —que solapa con la ventana 1— la coincidencia habría sido artificialmente buena. **La comprobación vale porque se hizo sobre el tramo disjunto, y eso había que decidirlo antes de mirar el resultado.**

La instantánea de infraestructura también se repitió: **573 direcciones a las 15:08 y 574 a las 15:24**. Estabilidad en quince minutos, lo que es coherente con una mediana de vida de 5,2 días.

### O-3.4 La estructura del alojamiento: dos huellas disjuntas y doce bloques compartidos

Esta sección se construyó al final del expediente, cruzando las 33 consultas por familia con los bloques `/24` de cada dirección, y **produjo el resultado más estructural del informe**.

**Primer resultado: los dos negocios no se tocan.**

| Medida | Proxy residencial | DDoS y mixtas | Compartido |
|---|---|---|---|
| Direcciones | 487 | 85 | **0** |
| Bloques `/24` | **144** | **62** | **0** |
| Sistemas autónomos | 35 | 26 | **4 de 57** |

**Ni un bloque de 206 aloja a la vez una familia de proxy y una de DDoS.** Eso es un hecho sobre dónde se compra el alojamiento, y es la razón por la que `H-2` baja de «posibilidad real» a «poco probable»: **un sesgo de clasificación de binarios no puede producir una separación geográfica del alojamiento**, porque el clasificador no mira el bloque.

**Y la huella de cada negocio tiene carácter distinto**, lo que encaja con la economía de `E-3`:

| Negocio | ASN dominantes | Perfil |
|---|---|---|
| **Proxy** | Zenlayer (169) · GoCodeIT (60) · Alibaba US Technology (52) · Tube-Hosting (42) · CDS Global Cloud (30) | **Volumen y capilaridad**: proveedores grandes, bloques enteros, decenas de direcciones contiguas |
| **DDoS** | DigitalOcean (30) · Blatant Technologies (11) · UAB Host Baltic (6) · Lanit Technology (6) · RouterHosting (5) · The Constant Company (3) | **Unidades sueltas y desechables**: servidores virtuales de proveedores pequeños, pocas direcciones por ASN |

**Segundo resultado: los doce bloques compartidos, y el vínculo que sugieren.**

| Bloque | Dir. | Familias | ASN |
|---|---|---|---|
| `66.92.19.0/24` | 32 | **`CXFJ` · `Hotota` · `LinkFog`** | `AS62610` Zenlayer |
| `66.92.17.0/24` | 22 | **`CXFJ` · `Hotota` · `LinkFog`** | `AS62610` Zenlayer |
| `141.98.10.0/24` | 6 | **`Aisuru-DDoS` · `Eclipse`** | `AS209605` UAB Host Baltic |
| `199.190.45.0/24` | 6 | `Hotota` · `LinkFog` | `AS62610` Zenlayer |
| `128.14.146.0/24` | 5 | `CXFJ` · `LinkFog` | `AS62610` Zenlayer |
| `107.151.198.0/24` | 4 | `CXFJ` · `Titan` | `AS62610` Zenlayer |
| `98.96.225.0/24` | 4 | `Hotota` · `LinkFog` | `AS62610` Zenlayer |
| `98.96.240.0/24` | 4 | `Hotota` · `LinkFog` | `AS62610` Zenlayer |
| `107.151.209.0/24` | 3 | `Hotota` · `LinkFog` | `AS62610` Zenlayer |
| `128.14.145.0/24` | 3 | `Hotota` · `LinkFog` | `AS62610` Zenlayer |
| `69.165.76.0/24` | 3 | `Hotota` · `LinkFog` | `AS62610` Zenlayer |
| `66.93.173.0/24` | 2 | `CXFJ` · `Hotota` | `AS62610` Zenlayer |

**Lo que sostiene y lo que no.** `Hotota` y `LinkFog` coinciden en **seis bloques distintos**, y `CXFJ` con una u otra en cuatro más. Eso **no demuestra que sean el mismo operador**: once de los doce bloques están en el mismo proveedor, y un proveedor grande con asignación por bloques puede colocar a clientes distintos en direcciones vecinas. **Pero seis coincidencias no son una.**

**La prueba discriminante que lo resolvería, y que no podemos hacer:** si las direcciones de `Hotota` y `LinkFog` dentro de un mismo `/24` fueran **contiguas o alternas** —es decir, asignadas en el mismo lote— el vínculo sería fuerte; si están dispersas por el bloque, es coincidencia de proveedor. **Requiere la lista completa ordenada por dirección, que tenemos, y una decisión sobre qué cuenta como contiguo, que no está establecida.** Queda como `G-11`.

**Y el caso de `141.98.10.0/24` merece nota aparte**, porque es el único solapamiento entre dos familias de **DDoS** y porque enfrenta a la familia a la que se atribuye el récord mundial con una familia residual de 18 eventos. Si `Aisuru-DDoS` y `Eclipse` comparten alojamiento, la lectura más económica es que **`Eclipse` sea una herramienta o una prueba del mismo entorno**, y no una operación independiente. Es *poco probable* *(20–45 %)* con **confianza baja**, es una sola coincidencia, y se consigna para que alguien con muestras lo compruebe.

### O-3.6 La migración de `SZJL`: el bloque que se vació y el proveedor que apareció *(añadido en la versión 1.3)*

**Cómo se encontró, porque importa para el método.** El parte de vigilancia del
22-11-2026 señaló tres direcciones nuevas y nada más. La migración **no apareció
en ningún parte diario**, y la razón es un límite del instrumento que conviene
escribir: **el parte compara el día con el día anterior, y un concentrador que
entra completo en una sola jornada aparece una vez como noventa y dos candidatos
sueltos y nunca más.** Se encontró porque se remidieron los agregados
publicados en `A.2` y `A.3` contra la fuente, que es una comprobación distinta
de un delta diario.

**Lo que midió la remedición del 22-11-2026**, contra las cifras que el informe
publicó el 19-11:

| Sistema autónomo | 19-11 | 22-11 | Delta |
|---|---|---|---|
| `AS62610` Zenlayer | 147 | **163** | **+16** |
| **`AS150436` Byteplus Pte. Ltd.** | **—** | **92** | **nuevo** |
| `AS835` GoCodeIT | 58 | 63 | +5 |
| `AS49581` Tube-Hosting | 42 | 43 | +1 |
| `AS63199` CDS Global Cloud | 30 | 30 | 0 |
| `AS14061` DigitalOcean | 30 | 32 | +2 |
| **`AS45102` Alibaba (US) Technology** | **45** | **29** | **−16** |
| `AS403005` Blatant Technologies | 11 | 5 | −6 |

Y a nivel de bloque, los dos movimientos que se corresponden:

| Bloque | 19-11 | 22-11 | Familia |
|---|---|---|---|
| `43.117.72.0/24` *(`AS45102`)* | **43** | **20** | `SZJL` |
| **`101.47.51.0/24`** *(`AS150436`)* | **—** | **69** | **`SZJL`** |
| **`101.47.50.0/24`** *(`AS150436`)* | **—** | **21** | **`SZJL`** |

**Las 92 direcciones de Byteplus declaran todas la misma fecha de primera
observación —`2026-11-21`— y las 92 pertenecen a `SZJL`.** La familia pasa de 46
direcciones a 115. **No es un repliegue: es un traslado con ampliación.**

**La verificación de registro, en fuente primaria.** `AS150436` es
`BYTEPLUS-AS-AP`, Byteplus Pte. Ltd., Singapur, y el prefijo
`101.47.0.0 – 101.47.63.255` está asignado como `ALLOCATED NON-PORTABLE` a
`BYTEPLUS-SG`. **Tiene equipo de respuesta a incidentes registrado**
—`IRT-BYTEPLUS-SG`— con dirección de abuso publicada en el propio registro. Eso
importa para `E-5.6`: **el interlocutor nuevo es nominal y está en el RDAP**, no
hay que buscarlo.

> **La lectura que cambia una recomendación.** `E-5.6` propone la notificación
> de abuso documentada a los cinco proveedores concentradores como la palanca de
> mayor rendimiento, y **sigue siendo cierto**. Lo que esta medición añade es el
> **denominador que faltaba**: el operador de `SZJL` reconstituyó su huella, más
> grande, en otro proveedor **en un día**. De modo que la métrica de éxito de
> una campaña de notificación **no puede ser «el bloque se vació»**, porque un
> bloque vaciado es compatible con una migración exitosa del adversario. **La
> métrica tiene que ser el recuento total de direcciones vivas de la familia**,
> y esa cifra, para `SZJL`, **subió un 150 % la misma semana en que su bloque
> principal perdió la mitad.**

### O-3.7 Verificación del clasificador por huella de servicio, y las tres direcciones que no encajan *(añadido en la versión 1.3)*

**El problema que resuelve.** `G-1` pregunta si el solapamiento cero de `KJ-9`
es del ecosistema o del clasificador, y propone como remedio *un correo al
operador de la fuente*. Hay una vía más barata y que no depende de que nadie
conteste: **medir la infraestructura que la fuente nombra, desde fuera, y ver si
la separación que ella declara aparece también en el servicio expuesto.**

**Método.** 27 direcciones —tres por familia, elegidas por orden de dirección
dentro de cada lista—, consultadas en Shodan el 22-11-2026, registrando
etiquetas, puertos y retos de autenticación de proxy.

| Familia | Clase declarada | Con etiqueta `proxy` | Huella de servicio |
|---|---|---|---|
| `CXFJ` | proxy | **3 de 3** | 22, 111 + **abanico 12337–12406**, reino `Proxy` |
| `Aigogo` | proxy | **3 de 3** | 22, 1080/8081 + **abanico 10000–10xxx**, reino `proxy` |
| `SZJL` | proxy | **3 de 3** | 22 + abanico amplio de puertos bajos |
| `Titan` | proxy | 2 de 3 | 22, **8888, 8889, 9100, 51001**, reino `Restricted` |
| `LinkFog` | proxy | 0 de 3 | 1080, 8080, 9000, 9101 — **puertos de proxy sin etiqueta** |
| `Hotota` | proxy | sin datos | **las tres sin puertos observados** |
| **`Liso`** | **DDoS** | **0 de 3** | 22, 80, 443 — certificado autofirmado |
| **`Potassium`** | **DDoS** | **0 de 3** | 22, 80, 443 — etiqueta `cloud` |
| **`SixSayven`** | **DDoS** | **0 de 3** | 23, 80, 554, 4567 — **perfil de dispositivo doméstico** |

**El resultado es asimétrico y por eso es útil.** Las nueve direcciones de las
tres familias de DDoS **no presentan ni una sola señal de proxy**; las de las
familias de proxy la presentan en once de dieciocho, y los siete casos sin
señal son **ausencias de dato** —`Hotota` sin puertos observados, `LinkFog` con
puertos de proxy pero sin etiqueta— **y no contraejemplos**. Es decir: la huella
**no produce ningún falso cruce**, que es la propiedad que hacía falta.

**Lo que esto le hace a `H-2`.** La etiqueta de un escáner de Internet y un
reino de autenticación HTTP son productos de la infraestructura observada, **no
del clasificador de binarios de `botnet.cl`**. Dos medidas que no comparten
mecanismo coinciden, y eso es lo que **baja `H-2` de «posibilidad real» a «poco
probable»**. `G-1` sigue abierta en su forma estricta —seguimos sin saber si una
dirección puede llevar dos familias—, pero **la duda sobre si las dos clases son
reales queda sustancialmente reducida sin depender de la fuente.**

### O-3.7.1 Las tres direcciones nuevas, y por qué NO se publican para bloqueo

Las tres direcciones que el parte del 22-11 señaló —`121.91.237.218`,
`121.91.238.159`, `121.91.242.135`— **comparten exactamente el patrón de las
familias de proxy** y, a la vez, **no son atribuibles a ninguna**:

- **Huella propia y consistente en las tres.** Puertos **22, 111 y 9009**, más un
  abanico en **18000–18021**. Cada puerto del abanico responde
  `407 Proxy Authentication Required` con la cabecera **`x-proxy-agent: atlas`**
  y reino `atlas`; el **9009** responde con un reino distinto, `gateway`, y
  cabeceras propias `X-Proxy-Code` y `X-Proxy-Message`. **La huella es idéntica
  en las tres direcciones**, lo que las agrupa; y **no coincide con ninguno de
  los tres reinos conocidos** (`Proxy`, `proxy`, `Restricted`), lo que las separa
  de las familias catalogadas.
- **La fuente las atribuye a `Aisuru-Proxy`, y llegar a eso costó un error
  propio que conviene dejar escrito.** La primera consulta por familia las
  declaró huérfanas: se interrogaron las 33 familias una a una y ninguna las
  contenía. **El fallo era nuestro y no de la fuente.** La interfaz exige el
  identificador de familia **en minúsculas y con guion**, y nuestra
  normalización convertía el guion en subrayado, de modo que `aisuru-ddos`,
  `aisuru-proxy` y `sexybot-linked` devolvían «familia desconocida» —un `404`
  bien formado— mientras las otras treinta respondían con normalidad.
  **Treinta aciertos hicieron verosímiles tres fallos.** Con el identificador
  correcto, `aisuru-proxy` devuelve **trece direcciones y las tres están entre
  ellas**, y el reparto por clase **sí es recomputable**: 556 de 625
  direcciones —el 89,0 %— pertenecen a las siete familias de proxy. *La lección
  es la del `Anexo D` vuelta del revés:* allí el peligro era una respuesta
  válida a una pregunta que no habíamos hecho; **aquí fue un error silencioso
  en nuestro propio formateo de la pregunta, y produjo una brecha inexistente
  que estuvo escrita en el borrador de esta versión.** Un `404` de una interfaz
  ajena merece la misma desconfianza que un `200`.
- **Ninguna corroboración externa.** ThreatFox: sin resultado. AbuseIPDB:
  **0 informes y puntuación 0**. GreyNoise: no las conoce. OTX: **0 pulsos**.
  Búsqueda abierta del agente `atlas` con el patrón de puertos: **sin
  corroboración** — la brecha se declara en lugar de rellenarse.
- **El registro, verificado documentalmente, y aquí se refutó una hipótesis.** El
  prefijo `121.91.224.0/19` **parece espacio de APNIC y no lo es**: el RDAP de
  APNIC devuelve un objeto `STUB` con país `ZZ` y sin titular, lo que invita a
  pensar en espacio huérfano o secuestrado. **No lo es.** El fichero de
  transferencias de APNIC registra el bloque como **transferido de Iseek
  Communications Pty Ltd (AU) a ARIN el 2020-12-22, destinatario `RL-859`**, y
  `RL-859` es **la misma entidad que ARIN da como registrante de `AS398465`,
  Rackdog, LLC**. El prefijo lo anuncia ese mismo ASN, **visto por 322 de 322
  pares de la colección de rutas**. Es decir: **espacio legítimamente
  transferido y anunciado por su titular. La hipótesis de secuestro queda
  refutada**, y conviene dejarla escrita porque era la lectura más natural de lo
  que devuelve el RDAP.

> **Y la decisión de higiene, que es la razón de que estas tres direcciones no
> entren todavía en los agregados planos.** Son **mando y control según una sola
> fuente**; esa fuente **sí las atribuye a `Aisuru-Proxy`** y su huella de
> servicio concuerda, pero **cuatro servicios independientes no tienen nada
> contra ellas** y **llevan menos de veinticuatro horas observadas**. La regla de
> `cti_enriquecer` aplicada aquí es la misma que en el resto de la cartera: **una
> coincidencia que remite a la fuente que ya citas no es una segunda fuente**, y
> aquí no hay ni coincidencia. **Publicarlas hoy para bloqueo sería elevar la
> confianza de una fuente única por el acto de citarla.** Van en `A.9` con tipo
> `artefacto`, confianza **moderada para la clase y baja para la atribución**, y
> acción permitida **vigilancia y caza retrospectiva, expresamente NO bloqueo**
> —con la regla de salida escrita: **si persisten a los catorce días pasan a
> `ipv4`**, porque entonces la objeción ya no será la evidencia sino la inercia.

### O-3.7.2 Un hallazgo sobre el enriquecimiento que se transfiere a toda la cartera

Al resolver el ASN de estas tres direcciones, **cinco fuentes dieron tres
respuestas distintas**:

| Fuente | Qué dijo | ¿Correcto? |
|---|---|---|
| `botnet.cl` | `AS398465` Rackdog, LLC · US | **sí** |
| Shodan | `AS398465` Rackdog, LLC | **sí** |
| RDAP de APNIC | objeto `STUB`, país `ZZ`, **sin titular** | inútil, no incorrecto |
| **AbuseIPDB** | **«CABLE & FIBERLINK», `cablefiberlink.com`** | **no** |
| **OTX** | **`AS701` Verizon** | **no** |

**Lo que lo resolvió no fue el RDAP, fue el fichero de transferencias
inter-RIR.** Y la causa del desorden es estructural: **cuando un prefijo cambia
de registro regional, el RIR de origen deja un objeto de relleno y los servicios
que cachean geolocalización o titularidad se quedan desactualizados durante
años.** La consecuencia práctica para esta cartera: **el campo «proveedor» de un
indicador no es verificable por consenso de servicios de enriquecimiento**, y
para cualquier dirección cuyo prefijo parezca de un RIR distinto del ASN que la
anuncia, **la comprobación barata es el fichero de transferencias del RIR de
origen**. Se consigna aquí y no sólo en el utillaje porque **dos de los cinco
servicios que esta cartera usa a diario se equivocaron en el mismo dato**.

### O-3.8 Los dos patrones de aprovisionamiento de `CXFJ`, que no son el mismo y piden cazas distintas *(añadido en la versión 1.6)*

La medición de hoy separa con claridad **dos conductas** dentro de la misma
familia, y la distinción es operativa:

| Patrón | Firma medible | Ejemplos del 01-12-2026 | Qué implica |
|---|---|---|---|
| **Rango alquilado** | **Consecutividad alta y alta simultánea**: todas las direcciones del bloque entran el mismo día y son contiguas | `15.204.3.0/24` (12 de 12 consecutivas, un solo día) · `152.233.68.0/24` (6 de 6) · `178.107.58.58–62` (5 de 5) | **El proveedor le asignó un rango.** La notificación de abuso puede retirar el bloque entero de golpe, y el escaneo propio puede anticipar el resto del rango |
| **Direcciones sueltas** | **Rachas de 1 o 2 y altas repartidas en muchos días** dentro de un mismo `/24` | `66.92.19.0/24` (30 direcciones en **diez** días distintos, racha máxima 2) · `66.92.17.0/24` (20 en **once** días) | **Va pidiendo direcciones una a una.** Retirar el bloque no es posible; lo que rinde es la vigilancia continua del `/24` |

**Y el dato que ordena la escala:** de las 206 direcciones de `CXFJ`,
**131 —el 63,6 %— aparecieron el mismo día, el 13-11-2026**, y desde entonces la
familia añade entre una y seis direcciones **casi todos los días**, incluidas
**seis hoy**. El 13-11 no fue crecimiento: fue un salto de escalón.

### O-3.9 El estado medido de tres disparadores de este informe *(añadido en la versión 1.6)*

El `O-8` de este informe declaró disparadores para que alguien los comprobara.
Medidos el 01-12-2026 sobre las **519 de 535 direcciones del feed a las que
pudimos atribuir familia**:

| Disparador | Qué pedía | Estado al 01-12-2026 |
|---|---|---|
| **`I-1`** | Una dirección con dos comunidades de familia, que resolvería `G-1` | **NO cumplido, y ahora medido:** de las 519 direcciones atribuidas, **ninguna aparece en dos familias**. `G-1` sigue abierta, y por primera vez con una medición detrás en vez de una ausencia de observación |
| **`I-8`** | Que `Eclipse` recupere infraestructura viva, lo que reabriría el único solapamiento entre dos familias de DDoS y resolvería `G-12` | **NO cumplido:** `eclipse` devuelve **cero direcciones**. `G-12` sigue abierta |
| **`I-9`** | Que el recuento total de `SZJL` baje de 115 —«la primera señal de remediación real y no de migración» | **CUMPLIDO y sostenido:** `szjl` tiene **tres direcciones**, nueve días después de la migración que `A.10` midió a dos días. **Pero véase `KJ-17` antes de leerlo como éxito:** `CXFJ` hizo en tres semanas lo que `SZJL` dejó de hacer, y el ecosistema total **subió** de 524 a 535 |

*Y una observación de método sobre `cereal2`:* la consulta por esa familia
devuelve cero direcciones **con una marca de última actualización del
2026-11-05**. El feed conserva la marca de la última vez que la familia tuvo
movimiento, de modo que **una familia muda se distingue de una familia retirada
por la antigüedad de su marca**, y no por el recuento. Es la aplicación directa
de la lección de `O-3.6`: **la ausencia en un feed no es retirada.**

## O-3.10 La medición del 6 de diciembre de 2026: una corrección propia, una reconstitución y un recuento que se desinfla *(añadida en la versión 1.7)*

<!-- cti:detalle -->

### 1 · La corrección propia: el nombre del ASN no dice si el rango es de una CDN

El feed entrega, por dirección, el número y el nombre del sistema autónomo. Para los seis
valores de `A.11` ese nombre era **«Datacamp Limited»**, que no dice nada: ese proveedor
vende servidor dedicado y opera una red de distribución de contenido. **Lo que lo dice es
el nombre del objeto de rango en el registro**, y una consulta pública basta:

| Prefijo publicado | Nombre del ASN | **Nombre del objeto de rango** | Direcciones nuestras | Acción que llevaban |
|---|---|---|---|---|
| `152.233.68.0/23` | Datacamp Limited | **`CDN77-SGP`** | **6** | «Bloqueo por el feed» |
| `79.127.208.0/24` | Datacamp Limited | **`CDN77-SAO`** | **1** | «Bloqueo por el feed» |

**Las siete estaban en `ioc_ipv4.txt`**, que es exactamente la lista cuya función es el
bloqueo. El alcance, medido prefijo a prefijo sobre los **37 prefijos `ipv4`** que este
informe y `CTI-2026-045` publican: **2 prefijos y 7 de 89 direcciones, el 7,9 %**. Los
otros 35 resultan ser rangos de cliente o de alojamiento —`OVH-CUST`, `DIGITALOCEAN`,
`LINODE`, `ZENLAYER`, `UCLOUD`, `MACLOUD`— que **sí** son de un solo cliente y cuyo
bloqueo no alcanza a terceros.

> **La regla que sale de aquí, en una línea:** un rango cuyo objeto de registro lleva
> `CDN`, `EDGE`, `CACHE` o `ANYCAST` en el nombre **no produce indicadores de bloqueo por
> dirección**, aunque el nombre del sistema autónomo parezca el de un alojamiento común.
> La comprobación cuesta una consulta por prefijo y no por dirección.

### 2 · `Aisuru`: nueve meses después de la operación, el mismo proveedor y el mismo `/20`

| Medida | **Marzo de 2026** (informe del reportante, antes de la operación) | **05-12-2026** (feed, medición propia) |
|---|---|---|
| Direcciones de `Aisuru` en AS14061 | **42** | **20 nuevas en un día** |
| Solapamiento de `/24` | ninguno | **ninguno: 20 direcciones, 20 `/24`** |
| Coubicación en `/20` | seis casos sobre 99 instancias | **un caso sobre 20** |
| `/20` citado como ejemplo | `206.189.96.0/20` | **`206.189.106.9` cae dentro** |

Entre las dos columnas hay una operación policial internacional que, según la cobertura
secundaria, neutralizó cerca de mil servidores de mando y control de esta familia y de
`Kimwolf`, con participación del propio proveedor. **El patrón de alojamiento sobrevivió
intacto a la operación**: mismo sistema autónomo, misma dispersión de un `/24` por
dirección, misma tasa de coubicación en `/20`, y una dirección en el mismo `/20` que el
reportante había puesto por escrito como ejemplo.

<!-- cti:note type="warn" -->

> **La corroboración aquí es circular y hay que decirlo.** El reportante del feed de hoy y
> el autor del informe de marzo **son la misma organización**. Eso no invalida la
> comparación: la hace posible, porque es el mismo instrumento aplicado dos veces. Lo que
> impide es tratar la coincidencia como confirmación por fuentes independientes. Es la
> regla `N6` de la compuerta de enriquecimiento, y es la misma lección que `CTI-2026-045`
> aprendió con cuatro direcciones de este mismo reportante. **Por eso las veinte van a
> vigilancia y no a bloqueo.**

Dos direcciones más del mismo día llevan la etiqueta `Jackskid`/`rctea`, la familia que
`CTI-2026-045` trata a fondo y que figuraba también entre las desarticuladas en marzo.

### 3 · El recuento de candidatos del día, que se desinfla en un 75 %

| Qué | Direcciones | Lectura |
|---|---|---|
| Candidatos a indicador que el parte propone | **212** | Cifra de partida |
| `152.233.84.1` a `.101`, `CDNEXT-SAO` | **101** | Tramo **sin un hueco**; pasarelas de proxy comercial |
| `95.177.96.193` a `.251`, `CDNEXT-SAO` | **59** | Igual, mismo punto de presencia |
| `37.19.211.146`, misma etiqueta | **1** | Igual |
| **Subtotal no ingerible por ser borde de CDN** | **161 (75,5 %)** | **`KJ-20`** |
| AWS Global Accelerator: dos direcciones | **2** | **Anycast compartido**; véase abajo |
| **Quedan como candidatos reales** | **~49** | De los cuales 20 son `Aisuru` |

**Las dos de Global Accelerator merecen su propia frase**, porque son el caso más limpio de
`R4` que esta cartera ha medido. Entraron en el feed **con un milisegundo de diferencia**
el 02-12-2026 y siguen vivas. El propio proveedor publica sus rangos con el servicio al
que pertenece cada uno, y las dos caen en rangos declarados **`GLOBALACCELERATOR`**: son
**direcciones anycast que hacen de fachada de los puntos finales de clientes
arbitrarios**. Bloquear una no alcanza a un adversario: alcanza a quien comparta
acelerador. **Ninguna de las dos tiene registro en el segundo reportante consultado.**

### 4 · Lo que el feed no trae, y por eso ninguna de sus direcciones es ingerible sola

Cada entrada del feed de mando y control tiene **seis campos**: dirección, número y nombre
de sistema autónomo, código de país, primera y última observación. **No trae familia, ni
puerto, ni tipo de amenaza.** La atribución de familia de todo este apartado —`AppSalt`,
`Aisuru`, `Jackskid`— sale de cruzarlo **dirección a dirección** con un segundo
reportante. **Sin ese cruce no se puede escribir la acción permitida**, que es el campo
que convierte un valor en indicador: no se puede decidir si una dirección es un servidor
del adversario, el borde de una CDN o una pasarela de un producto comercial.

## O-3.11 La medición del 9 de diciembre de 2026: un puerto que no era constante, un proveedor que vuelve y un tercer borde de CDN *(añadida en la versión 1.8)*

### O-3.11.1 La corrección de `KJ-15`, con el defecto exhibido

**La versión 1.5 publicó que el puerto `7193` es el indicador duradero de `Potassium`**, sobre la
medición de que **28 de 28** direcciones de la familia escuchaban ahí. La medición era correcta
para lo que midió: una ventana de **siete días** del reportante.

**Sobre el conjunto completo que ese mismo reportante devuelve para la familia, el puerto no es
constante.**

<!-- cti:table highlight="24,9" -->

| Puerto | Indicadores | Proporción de 489 |
|---|---|---|
| **`7193`** | **122** | **24,9 %** |
| `15987` | 73 | 14,9 % |
| `23789` | 55 | 11,2 % |
| `27651` | 44 | 9,0 % |
| `32876` | 28 | 5,7 % |
| `42061` | 27 | 5,5 % |
| `38429` | 25 | 5,1 % |
| `54123` | 23 | 4,7 % |
| `49376` | 21 | 4,3 % |
| `46852` | 21 | 4,3 % |
| `23456` | 17 | 3,5 % |
| `61543` | 16 | 3,3 % |
| **(diez puertos más)** | **17** | **3,5 %** |
| **Total** | **489** | **22 puertos distintos** |

**Y el defecto que produjo el error se puede exhibir, que es lo que lo convierte en lección.**

<!-- cti:table highlight="17 indicadores" -->

| Ventana | Indicadores en la ventana | Proporción de `7193` | Lo que se concluiría |
|---|---|---|---|
| Siete días del 24-11-2026 | **28** | **100 %** | «El puerto es constante» *(lo que v1.5 escribió)* |
| Siete días del 09-12-2026 | **17 indicadores** | **47 %**, empatado con `50217` | «Hay dos puertos igual de frecuentes» |
| **Conjunto completo** | **489** | **24,9 %** | «Es el más frecuente de veintidós, y no llega al cuarto» |

**La cadencia de alta de la familia explica por qué cualquier ventana corta engaña:** 28
indicadores en julio, **199 en agosto**, 27 en septiembre, **169 en octubre**, 49 en noviembre y
17 en diciembre. Con una distribución así, siete días pueden caer dentro de un aprovisionamiento
homogéneo —y dar el 100 %— o en un valle —y dar cualquier cosa.

> **La regla que esto añade a `R3`.** `R3` exige que toda cifra de ventana corta lleve su base de
> conteo. **No basta cuando la cifra es una proporción:** hay que decir **cuántos elementos había
> en la ventana**, porque «el 100 % de 28» y «el 24,9 % de 489» son la misma familia, el mismo
> reportante y conclusiones opuestas. Una proporción sobre menos de treinta elementos no sostiene
> la palabra «constante».

### O-3.11.2 `SZJL` ha vuelto a Byteplus

| Fecha | Direcciones de la familia en `AS150436` | Fuente |
|---|---|---|
| Antes del 21-11-2026 | **0** | v1.0 a v1.2 |
| 21-11-2026 | **92**, todas con la misma fecha de alta | `KJ-11`, v1.3 |
| 24-11-2026 | **0** | `KJ-7` corregido, v1.4 |
| **09-12-2026** | **62 de las 65 vivas de la familia** | **medición propia** |

**La concentración es la misma que en noviembre:** 45 direcciones en `101.47.51.0/24` y 16 en
`101.47.50.0/24`, más tres sueltas en otros tres `/24` del mismo `/18` del proveedor. El objeto de
rango dice `BYTEPLUS-SG`, es una asignación de proveedor no portable, y el contacto de abuso es
corporativo del titular.

**Y la clase de la familia se corrobora por una vía que no pasa por el clasificador de la
fuente**, que es lo que `KJ-12` estableció como método: **7 de 7 direcciones muestreadas figuran
etiquetadas como proxy** en un escáner independiente, con entre **19 y 24 puertos por debajo de
300 abiertos** en cada anfitrión y sin un solo nombre de dominio asociado. Es la firma de abanico
de puertos de las familias de proxy, no la de una familia de denegación de servicio.

### O-3.11.3 El tercer borde de CDN, y el discriminante que no necesita el registro

**Las veinte direcciones de `AS212238` del parte están en dos rangos registrados los dos como
`CDNEXT-DAL`**, «CDNEXT Dallas»: `84.20.18.0/24` con tres y `89.222.99.0/24` con diecisiete. Es
el **tercer** punto de presencia de red de distribución que este expediente encuentra en el feed,
después de `CDNEXT-SAO` y de `CDN77-SGP`/`CDN77-SAO`.

**Lo que las separa de los casos anteriores, y las hace el caso más claro de no ingerir:** al
enumerar las **doce** familias que la fuente sigue, **ninguna reclama ni una de las veinte**. El
feed las lista como mando y control y no sabe decir de quién. Tres de tres muestreadas **no tienen
expediente en el escáner independiente**.

**Y el discriminante nuevo**, calculado sobre la propia lista de candidatos y sin una sola consulta
al registro:

<!-- cti:table highlight="43 /24 distintos" -->

| Bloque | Direcciones | `/24` distintos | Mayor racha consecutiva | Objeto de rango | Veredicto |
|---|---|---|---|---|---|
| `AS212238` Datacamp | 20 | **2** | **12** | **`CDNEXT-DAL`** | **Borde de CDN. NUNCA bloqueo** |
| `AS150436` Byteplus | 64 | 5, con 45 en uno | 3 | `BYTEPLUS-SG`, nube | Flota propia de la familia en nube alquilada |
| `AS14061` DigitalOcean | 43 | **43 /24 distintos** | 1 | `DIGITALOCEAN-*`, sin marca de CDN | Instancias alquiladas |
| `AS20473` The Constant Company | 11 | **11** | 1 | `CONSTANT`, sin marca de CDN | Instancias alquiladas |

> **Los dos discriminantes coinciden en los cuatro bloques**, y eso es lo que hace utilizable el
> barato. Donde la dispersión dice borde de CDN, el objeto de rango dice `CDNEXT`; donde la
> dispersión dice instancia alquilada, el objeto de rango no lleva marca de red de distribución.
>
> **Cómo usarlo, y con qué límite.** Contar direcciones por `/24` sobre la lista de candidatos del
> día es gratis y señala qué bloques merecen una consulta al registro. **No sustituye a la
> consulta:** una flota propia alquilada en bloque también concentra —`AS150436` concentra 45 en un
> `/24` y no es borde de CDN—, de modo que la concentración es **criba**, y el nombre del objeto de
> rango es **el que decide**.

### O-3.11.4 Atribución de los 158 candidatos del día

| Familia | Candidatos | Dónde |
|---|---|---|
| `szjl` | **62** | `AS150436` |
| `potassium` | **47** | `AS14061` 37, `AS20473` 7, `AS63949` 2, `AS403005` 1 |
| `liso` | 5 | `AS399629` 3, `AS131366` 1, `AS14061` 1 |
| `hotota` | 5 | `AS150436` 2, `AS132203` 2, `AS45102` 1 |
| `aisuru-proxy` | 2 | `AS39798` 1, `AS204044` 1 |
| `kataru` | 1 | `AS39900` |
| `sixsayven` | 1 | `AS44382` |
| **Sin familia en ninguna de las doce** | **35** | **`AS212238` 20**, `AS14061` 5, `AS20473` 4, y seis más sueltas |
| **Total** | **158** | **atribución del 77,8 %** |

**Nota de método, porque la cifra de atribución es nuestra y no de la fuente:** el recurso de mando
y control **no trae el campo de familia**, de modo que la atribución se obtuvo enumerando las doce
familias conocidas del expediente e intersecando. **La familia `sexybot-linked` devuelve 404** y
`cereal2` y `eclipse` devuelven cero, de modo que **el 77,8 % es un suelo**: si la fuente sigue
familias que este expediente no conoce —`G-15` lo dice desde la versión 1.6—, parte de los 35 sin
familia las tendría.

## O-3.12 La medición del 10 de diciembre de 2026: una cifra de portada que se sostiene por medio punto, una rotación fechada a la hora y un discriminante que falla por los dos lados *(añadida en la versión 1.9)*

Conjunto vivo de **847 direcciones**, leído a las 01:46 UTC del 11-12-2026. Cinco mediciones, todas reproducibles con el `Anexo E`.

### O-3.12.1 La proporción regional recomputada, y la exclusión que había que propagar

<!-- cti:table highlight="89,9|2,6 %|21,1 %" -->

| Lectura | Direcciones en países prioritarios | Base | Proporción |
|---|---|---|---|
| **Cruda, como la devuelve la fuente** | **179** | 847 | **21,1 %** |
| Menos los dos rangos `CDNEXT-SAO` de `KJ-20` | 19 | 687 | 2,8 % |
| **Menos también `79.127.208.195`, `CDN77-SAO` de `KJ-18`** | **18** | **686** | **2,6 %** |
| Medición original de `KJ-1`, 19-11-2026 | 12 | 573 | 2,1 % |

**Las 161 que salen son el 89,9 % de lo que la región aparentaba**, y las 18 que quedan se reparten **Brasil 16, Chile 1, México 1**.

> **Por qué esto es un aviso de método y no una anécdota.** El bloque `CDNEXT-SAO` no es nuevo: `KJ-20` lo identificó el 06-12-2026 y lo apartó del `Anexo A` con prohibición de bloqueo, porque son pasarelas de un producto comercial de proxy residencial y no infraestructura adversaria. Esa decisión se tomó **para la ingesta de indicadores**. Pero el mismo bloque entra también en el **denominador y en el numerador de toda proporción geográfica** que se calcule sobre esta fuente, y ahí nadie lo había descontado: una recomputación ingenua del 10-12 habría dicho que la infraestructura de control regional pasó del 2,1 % al 21,1 % en tres semanas, que es exactamente la clase de titular que este expediente existe para no publicar. **La regla que queda escrita: una exclusión decidida para no bloquear algo tiene que propagarse a todas las cifras que ese algo contamina, y el sitio donde se propaga es la lista de artefactos conocidos, no la memoria de quien midió.**

### O-3.12.2 La rotación de `Potassium` dentro de un proveedor, fechada a la hora

Trece direcciones vivas de la familia en `AS20473`, ordenadas por su alta en el feed:

<!-- cti:table highlight="silencio|Osasco|Santiago" -->

| Dirección | Región declarada por el operador | Alta | Último visto | Estado |
|---|---|---|---|---|
| `64.177.86.149` | **Querétaro, México** | **03-12 23:27** | **09-12 10:53** | **En silencio** |
| `64.176.5.49` | **Santiago, Chile** | **03-12 23:28** | **09-12 09:54** | **En silencio** |
| `216.238.123.133` | **Osasco, São Paulo** | 09-12 02:49 | 11-12 01:42 | Viva |
| `216.238.103.203` | Osasco, São Paulo | 09-12 03:37 | 11-12 01:19 | Viva |
| `216.238.112.5` | Osasco, São Paulo | 09-12 03:37 | 11-12 01:31 | Viva |
| `216.238.122.192` | Osasco, São Paulo | 09-12 04:19 | 11-12 01:40 | Viva |
| `216.238.117.233` | Osasco, São Paulo | 09-12 04:48 | 11-12 01:45 | Viva |
| `64.176.162.120` · `64.176.170.183` | Rosh HaAyin, Israel | 09-12 03:43 · 06:25 | 10-12 14:24 · 14:49 | Vivas |
| `64.176.164.139` · `64.176.169.208` · `64.176.172.77` · `64.176.175.176` | Rosh HaAyin, Israel | **10-12 20:46 a 20:56** | 11-12 | **Cuatro en diez minutos** |

**Lo que la tabla dice, en una línea:** el par de Chile y México se dio de alta **con un minuto de diferencia**, se apagó **con una hora de diferencia seis días después**, y **el mismo día de su apagado** aparecieron cinco direcciones en la región brasileña del mismo proveedor. Las cuatro israelíes de anoche se dieron de alta **en diez minutos**.

> **Las tres ubicaciones no son geolocalización de tercero: las declara el operador** en su geofeed RFC 8805, el mismo recurso que la versión 1.4 usó para situar el `/19` chileno —`64.176.0.0/19,CL,CL-RM,Santiago`—. Las otras dos entradas son `64.177.80.0/20` para México y `216.238.96.0/19,BR,BR-SP,Osasco` para Brasil.
>
> **Y un defecto del propio geofeed, que conviene anotar porque es la fuente que este informe prefiere:** la fila mexicana declara subdivisión **`MX-CMX`**, Ciudad de México, y ciudad **«Santiago de Queretaro»**, que está en Querétaro y no en Ciudad de México. **La asignación de país es utilizable y la de subdivisión no**, y es la primera vez que este expediente encuentra el recurso contradiciéndose a sí mismo.

**El disparador que esto resuelve.** `A.13` publicó `64.176.5.49` con caducidad «volátil: revisar en 7 días» el 03-12. Siete días después la respuesta no es «sigue listada» sino **«listada y en silencio desde el 09-12 a las 09:54, apagada en la misma hora que su gemela mexicana y sustituida ese mismo día»**, que es una respuesta distinta y mejor. Y el control que la hace posible es el noveno del `Anexo D`: **la entrada sigue en el feed, de modo que su presencia no mide nada; lo que mide es su última reconfirmación.** En todo el conjunto, **84 de 847 entradas —el 9,9 %— llevan dos días o más sin reconfirmarse mientras el recurso se actualiza cada hora**, y 598 se reconfirmaron en las últimas veinticuatro.

### O-3.12.3 El residuo sin atribuir queda explicado, y hay un cuarto punto de presencia

Enumeradas las 33 familias del expediente, **32 responden** y `sexybot-linked` devuelve `Unknown botnet family` —la versión 1.6 la vio devolver `404`, de modo que el error cambió de forma pero no de fondo—. Resultado:

<!-- cti:table highlight="88,0 %|CDNEXT-MIA" -->

| Partición de las 847 | Direcciones | Observación |
|---|---|---|
| Atribuidas a una de las 32 familias | **664** | **78,4 %** |
| **Sin atribuir** | **183** | de ellas: |
| · en `CDNEXT-SAO` | **160** | `KJ-20`, pasarelas de proxy comercial |
| · en `CDNEXT-MIA`, `84.20.27.0/24` | **1** | **`84.20.27.70`, cuarto punto de presencia del expediente** |
| · resto, en 11 proveedores de nube | **22** | **la única parte de `G-15` que sigue abierta** |

**161 de 183 es el 88,0 %**: el residuo que la fuente no sabe atribuir es, en su mayor parte, borde de red de distribución de contenido del mismo operador. **Y ninguna familia lo reclama por la razón más simple: no es de nadie del ecosistema.**

**El discriminante de dispersión de `KJ-26`, aplicado al bloque grande**, marca su registro del expediente:

| Bloque | Direcciones | `/24` distintos | Mayor racha consecutiva | Objeto de rango |
|---|---|---|---|---|
| **`CDNEXT-SAO`, 10-12-2026** | **160** | **2** | **101** | **`CDNEXT-SAO`** |
| `CDNEXT-DAL`, 09-12-2026 | 20 | 2 | 12 | `CDNEXT-DAL` |

### O-3.12.4 El discriminante falla también por el otro lado, y tiene un tercer resultado

`KJ-18` estableció que **el nombre del sistema autónomo no dice si el rango es de una CDN y el del objeto de rango sí**, con un caso en que el nombre del ASN produjo siete bloqueos indebidos. El parte del 10-12 trae el caso espejo y uno nuevo:

<!-- cti:table highlight="LINODE|exclusión|mudo" -->

| Nombre del ASN | Qué sugiere | Objeto de rango | Familia atribuida | Veredicto | Qué habría hecho el nombre del ASN |
|---|---|---|---|---|---|
| `AS63949` **«Akamai Connected Cloud»** | Red de distribución | **`NetName: LINODE`**, sin marca de CDN | **`Potassium`**, 5 de 5 | **Mando y control real. Bloqueable** | **Cinco exclusiones indebidas** |
| `AS212238` «Datacamp Limited» | Alojamiento | **`CDNEXT-MIA`** | Ninguna | **Borde de CDN. Nunca bloqueo** | Un bloqueo indebido |
| `AS150436` «Byteplus Pte. Ltd.» | Nube | **`BYTEPLUS-SG`, mudo** | `szjl`, 17 de 17 | **Flota propia de la familia** | Nada: el nombre no dice |
| `AS21859` «Zenlayer Inc» | Nube | **`ZEN-BR`, «Zenlayer IP Block @SAO», mudo** | `cxfj` | **No establecido por el registro** | Nada: el nombre no dice |

> **De aquí salen dos cosas.** La primera: **el discriminante decide en los dos sentidos.** `KJ-18` lo usó para quitar bloqueo a siete direcciones; aquí lo habría hecho falta para **no quitárselo** a cinco direcciones de mando y control real cuyo ASN se llama como una CDN. Un filtro por nombre de ASN se equivoca en las dos direcciones, igual que el campo de país del censo de extorsión.
>
> **La segunda, y es la que faltaba: el objeto de rango tiene tres resultados, no dos.** Puede **afirmar** la CDN —`CDNEXT`, `CDN77`—, puede **desmentirla** —`LINODE` bajo un ASN que se anuncia como Akamai— y puede **callar** —`BYTEPLUS-SG`, `ZEN-BR`—. Ante el silencio el veredicto honrado es **no establecido**, y la decisión de bloqueo tiene que apoyarse en otra cosa: aquí se apoya en la atribución de familia, que en los dos casos mudos existe y es consistente con la clase de `KJ-12`.

### O-3.12.5 Atribución de los 55 candidatos del día

| Familia | Candidatos | Dónde |
|---|---|---|
| `potassium` | **19** | `AS14061` 5, **`AS63949` 5**, `AS218428` 4, `AS20473` 4, `AS197170` 1 |
| `szjl` | **17** | **`AS150436` 17** — la flota que `KJ-24` vio volver |
| `aisuru-ddos` | 7 | `AS14061` 7 |
| `hotota` | 7 | `AS45102` 3, `AS132203` 2, `AS135377` 1, `AS397373` 1 |
| `titan` | 2 | `AS207551` 1, `AS62610` 1 |
| `sixsayven` · `liso` | 1 · 1 | `AS151419` · `AS206216` |
| **Sin familia** | **1** | **`AS212238`: `84.20.27.70`, el borde de CDN de Miami** |
| **Total** | **55** | **atribución del 98,2 %** |

**El contraste con la víspera es el hallazgo lateral:** el 09-12 la atribución fue del **77,8 %** con 35 direcciones sin familia, y de ellas 20 eran borde de CDN; el 10-12 es del **98,2 %** y **la única sin familia es, otra vez, borde de CDN del mismo operador**. Dicho al revés, y es utilizable como criba: en estos dos días, **toda dirección del parte que ninguna familia reclama ha resultado ser borde de red de distribución**. Es una regularidad de dos días y se presenta como tal, no como ley.


## O-3.13 La medición del 16 de diciembre de 2026: la primera dirección con dos familias, una reconstitución y un discriminante que se parte en dos *(añadida en la versión 1.11)*

### O-3.13.1 `I-1` cumplido: una dirección, dos comunidades de familia, dos relojes

La enumeración de las treinta y siete comunidades del censo devolvió hoy **845 filas para 844 direcciones distintas**. La fila que sobra es la respuesta a `I-1`.

| Consulta | Dirección | Primera observación | Última observación |
|---|---|---|---|
| `family=szjl` | `101.47.50.177` | **2026-11-21 10:05:39 UTC** | **2026-12-16 03:34:09 UTC** |
| `family=hotota` | `101.47.50.177` | **2026-12-16 05:25:54 UTC** | 2026-12-17 00:57:08 UTC |
| *agregado sin parámetro* | `101.47.50.177` | 2026-11-21 10:05:39 UTC | 2026-12-17 00:57:08 UTC |

> **Sobre la última marca.** `2026-12-17 00:57:08 UTC` **no es una fecha futura**: la consulta se hizo el 16-12-2026 y el feed sella en UTC, de modo que esa marca corresponde al **16-12 a las 21:57 en hora de Chile continental**. Se transcribe en UTC, que es como la publica la fuente, y se anota la equivalencia porque una lectura en hora local la haría parecer de mañana.

**Tres cosas salen de esta tabla, y la tercera es un defecto de nuestro instrumento.**

La primera: **el clasificador admite dos familias por dirección.** La documentación de la fuente lo preveía —«una dirección asociada a varias familias lleva todas las comunidades de familia que correspondan»— y en cinco mediciones no había ocurrido nunca. `G-1` preguntaba si ese cero era del ecosistema o del clasificador, y la respuesta es **del ecosistema**: el clasificador puede, y cuando puede lo hace.

> ⚠ **Corregido en la versión 1.12.** El párrafo siguiente se conserva como se publicó, pero su lectura no se sostiene: las dos familias comparten la dirección (§O-3.14.1).

La segunda: **no es pertenencia simultánea, es un relevo.** Entre la última confirmación como `szjl` y la primera observación como `hotota` hay **1 h 51 min 15 s**. La dirección estaba en `101.47.50.0/24` desde el 21-11 a las 10:05, con las otras diecinueve direcciones que `szjl` tiene en ese bloque, **todas dadas de alta ese mismo día** —el de la migración de `KJ-11`—. Y las otras dos direcciones que `hotota` tiene hoy en `AS150436`, `101.47.137.43` y `101.47.139.251`, son **también del 16-12**: la familia entra en el proveedor el mismo día en que recoge una dirección que la otra acababa de soltar.

La tercera, y es de método: **la consulta agregada colapsa los dos registros**. Devuelve una sola fila con la primera observación más antigua y la última más reciente de las dos, de modo que **quien no consulte familia a familia ve una dirección viva sin interrupción desde el 21-11 y no ve el relevo**, ni sabe a cuál de las dos familias atribuirla. Es el mismo error de forma que `KJ-23` describió para la fecha de primera observación: **el campo existe, responde, y lo que responde no es lo que el lector cree estar leyendo.**

### O-3.13.2 `Potassium` rehace su alojamiento donde lo había perdido

| Fecha | Direcciones de `Potassium` en `AS403005` | Fuente |
|---|---|---|
| 2026-11-19 (v1.0) | 11 | `A.3` |
| 2026-12-06 (v1.7) | **5** | `O-3.10` |
| **2026-12-16 (v1.11)** | **68 de las 95 de la familia** | **Medición propia** |

Los cinco bloques: **26** direcciones en uno, **21** en otro, **14** en un tercero, **6** en un cuarto y **1** en el quinto. Y el resto de la familia, en los diecinueve bloques restantes: **quince de ellos con una sola dirección**.

**El registro de los rangos, consultado en fuente primaria**, aplica el discriminante de `KJ-18` y `KJ-30`:

| Bloque | Objeto de rango | ¿Dice CDN? |
|---|---|---|
| el de 26 | `Secure-Internet-v4`, «Secure Internet Limited» | **No.** Asignación grande de AFRINIC, sin indicación de punto de presencia |
| el de 21 | `Internetsecurity-UIP` | **No** |
| el de 14 | `Ghosty-24`, «Ghosty Networks LLC» | **No** |
| el de 6 | nombre de red **`TEST`**, «Blatant Technologies, LLC» | **No** |

> **Y aquí el discriminante del nombre vuelve a avisar en el sentido de `KJ-30`.** Dos de los cuatro rangos que alojan mando y control de una familia de denegación de servicio con ejecución remota de código declarada se llaman **«Secure Internet»** e **«Internetsecurity»**, y un tercero tiene por nombre de red la palabra `TEST`. **El nombre no es un dato de seguridad en ninguna de las dos direcciones.**

El reparto horario de la primera observación de las 68 —**59 de ellas el 16-12 entre las 14:00 y las 17:59 UTC, 36 en una sola hora**— se consigna **como sello de ingesta del feed y no como hora de aprovisionamiento**, por la razón que `KJ-23` dejó medida: entre la primera observación que declara este feed y la del reportante original hubo, en el caso que la midió, **32 días**. Lo que la hora sostiene es que **el feed las incorporó en bloque**; lo que no sostiene es cuándo se levantaron.

### O-3.13.3 El discriminante de dispersión se parte en dos, y se conserva la mitad que mide

`KJ-26` estableció que un punto de presencia **concentra** y una flota alquilada **dispersa**, con dos casos: 20 direcciones en 2 bloques frente a 43 en 43 bloques. Hoy, con cinco poblaciones del mismo conjunto y el mismo día, **el recuento por bloque no ordena nada**:

<!-- cti:table highlight="100 %|7 %|no separa" -->

| Población | Direcciones | Bloques `/24` | Mayor bloque | Racha máxima | Racha / mayor bloque |
|---|---|---|---|---|---|
| **Borde de CDN** (`AS212238`, familia `honeygain`) | 166 | 3 | **101** | **101** | **100 %** |
| `cxfj` (proxy, flota propia) | 201 | 43 | 30 | 12 | 40 % |
| `potassium` (DDoS, instancias alquiladas) | 95 | 24 | 26 | 6 | **23 %** |
| `aigogo` (proxy, flota propia) | 138 | 39 | 33 | 6 | 18 % |
| `szjl` (proxy, flota propia) | 84 | 7 | **59** | **4** | **7 %** |

**`szjl` concentra 59 direcciones en un solo bloque y no es el borde de nada.** `potassium` concentra 26 y es una familia de denegación de servicio. El recuento por bloque los pone a los dos del lado del punto de presencia, y a los dos **mal**.

**La contigüidad, en cambio, los separa sin solape:** el borde de CDN ocupa su bloque entero y seguido —101 direcciones consecutivas de un bloque de 101—, y ninguna de las cuatro familias pasa del 40 %. La razón es de aprovisionamiento y se explica en una línea: **un punto de presencia recibe un rango y lo llena; un operador que alquila dentro de un rango ajeno recibe lo que está libre.**

> **La salvedad, que es la de siempre en este expediente:** son **cinco poblaciones de un solo día**, y una asignación en lote a un cliente grande produciría el mismo 100 % sin ser un borde de CDN. **La contigüidad es un indicio ordenable, no un veredicto**; el veredicto sigue siendo el objeto de rango, con sus tres resultados de `O-3.12.4`.

### O-3.13.4 Atribución de los 112 candidatos del día, y el residuo en cero

| Familia | Candidatos | Dónde |
|---|---|---|
| `potassium` | **74** | **`AS403005` 68**, `AS212441` 5, `AS150670` 1 |
| `liso` | 10 | `AS135377` 4, `AS149123` 2, `AS399629` 2, `AS149125` 1, `AS131366` 1 |
| `szjl` | 7 | `AS150436` 7 |
| **`honeygain`** | **6** | **`AS212238` 6** — ⚠ marca comercial, `A.15` |
| **`bright`** | **4** | **`AS14061` 3, `AS20473` 1** — ⚠ marca comercial, `A.15` |
| `aisuru-proxy` | 3 | `AS198855` 2, `AS49592` 1 |
| `titan` · `protokol` · `hotota` | 2 · 2 · 2 | `AS207551`/`AS62610` · `AS51396`/`AS218877` · `AS45102`/`AS62610` |
| `aigogo` · `cxfj` | 1 · 1 | `AS19318` · `AS62610` |
| **Sin familia** | **0** | — |
| **Total** | **112** | **atribución del 100 %** |

**Dos resultados.** El primero cierra `G-15`: la suma de las treinta y siete consultas cubre **844 direcciones de 844**, de modo que el residuo sin atribuir del expediente —183 el 10-12, 35 el 09-12, 16 el 01-12— **es hoy cero**, y ninguna proporción por familia de esta versión se calcula sobre un subconjunto.

El segundo es operativo y repite el de la víspera: **diez de los 112 candidatos pertenecen a las dos marcas comerciales de `A.15`**, `honeygain` y `bright`. El control de triaje que la versión 1.10 dejó escrito **se ha aplicado y ha vuelto a filtrar**, esta vez diez direcciones en lugar de tres. No entran en `ioc_ipv4.txt`.

### O-3.13.5 Un cero que no era de la fuente: cómo nuestro propio lector convirtió un error ruidoso en silencio

Esta subsección documenta **un fallo de nuestra instrumentación, no del adversario ni de la fuente**, y se escribe porque estuvo a punto de publicarse como hallazgo.

Al reconfirmar la trampa 1 de `X-1.1` —`family=all` vale en el recurso de ataques y no en el de mando y control— la primera lectura devolvió **cero direcciones**, y la lectura que eso invitaba a hacer era que la interfaz había **degradado** su comportamiento: que ya no rechazaba el valor con un error, sino que devolvía una lista vacía con código de éxito. Habría sido un hallazgo: una fuente que pasa de fallar a gritos a fallar callando.

**No ocurrió nada de eso.** Comprobado el mismo día con el código de estado a la vista, el extremo responde exactamente lo que la versión 1.6 midió:

| Consulta | Código | Cuerpo |
|---|---|---|
| `/c2?family=all` | **404** | `{"error":"Unknown botnet family: all"}` |
| `/c2?family=zzzznoexiste` *(control)* | **404** | `{"error":"Unknown botnet family: zzzznoexiste"}` |

El cero lo produjo **nuestro lector**: pedía la clave `entries` del cuerpo con una lista vacía por omisión, y el cuerpo de un error no tiene esa clave. **Un `404` con su mensaje explícito entró en la medición como «cero direcciones».** La trampa 1 de `X-1.1` sigue vigente y sin cambios; lo que faltaba era el control.

> **La regla que queda escrita, y vale para toda la cartera.** Al medir una interfaz de tercero, **el código de estado se lee antes que el cuerpo**, y un valor por omisión en el descifrado del cuerpo **no debe poder fabricar un cero**. Es la misma forma del defecto que `KJ-23` describió para las fechas y que el `Anexo D` describe para la ausencia en el feed: **el cero más peligroso no es el que la fuente declara, es el que nuestro código inventa al no mirar.** Aquí, además, el control costó una consulta.

## O-3.14 La medición del 29 de diciembre de 2026: tres direcciones compartidas, un censo que cae de golpe y una familia nueva *(añadida en la versión 1.12)*

Consulta de las 39 comunidades una a una, entre las 02:21 y las 02:26 UTC del 30-12-2026, que son las 23:21–23:26 del 29 en Chile. La fuente lista **561 direcciones**. Con familia quedan **560**; la que falta puede ser de `sexybot-linked`, cuya consulta sigue devolviendo `404`.

### O-3.14.1 Las dos familias coexisten: corrección de `KJ-32`

| Dirección | `szjl`: primera y última observación (UTC) | `hotota`: primera y última observación (UTC) |
|---|---|---|
| `101.47.50.177` | 21-11 10:05 · **29-12 16:16** | 28-12 05:59 · 29-12 09:44 |
| `101.47.51.28` | 21-11 13:15 · **29-12 23:14** | 28-12 08:47 · 29-12 07:29 |
| `101.47.51.79` | 21-11 11:25 · 29-12 13:24 | 29-12 04:21 · 29-12 22:06 |

En las tres, `szjl` vuelve a confirmarse **horas después** de que aparezca `hotota`. Un traspaso no deja ese rastro. La versión 1.11 vio un solo caso, en el primer día, y lo leyó como relevo.

**Y una advertencia sobre las fechas.** El 16-12 la fuente daba el 16-12 como primera observación de `hotota` en `101.47.50.177`; hoy da el 28-12. **La primera observación se reinicia** cuando un registro caduca y vuelve, de modo que no sirve por sí sola para fechar el alta de un servidor.

Hay una cuarta dirección con dos comunidades, `72.56.52.9`: `kataru` y `dropper`. La segunda marca servidores que entregan malware y no es una familia. **No cumple `I-10`**, que pide proxy y denegación de servicio en la misma máquina.

### O-3.14.2 De 844 a 561: qué se sabe de la caída

| Lectura | Direcciones | Bajas respecto de la anterior |
|---|---|---|
| 16-12 | 844 | — |
| 21-12 | 789 | 106 |
| 23-12 | 791 | 15 |
| 26-12, primera | 760 | 54 |
| **26-12, segunda** | **594** | **182** |
| 27-12 | 577 | 27 |
| 28-12 | 577 | 14 |
| 29-12 | 562 | 32 |

De las 182 bajas del 26-12, **101 estaban en `152.233.84.0/24` y 59 en `95.177.96.0/24`**. `honeygain`, que tenía 161 direcciones el 14-12, está hoy en cero. Su última actualización es de las 20:26 UTC del 26-12, y `eclipse`, `ecstasy`, `hellobot`, `kyorij`, `manta`, `xor10` y `yerco` llevan la misma hora o un minuto más. Que ocho familias sin relación conocida se actualicen a la vez apunta a quien lleva la lista, no a sus operadores. La fuente no ha explicado el cambio, y por eso `KJ-35` no pasa de probable.

`potassium` es distinto: de 95 direcciones a **6**. Dos de sus tres bloques grandes ya se habían vaciado el 21-12, antes del barrido. Puede ser una pérdida real o una mudanza que la fuente no ve.

En los países prioritarios quedan **12 direcciones de 561, el 2,1 %**: once en Brasil, una en México y **ninguna en Chile**. Es la misma proporción de `KJ-1`.

### O-3.14.3 Atribución de los 16 candidatos del día

| Familia | Candidatos | Qué se hace |
|---|---|---|
| `hotota` | 7 | Cuatro a bloqueo temporal; tres, vistos una sola vez o durante segundos, sólo a caza |
| **`geonode`** | **3** | ⚠ **Marca comercial de proxy: NUNCA bloqueo** (`A.15`) |
| `szjl` | 2 | Bloqueo temporal |
| `protokol` | 1 | Bloqueo temporal: quince días a la vista |
| `titan` · `friendlyguy` · `dropper` | 1 · 1 · 1 | Vistos una sola vez: sólo caza |
| **Total** | **16** | Ninguno sin familia |

El censo pasa de 37 a **39 comunidades**. Las nuevas son `dropper`, con 4 direcciones, y `friendlyguy`, con 5. De las cinco de `friendlyguy`, `196.251.102.89` y `46.151.182.70` caen en dos de los tres bloques de `AS403005` que `A.16` señalaba por `potassium`, que hoy conserva una dirección en cada uno.

**Una brecha antigua se cierra:** `66.234.149.86`, que `A.14` dejó sin explicación, es de `geonode`. Era un servicio comercial, y la prohibición de bloquearla fue acertada.

## O-3.15 La medición del 31 de diciembre de 2026: `KATARU` vuelve a atacar Brasil y la lista recibe 31 direcciones de descarga de golpe *(añadida en la versión 1.13)*

Lectura de la noche del 31-12 en Chile, ya 1 de enero en UTC. La fuente lista **595 direcciones**, frente a 569 del día anterior. Se consultaron 43 identificadores de comunidad y ocho dieron `404`, varios de ellos nombres de prueba. No es una enumeración completa, y por eso no se publica un reparto total.

### O-3.15.1 `KATARU` deja de ser residual

| Medida | 19-11-2026 | 31-12-2026 |
|---|---|---|
| Eventos acumulados | 4.904 | **10.632** |
| Último evento | 11-11 a las 02:08 UTC | **31-12 a las 21:39 UTC** |
| Direcciones de mando y control | 1 | **7** |
| Objetivos brasileños en los últimos 100 eventos | 100 | **99**; el otro, en Estados Unidos |

Los últimos 100 eventos ocupan **cinco horas y treinta y seis minutos**, de las 16:03 a las 21:39 UTC. **Ninguno apunta a Chile.** El contador suma **5.728 eventos** en seis semanas, más que en toda su historia anterior. No se sabe en qué días ocurrieron: sólo se leyeron los últimos 100.

| Controlador | Sistema autónomo y país según la fuente | Primera y última observación (UTC) |
|---|---|---|
| `72.56.52.9` | `AS39900`, Letonia | 09-12 · 31-12 16:15 |
| `38.134.148.245` | `AS174`, Estados Unidos | 20-12 · 29-12 13:50 |
| `82.27.100.199` | `AS396356`, **México** | 20-12 · 31-12 16:07 |
| `151.244.111.16` | `AS212238`, Polonia | 30-12 · 31-12 21:18 |
| `109.237.98.3` | `AS202799`, Rusia | 31-12 03:42, una sola vez |
| `31.57.225.121` | `AS212238`, Turquía | 31-12 15:17 · 21:36 |
| `202.155.10.159` | `AS212238`, Malasia | 31-12 21:04 · 21:39 |

`AS212238` es el sistema autónomo donde `KJ-20` y `KJ-25` encontraron bordes de red de distribución. Aquí los rangos son otros: se registran como `NET-151-244-111-0-24`, `NET-31-57-225-0-24` y `RWIPXO`, sin la marca `CDNEXT`. Se puede actuar sobre la dirección suelta, **nunca sobre el sistema autónomo**.

### O-3.15.2 Lo que Nozomi Networks publicó sobre `KATARU`

Nozomi analizó el 09-09-2026 una muestra ARM recogida en un señuelo. Es la primera descripción independiente de una familia de este expediente cuya capacidad sólo declaraba la fuente (`G-8`), y ya estaba publicada cuando se emitió la versión 1.0.

| Aspecto | Lo que describe Nozomi | Lo que declara `botnet.cl` |
|---|---|---|
| **Entrada al equipo** | Fuerza bruta de contraseñas de **Telnet**. Dice que en esa muestra la propagación **no está implementada**, y no menciona ADB | Propagación por **ADB** |
| **Control** | Protocolo binario propio sobre TCP, **puerto 6767**, con X25519 y ChaCha20-Poly1305 | Sin detalle |
| **Ejecución** | Órdenes de consola y descarga de un segundo binario | Órdenes de consola y actualización del ejecutable |
| **Ataque** | TCP, UDP, ICMP, HTTP, QUIC y DNS; también Minecraft, FiveM, OpenVPN y WireGuard, y fuerza bruta de SSH por orden del operador | Denegación de servicio |
| **Permanencia** | systemd, cron, `rc.local`, NVRAM, OpenWrt y arranque de Android, con copias marcadas como inmutables | Sin detalle |
| **Escalada** | `CVE-2026-46300`, `CVE-2026-43284` y `CVE-2026-31431`. El código de los exploits es x86 y la muestra es ARM: parece copiado sin adaptar | Sin detalle |

**Las dos fuentes discrepan en la entrada, y la discrepancia no se resuelve.** Puede haber variantes distintas. Para la defensa no importa cuál acierte: hay que cerrar los dos servicios.

**Límites.** Nozomi vio una sola infección, en un solo señuelo, y no habla de Brasil ni de víctimas. Que su muestra y los siete controladores sean la misma familia descansa en el nombre y en dos capacidades comunes. Ningún hash se ha comprobado aquí.

### O-3.15.3 Las 31 direcciones de `dropper`

`dropper` pasa de 4 a **34 direcciones**. **Veintiocho llevan la misma hora de alta hasta el milisegundo**, 12:32:16.125 UTC del 31-12, y otras tres, 12:32:56.122. La fuente define la comunidad como «Malware delivery hosts» y advierte de que la primera y la última observación son **la hora del envío**. Es la carga de una lista, no un despliegue visto en directo.

Casi todas están en operadores de acceso: China 11, Singapur 4, Malasia 4, Corea del Sur 3, y el resto repartido. Ninguna está en Latinoamérica. Hay al menos dos excepciones: `193.243.147.115`, en el alojador OVH, y `72.56.52.9`, que ya se conocía como controlador de `kataru`. Ese perfil es el de **equipos de abonados comprometidos** que sirven malware, no el de servidores alquilados. Es una inferencia por el tipo de red: no se visitó ninguna dirección, y URLhaus no se pudo consultar por su control antirrobots.

La página del servicio dice que ofrece rutas `/32` «for C2 and Dropper addresses». No aclara si las de `dropper` llevan la marca de descarte `65535:666`. Su comunidad es `64512:4039` (`X-2.1`).

### O-3.15.4 Atribución de los 40 candidatos del día

| Comunidad | Candidatos | Qué se hace |
|---|---|---|
| **`dropper`** | **29** | ⚠ **Sólo caza.** Direcciones de abonado probables, sin reconfirmar |
| `hotota` | 5 | Cuatro a bloqueo temporal; una, vista quince minutos, sólo a caza |
| `szjl` | 3 | Dos a bloqueo temporal; una, vista nueve segundos, sólo a caza |
| **`kataru`** | **3** | Una a bloqueo temporal; dos, vistas una vez o media hora, sólo a caza |
| **Total** | **40** | Ninguno sin comunidad |

`KJ-32` se mantiene: `101.47.50.177`, `101.47.51.28` y `101.47.51.79` siguen en `szjl` y en `hotota`.

## O-3.16 La medición del 1 de enero de 2027: qué hace `Potassium` con sus servidores, con el DNS y con PHP *(añadida en la versión 1.14)*

Lectura de la noche del 01-01 en Chile, ya 2 de enero en UTC. La fuente lista **595 direcciones**, las mismas que la víspera. No se consultaron todas las comunidades, y por eso no se publica un reparto total.

### O-3.16.1 Los nueve controladores de `Potassium`

| Controlador | Sistema autónomo | Primera observación (UTC) | Última observación (UTC) |
|---|---|---|---|
| `185.104.63.87` | `AS25198` | 18-12 14:07 | 30-12 17:20 |
| `64.89.162.177` | `AS403005` | 28-12 23:09 | 02-01 02:03 |
| `46.8.236.152` | `AS56971` | 30-12 12:03 | 30-12 17:38 |
| `46.8.236.229` | `AS56971` | 30-12 15:50 | 30-12 17:38 |
| `46.8.236.175` | `AS56971` | 30-12 17:15 | 30-12 17:38 |
| `46.8.236.24` | `AS56971` | 30-12 17:23 | 30-12 17:38 |
| `64.89.160.223` | `AS403005` | 30-12 18:09 | 02-01 02:03 |
| `132.243.212.45` | `AS218731` | 01-01 15:15 | 02-01 01:58 |
| `31.77.138.73` | `AS218731` | 01-01 15:44 | 02-01 02:03 |

**Las cuatro de `46.8.236.0/24` dejaron de confirmarse a la vez**, a las 17:38 del 30-12, y a los treinta y un minutos apareció `64.89.160.223`. Es compatible con un relevo, y no lo prueba. `O-3.14.2` dejó abierta la duda entre pérdida y mudanza: la familia sigue atacando con servidores nuevos, de modo que pérdida total no es.

**Las nueve figuran también en ThreatFox como `Potassium`**, enviadas por Nokia Deepfield, que es un sensor distinto de `botnet.cl`. Tres llevan allí una observación posterior al alta: `64.89.162.177`, hasta el 02-01 a las 01:46; `64.89.160.223`, hasta el 01-01 a las 18:20; y `185.104.63.87`, hasta el 31-12 a las 12:48, casi un día más que en la tabla.

Los 100 ataques más recientes van de las 01:55 a las 02:09 UTC del 02-01. Los objetivos están en Estados Unidos, China y Rusia.

`AS218731` se registró en RIPE el 09-09-2026 y anuncia 34 prefijos IPv4. Los dos rangos usados son asignaciones `/24` cuyo nombre no indica red de distribución ni proxy comercial. La ubicación no está clara: para `31.77.138.73` la fuente dice Estonia y el registro, Finlandia.

### O-3.16.2 La dirección que no es: el intercambio en el DNS

Nokia Deepfield publicó el 20-05-2026 un análisis de siete muestras, **anterior a la versión 1.0 y no localizado entonces**. El bot pregunta a `8.8.8.8`, recibe una dirección e intercambia sus dos mitades de 16 bits antes de conectarse.

| Lo que responde el DNS | De quién es | A dónde se conecta el bot |
|---|---|---|
| `132.198.176.65` | Una universidad de Estados Unidos | `176.65.132.198` |
| `87.243.45.156` | Un operador de Kazajistán | `45.156.87.243` |
| `34.245.45.153` | Nube de Amazon en Irlanda | `45.153.34.245` |

El mismo análisis describe **dos grupos de once puertos**, el segundo en uso desde el 01-05-2026. Ese segundo grupo coincide con once de los doce puertos más frecuentes de `O-3.11.1`: suma **455 de 489 indicadores, el 93,0 %**. El conjunto de cuatro puertos de `KJ-22` cubría el 60,1 %. Las dos medidas vienen del mismo reportante, así que no se corroboran entre sí; lo que se gana es saber por qué son esos puertos.

Otros datos del análisis: entra por Telnet y por ADB, apunta a grabadores y cámaras con chip HiSilicon, se renombra como `dvrLocker` o `dvrInside`, bloquea el reinicio del equipo y ofrece consola remota. Deepfield sólo vio órdenes de ataque, y describe un operador único que domina el neerlandés. No menciona a Chile ni a Latinoamérica.

### O-3.16.3 El intento contra servidores PHP

| Punto | Sophos (21 al 29-10-2026) | Arctic Wolf (22-10-2026) |
|---|---|---|
| Qué vio | Escaneos y pocos intentos fallidos | Peticiones que intentaban descargar la carga |
| ¿Se instaló? | No: el 22-10 corrigió su propio aviso, que hablaba de un caso con éxito | No se pudo establecer |
| Control de la muestra | `thunder.godofthunder[.]st` | El mismo dominio |
| Novedad | Muy ampliada frente a la de principios de año | 24 métodos de ataque; consulta a Ethereum Name Service presente y desactivada |

**Una cosa es PHP2Shell y otra `Potassium`.** Según Sophos, Palo Alto Networks confirmó ataques con éxito por PHP2Shell contra interfaces de gestión de PAN-OS. No los atribuye a esta familia, y Sophos dice no haberlos confirmado por su cuenta.

### O-3.16.4 Atribución de los nueve candidatos del día

| Comunidad | Candidatos | Qué se hace |
|---|---|---|
| `hotota` | 5 | Tres a bloqueo temporal; dos, vistas una vez o durante 77 minutos, sólo a caza |
| **`potassium`** | **2** | Bloqueo temporal |
| `szjl` | 1 | Vista dos segundos: sólo caza |
| `aisuru-ddos` | 1 | Sólo caza: está en la red 5G de un operador chino y puede ser de un abonado |
| **Total** | **9** | Ninguno sin comunidad |

Las otras siete direcciones de `Potassium` ya habían salido como candidatas los días 21, 28 y 30 de diciembre y no estaban en el `Anexo A`. Entran ahora en `A.19`.

## O-4. Nuestra exposición

| Si la organización es… | Exposición | Medida de mayor rendimiento |
|---|---|---|
| **Proveedor de acceso regional** | **Máxima, y como objetivo preferente** | Desvío preacordado y automático (`E-5.2`) + el feed BGP (`X-2`) |
| **Cliente de un proveedor regional** | **Alta e indirecta.** Nuestra disponibilidad depende de la capacidad de absorción de un tercero | Preguntar al proveedor si tiene desvío preacordado. **Es una pregunta contractual, no técnica** |
| **Operador de servicios expuestos a Internet** | Media | Los objetivos `/32` de la ventana indican ataques contra anfitriones concretos, no sólo contra redes |
| **Cualquiera con portales de acceso en Internet** | **Alta por la vía del proxy residencial, y probablemente no medida** | `E-3`: es un riesgo de autenticación. Segundo factor resistente a suplantación, no reputación de dirección |
| **Operadora de parque de dispositivos domésticos** *(trabajo remoto)* | Media | Los nodos de estas redes son enrutadores y decodificadores domésticos (`E-5.7`) |

## O-5. El feed BGP como activo defensivo, y sus límites

**Lo que hace:** anuncia **una ruta IPv4 `/32` por cada dirección de mando y control** listada, con el camino de sistemas autónomos formado por `AS64512` seguido del ASN de origen que el servicio registra. **No importa rutas del suscriptor**: es sólo de exportación. La acción de descarte la activa **únicamente** la comunidad `65535:666`; todas las comunidades `64512:*` son informativas.

**Lo que no hace, y hay que decirlo con claridad porque es la confusión más probable:**

| Expectativa | Realidad |
|---|---|
| «Me protege del DDoS» | **No.** Un agujero negro sobre el C2 **no absorbe un ataque entrante**. Lo que hace es impedir que **nuestros** nodos infectados reciban órdenes, y que nuestros usuarios alcancen esa infraestructura |
| «Sustituye al desvío de tránsito» | **No.** Son medidas de capas distintas y hacen falta las dos (`E-5.1` y `E-5.2`) |
| «Las rutas son seguras de descartar sin más» | **Con matiz.** Son `/32` de direcciones que la fuente clasifica como C2. El riesgo de falso positivo es bajo pero **no nulo**, y hay 12 direcciones en Latinoamérica y varias en nubes grandes. `X-2.3` da la política de importación conservadora |
| «Cubre el eje de proxy residencial» | **Sólo su control.** Descartar el C2 de un módulo de proxy no impide que tráfico de proxy residencial **llegue** a nuestros servicios desde nodos de terceros |

**Las comunidades, que son la parte más útil del diseño:**

| Comunidad | Significado | Uso recomendado |
|---|---|---|
| `65535:666` | **BLACKHOLE** (RFC 7999) | **La única que activa el descarte.** Requerida |
| `64512:1001` | Infraestructura de mando y control | Observabilidad |
| `64512:2001` | Fuente de inteligencia: `botnet.cl` | Trazabilidad del origen del dato |
| `64512:3001` | Visto hace **menos de 24 horas** | **Política selectiva: descartar sólo lo fresco** |
| `64512:3003` | Visto hace **más de siete días** | **Candidato a no descartar**, o a descartar con revisión |
| `64512:4001`…`4033` | **Identificador de familia** | Permite política por familia y medición propia |

> **Y el uso más interesante de las comunidades no es defensivo, es
> analítico.** Un suscriptor que reciba el feed completo con sus comunidades
> obtiene, sin pedir nada a nadie, **su propia serie temporal de la
> infraestructura de cada una de las 33 familias**: cuántas direcciones,
> cuándo aparecen, cuánto duran y en qué ASN. **Eso es exactamente la base de
> datos de este informe, y con una sesión BGP se tiene de forma continua en
> lugar de por instantáneas.** Es la recomendación de colección `G-2.1`.

## O-6. Cronología

<!-- cti:timeline -->

| Fecha | Acontecimiento |
|---|---|
| 2016 | Filtración del código de Mirai: base de casi todo lo que hay en este informe |
| 2025 (2S) | Aisuru se consolida como la mayor amenaza de DDoS del año según varios recuentos |
| 2025-11/12 | **Récord mundial atribuido a Aisuru/Kimwolf: 31,4 Tbps.** *Las fuentes discrepan en el mes* |
| 2026-01 | Google obtiene orden judicial para retirar dominios asociados a un proveedor de proxy residencial |
| 2026-01 | Krebs informa de que los operadores de Kimwolf tenían acceso al panel de control de BADBOX 2.0 |
| **2026 (1T)** | **Acción policial contra cuatro grandes redes de bots de IoT** — Aisuru, KimWolf, JackSkid, Mossad |
| 2026-02 | A10 mide **17.527 ataques en Brasil en una semana, ~99 % contra cinco ISP regionales de fibra** |
| 2026-03 | A10 analiza 498.163 ataques y describe el patrón de **ráfagas cortas repetidas en múltiples subredes** |
| 2026-04 | Krebs: actor brasileño con acceso de raíz a la infraestructura de una empresa de mitigación de DDoS |
| 2026-06 | Kaspersky descubre malware en unidades de cabecera de automóvil con fin de fraude publicitario y **red de proxy** |
| 2026 (3T) | Caída de los ataques sobre 1 Tbps de 805 a 251 respecto del trimestre anterior |
| 2026-09-22 | **Primera observación más antigua** entre las 573 direcciones del feed |
| 2026-10-05 → 10-18 | Enmudecen `KittyCattos`, `Wuming0`, `Tadashi`, `EZF3`, `FF1`, `Ouroboros`, `Kittenbotv18` |
| **2026-10-30 11:02** | **Último evento de `Cereal2`**, tras 395.887 acumulados. Hoy sin infraestructura |
| 2026-11-13 | **Aparecen 200 direcciones nuevas en el feed en un solo día** (`G-6`: adversario o colección) |
| **2026-11-18** | **HUMAN Security publica BADBOX 3.0**: módulos de proxy que inscriben dispositivos en **once** redes de proxy residencial |
| 2026-11-18 | **Aparecen otras 168 direcciones nuevas.** Dos días concentran 368 de las 573 |
| **2026-11-19** | **Medición propia**: 573 C2, 2.500 eventos, 176 pares BGP, 33 familias. Emisión de este informe |

## O-7. Hipótesis alternativas y pre-mortem

<!-- cti:cards -->

| Hipótesis | Argumento y estado | Etiqueta |
|---|---|---|
| **H-1 — La asimetría objetivo/infraestructura es real** | **Retenida como principal.** Dos conjuntos de datos independientes dentro de la fuente, y corroboración externa del lado del objetivo por A10 | `Casi con certeza · ≥99 %` |
| **H-2 — El 85 % de proxy es un artefacto del clasificador** | **Rebajada en esta versión, y por un argumento que no teníamos al formularla.** Si la fuente etiquetara como «proxy» toda dirección cuyo binario no vio atacar, el reparto diría más de su método que del mundo. **Pero las dos clases de negocio no comparten ni un bloque `/24` de 206, y sólo 4 ASN de 57**: un error de etiquetado no produce huellas de alojamiento disjuntas, porque el etiquetado no sabe en qué bloque está la dirección. **Sigue retenida como limitación, con probabilidad menor** (§O-3.4) | `Poco probable · 20–45 %` |
| **H-3 — La concentración en Brasil es sesgo de observación de una fuente regional** | **Parcialmente retenida, y es el argumento más fuerte contra `KJ-4`.** Un servicio con 126 de 176 pares brasileños **podría ver mejor lo que pasa en Brasil**. **Mitigación:** A10 midió lo mismo sin ser una fuente regional. Pero no se puede descartar que la *proporción* esté inflada | `Posibilidad real · 40–60 %` |
| **H-4 — `Cereal2` fue desarticulada** | **Sin confianza.** Correlación temporal con una acción policial contra otras redes. **No hay ninguna fuente que lo afirme** y se consigna sólo para que nadie lo reabra como hecho | `Aprox. igual de probable · 40–60 %` |
| **H-5 — El cero solapamiento indica compartimentación real** | **Sin resolver, y es `G-1`.** Dos lecturas incompatibles, ninguna conclusión del informe apoyada en ella | `Aprox. igual de probable · 40–60 %` |
| **H-6 — Los picos del 13 y 18 de noviembre son actividad del adversario** | **Retenida con alternativa igual de fuerte.** 368 de 573 direcciones aparecen en dos días. Puede ser expansión de infraestructura **o** incorporación de familias nuevas al seguimiento de la fuente. **Es la pregunta de `G-6`, y es la misma de siempre: ¿la forma está en los datos o en la colección?** | `Aprox. igual de probable · 40–60 %` |

**Pre-mortem — si en seis meses este informe resulta equivocado, será por una de estas razones:**

1. **Porque alguien tomó las proporciones de una ventana de 97 minutos como la medida del fenómeno.** Es el riesgo 1 y el más probable, porque las cifras son concretas y se citan bien. **El 80,2 % es de hora y media de un jueves.**
2. **Porque la fuente clasifica de un modo que no entendimos**, y el hallazgo del 85 % de proxy era una propiedad de su etiquetado (`H-2`).
3. **Porque alguien ingirió los prefijos objetivo como indicadores y bloqueó redes de operadores brasileños legítimos.** Es el riesgo con consecuencia más grave y está contenido en `A.4` y `X-4`.
4. **Porque la fuente dejó de existir** y el informe se quedó sin base de datos renovable (`G-4`).
5. **Porque se leyó «número de eventos» como «intensidad del ataque».** La fuente **no publica volumen de tráfico**: un evento es una observación, no una magnitud.
6. **Porque se concluyó que Chile no está afectado** a partir de cero eventos en una ventana en la que tampoco había por qué verlos (`G-3`).

## O-8. Indicadores y señales de alerta temprana

| Señal | Qué indicaría | Dónde se ve |
|---|---|---|
| El contador acumulado de una familia secundaria crece un orden de magnitud en una semana | Promoción de familia residual a activa | Consulta por familia |
| Aparece una familia nueva en la matriz con infraestructura numerosa desde el primer día | **Posible sucesora de `Cereal2`**, o cambio de marca | Matriz + lista de C2 |
| Una dirección aparece con **dos comunidades de familia** | **Resolvería `KJ-9` en el sentido (a)** y sería una señal fuerte de vínculo entre operaciones | Comunidades del feed |
| Prefijos objetivo chilenos o argentinos en el flujo en vivo | **Desplazamiento regional del objetivo** (`E-4`) | Flujo con `family=all` |
| Caída brusca del número de pares BGP | Problema del servicio, o pérdida de confianza de los suscriptores | Tabla de clasificación |
| Un ASN concentrador pierde de golpe muchas direcciones | Efecto de una notificación de abuso: **mediría la palanca de `E-5.6`** | Lista de C2 por ASN |

---

# NIVEL TÁCTICO
### Para: Analistas de SOC, Ingeniería de detección, Operaciones de red · Horizonte: días

## T-1. Anatomía del ataque de pulso, que es la forma dominante y la que rompe la doctrina

<!-- cti:stages title="Lo que se observa en un pulso, y las dos únicas oportunidades de intervención" dwell="next" -->

| Etapa | Título | Elementos |
|---|---|---|
| Etapa 01 · Reclutamiento | El nodo se infecta | Enrutador doméstico o decodificador Android · credencial por omisión o vulnerabilidad conocida · **propagación por ADB** en el caso de `KATARU` · el dueño no nota nada |
| Etapa 02 · Mando | El nodo recibe la orden | Conexión al C2 — **573 direcciones, 58 ASN, mediana de vida 5,2 días** · **Única oportunidad de intervención en red: el agujero negro del feed** (`X-2`) |
| Etapa 03 · Pulso | La ráfaga | **Mediana 5 segundos** · UDP en el 85 % · **hasta 11 objetivos simultáneos del mismo operador** · reparto por múltiples prefijos de la misma red |
| Etapa 04 · Repetición | El bucle | **25,6 eventos/min sostenidos** en la ventana medida · el mismo operador recibe cientos de pulsos en una hora · **el efecto es acumulativo, no puntual** |

**Por qué el pulso es un problema distinto del DDoS grande, en tres puntos:**

1. **No dispara los umbrales pensados para picos sostenidos.** Cinco segundos de tráfico elevado, repetidos, pueden quedar por debajo de una media de cinco minutos y no activar nada, mientras degradan el servicio de forma continua.
2. **Agota la mitigación en lugar de superarla.** Un sistema de desvío que tarda decenas de segundos en converger **nunca llega a tiempo**, y si converge, el ataque ya terminó y el desvío se retira justo antes del siguiente pulso. **El adversario no necesita ganar: necesita que el defensor oscile.**
3. **Y reparte el daño entre prefijos para diluir la señal.** El ejemplo medido es nítido: **once eventos en el mismo segundo contra seis prefijos distintos de `Halver LTDA`**. Visto por prefijo, cada uno recibe poco; visto por operador, es un ataque.

> **La consecuencia de doctrina, y es la recomendación más concreta de este
> informe para un operador de red:** la detección tiene que estar
> **agregada por operador o por bloque, no por prefijo**, y la mitigación
> tiene que ser **preacordada y automática**, porque **no existe un
> procedimiento humano que opere en cinco segundos**. Es también la
> recomendación de A10 para este mismo fenómeno: acordar el desvío con el
> tránsito **antes** del ataque, no durante.

## T-2. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Desarrollo de recursos | T1583.003 | Acquire Infrastructure: Virtual Private Server | 625 direcciones de C2, con **62,9 % en cinco proveedores**. **Y el procedimiento medido en la versión 1.3:** `SZJL` **traslada 92 direcciones a un proveedor nuevo en un día** mientras vacía la mitad del anterior (`O-3.6`). **Versión 1.11:** `Potassium` pasa de **5 a 68 direcciones en `AS403005`**, en rangos cuyo objeto de registro no indica punto de presencia (`KJ-33`, `O-3.13.2`) |
| Desarrollo de recursos | T1584.005 | Compromise Infrastructure: Botnet | El propio objeto del informe: parque de enrutadores y dispositivos Android comprometidos. **Y el procedimiento medido en la versión 1.11:** una dirección pasa de una familia de proxy a otra **con una hora y cincuenta y un minutos entre la última confirmación y la primera observación** (`O-3.13.1`). **Corregido en la versión 1.12:** no pasa de una a otra, la comparten (`KJ-32`, `O-3.14.1`) |
| Desarrollo de recursos | T1583.005 | Acquire Infrastructure: Botnet | **El eje de alquiler**: las «redes» de proxy residencial que se venden por suscripción (`E-3`) |
| Acceso inicial *(al nodo)* | T1078.001 | Valid Accounts: Default Accounts | Vía clásica de reclutamiento en IoT. **Declarada por la fuente, no observada por nosotros** |
| Acceso inicial *(al nodo)* | T1190 | Exploit Public-Facing Application | **`Potassium`**: carga de intentos contra PHP por `CVE-2026-109618` y `CVE-2026-109619`. Sin instalación demostrada (`O-3.16.3`) |
| Ejecución | T1059.004 | Command and Scripting Interpreter: Unix Shell | Declarado para `Potassium`, `EZF3`, `Ouroboros`, `Tadashi`, `KATARU`, `HelloBot`, `Sarbot`, `Supercrone` |
| Acceso a credenciales | T1110.001 | Brute Force: Password Guessing | **`KATARU`**: contraseñas débiles de Telnet; por orden del operador, también de SSH. Según Nozomi (`O-3.15.2`) |
| Escalada de privilegios | T1068 | Exploitation for Privilege Escalation | **`KATARU`** incluye `CVE-2026-46300`, `CVE-2026-43284` y `CVE-2026-31431`. Nozomi duda de que funcionen en ARM |
| Persistencia | T1543.002 | Create or Modify System Process: Systemd Service | **`KATARU`**: servicio `network-dispatch` y temporizadores |
| Persistencia | T1053.003 | Scheduled Task/Job: Cron | **`KATARU`**: `@reboot` y `/etc/cron.d` |
| Mando y control | T1573.002 | Encrypted Channel: Asymmetric Cryptography | **`KATARU`**: intercambio X25519 y clave pública del servidor fijada en el binario, sobre TCP 6767 |
| Movimiento lateral | **T1021** | Remote Services | **`KATARU`: propagación por ADB**, el puente de depuración de Android. **Versión 1.13: Nozomi no la encontró en su muestra** (`O-3.15.2`). **Corregido en la versión 1.3:** las versiones 1.0–1.2 citaban `T1021.001`, que es *Remote Desktop Protocol* y no corresponde a ADB |
| Mando y control | T1071.001 | Application Layer Protocol: Web Protocols | `Titan` usa **túnel de control por WebSocket**; `FF1` inunda con HTTP/2 sobre TLS |
| Mando y control | T1568.003 | Dynamic Resolution: DNS Calculation | **`Potassium`** calcula la dirección de control intercambiando las dos mitades de la que devuelve el DNS. Según Nokia Deepfield (`O-3.16.2`) |
| Mando y control | T1571 | Non-Standard Port | **`Potassium`**: dos grupos de once puertos TCP altos, el segundo desde mayo de 2026 (`O-3.16.2`) |
| Mando y control | T1095 | Non-Application Layer Protocol | **`Aigogo` usa DTLS**; varias familias usan GRE como portador de UDP |
| Mando y control | T1572 | Protocol Tunneling | `CXFJ` y `SZJL`: relé de TCP y UDP por canales de retrollamada |
| Mando y control | T1090.002 | Proxy: External Proxy | **El eje entero de proxy residencial: 556 de 625 direcciones, el 89,0 %** —recomputado el 22-11 familia a familia—. Huella observada desde fuera: **abanico de puertos consecutivos, cada uno con reto `407` y reino propio** — `Proxy`, `proxy`, `Restricted` y, sin familia conocida, `atlas` (`O-3.7`) |
| Mando y control | T1105 | Ingress Tool Transfer | `Eclipse`: orden `UPDATE` que descarga y ejecuta una URL suministrada. `EZF3`: guion horario |
| Impacto | **T1498.001** | **Network Denial of Service: Direct Network Flood** | **La técnica central**: UDP, TCP y GRE contra prefijos de operadores |
| Impacto | T1499.002 | Endpoint DoS: Service Exhaustion Flood | `Liso` «TCP session holding»; `Cereal2` «session-pool flood» |
| Impacto | T1496 | Resource Hijacking | **`Manta`: descarga y ejecución de un minero** — declarado por la fuente |

**Dos observaciones sobre este mapa.** La primera: **la mitad de las técnicas son de desarrollo de recursos y de mando y control, no de impacto.** Eso es coherente con `KJ-2` y es lo que diferencia este ecosistema de un actor de intrusión: casi todo su esfuerzo está en **tener** la red, no en usarla. La segunda: **las técnicas de acceso inicial al nodo se consignan como declaradas por la fuente y no observadas por nosotros**, porque no tenemos ninguna muestra ni ningún dispositivo comprometido a la vista.

## T-3. Dónde atacamos en la Pirámide del Dolor

<!-- cti:pyramid -->

| Nivel | Indicador | Valor en este expediente |
|---|---|---|
| Trivial | Valores de hash | **Bajo.** `botnet.cl` no publica hashes. Los hay de `KATARU` (`A.18`) y de `Potassium` (`A.19`), de análisis de proveedor |
| Fácil | Direcciones IP | **Alto y operacionalizable, excepcionalmente, pero menos de lo que decía la versión 1.0.** El 19-11 eran 573 direcciones con mediana de vida de **5,2 días** y **el 91 % vistas en las últimas 24 h**. **Remedido el 22-11: de 625 direcciones sólo el 78,2 % se vio ese día** —116 llevaban un día sin verse y 20 llevaban dos—, es decir **un 21,8 % que el feed publica sin haber reobservado**. Caducan rápido y **el feed las renueva solo**, pero **renovar no es reverificar**: el valor sigue estando en la suscripción y no en la lista, con la salvedad de `X-2.3` |
| Simple | Nombres de dominio | **Bajo, salvo para `Potassium`.** `botnet.cl` publica direcciones, no dominios. Los de `Potassium` están en `A.19`, y en ella el dominio vale más que la dirección (`KJ-40`) |
| Molesto | Artefactos de red / anfitrión | **Alto.** El perfil de pulso —UDP a puerto **65535**, duración de 5 s, múltiples prefijos del mismo operador en el mismo segundo— es un artefacto de red **estable y propio de la familia** |
| Irritante | Herramientas | **Medio.** La matriz de capacidades por familia es, en la práctica, un catálogo de herramientas. **No verificado por nosotros** |
| Difícil | TTP | **El nivel que de verdad importa aquí:** el **modelo de negocio de pulso repetido contra operadores regionales**, y el de **alquiler de ancho de banda residencial**. Ninguno de los dos cambia porque bloqueemos direcciones |

> **La observación que este expediente añade a la pirámide, y contradice su
> lectura habitual:** normalmente se desaconseja operar en el nivel de las
> direcciones IP porque caducan. **Aquí no, y por una razón estructural: la
> caducidad la gestiona la fuente.** Una lista de 573 direcciones descargada
> hoy es basura en dos semanas; **una sesión BGP con el mismo origen es un
> control permanente** cuyo contenido se renueva sin intervención. **Lo que
> cambia el valor del indicador no es el indicador, es el mecanismo de
> entrega.**

## T-4. Hipótesis de caza

<!-- cti:accordion critical="^(H-1|H-2)\b" regional="^(H-5|H-6)\b" -->

| # | Hipótesis | Cómo se comprueba | Qué significa un positivo |
|---|---|---|---|
| **H-1** | **Algún anfitrión de nuestra red habla con una de las 573 direcciones de mando y control** | Cruzar la lista de C2 contra registros de flujo de 30 días. **Es la caza de mayor rendimiento del informe y se hace en una tarde** | **Tenemos un nodo de red de bots dentro.** No es un incidente de DDoS: es un dispositivo comprometido que obedece a un tercero |
| **H-2** | **Algún dispositivo de nuestra red resuelve o conecta a las direcciones del eje de proxy residencial** (las 487) | Mismo cruce, restringido a las familias de proxy | **Peor que H-1 en un sentido**: nuestro ancho de banda y nuestra dirección se están vendiendo, y nuestra reputación de IP es la que se gasta |
| **H-3** | **Recibimos tráfico de autenticación desde proxy residencial** | Buscar en los portales de acceso: direcciones residenciales de operadores con los que no tenemos relación, agente de usuario coherente, baja tasa de éxito y alta dispersión de direcciones por cuenta | Las defensas por reputación y geografía no nos protegen (`E-3`) |
| **H-4** | **Nuestros prefijos aparecen como objetivo en el flujo en vivo de la fuente** | Consulta del flujo con filtro de nuestro ASN. **Comprobación directa y gratuita** | Nos están atacando ahora y quizá no lo habíamos visto, porque el pulso no dispara umbrales |
| **H-5** | **Hay pulsos cortos repetidos contra nuestros prefijos que no disparan nuestros umbrales** | Agregar por **operador y por bloque**, no por prefijo, con ventanas de 10 s | `T-1`: el ataque que no vemos porque lo medimos mal |
| **H-6** | **Tenemos enrutadores o decodificadores domésticos en el perímetro del trabajo remoto con administración expuesta** | Inventario + barrido de los rangos de acceso remoto | Es el parque del que se nutren estas redes, **y el mismo que `CTI-2026-037` describió como objetivo estatal** |
| **H-7** | **Algún proveedor nuestro de tránsito o de alojamiento figura entre los cinco ASN concentradores** | Cruzar `A.3` con el inventario de proveedores | Tenemos una vía de notificación de abuso **con relación contractual**, que es la más eficaz que existe |
| **H-8** | **Hay sesión BGP con el feed y la política de importación es correcta** | Revisar que sólo se acepta `65535:666` y se rechaza el resto (`X-2.3`) | Un feed mal importado puede **aceptar rutas que no debía** |

## T-5. Brechas de visibilidad que hay que cerrar primero

| # | Brecha | Por qué duele aquí | Cómo se cierra |
|---|---|---|---|
| **V-1** | **Sin registros de flujo retenidos 30 días** | Sin ellos no se puede ejecutar `H-1` ni `H-2`, que son las dos cazas de mayor rendimiento | Retención de NetFlow/IPFIX en el borde |
| **V-2** | **Detección de DDoS agregada por prefijo y no por operador** | `T-1`: el pulso reparte el daño para quedar por debajo de los umbrales | Reagregar y bajar la ventana a 10 s |
| **V-3** | **Sin visibilidad del tráfico saliente de la red de invitados y de IoT** | El nodo de red de bots suele estar ahí, y suele ser el segmento con menos registro | Registro de flujo también en esos segmentos |
| **V-4** | **Sin medición de reputación de origen en los portales de acceso** | `H-3`: el proxy residencial entra por la puerta y con buena reputación | Métrica de dispersión de direcciones por cuenta y de ASN de origen |
| **V-5** | **Desvío de tránsito sin acuerdo previo y con activación manual** | `KJ-5`: cinco segundos. Es inútil por diseño | Contractual, no técnico (`E-5.2`) |

---

# NIVEL TÉCNICO
### Para: Ingeniería de red, automatización, TIP/SIEM · Vida útil: días–semanas

## X-1. El feed: parámetros de sesión

| Parámetro | Valor |
|---|---|
| Punto de presencia Chile | `rbl1.botnet.cl` → `38.7.199.217` *(publica A y AAAA)* |
| Punto de presencia São Paulo | `rbl2.botnet.cl` → `45.171.231.57` *(infraestructura cedida por un tercero según la propia página)* |
| Sistema autónomo remoto | **`AS64512`** — ASN privado |
| Tipo de sesión | **eBGP multisalto** |
| Dirección | **Sólo conexión: la inicia el suscriptor.** El feed **no importa** rutas del suscriptor |
| Familia de direcciones | **IPv4** en el servicio actual; ambos nombres publican A y AAAA |
| Contenido | **Una ruta `/32` por dirección de C2**, con camino `AS64512` + ASN de origen registrado |
| Recomendación del operador | **Establecer sesión con los dos extremos** para redundancia de camino |

### X-1.1 Cómo se obtiene la familia de cada dirección, y las tres trampas de esa consulta *(añadido en la versión 1.6)*

El listado general de mando y control del feed **no dice a qué familia pertenece
cada dirección**: devuelve dirección, sistema autónomo, país y las dos marcas de
tiempo, y nada más. La familia se obtiene **consultando el mismo recurso una vez
por familia** y cruzando. Tres trampas medidas el 01-12-2026, que cuestan una
jornada si no se conocen:

| # | Trampa | Qué ocurre | Cómo se resuelve |
|---|---|---|---|
| **1** | **El comodín vale en un recurso y es un error en el otro** | La consulta de **ataques** exige `family=all` explícito, y sin él devuelve en silencio una sola familia. La de **mando y control** rechaza ese mismo valor con `Unknown botnet family: all` | **Omitir el parámetro** en el recurso de mando y control para obtener el total, y **enumerar familia por familia** para la atribución |
| **2** | **El identificador no es el nombre** | Los nombres con que este informe presenta las familias —`CXFJ`, `SZJL`, `Aigogo`, `Aisuru-DDoS`— **son rótulos de presentación y la interfaz los rechaza**: exige un identificador en minúsculas. `CXFJ` falla; `cxfj` funciona | **Consultar siempre en minúsculas**, y no dar por inexistente una familia cuyo rótulo haya sido rechazado |
| **3** | **Las familias que atacan no son las que tienen infraestructura** | El recurso de ataques sólo expuso **cuatro** familias el 01-12-2026 —`bnetv2`, `liso`, `potassium`, `sixsayven`—, porque las familias de **proxy** no lanzan ataques y por tanto **no aparecen nunca ahí**. Es `E-3` visto desde la colección | **No derivar la lista de familias del recurso de ataques.** Partir de los rótulos que el expediente ya conoce, y aun así declarar el resto |

| **4** *(añadida en la versión 1.11)* | **Un error ruidoso que nuestro lector convierte en un cero mudo** | El extremo de mando y control rechaza `family=all` con **`404`** y `{"error":"Unknown botnet family: all"}`. Un lector que pida la clave `entries` **con una lista vacía por omisión** devuelve «cero direcciones» sin que nada falle, y el cero se parece a un día sin infraestructura | **Leer el código de estado antes que el cuerpo**, y **no poner lista vacía por omisión** al descifrar: que falte la clave tiene que ser un error, no un cero (`O-3.13.5`) |
| **5** *(añadida en la versión 1.11)* | **El agregado colapsa las direcciones con dos familias** | Una dirección con dos comunidades aparece **una sola vez** en la consulta sin parámetro, con **la primera observación más antigua y la última más reciente de las dos**. El relevo entre familias es invisible, y el lector no sabe a cuál atribuirla | **La consulta por familia es la única que da fechas por familia.** Con dos familias hay **dos pares de marcas de tiempo**, y el agregado no los distingue (`KJ-32`, `O-3.13.1`) |

**Y la brecha que esto deja declarada —CERRADA el 16-12-2026 por la enumeración de las treinta y siete comunidades, que cubre 844 direcciones de 844 (`O-3.13.4`)—.** Con los trece identificadores que
conocemos se atribuyó familia a **519 de las 535 direcciones del feed (97,0 %)**.
**Dieciséis quedan sin atribuir** porque no conocemos todos los identificadores
de familia y la interfaz no publica el catálogo. Toda proporción por familia de
este informe se calcula sobre 519, no sobre 535, y **las dieciséis podrían
pertenecer a una familia que el expediente no conoce** (`G-15`).

## X-2. Consumo del feed

### X-2.1 Política de importación — el principio que no hay que romper

La página del feed es explícita en algo que conviene repetir: **sólo `65535:666` activa el descarte; todas las comunidades `64512:*` son informativas.** De ahí la política correcta, en dos reglas y en este orden:

```
1) si las comunidades BGP incluyen 65535:666  ->  marcar como agujero negro y ACEPTAR
2) en cualquier otro caso                     ->  RECHAZAR
```

**Una decisión previa, desde la versión 1.13: qué hacer con `64512:4039`, la comunidad de `dropper`.** Sus direcciones son probablemente de abonados (`KJ-38`) y descartarlas puede cortar tráfico legítimo. Se recomienda rechazar esa comunidad **antes** de la primera regla, o aceptarla sin descarte para observar. La fuente no aclara si esas rutas llevan `65535:666`: hay que comprobarlo en la propia sesión.

La segunda regla es la importante y es la que se olvida: **una sesión de feed de terceros debe rechazar por omisión todo lo que no se esté esperando.** Sin ella, un error del origen —o un compromiso del origen— puede inyectar rutas en nuestra tabla.

### X-2.2 Plantilla de MikroTik RouterOS v7, que es la del fabricante más extendido en la región

```
# 1 · Política de entrada: marcar el agujero negro y rechazar el resto
/routing/filter/rule
add chain=BOTNET-CL-BGP-IN \
    rule="if (bgp-communities includes 65535:666) { set blackhole yes; accept; }"
add chain=BOTNET-CL-BGP-IN rule="reject;"
```

El sitio publica además la creación de las dos conexiones eBGP multisalto de sólo conexión con la política anterior adjunta, y plantillas equivalentes para **Juniper Junos OS, Huawei VRP y Cisco IOS / IOS XE**. **Se recomienda tomarlas del propio sitio** en lugar de transcribirlas aquí, por la razón de higiene de `CTI-2026-032`: una configuración mal copiada no falla de forma visible, y un carácter de más en una política de importación de BGP tiene consecuencias peores que un indicador inútil.

### X-2.3 Política conservadora para una primera adopción

Para quien no quiera descartar 573 rutas el primer día, las comunidades permiten una adopción por fases **sin perder la mayor parte del beneficio**:

| Fase | Política | Cobertura | Riesgo |
|---|---|---|---|
| **1 · Observar** | Aceptar e instalar **sin** marcar agujero negro; medir cuántos de nuestros flujos tocan esas rutas | 100 % de visibilidad, 0 % de bloqueo | **Nulo.** Y responde `H-1` sin esperar a tener registros de flujo históricos |
| **2 · Descartar lo fresco** | Descartar sólo lo que lleve `64512:3001` *(visto hace menos de 24 h)* | La infraestructura activa | Mínimo |
| **3 · Descartar todo menos lo viejo** | Descartar todo salvo `64512:3003` *(más de 7 días sin verse)* | Casi total | Bajo |
| **4 · Completo** | Descartar todo lo que lleve `65535:666` | Total | Bajo, con revisión de falsos positivos. **Y una salvedad medida en la versión 1.3:** descarta también lo que la fuente ya no reobserva —el 21,8 % del feed el 22-11— |

> **La fase 1 es la recomendación de este informe para empezar hoy**, porque
> **convierte el feed en un sensor antes de convertirlo en un control**, y
> porque un operador que mide primero puede justificar el bloqueo después con
> datos propios en lugar de con la palabra de un tercero.

> **Y una consecuencia que la versión 1.0 no podía ver, porque hacía falta un
> segundo punto en el tiempo** *(añadida en la versión 1.3)*. La proporción de
> direcciones vistas en las últimas 24 horas **cayó del 91 % al 78,2 % entre el
> 19 y el 22 de noviembre**: el 21,8 % restante son rutas que el feed sigue
> anunciando sin haberlas reobservado. **No hay que leerlo como que el adversario
> se apagó** —de ocho direcciones muestreadas con última observación del 20 o del
> 21, **las ocho seguían con servicio activo en un escáner independiente el
> 22**—, sino como **pérdida de cobertura del sensor**. De ahí la revisión de la
> recomendación: **las comunidades de antigüedad `64512:300x` dejan de ser una
> comodidad de adopción y pasan a ser un control de calidad.** Quien opere en
> fase 4 debería **marcar, medir y revisar** lo que llega con `64512:3003`
> —visto hace más de siete días— en lugar de descartarlo sin más, porque en ese
> tramo se acumula justamente lo que la fuente ha dejado de mirar.

## X-3. Detección del pulso

### X-3.1 La agregación correcta

```
# Pseudocódigo. La clave es la ventana corta y la agregación por BLOQUE, no por IP.
ventana = 10 segundos
para cada (bloque_destino /24 o superior) en flujos_entrantes:
    paquetes = suma(paquetes en ventana)
    si paquetes > umbral_bloque(bloque) y duracion_rafaga < 15 s:
        registrar PULSO(bloque, ventana, protocolo, puerto)

# Y la señal que de verdad distingue este patrón de un pico cualquiera:
si cuenta_distinta(bloques_destino con PULSO en el mismo segundo) >= 3:
    alertar "ATAQUE DE PULSO DISTRIBUIDO POR SUBREDES"
```

**La segunda condición es la que importa** y es la que el expediente permite escribir: el adversario reparte el pulso entre **varios prefijos del mismo operador en el mismo segundo** —hasta once en nuestra medición—, de modo que **la simultaneidad entre bloques es una señal más limpia que el volumen en cualquiera de ellos.**

### X-3.2 Artefactos de red del perfil dominante

| Artefacto | Valor observado | Nota |
|---|---|---|
| Protocolo | **UDP en el 85,3 %** (2.133 de 2.500), TCP en el 14,7 % | |
| Puerto de destino | **`65535` en el 79,6 %** de los eventos con puerto declarado | **Puerto no asociado a ningún servicio legítimo.** Es la señal más barata del expediente |
| Duración | **5 s en el 79,2 %**; 60 s en el 20,2 % | Bimodal: pulso y ráfaga corta |
| Simultaneidad | 23,2 % de los segundos con ≥2 eventos | Máximo 11 |
| GRE | Presente como portador de UDP en varias familias | Un descarte de GRE no solicitado en el borde es barato |

## X-4. Higiene: la advertencia inversa de `CTI-2026-040`

> ⚠ **Esta es la advertencia operativa más importante del informe.**
>
> Esta fuente publica **dos clases de direcciones que no se deben confundir
> nunca**, y la confusión no es hipotética: están en el mismo servicio, con
> interfaces parecidas, y una de las dos es una lista de víctimas.
>
> | Clase | Qué es | Tipo en `ioc_index.csv` | Acción |
> |---|---|---|---|
> | **Direcciones de mando y control** (573) | Infraestructura adversaria clasificada por la fuente | **`ipv4`** — **sí** entra en los agregados planos | Bloqueo, con la política de `X-2.3` |
> | **Prefijos y ASN objetivo** (258 prefijos, 69 ASN) | **Redes de operadores brasileños legítimos que están siendo atacadas** | **`artefacto`** y **`asn`** — **no** entran en los agregados | **NUNCA bloquear.** Se consignan para medir victimología |
>
> **Una ingesta automática que tome «las direcciones de botnet.cl» sin
> distinguir las dos vistas bloqueará a `Halver LTDA`, `EGR NET`, `Speednet`,
> `INETVIP` y otros trece operadores brasileños**, es decir, a los atacados. Y
> el fallo sería silencioso: el bloqueo funcionaría perfectamente, y el
> síntoma aparecería días después como pérdida de conectividad con clientes o
> proveedores en Brasil.
>
> **`CTI-2026-040` tuvo que advertir de lo contrario** —seis direcciones de
> banda ancha latinoamericana dentro de un aviso oficial de indicadores, que
> no debían bloquearse—. **Aquí el riesgo está en el otro sentido y es
> mayor**, porque la vista de objetivos es la más llamativa del servicio y la
> que un recolector automático encontrará primero.

## X-5. Mitigaciones de configuración con efecto directo

| # | Medida | Dónde | Efecto | Coste |
|---|---|---|---|---|
| **X-5.1** | **Desvío ante DDoS preacordado con el tránsito, con activación automática** | Contrato + borde | **El único control que opera en la escala de `KJ-5`** | Medio |
| **X-5.2** | **Sesión BGP con el feed, fase 1 (observar)** | Borde | Convierte el feed en sensor; responde `H-1` sin histórico | **Bajo** |
| **X-5.3** | **Agregación de detección por bloque con ventana de 10 s** | Detección | Hace visible el pulso (`X-3.1`) | Bajo |
| **X-5.4** | **Descarte de GRE no solicitado en el borde** | Borde | Elimina un portador usado por varias familias | Bajo |
| **X-5.5** | **Bloqueo de salida a UDP/65535 desde segmentos de usuario e IoT** | Borde | **No defiende de recibir el ataque: impide participar en él** si tenemos nodos infectados | Bajo |
| **X-5.6** | **Segundo factor resistente a suplantación en todo portal de acceso** | Identidad | **La única defensa real contra el eje de proxy residencial** (`E-3`, `H-3`) | Medio |
| **X-5.7** | **Segmentar y registrar la red de invitados y de IoT** | Red | Es donde vive el nodo y donde menos se mira (`V-3`) | Medio |
| **X-5.8** | **Inventario y endurecimiento del parque de enrutadores domésticos del trabajo remoto** | TI | Corta el reclutamiento en la etapa 01 | Medio |

---

## 14. Brechas de inteligencia y requisitos de colección

| # | Brecha | Impacto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| ~~**G-1**~~ **CERRADA el 2026-12-16 (v1.11)** | **No sabíamos si el cero solapamiento de `KJ-9` era del ecosistema o del clasificador.** La respuesta es **del ecosistema**: `101.47.50.177` lleva hoy dos comunidades de familia, de modo que el clasificador **sí** puede asignar varias y el cero medido cinco veces es una propiedad de lo observado (`KJ-32`, `O-3.13.1`) | — | **Cerrada por medición propia, sin necesidad del correo al operador que esta brecha pedía** | — |
| **G-2** | **Todas las proporciones del flujo salen de dos ventanas de la MISMA TARDE** | Riesgo 1 del pre-mortem. **Parcialmente cerrada en la versión 1.1**: la segunda ventana sostuvo las proporciones dentro de 3,5 puntos (`O-3.5`). **Lo que sigue abierto es la variación por hora del día y por día de la semana** | Continuar el muestreo durante días, no horas. **Y con una sesión BGP en fase 1 se obtiene gratis para la infraestructura** (`G-2.1`) | **1** |
| **G-2.1** | No tenemos serie temporal de la infraestructura | Impide medir la vida real de las direcciones y el efecto de las notificaciones de abuso. **Parcialmente cerrada en la versión 1.3**: la remedición del 22-11 contra las cifras del 19-11 dio el primer punto de serie y **produjo `KJ-11`** — tres días bastaron para detectar una migración completa de proveedor (`O-3.6`). **Lo que sigue abierto es la serie continua**, que un delta de tres días no sustituye | **Sesión BGP en fase 1**: da la serie de forma continua y gratuita (`O-5`). **Y, mientras no la haya, remedir los agregados de `A.2` y `A.3` y no sólo leer el delta diario** | 2 |
| **G-3** | **Cero eventos contra Chile en la ventana, y no sabemos si es una ausencia o un artefacto** | Podríamos estar declarando una ausencia no medida (`E-2.2`) | El mismo muestreo de `G-2`, con filtro por ASN propios | 2 |
| **G-4** | **La fuente no publica identificación de su entidad operadora ni contacto** | **Riesgo de concentración**: si cierra, este informe pierde su base de datos | Contacto directo; y evaluar una segunda fuente de telemetría | 2 |
| **G-5** | **No tenemos expediente del ecosistema de proxy residencial** | Es el 85 % de la infraestructura y el eje que más nos afecta como organización | Expediente propio partiendo de BADBOX 3.0 y de las siete familias de `O-1` | **1** |
| **G-6** | **368 de 573 direcciones aparecen en dos días (13 y 18 de noviembre) y no sabemos por qué** | Puede ser expansión del adversario o incorporación de familias al seguimiento | Preguntar a la fuente; o detectarlo en la serie de `G-2.1` | 2 |
| **G-7** | **`Potassium` tiene 304.258 eventos y ningún expediente** | Es la tercera familia del ecosistema y la segunda activa | Expediente propio | 2 |
| **G-8** **(PARCIAL en 1.13)** | **No verificamos la matriz de capacidades** | Afirmaciones como el minero de `Manta` o el ADB de `KATARU` son de la fuente. **Para `KATARU` ya hay un análisis independiente, y no encuentra el ADB** (`O-3.15.2`). **Para `Potassium` hay tres**, y dos confirman la consola remota (`O-3.16`) | Muestras, o un análisis de proveedor independiente | 3 |
| **G-9** | **No sabemos el volumen de tráfico de ningún ataque** | Impide cualquier juicio de magnitud | La fuente no lo publica. Requiere telemetría de operador | 3 |
| **G-12** | **`Eclipse` se ha quedado sin ninguna dirección viva, y con ella desaparece el único solapamiento entre dos familias de DDoS que `KJ-9` ofrecía** | **Toca a `KJ-9` y a `A.2`**: el bloque `141.98.10.0/24` aloja hoy **cinco direcciones y las cinco son de `Aisuru-DDoS`**; la coincidencia con `Eclipse` **deja de ser observable**, de modo que la conjetura de §O-3.4 sobre `Eclipse` como herramienta o prueba del mismo entorno **ya no se puede comprobar ni refutar con esta fuente**. El vínculo `Hotota`↔`LinkFog` en seis bloques no está afectado | **Serie temporal** (`G-2.1`): sólo un histórico de la infraestructura dice si `Eclipse` se apagó, se renombró o nunca tuvo infraestructura propia. **Y, mientras no la haya, no citar el solapamiento DDoS como observación vigente** | 2 |
| **G-11** | **No sabemos si las direcciones de `Hotota` y `LinkFog` dentro de un mismo `/24` están asignadas en lote** | Decidiría si el vínculo de seis bloques es un operador común o una coincidencia de proveedor (`O-3.4`) | Análisis de contigüidad sobre la lista que ya tenemos, con un criterio de «mismo lote» establecido antes de mirar | 2 |
| **G-13** *(nueva en 1.5)* | **El feed que este informe usa como fuente principal no es el universo: una segunda fuente conoce doce direcciones de `Potassium` que él no tiene** | **El recuento de 524 direcciones vivas es un suelo**, y cualquier afirmación de reparto por familia hereda esa incertidumbre. No afecta a los juicios de clase —que descansan en propiedades, no en recuentos— pero sí a toda cifra de inventario | Cruzar el feed completo contra el lote de siete días de la segunda fuente, familia por familia. **Una hora**, y da además el porcentaje de solapamiento, que es el dato que falta para saber cuánto vale cada fuente | **1** |
| **G-14** *(nueva en 1.5)* | **No sabemos si el dominio de tercero que resuelve a `64.176.21.112` es un registro colgando o una máquina comprometida** | Decide si hay **una víctima chilena** en este expediente o sólo un registro DNS olvidado. **Es la diferencia entre un hallazgo regional y una nota de higiene** | **No se cierra desde fuera y no se va a intentar desde aquí**: exige preguntar al titular o al proveedor. Lo correcto es que lo haga el CSIRT nacional o el propio proveedor de nube | **2**, y con la salvedad de que el coste de equivocarse señalando a un tercero es alto |
| ~~**G-15**~~ *(nueva en 1.6)* · **CERRADA el 2026-12-16 (v1.11)** | **No conocíamos el catálogo de identificadores de familia del feed, y 16 de 535 direcciones quedaban sin atribuir.** La enumeración de las treinta y siete comunidades cubre hoy **844 de 844**: el residuo es **cero** y ninguna proporción por familia se calcula ya sobre un subconjunto (`O-3.13.4`) | — | **Cerrada por enumeración exhaustiva.** El catálogo sigue sin publicarse, pero la cobertura es comprobable por la suma | — |
| **G-10** | **Sin telemetría propia** | Limitación estructural de toda la cartera | Registros de flujo retenidos (`V-1`) | 2 |

**Disparadores de reevaluación.** `I-1`: una dirección con dos comunidades de familia —resolvería `G-1`—. **CUMPLIDO el 16-12-2026, diecisiete días después de que la versión 1.6 lo midiera en cero: `101.47.50.177` lleva dos, y `G-1` se cierra** (`KJ-32`, `O-3.13.1`). **El disparador se sustituye por uno más fino:** lo que hay que vigilar ahora no es que vuelva a ocurrir, sino **una dirección con dos familias de NEGOCIOS DISTINTOS** —una de proxy y una de denegación de servicio a la vez—, que es lo único que refutaría la separación de `KJ-2`. `I-2`: aparición de prefijos chilenos o argentinos en el flujo —`E-4`—. `I-3`: una familia nueva con infraestructura numerosa desde el primer día —posible sucesora de `Cereal2`—. `I-4`: caída brusca de los pares BGP o indisponibilidad del servicio —`G-4`—. `I-5`: que el muestreo longitudinal desmienta la proporción brasileña —`G-2`—. `I-6`: que un ASN concentrador pierda de golpe muchas direcciones —mediría la palanca de `E-5.6`—. **CUMPLIDO el 22-11-2026, y con el resultado contrario al previsto: `AS45102` perdió 16 direcciones y `SZJL` las reconstituyó —ampliadas— en `AS150436` en un día** (`KJ-11`, `O-3.6`). **El disparador se reformula:** lo que hay que vigilar no es que un ASN se vacíe, sino **que el recuento total de direcciones de la familia baje**, porque sólo eso distingue remediación de migración. `I-7`: **aparición de la huella `x-proxy-agent: atlas` en una dirección atribuida a una familia distinta de `Aisuru-Proxy`**, que indicaría software de proxy compartido entre operaciones —o en una cuarta dirección del mismo conjunto, que mediría su crecimiento—. `I-8`: **que `Eclipse` recupere infraestructura viva**, que reabriría el único solapamiento entre dos familias de DDoS y resolvería `G-12`. `I-9`: **que el recuento total de `SZJL` baje de 115**, que sería la primera señal de remediación real y no de migración, y la única métrica que `I-6` reformulado acepta. **Estado al 16-12-2026: 84 direcciones, 81 de ellas otra vez en `AS150436` y 59 en un solo bloque.** Son menos de 115, pero **la serie va al alza** —3 el 24-11, 65 el 09-12, 84 hoy—, de modo que **el disparador no se da por cumplido**: lo que mide es remediación, y lo que hay es crecimiento. `I-10`: **una dirección con dos familias de negocios distintos** —el `I-1` sustituido—. **Sin cumplir al 29-12-2026.** `I-13` *(nuevo en 1.12)*: **que `honeygain` u otra de las ocho familias barridas el 26-12 reaparezca con las mismas direcciones**, lo que confirmaría que la caída fue de la fuente (`KJ-35`). `I-14` *(nuevo en 1.12)*: **una tercera coincidencia de bloque entre `friendlyguy` y `potassium`** (`KJ-36`). `I-15` *(nuevo en 1.13)*: **un objetivo chileno entre los ataques de `KATARU`**, o un controlador suyo en Chile (`KJ-37`). **Sin cumplir al 01-01-2027.** `I-16` *(nuevo en 1.14)*: **un servidor PHP infectado por `Potassium` y confirmado por su dueño o por un proveedor**, o un controlador suyo de nuevo en Chile (`KJ-39`, `KJ-41`).

---

# ANEXOS

## Anexo A — Indicadores, con su valoración y su acción permitida

> **Lea `A.4` antes de ingerir nada de este anexo.** Contiene la única lista de
> este informe que **no debe bloquearse jamás**, y es la que un recolector
> automático encontrará primero.

### A.1 — El patrón de red del pulso · **el indicador más duradero del expediente**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| pattern | **UDP con destino al puerto `65535`** | **La señal más barata de todo el informe.** Presente en el 79,6 % de los eventos con puerto declarado. El `65535` **no corresponde a ningún servicio legítimo**: es el último puerto del espacio y aquí funciona como valor por omisión del constructor del ataque. Un solo filtro lo ve | **Alta como señal de familia** | **Sin caducidad mientras el constructor no cambie su valor por omisión** | **Detección y, en salida desde segmentos de usuario e IoT, bloqueo** (`X-5.5`) |
| pattern | **Ráfagas de ~5 segundos repetidas, contra el mismo destino o el mismo operador** | El modo normal de operación: **1.979 de 2.500 eventos duraron 5 s**. **Y es el patrón que los umbrales de media móvil de cinco minutos no ven**: hay que medir en ventanas de 10 s | **Alta** | Sin caducidad como método | **Detección con reagregación** (`X-3.1`). No alerta por sí sola |
| pattern | **Dos o más prefijos del MISMO operador atacados en el mismo segundo** | **La señal discriminante del expediente, y la que menos organizaciones tienen.** 23,2 % de los segundos con actividad; **máximo de once eventos simultáneos contra seis prefijos de un mismo operador**. Visto por prefijo es poco; visto por operador es un ataque | **Alta** | Sin caducidad | **Alerta** (`X-3.1`). Requiere agregar por bloque u operador, no por prefijo |
| pattern | **GRE no solicitado encapsulando UDP** | Declarado por la fuente en `Liso`, `Yerco`, `SixSayven`, `MINIv3`, `Kyorij` y `Supercrone`. Un descarte en el borde es barato y sin efecto colateral si no se usa GRE legítimamente | Media | Sin caducidad | **Bloqueo en el borde** (`X-5.4`) |
| pattern | **Objetivos `/32` individuales mezclados con prefijos de operador** | El 13,1 % de los objetivos de `Liso` son `/32`: **anfitriones concretos, no redes**. Compatible con ataque por encargo contra servidores de juego alojados en esas redes (`E-2.1`) | Media | Sin caducidad | **Contexto de investigación**, no detección |

### A.2 — Bloques concentradores de infraestructura · **el pivote de caza correcto**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`43.117.72.0/24`** | **43 direcciones de `SZJL`** en un solo bloque, en `AS45102`. El bloque entero es infraestructura de una familia de proxy | Alta | **Volátil: revisar en 14 días** | **Caza y vigilancia.** Ver nota de higiene de `A.8` sobre por qué no va como `ipv4` |
| artefacto | **`207.174.105.0/24`** | 32 direcciones de `Aigogo`, `AS835` | Alta | Volátil | Caza y vigilancia |
| artefacto | **`66.92.19.0/24`** | **32 direcciones y TRES familias: `CXFJ`, `Hotota`, `LinkFog`**, `AS62610`. Uno de los doce bloques compartidos (`O-3.4`) | Alta | Volátil | **Caza prioritaria**: es el bloque de mayor densidad y de mayor valor analítico |
| artefacto | **`74.119.149.0/24`** | 26 direcciones de `Aigogo`, `AS835` | Alta | Volátil | Caza y vigilancia |
| artefacto | **`185.91.127.0/24`** | 24 direcciones de `Aigogo`, `AS49581` | Alta | Volátil | Caza y vigilancia |
| artefacto | **`66.92.17.0/24`** | **22 direcciones y tres familias**: `CXFJ`, `Hotota`, `LinkFog`, `AS62610` | Alta | Volátil | Caza prioritaria |
| artefacto | **`141.98.10.0/24`** | **6 direcciones, `Aisuru-DDoS` y `Eclipse`**, `AS209605`. **El único solapamiento entre dos familias de DDoS** (`O-3.4`) | Alta como observación; **baja** como vínculo | Volátil | **Caza y requisito de colección** (`G-11`) |
| artefacto | **`199.190.45.0/24` · `98.96.225.0/24` · `98.96.240.0/24` · `107.151.209.0/24` · `128.14.145.0/24` · `69.165.76.0/24`** | **Los seis bloques donde coinciden `Hotota` y `LinkFog`** — el vínculo más fuerte entre dos familias que este informe ofrece. Todos en `AS62610` | Alta como observación; **moderada** como vínculo | Volátil | **Caza y `G-11`** |

### A.3 — Sistemas autónomos concentradores · **la palanca no técnica**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| asn | **`AS62610`** — Zenlayer Inc | **147 de 573 direcciones: el 25,7 % de toda la infraestructura del ecosistema en un solo sistema autónomo.** Y **once de los doce bloques compartidos** están aquí. Perfil: proxy residencial, bloques enteros | **Alta** | Estructural | **Notificación de abuso documentada** (`E-5.6`). **No bloquear el ASN**: es un proveedor legítimo con clientes legítimos |
| asn | **`AS835`** — GoCodeIT Inc | 58 direcciones. Perfil: proxy (`Aigogo`) | Alta | Estructural | Notificación de abuso |
| asn | **`AS45102`** — Alibaba (US) Technology | 45 direcciones. Perfil: proxy (`SZJL`) | Alta | Estructural | Notificación de abuso |
| asn | **`AS49581`** — Tube-Hosting | 42 direcciones. Perfil: proxy (`Aigogo`) | Alta | Estructural | Notificación de abuso |
| asn | **`AS63199`** — CDS Global Cloud | 30 direcciones. Perfil: proxy | Alta | Estructural | Notificación de abuso |
| asn | **`AS14061`** — DigitalOcean | **30 direcciones, y es el primero del eje de DDoS**, no del de proxy. Repartido en al menos cuatro países | Alta | Estructural | Notificación de abuso. **Proveedor con proceso de abuso maduro: es el más probable de responder** |
| asn | **`AS209605`** — UAB Host Baltic · **`AS131366`** — Lanit Technology · **`AS403005`** — Blatant Technologies | 6, 6 y 11 direcciones. **Perfil de DDoS**: proveedores pequeños, unidades sueltas | Alta | Volátil | Notificación de abuso, con expectativa baja |

> **Los cinco primeros concentran 322 direcciones, el 56,2 %.** Es la cifra que
> convierte una lista de 573 indicadores en **cinco conversaciones**, y es la
> misma estructura de concentración que `CTI-2026-018` encontró en el abuso de
> dominios: **el problema tiene nombres propios y es, en principio, remediable
> por política de proveedor.**

### A.4 — Prefijos y ASN OBJETIVO · ⚠ **NO BLOQUEAR BAJO NINGUNA CIRCUNSTANCIA**

<!-- cti:note type="warn" -->

> ⚠ **Estos son los atacados.** Son redes de **operadores de fibra brasileños
> legítimos**, y se consignan aquí **únicamente para medir victimología y para
> que quien tenga relación comercial con ellos sepa que están bajo ataque**.
> Van con tipo `artefacto` y `asn` **para que no entren en los agregados
> planos**. Bloquearlas produciría pérdida de conectividad con clientes y
> proveedores en Brasil, y el fallo sería silencioso durante días.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| asn | **`AS274564`** — Halver LTDA (BR) | **La red más atacada de la ventana: 550 de 2.500 eventos.** Y el caso del ataque simultáneo a seis de sus prefijos en un mismo segundo | Alta | 60 días | **SÓLO victimología.** **NUNCA bloqueo** |
| asn | **`AS263415`** — EGR NET · **`AS52532`** — Speednet · **`AS264886`** — GD NET · **`AS263994`** — Fullnet · **`AS263623`** — GOX · **`AS53072`** — INETVIP · **`AS52947`** — PARAOPEBANET · **`AS266498`** — UNIVERSO FIBER · **`AS267357`** — Livenet · **`AS271252`** — BHNET · **`AS270641`** — YAS · **`AS273350`** — Gns Telecom · **`AS264862`** — TRIANGULO NET · **`AS270336`** — Careassunet · **`AS268568`** — IMPLANTAR · **`AS267158`** — MG NET · **`AS266641`** — Lavrasnet (todos BR) | **Diecisiete operadores regionales brasileños entre los más golpeados, y ningún operador nacional.** Es la base de `KJ-4`, corroborada independientemente por A10 nueve meses antes | Alta | 60 días | **SÓLO victimología.** **NUNCA bloqueo** |
| asn | **`AS201106`** — Spartan Host Ltd (US) | 231 eventos: **el único objetivo no brasileño relevante de `Liso`**, con prefijos `/32` individuales. Perfil de alojamiento de servidores de juego | Alta | 60 días | SÓLO victimología |
| cartera | **258 prefijos objetivo distintos**, no transcritos aquí | **Decisión de higiene deliberada.** Transcribir 258 prefijos de víctimas en un documento de indicadores **maximiza el riesgo de ingesta errónea** sin aportar nada: quien necesite la lista puede consultarla en la fuente con su propio ASN como filtro (`H-4`) | — | — | **No ingerir.** Consultar en origen |

### A.5 — Direcciones de mando y control alojadas en Latinoamérica, y el prefijo chileno que reincide *(ampliado en la versión 1.4)*

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| ipv4 | **`64.176.16.182`** | **La primera dirección de C2 alojada en Chile que vio este informe.** Pertenece a `Liso` en `AS20473`, y ThreatFox la etiqueta **`Jackskid`** —el nombre con el que esa fuente registra a esta familia, ver `CTI-2026-045` `KJ-15` y `KJ-16`—. **CORREGIDO en la versión 1.5:** la versión 1.0 la dio por muerta el **18-11 a las 08:55** porque el feed dejó de listarla, y la remedición del 24-11 muestra que **un segundo reportante la reconfirmó hasta el 21-11 08:45 UTC** y que un escáner independiente la vio responder el **21-11 17:20**. `CTI-2026-045` `KJ-9` y `§O-5.4` lo detallan | **Alta** para la asignación; **moderada** para el servicio | **Caducada hoy. La ventana histórica es del 18-11 08:32 al 21-11 08:46 UTC**, no de media hora | **Caza retrospectiva sobre tres días.** Bloqueo sin valor hoy |
| ipv4 | `23.251.55.81` · `23.251.55.155` · `23.251.56.95` · `23.251.56.138` · `23.251.56.223` · `23.251.57.18` · `23.251.57.149` · `23.251.57.223` | **Ocho direcciones en `AS62610` geolocalizadas en Brasil**, aparecidas todas el **13-11** —el día del pico de 200 direcciones— y activas al cierre | Alta | **Volátil: 14 días** | Bloqueo por el feed; caza en registros de flujo |
| ipv4 | `128.1.239.194` · `129.227.121.2` | Dos direcciones en `AS21859`, Zenlayer, geolocalizadas en Brasil. La primera es de las más antiguas del conjunto: **primera observación el 03-11** | Alta | Volátil | Bloqueo por el feed; caza |
| artefacto | `79.127.208.195` | `AS60068`, geolocalizada en Brasil. Aparecida el 18-11 | Alta | Volátil | ⚠ **SÓLO caza y vigilancia. NO bloquear:** el rango está registrado como `CDN77-SAO`, punto de presencia de una red de distribución de contenido (`KJ-18`) |
| ipv4:puerto | **`64.176.22.37:7193`** · **`64.176.21.112:7193`** · **`64.176.21.112:23789`** | **Dos direcciones de `Potassium` alojadas en Santiago de Chile**, primera observación el **24-11-2026 a las 02:36 y 04:45 UTC**, y **última a las 20:40 y 20:37 del mismo día: dieciocho horas activas, no un pulso**. **CORROBORADAS POR UN SEGUNDO SENSOR** *(añadido en 1.5)*: ThreatFox las publica como `Potassium` con confianza 100, reportante `deepfield`, primera observación 02:48 y 03:43/04:47 UTC, **con los puertos de escucha** — y uno de los dos anfitriones expone **dos puertos**. ⚠ **Dos acotaciones para no inflar el grado:** `deepfield` es **Nokia Deepfield**, la misma organización cuyo análisis de binario cita `CTI-2026-045`, de modo que es un sensor distinto del feed chileno **pero no una organización ajena a esta cartera**; y las entradas **no están reobservadas** (`last_seen` vacío), así que es **una primera observación de otro sensor, no una confirmación sostenida** (`N6` de la compuerta de enriquecimiento). **`Potassium` es familia de DDoS con ejecución remota de código** por la matriz de la fuente y por `KJ-12`. Un escáner de servicios independiente geolocaliza además `64.176.21.112` en **Santiago, Chile**, que es la **cuarta** vía que sitúa esta infraestructura en el país | **Alta** para la observación y para la familia *(dos fuentes independientes)*; **alta** para la ubicación *(geofeed del operador y escáner coinciden)* | **Volátil: 14 días** | **BLOQUEO POR DIRECCIÓN: sí**, y caza en registros de flujo **acotada al 24-11 desde las 02:36 UTC**. La prohibición que esta dirección arrastra es de **nombre**, no de dirección, y está escrita en la fila siguiente para que ninguna ingesta la lea como una excepción de esta (`KJ-16`) |
| artefacto | **Un dominio `.cl` de un tercero legítimo resuelve HOY a `64.176.21.112`** | **La dirección es de `Potassium`; el nombre del dominio NO se reproduce** y la razón está en `KJ-16`: su titular es una empresa chilena que no ha confirmado nada y que probablemente sólo dejó un registro DNS colgando sobre una dirección de nube reciclada. Esa dirección sirvió **su sitio web con su propio certificado hasta el 21-10** y `nginx` hasta el **10-11**; el DNS pasivo registra **cuatro nombres en tres meses**, dos de ellos `.cl`. **Lo accionable:** el bloqueo por dirección es correcto, **el bloqueo por nombre sería un error**, y **una coincidencia en registros anterior al 24-11 02:36 UTC probablemente sea tráfico web legítimo y no mando y control** | **Alta** para las observaciones; **moderada** para la lectura de reciclaje | Mientras el registro siga apuntando ahí | **NO ingerir como indicador. NO bloquear el nombre.** Acotar por ventana toda caza sobre la dirección. Quien necesite el nombre lo obtiene con el procedimiento del `Anexo F` |
| pattern | **Puerto de escucha `7193/tcp` en cualquier dirección** ⚠ **CORREGIDO en 1.8: NO es constante** | *(nuevo en 1.5, corregido en 1.8)* La versión 1.5 lo publicó como indicador duradero sobre **28 de 28** direcciones de una ventana de siete días. **Sobre el conjunto completo de 489 indicadores de la familia aparece en 122, el 24,9 %**, y la familia usa **22 puertos distintos** (`KJ-22`, §O-3.11.1). **Una caza que busque sólo este puerto pierde el 75,1 % de la familia.** El conjunto útil está en la fila siguiente. **Doce de las 28 originales no están en el feed que este informe usa**, y ese juicio sobre el suelo de 524 **no se mueve** | **Alta** para la medición nueva; **la de 1.5 queda acotada a su ventana** | **Mientras la familia no cambie su reparto de puertos** | **Caza en registros de flujo e inventario de servicios expuestos, NUNCA como criterio único.** Como regla de bloqueo saliente, sólo desde segmentos de usuario e IoT |
| pattern | **Conjunto de cuatro puertos de `Potassium`: `7193`, `15987`, `23789`, `27651`** *(nuevo en 1.8)* | **El sustituto correcto del indicador de 1.5.** Los cuatro suman **294 de 489 indicadores, el 60,1 %**, frente al 24,9 % del primero solo. Medido el 09-12-2026 sobre el conjunto completo del reportante (`KJ-22`) | **Alta** | **Mientras la familia no cambie su reparto** | **Caza en registros de flujo y en inventario de servicios expuestos.** Cobertura declarada del **60,1 %**: no es exhaustivo y se dice. **Sustituido en la versión 1.14 por los once puertos de `A.19`, con el 93,0 %** |
| artefacto | **`64.176.0.0/19`** | **El prefijo chileno que reincide, y el indicador duradero de esta tabla.** Región Santiago del proveedor `AS20473` según su **geofeed RFC 8805**, leído el 24-11-2026 a las 10:00 UTC: `64.176.0.0/19,CL,CL-RM,Santiago`. Ha alojado C2 de **dos familias distintas en seis días** —`Liso` el 18-11, `Potassium` el 24-11— (`KJ-13`) | **Alta** para la asignación geográfica *(la declara el operador)*; **moderada** para el patrón | **Estructural mientras el proveedor mantenga la región** | **Caza y vigilancia del prefijo.** ⚠ **NO bloquear el `/19`**: es una región comercial completa con clientes legítimos, y por eso va como `artefacto` |

> **Y la lectura de esta tabla, que es la que importa: doce direcciones de 573
> es el 2,1 %, y nueve de las doce son del mismo proveedor.** *(Recomputado el
> 10-12-2026 en `KJ-27`: **18 de 686, el 2,6 %**, una vez descontados los 161
> bordes de red de distribución que la fuente lista como mando y control. La
> cifra cruda de ese día era el 21,1 %, y la diferencia es íntegramente el
> artefacto de `KJ-20`.)* La presencia de
> infraestructura adversaria en la región **existe pero es marginal y
> concentrada**, y la única chilena duró menos de un día. **Quien esperaba
> encontrar aquí una historia regional de alojamiento no la va a encontrar: la
> historia regional de este informe está en los objetivos, no en el C2.**
>
> **Corrección de encuadre de la versión 1.4, y conviene decirla sin rodeos.**
> La frase anterior sigue siendo cierta **por volumen** y deja de serlo **por
> persistencia**: el 24-11-2026 hay dos direcciones chilenas más, de otra
> familia, en el mismo `/19`. Lo que duró menos de un día fue la dirección; **el
> prefijo lleva seis días apareciendo**. De modo que la unidad de observación
> correcta para la región no es la dirección individual —que es lo que esta
> tabla publicó en la versión 1.0— sino el prefijo de la región comercial del
> proveedor, y eso cambia la consulta que un operador chileno debe hacerse
> (`KJ-13`).
>
> **Y dos correcciones más de la versión 1.5, las dos sobre la misma tabla.**
> La primera: **«la única chilena duró menos de un día» era falso**, y lo era
> por un error de método que `CTI-2026-045` `§O-5.4` documenta — la dirección
> siguió asignada y reconfirmada por un segundo reportante hasta el 21-11, y
> lo que terminó el 18-11 fue la cobertura del sensor, no la infraestructura.
> La segunda: **una de las dos direcciones nuevas comparte dirección con el
> dominio de una empresa chilena legítima**, de modo que esta tabla —que
> existe para evitar cortes propios— tenía ella misma una fila capaz de
> producir uno si alguien bloqueaba por nombre (`KJ-16`).

### A.6 — Comunidades BGP del feed · **para política y para medición**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`65535:666`** | **BLACKHOLE (RFC 7999). La única comunidad que activa el descarte.** Todo lo demás es informativo | Alta | Estructural | **Requerida en la política de importación** (`X-2.1`) |
| artefacto | `64512:1001` · `64512:2001` | Infraestructura de C2 · fuente `botnet.cl` | Alta | Estructural | Observabilidad y trazabilidad del origen del dato |
| artefacto | **`64512:3001`** · **`64512:3003`** | **Visto hace menos de 24 h** · **visto hace más de 7 días.** Entre 24 h y 7 días, **ninguna etiqueta** | Alta | Estructural | **Adopción por fases** (`X-2.3`): la herramienta que permite empezar sin descartar todo |
| artefacto | `64512:4001`…`64512:4033` | **Identificador de familia**, 33 valores | Alta | Estructural | **Política por familia y serie temporal propia** (`G-2.1`) |

### A.7 — Capacidades declaradas por familia · **con quién lo dice**

<!-- cti:note type="warn" -->

> ⚠ **Toda esta sección es afirmación de la fuente, no observación nuestra.**
> No tenemos muestras. Se consigna porque es útil y porque la fuente distingue
> «no identificado en los binarios revisados» de «evidencia insuficiente»,
> pero **ninguna de estas capacidades está verificada por esta célula** (`G-8`).

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`KATARU`: propagación por ADB** | **La capacidad de mayor relevancia regional declarada**, porque el puente de depuración de Android abierto en un decodificador permite propagación en red local sin credenciales. Y `KATARU` tiene **el 100 % de sus últimos 100 objetivos en Brasil** | **Declarado por la fuente.** Confianza moderada | Sin caducidad | **Contexto para `E-5.7`**: justifica el inventario del parque doméstico |
| artefacto | **`Manta`: descarga y ejecución de un minero** | Única familia con minería declarada en las 33. Mezcla de monetización —DDoS y criptominería— sobre el mismo parque | Declarado. Confianza moderada | Sin caducidad | Contexto |
| artefacto | **`Eclipse`: orden `UPDATE` que descarga y ejecuta una URL suministrada** · **`EZF3`: guion horario de descarga y ejecución** | **Capacidad de ejecución arbitraria sobre el nodo**: convierten una red de bots de DDoS en una plataforma de distribución de cualquier otra cosa | Declarado. Confianza moderada | Sin caducidad | Contexto. **Eleva el riesgo del nodo comprometido más allá del DDoS** |
| artefacto | **`Aigogo`: retrollamadas sobre DTLS** · **`Titan`: túnel de control por WebSocket** · **`CXFJ`/`SZJL`: relé por canales de retrollamada TCP** | **Tres transportes de control distintos para el mismo negocio de proxy.** Es lo que hace que una firma de red por familia no generalice | Declarado. Confianza moderada | Sin caducidad | Contexto de detección |
| artefacto | **`LinkFog`: «binario del cliente aún no identificado»** | **Se consigna precisamente porque es una admisión de ignorancia de la fuente**, y porque `LinkFog` tiene 46 direcciones y comparte seis bloques con `Hotota` (`O-3.4`). **Una familia con infraestructura medible y sin muestra conocida** | **La propia fuente declara el hueco** | — | **Requisito de colección** |
| artefacto | **`Ecstasy`: «defectos de la carga nativa y limitaciones de HTTP documentados»** · **`Kyorij`: «las opciones numéricas suministradas resuelven a 10»** | **Dos anotaciones que valen como señal de calidad de la fuente**: describen **fallos del malware**, que es información que nadie inventa y que sólo se obtiene desmontando el binario | Declarado | — | **Contexto para `O-2`**: sostiene la valoración de la fuente |

### A.8 — Decisiones de higiene de este informe

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **Los 258 prefijos objetivo y los 69 ASN objetivo no se transcriben como indicadores, y los 17 ASN brasileños van marcados `NUNCA bloqueo`** | **La decisión de higiene central del informe** (`X-4`). Son víctimas. Una ingesta ingenua bloquearía a los atacados, y el síntoma tardaría días en aparecer | — | — | Ver `A.4` |
| cartera | **Los bloques `/24` de `A.2` van con tipo `artefacto` y no `ipv4`** | **Razón técnica, no de criterio:** los agregados planos esperan direcciones individuales, y un valor con máscara dentro de `ioc_ipv4.txt` **produciría una entrada que no coincide con nada**. Es la regla de `CTI-2026-032`: un indicador mal formado es peor que su ausencia porque consume confianza. Los bloques son **pivotes de caza**, no valores de bloqueo | — | — | Caza |
| cartera | **No se transcriben las 573 direcciones** | **Sería el error de diseño del informe.** Tienen **mediana de vida de 5,2 días**: una lista aquí es basura en dos semanas. **El valor está en la suscripción al feed, no en la lista** (`T-3`). Se transcriben sólo las doce latinoamericanas, por su interés regional, y marcadas como volátiles | — | — | **Suscribir el feed** (`X-2`) |
| cartera | **No se transcriben las plantillas de configuración de los cuatro fabricantes** | Se da la de MikroTik por ser el fabricante más extendido en la región, y se **remite al sitio para las demás**, por la misma regla de `CTI-2026-032`: **una política de importación de BGP mal copiada falla de forma silenciosa y peor que un indicador** (`X-2.2`) | — | — | Tomar del origen |

### A.9 — Infraestructura de `SZJL` tras la migración, y las tres direcciones de huella `atlas` · ⚠ **estas últimas NO para bloqueo** *(añadido en la versión 1.3)*

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`101.47.51.0/24`** | **69 direcciones de `SZJL` en `AS150436` Byteplus**, todas con primera observación el **21-11-2026**. Sustituye a `43.117.72.0/24` como bloque de mayor densidad del expediente (`O-3.6`) | **Alta** | **Volátil: revisar en 14 días** | **Caza prioritaria.** Pivote; **no bloquear el bloque**: va como `artefacto` por la razón de `A.8` |
| artefacto | **`101.47.50.0/24`** | 21 direcciones de `SZJL`, mismo ASN y misma fecha de alta | Alta | Volátil | Caza y vigilancia |
| asn | **`AS150436`** — Byteplus Pte. Ltd. (SG) | **92 direcciones aparecidas en un día: el segundo concentrador del ecosistema** y el interlocutor nuevo de `E-5.6`. `IRT-BYTEPLUS-SG` registrado en APNIC con dirección de abuso publicada | **Alta** | Estructural | **Notificación de abuso documentada.** **No bloquear el ASN**: proveedor legítimo con clientes legítimos |
| artefacto | **`43.117.72.0/24`** | **Corrección de `A.2`:** de 43 direcciones a **20**. El pivote sigue siendo válido pero **ya no es el principal**, y su vaciado **no indica remediación** (`O-3.6`) | Alta | Volátil | Caza; **y leer `O-3.6` antes de contarlo como éxito** |
| artefacto | **`x-proxy-agent: atlas`** + **reino `atlas`** en abanico `18000–18021`, con pasarela en **`9009`** y reino `gateway` | **Huella de servicio, y es el indicador más duradero de este añadido**: idéntica en las tres direcciones y distinta de los tres reinos conocidos (`Proxy`, `proxy`, `Restricted`). **Sin corroboración externa de ningún proveedor** | **Moderada** como agrupador; **baja** como atribución | **Estructural mientras el operador no cambie de software** | **Caza**: buscar el patrón en registros de proxy y en escaneos propios. **Pivote de descubrimiento, no valor de bloqueo** |
| artefacto | `121.91.237.218` · `121.91.238.159` · `121.91.242.135` | `AS398465` Rackdog, LLC, prefijo `121.91.224.0/19` **transferido de APNIC a ARIN en 2020** (`O-3.7.1`). La fuente las atribuye a **`Aisuru-Proxy`** —trece direcciones—, y su huella de servicio es de proxy, pero **ninguna corroboración externa las respalda**: ThreatFox, AbuseIPDB, GreyNoise y OTX no tienen nada contra ellas | **Moderada** para la clase *(familia asignada + huella coincidente)*; **baja** para la atribución del conjunto `atlas` | **Volátil: 14 días** | ⚠ **VIGILANCIA Y CAZA RETROSPECTIVA. NO BLOQUEAR TODAVÍA.** Llevan **menos de veinticuatro horas** observadas por la fuente y una sola fuente no sostiene un bloqueo. **Si persisten en la revisión de los 14 días, pasan a `ipv4` como el resto de la infraestructura de proxy de `A.2` y `A.3`** |

> **Por qué estas tres direcciones van como `artefacto` aunque sean direcciones
> individuales y bien formadas, que es la excepción a `A.8` y conviene explicarla.**
> El primer borrador de esta fila las puso como `ipv4` razonando que el tipo
> describe la forma del dato y la acción permitida describe lo que la evidencia
> autoriza. **La compuerta de higiene lo rechazó, y tenía razón por un motivo
> puramente operativo:** el tipo `ipv4` las envía a `ioc_ipv4.txt`, y **ese
> agregado plano no lleva la columna de acción permitida**. Una fila que dice «no
> bloquear» en una columna que el consumidor final no recibe **no dice nada**:
> dice «bloquear». De modo que la regla de `CTI-2026-032` se aplica también al
> revés de como se formuló — **no sólo un indicador mal formado es peor que su
> ausencia; un indicador bien formado cuya salvedad no viaja con él también lo
> es**. El tipo `artefacto` las mantiene fuera del agregado y dentro del
> expediente, que es exactamente donde la evidencia de hoy las sitúa.

### A.10 — El bloque que `CXFJ` aprovisionó en seis horas, y el estado de `SZJL` dos días después *(añadido en la versión 1.4)*

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`154.81.157.0/24`** — `AS17497`, Liasail Global HongKong Limited | **Diecisiete direcciones de `CXFJ`, de las cuales dieciséis entraron el 23-11-2026 entre las 09:53 y las 15:58 UTC**, y una el 13-11. Es el bloque de mayor densidad del expediente a 24-11-2026, y sustituye en ese papel a `101.47.51.0/24` de `A.9` (`KJ-14`). `CXFJ` es familia de **proxy**, con abanico `12337–12406` y reino de autenticación `Proxy` (`KJ-12`) | **Alta** | **Volátil: revisar en 14 días** | **Caza prioritaria y pivote.** **No bloquear el bloque**: va como `artefacto` por la razón de `A.8` |
| ipv4 | `154.81.157.34` · `154.81.157.37` · `154.81.157.38` · `154.81.157.50` · `154.81.157.72` · `154.81.157.73` · `154.81.157.74` · `154.81.157.75` | Ocho de las diecisiete direcciones del bloque, todas vistas por última vez el 24-11-2026. `154.81.157.73` es la que llevaba desde el 13-11: **la avanzadilla del bloque** | Alta | Volátil: 14 días | Bloqueo por el feed; caza en registros de proxy |
| ipv4 | `154.81.157.78` · `154.81.157.79` · `154.81.157.80` · `154.81.157.81` · `154.81.157.84` · `154.81.157.85` · `154.81.157.86` · `154.81.157.87` | Las ocho restantes, mismo bloque, mismo día de alta | Alta | Volátil: 14 días | Bloqueo por el feed; caza en registros de proxy |
| asn | **`AS17497`** — Liasail Global HongKong Limited (registro con país `SG`) | **Interlocutor nuevo de la palanca de `E-5.6`**: concentra las diecisiete direcciones anteriores y no aparecía en los cinco primeros de ninguna medición anterior | Alta | Estructural | **Notificación de abuso documentada.** **No bloquear el ASN**: proveedor con clientes legítimos |
| artefacto | **`AS150436`** — Byteplus Pte. Ltd. | **Corrección de `A.9`: de 92 direcciones a CERO en dos días.** El concentrador que el 22-11 era el segundo del ecosistema no aloja hoy ninguna dirección del feed, y `SZJL` pasa de 115 direcciones a **3** | **Alta** | — | **Retirar de la lista de interlocutores prioritarios.** Y **no** contarlo como éxito de remediación sin leer `O-3.6`: el patrón de esta familia es mudarse |

> **Lo que estas dos filas últimas enseñan juntas, y es el valor del añadido.**
> En cinco días, el mismo ecosistema ha movido su bloque de mayor densidad
> **tres veces** —`43.117.72.0/24`, luego `101.47.51.0/24`, hoy
> `154.81.157.0/24`— y cada vez con una familia y un proveedor distintos. **Un
> expediente que publique «el bloque concentrador» sin fecha de medición
> envejece en 48 horas**, y por eso las tres filas llevan la suya. El objeto
> estable no es el bloque: es **la conducta de aprovisionar un `/24` entero de
> golpe**, que es lo que hay que buscar en un escaneo propio.

### A.11 — Los tres bloques nuevos de `CXFJ`, y el intervalo de diez días que los anticipa *(añadido en la versión 1.6)*

> **Medición del 01-12-2026**, con atribución de familia obtenida dirección a
> dirección del propio feed (véase la nota de método de `X-1`). **Ninguno de
> estos valores estaba en el índice de indicadores de esta cartera antes de hoy.**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`15.204.3.0/24`** — `AS16276`, OVH SAS (registro `US`) | **Doce direcciones de `CXFJ` perfectamente consecutivas, `.48` a `.59`, las doce con alta el 13-11-2026 y las doce vivas el 01-12**: diecinueve días. **Es el bloque más limpio del expediente**: consecutividad total y alta simultánea sólo se explican por un rango alquilado de una vez | **Alta** | **Volátil: revisar en 14 días** | **Caza prioritaria y pivote.** **No bloquear el bloque**: va como `artefacto` por la razón de `A.8` |
| ipv4 | `15.204.3.48` · `15.204.3.49` · `15.204.3.50` · `15.204.3.51` · `15.204.3.52` · `15.204.3.53` | Seis de las doce. `CXFJ` es familia de **proxy** (`KJ-12`), no de DDoS: el valor está en los registros de proxy y de salida, no en los de volumen | Alta | Volátil: 14 días | Bloqueo por el feed; caza en registros de proxy |
| ipv4 | `15.204.3.54` · `15.204.3.55` · `15.204.3.56` · `15.204.3.57` · `15.204.3.58` · `15.204.3.59` | Las otras seis, mismo bloque, misma alta | Alta | Volátil: 14 días | Bloqueo por el feed; caza en registros de proxy |
| artefacto | **`152.233.68.0/24`** — `AS60068`, Datacamp Limited (registro `SG`) | **Seis direcciones de `CXFJ` consecutivas, `.132` a `.137`, las seis con alta el 13-11-2026** y vivas. Mismo patrón de rango alquilado, y **el mismo día que el bloque de OVH**: dos proveedores distintos aprovisionados en la misma jornada | **Alta** | **Volátil: revisar en 14 días** | **Caza y pivote.** **No bloquear el bloque** (`A.8`) |
| artefacto | `152.233.68.132` · `152.233.68.133` · `152.233.68.134` · `152.233.68.135` · `152.233.68.136` · `152.233.68.137` | Las seis del bloque. ⚠ **El rango está registrado como `CDN77-SGP`, punto de presencia de una red de distribución de contenido: la v1.7 les retira el bloqueo** (`KJ-18`) | Alta como observación; **moderada** como infraestructura del adversario | Volátil: 14 días | ⚠ **SÓLO caza y vigilancia en registros de proxy. NO bloquear** |
| artefacto | **`178.107.58.0/24`** — `AS204044`, Packet Star Networks Limited (registro `GB`) | **El bloque que prueba el patrón.** `178.107.58.162` entró el **21-11-2026** sola; **las cinco consecutivas `.58` a `.62` entraron el 01-12-2026**, diez días después. **Es la segunda vez que se mide ese intervalo**: `154.81.157.73` entró el 13-11 y las dieciséis de su bloque el 23-11 (`A.10`) | **Alta** como observación; **moderada** como patrón predictivo | **Volátil: revisar en 7 días** — es el bloque en crecimiento activo | **Caza prioritaria.** **No bloquear el bloque** (`A.8`) |
| ipv4 | `178.107.58.58` · `178.107.58.59` · `178.107.58.60` · `178.107.58.61` · `178.107.58.62` | Las cinco consecutivas de hoy | Alta | Volátil: 14 días | Bloqueo por el feed; caza en registros de proxy |
| ipv4 | `178.107.58.162` | **La avanzadilla**, desde el 21-11-2026. Es el indicador con más valor de esta tabla **no por lo que es, sino por lo que anticipó** | Alta | Volátil: 14 días | Bloqueo por el feed; **y pivote: buscar el resto de su `/24`** |
| asn | **`AS204044`** — Packet Star Networks Limited (registro `GB`) | Interlocutor nuevo de la palanca de `E-5.6`: **once direcciones de `CXFJ`** al 01-12-2026 | Alta | Estructural | **Notificación de abuso documentada.** **No bloquear el ASN**: proveedor con clientes legítimos |
| asn | **`AS60068`** — Datacamp Limited · **`AS16276`** — OVH SAS | Seis y doce direcciones respectivamente. **`AS60068` aloja además el punto de presencia `CDN77-SGP` de `KJ-18`.** **OVH es un proveedor de gran volumen con clientes legítimos masivos**: la notificación de abuso es el único instrumento aceptable aquí | Alta | Estructural | **Notificación de abuso.** **NO bloquear ninguno de los dos ASN bajo ninguna circunstancia** |

> **El análisis de estos tres bloques no está aquí.** Los dos patrones de
> aprovisionamiento que los distinguen —rango alquilado frente a direcciones
> sueltas— están en **§O-3.8**, y el estado medido de los disparadores `I-1`,
> `I-8` e `I-9` en **§O-3.9**. Este anexo contiene sólo indicadores, porque
> **todo lo que va detrás del marcador `cti:ioc` y antes del anexo siguiente lo
> lee el extractor del índice como una fila de indicador**: una tabla de prosa
> aquí produce entradas con el tipo mal puesto, que es precisamente lo que la
> nota de higiene de `A.8` prohíbe.


### A.12 — La medición del 06-12-2026: `Aisuru` reconstituida, el borde de CDN y el anycast · ⚠ **la mayor parte de esta tabla NO es para bloqueo** *(añadido en la versión 1.7)*

> **Medición del 06-12-2026.** Atribución de familia obtenida cruzando el feed, que no la
> trae, con un segundo reportante dirección a dirección. **Léase antes §O-3.10: de las 212
> direcciones que el parte del día propuso, 163 no son ingeribles como dirección
> individual.** Y el análisis de por qué las veinte de `Aisuru` van a vigilancia y no a
> bloqueo está en `KJ-19`: un solo reportante.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`152.233.84.0/24`** — `AS212238`, registrado **`CDNEXT-SAO`** (`BR`) | **101 direcciones consecutivas sin un hueco, `.1` a `.101`**, etiquetadas `AppSalt`/`honeygain`, puertos 5000 y 5001. Pasarelas de proxy de un SDK comercial cuya matriz es pública (`KJ-20`) | **Alta** para el registro; **moderada** como infraestructura adversaria | Estructural | ⚠ **NUNCA bloqueo.** Punto de presencia de CDN: corta a terceros. **Sólo inventario y caza en registros de proxy** |
| artefacto | **`95.177.96.0/24`** — `AS212238`, registrado **`CDNEXT-SAO`** (`BR`) | **59 direcciones consecutivas, `.193` a `.251`**, misma etiqueta y mismo punto de presencia | **Alta** / moderada | Estructural | ⚠ **NUNCA bloqueo.** Igual que la anterior |
| artefacto | **`15.197.128.0/17`** y **`3.33.128.0/17`** — `AS16509` | Los dos rangos están declarados por el propio proveedor con el servicio **`GLOBALACCELERATOR`**: son **direcciones anycast que hacen de fachada de clientes arbitrarios**. El feed entregó `15.197.193.114` y `3.33.193.183` con un milisegundo de diferencia | **Alta** | Estructural | ⚠ **NUNCA bloqueo bajo ninguna circunstancia.** Anycast compartido. **Sólo inventario** |
| asn | **`AS212238`** — Datacamp Limited | Aloja el punto de presencia `CDNEXT-SAO` de las dos filas primeras. **Distinto de `AS60068`, que aloja `CDN77-SGP`** | Alta | Estructural | **Notificación de abuso documentada. NO bloquear el ASN** |
| artefacto | `134.122.45.127` · `134.209.232.162` · `139.59.215.142` · `139.59.56.194` · `139.59.93.70` | Cinco de las veinte de `Aisuru` del 05-12-2026, todas en `AS14061`. **Un solo reportante** | **Moderada** — una sola fuente | **Volátil: revisar en 7 días** | ⚠ **SÓLO vigilancia y caza. NO bloqueo** (`KJ-19`, misma razón que `A.9`) |
| artefacto | `142.93.133.15` · `147.182.155.36` · `157.245.108.196` · `157.245.51.123` · `159.89.197.210` | Cinco más, mismo lote y mismo sistema autónomo | Moderada | Volátil: 7 días | ⚠ **SÓLO vigilancia. NO bloqueo** |
| artefacto | `159.89.199.72` · `164.92.136.249` · `165.22.227.139` · `178.128.228.34` · `178.62.115.166` | Cinco más | Moderada | Volátil: 7 días | ⚠ **SÓLO vigilancia. NO bloqueo** |
| artefacto | `178.62.45.65` · `201.79.117.62` · `201.79.14.2` · `64.227.168.82` | Cuatro más. **`201.79.0.0/16` es espacio de `AS14061` pese a su apariencia latinoamericana**: comprobado en el registro, no es una dirección regional | Moderada | Volátil: 7 días | ⚠ **SÓLO vigilancia. NO bloqueo** |
| artefacto | **`206.189.106.9`** | La vigésima de `Aisuru`, y **la que vale**: cae dentro de **`206.189.96.0/20`**, el `/20` que el reportante puso por escrito como ejemplo de coubicación en marzo de 2026, antes de la operación policial (`KJ-19`) | Moderada como indicador; **alta** como prueba del patrón | Volátil: 7 días | ⚠ **SÓLO vigilancia.** **Y pivote: barrer el resto de `206.189.96.0/20`** |
| artefacto | **`206.189.96.0/20`** — `AS14061` | **El pivote de caza de esta tabla.** Nombrado por el reportante en marzo de 2026 y con presencia de la familia otra vez en diciembre | **Moderada** | Estructural | **Caza y pivote. NO bloquear el bloque** (`A.8`) |
| artefacto | `64.176.5.49` | **Mando y control geolocalizado en Chile**, en `64.176.4.0/23` de Vultr. Primera observación el 03-12-2026. ⚠ **CORREGIDO Y CERRADO en la versión 1.9, al vencer su propio plazo de revisión:** la consulta por familia del 10-12-2026 **sí la atribuye, a `Potassium`**, de modo que la condición «mientras no haya familia» queda cumplida; **la condición «segunda fuente» NO**, porque la atribución sale del mismo feed consultado de otra manera y eso no es corroboración independiente (`N6`). Y la medición material: **sin reconfirmar desde el 09-12-2026 a las 09:54 UTC**, apagada en la misma hora que su gemela mexicana `64.177.86.149` y **sustituida ese mismo día por cinco direcciones en la región brasileña del mismo proveedor** (`KJ-28`, §O-3.12.2) | **Moderada** — familia atribuida por una sola fuente | **Ventana histórica cerrada: del 03-12 23:28 al 09-12 09:54 UTC, seis días** | **Caza retrospectiva acotada a esa ventana.** Sigue sin bloqueo: la segunda fuente no ha aparecido y la dirección está muda |
| asn | **`AS14061`** — DigitalOcean, LLC | **Veinte direcciones de `Aisuru` en un día**, y 42 de la misma familia nueve meses antes según el reportante. Proveedor con clientes legítimos masivos | Alta | Estructural | **Notificación de abuso documentada. NO bloquear el ASN bajo ninguna circunstancia** |

> **Las siete direcciones que esta versión RETIRA del bloqueo** están en `A.11` y en
> `KJ-18`: las seis de `152.233.68.132` a `.137` y `79.127.208.195`. No se borran del
> expediente —siguen siendo observación válida— pero su acción permitida pasa a caza y
> vigilancia, y salen del agregado plano.

### A.13 — La medición del 09-12-2026: el tercer borde de CDN, el retorno de `SZJL` y los 35 sin familia · ⚠ **las veinte primeras filas NO son para bloqueo** *(añadido en la versión 1.8)*

> **Medición del 09-12-2026.** Atribución obtenida enumerando las doce familias del expediente,
> porque el recurso de mando y control no trae el campo. **Léase antes §O-3.11.3: de los 158
> candidatos del parte, 20 son borde de red de distribución sin ninguna familia que los reclame, y
> 62 son una flota de proxy de una sola familia en nube alquilada.**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`84.20.18.0/24`** — `AS212238`, registrado **`CDNEXT-DAL`** | **Tercer punto de presencia de red de distribución del expediente**, tras `CDNEXT-SAO` y `CDN77-SGP`/`CDN77-SAO`. Tres direcciones del parte, `.242` a `.244`, consecutivas. **Ninguna de las doce familias de la fuente la reclama** (`KJ-25`) | **Alta** para el registro; **ninguna** como infraestructura adversaria | Estructural | ⚠ **NUNCA bloqueo.** Borde de CDN: corta a terceros. **Sólo inventario** |
| artefacto | **`89.222.99.0/24`** — `AS212238`, registrado **`CDNEXT-DAL`** | **Diecisiete direcciones del parte, con una racha de doce consecutivas.** Mismo punto de presencia que la anterior. **Sin familia atribuida, y sin expediente en el escáner independiente en tres de tres muestreadas** (`KJ-25`) | **Alta** / ninguna | Estructural | ⚠ **NUNCA bloqueo.** Igual que la anterior |
| asn | **`AS212238`** — Datacamp Limited | **Aloja ya tres puntos de presencia distintos** que este expediente ha tenido que retirar del bloqueo: `CDNEXT-SAO` en `KJ-20` y los dos `CDNEXT-DAL` de arriba | Alta | Estructural | **Notificación de abuso documentada. NO bloquear el ASN bajo ninguna circunstancia** |
| artefacto | **`101.47.51.0/24`** y **`101.47.50.0/24`** — `AS150436`, registrado `BYTEPLUS-SG` | **45 y 16 direcciones de `SZJL`**, el retorno al proveedor que la familia abandonó el 24-11-2026 con cero direcciones (`KJ-24`). **7 de 7 muestreadas etiquetadas como proxy** en un escáner independiente, con 19 a 24 puertos por debajo de 300 abiertos | **Alta** para el recuento y la huella; **moderada** para la familia, que la declara **una sola fuente** | **Volátil: revisar en 7 días** | ⚠ **SÓLO vigilancia y caza en registros de proxy. NO bloqueo** mientras la familia la declare una sola fuente (misma razón que `A.9`) |
| asn | **`AS150436`** — Byteplus Pte. Ltd. | **Cero antes del 21-11, 92 ese día, cero el 24-11 y 62 el 09-12.** Nube comercial con clientes legítimos masivos. **El proveedor abandonado no era un proveedor perdido** (`KJ-24`) | Alta | Estructural | **Notificación de abuso documentada. NO bloquear el ASN bajo ninguna circunstancia** |
| pattern | **Dispersión de direcciones por `/24` como criba de borde de CDN** | **Discriminante nuevo que no necesita consultar el registro** (`KJ-26`): un punto de presencia **concentra** —20 direcciones en 2 `/24`, racha de 12— y una flota de instancias alquiladas **dispersa** —43 direcciones en 43 `/24` distintos—. **Los dos discriminantes coinciden en los cuatro bloques del día.** Es criba; el objeto de rango decide | **Alta** para la medición; **moderada** para la generalización | Estructural | **Criba previa obligatoria sobre toda lista de candidatos, antes de asignar acción permitida** |
| artefacto | **35 de los 158 candidatos del día, sin familia en ninguna de las doce** | **20 en `AS212238`, 5 en `AS14061`, 4 en `AS20473` y seis sueltas.** La fuente las lista como mando y control y no sabe decir de quién. **`sexybot-linked` devuelve 404 y dos familias devuelven cero**, de modo que el 77,8 % de atribución es un **suelo** (`G-15`) | **Baja** como infraestructura adversaria | Volátil: 7 días | ⚠ **SÓLO vigilancia. NO bloqueo sin familia y sin segunda fuente** |
| artefacto | **47 direcciones de `potassium` repartidas en cuatro sistemas autónomos**, una por `/24` | **La firma contraria a la del borde de CDN**: `AS14061` 37, `AS20473` 7, `AS63949` 2, `AS403005` 1, **todas en `/24` distintos**. Instancias alquiladas, no borde compartido. **Ninguna de las siete muestreadas escucha en `7193`** (`KJ-22`) | **Moderada** — una sola fuente declara la familia | **Volátil: revisar en 7 días** | ⚠ **SÓLO vigilancia y caza. NO bloqueo** mientras sea fuente única |

> **Lo que esta versión NO publica como bloqueable, y es casi todo.** De los **158** candidatos del
> parte: **20** son borde de red de distribución, **62** son fuente única con familia de proxy,
> **47** son fuente única con familia, **35** no tienen familia. **Ninguno entra en
> `ioc_ipv4.txt`.** El criterio es el de `A.9` desde la versión 1.3 —una sola fuente no sostiene un
> bloqueo— y el de `KJ-18` desde la 1.7 —un borde de CDN no se bloquea nunca—, aplicados juntos.

### A.14 — La medición del 10-12-2026: tres prefijos de región comercial, seis direcciones regionales nuevas y el cuarto borde de CDN · ⚠ **las tres primeras filas NO son para bloqueo** *(añadido en la versión 1.9)*

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`216.238.96.0/19`** | **Región comercial de São Paulo del proveedor `AS20473`**, declarada por su geofeed RFC 8805 como `BR,BR-SP,Osasco`. Aloja **cinco direcciones de `Potassium` dadas de alta el 09-12-2026 entre las 02:49 y las 04:48 UTC**, el mismo día en que se apagó el par de Chile y México (`KJ-28`) | **Alta** para la asignación *(la declara el operador)*; **moderada** para el patrón | **Estructural mientras el proveedor mantenga la región** | ⚠ **Caza y vigilancia del prefijo. NO bloquear:** es una región comercial completa con clientes legítimos, y por eso va como `artefacto` |
| artefacto | **`64.177.80.0/20`** | **Región comercial mexicana del mismo proveedor.** Alojó `64.177.86.149` del 03-12 al 09-12-2026. **El geofeed se contradice en esta fila**: declara subdivisión `MX-CMX` y ciudad «Santiago de Queretaro», que no está en Ciudad de México — **el país es utilizable y la subdivisión no** (§O-3.12.2) | **Alta** para el país; **baja** para la subdivisión | Estructural | ⚠ **Caza y vigilancia. NO bloquear**, por la misma razón que el `/19` chileno |
| artefacto | **`84.20.27.0/24`** | **Cuarto punto de presencia de red de distribución del expediente**, registrado `CDNEXT-MIA`, «CDNEXT Miami», `AS212238`, tras `CDNEXT-SAO`, `CDNEXT-DAL` y `CDN77-SGP`/`CDN77-SAO`. Su única dirección en el feed, `84.20.27.70`, es **el único candidato del día que ninguna de las 32 familias reclama** (`KJ-29`) | **Alta** para el registro | Estructural | ⚠ **NUNCA BLOQUEO.** Bloquearlo corta un borde de CDN que sirve a terceros |
| ipv4 | `216.238.103.203` · `216.238.112.5` · `216.238.117.233` · `216.238.122.192` · `216.238.123.133` | **Cinco direcciones de `Potassium` en la región brasileña de `AS20473`**, alta el 09-12-2026, vivas y reconfirmadas el 11-12 a las 01:19–01:45 UTC. Son el **relevo** del par chileno-mexicano (`KJ-28`). Objeto de rango sin marca de red de distribución | **Alta** para la observación y la familia *(consulta por familia del mismo feed)*; **moderada** como atribución, por ser **una sola fuente** (`N6`) | **Volátil: 14 días** | **Bloqueo por el feed y caza en registros de flujo** |
| artefacto | **`64.177.86.149`** | **La gemela mexicana de la dirección chilena, y hasta hoy no estaba en el índice.** `Potassium` en Querétaro, alta el **03-12-2026 a las 23:27 UTC —un minuto antes que la chilena—** y **sin reconfirmar desde el 09-12 a las 10:53**. ⚠ **Va como `artefacto` y no como `ipv4` por la misma razón que su gemela chilena, y la simetría es deliberada:** es una dirección de nube **muda y por tanto reciclable**, y `KJ-16` ya documentó en este mismo proveedor el caso de una dirección reciclada a la que apuntaba el dominio de una empresa legítima. Bloquear una dirección de nube que el adversario ha soltado es arriesgarse a cortar al inquilino siguiente | **Moderada** para la familia — una sola fuente | **Ventana histórica cerrada: del 03-12 23:27 al 09-12 10:53 UTC** | ⚠ **Caza retrospectiva acotada a esa ventana. NO bloqueo:** la dirección está muda y el riesgo de reciclaje supera al valor del bloqueo |
| artefacto | `66.234.149.86` | `AS9009` M247, geolocalizada en Brasil, alta el 01-12-2026 y viva. **Resuelto en la versión 1.12: es de `geonode`, proxy comercial.** *Texto anterior:* ninguna de las 32 familias la reclama, y su objeto de rango no lleva marca de red de distribución: es una de las **22 direcciones del residuo de `G-15` que siguen sin explicación** | **Baja-moderada** — una sola fuente y sin familia | Volátil: revisar en 14 días | ⚠ **NUNCA bloqueo.** Servicio comercial (`A.15`) |
| ipv4 | `172.233.60.59` · `172.233.60.66` · `172.233.60.67` · `172.233.60.96` · `172.235.166.206` | **Las cinco direcciones de `Potassium` cuyo ASN se anuncia «Akamai Connected Cloud» y cuyo objeto de rango dice `LINODE`** (`KJ-30`). **Se publican con bloqueo precisamente para dejar escrito que el nombre del ASN no es motivo para excluirlas**: es el caso espejo de las siete que `KJ-18` retiró | **Alta** para el nombre del rango y la familia | **Volátil: 14 días** | **Bloqueo por el feed y caza.** ⚠ Si una ingesta excluye por nombre de ASN que contenga «Akamai», **pierde estas cinco** |
| ipv4 | `101.47.50.128` · `101.47.50.137` · `101.47.50.182` · `101.47.51.72` · `101.47.51.79` · `101.47.51.81` · `101.47.51.143` · `101.47.51.158` · `101.47.51.160` · `101.47.51.165` · `101.47.51.176` · `101.47.51.181` · `101.47.51.182` · `101.47.51.198` · `101.47.51.212` · `101.47.51.215` · `101.47.51.223` | **La continuación de la flota de `szjl` que `KJ-24` vio volver a `AS150436`.** Las diecisiete están atribuidas a la familia; el objeto de rango, `BYTEPLUS-SG`, **no lleva marca de CDN ni la desmiente**, y el bloqueo se apoya en la atribución y en la huella de clase de `KJ-12`, no en el registro (`KJ-30`). **Van una a una y no como los dos `/24` que las contienen**, porque el agregado plano espera direcciones individuales (`R5`) | **Alta** para la atribución; el registro es **mudo** y se dice | Volátil: 14 días | **Bloqueo por el feed y caza en registros de flujo** |

> **Las tres primeras filas de esta tabla existen para que nadie las bloquee**, y las dos últimas para lo contrario: que nadie las excluya por el nombre de su proveedor. **Es la misma tabla enseñando el error en los dos sentidos**, que es exactamente lo que `KJ-30` concluye.
>
> **Y una asimetría que esta tabla NO tiene, por decisión expresa:** la gemela mexicana va con el mismo tipo `artefacto` y la misma prohibición de bloqueo que la chilena. Son la misma familia, el mismo proveedor, el mismo día de alta y el mismo día de silencio; **publicar una como bloqueable y la otra no habría sido una incoherencia dentro de la misma tabla**, y en un proveedor donde `KJ-16` ya documentó un reciclaje con un dominio legítimo encima. Las cinco brasileñas sí van con bloqueo porque **siguen vivas y reconfirmadas**: lo que separa a unas de otras no es el país, es si la dirección responde.

### A.15 — Las cuatro familias nuevas del censo del 14-12-2026, tres de ellas marcas comerciales · ⚠ **NINGUNA de estas filas es para bloqueo** *(añadido en la versión 1.10)*

> **Medición del 14-12-2026.** El censo de comunidades de la fuente pasó de **33 a 37**. Las cuatro
> altas son `Protokol`, `Geonode`, `Bright` y `Honeygain`, y **las tres últimas son nombres de
> servicios comerciales de proxy residencial**, no familias de malware. Este expediente las
> consigna **para que no se bloqueen**, que es exactamente lo contrario de lo que su presencia en
> un feed de mando y control sugiere. Es la tercera vez que ocurre con el mismo sistema autónomo.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **`84.20.27.71`** — `AS212238`, Datacamp Limited | **Candidato del parte del 14-12-2026 que pertenece a la familia `honeygain`**, nombre de un servicio comercial legal de compartición de ancho de banda. Una de las 161 direcciones que la fuente le atribuye, **todas en el mismo sistema autónomo que `KJ-25` ya retiró del bloqueo** | **Alta** para la atribución de familia; **ninguna** como infraestructura adversaria | Estructural | ⚠ **NUNCA bloqueo.** Servicio comercial: corta a terceros y a usuarios propios que lo tengan instalado. **Sólo inventario y política de puesto** |
| artefacto | **`144.202.53.98`** — `AS20473`, The Constant Company | **Candidato del mismo parte, familia `bright`**, nombre del mayor proveedor comercial de proxies residenciales. Diez de sus 18 direcciones están en este proveedor, seis en otro y dos en un tercero | **Alta** / ninguna | Estructural | ⚠ **NUNCA bloqueo.** Igual que la anterior |
| artefacto | **`45.76.189.76`** — `AS20473`, The Constant Company | **Tercer candidato del mismo parte en la familia `bright`** | **Alta** / ninguna | Estructural | ⚠ **NUNCA bloqueo.** Igual que la anterior |
| asn | **`AS212238`** — Datacamp Limited | **Tercera retirada del bloqueo para el mismo sistema autónomo**, y la primera por una familia con nombre comercial: aloja el 100 % de las 161 direcciones de `honeygain`, además de los tres puntos de presencia de red de distribución de `KJ-20` y `KJ-25` | Alta | Estructural | **NO bloquear el ASN bajo ninguna circunstancia.** Notificación de abuso documentada |
| pattern | Familia del censo cuyo nombre coincide con una **marca comercial de proxy residencial** | **Control de triaje, aplicable a cualquier jornada.** Antes de ingerir un candidato del parte hay que resolver su familia y comprobar si el nombre es el de un producto de mercado; la fuente ya rastrea cuatro así | Alta | Permanente | **Comprobación obligatoria previa a la ingesta.** `I-12` |

### A.16 — La medición del 16-12-2026: la dirección con dos familias y el bloque reconstituido de `Potassium` *(añadido en la versión 1.11)*

> **Las tres primeras filas son de mando y control atribuido por la fuente y SÍ entran en los
> agregados planos.** La cuarta es un bloque con máscara y va como `artefacto` por la regla de
> `CTI-2026-032`. La quinta es un control de triaje, no un valor.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| ipv4 | **`101.47.50.177`** | **La primera dirección del expediente con DOS comunidades de familia**, en `AS150436` Byteplus, Singapur. `szjl` del 21-11-2026 10:05 UTC al 16-12 03:34; `hotota` desde el 16-12 05:25 y viva. Cumple `I-1` y cierra `G-1` (`KJ-32`) | **Alta** — la declara la fuente en dos consultas independientes | **Volátil: revisar en 7 días** | **Bloqueo por el feed**, con la salvedad de que **la familia que la tiene hoy no es la que la tenía ayer**: una regla que la atribuya a `szjl` etiquetará mal el registro |
| ipv4 | **`101.47.137.43`** · **`101.47.139.251`** | Las otras dos direcciones que `hotota` tiene hoy en `AS150436` Byteplus, Singapur, **las dos con primera observación del 16-12-2026**. Es la entrada de la familia en el ASN que `szjl` ocupa desde noviembre | Alta | Volátil: 7 días | Bloqueo por el feed |
| artefacto | **`196.251.102.0/24`** · **`196.251.121.0/24`** · **`46.151.182.0/24`** — `AS403005` | **Los tres bloques donde `Potassium` concentra 61 de sus 95 direcciones**, en un ASN que este expediente midió cayendo de 11 a 5 el 06-12. Objetos de rango: `Secure-Internet-v4`, `Internetsecurity-UIP`, `Ghosty-24` — **ninguno indica punto de presencia de CDN** (`KJ-33`) | **Alta** para el recuento y el registro | **Volátil: revisar en 7 días** | **Pivote de caza.** Van con máscara y por eso como `artefacto`: un valor con máscara en `ioc_ipv4.txt` no coincide con nada |
| asn | **`AS403005`** — Blatant Technologies, LLC | **68 de las 95 direcciones de `Potassium`.** No es un ASN de retirada: es el mismo donde el expediente la vio reducirse diez días antes | Alta | Volátil | **Notificación de abuso documentada.** **No bloquear el ASN en bloque** sin comprobar qué más aloja |
| pattern | **Contigüidad dentro del bloque**, no recuento por bloque | **Control de triaje reutilizable.** Para decidir si un bloque concentrado es borde de proveedor o flota alquilada, medir **la racha de direcciones consecutivas sobre el tamaño del mayor bloque**: borde de CDN **100 %**, familias **7–40 %** (`KJ-34`, `O-3.13.3`). **Indicio ordenable, no veredicto**: el veredicto sigue siendo el objeto de rango | **Moderada** — cinco poblaciones de un solo día | Permanente mientras se declare la salvedad | **Previo al bloqueo de un bloque completo** |

### A.17 — La medición del 29-12-2026: once direcciones para bloqueo temporal y diez que no *(añadido en la versión 1.12)*

> Sólo las filas `ipv4` entran en los agregados planos. Todo procede de una única fuente.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| ipv4 | `102.220.160.173` · `102.220.161.63` · `196.251.102.89` · `46.151.182.70` | **Controladores de `friendlyguy`**, observados desde el 19 o el 20-12-2026 y vivos el 29. Los dos primeros, en `AS197769`; los otros dos, en `AS403005` (`KJ-36`) | Moderada-alta: la fuente los confirma por firma, y es fuente única | Volátil: 7 días | Bloqueo y caza en registros de flujo |
| ipv4 | `101.47.50.165` · `101.47.51.196` | Altas de `szjl` del 29-12-2026 en `AS150436`, junto al resto de su flota | Moderada | Volátil: 7 días | Bloqueo y caza en registros de flujo |
| ipv4 | `128.14.121.75` · `43.117.69.128` · `43.153.227.139` · `43.172.213.229` | Altas de `hotota` del 29-12-2026, reconfirmadas durante horas, en `AS21859`, `AS45102` y `AS132203` | Moderada | Volátil: 7 días. Son nubes públicas y la dirección cambia de cliente | Bloqueo y caza. No extender al bloque ni al ASN |
| ipv4 | `191.217.233.195` | `protokol`, en `AS218877`, visible desde el 14-12-2026 | Moderada | Volátil: 14 días | Bloqueo y caza en registros de flujo |
| artefacto | `43.163.116.56` · `43.102.207.141` · `43.116.45.36` · `117.55.199.29` · `62.60.226.97` | Tres de `hotota`, una de `titan` y una de `friendlyguy`, vistas una sola vez o durante segundos | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** hasta que se reconfirmen |
| artefacto | `91.193.18.104` | Servidor de entrega de malware según la comunidad `dropper`; la fuente sólo registra la hora del envío | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** |
| artefacto | `78.138.96.173` · `95.143.32.193` · `95.143.34.3` · `66.234.149.86` | **`geonode`, servicio comercial de proxy residencial** | Alta para la familia; ninguna como infraestructura adversaria | Estructural | ⚠ **NUNCA bloqueo** (`A.15`) |

### A.18 — La medición del 31-12-2026: `KATARU`, diez direcciones para bloqueo temporal y el resto sólo para caza *(añadido en la versión 1.13)*

> Sólo las filas `ipv4` y `sha256` entran en los agregados planos. Las direcciones salen de una única fuente; los hashes, de Nozomi Networks.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| ipv4 | `72.56.52.9` · `82.27.100.199` · `151.244.111.16` · `31.57.225.121` | **Controladores de `kataru`**, reconfirmados el 31-12-2026, en `AS39900`, `AS396356` y `AS212238` (`KJ-37`) | Moderada: fuente única | Volátil: 7 días | Bloqueo y caza en registros de flujo. No extender al bloque ni al ASN |
| ipv4 | `101.47.50.130` · `101.47.50.176` | Altas de `szjl` del 31-12-2026 en `AS150436`, reconfirmadas durante horas | Moderada | Volátil: 7 días | Bloqueo y caza en registros de flujo |
| ipv4 | `101.47.171.134` · `43.117.145.246` · `43.172.78.207` · `45.78.208.187` | Altas de `hotota` del 31-12-2026, reconfirmadas durante horas, en `AS150436`, `AS45102` y `AS132203` | Moderada | Volátil: 7 días. Son nubes públicas y la dirección cambia de cliente | Bloqueo y caza. No extender al bloque ni al ASN |
| sha256 | `13382c16e2401b07451577b46e634b8031ec254d98b876e59692b5fa22abc1d4` | `vlxx.arm`, la muestra ARM de `KATARU` que Nozomi analizó | Alta: análisis de proveedor | Permanente | Bloqueo y búsqueda retrospectiva |
| sha256 | `6fbae3505ae0d638b820165c572d548ce92dda71e82dc47e8efe13f30617f35f` · `9d87e6615c810907443ebd5e915f3b35099c3b5c6b6c684637138a7f8ec9cebc` | Otras dos muestras ARM de `KATARU` | Alta: análisis de proveedor | Permanente | Bloqueo y búsqueda retrospectiva |
| sha256 | `9d7cd4948a1fcbaeadc425752fce9a933bd6fc41eeede030dffd7b99b3bc51d5` | Muestra de `KATARU` para amd64; Nozomi no la describe | Moderada | Permanente | Bloqueo y búsqueda retrospectiva |
| sha256 | `cc76bc218627279ecb4d0ce74ad2651e9db9e3e843e35d6569576e056e3a9218` | Cargador que probablemente entregó la muestra, según Nozomi | Moderada | Permanente | Bloqueo y búsqueda retrospectiva |
| artefacto | `160.191.242.92` | Fuerza bruta de Telnet y mando y control de `KATARU` en agosto de 2026 | Alta entonces; hoy desconocida | Caducada para bloqueo | ⚠ **SÓLO búsqueda retrospectiva** desde agosto de 2026 |
| artefacto | **TCP 6767 saliente desde enrutadores, cámaras y decodificadores** | Puerto de mando y control de `KATARU` según Nozomi | Moderada: una sola muestra | Revisar en 90 días | **Caza.** No bloquear el puerto sin mirar antes su uso legítimo |
| artefacto | `vlxx.arm` · `/tmp/.cg_escape.sh` · servicio `network-dispatch` | Binario, guion de escape de contenedor y servicio de permanencia de `KATARU` | Alta para la muestra | Revisar en 90 días | Caza en equipos Linux y embebidos |
| artefacto | `38.134.148.245` · `109.237.98.3` · `202.155.10.159` | Controladores de `kataru` sin confirmar desde el 29-12, o vistos una vez o media hora | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** |
| artefacto | `101.47.51.207` · `43.116.96.244` | Una de `szjl` y una de `hotota`, vistas segundos o minutos | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** |
| artefacto | `101.127.45.248` · `101.18.104.84` · `106.250.50.171` · `110.247.73.92` · `112.28.19.44` · `114.220.6.81` · `114.245.182.9` · `114.32.14.230` · `115.132.72.69` · `115.192.63.71` · `117.54.50.79` · `119.64.27.84` · `119.76.182.85` · `121.121.19.85` · `121.122.83.8` | `dropper`: probables equipos de abonados que sirven malware (`KJ-38`) | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** |
| artefacto | `121.50.199.27` · `123.50.142.50` · `124.122.8.25` · `124.197.99.38` · `124.246.68.43` · `124.246.99.23` · `125.33.80.202` · `125.47.82.126` · `135.126.225.115` · `14.21.128.170` · `193.243.147.115` · `39.69.26.6` · `60.26.248.87` · `78.68.5.35` | Las demás de `dropper`, con la misma lectura | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** |

### A.19 — La medición del 01-01-2027: `Potassium`, siete direcciones para bloqueo temporal y el resto para caza *(añadido en la versión 1.14)*

> Sólo las filas `ipv4` y `sha256` entran en los agregados planos. Las direcciones de `Potassium` están en `botnet.cl` y en ThreatFox; las demás, sólo en `botnet.cl`. Los hashes y dominios, de los proveedores citados en cada fila.

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| ipv4 | `132.243.212.45` · `31.77.138.73` · `64.89.160.223` · `64.89.162.177` | **Controladores de `Potassium`** confirmados el 02-01-2027 UTC, en `AS218731` y `AS403005` (`KJ-39`) | Moderada-alta: dos sensores | Volátil: 7 días | Bloqueo y caza en registros de flujo. No extender al bloque ni al ASN |
| ipv4 | `101.47.171.38` · `101.47.51.169` · `43.116.96.182` | Altas de `hotota` del 01-01-2027, reconfirmadas durante horas, en `AS150436` y `AS45102` | Moderada | Volátil: 7 días. Son nubes públicas y la dirección cambia de cliente | Bloqueo y caza. No extender al bloque ni al ASN |
| artefacto | `185.104.63.87` · `46.8.236.152` · `46.8.236.175` · `46.8.236.229` · `46.8.236.24` | Controladores de `Potassium` sin confirmar desde el 30 o el 31-12-2026 | Moderada-alta entonces; hoy desconocida | Volátil: 7 días | ⚠ **SÓLO búsqueda retrospectiva**, del 18 al 31-12-2026 |
| artefacto | `43.102.154.113` · `43.102.154.140` · `43.117.145.202` · `119.98.183.40` | Una de `szjl`, dos de `hotota` y una de `aisuru-ddos`, vistas poco tiempo o en red de abonados | Baja | Volátil: 7 días | ⚠ **SÓLO caza. NO bloqueo** |
| pattern | **Once puertos TCP de `Potassium`: `7193`, `15987`, `23789`, `27651`, `32876`, `38429`, `42061`, `46852`, `49376`, `54123`, `61543`** | Grupo en uso desde el 01-05-2026 según Nokia Deepfield. Cubre **455 de los 489 indicadores** de `O-3.11.1`, el 93,0 % | Alta para el conjunto de 2026 | Mientras la familia no cambie de grupo | **Caza de conexiones salientes** desde IoT y servidores web. Un puerto suelto no prueba nada |
| artefacto | **`132.198.176.65` · `87.243.45.156` · `34.245.45.153`** | **Señuelos de DNS de `Potassium`: direcciones de terceros ajenos** (`KJ-40`) | Alta | Permanente | ⚠ **NUNCA bloqueo** |
| artefacto | `45.156.87.243` · `45.153.34.245` · `176.65.132.198` · `134.199.154.64` · `117.55.202.115` | Servidores de control de `Potassium` en mayo (Nokia Deepfield) y en octubre de 2026 (Sophos). Deepfield no llegó a ver activo el tercero | Alta entonces, salvo el tercero; hoy desconocida | Caducada para bloqueo | ⚠ **SÓLO búsqueda retrospectiva** desde marzo de 2026 |
| artefacto | `92.118.112.100` · `45.198.224.169` | Alojamiento de la carga y origen de los intentos contra PHP, 22-10-2026 (Sophos y Arctic Wolf) | Alta entonces; hoy desconocida | Caducada para bloqueo | ⚠ **SÓLO búsqueda retrospectiva** desde octubre de 2026 |
| domain | `thunder.godofthunder[.]st` · `hackattackkaboom.botlesscucks[.]st` · `musika.botlesscucks[.]st` · `hik.gettingheadfromduckysmom[.]st` · `potassium.vitacocoyougolocobecauseyouaresodamndeliciocobarampam[.]st` | Control y descarga de `Potassium`, de Nokia Deepfield, Sophos y Arctic Wolf | Alta | Revisar en 90 días | **Bloqueo del nombre en el DNS.** La dirección que devuelve es un señuelo ajeno (`KJ-40`) |
| sha256 | `0c5486f06620e26e316f4b33f318b0d646d5e1133789331aa2fed012360d1486` · `e2529d4afa39ae4db2eb05d5176317c906289abf09660c75bdeec43e54c55aa3` | Muestras de `Potassium` de octubre de 2026. La primera la publican Sophos y Arctic Wolf; la segunda, sólo Arctic Wolf | Alta la primera; moderada la segunda | Permanente | Bloqueo y búsqueda retrospectiva |
| sha256 | `6ef4ce0234770f729b0102c51b7a981b65b4f24af65c9e9a1e19a5d2ce780f01` · `cd29241e82a821c6ad1709096ac825e37171523fad9a10b7ec0c28bd40aafe85` · `a87aa7995ee9996952edb323d703875812f71d08237756ab44367f10e6197c7e` · `3f13e18e190a7fc4c795d7caa83534d2879376ce43fd1a9120f23e48639cfe85` · `6833cb4681ac69281474be2c626df06cd90bb05bec72ae697cf219a6603826c9` · `cd8420b559e6e58040b16d3ce886ce379699f8e798e906f09880e72b3e249039` · `a75a61c16cf465ffd789b7097a5f964dace3fa2e2433cd2a7748b79c85daa4fc` | Muestras de `Potassium` de marzo a mayo de 2026, seis para ARM y una para x86 (Nokia Deepfield) | Alta: análisis de proveedor | Permanente | Bloqueo y búsqueda retrospectiva |
| artefacto | `dvrLocker` · `dvrInside` · `/tmp/nfs` ejecutado como `./nfs php` · agente de usuario `php2shell-scan/109618` | Nombres de proceso de `Potassium` (Nokia Deepfield) y rastro del intento contra PHP (Sophos) | Alta para las muestras | Revisar en 90 días | Caza en equipos embebidos y en servidores web |

## Anexo B — Fuentes y valoración

> Valoración doble Admiralty/OTAN, con el **grado de establecimiento** de
> `CTI-2026-039`. Este informe añade un grado que la cartera no tenía:
> **«medición propia»**, para los datos que esta célula obtuvo directamente.

| Fuente | Disciplina | Fiab. | Cred. | Grado | Notas de sesgo |
|---|---|---|---|---|---|
| **`B-1` — Interfaz pública de consulta de `botnet.cl`**: agregado de 573 direcciones de C2, flujo de eventos con `family=all`, 33 consultas por familia, tabla de pares BGP, matriz de capacidades y página del feed — **leída y medida directamente** | OSINT técnico · **telemetría de tercero, medida por nosotros** | **B** | **2** | **Medición propia sobre fuente de tercero** | **La base de datos entera de este informe.** Virtud: son datos primarios, no relato. Sesgos: **(1)** es fuente única; **(2)** su cobertura define nuestro universo —33 familias son las que esa fuente sigue—; **(3)** **126 de sus 176 pares son brasileños, lo que podría darle mejor visibilidad de Brasil** y es el argumento de `H-3`; **(4)** no publica volumen de tráfico, de modo que nada de intensidad es evaluable |
| **`B-2` — Agenda de NANOG 98**, charla «Botnet.cl — Live Botnet Monitoring and BGP Feed» atribuida a Rodrigo Peña, Bitred Group SpA | OSINT · **listado de ponentes de una conferencia técnica** | **C** | **3** | **Atribución de tercero, no confirmada por el sitio** | **La única identificación del operador que localizamos**, y hay que tomarla con su grado: **un listado de ponentes no es una página de identidad corporativa**. De aquí sale la afirmación de «más de 100 ISP en dos meses», que **verificamos y actualizamos a 176 pares** (`O-2.1`), y la de uso de aprendizaje automático, que **no es verificable**. Sesgo obvio: es material de presentación, y nadie presenta sus fracasos en NANOG. Es `G-4` |
| **`B-3` — Análisis de A10 Networks sobre DDoS en Brasil** (febrero y marzo de 2026) | OSINT comercial · **medición independiente de proveedor** | **B** | **2** | Proveedor | **La corroboración más valiosa del informe, y la más independiente**: 17.527 ataques en una semana con ~99 % contra cinco ISP regionales de fibra, y 498.163 ataques analizados en marzo con el patrón de **ráfagas cortas repetidas en múltiples subredes**. **Dos mediciones, dos métodos, nueve meses de separación, el mismo resultado.** Sesgo: es un proveedor de mitigación de DDoS describiendo un problema que su producto resuelve, y su recomendación —desvío preacordado— es también su negocio. **Que el sesgo sea evidente no hace falso el dato**, y la coincidencia con nuestra medición no se explica por el sesgo |
| **`B-4` — Investigación de HUMAN Security sobre BADBOX 3.0** (2026-11-18) | OSINT comercial · investigación de plataforma | **B** | **2** | Proveedor | **Publicada un día antes de este informe**, y es la corroboración del eje de proxy residencial por una vía completamente distinta —la del dispositivo y el fraude publicitario, no la de la red—: **módulos que inscriben dispositivos en once redes de proxy residencial sin consentimiento**, ~40.000 millones de solicitudes publicitarias diarias en el pico, y vínculo del catálogo a un fabricante mediante lanzador de fábrica. **Las cifras no coinciden con las nuestras y no deben forzarse**: once redes comerciales no son siete familias de código |
| **`B-5` — Cobertura de KrebsOnSecurity** (enero y abril de 2026) | OSINT · periodismo de investigación especializado | **B** | **2** | Periodístico con fuentes propias | Dos aportes distintos: el vínculo entre los operadores de Kimwolf y el panel de control de BADBOX 2.0, y **el caso del actor brasileño con acceso de raíz a la infraestructura de una empresa de mitigación de DDoS**, con vulnerabilidades de enrutadores TP-Link como vía de reclutamiento. **La atribución a un competidor es declaración del director de la empresa afectada y no tiene confirmación independiente**: se consigna como hipótesis que no podemos evaluar (`E-2.1`) |
| **`B-6` — Recuentos de Cloudflare y cobertura del récord de Aisuru** | OSINT · compilación de proveedor y prensa | **C** | **3** | Proveedor, por la vía de la prensa | Fuente del contexto de `KJ-8`: el récord de 31,4 Tbps, la clase TurboMirai, **la acción policial del primer trimestre de 2026 contra Aisuru, KimWolf, JackSkid y Mossad**, y la caída de 805 a 251 ataques sobre 1 Tbps entre trimestres. **Las fuentes discrepan incluso en el mes del récord** —noviembre o diciembre de 2025—, y la cifra trimestral llega por un artículo secundario. **Se usa sólo como contexto y ningún juicio se apoya en ella** |
| **`B-7` — Análisis de KATARU de Nozomi Networks** (2026-09-09), leído en original el 31-12-2026 | OSINT comercial · análisis de muestra | **B** | **2** | Proveedor | **Única descripción técnica independiente de una familia de este expediente.** Una sola infección en un solo señuelo, sin geografía ni víctimas. Las figuras no se pudieron leer: faltan las rutas de copia y la clave pública. La cobertura posterior de prensa la repite y no la corrobora. nozominetworks.com/blog/kataru-iot-malware-adopts-public-lpe-exploits |
| **`B-8` — Informe de `Potassium` de Nokia Deepfield** (2026-05-20), leído en original el 01-01-2027 | OSINT comercial · análisis de muestras | **B** | **2** | Proveedor | Siete muestras con indicadores, claves y puertos. Sus estados son de mayo de 2026. Es el mismo reportante que alimenta ThreatFox, así que **no corrobora la medición de puertos de `O-3.11.1`**. github.com/deepfield/public-research |
| **`B-9` — Avisos de PHP2Shell de Sophos y de Arctic Wolf** (octubre de 2026), leídos en original el 01-01-2027 | OSINT comercial · telemetría y análisis de muestra | **B** | **2** | Proveedor | Coinciden en el dominio de control y en un hash. Ninguno demuestra una instalación, y Sophos corrigió un aviso propio que sí la daba. Parte de la cobertura posterior añade direcciones y un puerto que no están en estos originales: no se transcriben |

> **Una observación sobre la estructura de fuentes de este informe, y es
> favorable en comparación con el lote anterior.** `CTI-2026-039` y
> `CTI-2026-042` tuvieron su brecha principal en fuentes de proveedor
> inaccesibles. **Aquí no hay ninguna fuente inaccesible: la fuente primaria
> se consultó directamente y se midió.** La brecha de este informe es de otra
> naturaleza y en cierto modo peor: **no es que no pudiéramos leer la fuente,
> es que sólo hay una**, y su cobertura define nuestro universo. La defensa
> contra eso no es leer más, es **tener un sensor propio** (`G-10`) o una
> segunda fuente de telemetría (`G-4`).

## Anexo C — Léxico de probabilidad y confianza

<!-- cti:bars title="Probabilidad estimativa — cuán probable es que el hecho sea cierto" -->

| Etiqueta | Valor |
|---|---|
| Casi con certeza (≥99 %) | 99 |
| Muy probable (80–95 %) | 88 |
| Probable (55–80 %) | 68 |
| Aproximadamente igual de probable (40–60 %) | 50 |
| Poco probable (20–45 %) | 32 |
| Muy poco probable (5–20 %) | 12 |
| Remoto (≤5 %) | 4 |

**Confianza** (en la *base* del juicio, no en su probabilidad): **alta** —fuentes múltiples, corroboradas, con método expuesto—; **moderada** —fuente única de calidad, o inferencia propia sobre datos verificables—; **baja** —dato ausente, o inferencia sobre indicios indirectos—.

> **La distinción que este informe necesita y que no estaba en la cartera, y
> conviene añadirla al léxico: hay que separar la confianza en el DATO de la
> confianza en la PROPORCIÓN.**
>
> No son lo mismo y en este expediente divergen mucho. «Hay 573 direcciones de
> mando y control, de las cuales 12 en Latinoamérica» es un **dato**: lo
> medimos, es reproducible y la confianza es **alta**. «El 80,2 % de los
> ataques van contra Brasil» es una **proporción de una muestra**: el dato
> subyacente es igual de sólido, pero la afirmación que la gente va a extraer
> —«ocho de cada diez ataques de este ecosistema van a Brasil»— **generaliza
> desde 97 minutos**, y la confianza en esa generalización es **moderada**.
>
> **La regla que se sigue en todo el informe:** cada vez que aparece un
> porcentaje del flujo en vivo, aparece también la ventana. Y donde una
> proporción sostiene un juicio, el juicio lleva **confianza alta para el
> hecho y moderada para la proporción**, como en `KJ-1`. **Colapsar las dos
> produce la frase «medimos que el 80 % del DDoS de la región va a Brasil»,
> que no es lo que medimos.**

## Anexo D — Cómo usar un canal de telemetría continua como fuente de inteligencia

**El problema.** Una fuente que publica un **flujo vivo** —una interfaz de consulta, un canal de eventos, un feed— se comporta de un modo distinto a un informe de proveedor, y las defensas que la cartera tiene desarrolladas no aplican. Un informe se lee entero y sus límites están escritos; **un flujo responde exactamente a lo que se le pregunta, y no dice lo que no se le preguntó.** Un parámetro ausente no produce un error: produce una respuesta bien formada a otra pregunta.

**Por qué hace falta.** Porque este informe estuvo a punto de publicar dos conclusiones falsas a partir de 1.400 eventos perfectamente válidos (`O-2.2`), y porque **no hubo ninguna señal de que faltara algo**: la respuesta paginaba, los contadores crecían y el cursor funcionaba.

**Los ocho controles, en orden de coste creciente. Los tres primeros cuestan diez minutos juntos; el sexto se añadió en la versión 1.3 porque la advertencia 1 de este anexo decía que faltaba.**

| # | Control | Qué detecta | Coste |
|---|---|---|---|
| **1** | **Comparar la consulta con la vista para humanos, en el mismo minuto** | **El control que salvó este informe, y el más barato de todos.** Si el sitio tiene una portada o un panel, **mirarlo mientras se recolecta**: si lo que se ve no se parece a lo que llega, hay un filtro implícito. Aquí la portada mostraba una familia atacando y los datos traían otra | **Minutos** |
| **2** | **Pedir deliberadamente lo que creemos que ya tenemos** | Los valores por omisión invisibles. Si existe un parámetro de ámbito, **pedir explícitamente «todo»** y comparar: `family=all` devolvía otra familia, otra ventana y una marca de agua **cuatro veces mayor** que la consulta sin parámetros | **Minutos** |
| **3** | **Comparar los contadores de la propia fuente entre consultas** | Que estamos viendo una fracción. **Un contador global que es cuatro veces el de nuestra consulta nos dice que tenemos el 25 % de los datos**, y lo dice sin que haya que entender nada del dominio | **Minutos** |
| **4** | **Validar la semántica de todo contador antes de usarlo, y validarla dentro del grupo correcto** | Que un «identificador» no es un «recuento». Aquí los contadores **sí** eran recuentos, pero la primera prueba lo negó porque **mezclamos espacios de numeración de familias distintas** (§O-3.2). **Un resultado negativo en una prueba de contigüidad obliga a revisar el diseño de la prueba antes que el dato** | Una hora |
| **5** | **Antes de afirmar una proporción, medir dos ventanas separadas** | Que la forma esté en la ventana y no en el mundo. Una ventana única no distingue un patrón estable de un episodio. **La versión 1.0 no pudo ejecutarlo antes de emitir; la 1.1 sí, y las proporciones se sostuvieron dentro de 3,5 puntos** (§O-3.5). **Con la salvedad de que las dos ventanas son de la misma tarde**: el control queda ejecutado contra la variación de minutos, no contra la de días | Horas o días |
| **6** | **Medir desde fuera la infraestructura que la fuente nombra, y comprobar si su clasificación aparece en el servicio expuesto** *(añadido en la versión 1.3)* | **Lo que los cinco anteriores no pueden: un error de clasificación, no de filtrado.** Si la fuente separa su catálogo en clases, esas clases deben dejar rastro en algo que la fuente no produce —puertos abiertos, banderas de un escáner de Internet, reinos de autenticación, banners de servicio—. Aquí 27 direcciones en Shodan dieron **cero cruces entre las dos clases declaradas** y **tres reinos de autenticación distintos por familia**, lo que bajó `H-2` sin depender de la fuente (§O-3.7). **Y tiene un segundo rendimiento que no se buscaba:** comparar la última observación de la fuente con la de un escáner independiente **mide la cobertura del sensor**, y así se detectó que la frescura del feed había caído del 91 % al 78,2 % en tres días | Una hora |
| **7** | **La ausencia en el feed NO es retirada: comprobarla con material criptográfico o con un escáner independiente** *(añadido en la versión 1.5)* | **Que una serie temporal de altas y bajas mida la cobertura del sensor y no la conducta del adversario.** Es el error que `CTI-2026-045` publicó en tres versiones: nueve direcciones declaradas retiradas porque el rastreador dejó de listarlas, y **cinco de ellas seguían en pie** —tres probadas por un certificado autofirmado con el mismo número de serie que sirven anfitriones activos, emitido **después** de la retirada declarada—. La prueba fuerte no es «¿responde?», que es volátil, sino **«¿comparte material criptográfico con un anfitrión que la fuente sí lista?»** | **Diez minutos** por dirección, una consulta por número de serie de certificado |
| **8** | **Antes de publicar una dirección de nube como indicador de bloqueo, mirar qué nombres apuntan hoy a ella** *(añadido en la versión 1.5)* | **Que el indicador arrastre la reputación de otro inquilino, en los dos sentidos.** Una dirección de nube reciclada puede tener registros DNS vivos de su titular anterior —`KJ-16`: el dominio de una empresa chilena legítima resuelve hoy a una dirección que este informe publica como C2— y puede tener historia de servicio legítimo en el pasado. **Consecuencias: el bloqueo por nombre sería un error, y toda coincidencia en registros anterior a la aparición del C2 probablemente no sea del adversario.** Se comprueba con DNS directo, DNS pasivo y el histórico de certificados del puerto 443 | **Dos minutos**: tres consultas |

**Y la pregunta transversal, que es la que de verdad transfiere a cualquier expediente:**

> **¿Esta forma está en los datos o está en mi colección?**

Se aplica a todo, y en este informe se aplicó cuatro veces con cuatro resultados distintos, lo que es la mejor demostración de que la pregunta discrimina:

| Observación | ¿Datos o colección? | Resolución |
|---|---|---|
| «`Cereal2` es el 100 % de la actividad» | **Colección.** Un valor por omisión | **Falsa.** Corregida (`O-2.2`) |
| «368 de 573 direcciones aparecen en dos días» | **No resuelto.** Puede ser expansión del adversario o incorporación de familias al seguimiento | **Declarada como pregunta** (`G-6`, `H-6`) |
| «Cero ataques contra Chile» | **Probablemente colección**: 97 minutos no detectan un fenómeno de baja frecuencia. **La segunda ventana tampoco vio ninguno**, lo que no resuelve nada: dos ventanas de la misma tarde no son dos observaciones independientes de un fenómeno de baja frecuencia | **Declarada como ausencia no medida** (`G-3`) |
| «El 80,2 % de los ataques van contra Brasil» | **Ni una cosa ni la otra: es una media ponderada por una mezcla inestable.** Tres ventanas dan 80,2 → 76,9 → 73,1 % **sin que ninguna familia cambie de conducta** | **Reemplazada por la medida por familia** (`O-3.5`) |
| «El 85 % de la infraestructura es de familias que no atacan» | **Datos.** Y se pudo demostrar: **las dos clases no comparten ni un bloque `/24` de 206**, y un sesgo de etiquetado no produce huellas de alojamiento disjuntas | **Sostenida, y `H-2` rebajada** (`O-3.4`) |

**La última fila es el patrón que conviene imitar.** La duda sobre el 85 % no se resolvió discutiendo el método de la fuente —que no conocemos— sino **buscando una propiedad de los datos que fuera independiente del clasificador**. El etiquetado de familia no sabe en qué bloque de direcciones está alojada una dirección; por tanto, **si el etiquetado estuviera equivocado, los bloques estarían mezclados.** No lo están.

> **La generalización, y es lo que este anexo aporta a la cartera:** cuando se
> sospecha que un hallazgo es un artefacto de la clasificación de un tercero,
> **la salida no es auditar su clasificador, es encontrar en los mismos datos
> una variable que su clasificador no mira.** Si el hallazgo sobrevive en esa
> variable, es del mundo.

**Las tres advertencias de uso de este marco.**

1. **Los controles 1 a 5 detectan filtros implícitos, no datos erróneos.** Si la fuente clasifica mal, no lo verán — **y ésa es exactamente la laguna que el control 6 cubre**: no corrobora con una segunda fuente de inteligencia, que heredaría el mismo juicio, sino **midiendo la infraestructura directamente**. La versión 1.0 escribió esta advertencia sin tener remedio para ella; la 1.3 lo tiene, y resultó ser más barato de lo que esta nota suponía.
2. **El control 5 es el que casi nadie hace y el que más vale.** Este informe no pudo completarlo antes de emitir: **lo honesto fue acortar la caducidad y declararlo**, no esperar — y ejecutarlo después, que es lo que hizo la versión 1.1. **Y cuando se ejecute, hay que decidir qué tramo cuenta como independiente ANTES de ver el resultado**, porque usar el acumulado que solapa con la primera ventana produce una coincidencia que no significa nada.
3. **Un `404` de una interfaz ajena merece la misma desconfianza que un `200`** *(añadido en la versión 1.3)*. Al recomputar el reparto por clase, nuestra normalización del identificador de familia convertía un guion en subrayado y tres de las treinta y tres familias devolvían «familia desconocida». **Treinta aciertos hicieron verosímiles tres fallos**, y el borrador de esta versión llegó a declarar una brecha —38 direcciones huérfanas— **que no existía** (§O-3.7.1). El control es trivial y no estaba escrito: **cuando una consulta paramétrica falla para un subconjunto, sospechar del formato de la pregunta antes que del catálogo del tercero**, y comprobar que la suma de las partes da el total del agregado.
   **Refinamiento de la versión 1.4, porque el mismo control volvió a salvar un hallazgo falso.** Al recomponer el reparto por familia el 24-11-2026, la lista de familias se tomó del campo `watermarks` del flujo de eventos, que trae **26**; la suma de sus censos dio **70 direcciones de 524**, y la conclusión cómoda —que estaba escrita— era que **el filtro por familia de la fuente pierde el 87 % del conjunto**. Es falsa. **`watermarks` enumera las familias con eventos de ataque recientes, no el censo de familias**: la matriz de comunidades BGP del propio sitio lista **33**, y las siete que faltaban —entre ellas `CXFJ` con 230 direcciones y `Aigogo` con 138— suman exactamente las **454** restantes. **70 + 454 = 524, el total al indicador.** La lección, que generaliza la advertencia: **cuando una interfaz ofrece dos listas de lo mismo, hay que preguntarse qué criterio usa cada una antes de tomar una por el censo** — y la prueba de la suma, que cuesta una línea, distingue «la fuente pierde datos» de «mi lista de claves estaba incompleta».
4. **Y un flujo vivo crea una tentación nueva: la de confundir recolectar con medir.** Es fácil acumular cien mil eventos y creer que se tiene una medición, cuando lo que se tiene es cien mil eventos de la misma hora. **El volumen de la muestra no sustituye a su dispersión en el tiempo.**

## Anexo E — Marcos de referencia empleados

- **ICD 203** (*Analytic Standards*), con la adición de `Anexo C`: **separar la confianza en el dato de la confianza en la proporción**, porque en una medición de ventana corta divergen.
- **Código Admiralty/OTAN**, con el grado nuevo **«medición propia»** para los datos que esta célula obtuvo directamente de la interfaz de la fuente, distinto de «proveedor».
- **Grado de establecimiento** de `CTI-2026-039` —judicial / oficial / proveedor / propio—, aquí con la observación de que **una atribución de un listado de ponentes de conferencia no es una identificación corporativa**.
- **MITRE ATT&CK v18** (`T-2`), con la observación de que **la mitad de las técnicas de este ecosistema son de desarrollo de recursos y de mando y control, no de impacto**.
- **Pirámide del Dolor** (Bianco), en `T-3`, con la **excepción que este expediente obliga a hacer**: el nivel de las direcciones IP, normalmente desaconsejado por su caducidad, **es operacionalizable aquí porque la caducidad la gestiona la fuente mediante una sesión BGP**. Lo que cambia el valor del indicador es el mecanismo de entrega.
- **Análisis de Hipótesis Competidoras (ACH)** y **pre-mortem**, en `O-7`, con `H-2` y `H-3` —las dos hipótesis contrarias a los juicios principales— retenidas y argumentadas, y `H-2` **rebajada por un hallazgo posterior y no por preferencia**.
- **RFC 7999** (comunidad BLACKHOLE) y **RFC 1997** (comunidades BGP), en `X-1` y `X-2`.
- **Uso de telemetría continua como fuente de inteligencia**, propio de este informe (`Anexo D`): cinco controles y la pregunta transversal de si la forma está en los datos o en la colección.

## Anexo F — Paquete legible por máquina

Las tablas `cti:ioc` de este anexo alimentan `ioc_index.csv`. **Siete advertencias de ingesta, y la primera es de seguridad y no de calidad:**

1. **⚠ Los prefijos y ASN de `A.4` son VÍCTIMAS y llevan tipo `artefacto` y `asn` para que no entren en los agregados planos.** Diecisiete de ellos son operadores de fibra brasileños legítimos. **Una ingesta que los bloquee producirá pérdida de conectividad con Brasil y el síntoma tardará días en aparecer.** Es la advertencia inversa de `CTI-2026-040` y la más grave de este informe (`X-4`).
2. **Las 573 direcciones de mando y control NO se transcriben**, y es deliberado: tienen **mediana de vida de 5,2 días**. Se transcriben sólo las doce latinoamericanas. **El valor de esta fuente está en la suscripción al feed BGP, no en una lista estática** (`T-3`, `X-2`).
3. **Los bloques `/24` de `A.2` llevan tipo `artefacto`** por razón técnica: un valor con máscara dentro de `ioc_ipv4.txt` produciría una entrada que no coincide con nada, y la regla de `CTI-2026-032` dice que eso es peor que su ausencia. **Son pivotes de caza.**
4. **Las capacidades de `A.7` son afirmaciones de la fuente**, no observaciones nuestras, y así están marcadas. Extraer «`Manta` instala un minero» o «`KATARU` se propaga por ADB» como hecho establecido sería un error (`G-8`).
5. **Toda proporción del flujo en vivo lleva su ventana.** Sin la ventana, el `80,2 %` se convierte en una afirmación que no hicimos (`Anexo C`).
6. **El dominio de tercero de `A.5` va como `artefacto` y SIN valor transcrito** *(nuevo en 1.5)*. **No se publica el nombre** de la empresa chilena cuyo dominio resuelve a una dirección de esta tabla, por la regla de la casa sobre terceros que no han confirmado nada (`CTI-2026-049`, `CTI-2026-059`). **Quien lo necesite para su propia defensa lo obtiene en una consulta, sin pedírnoslo:** el histórico del puerto `443` de `64.176.21.112` en un escáner de servicios trae el **nombre común del certificado** que ese anfitrión sirvió hasta el 21-10, y un DNS pasivo sobre la dirección trae los cuatro nombres. **Se renuncia a la precisión y se dice que se renuncia** (`KJ-16`).
7. **El residuo sin atribuir es cero desde el 16-12-2026, y eso no autoriza a ingerir más** *(nuevo en 1.11)*. La enumeración de las treinta y siete comunidades cubre **844 direcciones de 844**, de modo que `G-15` se cierra; pero **diez de los 112 candidatos de ese día pertenecen a las marcas comerciales de `A.15`** y la atribución completa es justamente lo que permite filtrarlas. **Atribución del 100 % significa que el filtro es aplicable, no que la lista sea ingerible.**
8. **Y los contadores acumulados son recuentos de eventos, verificados**, pero **un evento no es una magnitud**: la fuente no publica volumen de tráfico, de modo que ninguna lectura de intensidad es sostenible (`G-9`).

Ninguna fuente de este informe publica paquete STIX. **Pero este expediente tiene, excepcionalmente, un camino de automatización mejor que un paquete:** una sesión BGP en fase de observación (`X-2.3`) entrega el conjunto completo de forma continua, con comunidades de familia y de antigüedad, **sin fichero intermedio y sin que nadie tenga que mantener una lista**. Es la recomendación `G-2.1` y hace innecesario el paquete.

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.14** | **2027-01-01** | **`Potassium` sigue activa con nueve controladores recientes, y ninguno estaba en el `Anexo A`.** Siete habían salido como candidatos el 21, el 28 y el 30-12 y no se recogieron; entran ahora en `A.19` con los nueve candidatos del día. Se **añade** `KJ-39`, sobre la renovación de servidores. Se incorporan los análisis de Nokia Deepfield (20-05-2026), **anterior a la versión 1.0 y no localizado entonces**, Sophos y Arctic Wolf (octubre de 2026): de ellos salen `KJ-40`, sobre la dirección falsa en el DNS, y `KJ-41`, sobre los intentos contra servidores PHP. El conjunto de caza de `KJ-22` pasa de cuatro puertos a once, y su cobertura del 60,1 % al 93,0 %. Se **modifica** `KJ-37`: `KATARU` no tiene ataques nuevos desde el 31-12 a las 21:39 UTC. Entran §O-3.16, nueve hashes, tres técnicas en `T-2`, las fuentes `B-8` y `B-9` e `I-16`; se corrigen dos filas de `T-3` que negaban hashes y dominios. **`caduca` no se extiende**: no se han revalidado los demás juicios | Célula CTI |
| **1.13** | **2026-12-31** | **`KATARU` deja de ser residual: vuelve a atacar Brasil con siete controladores.** Se **añade** `KJ-37`: pasa de 4.904 a 10.632 eventos desde el 19-11, y 99 de sus últimos 100 ataques fueron contra Brasil, ninguno contra Chile. Se incorpora el análisis de Nozomi Networks del 09-09-2026, **publicado antes de la versión 1.0 y no localizado entonces**: aporta cinco hashes, el puerto 6767 y la entrada por Telnet, y no encuentra la propagación por ADB que declara la fuente. `G-8` pasa a parcial. Se **añade** `KJ-38`: 31 direcciones de `dropper` cargadas en dos instantes, la mayoría probablemente de abonados, que no se bloquean por esa marca; `X-2.1` recomienda tratar aparte su comunidad. Entran §O-3.15, `A.18` con los 40 candidatos del día, cinco técnicas en `T-2`, la fuente `B-7` e `I-15`. **`caduca` no se extiende**: no se han revalidado los demás juicios | Célula CTI |
| **1.12** | **2026-12-29** | **Se corrige un juicio de la versión anterior: `szjl` y `hotota` no se traspasan direcciones, las comparten.** Se **modifica** `KJ-32`: ahora son tres direcciones, y en las tres la primera familia se sigue confirmando después de aparecer la segunda. Se **añade** `KJ-35`: el conjunto cae de 844 a 561 direcciones, con 182 bajas en una jornada y ocho familias hoy en cero con la misma hora de actualización, y se lee como cambio de la fuente y no como remediación. Se **añade** `KJ-36`, sobre `Friendlyguy`, familia nueva para Android que coincide con `Potassium` en dos bloques. Entran §O-3.14 y `A.17`, con la familia de los 16 candidatos del día: tres son de `geonode`, proxy comercial, y no se bloquean. Se resuelve `66.234.149.86`, sin explicación desde la versión 1.9. Se añaden `I-13` e `I-14` y se pone al día la versión de la cabecera, que seguía en 1.9. **`caduca` no se extiende**: no se ha revalidado ningún juicio de capacidad | Célula CTI |
| **1.11** | **2026-12-16** | **El disparador `I-1` se cumple diecisiete días después de medirse en cero, `G-1` y `G-15` se cierran, y el discriminante de dispersión se parte en dos.** `KJ-32`: **`101.47.50.177` lleva DOS comunidades de familia**, la primera de 844 y de los seis conjuntos medidos desde el 19-11; y las fechas **por familia** enseñan que no es pertenencia simultánea sino **un relevo de 1 h 51 min** —`szjl` deja de reconfirmarse a las 03:34 UTC y `hotota` aparece a las 05:25, con las otras dos direcciones que esa familia estrena ese día en el mismo proveedor—. Eso **cierra `G-1`**, abierta desde la versión 1.0: el clasificador **sí** admite varias familias, de modo que el cero solapamiento de `KJ-9` es del ecosistema y no del instrumento, y la lectura de compartimentación queda reforzada por el camino estrecho —ni en el único caso de contacto la comparten—. `KJ-33`: **`Potassium` rehace su alojamiento en `AS403005`**, de las **5** direcciones que `O-3.10` midió el 06-12 a **68 de sus 95**, con los cuatro objetos de rango consultados en fuente primaria **sin indicación de punto de presencia** y dos de ellos llamados «Secure Internet» e «Internetsecurity». `KJ-34`: **el recuento por bloque NO separa las clases de alojamiento y la contigüidad dentro del bloque SÍ** —borde de CDN **100 %**, `cxfj` 40 %, `potassium` 23 %, `aigogo` 18 %, `szjl` **7 % con 59 direcciones en un solo `/24`**—, de modo que `KJ-26` **no se retira: se conserva la mitad que mide**. Se cierra **`G-15`**: la enumeración de las treinta y siete comunidades cubre **844 direcciones de 844** y el residuo sin atribuir pasa de 183 el 10-12 a **cero**. **Y se documenta un fallo propio que estuvo a punto de publicarse como hallazgo** (`O-3.13.5`): la medición dio «cero direcciones» para `family=all` en el recurso de mando y control e invitaba a escribir que la interfaz había degradado a fallo silencioso; **el extremo responde `404` con su mensaje, y el cero lo fabricó nuestro lector** al pedir la clave `entries` con lista vacía por omisión. De ahí la regla: **el código de estado se lee antes que el cuerpo, y un valor por omisión no debe poder inventar un cero.** `X-1.1` pasa de tres trampas a cinco. **Estado de dos disparadores más:** `I-9` **no cumplido** —`szjl` en **84** direcciones, menos de 115 pero **al alza** desde las 3 del 24-11 y las 65 del 09-12, y 81 otra vez en `AS150436`—; e `I-1` **se sustituye por `I-10`**, una dirección con dos familias de **negocios distintos**, que es lo único que refutaría `KJ-2`. **Diez de los 112 candidatos del parte son de las marcas comerciales de `A.15`** y el control de la versión 1.10 los filtró; no entran en `ioc_ipv4.txt`. Se añade `A.16`. **Caducidad NO extendida**, sigue en 2027-01-19: se cierran dos brechas de método y se refina un discriminante, **y no se revalida ningún juicio de capacidad** | Célula CTI |
| **1.10** | **2026-12-14** | **El censo de la fuente crece de 33 a 37 familias, y tres de las cuatro altas son marcas comerciales de proxy residencial.** `KJ-31`: `Protokol`, `Geonode`, `Bright` y `Honeygain` suman **182 direcciones**, y **las 161 de la mayor están al 100 % en `AS212238`**, el sistema autónomo que `KJ-20` y `KJ-25` ya habían declarado de no bloqueo por sus puntos de presencia de red de distribución — **tercera retirada del bloqueo para el mismo operador, y la primera motivada por una familia con nombre de producto de mercado**. La consecuencia es operativa y del mismo día: **tres de los 47 candidatos a indicador del parte pertenecen a dos de esas marcas** (`84.20.27.71` en una, `144.202.53.98` y `45.76.189.76` en la otra), de modo que una ingesta sin filtrar propondría bloquear un servicio legal de compartición de ancho de banda y el mayor proveedor comercial de proxies residenciales. Ninguna de las tres estaba en `ioc_index.csv`, comprobado. Se añade `A.15` con las tres direcciones, el ASN y **un control de triaje reutilizable**: resolver la familia de todo candidato y comprobar si su nombre es el de un producto de mercado **antes** de ingerirlo. Es la continuación directa de `KJ-20`, con una diferencia que importa: allí el proxy comercial venía sin nombre, en la cadena de mando de un SDK; **aquí la propia fuente lo rastrea con su marca**, lo que lo hace detectable de antemano y por eso el control cabe en el triaje. **Caducidad NO extendida**, sigue en 2027-01-19: se amplía el censo de familias y se añade higiene de ingesta, **y no se revalida ningún juicio de capacidad** | Célula CTI |
| **1.9** | **2026-12-10** | **Una cifra de portada que se sostiene por medio punto, una rotación fechada a la hora y un discriminante que falla por los dos lados.** `KJ-27`: el conjunto vivo del día tiene **179 de 847 direcciones en países prioritarios, el 21,1 %**, frente al 2,1 % de `KJ-1` — **y 161 de esas 179, el 89,9 %, son borde de red de distribución en São Paulo**, los dos rangos `CDNEXT-SAO` que `KJ-20` ya había apartado el 06-12 más `79.127.208.195` de `CDN77-SAO`. Descontados quedan **18 de 686, el 2,6 %**, a medio punto del original: **`KJ-1` se sostiene**. De aquí la regla de método que esta versión deja escrita y que vale para toda la cartera: **una exclusión decidida para no bloquear algo tiene que propagarse a todas las proporciones que ese algo contamina**, porque el mismo bloque apartado del `Anexo A` por no ser adversario habría multiplicado por diez la cifra regional de portada sin tocar un solo indicador. `KJ-28`: **`Potassium` ha rotado su presencia regional dentro de `AS20473` y la rotación se fecha a la hora** — el par de Querétaro y Santiago de Chile se dio de alta **con un minuto de diferencia** el 03-12 a las 23:27 y 23:28, dejó de reconfirmarse **con una hora de diferencia** el 09-12 a las 09:54 y 10:53, y **ese mismo día** aparecieron cinco direcciones en la región de Osasco, São Paulo, que siguen vivas; **tras la rotación la familia no tiene ninguna dirección viva en Chile ni en México**. Las tres ubicaciones las declara el operador en su geofeed RFC 8805, **que además se contradice en la fila mexicana** —subdivisión `MX-CMX` y ciudad «Santiago de Queretaro»—, primera vez que este expediente encuentra ese recurso en falta. Con ello `KJ-13` queda confirmado y a la vez despojado de su lectura chilena: la unidad de observación es el **prefijo de región comercial**, y hay **tres en tres países**. `KJ-29`: **el residuo que la fuente no sabe atribuir queda explicado** — de 183 direcciones sin familia, **161, el 88,0 %, son borde de CDN del mismo operador**, incluido **`CDNEXT-MIA`, cuarto punto de presencia del expediente**; la brecha `G-15` recibe **respuesta negativa para su mayor parte** y queda abierta sólo para 22. El discriminante de dispersión marca su registro: **2 `/24` y racha de 101 consecutivas**, frente a 12 en el caso que lo estableció. `KJ-30`: **el nombre del ASN también produce exclusiones falsas** — `AS63949` se anuncia «Akamai Connected Cloud», su objeto de rango dice **`LINODE`** y sus cinco direcciones son **`Potassium`**: donde `KJ-18` midió siete bloqueos indebidos, aquí habría habido **cinco exclusiones indebidas de mando y control real**; y el objeto de rango gana su **tercer resultado, el silencio** —`BYTEPLUS-SG`, `ZEN-BR`—, ante el que el veredicto honrado es *no establecido*. Se añaden §O-3.12 con sus cinco apartados y `A.14` con **tres prefijos de región comercial que NUNCA se bloquean, seis direcciones regionales nuevas y las cinco del caso espejo publicadas con bloqueo expreso** para que ninguna ingesta las excluya por el nombre de su proveedor. **Se cierra el disparador de `64.176.5.49` al vencer su plazo de siete días**, y la respuesta no es «sigue listada» sino listada y muda desde el 09-12: la fila de `A.13` se corrige con la familia que ahora sí tiene —y con la constancia de que **eso no es una segunda fuente** (`N6`)— y con su ventana histórica cerrada de seis días. Se anota el noveno control del `Anexo D` medido sobre todo el conjunto: **84 de 847 entradas, el 9,9 %, llevan dos días o más sin reconfirmarse mientras el recurso se actualiza cada hora**. Se corrige además el campo «Versión» de la cabecera de control, **que se había quedado en 1.3 desde el 22-11-2026**. **Caducidad NO extendida**, sigue en 2027-01-19: se recomputa una proporción, se cierra un disparador y se añade infraestructura, **y no se revalida ningún juicio de capacidad** | Célula CTI |
| **1.8** | **2026-12-09** | **Una corrección de una medición propia, un retorno de proveedor y un tercer borde de CDN.** `KJ-22` **corrige `KJ-15`**: el puerto `7193` **no es constante** en `Potassium`. La versión 1.5 lo publicó como «el indicador duradero de la familia» midiendo **28 de 28** sobre una ventana de siete días; sobre el conjunto completo de **489 indicadores** del mismo reportante aparece en **122, el 24,9 %**, y la familia usa **22 puertos distintos**. **Una caza que busque sólo ese puerto pierde el 75,1 % de la familia.** Se corrige la fila de `A.5` y se añade el conjunto de cuatro puertos —`7193`, `15987`, `23789`, `27651`— con **cobertura declarada del 60,1 %**, que es el sustituto correcto. `KJ-23` **exhibe el defecto que lo produjo**: la ventana de siete días del 09-12 tiene **17 indicadores** y da el 47 %, la de noviembre tenía 28 y dio el 100 %, y la cadencia de alta de la familia es irregular —199 en agosto, 27 en septiembre, 169 en octubre—; de donde la regla `R3` gana un refinamiento: **cuando la cifra de ventana corta es una PROPORCIÓN, hay que declarar cuántos elementos había en la ventana**, porque «el 100 % de 28» y «el 24,9 % de 489» son la misma familia y conclusiones opuestas. `KJ-24`: **`SZJL` ha vuelto a `AS150436` Byteplus con 62 de sus 65 direcciones vivas**, quince días después de dejarlo en cero, con la misma concentración en dos `/24` y con **7 de 7 direcciones muestreadas etiquetadas como proxy** en un escáner independiente —la firma de clase de `KJ-12`—, lo que confirma por el camino contrario la reformulación de `I-6`: **un proveedor abandonado no es un proveedor perdido**. `KJ-25`: **tercer punto de presencia de red de distribución del expediente, `CDNEXT-DAL`**, con 20 direcciones en dos `/24` y **ninguna de las doce familias de la fuente las reclama** —borde de CDN y cero atribución a la vez, el caso más claro de no ingerir—. `KJ-26`: **un discriminante nuevo que no necesita consultar el registro, la dispersión** —el punto de presencia concentra 20 direcciones en 2 `/24` con racha de 12, y las flotas alquiladas dispersan 43 direcciones en 43 `/24` distintos—, **coincidente con el objeto de rango en los cuatro bloques del día**; es criba previa y el nombre del rango sigue decidiendo. Se añaden §O-3.11 con sus cuatro apartados y `A.13`, con la atribución de los 158 candidatos del parte —**77,8 %, y es un suelo**— y con la constancia de que **ninguno de los 158 entra en `ioc_ipv4.txt`**. **Caducidad NO extendida**, sigue en 2027-01-19: se corrige una medición y se añade infraestructura, **y no se revalida ningún juicio de capacidad** | Célula CTI |
| **1.7** | **2026-12-06** | **Una corrección de higiene propia, una reconstitución medida y un recuento que se desinfla.** `KJ-18`: **siete direcciones que este informe publicó con acción «bloqueo por el feed» están en rangos registrados como punto de presencia de una red de distribución de contenido** —seis en `CDN77-SGP`, una en `CDN77-SAO`—, y las siete estaban en `ioc_ipv4.txt`. El discriminante es nuevo: **el nombre del ASN decía «Datacamp Limited» y el del objeto de rango dice `CDN77-SGP`**; medido sobre los 37 prefijos de este informe y de `CTI-2026-045`, **2 prefijos y 7 de 89 direcciones**. Se les retira el bloqueo en `A.11`. `KJ-19`: **`Aisuru` tiene veinte direcciones nuevas en AS14061 nueve meses después de la operación policial, con cero solapamiento de `/24` igual que en marzo, un caso de coubicación en `/20` y una dirección dentro del mismísimo `206.189.96.0/20` que el reportante nombró entonces** — con la salvedad declarada de que el reportante es el mismo y la corroboración es circular (`N6`), por lo que las veinte van a vigilancia y no a bloqueo. `KJ-20`: **161 de los 212 candidatos del día, el 75,5 %, son dos tramos perfectamente contiguos de un punto de presencia de CDN en São Paulo, etiquetados con el SDK de proxy residencial de un proveedor comercial cuya campaña fue desarticulada el 02-11-2026**; más dos direcciones de AWS Global Accelerator, que es anycast compartido. `KJ-21`: **la primera observación que publica el feed va 32 días por detrás de la del reportante original**, de modo que fecha nuestra colección y no al adversario, y **presencia en el feed no es operación**. Se añaden §O-3.10 y `A.12`, con una dirección de mando y control geolocalizada en Chile que va a vigilancia por tener una sola fuente y ninguna familia. **Caducidad no extendida** | Célula CTI |
| **1.6** | **2026-12-01** | **Tres bloques nuevos de `CXFJ`, y el patrón de `A.10` pasa de observación a predicción.** Se añade §A.11 con **veinticuatro indicadores que el índice de esta cartera no tenía**: `15.204.3.48–59` —**doce direcciones consecutivas en `AS16276` OVH, las doce con alta el 13-11-2026 y vivas diecinueve días después**—, `152.233.68.132–137` —seis consecutivas en `AS60068` Datacamp, mismo día de alta— y `178.107.58.58–62` —cinco consecutivas en `AS204044` Packet Star, **alta hoy**, en un `/24` cuya avanzadilla `178.107.58.162` entró el 21-11—. **Ese último bloque es el hallazgo:** son **diez días** entre avanzadilla y bloque, **el mismo intervalo** que separó a `154.81.157.73` de las dieciséis de su `/24` en `A.10`, y con dos repeticiones el patrón adquiere valor de aviso anticipado (`KJ-17`). Se separan además **los dos patrones de aprovisionamiento** —rango alquilado, con consecutividad y alta simultánea, frente a direcciones sueltas con rachas de 1–2 repartidas en muchos días— porque piden cazas distintas. **Se corrige una lectura fácil:** `CXFJ` baja de 230 direcciones a **206** mientras el ecosistema sube de 524 a 535, y eso **no es declive sino rotación**, la misma lección que `I-6` obligó a aprender con `SZJL`. Se añade **§X-1.1** con las tres trampas medidas de la consulta por familia —el comodín `family=all` es obligatorio en el recurso de ataques y un error en el de mando y control; **los rótulos del informe no son identificadores válidos y la interfaz exige minúsculas**; y las familias de proxy no aparecen nunca en el recurso de ataques—. **Estado medido de tres disparadores:** `I-1` **no cumplido** y por primera vez medido —ninguna de las 519 direcciones atribuidas aparece en dos familias, lo que actualiza `G-1`—; `I-8` **no cumplido** —`eclipse` en cero, `G-12` sigue abierta—; `I-9` **CUMPLIDO y sostenido** —`szjl` en tres direcciones nueve días después de la migración—, con la advertencia de no leerlo como éxito de remediación. **Brecha nueva `G-15`:** no conocemos el catálogo de identificadores de familia y **16 de las 535 direcciones quedan sin atribuir**, de modo que las proporciones por familia se calculan sobre 519. **No se extiende `caduca`:** sigue en 2027-01-19 | Célula CTI |
| **1.5** | **2026-11-24** | **Segunda pasada de la misma jornada, disparada por la compuerta de enriquecimiento y no por el parte.** Siete avisos graves `N4` y tres leves `N3` sobre este informe y `CTI-2026-045` llevaron a remedir las direcciones chilenas y las declaradas caducadas contra ThreatFox y dos escáneres independientes. **`KJ-15`:** el puerto **`7193` es constante en las 28 direcciones de `Potassium`** que el segundo reportante publica —y **doce no están en el feed de este informe**, de modo que el recuento de 524 pasa de medida a **suelo** (`G-13`)—; se añade el puerto como `pattern` en `A.5`, que es el primer indicador de familia de este expediente que no caduca con la dirección. **`KJ-16`, y es el que cambia la conducta:** **el dominio de una empresa chilena legítima resuelve hoy a `64.176.21.112`**, una de las dos direcciones que la versión 1.4 publicó como C2 chileno; la dirección sirvió el sitio web de esa empresa hasta el 21-10 y hay cuatro nombres distintos apuntando a ella en tres meses. **El bloqueo por dirección sigue bien, el bloqueo por nombre sería un error y toda caza contra esa dirección necesita su ventana**; el nombre **no se reproduce** y se dice por qué. Las dos filas chilenas de `A.5` pasan a `ipv4:puerto` con la corroboración y los puertos; la fila de `64.176.16.182` se corrige con la ventana de tres días que `CTI-2026-045` `§O-5.4` estableció. El `Anexo D` gana los **controles 7 y 8**: *la ausencia en el feed no es retirada* y *mirar qué nombres apuntan a una dirección de nube antes de publicarla*. Añade `G-13` y `G-14` | **`KJ-15` y `KJ-16` nuevos · `A.5` con tres filas nuevas y dos corregidas · dos controles nuevos en el `Anexo D` · `G-13` y `G-14` nuevas.** **`caduca` NO se extiende, sigue en 2027-01-19: se corrige la vigencia y el encuadre de unos indicadores y no se revalida ningún juicio de capacidad** |
| **1.4** | **2026-11-24** | **Tercera remedición de los agregados contra la fuente, y dos juicios nuevos.** **El primero (`KJ-13`, `A.5`): lo residual en Chile es la dirección, no el prefijo.** La versión 1.0 publicó `64.176.16.182` como la única dirección chilena de 573 y concluyó que la historia regional estaba en los objetivos; el 24-11 aparecen **dos direcciones más, de `Potassium` y no de `Liso`, en el mismo `64.176.0.0/19`**. La ubicación se corrobora por una vía que el expediente no había usado: **el geofeed RFC 8805 del propio operador**, que asigna ese `/19` a `CL-RM, Santiago`, frente al `country` del registro regional, que dice Estados Unidos **porque describe a la empresa titular y no al recurso**. Se **modifica** la fila 3 de la tabla de veredictos y se añade al `Anexo A.5` el prefijo como `artefacto` con **prohibición expresa de bloqueo** —es una región comercial completa—, más las dos direcciones como `ipv4` bloqueables, que sí son de un cliente. **El segundo (`KJ-14`, `A.10`): la familia con más infraestructura no es ninguna de las tres que concentran la actividad.** `CXFJ` tiene **230 de las 524 direcciones vivas, el 43,9 %**, y `Liso`, `Cereal2` y `Potassium` juntas —el 90,2 % de los eventos de `KJ-3`— suman **36, el 6,9 %**; y **dieciséis direcciones de `CXFJ` entraron en `154.81.157.0/24` de `AS17497` en seis horas el 23-11**, con una avanzadilla desde el 13-11. `KJ-7` se **modifica** con la tercera medición: el conjunto cae de **625 a 524 direcciones** y **`AS150436` Byteplus pasa de 92 a cero en dos días**, mientras `SZJL` cae de 115 a 3, de modo que los cinco primeros concentran el **63,0 %** —casi igual que el 62,9 % de hace dos días— **con un concentrador distinto dentro**: la forma es estable y los nombres no. `A.9` se corrige en consecuencia y `A.10` publica el bloque nuevo, su ASN y las diecisiete direcciones. **Y un error propio que este control volvió a atrapar antes de publicarse:** el reparto por familia se compuso con las **26** familias del campo `watermarks` del flujo de eventos y la suma dio 70 de 524, lo que llevaba a escribir que **el filtro por familia de la fuente pierde el 87 %**. Es falso: `watermarks` enumera las familias con ataques recientes, **no el censo**, que son **33** en la matriz de comunidades BGP; las siete que faltaban suman las 454 restantes y **70 + 454 = 524**. La advertencia 3 del `Anexo D` gana ese refinamiento. **No se extiende la caducidad**, que sigue en 2027-01-19: esta versión remide infraestructura y añade un hecho regional, **no revalida las proporciones del flujo** (`G-2`) | Célula CTI |
| **1.3** | **2026-11-22** | **Remedición de los agregados publicados en `A.2` y `A.3` contra la fuente, tres días después de la emisión, y dos hallazgos que un delta diario no da.** **El primero (`KJ-11`, `O-3.6`): `SZJL` migró de proveedor.** `AS45102` cayó de 45 a 29 direcciones y su bloque `43.117.72.0/24` de 43 a 20 —un 53 %—, mientras el 21-11 aparecían **92 direcciones de `SZJL` en `AS150436` Byteplus, todas con la misma fecha de alta**, en dos bloques contiguos. La familia pasó de 46 a 115 direcciones: **se trasladó y se amplió**. Esto deja el disparador **`I-6` CUMPLIDO el 22-11-2026, con el resultado contrario al que esperaba**, y obliga a reformularlo: un bloque vaciado es compatible con una migración exitosa del adversario, de modo que **la métrica de la palanca de `E-5.6` pasa a ser el recuento total de direcciones vivas de la familia y no el vaciado de un bloque**. `KJ-7` se **modifica** con las cifras nuevas —los cinco primeros concentran ahora el 62,9 % frente al 56,2 %, y `DigitalOcean` entra entre ellos desde el eje de DDoS— y `A.9` publica el bloque nuevo, el ASN nuevo y la corrección de `43.117.72.0/24`. **El segundo (`KJ-12`, `O-3.7`): la separación de los dos negocios se verificó por una vía que no pasa por el clasificador de la fuente.** 27 direcciones consultadas en Shodan: **ninguna de las nueve de las tres familias de DDoS presenta señal de proxy**, y once de las dieciocho de familias de proxy sí, con **abanicos de puertos consecutivos y reinos de autenticación propios** por familia. Dos medidas sin mecanismo común coinciden, y eso **baja `H-2` de «posibilidad real» a «poco probable»** sin necesitar el correo al operador que `G-1` pedía. **Y tres añadidos de higiene.** Las **tres direcciones nuevas del parte** van a `A.9` con **acción permitida de sólo vigilancia, expresamente no bloqueo, y regla de salida a catorce días**: la fuente las atribuye a `Aisuru-Proxy` y su huella de servicio concuerda, pero es **una sola fuente**, ThreatFox, AbuseIPDB, GreyNoise y OTX no tienen nada contra ellas y **llevan menos de veinticuatro horas observadas**; su huella `x-proxy-agent: atlas` se publica como **pivote de caza** porque es lo más duradero que aportan, y se deja escrito que **la hipótesis de prefijo secuestrado se refutó** con el fichero de transferencias de APNIC (`O-3.7.1`). **Se corrige además un error de colección propio que el borrador de esta misma versión llegó a publicar como brecha:** la consulta por familia normalizaba el identificador con subrayado en lugar de guion, de modo que `aisuru-ddos`, `aisuru-proxy` y `sexybot-linked` devolvían «familia desconocida» y 38 direcciones parecían huérfanas. **No lo son: las 625 tienen familia**, el reparto por clase **sí es recomputable** —556 de 625, el 89,0 %, son de las siete familias de proxy, frente al 85 % del 19-11 (`KJ-2`)— y la lección va al `Anexo D` como advertencia nueva: **un `404` de una interfaz ajena merece la misma desconfianza que un `200`**. **`G-12` se reescribe** y pasa a recoger la brecha que sí existe: **`Eclipse` se ha quedado sin ninguna dirección viva**, `141.98.10.0/24` aloja hoy cinco direcciones todas de `Aisuru-DDoS`, y con ello **el único solapamiento entre dos familias de DDoS deja de ser observable**, lo que degrada a conjetura histórica esa mitad de `KJ-9` sin afectar al vínculo `Hotota`↔`LinkFog`. **Y una tercera medición, sobre el sensor y no sobre el adversario:** la proporción de direcciones vistas en las últimas 24 h **cayó del 91 % al 78,2 %** en tres días, y ocho de ocho direcciones muestreadas que la fuente llevaba uno o dos días sin ver **seguían activas en un escáner independiente**; de modo que la caída es **pérdida de cobertura del sensor y no repliegue del adversario**, y las comunidades de antigüedad `64512:300x` pasan de comodidad de adopción a **control de calidad obligatorio** en la fase 4 (`T-3`, `X-2.3`). El `Anexo D` gana el **control 6** —medir desde fuera la infraestructura que la fuente nombra—, que es el remedio que su propia advertencia 1 declaraba inexistente. Y se corrige un **error de identificador ATT&CK que arrastraban las versiones 1.0 a 1.2**: la propagación por ADB de `KATARU` citaba `T1021.001`, que es *Remote Desktop Protocol*; el correcto es **`T1021`**, *Remote Services*. **No se extiende la caducidad**, que sigue en 2027-01-19: esta versión remide infraestructura y verifica una clasificación, **no revalida las proporciones del flujo**, que siguen descansando en las tres ventanas de la misma tarde del 19-11 (`G-2`) | Célula CTI |
| 1.2 | 2026-11-19 | **Tercera ventana** (15:31–15:45, 357 eventos) añadida a §O-3.5, y con ella un hallazgo que dos ventanas no daban: **la proporción global de objetivos brasileños desciende de forma monótona (80,2 → 76,9 → 73,1 %) mientras la de `Liso` se mantiene (86,9 → 83,5 → 83,1 %)**. Lo que cambia es **la mezcla de familias**, no la conducta de ninguna. De ahí la instrucción de método añadida: **medir por familia y no en agregado**, porque el agregado de este ecosistema es una media ponderada por una mezcla inestable | Célula CTI |
| 1.1 | 2026-11-19 | **Ejecución del control 5 del `Anexo D`**, que la versión 1.0 declaró como no realizado. Una **segunda ventana estrictamente disjunta** de 572 eventos (15:11–15:31 UTC) sostiene las proporciones: Brasil 76,9 % frente a 80,2 %, pulsos de cinco segundos 82,4 % frente a 79,2 %, y el mismo operador en cabeza. **Se refuerza la confianza de `KJ-1` y `KJ-5`, se cierra parcialmente `G-2`** —queda abierta la variación por hora y por día— y se añade §O-3.5 con la salvedad de que **las dos ventanas son de la misma tarde**. Instantánea de infraestructura repetida: 573 → 574 direcciones en quince minutos. **Sin cambios en los demás juicios ni en los indicadores** | Célula CTI |
| 1.0 | 2026-11-19 | Emisión inicial. Incluye: la **asimetría medida entre objetivos regionales e infraestructura extrarregional** —80,2 % de ataques contra Brasil frente a 2,1 % de C2 en la región— (`KJ-1`, `E-2`); el **hallazgo central de que el 85 % de la infraestructura pertenece a las siete familias que nunca atacan**, con la demostración posterior de que **las dos clases de negocio no comparten ni un bloque `/24` de 206** (`KJ-2`, `E-3`, `O-3.4`); la **concentración del 90,2 % de la actividad en tres familias de 33**, con los contadores validados (`KJ-3`, `O-3.2`); la **victimología de operadores regionales brasileños**, corroborada independientemente por A10 nueve meses antes (`KJ-4`, `E-2.1`); el **perfil de pulso de cinco segundos** y su consecuencia de doctrina (`KJ-5`, `T-1`); la **evaluación del feed BGP como activo defensivo regional** con verificación propia de la cifra pública de su operador —«más de 100 ISP» → **176 pares medidos**— (`KJ-6`, `O-2.1`, `X-1`); la **concentración del alojamiento adversario** en cinco proveedores (`KJ-7`, `A.3`); el **silencio de `Cereal2`** y su contexto sin establecer (`KJ-8`); el **análisis de granularidad del solapamiento** con los doce bloques compartidos y el vínculo `Hotota`↔`LinkFog` en seis de ellos (`KJ-9`, `O-3.4`); el **error de colección documentado en lugar de borrado** (`KJ-10`, `O-2.2`); la **advertencia de higiene inversa** sobre los prefijos víctima (`X-4`, `A.4`); y el método de cinco controles del `Anexo D` | Célula CTI |

> **Tres notas sobre esta emisión.**
>
> La primera: **es el primer informe de la cartera cuyos datos primarios son
> propios.** Todos los anteriores son lectura y reconciliación de fuentes de
> terceros; aquí se midió. Eso cambia la naturaleza de las brechas: ya no es
> «no pudimos leer la fuente» sino **«sólo hay una fuente y su cobertura define
> nuestro universo»**.
>
> La segunda: **la caducidad son 60 días y no los 90 habituales**, porque las
> proporciones de una medición de 97 minutos envejecen más rápido que un juicio
> sobre un actor. **No es prudencia retórica: el muestreo longitudinal de
> `G-2` puede desmentir una cifra de este informe**, y si lo hace habrá una
> versión 1.1.
>
> La tercera: **el error de `O-2.2` es el tercer caso del mismo patrón en dos
> lotes.** `CTI-2026-037` casi concluyó que un requisito era falso porque los
> hechos verificados formaban una explicación elegante; aquí casi concluimos
> algo falso porque **el valor por omisión de una interfaz devolvió una
> historia más limpia que la realidad**. La forma del error es la misma: **la
> hipótesis cómoda llegó primero.** Lo nuevo es que esta vez venía incorporada
> en una herramienta, y eso es más difícil de detectar que un sesgo propio.

## Anexo H — Realimentación del consumidor

Este informe mide un sistema vivo con una fuente única, sostiene un hallazgo estructural sobre el reparto de la infraestructura, y recomienda adoptar una capacidad defensiva de un tercero pequeño. Las tres cosas se pueden atacar, y conviene que se ataquen.

1. **¿Se cruzaron las 573 direcciones contra los registros de flujo?** Es `H-1`, se hace en una tarde, **y es la única pregunta de este informe que puede convertir un documento en un incidente**. Un positivo significa que hay un nodo de red de bots dentro de la organización. Si no hay registros de flujo retenidos, **ésa es la conclusión del informe en esa organización** (`V-1`).
2. **¿Se suscribió el feed BGP, aunque sólo sea en fase de observación?** Es `E-5.1` y `X-2.3`. **La fase 1 no bloquea nada, no tiene riesgo y convierte el feed en un sensor.** 176 pares ya lo hicieron, 22 de ellos chilenos. Si se decidió no hacerlo, **la decisión documentada también sirve**: lo que no sirve es no haberla tomado.
3. **¿Alguien preguntó a la fuente si una dirección puede llevar dos comunidades de familia?** Es `G-1`, es un correo, y **resolvería la ambigüedad del hallazgo más estructural del informe**. Es la petición más barata del expediente.
4. **¿Se tomaron las proporciones del flujo como la medida del fenómeno?** Es el riesgo 1 del pre-mortem. **El 80,2 % es de hora y media de un jueves de noviembre.** Si alguien ha citado esa cifra sin la ventana, el informe ha fallado en su advertencia más repetida.
5. **¿Se bloqueó algún prefijo de `A.4`?** Es la pregunta de seguridad de este informe. **Son víctimas.** Si la respuesta es que sí, hay que revertirlo hoy y revisar el proceso de ingesta, porque el fallo no es de este informe: es del proceso que no distingue dos vistas de una misma fuente.
6. **¿Se midió la detección de pulso agregando por operador en ventanas de diez segundos?** Es `X-3.1` y `H-5`. Una organización puede estar recibiendo cientos de pulsos al día y **no tener ni una alerta**, porque los está midiendo con la granularidad equivocada.
7. **¿Hay desvío preacordado con el tránsito, con activación automática?** Es `E-5.2`. **Con cinco segundos de mediana, un procedimiento manual es decorativo.** Y es la recomendación de A10 además de la nuestra, que es la clase de coincidencia que conviene aprovechar en una conversación con Compras.
8. **Si somos proveedor de acceso regional: ¿se ha asumido que somos objetivo preferente?** `KJ-4` y el 99 % de A10 en cinco operadores. **No es daño colateral de ataques dirigidos a otros.**
9. **¿Se está tratando el proxy residencial como riesgo de autenticación y no de red?** Es `E-3` y `H-3`, es el 85 % de la infraestructura de este ecosistema, y es el eje que **más probablemente afecta a una organización que no es operador**. Llega por la puerta de entrada, con reputación limpia.
10. **Y una pregunta sobre nuestro propio método, que es la que más vale de las diez:** el `Anexo D` propone cinco controles contra los filtros implícitos de una fuente viva. **¿Alguien ha encontrado un sexto, o ha visto fallar uno de los cinco?** El control 5 —medir dos ventanas separadas— era el único que la versión 1.0 **no pudo completar antes de emitir**; la 1.1 lo ejecutó y las proporciones se sostuvieron (`O-3.5`). **Pero las dos ventanas son de la misma tarde**, de modo que el control está probado contra la variación de minutos y no contra la de días. **Si alguien muestrea una semana y la proporción brasileña no se sostiene, ese resultado vale más que este informe.**

*Fin del informe `CTI-2026-044` v1.0.*
