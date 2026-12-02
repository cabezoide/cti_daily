---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-066"
version: "1.0"
tipo: "Perfil de operación de extorsión + prueba de linaje + método"
foco_regional: "Chile · Latinoamérica · Estados Unidos"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "GLOBAL GROUP · GLOBAL · `global`"
fecha: "2026-12-02"
caduca: "2027-01-31"
distribucion: "Elaborado con medición propia sobre el histórico de reclamaciones de un agregador público de sitios de filtración y sobre un buscador de dispositivos expuestos, más literatura de proveedor de fuentes abiertas. **Este informe CONTRADICE con medición propia la lectura publicada de que GLOBAL GROUP sea el cambio de marca de BlackLock: no comparten ni una víctima de 64 y 38, y publicaron a la vez durante dos meses.** La contradicción es del eje de catálogo y NO refuta la identidad de operador, que descansa en alias de foro, proveedor de alojamiento y mútex compartido; la distancia entre las dos cosas es el aporte de método de este expediente y queda en el Anexo D. **Segunda advertencia de uso: el mútex que esta operación comparte con su linaje NO identifica a este actor**, identifica a la familia, y quien cace por él y atribuya se equivocará de marca. Los recuentos de aparatos expuestos del Anexo B son de redes de TERCEROS legítimos y NO deben bloquearse. La garantía es estructural y no depende de que alguien eligiera bien el tipo: el Anexo B NO es una tabla de indicadores, no lleva marcador de extracción, y por tanto sus cifras no llegan al índice ni a los agregados por construcción. Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-066
## GLOBAL GROUP: el cambio de marca que nuestro propio método refuta, y la vía de entrada que sí llega a Chile
### Cero víctimas chilenas en dieciocho meses, cero víctimas heredadas de la marca que supuestamente sucede, y entre dos y tres veces más portales de VPN expuestos en Chile de los que le tocarían

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-066` |
| Versión | **1.0 — 2026-12-02** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` *(con la excepción expresa del `Anexo B`)* |
| Tipo | Perfil de operación de extorsión + prueba de linaje + método |
| Actor | **`GLOBAL GROUP`**, también **`GLOBAL`** y, en los agregadores, la marca `global`. Promocionada en un foro criminal por un actor con alias de tres símbolos monetarios |
| Lo que la distingue | **Es el primer caso de esta cartera en que la prueba de linaje propia CONTRADICE al consenso de proveedor**, y lo hace en los dos ejes a la vez: catálogo disjunto y publicación simultánea |
| Foco regional | **Ninguno declarado, y es parte del hallazgo.** Cero víctimas chilenas en dieciocho meses. Seis latinoamericanas de 38, cinco de ellas de 2025. **Pero su vía de entrada apunta a un parque donde Chile está sobrerrepresentado** |
| Horizonte | Estratégico meses · operacional semanas |
| Caducidad | **2027-01-31 (60 días).** Descansa en medición de ventana corta sobre un agregador cuyos campos derivados ya documentó `CTI-2026-062` |
| Origen de los datos | **Medición propia doble:** el histórico completo de reclamaciones de cuatro marcas —`eldorado` 112, `blacklock` 64, `global` 38, `Global Secret Group` 59— cruzado con el método de `CTI-2026-055`; y el censo de portales de acceso remoto expuestos en Chile con tres huellas distintas por familia y control de código de país imposible |
| Relación con otros informes | **Es la continuación directa de `CTI-2026-055`**, cuyo método de tres ejes se aplica aquí a un par que aquel informe no midió. Toca `CTI-2026-061` —el cartel que desfiguró el sitio del predecesor— y el eje de acceso remoto de la cartera |
| Paquete legible por máquina | Las tablas `cti:ioc` del Anexo A alimentan `ioc_index.csv`. **El mútex y los patrones de caza llevan tipo `pattern`; las cinco direcciones de sitio de filtración llevan `domain` y sí entran en `ioc_url.txt`, porque son infraestructura del adversario; y los resultados de la prueba de linaje llevan `artefacto` y no entran.** **Los recuentos de aparatos del `Anexo B` no están en el índice en absoluto**: aquel anexo no lleva marcador de extracción, de modo que **la garantía es estructural y no depende del tipo elegido** |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **La etiqueta «Global Ransomware Group» del mapa de actores se resuelve en `global` / GLOBAL GROUP, y no en `Global Secret Group`, y las dos marcas son operaciones distintas por tres pruebas independientes.** No comparten **ni una víctima** —cero de 38 contra 59—, **ni un sitio de filtración** —una dirección de servicio oculto contra cuatro, sin intersección— y **estuvieron activas a la vez**: en la ventana común del 26-07-2026 al 12-09-2026, `global` reclamó 6 víctimas y `Global Secret Group` 46. Valoramos **casi con certeza** *(≥99 %)* que sean operaciones separadas, y **muy probable** *(80–95 %)* que la etiqueta del mapa apunte a `global`, porque es la que tiene literatura de proveedor con ese nombre exacto y la que corresponde a la fecha de alta de junio de 2025. **Confianza: alta.** **Base:** medición propia del 02-12-2026 sobre el histórico completo de las dos marcas; la resolución de la etiqueta es inferencia nuestra sobre la literatura disponible.

**KJ-2.** **La lectura publicada de que GLOBAL GROUP es el cambio de marca de BlackLock NO sobrevive a la prueba que esta cartera ya tenía escrita, y falla en los dos ejes a la vez.** Aplicado el método de tres ejes de `CTI-2026-055` —solapamiento de catálogo, separación temporal y unanimidad de la dirección—, el par `blacklock` / `global` da **cero víctimas comunes de 64 y 38**, y **no hay separación temporal: se solapan dos meses**. `blacklock` publica de mayo a julio de 2025 y `global` de junio a agosto de 2025; en junio de 2025 el primero reclama 9 y el segundo 16. **Es la misma firma que aquel informe usó para refutar la hipótesis de que Lynx fuera el cambio de marca de INC Ransom**: catálogo disjunto y publicación dentro del mismo semestre. Como contraste interno y en los mismos datos, el par `eldorado` / `blacklock` **sí** da la firma de sucesión: 48 víctimas comunes, dirección unánime en el **100 %** de los casos y separación mediana de **183 días**. Valoramos **muy probable** *(80–95 %)* que GLOBAL GROUP no herede el catálogo de BlackLock. **Confianza: alta para la medición, alta para la conclusión acotada al catálogo.** **Base:** medición propia reproducible sobre 273 reclamaciones de tres marcas, con el método publicado en `CTI-2026-055` §O-2 aplicado sin modificación.

**KJ-3.** **Y aquí está el aporte, porque la refutación anterior es más estrecha de lo que parece: lo que hemos refutado es la herencia de catálogo, no la identidad del operador, y nuestro método no distingue las dos cosas.** La afirmación de proveedor no dice que GLOBAL GROUP heredara las víctimas de BlackLock: dice que **el mismo operador** —identificado por un alias de foro, por compartir proveedor de servidores virtuales y por reutilizar un mútex de una familia anterior— **lanzó una marca nueva** después de que un cartel rival desfigurara el sitio de la antigua en marzo de 2025. **Un operador que huye de un sitio desfigurado tiene toda la razón para NO republicar el catálogo viejo**, y tiene toda la razón para solapar las dos marcas mientras una muere y la otra arranca. De modo que **las dos afirmaciones pueden ser verdaderas a la vez**, y el eje de catálogo no las separa. Valoramos **posible** *(40–60 %)* la identidad de operador, que es el grado que permite la evidencia ajena sin muestra propia, y **casi con certeza** *(≥99 %)* que **el método de `CTI-2026-055` mida sucesión de catálogo y no continuidad de operador**, porque este caso lo demuestra por construcción. *Consecuencia de método, y es la que importa:* **un resultado de cero por ciento en aquella prueba refuta una clase de cambio de marca y no todas**, y usarlo para negar la identidad de operador es extender la conclusión más allá de lo que mide el instrumento. Queda en el `Anexo D`. **Confianza: alta para el límite del método, moderada para la identidad de operador.** **Base:** razonamiento sobre la medición propia de `KJ-2` contrastada con literatura de proveedor que no hemos podido verificar con muestra propia.

**KJ-4.** **GLOBAL GROUP es una marca que disparó tres meses y se apagó, y el 84 % de todo lo que ha reclamado en su vida cabe en el verano de 2025.** De sus 38 reclamaciones, **32 son de junio, julio y agosto de 2025** —16, 14 y 2— y después hay **un hueco de doce meses sin una sola entrada**, hasta 4 en agosto de 2026 y 2 en septiembre de 2026. La última es del **12-09-2026**, hace casi tres meses. Valoramos **probable** *(55–80 %)* que la operación esté inactiva o en mínimos y **poco probable** *(20–45 %)* que el tramo de agosto de 2026 sea el reinicio de una campaña sostenida, porque duró dos meses y volvió a parar. *Y la salvedad que esta cartera se debe a sí misma:* **el silencio en un agregador no es inactividad del adversario**, que es el quinto error de medición del expediente `CTI-2026-045` y la lección que `O-7` de aquel informe fijó. Lo que medimos es ausencia de publicación, no ausencia de operación. **Confianza: moderada.** **Base:** medición propia del histórico completo; la interpretación del hueco es inferencia nuestra y está expresamente acotada por la salvedad.

**KJ-5.** **La relevancia chilena de esta operación es cero por víctima y es real por vector, y conviene no confundir las dos cosas porque llevan a decisiones opuestas.** En dieciocho meses y 38 reclamaciones **no hay una sola víctima chilena**. Las seis latinoamericanas son dos brasileñas, dos mexicanas, una guatemalteca y una uruguaya, y **cinco de las seis son de 2025**; la única de 2026 es uruguaya, del 28-08. El 15,8 % regional que esa cifra produce **sería la segunda proporción más alta de esta cartera**, sólo por detrás del 20,2 % de LockBit 5.0, y **presentarlo así sería engañoso**: descansa en seis entradas repartidas en cuatro países, con `n`=38. Valoramos **muy probable** *(80–95 %)* que esta operación no haya seleccionado objetivos chilenos hasta la fecha, y **poco probable** *(20–45 %)* que la proporción regional medida signifique algo sobre su intención. *Consecuencia:* no justifica una acción específica por victimología, y sí la justifica por vía de entrada (`KJ-6`). **Confianza: alta para el recuento, alta para la salvedad sobre su significado.** **Base:** medición propia; la regla que obliga a desconfiar de la proporción es la de `cti-recuentos-no-son-medidas` aplicada a `n` pequeño.

**KJ-6.** **Y el vector sí llega: Chile tiene entre dos y tres veces más portales de acceso remoto expuestos de los que le corresponderían por su peso en la red, y son exactamente las dos familias que esta operación fuerza por diccionario.** La literatura de proveedor describe el acceso inicial como **compra a intermediarios más fuerza bruta propia contra concentradores de VPN de Fortinet, Palo Alto y Cisco**, y contra portales de correo web y de escritorio remoto. Medición propia del 02-12-2026 con control publicado: la línea base de Chile en la red es el **0,330 %** del parque mundial de un servicio ubicuo; los portales de VPN de Fortinet en Chile son el **0,954 %** del parque mundial por la huella de ruta de acceso y el **0,763 %** por la del icono, es decir **2,3 a 2,9 veces la línea base**; y los de Palo Alto el **0,647 %**, **2,0 veces**. Valoramos **muy probable** *(80–95 %)* que la sobrerrepresentación sea real y no artefacto del instrumento, porque aparece en dos huellas independientes de la misma familia y el control del código de país imposible devuelve **cero** en las nueve consultas. *Y la acotación, que es grande:* **esto mide superficie, no compromiso**, y la superficie es de terceros legítimos. **Confianza: alta para la medición, moderada para la lectura de riesgo.** **Base:** medición propia reproducible con la consulta y el control escritos en el `Anexo B`; la caracterización del vector es de literatura de proveedor, sin muestra propia.

**KJ-7.** **El indicador duradero de esta operación no identifica a esta operación, y publicarlo sin esa advertencia produciría atribuciones erróneas.** El artefacto más citado del linaje es un **mútex de nombre fijo** que la literatura documenta reutilizado desde una familia anterior. Es el indicador más barato y más estable que tiene este expediente —no caduca con una dirección, se observa en memoria o en creación de proceso, y no requiere la cadena de suministro de un feed—, **pero pertenece a la familia de código y no a la marca**. Valoramos **casi con certeza** *(≥99 %)* que una coincidencia por ese mútex establezca el linaje y **no** la marca, porque la propia literatura que lo publica lo presenta como prueba de código heredado entre al menos dos marcas distintas. *Consecuencia operativa:* **úsese para detectar y nunca para atribuir.** Quien encuentre el mútex ha encontrado la familia; decir cuál de las marcas es requiere el sitio de filtración, la nota de rescate o el canal de negociación. **Confianza: alta.** **Base:** literatura de proveedor concordante en tres publicaciones independientes; esta cartera **no tiene muestra propia** y no ha verificado la cadena en un binario.

**KJ-8.** **Y el error de medición de este informe, publicado como los cinco anteriores: el censo de portales de VPN varía por un factor de 3,5 según la huella que se use, y para una de las tres familias no converge en absoluto.** En Chile, «Fortinet» da **4.305** dispositivos con cualquier servicio expuesto, **3.512** por la ruta del portal de acceso y **1.004** por el icono del portal: el mismo concepto, tres cifras, **×4,3 entre los extremos**. Para Cisco las tres huellas dan **215**, **21** y **17**, con denominadores mundiales de 25.109, 290.901 y 332.925 que son mutuamente incompatibles: **la huella de ruta y la de título están captando algo que no es un concentrador de VPN**. Valoramos **casi con certeza** *(≥99 %)* que no exista un número único de «portales de VPN expuestos en Chile» obtenible de este instrumento, y **muy probable** *(80–95 %)* que las cifras de Cisco no sean utilizables. *Consecuencia, y repite la decisión de `CTI-2026-065`:* **la columna de Cisco se publica en blanco**, con las tres cifras divergentes consignadas, antes que rellenarla con un método que el control no sostiene. Es el **sexto** error de medición consignado por esta cartera y el segundo sobre el mismo instrumento. **Confianza: alta.** **Base:** medición propia con nueve consultas y tres controles, todas escritas en el `Anexo B` para que cualquiera las repita.

---

## 2. Resumen ejecutivo

Este expediente empieza por una tarea de desambiguación y acaba corrigiendo al
consenso publicado sobre el actor, con los datos que esta cartera ya tenía.

**La desambiguación.** Un mapa comercial de actores sitúa una marca llamada
«Global Ransomware Group» entre los quinientos veintisiete puntos que grafica.
En los agregadores públicos hay **dos** candidatos con ese nombre y nadie los
separa: `global`, de alta en junio de 2025, y `Global Secret Group`, de alta en
julio de 2026. Se separan en una tarde y de forma concluyente: **cero víctimas
comunes, cero infraestructura común y actividad simultánea** (§O-1). La etiqueta
del mapa es `global`, que es la que tiene literatura con ese nombre exacto.

**La corrección.** La lectura publicada de `global` es que es **el cambio de
marca de BlackLock**, que a su vez era el de Eldorado. Esta cartera tiene desde
`CTI-2026-055` un método de tres ejes para decidir esa clase de pregunta, y lo
aplicamos sin modificarlo. El resultado es que **la cadena se rompe en el último
eslabón**: `eldorado` → `blacklock` da la firma de sucesión con libro de texto
—48 víctimas comunes, dirección unánime, 183 días—, y `blacklock` → `global` da
**cero víctimas comunes y dos meses de solapamiento** (§O-2). Es la misma firma
con la que aquel informe refutó una hipótesis de proveedor sobre otro par.

**Pero la corrección es más estrecha de lo que parece, y eso es lo que más vale
del informe.** Lo que hemos medido es la herencia del catálogo. Lo que la
literatura afirma es la **continuidad del operador**, apoyada en un alias de
foro, en un proveedor de alojamiento compartido y en un mútex reutilizado. Un
operador que abandona un sitio de filtración desfigurado por un cartel rival
**no tiene ningún motivo para republicar las víctimas viejas**, y sí tiene
motivos para solapar las marcas mientras una se apaga. **Las dos afirmaciones
son compatibles**, y nuestro instrumento no las distingue. La consecuencia
—que un cero en aquella prueba refuta una clase de cambio de marca y no
todas— es el método nuevo de este expediente (`Anexo D`).

**Y la parte que decide qué hacer.** Por victimología, esta operación **no toca
Chile**: cero reclamaciones chilenas en dieciocho meses, y las seis
latinoamericanas son casi todas del verano de 2025. El 15,8 % regional que sale
de esas seis entradas sería la segunda proporción más alta de la cartera, y
decirlo sin la salvedad sería un error de los que esta cartera ya tiene
catalogados. Por **vía de entrada**, en cambio, sí toca: el acceso inicial
descrito es la fuerza bruta contra concentradores de VPN de tres fabricantes, y
la medición propia encuentra a Chile **entre 2,0 y 2,9 veces sobrerrepresentado**
en las dos familias medibles, con el control limpio (§X-1). Esa es la lectura
útil: **la decisión no se toma por quién ha sido víctima, se toma por qué hay
expuesto.**

---

## 3. Alcance, fuentes y limitaciones

### 3.1 Qué se midió, y con qué

**Dos mediciones propias, ninguna de ellas sobre telemetría de la organización
emisora.**

La primera es el **histórico completo de reclamaciones** de cuatro marcas en un
agregador público de sitios de filtración, consultado el 02-12-2026 a través de
la herramienta de vigilancia de esta cartera, que **respeta la caché de treinta
minutos que la fuente declara condición de uso**. Son 112 registros de
`eldorado`, 64 de `blacklock`, 38 de `global` y 59 de `Global Secret Group`:
**273 reclamaciones**. Sobre ellas se aplicó el método de tres ejes de
`CTI-2026-055` sin modificarlo.

La segunda es el **censo de portales de acceso remoto expuestos**, con un
buscador de dispositivos, usando el contador agregado y **nunca el listado de
direcciones**: nueve consultas de familia por tres variantes de huella, más tres
consultas de control. Las cifras son agregados de país; **este informe no
contiene ni una dirección de tercero**.

### 3.2 Las cuatro limitaciones, por orden de gravedad

1. **No hay muestra propia del binario.** Todo lo que este expediente dice del
   cifrador, del mútex, del lenguaje de implementación y del vector de acceso
   viene de **literatura de proveedor**, y está marcado como tal en cada juicio.
   No hemos ejecutado, desensamblado ni detonado nada. **`KJ-7` en particular
   descansa íntegramente en terceros**, y lo dice.
2. **Las fechas del agregador son derivadas**, como `CTI-2026-062` midió para
   esta misma fuente: el campo de fecha de ataque no es observación
   independiente. Por eso toda la cronología de este informe usa la fecha de
   **descubrimiento**, que es lo que el agregador sí observa, y por eso los
   cálculos de separación temporal del `Anexo C` están hechos sobre ese campo y
   no sobre el otro.
3. **El catálogo de `global` es pobre en metadatos.** De sus 38 registros,
   **34 no traen enlace de reclamación** y **ninguno trae tamaño de datos
   declarado**. Eso no invalida el recuento de víctimas, que es el campo que
   usamos, pero sí impide cualquier lectura sobre volumen de exfiltración y
   debilita la verificación de que la reclamación existiera en el sitio.
4. **El censo de aparatos mide superficie, no compromiso, y no converge para
   una de las tres familias.** Está en `KJ-8` y en el `Anexo B`.

### 3.3 Fuentes y su grado

<!-- cti:cards -->

| Fuente | Qué aporta | Grado |
|---|---|---|
| **Medición propia sobre agregador público** | Las 273 reclamaciones, los tres ejes, la cronología y el recuento regional | **A2** para el dato recogido; **B2** para la interpretación |
| **Medición propia con buscador de dispositivos** | El censo de portales y la línea base de Chile, con control | **A2** para el recuento; **B3** para la lectura de riesgo |
| **Literatura de proveedor de seguridad** *(cuatro publicaciones independientes)* | Alias de foro, linaje, mútex, lenguaje del cifrador, vector de acceso inicial | **B2**, y **C3** para lo que sólo aparece en una |
| **Cobertura de agregadores automáticos de sitios de filtración** | Nada que valga como corroboración: **repiten el sitio de filtración que ya leemos** | **D4**, y ver `KJ-1` y §O-1.3 |
| **`CTI-2026-055`** | El método de tres ejes, aplicado sin modificación | Interno, **A1** |

### 3.4 La regla de higiene de este informe

**Los recuentos de aparatos expuestos del `Anexo B` son redes de terceros
legítimos.** Son hospitales, universidades, ayuntamientos y empresas con un
concentrador de VPN publicado, que es exactamente lo que se espera de un
concentrador de VPN. Llevan tipo `artefacto` y `pattern`, **no entran en los
agregados planos de indicadores** y **no deben bloquearse en ningún caso**. La
decisión es la misma que `CTI-2026-065` tomó con los autómatas industriales
censados y por la misma razón: **lo censado es la víctima potencial**, no el
adversario.

### 3.5 Veredictos sobre lo que se afirma por ahí

| # | Afirmación de terceros | Veredicto de este informe |
|---|---|---|
| 1 | «Global Ransomware Group» es una operación | **AMBIGUO, y resuelto.** Hay dos marcas con ese nombre. Son operaciones distintas por tres pruebas (`KJ-1`) |
| 2 | GLOBAL GROUP es el cambio de marca de BlackLock | **REFUTADO EN EL EJE DE CATÁLOGO.** Cero víctimas comunes de 64 y 38, y dos meses de publicación simultánea (`KJ-2`) |
| 3 | …y por tanto el mismo operador | **NO REFUTADO, y nuestro método no lo mide.** Compatible con lo anterior; queda en **posible** *(40–60 %)* (`KJ-3`) |
| 4 | BlackLock es el cambio de marca de Eldorado | **CORROBORADO con medición propia.** 48 comunes, dirección 100 %, 183 días. Concuerda con `CTI-2026-055` |
| 5 | La operación está activa | **DUDOSO.** Última reclamación el 12-09-2026; hueco de doce meses antes de eso (`KJ-4`), **con la salvedad de que silencio no es inactividad** |
| 6 | El mútex identifica a GLOBAL GROUP | **FALSO.** Identifica al linaje. Detectar sí, atribuir no (`KJ-7`) |
| 7 | La operación usa negociación asistida por modelo de lenguaje y panel móvil para afiliados | **NO VERIFICADO.** Lo afirman varias publicaciones, todas aparentemente desde la misma observación del anuncio en el foro. **No hemos visto el panel** |
| 8 | `Global Secret Group` tiene análisis publicado | **FALSO.** Lo que hay son agregadores que reescriben el sitio de filtración (§O-1.3) |
| 9 | El vector de acceso inicial es la fuerza bruta contra VPN | **PROBABLE y no verificado por nosotros.** Es literatura de proveedor concordante; **lo que sí medimos es la superficie que ese vector encontraría en Chile** (`KJ-6`) |

---

# NIVEL ESTRATÉGICO

## E-1. Por qué este informe existe, y por qué empieza por una tarea aburrida

Este expediente nació de un cruce rutinario: una lista de nombres leída de un
mapa comercial de actores, contrastada con los cincuenta y dos informes de esta
cartera para ver qué faltaba. De los trece nombres que no tenían expediente
propio, éste quedó en segundo lugar por relevancia regional estimada, con un
**15,8 % latinoamericano** que habría sido la segunda proporción más alta del
conjunto.

**Esa estimación era correcta como aritmética y engañosa como inteligencia**, y
descubrir por qué ha resultado ser la mitad del valor del informe. El 15,8 %
son **seis entradas** sobre treinta y ocho, repartidas en cuatro países, cinco
de ellas de hace quince meses, **y ninguna chilena**. La cartera ya tiene
escrita la regla que lo advierte —los recuentos de un sitio de filtración no son
medidas— y aun así el orden de prioridad se construyó con la proporción. **La
contramedida no es desconfiar de la cifra, es mirar el denominador antes de
ordenar.**

Lo que sí justifica el expediente apareció después, y por dos caminos distintos:
la operación permitía **probar el método de linaje de la propia cartera contra
un caso que el consenso publicado ya había decidido**, y su vía de entrada
apuntaba a un parque que sí se puede medir en Chile.

## E-2. La decisión que este informe pide, en una frase

**Dejar de ordenar la prioridad por proporción de víctimas regionales cuando el
denominador es menor que cincuenta, y empezar a ordenarla por coincidencia entre
el vector de acceso declarado del actor y la superficie medida localmente.**

Para este actor concreto, las dos lecturas dan respuestas opuestas: por
victimología no merece ninguna acción específica, y por vector merece exactamente
la misma acción que ya piden otros tres expedientes de esta cartera. **Cuando dos
métodos de priorización discrepan tanto, el que gana debe ser el que se puede
medir en casa.**

## E-3. Lo que el caso dice del ecosistema de marcas de extorsión

**Tres marcas en veintisiete meses, y la tercera no hereda.** La secuencia
medida es `eldorado` de junio de 2024 a enero de 2025, `blacklock` de mayo a
julio de 2025 y `global` de junio de 2025 a septiembre de 2026, con el hueco de
doce meses en medio. Los dos primeros saltos son distintos entre sí, y la
diferencia es instructiva:

- **`eldorado` → `blacklock` es una migración ordenada.** Hay cuatro meses de
  silencio entre el final de uno y el principio del otro, y el catálogo viaja
  entero: 48 víctimas aparecen en los dos sitios, siempre en ese orden.
  **El operador se llevó el libro de clientes.**
- **`blacklock` → `global` es una huida.** No hay silencio, hay solapamiento; y
  no hay catálogo, hay un comienzo en blanco. Si la literatura acierta y el
  operador es el mismo, **lo que esta medición retrata no es un cambio de marca
  sino un abandono**: se levanta una marca nueva mientras la vieja todavía
  publica, y no se toca nada de lo anterior.

**La hipótesis que explica las dos cosas, y que no podemos verificar**, es la
que la literatura cuenta: el sitio de la segunda marca fue **desfigurado por un
cartel rival en marzo de 2025**, y ese cartel tiene expediente propio en esta
cartera (`CTI-2026-061`). Un catálogo publicado en un sitio que el adversario
controló es un catálogo quemado: republicarlo invitaría a que lo volvieran a
desfigurar, y lo que importa comercialmente a una operación de extorsión no es
la lista de víctimas pasadas, **es la confianza de los afiliados**.

*Y el valor para esta cartera:* **la presión entre operaciones criminales produce
discontinuidades que se confunden con operaciones nuevas.** Quien contara marcas
contaría tres actores donde puede haber uno; quien contara catálogos contaría
dos linajes donde puede haber uno. **Ninguno de los dos recuentos es el número
de adversarios.**

## E-4. Qué significa que la literatura y la medición discrepen

Esta cartera ha tenido seis ocasiones en que su propia medición corrigió una
afirmación publicada, y **todas menos ésta eran correcciones de hecho**: una
dirección declarada retirada que no lo estaba, una técnica declarada viva que
estaba revocada, un recuento inflado. Ésta es de otra clase. **Aquí la
afirmación publicada y la medición propia no se contradicen: miden cosas
distintas y una de las dos está mal etiquetada.**

La palabra «rebranding» se usa en la literatura abierta para al menos tres cosas
que no son la misma:

| Lo que se quiere decir | Qué lo evidencia | Qué prueba lo detecta |
|---|---|---|
| **El mismo expediente indexado dos veces** | Catálogo casi idéntico, separación de cero días, dirección al azar | Eje 1 y 2 de `CTI-2026-055` |
| **El mismo catálogo republicado bajo otro nombre** | Catálogo alto, separación consistente, dirección unánime | Los tres ejes juntos |
| **El mismo operador levantando una marca nueva** | Alias de foro, infraestructura compartida, código reutilizado | **Ninguna de las tres.** Requiere muestra, foro o infraestructura |

**El tercer sentido es el que la literatura usa para este actor, y es el único
que nuestro instrumento no puede ni confirmar ni refutar.** De modo que el
desacuerdo aparente se disuelve en cuanto se nombra bien lo que cada parte mide,
y lo que queda es un requisito de colección concreto (`I-2`) en vez de una
polémica.

## E-5. Decisiones que este informe pide

| # | Decisión | A quién | Por qué ahora |
|---|---|---|---|
| **E-5.1** | **Inventariar los concentradores de VPN propios y de proveedores, por fabricante y versión** | TI y seguridad | Es la superficie que el vector declarado de este actor y de otros tres expedientes busca, y en Chile está sobrerrepresentada **2,0 a 2,9 veces** (`KJ-6`) |
| **E-5.2** | **Exigir segundo factor resistente a la fuerza bruta en todo portal de acceso remoto, y bloqueo por intentos** | TI | La fuerza bruta contra portales es el vector descrito. **Un segundo factor por mensaje de texto no basta contra el relleno de credenciales, pero sí contra el diccionario** |
| **E-5.3** | **Cazar el mútex del `Anexo A` en memoria y en creación de proceso, y NO atribuir con el resultado** | Detección | Es el indicador más duradero del expediente y el más fácil de malinterpretar (`KJ-7`) |
| **E-5.4** | **Corregir el criterio de priorización de la cartera: proporción regional sólo con denominador ≥ 50** | Célula CTI | Este informe es la prueba de que el criterio anterior ordenó mal (§E-1) |
| **E-5.5** | **No tratar a `global` y `Global Secret Group` como la misma entidad en ninguna lista ni tablero** | Quien consuma esta cartera | Comparten nombre y no comparten nada más (`KJ-1`) |

> **Y una decisión que NO se pide, para que no se gaste esfuerzo:** **bloquear
> por país, por sistema autónomo o por rango de los aparatos del `Anexo B`.** Lo
> censado son víctimas potenciales en redes legítimas. La medida contra este
> vector es la autenticación y el inventario, **no la lista de bloqueo**.

---

# NIVEL OPERACIONAL

## O-1. La desambiguación, que era el trabajo previo y resultó concluyente

### O-1.1 El problema

La etiqueta del mapa decía «Global Ransomware Group». En el agregador hay dos
marcas compatibles con ese nombre, y el inventario diario de esta cartera las
lista como dos entradas sin relación declarada:

| Marca | Alta | Víctimas históricas | Sitios | ¿Descripción en la fuente? |
|---|---|---|---|---|
| `global` | **2025-06-04** | **38** | 5 | sí |
| `Global Secret Group` | **2026-07-26** | **59** | 6 | **no** |

**Y hay una trampa de recuento que conviene consignar.** El parte de vigilancia
del 01-12-2026 atribuye a `global` **6 víctimas**, no 38. Las dos cifras son
correctas: el parte cuenta el año consultado y el histórico cuenta la vida
entera de la marca. **Las seis del parte son precisamente las de agosto y
septiembre de 2026**, y el expediente de prioridad que ordenó los trece nombres
usó el histórico. Es un recordatorio de que **una cifra de víctimas sin ventana
declarada no significa nada**, y de que esta cartera tiene los dos números
disponibles y puede confundirlos.

### O-1.2 Las tres pruebas, y por qué no hace falta una cuarta

**Primera: el catálogo.** Normalizados los nombres de víctima —minúsculas, sin
sufijos societarios, sin signos—, las 38 de `global` y las 59 de
`Global Secret Group` dan **cero intersección**. No una baja, no una dudosa:
cero.

**Segunda: la infraestructura de publicación.** Los enlaces de reclamación dan
**una** dirección de servicio oculto para `global` y **cuatro** para
`Global Secret Group`, **sin ninguna en común**. Son dos infraestructuras de
filtración distintas.

**Tercera, y es la que cierra: la simultaneidad.** En la ventana común
—del 26-07-2026, alta de la segunda, al 12-09-2026, última de la primera—
**`global` reclamó 6 víctimas y `Global Secret Group` 46**. Estuvieron activas
al mismo tiempo, cada una en su sitio, sin compartir una entrada.

**Con catálogo disjunto, infraestructura disjunta y actividad concurrente, la
hipótesis de que sean la misma operación no tiene ningún apoyo que examinar.**
Valorado en `KJ-1` como casi con certeza, que es el grado que corresponde a tres
pruebas independientes concordantes.

### O-1.3 Y una advertencia sobre lo que parece literatura y no lo es

Al buscar análisis de `Global Secret Group` aparecen varias páginas con aspecto
de informe: fichas de víctima, recuentos de ficheros y carpetas exfiltrados,
«reglas de detección», sectores afectados. **Ninguna es una fuente
independiente.** Son agregadores automáticos que **reescriben el propio sitio de
filtración** —el mismo que ya lee el agregador que medimos—, y las cifras de
volumen que publican son **la reclamación del adversario**, no una comprobación.

Es, conceptualmente, la regla `N6` de la compuerta de enriquecimiento de esta
cartera aplicada a prosa en vez de a indicadores: **una fuente que remite a la
fuente que ya citas no es una segunda fuente.** Por eso el grado de esas páginas
en §3.3 es **D4** y por eso el veredicto 8 de §3.5 dice que `Global Secret
Group` **no tiene análisis publicado**, aunque una búsqueda devuelva diez
enlaces.

## O-2. La prueba de linaje: el método de la casa aplicado a un caso que ya estaba decidido

### O-2.1 Qué prueba es, y por qué se usa sin modificarla

`CTI-2026-055` estableció que la pregunta «¿son la misma operación?» se decide
con **tres ejes medibles** y no con el parecido de los nombres:

1. **Solapamiento de catálogo**: qué fracción de víctimas comparten, sobre el
   menor de los dos catálogos.
2. **Separación temporal**: la mediana de días entre la aparición de la misma
   víctima en uno y en otro.
3. **Unanimidad de la dirección**: en qué porcentaje de los casos comunes el
   mismo nombre precede siempre al otro.

Y fijó los patrones de referencia: un **expediente duplicado** da catálogo ≥90 %,
separación ~0 días y dirección repartida al azar; un **cambio de marca real** da
catálogo alto, separación consistente y dirección **unánime**; una **reventa** da
sólo una fracción del catálogo con separación larga.

**Se aplica tal cual, sin ajustar ni un umbral**, porque el valor de la prueba
está en que fue calibrada antes de conocer este caso.

### O-2.2 La medición

<!-- cti:table highlight="blacklock → global" -->

| Par | `|A|` | `|B|` | Comunes | % del menor | Separación mediana | Dirección |
|---|---|---|---|---|---|---|
| `eldorado` → `blacklock` | 111 | 64 | **48** | **75 %** | **183,0 d** | **100 %** |
| `blacklock` → `global` | 64 | 38 | **0** | **0 %** | — | — |
| `eldorado` → `global` | 111 | 38 | **0** | **0 %** | — | — |
| `global` → `Global Secret Group` | 38 | 59 | **0** | **0 %** | — | — |
| `blacklock` → `Global Secret Group` | 64 | 59 | **0** | **0 %** | — | — |

**El contraste interno es lo que hace válida la prueba.** La primera fila es el
control positivo y sale con la firma de libro de texto: tres cuartos del
catálogo menor compartidos, **dirección unánime en los 48 casos** y separación
consistente en torno a los seis meses. `CTI-2026-055` midió ese mismo par con un
subconjunto más estrecho y obtuvo 47 de 48, dirección 100 % y −178,7 días;
**nuestros valores absolutos difieren porque el alcance es otro —histórico
completo frente al subconjunto de aquel informe— y los dos ejes que importan
reproducen exactamente.** Que el método reproduzca su propio resultado publicado
sobre datos ampliados es la comprobación de que está bien implementado aquí.

**Y las cuatro filas siguientes son ceros.** `global` no comparte una sola
víctima con ninguna de las dos marcas de las que supuestamente descendería, ni
con la cuarta marca que lleva su nombre.

### O-2.3 El segundo eje, que es el que la literatura no menciona

El cero de catálogo admitiría una explicación benigna: que las dos marcas
estuvieran tan separadas en el tiempo que el catálogo no pudiera viajar. **La
cronología la descarta, y en la dirección contraria.**

<!-- cti:timeline -->

| Mes | `blacklock` | `global` |
|---|---|---|
| 2025-05 | **54** | — |
| 2025-06 | **9** | **16** |
| 2025-07 | **1** | **14** |
| 2025-08 | — | 2 |
| *2025-09 a 2026-07* | — | **— (hueco de doce meses)** |
| 2026-08 | — | 4 |
| 2026-09 | — | 2 |

**Se solapan dos meses enteros.** En junio de 2025 las dos marcas publican, y la
nueva publica **más** que la vieja: 16 contra 9. En julio la vieja publica una
sola entrada y la nueva catorce. **No hay transición, hay relevo con las dos en
el aire.**

`CTI-2026-055` usó exactamente esta configuración —catálogo disjunto más
publicación en el mismo semestre— para refutar la hipótesis de que Lynx fuera el
cambio de marca de INC Ransom. **Aplicada aquí, la misma configuración da el
mismo veredicto en el mismo eje.**

### O-2.4 Lo que esto NO dice, y es la mitad del informe

Hasta aquí el expediente parecería estar corrigiendo a cuatro publicaciones de
proveedor. **No lo está, y decir que sí sería el error que este informe
pretende evitar.**

La afirmación publicada no es «GLOBAL GROUP heredó las víctimas de BlackLock».
Es, textualmente en una de las fuentes y con **confianza media declarada por
ella misma**, que GLOBAL GROUP es un cambio de marca de BlackLock, apoyado en
tres cosas que **ninguno de nuestros tres ejes toca**:

- un **alias en un foro criminal** que promociona las dos ofertas;
- el **mismo proveedor de servidores virtuales** para las dos infraestructuras;
- un **mútex de nombre fijo** reutilizado desde una familia anterior del mismo
  linaje.

**Y la cronología que nosotros medimos encaja mejor con esa historia que con la
nuestra.** Si el sitio de la marca vieja fue desfigurado por un cartel rival en
marzo de 2025 —lo que la literatura afirma y nosotros no podemos verificar—,
entonces entre marzo y mayo el operador tiene un problema de reputación con sus
afiliados, en mayo publica 54 entradas de golpe en un sitio comprometido, en
junio levanta una marca nueva y en julio deja morir la vieja. **Eso produce
exactamente el patrón que medimos: solapamiento de dos meses y catálogo en
blanco.** Un operador que huye no se lleva el libro de clientes; **se lleva los
clientes**.

De modo que la conclusión honesta es doble y hay que decir las dos mitades:

1. **En el eje de catálogo, la sucesión está refutada** y con alta confianza.
2. **En el eje de operador, no está ni confirmada ni refutada por nosotros**, y
   la literatura la sostiene con una confianza que ella misma llama media.

**`KJ-3` la deja en *posible* (40–60 %)**, que es lo que permite evidencia ajena
concordante sin verificación propia, y abre el requisito de colección `I-2`.

## O-3. El hueco de doce meses, y la regla que impide leerlo

De las 38 reclamaciones de `global`, **32 caben en tres meses de 2025** y las
seis restantes en dos de 2026, con un año de silencio total en medio.

La lectura tentadora es que la operación murió en agosto de 2025 y alguien
reactivó la marca un año después. **Esta cartera no puede hacer esa lectura, y
el motivo está escrito en otro expediente suyo.** `CTI-2026-045` documentó, como
el quinto de sus errores de medición, que **la ausencia en un feed no es
retirada**: midió nueve direcciones declaradas caducadas y encontró cinco vivas,
con un certificado emitido después de la supuesta retirada. Y ayer mismo, en su
versión 1.8, confirmó el patrón sobre una dirección nombrada de antemano.

**Aplicado aquí:** lo que el hueco mide es que **nadie publicó entradas nuevas
en ese sitio de filtración durante doce meses**. No mide que la operación
dejara de cifrar, de cobrar o de reclutar. Una operación de extorsión que
negocia bien **no necesita publicar**: el sitio de filtración es la palanca de
presión, y una víctima que paga antes del plazo nunca aparece en él.

De modo que el juicio se queda en **probable** *(55–80 %)* para inactividad o
mínimos, y el hueco entra en el informe **como lo que se midió y no como lo que
sugiere** (`KJ-4`, `G-3`).

## O-4. Victimología: a quién sí y a quién nunca

### O-4.1 El reparto, y el contraste con el linaje

| Marca | n | EE. UU. | % EE. UU. | LatAm | Chile | Sectores principales |
|---|---|---|---|---|---|---|
| `eldorado` | 112 | 71 | **63 %** | 5 | **0** | Servicios profesionales 41, Tecnología 22 |
| `blacklock` | 64 | 38 | **59 %** | 2 | **0** | Manufactura 14, Servicios profesionales 11 |
| **`global`** | **38** | **7** | **18 %** | **6** | **0** | **Salud 10**, Tecnología 7, Manufactura 6 |
| `Global Secret Group` | 59 | 37 | **63 %** | 3 | **0** | Manufactura 10, Tecnología 9, Minorista 8 |

**Hay un tercer eje de divergencia que no habíamos buscado.** `eldorado`,
`blacklock` y `Global Secret Group` concentran entre el 59 % y el 63 % de sus
víctimas en Estados Unidos. **`global` sólo el 18 %**, y su sector dominante es
la salud —10 de 38, el 26 %—, que no es el de ninguna de las otras tres.

Con esto, el par `blacklock` / `global` divergen en **catálogo** (0 %),
**geografía** (59 % contra 18 %) y **sector** (manufactura contra salud). Tres
divergencias independientes. *Y la honestidad obliga a añadir la observación
incómoda:* **la marca cuya geografía SÍ encaja con el linaje es
`Global Secret Group`**, con su 63 % estadounidense — y con ella el catálogo
también da cero. **No construimos ninguna hipótesis sobre eso**, porque una
coincidencia de proporción geográfica con `n`=59 no es evidencia de nada; queda
anotada en `G-4` como lo que es, una observación sin peso que alguien con más
datos podría querer mirar.

### O-4.2 Las seis latinoamericanas, una por una

| País | Fecha | Sector | Qué aporta |
|---|---|---|---|
| **BR** | 2025-06-07 | Servicios profesionales | La primera regional, tres días después del alta de la marca |
| **MX** | 2025-07-26 | Otros | Dos el mismo día, que es el pico de actividad de la marca |
| **MX** | 2025-07-26 | **Salud** | — |
| **GT** | 2025-07-28 | Tecnología | Difusión de contenidos regional |
| **BR** | 2025-08-20 | **Salud** | La última del tramo de 2025 |
| **UY** | 2026-08-28 | Tecnología | **La única de 2026, y la única del tramo reactivado** |

**Cinco de las seis en setenta y cinco días de 2025**, y la sexta catorce meses
después. **Ninguna chilena, ninguna argentina, ninguna peruana, ninguna
colombiana.** Dos de las seis son del sector salud, lo que concuerda con el
sector dominante global de la marca.

*Lo que esto hace con el 15,8 %:* lo convierte en lo que es. **Seis entradas, dos
países con dos cada uno, y una ventana de dos meses y medio hace quince meses.**
No es una orientación regional, es **ruido con la forma de una proporción**
(`KJ-5`).

---

# NIVEL TÁCTICO

## T-1. Cómo entra, según la literatura y con su grado

**Ninguna de las tres cosas de esta sección está verificada por esta cartera.**
Van con el grado que les corresponde y con el nombre de lo que las sostiene.

| Vía | Qué dice la literatura | En cuántas fuentes | Grado |
|---|---|---|---|
| **Compra de acceso a intermediarios** | Los afiliados adquieren el acceso ya hecho, y la operación vende el cifrador y el panel | **cuatro** | **B2** |
| **Fuerza bruta propia contra portales de VPN** | Herramienta dirigida a concentradores de **Fortinet, Palo Alto y Cisco** | **tres**, una de ellas nombrando al vendedor de la herramienta | **B2** |
| **Fuerza bruta contra correo web y escritorio remoto** | Portales de Outlook y de acceso web a escritorio remoto | **dos** | **C3** |

**Lo que sí es nuestro, y es lo único de esta sección que podemos defender, es
el tamaño de la superficie que ese vector encontraría en Chile** (§X-1).

## T-2. Mapa MITRE ATT&CK

**Verificado contra el catálogo Enterprise v20.1, 1.158 técnicas, el
02-12-2026.** La comprobación fue de **estado de revocación** y no sólo de
existencia, que es la lección que `CTI-2026-065` aprendió a la fuerza: un
identificador revocado sigue existiendo en el catálogo con una marca, de modo
que comprobar que existe no detecta nada. **Las quince están vivas**; el control
con un identificador revocado conocido devuelve la marca correctamente.

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Desarrollo de recursos | T1650 | Acquire Access | Literatura: compra de acceso a intermediarios |
| Desarrollo de recursos | T1588.001 | Malware | Literatura: el cifrador se vende a afiliados |
| Acceso inicial | T1133 | External Remote Services | Literatura: portales de VPN como vía de entrada |
| Acceso inicial | T1078 | Valid Accounts | Literatura: credenciales obtenidas por compra o diccionario |
| Acceso a credenciales | T1110 | Brute Force | Literatura: herramienta propia contra concentradores |
| Acceso a credenciales | T1110.001 | Password Guessing | Literatura: diccionario contra portales |
| Ejecución | T1059 | Command and Scripting Interpreter | Literatura: despliegue automatizado en el dominio |
| Movimiento lateral | T1021.001 | Remote Desktop Protocol | Literatura: portales de escritorio remoto como objetivo |
| Descubrimiento | T1083 | File and Directory Discovery | Inferido del comportamiento de cifrado selectivo |
| Sigilo | T1027 | Obfuscated Files or Information | Literatura: cifrador en lenguaje compilado multiplataforma |
| Exfiltración | T1567.002 | Exfiltration to Cloud Storage | **NO VERIFICADO.** Doble extorsión declarada sin detalle del canal |
| Impacto | T1486 | Data Encrypted for Impact | Literatura concordante en cuatro fuentes |
| Impacto | T1489 | Service Stop | Inferido del patrón de la familia |
| Impacto | T1490 | Inhibit System Recovery | Inferido del patrón de la familia |
| Impacto | T1657 | Financial Theft | Sitio de filtración y negociación documentados |

> ⚠ **Cuatro de las quince son inferidas del patrón de la familia y no
> observadas en esta operación**, y están marcadas como tales en la columna de
> base. **Un mapa ATT&CK que no distingue lo observado de lo típico del género
> es una lista de deseos**, y esta cartera ya ha cometido ese error.

## T-3. Lo que haría distinta a esta operación de otras de extorsión

**Casi nada, y conviene decirlo.** Una de las publicaciones de proveedor lo dice
con claridad: la familia **aporta muy pocas capacidades nuevas** y reutiliza las
de las dos familias anteriores del linaje. No hay vulnerabilidad de día cero, no
hay técnica novedosa, no hay evasión sofisticada documentada.

Lo que la literatura presenta como novedad son **dos rasgos de producto, no de
capacidad ofensiva**: negociación asistida por modelo de lenguaje y panel de
control móvil para afiliados. **Los dos están en el veredicto 7 de §3.5 como no
verificados**, y los dos parecen proceder de la lectura del mismo anuncio en el
foro, no de haber visto el panel.

*Y el juicio operativo que sigue de eso:* **si esta operación entra, entra por
la puerta**, y las contramedidas que funcionan son las aburridas: segundo factor
en los portales, bloqueo por intentos, inventario de concentradores y copias de
seguridad fuera de línea. **No hace falta nada específico de este actor.**

---

# NIVEL TÉCNICO

## X-1. La medición propia: qué hay expuesto en Chile de lo que este actor fuerza

### X-1.0 El control primero, porque un recuento sin control no es una medida

`CTI-2026-065` estableció a la fuerza que los contadores de un buscador de
dispositivos **inflan hasta tres órdenes de magnitud** según cómo se consulten,
y que el error no se corrige con un divisor. De modo que aquí el control va
antes del dato y se publica entero.

| Consulta de control | Resultado | Qué demuestra |
|---|---|---|
| Servicio ubicuo, sin filtro de país | **9.820.883** | El universo de referencia |
| El mismo, filtrado a Chile | **32.436** | **La línea base de Chile: 0,330 %** |
| El mismo, con código de país **imposible** | **0** | **El filtro de país discrimina de verdad** y no devuelve coincidencias por azar |

**La línea base es el instrumento de este informe.** No interesa cuántos
aparatos hay en Chile: interesa **si hay más de los que le tocarían** por su
peso en la red medido con el mismo instrumento, el mismo día y con el mismo
filtro.

### X-1.1 El censo, con las tres huellas por familia

| Familia | Huella | Mundo | Chile | Código imposible | % de Chile | Frente a la línea base |
|---|---|---|---|---|---|---|
| **Fortinet** | cualquier servicio del fabricante | 549.410 | **4.305** | 0 | 0,784 % | **×2,4** |
| **Fortinet** | **ruta del portal de acceso** | 368.128 | **3.512** | 0 | **0,954 %** | **×2,9** |
| **Fortinet** | icono del portal | 131.614 | **1.004** | 0 | 0,763 % | **×2,3** |
| **Palo Alto** | título del portal | 41.735 | **270** | 0 | **0,647 %** | **×2,0** |
| **Palo Alto** | título, variante ancha | 41.713 | **270** | 0 | 0,647 % | ×2,0 |
| **Cisco** | producto del aparato | 25.109 | 215 | 0 | 0,856 % | *(ver nota)* |
| **Cisco** | ruta del portal web | 290.901 | 21 | 0 | 0,007 % | *(ver nota)* |
| **Cisco** | título del servicio | 332.925 | 17 | 0 | 0,005 % | *(ver nota)* |
| **Escritorio remoto web** | título del portal | 13.420 | **2** | 0 | 0,015 % | **×0,05** |
| **Correo web Outlook** | título del portal | 74.526 | **279** | 0 | 0,374 % | ×1,1 |

### X-1.2 Lo que la tabla dice

**Primero, y es el hallazgo: Chile está sobrerrepresentado en las dos familias
que se pueden medir, y no un poco.** Los portales de VPN de Fortinet son entre
el 0,763 % y el 0,954 % del parque mundial según la huella, contra una línea base
del 0,330 %: **entre 2,3 y 2,9 veces**. Los de Palo Alto, el 0,647 %: **el doble**.
La sobrerrepresentación **aparece en dos huellas independientes de Fortinet y en
dos de Palo Alto**, lo que es la mejor prueba disponible de que no es artefacto
de una consulta mal escrita.

**Segundo, el contraste interno que le da sentido.** El correo web está **en su
línea base** (×1,1) y el escritorio remoto web está **veinte veces por debajo**
(×0,05). Es decir: **el parque chileno no está sobreexpuesto en general**, está
sobreexpuesto **específicamente en concentradores de VPN**. Si el instrumento
inflara por país, inflaría las cinco familias por igual. No lo hace.

**Tercero, el error de medición, y se publica con las cifras a la vista.**
Para Fortinet el mismo concepto da **4.305, 3.512 y 1.004** según la huella:
**×4,3 entre los extremos**. No hay un número de «portales de VPN de Fortinet
expuestos en Chile»; hay un rango, y el rango es la medida. Para **Cisco el
método no converge**: 215, 21 y 17, con denominadores mundiales de 25.109,
290.901 y 332.925 que no pueden describir la misma población. Las dos últimas
huellas están captando algo que no es un concentrador. **La columna de
comparación de Cisco se deja en blanco a propósito**, que es la misma decisión
que `CTI-2026-065` tomó con cinco columnas, y por la misma razón: **una casilla
vacía es información y una casilla rellenada con un método inválido es daño**
(`KJ-8`, `G-5`).

### X-1.3 Y la acotación, que es grande

**Esto mide superficie, no compromiso, y no mide a este actor.** Un
concentrador de VPN publicado es lo que hace un concentrador de VPN; no hay nada
anómalo en los 4.575 aparatos contados entre las dos familias medibles. **No son
víctimas, no están comprometidos y no hay un solo indicio de que este actor haya
tocado ninguno.**

Lo que la cifra sostiene es más modesto y más útil: **si el vector de acceso
inicial descrito para esta operación es la fuerza bruta contra estos portales,
el parque chileno ofrece entre dos y tres veces más blanco por unidad de
presencia en la red que el promedio mundial.** Eso informa una decisión de
inventario y de segundo factor. **No informa ninguna decisión de bloqueo**, y el
`Anexo B` lo dice con todas las letras.

## X-2. El mútex, y la advertencia que tiene que ir pegada a él

La literatura documenta, concordante en tres publicaciones, que el cifrador de
esta operación **reutiliza un mútex de nombre fijo** procedente de una familia
anterior del mismo linaje. El nombre está en el `Anexo A` con tipo `pattern`.

**Por qué es el mejor indicador de este expediente:**

- **No caduca con una dirección.** Un mútex vive en el binario, y el binario se
  recompila con menos frecuencia que se rota un servidor.
- **Se observa sin análisis de binario.** Basta instrumentar la creación de
  objetos de sincronización o buscar la cadena en memoria y en los eventos de
  creación de proceso.
- **No depende de ningún feed.** No hay cadena de suministro que se rompa, ni
  ventana de siete días que lo deje fuera.

**Y por qué es el más peligroso de los que publicamos:**

> ⚠ **El mútex identifica el LINAJE, no la MARCA.** La propia literatura que lo
> publica lo presenta como prueba de que **al menos dos marcas distintas
> comparten código**. De modo que una coincidencia dice «esta familia» y **no
> dice «GLOBAL GROUP»**. Quien cace por el mútex y escriba el nombre de la marca
> en el informe de incidente estará **atribuyendo por código heredado**, que es
> exactamente el error que `CTI-2026-026` `KJ-5` describe como atribución
> encadenada. **Para nombrar la marca hacen falta el sitio de filtración, la
> nota de rescate o el canal de negociación** (`KJ-7`, `E-5.3`).

## X-3. Lógica de detección

| # | Qué detecta | Dónde | Falsos positivos esperados |
|---|---|---|---|
| **X-3.1** | **Creación del objeto de sincronización con el nombre del `Anexo A`** | Vigilancia de extremo | Prácticamente ninguno: el nombre es arbitrario y largo |
| **X-3.2** | **Autenticaciones fallidas contra el portal de VPN por encima de umbral, agrupadas por origen en ventana de 10 minutos** | Registro del concentrador | **Altos.** Un usuario que olvida la contraseña produce el mismo patrón a pequeña escala. El umbral hay que calibrarlo en casa |
| **X-3.3** | **Autenticación exitosa en portal de VPN desde país o sistema autónomo sin precedente para esa cuenta** | Registro + geolocalización | Medios. Los viajes y las redes privadas de consumo lo disparan |
| **X-3.4** | **Cifrado masivo con extensión uniforme y nota de rescate en cada directorio** | Servidor de ficheros | Bajos, y **demasiado tarde para servir de algo** |
| **X-3.5** | **Detención de servicios de copia de seguridad y borrado de instantáneas de volumen** | Extremo y servidor | Bajos. Es el precursor inmediato del cifrado y **la última ventana útil** |

> **Sobre `X-3.4`, que es el que más se implementa y el que menos vale:**
> detectar el cifrado es detectar el final. Esta cartera lo consigna en varios
> expedientes y conviene repetirlo: **la ventana que importa es `X-3.5` y la que
> de verdad decide es `X-3.2`.**

## X-4. Mitigaciones

| # | Medida | Dónde | Coste | Contra qué |
|---|---|---|---|---|
| **X-4.1** | **Segundo factor en todo portal de acceso remoto, resistente a diccionario** | Concentrador de VPN | Medio | **El vector declarado.** Es la medida que anula la fuerza bruta |
| **X-4.2** | **Bloqueo progresivo por intentos fallidos, por cuenta y por origen** | Concentrador | Bajo | La fuerza bruta, y produce la señal de `X-3.2` |
| **X-4.3** | **Inventario de concentradores por fabricante y versión, con dueño asignado** | TI | Bajo | **Es el requisito previo de todo lo demás.** No se puede proteger lo que no se sabe que está publicado |
| **X-4.4** | **Restricción del portal de administración a red de gestión, nunca a la red pública** | Borde | Bajo | Reduce la superficie sin tocar el servicio de VPN de usuario |
| **X-4.5** | **Copias de seguridad fuera de línea con restauración probada** | Infraestructura | Alto | **El impacto.** Es lo único que convierte un cifrado en una interrupción en vez de en una extorsión |
| **X-4.6** | **Caza del mútex de `X-3.1`, con la advertencia de `X-2` escrita en el procedimiento** | Detección | Bajo | La familia, antes del cifrado |

> **Y dos medidas que NO sirven contra este actor, consignadas para que no se
> gaste esfuerzo:** **bloquear por reputación de dirección** —la operación compra
> accesos y entra con credenciales válidas desde donde sea— y **bloquear los
> rangos del `Anexo B`**, que son redes de terceros legítimos y en ningún caso
> infraestructura del adversario.

---

## 14. Brechas de inteligencia y requisitos de colección

| # | Brecha | Por qué importa | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | **Sin muestra propia del cifrador** | Todo el nivel técnico descansa en literatura ajena, incluido el mútex de `KJ-7` | Obtener una muestra del linaje y verificar la cadena del mútex en el binario | **1** |
| **G-2** | **La identidad de operador entre las tres marcas no está verificada por nosotros** | Es la mitad de `KJ-3` y lo que decide si son uno o tres adversarios | **Lo que nuestro método NO puede hacer.** Requiere el foro, el proveedor de alojamiento o el binario (`I-2`) | **1** |
| **G-3** | **No sabemos si el hueco de doce meses es inactividad o silencio de publicación** | `KJ-4` depende de ello, y la cartera ya se equivocó una vez leyendo ausencia como retirada | Vigilancia del sitio de filtración, no del agregado; y el canal de negociación si apareciera | **2** |
| **G-4** | **La coincidencia geográfica de `Global Secret Group` con el linaje queda sin explicar** | **Probablemente no significa nada**, y por eso es brecha y no hipótesis: no tenemos con qué descartarla ni con qué sostenerla | Más datos de la cuarta marca, que hoy sólo tiene cuatro meses de histórico | **3** |
| **G-5** | **El censo de Cisco no converge** | Deja sin medir una de las tres familias del vector declarado | Huella de concentrador de Cisco validada contra un aparato conocido, en vez de por título o ruta | **2** |
| **G-6** | **La negociación asistida por modelo de lenguaje y el panel móvil no están verificados** | Es lo único que la literatura presenta como novedad de esta operación | Captura del panel, o del anuncio del foro con fecha | **3** |
| **G-7** | **Los 34 registros sin enlace de reclamación no se han verificado contra el sitio** | Debilita la comprobación de que esas reclamaciones existieran | Revisión del sitio de filtración o de su archivo | **3** |

**Disparadores de reevaluación.**
`I-1`: **que aparezca una víctima chilena**, lo que convertiría `KJ-5` de cero
medido en primer caso y obligaría a reordenar la prioridad.
`I-2` **(el más importante)**: **cualquier evidencia de foro, de infraestructura
compartida o de binario que ate `blacklock` y `global` al mismo operador**, lo
que resolvería `G-2` y movería `KJ-3` de *posible* a uno de los dos extremos.
**Nótese que una víctima común NO es lo que hace falta**: ya sabemos que no
existe, y `KJ-3` explica por qué su ausencia no decide nada.
`I-3`: **reclamaciones nuevas después del 12-09-2026**, que resolverían `G-3` en
favor de la operación activa.
`I-4`: **una muestra del cifrador en una fuente pública de intercambio**, que
cerraría `G-1` y permitiría verificar el mútex en vez de citarlo.
`I-5`: **aparición de `global` o del linaje en un aviso oficial o una
designación de sanciones**, que elevaría el grado de toda la atribución.
`I-6`: **que el censo de portales de Fortinet en Chile baje de las mil
unidades por la huella del icono**, lo que indicaría una campaña de
actualización o de retirada del parque y permitiría medir si las decisiones de
`E-5.1` se están aplicando. **Es el único disparador de este informe que mide
nuestra propia respuesta y no la del adversario.**

---

# ANEXOS

## Anexo A. Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| pattern | `Global\Fxo16jmdgujs437` | **Mútex de nombre fijo del cifrador**, reutilizado desde una familia anterior del linaje según tres publicaciones concordantes. **El indicador más duradero del expediente y el más fácil de malinterpretar: identifica el LINAJE y no la marca** (`KJ-7`, `X-2`). Esta cartera **no tiene muestra propia** y no ha verificado la cadena en un binario | **Moderada** como indicador del linaje; **nula** como indicador de la marca | **Sin caducidad por dirección**; revisar si aparece análisis que lo contradiga | **Detección y caza. NUNCA atribución de marca** |
| domain | `vg6xwkmfyirv3l6qtqus7jykcuvgx6imegb73hqny2avxccnmqt5m2id.onion` | **Único sitio de filtración de `global`** observado en los enlaces de reclamación, presente en 4 de sus 38 registros. **Es una de las tres pruebas de la desambiguación de `KJ-1`**: no coincide con ninguno de los cuatro de `Global Secret Group` | Alta como observación del agregador | Volátil: 30 días | **Vigilancia del propio nombre.** No es bloqueable por resolución de nombres ordinaria |
| domain | `3u2h3ingiz45yyiplgbuflp6jex4xd2wtubvgjdg44nlgllrjv6qxxid.onion` | Sitio de filtración de **`Global Secret Group`**, que es **otra operación** (`KJ-1`). Se publica para que nadie lo confunda con el de arriba | Alta como observación del agregador | Volátil: 30 días | Vigilancia del propio nombre |
| domain | `b5gozwifyvy5bhys3bsiq5tedhpot345udggjyb54fsjd2m7nteftkad.onion` | Sitio de filtración de **`Global Secret Group`** | Alta como observación del agregador | Volátil: 30 días | Vigilancia del propio nombre |
| domain | `ee2iit5piqlarwz3kxm6ctkpbpt2olsxadq7lclqwnhlzaafamfbpiid.onion` | Sitio de filtración de **`Global Secret Group`** | Alta como observación del agregador | Volátil: 30 días | Vigilancia del propio nombre |
| domain | `o5lsqyar7ox25z734k6zaxt2vf7bsyi4q5rturi5iyxzqo3ica7bjsad.onion` | Sitio de filtración de **`Global Secret Group`** | Alta como observación del agregador | Volátil: 30 días | Vigilancia del propio nombre |
| pattern | **Autenticaciones fallidas contra portal de VPN agrupadas por origen, umbral calibrado en casa, ventana de 10 minutos** | El patrón del vector de acceso declarado (`X-3.2`). **Falsos positivos altos por diseño**: un usuario que olvida la contraseña produce la misma forma a pequeña escala | Moderada | Estructural | Detección, con umbral propio |
| pattern | **Autenticación exitosa en portal de VPN desde sistema autónomo sin precedente para la cuenta** | El patrón del acceso con credencial comprada o forzada (`X-3.3`) | Moderada | Estructural | Detección |
| pattern | **Detención de servicios de copia de seguridad seguida de borrado de instantáneas de volumen** | Precursor inmediato del cifrado y **última ventana útil** (`X-3.5`) | Alta como patrón del género; **no específico de este actor** | Estructural | Detección y respuesta automática |
| artefacto | **`eldorado` → `blacklock`: 48 comunes, dirección 100 %, 183 días** | **Sucesión de catálogo CORROBORADA** con medición propia, concordante con `CTI-2026-055`. Tratar como un actor en el tiempo | Alta | Sin caducidad | **Fusionar los dos expedientes en los recuentos** |
| artefacto | **`blacklock` → `global`: 0 comunes de 64 y 38, solapamiento de 2 meses** | **Sucesión de catálogo REFUTADA** (`KJ-2`). **NO refuta la identidad de operador** (`KJ-3`) | Alta para la medición | Sin caducidad | **NO fusionar los expedientes.** Contar como dos catálogos |
| artefacto | **`global` vs `Global Secret Group`: 0 comunes, 0 sitios comunes, actividad simultánea** | **Operaciones distintas** (`KJ-1`) | Alta | Sin caducidad | **No tratar como la misma entidad en ninguna lista ni tablero** |

## Anexo B. El censo de superficie, y por qué NO es una lista de bloqueo

> ⚠ **LEER ANTES DE USAR ESTE ANEXO.** Lo que sigue son **recuentos agregados de
> aparatos en redes de TERCEROS LEGÍTIMOS**: hospitales, universidades,
> municipios y empresas con un concentrador de VPN publicado, que es exactamente
> lo que hace un concentrador de VPN. **No están comprometidos, no son
> infraestructura del adversario y no hay un solo indicio de que este actor haya
> tocado ninguno.** **Este anexo no lleva marcador de extracción de
> indicadores**, de modo que sus cifras **no llegan al índice ni a los agregados
> planos por construcción** —la garantía no depende de que alguien eligiera bien
> el tipo— y **no deben bloquearse en ningún caso, ni
> por dirección, ni por rango, ni por sistema autónomo, ni por país.** Es la
> misma decisión que `CTI-2026-065` tomó con los autómatas industriales
> censados, y por la misma razón: **lo censado es la víctima potencial.**

### B.1 Las consultas, escritas para que se repitan

| # | Consulta | Para qué |
|---|---|---|
| 1 | `product:"Apache httpd"` | Universo de referencia |
| 2 | `product:"Apache httpd" country:CL` | **Línea base de Chile** |
| 3 | `product:"Apache httpd" country:ZZ` | **Control: código de país imposible. Debe devolver 0** |
| 4 | `product:"Fortinet"` *(± `country:`)* | Fortinet, cualquier servicio |
| 5 | `http.html:"/remote/login"` *(± `country:`)* | Fortinet, **ruta del portal de acceso** |
| 6 | `http.favicon.hash:945408572` *(± `country:`)* | Fortinet, icono del portal |
| 7 | `http.title:"GlobalProtect Portal"` *(± `country:`)* | Palo Alto, título del portal |
| 8 | `product:"Cisco ASA"` *(± `country:`)* | Cisco, producto del aparato |
| 9 | `http.title:"RD Web Access"` *(± `country:`)* | Escritorio remoto web |
| 10 | `http.title:"Outlook"` *(± `country:`)* | Correo web |

**Se usó el contador agregado y nunca el listado de direcciones.** Este informe
no contiene ni una dirección de tercero, y no la contendrá.

### B.2 Los resultados, con el control delante

El censo completo está en §X-1.1. Lo que importa de este anexo es que
**el control se ejecutó antes del dato y se publicó entero**: las tres consultas
con código de país imposible devolvieron **0** en las nueve familias, y la línea
base de Chile —**0,330 %** del parque mundial de un servicio ubicuo— es el
divisor de todas las comparaciones. **Sin ese divisor, «4.305 aparatos» no
significa nada**, y con él significa **2,4 veces lo que le tocaría**.

### B.3 Lo que se dejó en blanco a propósito

**La comparación de Cisco.** Las tres huellas dan 215, 21 y 17 en Chile, con
denominadores mundiales de 25.109, 290.901 y 332.925. **Esos tres denominadores
no pueden describir la misma población**, de modo que al menos dos de las
huellas captan algo que no es un concentrador de VPN. **Se publican las tres
cifras y se deja vacía la columna de comparación**, porque una casilla vacía
informa de una brecha y una casilla rellenada con un método que el control no
sostiene informa mal (`KJ-8`, `G-5`).

## Anexo C. La prueba de linaje, reproducible paso a paso

**El valor de esta prueba está en que cualquiera pueda repetirla y obtener lo
mismo, incluida la parte que contradice al consenso.** El procedimiento completo:

1. **Traer el histórico de cada marca** del agregador público, por su extremo de
   víctimas por grupo, **respetando la caché de treinta minutos que la fuente
   declara condición de uso**. Cuatro marcas: `eldorado`, `blacklock`, `global`
   y `Global Secret Group`.
2. **Normalizar el nombre de víctima**: minúsculas; eliminar sufijos societarios
   (`inc`, `llc`, `ltd`, `corp`, `gmbh`, `sa`, `srl`, `plc`, `bv`, `ag`,
   `co`, `company`, `group`, `the`); eliminar todo carácter que no sea letra o
   dígito. **Sin este paso el solapamiento se subestima** y una misma víctima
   escrita de dos formas cuenta como dos.
3. **Fechar cada víctima con la PRIMERA aparición**, usando el campo de
   descubrimiento y **no** el de fecha de ataque, que `CTI-2026-062` demostró
   derivado para esta misma fuente.
4. **Para cada par, calcular los tres ejes**: intersección de catálogos sobre el
   menor de los dos; mediana de la diferencia de días en los casos comunes; y
   porcentaje de casos comunes en que el segundo nombre es posterior al primero.
5. **Leer el resultado contra los patrones de referencia de `CTI-2026-055`**, sin
   ajustar umbrales.

### C.1 El control positivo, que es lo que valida la implementación

**No se publica una prueba de linaje sin un control positivo en los mismos
datos y con el mismo código.** Aquí es `eldorado` → `blacklock`, que
`CTI-2026-055` ya había medido de forma independiente:

| | Aquel informe | Este informe | ¿Concuerda? |
|---|---|---|---|
| Comunes | 47 de 48 | **48** | sí, con alcance más ancho |
| Dirección | **100 %** | **100 %** | **exacto** |
| Separación | −178,7 d | **183,0 d** | sí, mismo signo y magnitud |

**Los valores absolutos difieren porque el alcance difiere** —aquel informe
trabajó sobre un subconjunto de víctimas contestadas y éste sobre el histórico
completo— y **los dos ejes que deciden reproducen**. Si el control positivo
hubiera salido torcido, los ceros de las otras cuatro filas no valdrían nada.

### C.2 La objeción obvia, y por qué no basta

Alguien dirá que un cero de solapamiento puede venir de **nombres de víctima
escritos de forma irreconciliable** entre los dos sitios, no de catálogos
realmente disjuntos. Es una objeción legítima y se responde con el mismo dato:
**el control positivo comparte 48 víctimas usando exactamente la misma
normalización**, entre dos sitios distintos y con quince meses de diferencia.
**El normalizador funciona cuando hay algo que encontrar.** Si fallara, habría
fallado también en la primera fila.

## Anexo D. El método: cuando el cambio de marca es de operador y no de catálogo

**El problema.** La cartera tiene una prueba calibrada para decidir si dos
marcas de extorsión son la misma operación. La prueba funciona, está publicada y
este informe la reproduce. **Y aplicada a este caso da un cero rotundo contra un
consenso de proveedor que sostiene lo contrario** — lo que invita a escribir
«refutado» y pasar a otra cosa.

**Por qué eso sería un error.** Porque la prueba mide **un** sentido de la
palabra «rebranding» y la literatura usaba **otro**. Hay por lo menos tres cosas
distintas bajo ese nombre:

| Sentido | Qué se hereda | Qué prueba lo detecta |
|---|---|---|
| Expediente duplicado | Todo, a la vez | Catálogo ≥90 % + separación ~0 |
| Catálogo republicado | Las víctimas | Los tres ejes juntos |
| **Operador que levanta marca nueva** | **El negocio, no el libro** | **Ninguno de los tres** |

**El tercer sentido es invisible a la prueba por construcción**, y no por un
defecto de implementación: un operador que abandona una marca quemada **tiene
motivos positivos para no heredar el catálogo**, de modo que el instrumento
devuelve cero precisamente en el caso en que la hipótesis es más plausible.

**La regla, en una frase.** **Un cero en la prueba de catálogo refuta la
herencia de víctimas y no refuta la identidad de operador; afirmar lo segundo
con lo primero es extender la conclusión más allá de lo que mide el
instrumento.**

**Las tres señales que sí distinguen el tercer sentido**, y ninguna está en un
agregador de víctimas:

1. **Alias de foro**: la misma cuenta promocionando las dos ofertas.
2. **Infraestructura compartida**: proveedor de alojamiento, certificado,
   patrón de registro de dominios.
3. **Código heredado**: un mútex, una constante, una peculiaridad de
   implementación — **con la advertencia de `X-2`**, porque el código compartido
   prueba linaje y no identidad.

**Y la contraprueba que hace falsable todo esto**, que es lo que convierte una
regla en método: **el solapamiento temporal.** Un catálogo republicado exige que
la marca vieja esté muerta cuando la nueva publica; un operador que levanta
marca nueva puede solaparse, y de hecho **conviene** que se solape para no
perder afiliados. De modo que **solapamiento temporal + catálogo cero es la
firma positiva del tercer sentido**, no sólo la negativa del segundo. Medido
aquí: **dos meses de solapamiento** (§O-2.3).

**Cómo se habría aplicado antes.** `CTI-2026-055` usó catálogo cero más
publicación en el mismo semestre para refutar un par, y la conclusión sigue en
pie **para la herencia de catálogo**. Lo que este anexo añade es que aquella
refutación, como ésta, **no cubría la identidad de operador**, y conviene
revisar si algún juicio de aquel informe se apoyó más de lo que el instrumento
permitía.

## Anexo E. Léxico de probabilidad y grados de fuente

| Expresión | Banda |
|---|---|
| casi con certeza | ≥ 99 % |
| muy probable | 80–95 % |
| probable | 55–80 % |
| posible | 40–60 % |
| poco probable | 20–45 % |
| casi imposible | ≤ 1 % |

**Grados de fuente (OTAN).** Fiabilidad `A`–`F`, de completamente fiable a no
evaluable; credibilidad `1`–`6`, de confirmada a no evaluable. En §3.3 cada
fuente lleva su par. **`D4` es el grado de los agregadores automáticos**, y lo
llevan por repetir la fuente que ya leemos (§O-1.3).

## Anexo F. Qué cambiaría este informe

| Si apareciera… | Cambia |
|---|---|
| **Una víctima chilena** | `KJ-5` de cero medido a primer caso; `I-1` cumplido; se reordena la prioridad |
| **Evidencia de foro o infraestructura compartida entre `blacklock` y `global`** | `KJ-3` de *posible* a *probable* o más; `G-2` cerrada; **y `KJ-2` NO cambia**, porque mide otra cosa |
| **Una víctima común entre `blacklock` y `global`** | `KJ-2` refutado y el informe reescrito. **Es el único hallazgo que lo tumbaría** |
| **Reclamaciones nuevas después del 12-09-2026** | `KJ-4` de inactividad probable a operación activa; `G-3` cerrada |
| **Una muestra del cifrador** | `G-1` cerrada; `KJ-7` verificable en vez de citado |
| **Un aviso oficial sobre el linaje** | Sube el grado de toda la atribución y probablemente aporta indicadores con procedencia |
| **Un censo de Fortinet en Chile por debajo de mil unidades** | `I-6` cumplido: **mediría nuestra propia respuesta**, no la del adversario |

## Anexo G. Relación con el resto de la cartera

| Informe | Qué comparte | Qué aporta este expediente a aquél |
|---|---|---|
| **`CTI-2026-055`** | **El método de tres ejes, aplicado sin modificar** | Un caso que **revela el límite** del método, y la sugerencia de revisar si algún juicio de aquel informe se apoyó de más (`Anexo D`) |
| **`CTI-2026-061`** | El cartel que, según la literatura, desfiguró el sitio del predecesor en marzo de 2025 | Una consecuencia medible de esa presión: **la discontinuidad de marca que este informe retrata** (§E-3) |
| **`CTI-2026-062`** | La fuente agregadora y su campo de fecha derivado | Confirma la utilidad de la corrección: toda la cronología de aquí usa descubrimiento y no fecha de ataque |
| **`CTI-2026-065`** | El instrumento de censo de aparatos y su error | **Segunda medición del mismo error, acotado**: aquí el factor es ×4,3 y no ×1.913, y una familia no converge |
| **`CTI-2026-045`** | La regla de que la ausencia en un feed no es retirada | La aplica al hueco de doce meses de §O-3, que es lo que impide leerlo como muerte de la operación |

## Anexo G.2 Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.0** | **2026-12-02** | **Emisión inicial.** Nace de una tarea de desambiguación —dos marcas comparten el nombre «Global» en los agregadores y nadie las separa— y acaba corrigiendo el eje de catálogo del consenso publicado sobre el actor. **Dos mediciones propias:** el método de tres ejes de `CTI-2026-055` aplicado sin modificar a 273 reclamaciones de cuatro marcas, con control positivo que reproduce el resultado publicado de aquel informe; y el censo de portales de acceso remoto expuestos en Chile con tres huellas por familia y control de código de país imposible. **El hallazgo principal es doble y hay que decir las dos mitades:** `blacklock` → `global` da cero víctimas comunes de 64 y 38 **y dos meses de publicación simultánea**, de modo que la herencia de catálogo queda refutada; **pero eso NO refuta la identidad de operador**, que es lo que la literatura afirma, y la distancia entre las dos cosas es el `Anexo D`. **Segundo hallazgo:** Chile está **2,0 a 2,9 veces sobrerrepresentado** en las dos familias de concentradores de VPN medibles, con el correo web en su línea base y el escritorio remoto veinte veces por debajo, lo que descarta que el instrumento infle por país. **Sexto error de medición de la cartera, en `KJ-8`:** el censo varía ×4,3 según la huella y para Cisco no converge, así que esa columna se publica en blanco. **Corrige además el criterio de priorización de la propia cartera** (§E-1): el 15,8 % regional que colocó a este actor en segundo lugar son seis entradas con `n`=38 y ninguna chilena | Célula CTI |

## Anexo H. Hipótesis de caza

| # | Hipótesis | Cómo se comprueba | Qué la confirma |
|---|---|---|---|
| **H-1** | **Tenemos concentradores de VPN publicados que no están en ningún inventario** | Cruzar el censo externo del `Anexo B` con el inventario propio, por rango asignado | Cualquier aparato en el censo y no en el inventario. **Es la hipótesis más probable de las cinco y la más barata** |
| **H-2** | **Algún portal propio no tiene segundo factor** | Revisión de configuración, concentrador por concentrador | Un portal con autenticación de un solo factor |
| **H-3** | **Hay fuerza bruta en curso contra nuestros portales y no la estamos mirando** | Agregar fallos de autenticación por origen en los registros de los últimos 90 días | Cualquier origen con decenas de fallos y ningún éxito |
| **H-4** | **El mútex del `Anexo A` está presente en algún extremo** | Búsqueda retrospectiva en memoria y en eventos de creación de proceso | Una coincidencia. **Y entonces se aplica `X-2`: es el linaje, no la marca** |
| **H-5** | **Alguna cuenta de VPN autenticó desde un sistema autónomo sin precedente** | Cruce de registros de acceso con histórico por cuenta | Un acceso exitoso desde origen nuevo sin viaje que lo explique |
