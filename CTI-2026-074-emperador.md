---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-074"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "Chile CERO en 85 entradas · Latinoamérica 14 de 85 como suelo, con Brasil 8 y dos organismos públicos brasileños con acceso probado"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "Emperador · Imperialis · `emperador`"
fecha: "2026-12-09"
caduca: "2027-02-08"
distribucion: "Elaborado el 09-12-2026, el mismo día en que el proveedor publicó su investigación, con OCHO MEDICIONES PROPIAS: el histórico completo por grupo (70 entradas frente a las 63 que informa la prensa); la telemetría viva de los dos espejos con su título; la cronología mensual; el cruce de los 28 hashes publicados contra VirusTotal y contra el catálogo de controladores vulnerables; la extracción de indicadores de extorsión de las 70 descripciones; el recuento de cadenas hexadecimales del HTML de la fuente; la comprobación del cero chileno por tres vías; y una tabla FNV-1a de 106 nombres de proceso de seguridad construida para esta cartera. **DOS de los 28 hashes que la lista de indicadores publica no son artefactos del adversario: uno es un componente de Microsoft Defender con firma válida y el otro es el binario público de una herramienta de tunelización.** **Y la inversión que lo acompaña: 26 de los 28 no tienen expediente en VirusTotal, y los dos únicos que lo tienen son precisamente esos dos.** El informe contiene la tabla que permite a un defensor comprobar si su propio producto figura entre los 1.210 objetivos del matador de defensas sin esperar a que nadie se lo diga. **No se reproduce ninguna dirección de correo ni ningún nombre de persona física procedente de las descripciones del sitio de filtración**, conforme a la regla de `CTI-2026-059`: una extracción automática de esas descripciones devuelve 16 direcciones y SIETE son del propio damnificado, tres de ellas nominales. **La versión 1.1, del 29-12-2026, retira de la lista de bloqueo el dominio de correo que la 1.0 atribuía al actor: es de un proveedor compartido.** Añade indicadores publicados por Ransom-ISAC. Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-074
## EMPERADOR: su matador de defensas abusa de un componente firmado de Microsoft Defender, y dos de los 28 hashes que lo documentan no son suyos
### Una tabla de 1.210 objetivos de la que se conoce el 11,4 %, un cero chileno comprobado por tres vías, y una fecha de ataque que precede a su propio descubrimiento en las 70 entradas del censo

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-074` |
| Versión | **1.1 — 2026-12-29** (emisión inicial, 2026-12-09). Las cifras sobre 70 entradas son del 09-12; las de 85, del 29-12 |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión |
| Actor | **`Emperador`**, operado por el grupo que el proveedor que lo investigó rastrea como **`Imperialis`**. Se presenta en su propio manifiesto como plataforma de afiliados apolítica y multinacional |
| Lo que lo distingue | **Su matador de defensas no trae un controlador vulnerable de tercero: trae un componente de Microsoft Defender con firma válida de Microsoft, y lo usa para matar a Microsoft Defender.** La técnica estaba publicada veinte meses antes, receta incluida |
| Foco regional | **Chile: CERO, comprobado por tres vías el 09-12 y por país y descripción visible el 29-12.** Latinoamérica **14 de 85 (16,5 %)** como suelo, con Brasil 8; Ransom-ISAC cuenta 17 de 60. **Los ataques investigados por el proveedor se concentran en Asia**, en husos UTC+8 |
| Horizonte | **Activo y acelerando.** Ocho entradas en los seis días previos a este informe, **cuatro de ellas transportistas de carga estadounidenses** |
| Caducidad | **2027-02-08 (61 días).** Lo que caduca antes es la lista de 28 hashes: 26 no tienen expediente en VirusTotal y el adversario compila con clave distinta en cada versión |
| Origen de los datos | **Ocho mediciones propias del 09-12-2026**, enumeradas en §3.3 y reproducibles con el `Anexo E` |
| Relación con otros informes | **Es el contraejemplo técnico de `CTI-2026-073`**: allí el nivel técnico se omitió porque la marca no suministra cifrador; aquí hay cadena completa y aun así la lista de indicadores exige corrección. **Y es la cuarta medición de la serie de higiene de `CTI-2026-068`**, la primera sobre un fichero con firma digital válida |
| Paquete legible por máquina | Las tablas `cti:ioc` del `Anexo A` alimentan `ioc_index.csv`: **26 hashes del adversario al agregado de bloqueo, y DOS fuera de él con el motivo medido**. Más los indicadores de extorsión de recolección propia que la fuente primaria no publica |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **El matador de defensas de este actor no abusa de un controlador de tercero, sino de un componente firmado de Microsoft, y eso cambia la contramedida.** El fichero que carga en el núcleo es un controlador de apoyo de Microsoft Defender cuyo producto declarado es **Microsoft Malware Protection**, versión **1.1.0013.0**, con marca de compilación de septiembre de 2011. En nuestra consulta a VirusTotal del 09-12-2026 su firma consta como **verificada**, con cadena Microsoft Corporation → Microsoft Code Signing PCA → Microsoft Root Authority, y **67 de 69 motores no lo señalan**. Valoramos **casi con certeza** *(≥99 %)* que el fichero sea genuino de Microsoft y no una falsificación. **Confianza: alta.** *Base:* §X-1, consulta propia a VirusTotal y al catálogo público de controladores vulnerables. *Consecuencia:* **la detección no puede ser el controlador**, porque es legítimo, está firmado y en muchos parques ya existe; tiene que ser la clave de registro que lo redirige, y está en §X-2.

**KJ-2.** **Dos de los 28 hashes que la lista de indicadores publica no son artefactos de este actor.** Uno es el controlador de `KJ-1`. El otro es el binario público de una herramienta de tunelización de código abierto, que VirusTotal etiqueta como herramienta de intrusión y que 54 motores señalan precisamente por eso. **Son el 7,1 % de la lista.** Valoramos **casi con certeza** *(≥99 %)* ambas identificaciones. **Confianza: alta.** *Base:* §X-1, cruce propio de los 28 hashes contra VirusTotal y contra el catálogo de controladores vulnerables. *Consecuencia:* quien ingiera la lista entera en una regla de bloqueo por hash **señala un componente firmado de Microsoft y una herramienta pública**, que es el estrago que la portada de esta cartera advierte. En el `Anexo A` van separados, con tipo que no llega a ningún agregado plano.

**KJ-3.** **Y la inversión es exacta: los 26 artefactos propios del actor no tienen expediente en VirusTotal, y los dos únicos que lo tienen son los dos que no son suyos.** Consultamos los 28, uno por uno. **26 devuelven ausencia de expediente.** Valoramos **casi con certeza** *(≥99 %)* el recuento. **Confianza: alta.** *Base:* §X-1, 28 consultas propias del 09-12-2026. *Consecuencia incómoda:* la corroboración que un defensor podría suponer por el hecho de que un hash figure en una lista publicada **no existe para ninguno de los artefactos del adversario**. Hay una sola fuente, y conviene saberlo antes de apoyar una decisión en ella.

**KJ-4.** **De los 1.210 objetivos que su matador de defensas lleva en tabla, sólo se conoce el 11,4 %, y la cifra de treinta fabricantes es un suelo y no un recuento.** El proveedor que lo analizó resolvió **138 entradas** y dejó **1.072 sin resolver**, el **88,6 %**. Valoramos **casi con certeza** *(≥99 %)* las cifras, y **probable** *(55–80 %)* que entre las no resueltas haya productos de fabricantes no nombrados. **Confianza: alta** para el recuento, **moderada** para la inferencia. *Base:* §T-2, fuente primaria de grado `B2`. *Consecuencia:* **un fabricante que no aparece en la lista de treinta no puede concluir que no es objetivo**, y hasta ahora no tenía forma de comprobarlo.

**KJ-5.** **Esa opacidad es removible, porque la función de dispersión que usa no es de un solo sentido contra un diccionario.** La tabla indexa por **FNV-1a de 64 bits del nombre de proceso en minúsculas**, que es una función pública, sin clave y barata de calcular. Cualquiera con el ejemplar puede resolver objetivos adicionales calculando el valor de los nombres que ya conoce y comparando. Valoramos **casi con certeza** *(≥99 %)* que el procedimiento funcione. **Confianza: alta.** *Base:* `Anexo D`, con la tabla de **106 nombres de proceso de seguridad calculada para este informe**. *Consecuencia:* el `Anexo D` deja un procedimiento que un defensor ejecuta en minutos sobre su propio inventario, y no depende de que ningún proveedor publique la lista completa.

**KJ-6.** **Chile no aparece en su catálogo, y eso está comprobado por tres vías y no sólo por el campo de país.** Sobre las **70** entradas de su histórico: el campo de país no registra ninguna `CL`; **ningún dominio termina en `.cl`**; y ninguna descripción contiene cadena alguna que remita al país. Valoramos **muy probable** *(80–95 %)* que no haya reclamación chilena a esta fecha. **Confianza: moderada**, y no alta, porque **17 de las 70 entradas tienen el campo de país vacío**, el 24,3 %. *Base:* §O-4, medición propia. *Consecuencia:* la relevancia nacional directa es **BAJA** en §3.5; la indirecta no, y el motivo está en `KJ-7`.

**KJ-7.** **Pero su presencia latinoamericana es real y se concentra en Brasil, y su reparto sectorial del último mes apunta a transporte de carga.** Latinoamérica suma **14 de 70 (20,0 %)**, con **Brasil 8**, México 2, Argentina 2, Uruguay 1 y Colombia 1. Y de las **ocho** entradas publicadas entre el 03-12 y el 08-12-2026, **cuatro** están clasificadas en transporte, las cuatro estadounidenses, y dos más son logística aunque el censo las clasifique en comercio y en tecnología. Valoramos **casi con certeza** *(≥99 %)* el reparto, y **poco probable** *(20–45 %)* que el racimo de diciembre fuera una campaña sectorial: **de las quince entradas posteriores al 08-12-2026 sólo dos son de transporte**, frente a cuatro financieras y seis de comercio. **Confianza: alta** para las cifras, **moderada** para la explicación. **Modifica el juicio de la versión 1.0**, que daba la campaña por posible. *Base:* §O-5 y §O-6. *Consecuencia:* **el dato aprovechable para Chile es sectorial, no nacional** —la lección que el lote de `CTI-2026-070` a `073` dejó escrita—, y el destinatario natural de §E-4 es el transporte de carga y la logística portuaria.

**KJ-8.** **En el catálogo de esta marca, la fecha de ataque no mide el ataque: colapsa sobre el sello del recolector.** Medido: las **70** entradas la tienen **anterior** a su fecha de descubrimiento, con mediana de **57,7 minutos**, **85,7 % dentro de las dos horas** y **ninguna más allá de un día**. El control positivo es ALPHV, donde el mismo campo da mediana de **70,3 días** sobre 731 entradas. Valoramos **casi con certeza** *(≥99 %)* que en esta marca el campo sea un segundo sello del recolector, y **casi con certeza** *(≥99 %)* que en aquélla sí lleve información. **Confianza: alta.** *Base:* §X-4, medición propia sobre los dos históricos completos. *Consecuencia:* **es el sexto instrumento de fechado de esta cartera y el primero que está degenerado en unas marcas y sano en otras**, de modo que no se arregla con una regla global sino con un umbral por marca; y la prueba que `CTI-2026-062` publicó **tiene un punto ciego** que este expediente exhibe al 100 %, porque busca fechas posteriores y aquí todas son anteriores.

**KJ-9.** **Tres recuentos del mismo sitio de filtración discrepan hasta el 65 %, y el censo propio resuelve cuál es el bueno.** El proveedor primario dice **más de 60 a finales de noviembre**; la prensa especializada publica **63**; un pulso de catálogo abierto afirma **más de 104 en el último año**; el histórico propio da **70** al 08-12-2026. Y el censo propio tiene **62** entradas anteriores al 01-12-2026, lo que **corrobora exactamente** la cifra del proveedor. Valoramos **casi con certeza** *(≥99 %)* las cuatro cifras tal como cada fuente las declara, y **muy probable** *(80–95 %)* que la de 104 sea errónea. **Confianza: alta.** *Base:* §O-1, medición propia. *Consecuencia:* la cifra de la prensa **estaba caducada el día de publicarse**: siete entradas, un 11 %, se publicaron en los seis días anteriores, y el catálogo creció un 13 % en esa ventana.

**KJ-10.** **Un reclamo de este actor está doblemente reivindicado, y la dirección es medible.** Una multinacional alimentaria europea figura en su catálogo el **06-12-2026** y en el de otra marca el **07-12-2026**: **publicó primero este actor, por un día**. Valoramos **casi con certeza** *(≥99 %)* las dos fechas y **no evaluada** la veracidad de ninguno de los dos reclamos. **Confianza: alta** para el registro, **ninguna** para el hecho. *Base:* §O-3, cruce propio contra las 10.246 entradas del censo anual. *Consecuencia:* es el tercer eje de `CTI-2026-055` —la dirección, el que casi nadie mide— resuelto con una consulta, y la descripción de la entrada **corrobora de forma independiente** la exigencia de 80 millones de dólares que la prensa atribuye a una declaración del proveedor.

**KJ-11.** **El dominio de correo que más usa este actor no es suyo: es de un proveedor compartido, y no se debe bloquear como indicador de Emperador.** De las 70 descripciones salen **un segundo servicio oculto**, **tres direcciones de contacto**, **cuatro identificadores de mensajería anónima** y **dos de una segunda plataforma**. La dirección más empleada, en **8** de las 9 entradas con contacto, está en un dominio `.ru` que la versión 1.0 llamó propio. Ransom-ISAC lo identifica como proveedor de correo, y **otro ransomware, Witch, ya usaba un buzón del mismo dominio en marzo de 2026**, cinco meses antes de la primera reclamación de Emperador. Valoramos **muy probable** *(80–95 %)* que sea un servicio de terceros. **Confianza: moderada**, porque su sitio no responde y no se ha podido leer qué ofrece. *Base:* §X-3. *Consecuencia:* el dominio sale de la lista de bloqueo y la dirección completa queda para detección; **y deja de contar como segunda señal de origen ruso**, que vuelve a descansar sólo en los doce países que su cifrador excluye.

**KJ-12.** **Y la extracción automática de esos indicadores es, sin un filtro, una fuga de datos personales.** Una expresión regular de direcciones de correo sobre las 70 descripciones devuelve **16**, de las cuales **siete pertenecen al propio damnificado** y **tres nombran a personas físicas** identificables por su dirección nominal. Valoramos **casi con certeza** *(≥99 %)* el recuento. **Confianza: alta.** *Base:* §X-3. *Consecuencia:* **la prosa de extorsión del adversario contiene datos personales de la víctima**, de modo que un extractor de indicadores sobre descripciones de sitios de filtración publica esos datos con pasos intermedios. Ninguna de las siete se reproduce en este informe, y el `Anexo A.5` dice qué no se publica y por qué.

**KJ-13.** **Emperador sí tiene portal de víctimas, y cifra también Linux.** Su segundo servicio oculto pide el código de veinte caracteres de la nota de rescate. Ransom-ISAC recuperó además un cifrador de Linux de un directorio abierto en octubre y lo une a tres de Windows que salen del mismo constructor. El de Linux no usa la red ni trae lógica propia de ESXi, pero **cifra los recursos de red que estén montados**. Valoramos **casi con certeza** *(≥99 %)* ambas cosas. **Confianza: alta.** *Base:* §X-7, fuente de grado `B2` que leyó el portal y analizó la muestra. *Consecuencia:* **un servidor Linux con recursos compartidos montados está en alcance**, y las reglas de Windows no lo cubren. **Corrige la versión 1.0**, que negaba el portal.

**KJ-14.** **En Brasil hay prueba visual de acceso a dos organismos públicos, uno de ellos sanitario, pese a que el grupo dice prohibir hospitales.** En un gobierno municipal, la captura muestra una consola de administración remota con **246 agentes**; en un organismo de salud pública, una sesión de administrador en un servidor de historia clínica con su base de datos abierta. Valoramos **muy probable** *(80–95 %)* que el acceso fuera real en los dos casos. **Confianza: moderada**: las capturas las publica el actor y las interpreta un solo proveedor. *Base:* §O-6. *Consecuencia:* **la regla de afiliación no protege a la sanidad ni a la administración**, y la consola de administración remota merece segundo factor e inventario antes que cualquier otra herramienta.

> **Qué cambiaría estos juicios.** Cinco falsadores: **(1)** que Microsoft incorpore el controlador a su lista de bloqueo, lo que convertiría `KJ-1` en un problema resuelto y haría del hash una contramedida legítima; **(2)** que alguien publique los 1.072 objetivos sin resolver, lo que haría innecesario el `Anexo D` y refutaría la utilidad de `KJ-5`; **(3)** que aparezca una reclamación chilena, lo que movería `KJ-6` y §3.5 a la vez; **(4)** que el censo empiece a poblar la fecha de ataque de esta marca con adelantos de orden de semanas, lo que cerraría `KJ-8`; **(5)** que una marca nueva publique catálogo con solape alto contra estas 70 víctimas, que sería la firma positiva de rebautizo de `CTI-2026-055`.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

**Emperador es una operación de extorsión por cifrado que apareció en agosto de 2026 y que
en cuatro meses ha publicado 70 reclamaciones en su sitio de filtración.** Se presenta como
plataforma de afiliados, cifra con un desarrollo propio en Rust, exfiltra antes de cifrar y
exige el pago en Bitcoin o Monero por correo y por mensajería anónima, con un portal al que la
víctima entra con el código de su nota. Al 29 de diciembre las reclamaciones son 85. Su
cifrador excluye doce países de la Comunidad de Estados Independientes, y el proveedor que lo
investigó deduce de ahí un origen ruso que declara expresamente de baja confianza.

**Lo que lo separa del resto de la cartera es cómo apaga las defensas.** No trae un
controlador vulnerable de un fabricante de terceros, que es lo habitual en esta clase de
herramienta. Trae, cifrado con una operación XOR de clave de dieciséis octetos en su propia
sección de datos, **un controlador de apoyo de Microsoft Defender con firma válida de
Microsoft**: lo descifra, lo escribe en una carpeta temporal, lo carga como servicio de núcleo
y se autoriza a hablar con él escribiendo una ruta en el registro. Desde el núcleo termina
procesos de seguridad y, si se le pide, deja sus servicios en deshabilitado para que no
rearranquen. Repite el ciclo cada cinco segundos.

**La consecuencia práctica es que la contramedida obvia no sirve.** El controlador es genuino,
está firmado por Microsoft, lo reconoce el 97 % de los motores como inocuo y en muchos parques
ya existe como parte del producto. Bloquear su hash señala un componente de Microsoft. Lo que
sí es cazable es el mecanismo de abuso, que es una escritura en una clave de registro muy
concreta, y está en §X-2.

**Nada de esto es nuevo como técnica, y el adversario no inventó la receta.** La investigación
original que descubrió el controlador se publicó en abril de 2025; el catálogo público de
controladores vulnerables lo incorporó en marzo de 2026; un proyecto de código abierto lo
convirtió en herramienta en junio de 2026, con el controlador dentro del repositorio; y otro
proveedor lo documentó en octubre de 2026 con trece ejemplares públicos. Este actor lo desplegó
el 12 de noviembre de 2026. **Incluso el bucle de repetición es la sugerencia que el propio
proyecto abierto escribe en su documentación.** Veinte meses entre la publicación del vector y
su uso por un grupo de extorsión es el plazo que esta cartera debería estar midiendo de forma
sistemática, y `I-4` lo pide.

**Para Chile la relevancia directa es cero y está comprobada.** Ninguna de las 70 entradas
remite al país por el campo de país, por el dominio ni por la descripción. Latinoamérica sí
está presente, con el 20 % de las reclamaciones y Brasil a la cabeza, y los ataques que el
proveedor investigó con telemetría propia se concentran en Asia. **El dato aprovechable es
sectorial:** cuatro de las ocho entradas de los seis días previos a este informe están
clasificadas en transporte, las cuatro estadounidenses, y dos más son logística.

**Y el informe corrige la lista de indicadores que documenta al actor.** De los 28 hashes
publicados, dos no son artefactos suyos —el controlador de Microsoft y el binario público de
una herramienta de tunelización— y los 26 restantes no tienen expediente en VirusTotal. La
corrección no es un reproche al proveedor, que etiqueta ambas filas correctamente en su propio
texto: es lo que le pasa a esa lista cuando la ingiere un sistema que sólo lee la columna del
hash. En este informe los dos van separados y con un tipo que no llega a ninguna lista de
bloqueo.

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

1. ¿Qué hace exactamente el matador de defensas de este actor, y qué se puede detectar de él
   que no sea el controlador legítimo del que abusa?
2. ¿Está mi producto de seguridad entre sus objetivos, y cómo lo compruebo sin esperar a que
   un proveedor publique la lista?
3. ¿Hay exposición chilena o latinoamericana, y de qué clase?
4. ¿Qué de la lista de 28 indicadores se puede ingerir sin provocar un corte propio?

### 3.2 Qué NO responde

- **Cómo entró el adversario en la primera organización.** La fuente primaria arranca con el
  atacante ya dentro y no declara vector ni vulnerabilidad aprovechada. Es `G-1`.
- **Qué herramienta usó para exfiltrar, ni a dónde.** La fuente no la nombra. Es `G-2`.
- **Qué son los 1.072 objetivos sin resolver** de la tabla del matador de defensas. El
  `Anexo D` da el método para resolver algunos; no los resuelve.
- **Si los reclamos son ciertos.** Son reclamaciones de un sitio de extorsión. Ninguna víctima
  ha confirmado nada a esta cartera, y la única que consta investigando públicamente lo hace
  frente a dos reivindicaciones distintas.
- **Qué significa «KSL»** en el nombre del controlador. Ninguna fuente consultada lo desarrolla.

### 3.3 Fuentes y grados

<!-- cti:table highlight="propia" -->

| Fuente | Grado | Qué aporta | Salvedad |
|---|---|---|---|
| Investigación del proveedor de seguridad que analizó los dos incidentes, 09-12-2026 | `B2` | Cadena de ataque completa, análisis del cifrador y del matador de defensas, los 28 hashes | **Única fuente con telemetría.** No publica firmas de detección ni técnicas ATT&CK, y su lista de indicadores exige la corrección de §X-1 |
| Histórico completo por grupo del censo público de sitios de filtración | **propia** `A1` | **70 entradas**, cronología, reparto por país y sector, descripciones íntegras | Reclamaciones sin confirmar. **Campo de país vacío en 17 de 70** y campo de dominio en 50 de 70 |
| Telemetría viva de los dos espejos, con estado y título | **propia** `A1` | Uno disponible con título propio, otro no disponible | Presencia en el feed **no** es operación (`CTI-2026-073`) |
| Cruce de los 28 hashes contra VirusTotal | **propia** `A1` | **26 sin expediente; 2 con expediente y ninguno del adversario** | Ausencia de expediente no es ausencia de fichero |
| Cruce contra el catálogo público de controladores vulnerables | **propia** `A1` | Identificación del controlador, su clave de registro y su código de control | El catálogo declara su propia fila como procedente de otro proveedor y no verificada por él |
| Extracción de indicadores de las 70 descripciones | **propia** `A1` | Segundo espejo, tres contactos del adversario, seis identificadores de mensajería | **Siete de las 16 direcciones son del damnificado**; no se reproducen |
| Recuento de cadenas hexadecimales del HTML de la fuente primaria | **propia** `A1` | **30 cadenas, de las que 28 son la lista y 2 son de otros informes** | Trampa de raspado, descrita en §X-1.3 |
| Tabla FNV-1a de 106 nombres de proceso de seguridad | **propia** `A1` | El `Anexo D` completo | Son **nuestros** cálculos, no objetivos confirmados del adversario |
| Ransom-ISAC, 15-12-2026, https://ransom-isac.org/blog/emperador-ransomware/ | `B2` | Portal de víctimas, cifrador de Linux, tres de Windows, servidor de Cobalt Strike con el kit, reglas de afiliación, casos brasileños | Declara sin conocer el acceso inicial. Reserva a sus miembros las reglas de detección y el análisis completo |
| Ransomware.live, listado completo leído el 29-12-2026 | `B3` | 85 entradas, 15 de ellas posteriores al 08-12 | Descripciones cortadas a unos cien caracteres |
| PCrisk, ficha de Witch, 02-03-2026, https://www.pcrisk.com/removal-guides/35007-witch-ransomware | `C2` | Otro ransomware con un buzón en el mismo dominio de correo | No menciona a Emperador |
| Prensa especializada, 09-12-2026, dos cabeceras | `C3` | Cifra de 63 reclamaciones; exigencia de 80 millones; cita nominal de un analista del proveedor | **La cifra estaba caducada el día de publicarse** (`KJ-9`). Las dos enlazan la fuente primaria con una dirección errónea |
| Pulso de catálogo abierto del 07-12-2026 | `D4` | Afirma 104 reclamaciones y 35 países | **Contradicho por el censo propio y por el proveedor.** Veredicto en §3.5 |
| Catálogo de etiquetas de indicadores de mando y control | **propia** `A1` | Los dos servicios ocultos, con primera observación del 19-11-2026 | **Su primera observación va 99 días por detrás del alta de la marca** (§X-4) |

### 3.4 Lo que esta cartera hizo distinto esta vez

**Se midió la lista de indicadores antes de ingerirla, y no después.** El procedimiento habitual
de esta cartera es publicar el `Anexo A` y pasar la compuerta de enriquecimiento; aquí se
consultaron los 28 hashes uno a uno **antes** de asignarles tipo, y de ahí salieron `KJ-2` y
`KJ-3`. El coste fueron 28 consultas y unos ocho minutos de espera por límite de tasa.

**Y se construyó el instrumento que faltaba en vez de dejar la brecha abierta.** La pregunta
«¿está mi producto entre sus objetivos?» no tenía respuesta para el 88,6 % de la tabla. En vez
de consignarla como brecha y cerrar, se calculó la tabla FNV-1a de 106 nombres de proceso de
seguridad que un defensor hispanohablante tiene probabilidad de encontrar en su parque. El
`Anexo D` la publica entera.

### 3.5 Veredicto

<!-- cti:table highlight="BAJO" -->

| Afirmación de partida | Quién la sostiene | Qué encontramos | Veredicto |
|---|---|---|---|
| El matador de defensas usa un controlador firmado por Microsoft | Proveedor primario | Firma **verificada** en VirusTotal, producto Microsoft Malware Protection, 67 de 69 motores sin señalarlo | **Corroborado por medición propia** |
| La herramienta no estaba documentada antes | Proveedor primario | 26 de 28 hashes sin expediente en VirusTotal, consistente con la afirmación | **Corroborado, con la salvedad de que la ausencia de expediente no prueba la ausencia de uso** |
| La técnica del controlador es nueva | Lectura habitual de la cobertura | Publicada en abril de 2025, catalogada en marzo de 2026, convertida en herramienta abierta en junio de 2026 | **REFUTADO.** Lo nuevo es la herramienta, no el vector |
| Al menos treinta fabricantes están entre los objetivos | Proveedor primario | Cifra derivada del **11,4 %** de la tabla | **Corroborado como SUELO**, no como recuento |
| El actor reclama 63 víctimas | Prensa especializada | 62 entradas anteriores al 01-12 y **70** al 08-12 | **Corroborado y caducado a la vez** |
| El actor reclama más de 104 víctimas en el último año, en 35 países | Pulso de catálogo abierto | 70 entradas en total y **23 países distintos**, con techo aritmético de 40 | **NO corroborado**, y contradicho por el proveedor primario |
| Se centró inicialmente en entes municipales de Asia-Pacífico | Pulso de catálogo abierto | De las diez primeras entradas, **2** en gobierno y **3** en Asia-Pacífico; **sólo una es ambas** | **NO corroborado.** Sobreafirmación |
| Hay origen ruso o de la Comunidad de Estados Independientes | Proveedor primario, **declarado de baja confianza** | La lista de doce países excluidos. El dominio de contacto `.ru` que la versión 1.0 sumaba es de un proveedor compartido (`KJ-11`) | **Una sola señal, no concluyente.** Se mantiene baja confianza |
| Hay desarrollo asistido por inteligencia artificial | Proveedor primario | Afirmación de compatibilidad, sin indicios filtrados ni agente autónomo | **No evaluable con las fuentes disponibles.** `G-4` |
| Hay vínculo con otro grupo o rebautizo | Nadie | Ninguna fuente lo plantea. El nombre `Imperialis` es el designador interno del proveedor para el operador, **no un grupo anterior** | **Sin base.** Advertencia explícita contra leerlo como antecesor |
| Existe un vector de acceso inicial conocido | Perfiles automatizados de terceros | Asocian cinco vulnerabilidades del catálogo de explotación conocida **a nivel de grupo, sin ligarlas a ningún incidente** | **NO corroborado.** No usar como vector |
| Hay exposición chilena | — | Cero por campo de país, cero por dominio `.cl`, cero por descripción | **BAJO**, con la salvedad del 24,3 % de país vacío |

---

# NIVEL ESTRATÉGICO

## E-1. Cuatro meses de historia, y lo que la cronología dice de verdad

<!-- cti:timeline -->

| Fecha | Hito | Grado |
|---|---|---|
| 2025-04-20 | Se publica la investigación original que identifica el controlador de apoyo de Microsoft Defender como aprovechable para lectura de memoria de núcleo | `C3`, página hoy no disponible |
| 2025-08-17 | Se registra el dominio `.ru` del proveedor de correo donde después abrirá su buzón más usado | **propia** `A1` |
| 2026-03-26 | El catálogo público de controladores vulnerables incorpora la entrada, verificada, con su código de control y su clave de registro | **propia** `A1` |
| 2026-06-29 | Se crea el repositorio público que convierte el vector en herramienta, con el controlador incluido en el árbol de ficheros | `B2` |
| 2026-08-12 | **Alta de la marca en el censo, y su primera reclamación el mismo día** | **propia** `A1` |
| 2026-10-25 | En una ventana de cuatro horas, la política de filtrado de testigos de cuentas locales queda habilitada en unas 98 máquinas de la víctima investigada | `B2` |
| 2026-10-29 | Otro proveedor documenta la técnica del controlador con trece ejemplares públicos, **sin mencionar a este actor** | `C3` |
| 2026-11-08 | Comienza la actividad observable en el primer incidente: once variantes de guion en un día, como tareas programadas | `B2` |
| 2026-11-12 | **Despliegue casi simultáneo en las dos organizaciones del mismo grupo empresarial** | `B2` |
| 2026-11-19 | El catálogo de indicadores de mando y control observa por primera vez sus dos servicios ocultos, **99 días después del alta de la marca** | **propia** `A1` |
| 2026-12-03 al 08 | Ocho reclamaciones nuevas, **cinco en transporte** | **propia** `A1` |
| 2026-12-09 | El proveedor publica su investigación; dos cabeceras la recogen el mismo día con la dirección equivocada | `B2` · `C3` |

<!-- cti:bars title="Reclamaciones por mes · el hueco de noviembre coincide con el incidente investigado" -->

| Mes | Entradas |
|---|---|
| 2026-08 | 10 |
| 2026-09 | 23 |
| 2026-10 | 27 |
| 2026-11 | 2 |
| 2026-12 | 8 |

<!-- cti:note type="warn" -->

> **El hueco de noviembre es el dato que nadie ha leído, y admite dos lecturas que conviene no
> confundir.** Octubre tiene 27 reclamaciones y noviembre **dos**, un factor de 13,5. Y el mes
> del desplome es exactamente el mes del incidente que el proveedor investigó, con despliegue
> el 12 de noviembre.
>
> **Lectura uno:** el actor dedicó noviembre a una operación grande y dejó de publicar mientras
> la trabajaba. Encaja con el ritmo de diciembre, que recupera ocho entradas en seis días.
>
> **Lectura dos:** el intervalo entre el cifrado y la publicación es de semanas, de modo que
> las entradas de diciembre **son** el trabajo de noviembre, y el hueco es el desfase normal
> de una operación de extorsión con plazo de negociación.
>
> **La segunda es la que la evidencia favorece**, porque el reclamo alimentario de diciembre
> corresponde a una intrusión anterior, y porque el propio despliegue del 12 de noviembre no
> aparece en el catálogo en noviembre. **Y de aquí se sigue el motivo por el que `KJ-8`
> importa:** si el desfase entre el hecho y la publicación es de semanas, un campo de fecha de
> ataque que se separa del descubrimiento por 58 minutos no puede estar midiendo el hecho.

## E-2. Lo que distingue a este actor, dicho sin adorno

<!-- cti:detalle -->

**Emperador pertenece a la clase de operación que sí desarrolla su propio utillaje**, y eso lo
separa de la mitad de la cartera reciente. `CTI-2026-072` y `CTI-2026-073` cerraron su nivel
técnico con dos filas de matriz porque aquellas marcas intermedian entre afiliados sin
suministrar cifrador. Este suministra cifrador en Rust con dos compilaciones de clave distinta,
y suministra además un matador de defensas propio construido sobre un proyecto abierto.

**Pero el utillaje propio se apoya en una pieza que no es suya y que no puede ser suya**: un
controlador firmado por Microsoft en 2011, que sigue cargando en Windows 11 al día y que no
está en la lista de bloqueo de controladores vulnerables del propio fabricante. Esa asimetría
—desarrollo propio encima de una pieza de confianza ajena— es la que define la contramedida,
y es la que explica por qué el bloqueo por hash no cabe aquí.

**Y hay un dato de eficacia que conviene no perder**, porque la literatura de esta clase de
herramienta tiende a describirla como imparable. En el incidente investigado, el matador de
defensas **fue bloqueado en todas las máquinas de la primera organización donde apareció**, y
el arranque del cifrador en todas menos dos. La cadena falló por donde siempre: un bloqueo por
fichero, antes de que nada llegase al núcleo. **Un abuso de núcleo sólo es invencible si se
ejecuta**, y para ejecutarse tiene que escribirse en disco primero.

## E-3. Veinte meses entre el vector y su uso, que es el intervalo que esta cartera no mide

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| De la investigación original al catálogo de controladores vulnerables | **11 meses** |
| Del catálogo a la herramienta de código abierto | **3 meses** |
| De la herramienta abierta al primer informe de proveedor sobre su abuso | **4 meses** |
| Del primer informe de proveedor al despliegue por un grupo de extorsión | **14 días** |
| **Total, de la publicación del vector a su uso en extorsión** | **≈ 20 meses** |
| Estrellas y bifurcaciones del repositorio público al 09-12-2026 | **64 y 18** |

<!-- cti:note type="info" -->

> **El tramo corto es el último, y es el que importa.** Entre el informe del segundo proveedor
> —29 de octubre— y el despliegue observado —12 de noviembre— pasan **catorce días**. Los
> once meses iniciales los consumió la cadena de publicación académica y de catálogo; el paso
> de «documentado por un proveedor» a «desplegado por un grupo de extorsión» costó dos semanas.
>
> **Esto es accionable y no es retórico.** Un aviso de proveedor sobre un controlador vulnerable
> concreto da, por este único caso medido, un plazo de orden de semanas, no de meses. `I-4`
> pide convertirlo en una serie: esta cartera tiene veinticinco informes con fecha de
> publicación de vector y fecha de uso observado, y nunca ha calculado la distribución.

## E-4. Qué hacer, por orden de coste

<!-- cti:detalle -->

**Lo primero no cuesta nada y es lo único que cierra el vector de `KJ-1`.** La carga del
controlador exige escribir una ruta de proceso en una clave de registro muy concreta, bajo
`HKLM\SYSTEM\CurrentControlSet\Services\KslD\SharedState`, en el valor `AllowedProcessName`.
Esa escritura **no tiene uso legítimo conocido** en un parque gestionado: el producto se
configura solo. Una regla de auditoría sobre esa clave es de coste nulo y falso positivo casi
nulo, y está en §X-2 con el resto.

**Lo segundo cuesta diez minutos y responde la pregunta que nadie responde.** Tomar los nombres
de proceso de los productos de seguridad, respaldo y análisis que están realmente en el parque,
calcular su FNV-1a de 64 bits en minúsculas con el `Anexo D`, y conservar la tabla. Si en algún
momento se dispone de un ejemplar del matador de defensas, la comparación es inmediata; y si no,
la tabla sirve igual para la próxima herramienta de esta familia, porque la función es la misma
en varias de ellas.

**Lo tercero es una decisión de criterio y conviene tomarla antes de necesitarla.** Si el parque
tiene un control de aplicaciones en modo de lista blanca, el controlador de `KJ-1` se puede
bloquear por su hash **en ese control** sin que eso contamine ninguna lista de indicadores de
adversario. Es la distinción que §X-1.2 desarrolla: el fichero es un objetivo legítimo para una
política de integridad de código, y **no** es un indicador de compromiso.

**Lo cuarto es sectorial, y es el único punto con destinatario chileno concreto.** El racimo de
diciembre apunta a transporte de carga y distribución logística. Para esa clase de organización
en Chile, las dos exposiciones que el incidente investigado explotó de verdad son **el portal de
acceso remoto y la consola de administración del cortafuegos perimetral**, y en los dos casos
con credenciales robadas en otra empresa del mismo grupo empresarial, no con una vulnerabilidad.
El `Anexo F` da el procedimiento.

**Lo quinto es lo que no se debe hacer.** No ingerir los 28 hashes en bloque, por `KJ-2`. No
bloquear el dominio del proveedor de correo cifrado que aparece en una de las direcciones de
contacto, porque es un servicio legítimo de millones de usuarios. Y no tratar la segunda
dirección onion como sitio activo sin leer su estado, por la regla de `CTI-2026-073`.

## E-5. El eje del acceso remoto, otra vez, y con una variante

<!-- cti:detalle -->

**Este actor pivota por el acceso remoto de la víctima siguiente, no por el vector de entrada
de la primera** —el eje de [[cti-eje-accesoremoto]]—, y lo hace con credenciales, no con una
vulnerabilidad. Lo que el proveedor observó fue un guion que probó **seis usuarios con una sola
contraseña** contra un portal de red privada virtual y **cinco pares de credenciales** contra el
inicio de sesión web de la consola del cortafuegos, cuatro días antes del cifrado. Y los dos
objetivos **no pertenecían a la organización ya comprometida, sino a la empresa hermana**.

**La variante respecto de los dos incidentes chilenos de aquel informe es la dirección.** Allí
el acceso remoto fue la puerta de entrada al perímetro. Aquí el acceso remoto de la segunda
víctima fue la puerta de entrada **desde dentro de la primera**: el adversario no atacó el
portal desde Internet con credenciales compradas, sino con credenciales recogidas en una red
afín que compartía administración.

**La consecuencia de arquitectura es desagradable y vale decirla.** Un grupo empresarial con
contraseña de administrador local compartida entre filiales, y con la política de filtrado de
testigos de cuentas locales habilitada —que es lo que el adversario hizo en unas 98 máquinas—
convierte cualquier compromiso de una filial en acceso de administrador en las demás. El
problema no es el portal: es que el portal de la filial B acepte credenciales que viven en la
filial A.

---

# NIVEL OPERACIONAL

## O-1. El expediente en cifras

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Reclamaciones en el histórico propio al 08-12-2026 | **70** |
| Ventana cubierta | **2026-08-12 → 2026-12-08**, 118 días |
| Alta de la marca en el censo | **2026-08-12**, el mismo día de su primera reclamación |
| Cadencia media | **17,8 entradas al mes** |
| Mes de máximo | **octubre, 27** |
| Mes de mínimo | **noviembre, 2** |
| Países distintos en el campo de país | **23** |
| Entradas con el campo de país **vacío** | **17 (24,3 %)** |
| Entradas con dominio válido en el campo de dominio | **20 (28,6 %)** |
| Entradas con el campo de rescate relleno | **0 de 70** |
| Entradas con el campo de volumen de datos relleno | **0 de 70** |
| Entradas con exigencia monetaria explícita en la prosa | **7 (10,0 %)** |
| Horquilla de las exigencias leídas en la prosa | **100.000 a 80.000.000 de dólares** |
| Entradas con contacto del adversario en la prosa | **9 (12,9 %)** |
| Espejos registrados | **2**, uno disponible y otro no |

## O-2. Los cuatro recuentos del mismo sitio, y cuál resiste

<!-- cti:table highlight="62" -->

| Fuente | Cifra que publica | Fecha a la que corresponde | Contraste con el censo propio |
|---|---|---|---|
| Proveedor primario | «más de 60» | finales de noviembre de 2026 | **62 entradas anteriores al 01-12-2026. Corrobora exactamente** |
| Prensa especializada | **63** | publicada el 09-12-2026 | **Corresponde al 02-12-2026 o antes.** Siete entradas, el 11 %, se publicaron después |
| Censo propio | **70** | 08-12-2026 | — |
| Pulso de catálogo abierto | «más de 104 en el último año» | 07-12-2026 | **Excede el censo en un 49 % y contradice al proveedor** |

<!-- cti:note type="warn" -->

> **El sexto sentido de [[cti-recuentos-no-son-medidas]], otra vez y con una variante nueva: la
> caducidad de la cifra no es la fecha del artículo.** La prensa publicó 63 el 09-12-2026 a las
> 06:00. El censo tenía 62 entradas al 02-12 y **70** al 08-12. La cifra no estaba mal: estaba
> **fechada seis o siete días antes de su propia publicación**, y en esa ventana el catálogo
> creció un 13 %.
>
> **Esto no es un error de la prensa**, que relató la cifra del proveedor. Es una propiedad de
> la cadena: el proveedor midió a finales de noviembre, escribió en diciembre y publicó el día
> 9; la cifra viaja con la fecha de medición, no con la de publicación, **y ninguna de las dos
> cabeceras declara la fecha de medición**.
>
> **La regla operativa que se sigue:** una cifra de víctimas tomada de cobertura hay que
> entenderla con la fecha de la medición, no la del artículo; y si la fecha de medición no
> consta, **la cifra sólo sirve como suelo**.

## O-3. La reclamación doblemente reivindicada, y su dirección

<!-- cti:detalle -->

**Una de las 70 entradas tiene su dominio repetido en el catálogo de otra marca, y las dos
fechas están a un día.** El cruce se hizo contra las **10.246** entradas del censo anual de
2026, por dominio válido. Resultado: **un** dominio de los 20 auditables aparece también bajo
otra marca, con publicación de este actor el **06-12-2026** y de la otra el **07-12-2026**.

**La dirección es el tercer eje de `CTI-2026-055`, y es el que casi nadie mide.** Aquí se
resuelve con una consulta: **publicó primero este actor**. Eso descarta que esta entrada sea
material reciclado del otro grupo, y deja abiertas las tres hipótesis habituales —dos accesos
independientes, un afiliado que trabaja para dos marcas, o una reventa de acceso— sin que las
fuentes permitan elegir. Es `G-5`.

**Y la descripción de la entrada corrobora de forma independiente la cifra de la prensa.** La
cabecera que la publicó atribuye una exigencia de **80 millones de dólares** a la cobertura del
proveedor; la descripción del propio catálogo, recogida por nuestra colección, contiene la
exigencia en esa misma cifra, en bitcoin o monero, junto a un inventario de lo supuestamente
sustraído. **Son dos cadenas de custodia distintas que concuerdan**, y eso es lo que `N6` de la
compuerta de enriquecimiento pide antes de contar una coincidencia como segunda fuente.

<!-- cti:note type="warn" -->

> **El alcance real de este instrumento fue del 28,6 %, y hay que decirlo con el hallazgo.**
> El cruce de duplicados anteriores necesita un dominio válido en el campo de dominio. Este
> expediente tiene **50 de 70 entradas sin él**, el **71,4 %**. De modo que el instrumento
> examinó **20** entradas y encontró **una** coincidencia.
>
> **Ni el hallazgo ni el cero valen para las otras 50.** Es el mismo límite que `CTI-2026-073`
> midió sobre el censo completo —193 entradas sin dominio en el campo de dominio—, aquí con
> una proporción mucho peor: allí era el 1,07 % del censo, aquí es el 71,4 % de un actor.
> **Un actor joven cuyo catálogo apenas rellena el campo de dominio es ciego a este
> instrumento**, y conviene comprobar la proporción antes de apoyarse en un cero.

## O-4. Chile y Latinoamérica

<!-- cti:detalle -->

**Chile: cero, y comprobado por tres vías distintas.** La regla de [[cti-prioridad-chile]]
existe porque el campo de país del censo **miente en las dos direcciones**: inventa víctimas
nacionales y pierde víctimas nacionales. Por eso aquí no se consultó sólo el campo:

1. **Campo de país igual a `CL`:** ninguna de las 70.
2. **Dominio terminado en `.cl`:** ninguno de los 20 dominios válidos.
3. **Cadena que remita al país en la descripción, el nombre o el dominio** —el país, el
   gentilicio, las tres ciudades mayores—: **ninguna coincidencia en las 70 descripciones**,
   que se leyeron íntegras.

**La confianza es moderada y no alta, por un motivo concreto.** 17 de las 70 entradas tienen el
campo de país vacío. Las tres vías cubren la descripción, de modo que una víctima chilena con
país vacío **pero descripción explícita** se habría detectado; una con país vacío, descripción
genérica y sin dominio **no**. Hay **13** entradas en esa situación. El cero es, con precisión,
**cero sobre 57 entradas auditables y silencio sobre 13**.

<!-- cti:table highlight="Brasil" -->

| País | Entradas | Proporción |
|---|---|---|
| **Campo vacío** | **17** | **24,3 %** |
| Estados Unidos | 11 | 15,7 % |
| **Brasil** | **8** | **11,4 %** |
| Italia | 5 | 7,1 % |
| Alemania | 4 | 5,7 % |
| Suiza, México, Argentina, Turquía, Suecia, India | 2 cada uno | 2,9 % cada uno |
| Malasia, Uruguay, Francia, Bélgica, Trinidad y Tobago, Chequia, Colombia, Bosnia y Herzegovina, Corea del Sur, España, Vietnam, Albania, Filipinas | 1 cada uno | 1,4 % cada uno |
| **Chile** | **0** | **0,0 %** |
| **Latinoamérica, total** | **14** | **20,0 %** |

## O-5. El reparto sectorial, y el racimo de diciembre

<!-- cti:table highlight="Transporte" -->

| Sector | Entradas | Proporción |
|---|---|---|
| Manufactura | 14 | 20,0 % |
| **Transporte** | **12** | **17,1 %** |
| Gobierno y defensa | 7 | 10,0 % |
| Tecnología | 6 | 8,6 % |
| Comercio minorista y electrónico | 6 | 8,6 % |
| Servicios profesionales | 5 | 7,1 % |
| Agricultura y alimentación | 4 | 5,7 % |
| Energía y servicios públicos | 4 | 5,7 % |
| Otros | 4 | 5,7 % |
| Sin clasificar | 3 | 4,3 % |
| Sanidad | 2 | 2,9 % |
| Educación | 2 | 2,9 % |
| Hostelería | 1 | 1,4 % |

<!-- cti:note type="info" -->

> **El racimo de diciembre es el hallazgo sectorial, y la cobertura no lo menciona.** De las
> **ocho** entradas publicadas entre el 03-12 y el 08-12-2026, **cuatro** están clasificadas en
> transporte, y las cuatro son **transportistas de carga fraccionada estadounidenses**: tres el
> mismo día 3 y la cuarta el día 6. Dos entradas más son logística —distribución para comercio
> electrónico y mensajería—, aunque el censo las clasifique en comercio y en tecnología.
>
> **Lo que la cobertura describe es otro perfil:** una entidad financiera asiática y una
> fabricante de alta tecnología del mismo grupo. Las dos cosas son ciertas y describen momentos
> distintos. **Un informe que sólo leyera la cobertura concluiría que este actor persigue
> servicios financieros y manufactura**, y perdería el sector en el que acumula la mitad de su
> actividad reciente.
>
> **Por qué importa para Chile sin que haya una sola chilena:** el transporte de carga y la
> logística portuaria son sectores con exposición nacional alta, concentración de proveedores y
> dependencias internacionales. La exposición no se hereda del país de la víctima; se hereda del
> sector y de la cadena de suministro. Es la lección sectorial de `CTI-2026-073`, aquí con el
> sector cambiado.
>
> **Y es `G-3`, no un juicio firme:** cuatro entradas del mismo subsector en cuatro días pueden
> ser una campaña o pueden ser un afiliado vaciando una cola. Con 70 entradas no se distingue, y
> el transporte ya era su segundo sector **antes** de diciembre, con 8 de las 62 anteriores.
> **Resuelto el 29-12-2026: el racimo no continuó** (§O-6).

## O-6. Lo ocurrido entre el 9 y el 29 de diciembre

**El catálogo pasó de 70 a 85 entradas y ninguna de las quince nuevas es latinoamericana.** Se contaron una a una en el listado del rastreador el 29-12-2026.

| Sector de las quince entradas | Entradas | Países |
|---|---|---|
| Comercio | 6 | Italia 4, el mismo día · Estados Unidos 2 |
| Servicios financieros | 4 | Estados Unidos 3 · Chipre 1 |
| Transporte | 2 | Estados Unidos 1 · **Trinidad y Tobago 1** |
| Tecnología | 2 | Estados Unidos 1 · Singapur 1 |
| Energía | 1 | Nigeria 1 |

**La más reciente es una transportista de Trinidad y Tobago**, vista el 29-12-2026 a las 08:21 UTC. El grupo declara 406 MB y anuncia la publicación para el 12-01-2027. No hay confirmación de la empresa. Es la segunda reclamación del grupo en ese país.

**Chile sigue en cero**: ninguna de las 85 entradas lleva ese país ni lo nombra en la parte visible de su descripción.

**Los dos casos públicos brasileños de `KJ-14` ya estaban en el catálogo de 70.** Lo nuevo es la lectura de sus capturas por Ransom-ISAC. En el municipal, la consola agrupa equipos de administración, educación, salud y asistencia social; **no se sabe si la consola era de la víctima o la instaló el actor**. En el sanitario, se ven tablas de vacunación y de atención a pacientes.

**Cómo reparte el negocio, según su propia página:** el afiliado se queda con el 90 %, la entrada cuesta 500 dólares y es gratis para antiguos miembros de otro grupo. Prohíbe hospitales, infraestructura crítica y doce países. Sólo la última prohibición se cumple: hay víctimas sanitarias y eléctricas.

---

# NIVEL TÁCTICO

## T-1. La cadena del incidente investigado, fase por fase

<!-- cti:stages title="Del primer guion al cifrado: cuatro días de preparación y un despliegue simultáneo" dwell="next" -->

| Fase | Qué hizo | Con qué | Grado |
|---|---|---|---|
| Acceso inicial | **No consta.** La fuente arranca con el adversario dentro de la entidad financiera | — | `G-1` |
| Reconocimiento | Perfiló procesos y servicios de seguridad, localizó controladores de dominio y enumeró bosque, sitios y relaciones de confianza | Guiones propios, utillaje del sistema | `B2` |
| Ejecución remota | Ejecutó órdenes con redirección de salida al recurso administrativo local, con el patrón característico de una suite pública de ejecución remota | Instrumental de administración de Windows, tareas programadas | `B2` |
| Credenciales | Probó **seis usuarios con una contraseña** contra el portal de red privada virtual y **cinco pares** contra el inicio de sesión web de la consola del cortafuegos, **ambos de la empresa hermana** | Guion propio | `B2` |
| Recolección de credenciales | Datos de inicio de sesión de navegador, claves de la interfaz de protección de datos, histórico de consola, y configuraciones guardadas de cinco herramientas de administración y monitorización | Recolector propio | `B2` |
| Debilitamiento previo | Habilitó la política de filtrado de testigos de cuentas locales en unas **98 máquinas**, la mayoría en una ventana de cuatro horas del **25-10-2026** | Modificación de registro | `B2` |
| Movimiento lateral | Reutilización de credenciales de cuentas locales entre máquinas con la misma contraseña de administrador local | Suite pública de ejecución remota, recursos administrativos | `B2` |
| Túnel y acceso remoto | Red privada virtual de malla legítima, túneles de un proveedor de red de distribución, y una herramienta pública de tunelización con guiones de relevo | Tres herramientas, dos legítimas | `B2` |
| Entrega de la carga | **Troceada en ficheros de extensión propia y reensamblada con una copia binaria**, o descargada de un servidor interno de almacenamiento por el servicio de transferencia inteligente en segundo plano, o por la utilidad de certificados | Utillaje del sistema | `B2` |
| Apagado de defensas | Ejecutó el matador de defensas en modo de pasada única con la opción que deja los servicios deshabilitados | `SystemKiller` | `B2` |
| Despliegue | Creó una tarea programada como sistema, con hora fija y una espera de **1.468 segundos** | Tareas programadas | `B2` |
| Preparación del cifrado | Añadió exclusiones de Defender para dos carpetas temporales, apagó el cortafuegos en todos los perfiles y borró las copias de sombra | Consola, utillaje del sistema | `B2` |
| Persistencia | Clave de ejecución automática con nombre de actualización del sistema, y tareas programadas de comprobación de salida con nombres aleatorios de ocho letras | Registro, tareas programadas | `B2` |
| Volcado posterior | Guardó las tres ramas de registro de credenciales y buscó credenciales de controladora de gestión fuera de banda en el recurso de guiones de dominio | Utillaje del sistema | `B2` |
| Exfiltración | **No consta herramienta ni destino.** La nota amenaza con publicar | — | `G-2` |
| Impacto | Cifrado en modo completo, cambio de fondo de escritorio, nota con exigencia en bitcoin o monero | `Emperador` | `B2` |

<!-- cti:note type="info" -->

> **Dos rasgos de la cadena que no son el cifrador y que sí son accionables.**
>
> **El primero es que las dos organizaciones compartían contador de trabajo.** Los números que
> el adversario incrustó en los nombres de sus guiones de sondeo crecen de forma monótona y
> **continúan la secuencia entre una víctima y la otra**. Eso no es una curiosidad: es la prueba
> de que un mismo operador trabajó las dos redes como un solo encargo, y es lo que sostiene el
> juicio de que el pivote fue deliberado y no oportunista.
>
> **El segundo es la espera de 1.468 segundos.** La tarea se creó para una hora fija y con una
> demora de unos veinticuatro minutos, lo que sitúa la detonación en la madrugada local. **La
> consecuencia defensiva es que el intervalo entre el apagado de las defensas y el cifrado fue
> de menos de media hora**, y en ese intervalo el parque estaba ya sin motores y sin cortafuegos.
> Cualquier detección que dependa del producto de seguridad local llega tarde por diseño; la que
> llega a tiempo es la de la consola central, que ve **apagarse** los agentes.

## T-2. El matador de defensas, en detalle

<!-- cti:detalle -->

**`SystemKiller` es una extensión de un proyecto público, y lo que añade es lo que lo hace
peligroso.** Del proyecto abierto conserva el controlador, la mecánica de carga y el montaje de
registro. Suyo es el resto: el controlador **embebido y cifrado** en su propia sección de datos,
la tabla de objetivos **por valor de dispersión** en vez de por nombre, cuatro modos de
operación, los reintentos y la opción que deshabilita los servicios.

**El ciclo completo, tal como la fuente lo describe:**

1. Descifra el controlador con una operación XOR de **clave de dieciséis octetos**.
2. Lo escribe en una carpeta temporal.
3. Lo carga como **servicio de controlador de núcleo** con nombre propio.
4. Escribe un valor de registro que **autoriza a su propio proceso** a dialogar con el
   controlador. **Éste es el paso cazable**, y está en §X-2.
5. Recorre la lista de procesos, calcula **FNV-1a de 64 bits del nombre en minúsculas** y lo
   busca en una tabla de **1.210 entradas**.
6. Por cada coincidencia envía un código de control; el controlador **termina el proceso desde
   modo núcleo**, lo que esquiva la protección de procesos protegidos y los puntos de
   notificación de objetos que un motor de seguridad usa para defenderse.
7. Reintenta hasta **tres veces**.
8. Con la opción correspondiente, deja los servicios de seguridad en **deshabilitado** y los
   detiene, para que no rearranquen por vigilancia.
9. **Por omisión repite todo el ciclo cada cinco segundos.**

<!-- cti:note type="warn" -->

> **El paso 9 es la receta del proyecto abierto, literalmente.** La documentación de ese
> proyecto advierte que algunos motores rearrancan sus procesos por un servicio de vigilancia y
> **sugiere ejecutar la terminación en bucle contra todos los nombres de proceso conocidos**.
> Eso es exactamente lo que este actor implementó, con bucle de cinco segundos y con la opción
> de deshabilitar servicios encima.
>
> **La conclusión sobre el adversario, que es la que importa:** no resolvió un problema de
> investigación. **Leyó una sugerencia publicada y la implementó.** Eso rebaja la estimación de
> su capacidad de desarrollo de núcleo y sube la de su diligencia en leer la literatura, y las
> dos cosas cambian lo que cabe esperar de él a continuación: **más adopción rápida de vectores
> publicados, no más investigación original.**

## T-3. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Desarrollo de recursos | T1588.002 | Tool | Adopción de un proyecto público de abuso de controlador como base de su matador de defensas. **Asignación nuestra** sobre fuente `B2`, verificada vigente en v20.1 |
| Acceso inicial | T1133 | External Remote Services | Portal de red privada virtual y consola web del cortafuegos de la empresa hermana, con credenciales robadas. **Asignación nuestra** sobre `B2` |
| Ejecución | T1047 | Windows Management Instrumentation | Patrón de ejecución remota con redirección al recurso administrativo local. **Asignación nuestra** sobre `B2` |
| Ejecución, Persistencia, Escalada de privilegios | T1053.005 | Scheduled Task | Tarea con nombre de servicio de actualización, creada como sistema; más once variantes de guion como tareas en un día. **Asignación nuestra** sobre `B2` |
| Persistencia, Escalada de privilegios | T1547.001 | Registry Run Keys / Startup Folder | Clave de ejecución automática con nombre de actualización del sistema, según la configuración del cifrador. **Asignación nuestra** sobre `B2` |
| Persistencia, Escalada de privilegios | T1543.003 | Windows Service | El controlador se carga como servicio de controlador de núcleo con nombre propio. **Asignación nuestra** sobre `B2` |
| Escalada de privilegios | T1068 | Exploitation for Privilege Escalation | Abuso del controlador firmado para obtener ejecución en modo núcleo. **Coincide con la asignación del catálogo público de controladores vulnerables**, verificada vigente |
| Degradación de defensas | T1685 | Disable or Modify Tools | Terminación desde núcleo de procesos de seguridad y deshabilitación de sus servicios. **Asignación nuestra** sobre `B2`. **Sustituye a la revocada T1562.001** |
| Degradación de defensas | T1686 | Disable or Modify System Firewall | Apagado del cortafuegos en todos los perfiles antes de cifrar. **Asignación nuestra** sobre `B2`. **Sustituye a la revocada T1562.004** |
| Degradación de defensas | T1685.001 | Disable or Modify Windows Event Log | El cifrador deshabilita el registro de eventos entre sus acciones previas. **Asignación nuestra** sobre `B2`. **Sustituye a la revocada T1562.002** |
| Degradación de defensas | T1685.005 | Clear Windows Event Logs | El borrado de los registros ya escritos, como acción distinguible de deshabilitar el registro. **Asignación nuestra** sobre `B2`. **Sustituye a la revocada T1070.001** |
| Sigilo | T1140 | Deobfuscate/Decode Files or Information | El controlador viaja cifrado con XOR en la sección de datos y se descifra en ejecución. **Asignación nuestra** sobre `B2` |
| Sigilo | T1027 | Obfuscated Files or Information | Cadenas de configuración ofuscadas con XOR. **Asignación nuestra** sobre `B2` |
| Sigilo | T1036.005 | Match Legitimate Resource Name or Location | Nombres de tarea, de clave de ejecución y de ejecutable que imitan servicios de actualización y de instrumentación del sistema. **Asignación nuestra** sobre `B2` |
| Degradación de defensas, Persistencia | T1112 | Modify Registry | Habilitación de la política de filtrado de testigos de cuentas locales en unas 98 máquinas, y escritura del valor que autoriza el diálogo con el controlador. **Asignación nuestra** sobre `B2` |
| Acceso a credenciales | T1110.003 | Password Spraying | Seis usuarios con una sola contraseña contra el portal de acceso remoto. **Asignación nuestra** sobre `B2` |
| Acceso a credenciales | T1003.002 | Security Account Manager | Volcado de las tres ramas de registro de credenciales. **Asignación nuestra** sobre `B2` |
| Acceso a credenciales | T1555.003 | Credentials from Web Browsers | Objetivo declarado del recolector de credenciales. **Asignación nuestra** sobre `B2` |
| Acceso a credenciales | T1552.001 | Credentials In Files | Configuraciones guardadas de cinco herramientas de administración, y búsqueda de credenciales de gestión fuera de banda en el recurso de guiones de dominio. **Asignación nuestra** sobre `B2` |
| Descubrimiento | T1518.001 | Security Software Discovery | Perfilado de procesos y servicios de seguridad antes del despliegue. **Asignación nuestra** sobre `B2` |
| Descubrimiento | T1482 | Domain Trust Discovery | Enumeración de bosque, sitios y relaciones de confianza. **Asignación nuestra** sobre `B2` |
| Movimiento lateral | T1550.002 | Pass the Hash | Finalidad declarada de la política habilitada en las 98 máquinas. **Asignación nuestra** sobre `B2` |
| Movimiento lateral | T1021.002 | SMB/Windows Admin Shares | Redirección de salida al recurso administrativo y escritura de carga en carpetas remotas. **Asignación nuestra** sobre `B2` |
| Mando y control | T1572 | Protocol Tunneling | Herramienta pública de tunelización con guiones de relevo en las dos organizaciones. **Asignación nuestra** sobre `B2` |
| Mando y control | T1219 | Remote Access Tools | Red privada virtual de malla legítima y túneles de proveedor de red de distribución. **Asignación nuestra** sobre `B2` |
| Mando y control | T1105 | Ingress Tool Transfer | Descarga desde servidor interno por servicio de transferencia en segundo plano y por utilidad de certificados. **Asignación nuestra** sobre `B2` |
| Sigilo, Persistencia, Ejecución | T1197 | BITS Jobs | Transferencia de la carga con el servicio de transferencia inteligente en segundo plano. **Asignación nuestra** sobre `B2` |
| Impacto | T1489 | Service Stop | Detención de servicios de bases de datos, respaldo, correo corporativo y copia de volumen. **Asignación nuestra** sobre `B2` |
| Impacto | T1490 | Inhibit System Recovery | Borrado de copias de sombra, catálogo de respaldo y puntos de restauración. **Asignación nuestra** sobre `B2` |
| Impacto | T1486 | Data Encrypted for Impact | Cifrador en Rust con ChaCha20 y tres modos de cobertura. **Asignación nuestra** sobre `B2` |
| Impacto | T1491.001 | Internal Defacement | Cambio del fondo de escritorio al terminar. **Asignación nuestra** sobre `B2` |
| Desarrollo de recursos | T1583.003 | Virtual Private Server | Servidor alquilado con Cobalt Strike y el kit de Linux, octubre de 2026. Ransom-ISAC |
| Desarrollo de recursos | T1587.001 | Malware | Un solo constructor genera los cifradores de Windows y de Linux. Ransom-ISAC |
| Sigilo | T1070.004 | File Deletion | El cifrador de Linux borra su propio ejecutable. Ransom-ISAC |
| Degradación de defensas | T1685.006 | Clear Linux or Mac System Logs | Vacía el registro del sistema con `journalctl --vacuum-time=1s`. Ransom-ISAC, que cita el identificador anterior, ya revocado |
| Sigilo, Descubrimiento | T1497.001 | System Checks | Comprueba si corre en una máquina virtual antes de cifrar. Ransom-ISAC |
| Descubrimiento | T1135 | Network Share Discovery | Lee los recursos montados y los cifra. Ransom-ISAC |
| Impacto | T1657 | Financial Theft | Extorsión por publicación, con pago en bitcoin o monero. Ransom-ISAC |

<!-- cti:note type="warn" -->

> **Las 31 primeras filas son asignación nuestra, y eso hay que decirlo porque la fuente primaria
> no mapea ninguna técnica.** Las siete últimas, de la versión 1.1, las asigna Ransom-ISAC. Su sección de protección contiene **una sola frase** y **ningún nombre de
> firma**, lo que se aparta del molde habitual de ese proveedor.
>
> **Las 31 están verificadas vigentes contra la versión 20.1 del catálogo**, y **cuatro lo están
> porque la compuerta las rechazó primero.** El primer borrado de esta tabla llevaba
> `T1562.001`, `T1562.002`, `T1562.004` y `T1070.001`, que son los identificadores con que
> cualquiera escribiría hoy «apagar el antivirus», «apagar el registro de eventos», «apagar el
> cortafuegos» y «borrar los registros». **Las cuatro están revocadas en la versión 20.1**, con
> sustitutas `T1685`, `T1685.001`, `T1686` y `T1685.005`, **y las cuatro cambian además de
> táctica**: salen de sigilo y entran en **degradación de defensas**, que es una táctica nueva
> de esta reorganización. Es el primer modo de desviación de `CTI-2026-068` —la revocación— y el
> segundo —el renombrado de táctica— **a la vez y en las mismas cuatro filas**.
>
> **Dos filas más merecen nota.** `T1112` es de **degradación de defensas y persistencia**, no de
> sigilo, y escribirla bajo sigilo sería la desviación de táctica no canónica que `CTI-2026-068`
> midió en un aviso oficial; y `T1588.002` es de **desarrollo de recursos**, que casi nunca se
> mapea en un perfil de extorsión y aquí es la fila que mejor describe al adversario, porque su
> matador de defensas **es** un proyecto de tercero adoptado.
>
> **Ninguna fila lleva su identificador entre acentos invertidos**, por la cuarta trampa de
> marcado que `CTI-2026-068` documentó: con acentos invertidos la tabla queda inextraíble y nada
> bloquea.

---

# NIVEL TÉCNICO

## X-1. La lista de 28 indicadores, medida antes de ingerirla

### X-1.1 El cruce completo

<!-- cti:table highlight="26" -->

| Comprobación | Resultado |
|---|---|
| Hashes publicados en la lista de indicadores de la fuente primaria | **28** |
| Consultados por nosotros en VirusTotal el 09-12-2026 | **28 de 28** |
| **Sin expediente alguno en VirusTotal** | **26 (92,9 %)** |
| Con expediente | **2 (7,1 %)** |
| De esos 2, artefactos del adversario | **0** |
| Cruzados contra el catálogo público de controladores vulnerables | **28 de 28** |
| Coincidencias con un controlador legítimo catalogado | **1** |
| Filas descritas por la propia fuente como «fichero sospechoso» sin declarar capacidad | **11 (39,3 %)** |
| Direcciones IP en la lista | **0** |
| Dominios claros en la lista | **0** |
| Servicios ocultos en la lista | **1**, de los **2** que el censo registra |

<!-- cti:note type="warn" -->

> **La inversión, dicha con precisión.** Los 26 hashes que **sí** son artefactos de este actor
> no tienen expediente en VirusTotal. Los **2** que tienen expediente son **el controlador
> firmado de Microsoft** y **el binario público de una herramienta de tunelización**.
>
> **Eso no invalida la lista**, y conviene no leerlo así. Es consistente con que la herramienta
> no estuviera documentada, que es lo que la fuente afirma, y con que un cifrador compilado con
> clave distinta por víctima no circule por ninguna plataforma pública. **Lo que invalida es una
> suposición del consumidor**: que un hash publicado en un informe de proveedor lleve detrás
> alguna clase de corroboración de tercero. Para los 26 no la hay.
>
> **Y la ausencia de expediente no es ausencia de fichero**, igual que la ausencia en un feed no
> es retirada. Lo único que se mide es que nadie los ha subido.

### X-1.2 El hash que no se debe bloquear, y por qué

<!-- cti:detalle -->

**La fila número ocho de la lista es un controlador de Microsoft con firma válida.** Nuestra
consulta del 09-12-2026 devuelve, sobre ese hash:

- **Firma: verificada.** Cadena de firmantes **Microsoft Corporation → Microsoft Code Signing
  PCA → Microsoft Root Authority**.
- **Producto declarado:** `Microsoft Malware Protection`. **Descripción interna:** `KSLDriver`.
  **Versión de fichero:** `1.1.0013.0`.
- **Veredicto de motores: 2 maliciosos, 0 sospechosos, 67 sin detección**, de 69.
- **Tamaño:** 35.664 octetos. **Primera subida a la plataforma: 08-12-2011**, hace quince años.
- Entre los nombres con que se ha subido figuran varios de **dieciséis caracteres alfanuméricos
  con extensión temporal**, lo que concuerda con la mecánica de escritura en carpeta temporal.

**El catálogo público de controladores vulnerables lo tiene catalogado**, con la categoría
`controlador vulnerable` —no `malware`—, verificado, desde el **26-03-2026**, y con dos
ejemplares en la misma entrada: el que la fuente primaria nombra y un hermano con el nombre
abreviado y metadatos más ricos. **Comprobamos los dos nombres antes de dar por buena la
identificación**, porque confundir un fichero con su hermano de otra versión es el error de
clase que esta cartera ya ha cometido una vez.

<!-- cti:note type="warn" -->

> **La decisión de higiene de este informe, con su razón.** Ese hash **no entra** en
> `ioc_hash.txt`. Va en el `Anexo A.3` con tipo `herramienta`, que por diseño no llega a ningún
> agregado plano de bloqueo.
>
> **No es melindre.** Un parque que ingiera `ioc_hash.txt` en una regla de bloqueo por hash
> estaría bloqueando un componente firmado de Microsoft Defender que **67 de 69 motores dan por
> inocuo y que puede estar presente de forma legítima**. Es exactamente el estrago que la portada
> de este repositorio advierte, y es la cuarta vez que esta cartera lo mide en una lista
> publicada por un tercero.
>
> **Pero el fichero sí es un objetivo legítimo de otra clase de control, y la distinción es la
> aportación.** En una política de integridad de código o de control de aplicaciones —donde lo
> que se decide es *qué se permite cargar*, no *qué se considera malicioso*— bloquear ese
> controlador es correcto y recomendable. **El mismo hash es una contramedida válida en una
> lista blanca y un falso positivo en una lista negra.** La columna de acción permitida del
> `Anexo A` lo dice fila por fila, que es para lo que existe.
>
> **Y el segundo caso es más corriente y más fácil de equivocar:** la fila doce es el binario
> público de una herramienta de tunelización de código abierto, que 54 motores etiquetan como
> herramienta de intrusión **porque lo es**, y que usan legítimamente equipos de administración
> y de prueba de intrusión. Mismo tratamiento, misma razón: `herramienta`, fuera del agregado.

### X-1.3 La trampa de raspado, medida sobre el HTML de la fuente

<!-- cti:detalle -->

**Quien extraiga los indicadores de esa página con una expresión regular obtiene 30 hashes, no
28.** Lo comprobamos descargando el HTML el 09-12-2026 y contando cadenas de sesenta y cuatro
caracteres hexadecimales:

- **30** cadenas distintas en el documento.
- **28** son la lista de indicadores de este actor.
- **2 pertenecen a otros informes del mismo proveedor**, incrustados en la carga de datos que la
  página lleva para sus enlaces relacionados. Una describe un fichero temporal de subida de un
  servidor de aplicaciones; la otra, un ejecutable de otra investigación distinta.
- **Las 2 ajenas no tienen expediente en VirusTotal**, de modo que no se pueden caracterizar más
  allá del contexto en que aparecen, y **no se reproducen en este informe** para no propagarlas
  atribuidas a quien no corresponde.

**El coste del error sería del 7,1 % de filas falsas atribuidas a este actor**, con la misma
magnitud —por coincidencia— que el 7,1 % de filas correctas que no son suyas. Es el riesgo que
la regla de esta cartera sobre tablas de prosa detrás del marcador de indicadores previene desde
dentro; aquí aparece **desde fuera**, en la fuente, y la contramedida es la misma: **leer la
sección de indicadores, no el documento.**

## X-2. Qué cazar, que no es el controlador

<!-- cti:detalle -->

**El controlador es legítimo y firmado, de modo que la señal está en cómo se le habla.** El
catálogo público documenta el mecanismo: el controlador comprueba el nombre del proceso
autorizado leyendo un valor de registro, y el abuso consiste en **escribir ahí la ruta del
proceso del atacante**. La orden de abuso que el catálogo publica es de una línea y la
contramedida se deduce de ella.

**Las siete señales, por orden de fidelidad:**

1. **Escritura o modificación del valor que autoriza el proceso, bajo la clave de estado
   compartido del servicio del controlador.** Fidelidad máxima: **no tiene uso legítimo
   conocido**, porque el producto se configura solo. Es la señal que hay que instrumentar
   primero.
2. **Registro de un servicio de controlador de núcleo cuyo nombre no pertenece al inventario
   de controladores aprobados**, especialmente si el fichero reside en una carpeta temporal.
3. **Carga de un controlador firmado desde una ruta temporal**, con nombre de dieciséis
   caracteres alfanuméricos y extensión temporal. Un controlador legítimo no se carga desde ahí.
4. **Apagones de agente observados desde la consola central**, varios equipos en minutos. Es la
   única señal que sobrevive al ataque, porque el bucle de cinco segundos impide que el agente
   local informe.
5. **Habilitación de la política de filtrado de testigos de cuentas locales** en más de un
   puñado de máquinas, y sobre todo concentrada en horas. En el incidente investigado fueron
   unas 98 en una ventana de cuatro horas.
6. **Reensamblado de un ejecutable a partir de fragmentos con una copia binaria concatenada.**
   La operación es legítima; la concatenación de trece fragmentos en la raíz del disco, no.
7. **Creación de una tarea programada como sistema con nombre de servicio de actualización y
   hora fija de arranque**, con el ejecutable en una carpeta temporal.

<!-- cti:note type="info" -->

> **La señal 4 merece un párrafo propio, porque es la que casi nadie instrumenta.** Con el bucle
> de cinco segundos y la opción de deshabilitar servicios, el agente local **no puede avisar de
> su propia muerte**: se le termina desde el núcleo y no se le deja rearrancar.
>
> **De modo que la detección tiene que vivir fuera del equipo.** Una alerta por *ausencia* de
> latido —tres o más agentes que dejan de reportar en la misma ventana de diez minutos y en el
> mismo segmento— es de coste bajo, no depende de ninguna firma, **y es independiente de qué
> herramienta de esta familia se use**, porque todas producen el mismo efecto. Es lo que `I-2`
> pide incorporar.

## X-3. La recolección propia, y el filtro que exige

<!-- cti:detalle -->

**De las 70 descripciones del catálogo salen indicadores de extorsión que la fuente primaria no
publica.** La fuente primaria lista **un** servicio oculto; el censo registra **dos**. Y la
prosa de las descripciones contiene el canal de contacto, que la lista de indicadores no recoge
en ningún caso.

**Lo medido, en las 70 entradas:**

- **9 entradas (12,9 %)** contienen al menos una dirección de contacto del adversario.
- **Tres direcciones distintas del adversario**, de las cuales la más empleada aparece en **8**
  entradas y está alojada en un **dominio propio bajo el dominio de primer nivel de la
  Federación de Rusia**.
- **10 entradas** contienen un identificador de mensajería anónima; hay **cuatro distintos**, y
  el principal aparece en **7**.
- **2 identificadores de una segunda plataforma de mensajería**, de setenta y seis caracteres.
- **7 entradas (10,0 %)** contienen una exigencia monetaria explícita, entre **100.000 y
  80.000.000 de dólares**, pagadera en bitcoin o monero.

**Corrección del 29-12-2026: el dominio de contacto principal no es del actor.** La versión 1.0
lo llamó propio porque era `.ru`, tenía correo propio y nadie lo señalaba. Esos tres rasgos
describen igual de bien a un proveedor pequeño, y eso es lo que Ransom-ISAC concluye: su política
de envío incluye un segundo dominio con el mismo nombre bajo `.org`. **La prueba que lo decide es
otra:** la nota del ransomware Witch, publicada el 02-03-2026, ya daba un buzón en ese dominio. Lo
que sigue es la medición original, que vale para el proveedor y no para Emperador.

**Sobre ese dominio, medido por nosotros el 09-12-2026:** registro del
**17-08-2025** —un año antes de su primera víctima—, vigencia pagada hasta 2027, servidores de
nombres delegados en un proveedor de red de distribución, **registro de intercambio de correo
propio** que resuelve a la misma dirección que el registro de anfitrión, y **0 de 58 motores lo
señalan**. El rango que la aloja figura como asignación agregada de proveedor en un alojamiento
báltico, **sin declaración de red de distribución ni de difusión por anycast**, lo que lo
distingue del caso de `CTI-2026-044`: aquí el objeto de rango **no** declara punto de presencia.

<!-- cti:note type="warn" -->

> **Y aquí está el hallazgo de higiene que obliga a un filtro, no a una advertencia.** Una
> expresión regular de direcciones de correo sobre esas 70 descripciones devuelve **16
> direcciones**. De ellas:
>
> - **3 son del adversario**, y son indicadores legítimos.
> - **7 pertenecen al propio damnificado** —una transportista—, y aparecen porque el adversario
>   las incluyó en su inventario de lo sustraído.
> - **3 de esas 7 son nominales**, es decir, identifican a una persona física concreta por su
>   dirección de trabajo.
> - Las 6 restantes son direcciones funcionales del damnificado, que tampoco son del adversario.
>
> **La consecuencia general, que vale para cualquier actor y no sólo para éste:** la prosa de
> extorsión de un sitio de filtración **contiene datos personales de la víctima por diseño**,
> porque enumerar lo robado es la forma de la amenaza. Un extractor automático de indicadores
> sobre descripciones de sitios de filtración **publica esos datos con pasos intermedios**, y la
> publicación es irreversible.
>
> **El filtro que esta cartera aplica desde ahora** es el de `CTI-2026-059` convertido en regla
> mecánica: de las direcciones halladas en una descripción, **sólo se conserva la que no comparte
> dominio registrable con la víctima ni con su dominio declarado**, y las demás se descartan sin
> registrarlas en ningún sitio. **Ninguna de las siete se reproduce en este informe**, ni
> censurada, ni contada por separado, ni descrita de forma que permita reconstruirla.

## X-4. Los instrumentos de fechado sobre este expediente, y el sexto defecto

<!-- cti:table highlight="SEXTO" -->

| Instrumento | Qué dice en este expediente | Veredicto |
|---|---|---|
| **Tasa** · hueco vacío entre cadencias | 10, 23, 27, 2, 8 entradas por mes. **El hueco de noviembre es un factor 13,5** | **Útil, y explicado en §E-1.** No es volcado de acumulado |
| **Fechas** · cero por omisión, más de 90 días, el día del alta | Fecha de alta **2026-08-12** y primera entrada **el mismo día**. Ninguna entrada anterior al alta. Una sola entrada ese día | **Sin volcado.** El cuarto discriminante no se dispara |
| **Duplicados anteriores** | **1** coincidencia sobre **20** entradas auditables; **50 de 70 sin dominio válido** | **Alcance 28,6 %.** El hallazgo vale; el cero no vale para las otras 50 |
| **Hueco actor/sitio** | No hay hueco: alta de marca y primera reclamación coinciden en el día | **Necesario y no suficiente**, como `CTI-2026-073` dejó escrito |
| **Primera observación del feed de mando y control** | El catálogo de indicadores observa sus dos servicios ocultos el **19-11-2026**, **99 días** después del alta de la marca | **Mide al sensor, no al adversario.** El retraso más grande que esta cartera ha medido |
| **SEXTO · la fecha de ataque, degenerada en esta marca** | **Las 70 entradas tienen fecha de ataque anterior a su descubrimiento, con mediana de 57,7 minutos.** 60 de 70 dentro de dos horas; **ninguna más allá de un día**. En ALPHV, el mismo campo da **mediana de 70,3 días** sobre 731 entradas | **No es una medida AQUÍ, y sí lo es allí.** Defecto por marca, con umbral y control positivo, descrito abajo |

<!-- cti:note type="warn" -->

> **El sexto defecto, y es el más engañoso de los seis porque el campo parece exactamente lo
> que un analista necesita.** El censo publica, por entrada, una *fecha de ataque* junto a la
> fecha de descubrimiento. Es el campo con el que se calcularía el tiempo entre el cifrado y la
> publicación, que es una medida central en esta clase de trabajo.
>
> **Medido sobre las 70 entradas de esta marca: aquí no mide eso.** La fecha de ataque es
> **siempre anterior** a la de descubrimiento, y la diferencia es de **minutos u horas**, no de
> semanas: mediana de **57,7 minutos**, **85,7 % dentro de las dos horas**, y **ninguna entrada
> más allá de un día**. El campo colapsa sobre el sello del recolector.
>
> **Pero el defecto no es del campo, es de la marca, y eso lo descubrió el control positivo.**
> Esta cartera ya había tocado este campo: `CTI-2026-062` lo usó sobre las 731 entradas de ALPHV
> y publicó la prueba «si la fecha de ataque es **posterior** al descubrimiento, es artefacto».
> Pasamos las dos pruebas por los dos expedientes:
>
> | Medición | ALPHV, 731 entradas | Emperador, 70 entradas |
> |---|---|---|
> | Fecha de ataque **posterior** al descubrimiento | 6 **(0,8 %)** | **0 (0,0 %)** |
> | Fecha de ataque **igual** al descubrimiento | 46 (6,3 %) | 0 (0,0 %) |
> | Fecha de ataque **anterior** al descubrimiento | 679 **(92,9 %)** | **70 (100 %)** |
> | **Mediana del adelanto** | **70,3 días** | **57,7 minutos** |
> | Adelanto superior a 30 días | 386 | **0** |
>
> **En ALPHV ese campo lleva información real**: un adelanto mediano de setenta días es
> precisamente el intervalo que cabe esperar entre un cifrado y su publicación. **En Emperador no
> lleva ninguna.** El campo está poblado de verdad en unas marcas y degenerado en otras, y la
> prueba de `CTI-2026-062` **no distingue los dos casos**: aplicada a Emperador da cero
> incoherencias y declara limpias las 70 entradas.
>
> **El instrumento que se sigue, con su umbral.** Antes de usar la fecha de ataque de una marca,
> calcular la **mediana del adelanto** sobre su histórico completo y compararla con la cadencia
> de publicación de esa misma marca:
>
> - **Mediana de orden de minutos u horas, y techo por debajo de unos pocos días** ⇒ el campo es
>   un segundo sello del recolector. **No usar para fechar nada.**
> - **Mediana de orden de semanas** ⇒ el campo es una fecha declarada. Usable, con el correctivo
>   de `CTI-2026-062` para las entradas incoherentes.
>
> **Esto no mueve ningún juicio ya publicado**, y se comprobó: la prueba de `CTI-2026-062`
> sigue siendo correcta sobre el expediente para el que se escribió —ahí el campo sí mide—, y
> sus seis entradas incoherentes siguen siendo seis. Lo que se añade es el **punto ciego** de esa
> prueba, que esta marca exhibe al 100 %.

## X-5. El cifrador

<!-- cti:detalle -->

**Escrito en Rust, cifra con ChaCha20 y lleva la clave dentro.** La fuente primaria encontró
**dos compilaciones con claves distintas**, de **32 octetos**, fija por compilación, con un
nonce aleatorio por fichero guardado en un pie al final del fichero cifrado.

**Tres modos de cobertura**, y el que se use cambia por completo la posibilidad de recuperación:
cabecera —el modo por omisión, sólo los primeros **4.096 octetos**—, parcial —la primera
mitad— y completo. **En el incidente investigado se usó el modo completo.**

**Antes de cifrar, apaga lo que permitiría recuperarse o diagnosticar:** copias de sombra,
catálogo de respaldo, puntos de restauración y registros de eventos; detiene servicios de bases
de datos, respaldo, correo corporativo y copia de volumen, más **32 procesos nombrados**;
deshabilita el administrador de tareas, el editor del registro, el modo seguro y el cortafuegos.
Puede cifrar recursos compartidos de red.

**Dos ausencias en su configuración que son datos, no lagunas.** No hay **servidor de mando y
control** y no hay **dirección de monedero**. Lo primero explica que la lista de indicadores no
contenga ni una dirección IP ni un dominio claro: **no hay infraestructura de mando que
publicar.** Lo segundo explica que el pago se negocie por correo y por mensajería anónima, y
conecta con §X-6.

**Y la exclusión geográfica es de doce países** de la Comunidad de Estados Independientes y su
entorno: Armenia, Azerbaiyán, Bielorrusia, Georgia, Kazajistán, Kirguistán, Moldavia, Rusia,
Tayikistán, Turkmenistán, Ucrania y Uzbekistán. La fuente primaria deduce de ahí un origen y
**lo declara expresamente de baja confianza**. La versión 1.0 añadía la señal del dominio de
contacto; **esa señal se retira** (§X-3) y la confianza sigue siendo baja.

## X-6. Cómo contacta la víctima, y la grieta que abre en nuestro propio criterio de triaje

<!-- cti:note type="warn" -->

> **Corregido el 29-12-2026: el portal existe.** El segundo servicio oculto, que la versión 1.0
> tomó por un espejo de ficheros, es una página de acceso que pide el código de veinte caracteres
> de la nota. Ransom-ISAC la visitó y tiene capturas desde finales de octubre. No se describe como
> chat: la negociación sigue por mensajería anónima, aunque el grupo ofrece a sus afiliados un
> panel con conversaciones de negociación.
>
> **Emperador deja de ser contraejemplo del criterio de `CTI-2026-042`**: tiene portal y es una
> operación, que es lo que el criterio predice. Lo que sigue se conserva como registro del
> razonamiento de la versión 1.0. La predicción sobre el portal queda sin valor de prueba, porque
> ya existía cuando se escribió (`I-5`).

<!-- cti:detalle -->

**El criterio de triaje de `CTI-2026-042` dice que el contacto por portal indica una operación y
el contacto por correo indica una herramienta.** Es el más barato y el más discriminante de sus
siete criterios, y veintiún informes de esta cartera lo citan.

**Este actor lo contradice de frente.** Contacta **por correo y por mensajería anónima**, sin
portal de víctima, y sin embargo tiene sitio de filtración con 70 reclamaciones, manifiesto de
plataforma de afiliados, cifrador propio en Rust con dos compilaciones, y un matador de defensas
desarrollado encima de un proyecto abierto. **Por el criterio sería una herramienta; por todo lo
demás es una operación.**

<!-- cti:note type="warn" -->

> **La corrección del criterio, que es lo que este informe le debe a `CTI-2026-042`.** El
> criterio no era falso: estaba **mal acotado**. Lo que el contacto por correo discrimina no es
> «herramienta frente a operación», sino **madurez del aparato de negociación**.
>
> **Enunciado corregido, para los informes siguientes:** el portal de víctima indica que el actor
> ha industrializado la negociación, lo que requiere desarrollo, alojamiento oculto estable y
> personal; el correo indica que no lo ha hecho **todavía**, o que ha decidido no hacerlo. **Es
> un indicador de fase, no de naturaleza.** Para distinguir herramienta de operación, el
> discriminante que se sostiene es el que este expediente sí exhibe: **sitio de filtración propio
> con catálogo creciente y utillaje propio versionado.**
>
> **Y la predicción falsable que se sigue**, para que esto no sea una racionalización: si el
> enunciado corregido es cierto, **este actor debería estrenar portal de víctima dentro de su
> primer año**, porque todo lo demás de su aparato ya está industrializado. Si a agosto de 2027
> sigue negociando sólo por correo, el enunciado corregido es tan flojo como el original y hay
> que buscar otro. `I-5` lo anota con fecha.

## X-7. El kit de Linux y el servidor donde apareció

**Un servidor alquilado en Rusia reunió en octubre de 2026 un Cobalt Strike pirateado y el kit de cifrado de Linux.** Lo describe Ransom-ISAC a partir de datos de escaneo, sin contactar con él.

| Hecho | Fechas | Grado que da la fuente |
|---|---|---|
| Servidor de control de Cobalt Strike, con certificado de una copia pirateada pública | 1 a 12 de octubre de 2026 | Confirmado |
| Directorio abierto con cifrador, descifrador y sus contraseñas | 16, 19 y 23 de octubre | Confirmado |
| Mismo operador que una dirección anterior, por claves SSH y certificados idénticos | 30 de agosto a 16 de septiembre | Confirmado; el traslado, probable |
| Vínculo con **las demás** direcciones de Cobalt Strike que el artículo enumera | — | **Ninguno demostrado, y la fuente lo dice** |

**Cómo se comporta el cifrador de Linux.** Se ejecuta en segundo plano, comprueba si está en una máquina virtual, detiene seis servicios y 32 procesos, vacía el registro del sistema, cifra con ChaCha20 y se borra. La extensión y la nota comparten un identificador de quince caracteres. No tiene capacidad de red: **no exfiltra ni recibe órdenes**, de modo que los datos salen por otra vía.

**Dónde deja lo robado.** Usa servicios públicos de intercambio de archivos y, en dos casos, dominios dedicados. Dos servidores tenían directorios abiertos con material de víctimas; que los controle el operador es probable, no seguro. En uno de ellos había además una consola de ARTEX (`CTI-2026-019`), y **la fuente advierte de que su uso por Emperador no está probado**.

---

## 14. Brechas y necesidades de información

### 14.1 Brechas (G-*)

| Id | Brecha | Por qué importa | Cómo se cerraría |
|---|---|---|---|
| `G-1` | **No se conoce el vector de acceso inicial.** La fuente primaria arranca con el adversario dentro, y Ransom-ISAC declara lo mismo el 15-12-2026 | Sin vector no hay prevención, sólo detección. Y los perfiles automatizados que circulan rellenan el hueco con cinco vulnerabilidades **no ligadas a ningún incidente** | Informe de respuesta a incidentes de cualquier víctima, o una ampliación del proveedor |
| `G-2` | **No se conoce la herramienta de exfiltración.** El destino queda resuelto en parte: servicios públicos de archivos y dos dominios dedicados (§X-7) | Determina si hay detección posible en salida de datos, que es la última oportunidad antes del cifrado | Ídem |
| `G-3` | **CERRADA el 29-12-2026: el racimo de transporte de diciembre no continuó** (`KJ-7`, §O-6) | Decide si el aviso sectorial de §E-4 es urgente o es contexto | Dos semanas más de catálogo; si el sector sigue concentrado, es campaña |
| `G-4` | **La afirmación de desarrollo asistido por inteligencia artificial no es evaluable** con las fuentes disponibles | La cartera no puede ni confirmarla ni refutarla, y es el tipo de afirmación que se propaga sin medirse | Publicación de los guiones, o del razonamiento que sostiene la inferencia |
| `G-5` | **No se sabe por qué un reclamo está doblemente reivindicado** | Distingue dos accesos independientes, un afiliado que trabaja para dos marcas, y una reventa de acceso | Comparación de los dos inventarios de datos reclamados |
| `G-6` | **Se desconocen los 1.072 objetivos sin resolver** de la tabla del matador de defensas | Un fabricante no puede saber si es objetivo. El `Anexo D` da el método para resolver algunos; no los resuelve | Publicación de la tabla, o aplicación del `Anexo D` sobre un ejemplar |
| `G-7` | **No se sabe si Microsoft incorporará el controlador a su lista de bloqueo** | De ello depende que `KJ-1` siga siendo un problema abierto o pase a ser histórico | Vigilancia de la lista de controladores vulnerables bloqueados |

### 14.2 Necesidades de información (I-*)

| Id | Qué se pide | Disparador | Quién lo puede dar |
|---|---|---|---|
| `I-1` | **Medir el sexto instrumento de fechado sobre el censo completo**, marca por marca, con el umbral de §X-4 | Antes de que cualquier informe de esta cartera vuelva a usar el campo de fecha de ataque | Esta cartera, con una consulta por marca |
| `I-2` | **Incorporar a la vigilancia diaria la alerta por ausencia de latido**: tres o más agentes que dejan de reportar en diez minutos y en el mismo segmento | Inmediato. Es la única señal que sobrevive a esta clase de herramienta | Equipo de operaciones de seguridad |
| `I-3` | **Comprobar cada quince días el estado y el título de los dos espejos** | Vigilancia ordinaria. Un título de incautación sobre un espejo disponible es el caso de `CTI-2026-073` | Esta cartera |
| `I-4` | **Calcular la distribución del intervalo entre publicación de un vector y su uso observado**, sobre los informes de la cartera que tienen las dos fechas | Este informe mide 20 meses en un caso y 14 días en su último tramo. Un caso no es una distribución | Esta cartera |
| `I-5` | **RETIRADO el 29-12-2026: el portal ya existía** | La comprobación de agosto de 2027 no probaría nada (§X-6) | Esta cartera |
| `I-6` | **Vigilar la aparición de marca nueva con solape alto contra estas 70 víctimas** | Firma positiva de rebautizo de `CTI-2026-055` | Esta cartera |
| `I-7` | **Confirmación o desmentido de cualquiera de las organizaciones reclamadas** | En cuanto exista. Hoy ninguna ha confirmado nada a esta cartera | Las organizaciones |
| `I-8` | **Observar de nuevo cualquiera de los cuatro servidores de `A.7`** | Convertiría una pista de búsqueda histórica en indicador de bloqueo | Esta cartera |

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:note type="warn" -->

> **Este anexo separa tres cosas que la lista de origen mezcla**, y la separación es el producto:
> los artefactos del adversario, los dos ficheros legítimos de los que abusa, y los indicadores
> de recolección propia que la fuente primaria no publica.
>
> **Los 26 artefactos del adversario van con tipo de hash y llegan al agregado de bloqueo.** Los
> **2** ficheros legítimos van con tipo `herramienta` y **no llegan a ninguna lista**, por §X-1.2.
>
> **Y una advertencia sobre la caducidad de los 26.** El cifrador se compila con clave distinta
> —la fuente encontró dos compilaciones— y 26 de los 28 hashes no tienen expediente en ninguna
> plataforma pública. **Un hash de este actor envejece en días, no en meses.** Lo que no caduca
> es §X-2.

### A.1 Artefactos del adversario

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `46e1dbba4a2fecc48c5f9208b7af92fb37f5fa2f15a81a82c10b2ea79c838c09` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Cifrador Emperador | Fuente primaria `B2`; sin expediente en VirusTotal al 09-12-2026 |
| `697ee40f82162ad7564b783b448d5a5dfcc15831de33cddd259a06b87486e37e` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Cifrador Emperador | Ídem |
| `bda90aee9f42ba50180dba54da51ca2ef626827c04098b327dbfd0f7ef9a1499` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Cifrador Emperador | Ídem |
| `f08ebe99b6231af171634a818528d5c5a5ea905168b0a9abfed45d11076ba5c5` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Cifrador Emperador | Ídem |
| `3ff95641a592d3e22361b6ebf3961eb05003dc1405429c2f35fe9c2c576665aa` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Cifrador Emperador, **compilación con clave distinta de las anteriores** | Ídem |
| `d336264a61c9931a4309b195b7c438884b3bdb367387ccd9970eb2b8760eda29` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Matador de defensas SystemKiller | Ídem |
| `e7ab5096638ae37fd4aff9fd88246545dc0114c2cfe196315cad697ab266f209` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Matador de defensas SystemKiller, segunda variante | Ídem |
| `67efd370b6507d86faccc5dc1e7cae5a292c0bd9d233d057270ab42d1eebd834` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Fragmento del cifrador para reensamblar | Ídem |
| `86270d5238e50291a0d7eee02f8b0ca7d5f46acb12e19193276fbe84be3835e0` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Fragmento del cifrador para reensamblar | Ídem |
| `e548f29d613f1122e3825f9c7df1b9d737ba8762b1601b4cd87712dc7e50174b` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje, no bloqueo automático.** La fuente lo declara sólo «fichero sospechoso», **sin capacidad declarada** | Ídem. Una de las 11 filas sin juicio de §X-1.1 |
| `0341ea3547026e11c08588cb4b9b6dc9169addc68a593ade7beba57c8a6d9d96` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Guion de prueba de credenciales contra portal de acceso remoto y consola de cortafuegos | Ídem |
| `9cd466213a2b2e34bc2383376513c029214564965d4a5697aac73a7c7b2c87e5` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Guion de sondeo de controladores de dominio y puertos | Ídem |
| `09077c552fa94b02c9396b9a2fefa4b8051688b8c6e7b1c22e3ffebd61451444` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Lanzador de relevo de túnel | Ídem |
| `347af99d39406f413365f48e25040a46c6df2da6cba7374b87de9450d2fdd704` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Lanzador de relevo de túnel | Ídem |
| `d26e18cff41a2da66930608ff32af38d32ec9a394e5c26c453167b2a74d7be57` | `sha256` | 2026-12-09 | 2026-12-09 | **Bloqueo.** Lanzador de relevo de túnel | Ídem |
| `a31004863e9a8bcf57cdf3a9a235053b23a4698969554f423715a96d99e1312c` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ligado a tarea programada de comprobación de salida; **sin capacidad declarada** | Ídem |
| `f854c1ff1d5054cb776f868fd7bde05ea1ae9cbc172d47692a2c29bd4cc45ade` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `181485298c81ea3f7ae87bb6ed21cb7332095ec61f0564d87c898afaf6ebed30` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `224855163fdea724362aa6662ae326219e8259966f2cc7e505441d5c6132992e` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `a1af2240f36f98a03ae1a0640dda065053145f16f74f75bc37d6927f33d5bea7` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `863efda421830bdbead4d1ca075a81a1b7f7a2aca4b66cac4fa56631c6859402` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `3c52d148996a9e666b1906fbb85f7d4690aae8126c1af9d012f56ecb53e90522` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `91fe3f9a08edccae401f318bdfcca90b1307cd72b9652ba2f925af786c0e1ed6` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `a721db30b9d6df796aa3249aca6e0990da66d9b9da93b8d04c1e6621ec6a68f3` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `f9f16a36f2c13b6764aaee0ce8b71fdfd7f277f1501cdaddc729493dafe2fb1f` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |
| `65ec3a21ec039f2c9bf6593eebf4332549650fb53c00281d9629ec3bf706c445` | `sha256` | 2026-12-09 | 2026-12-09 | **Detección y triaje.** Ídem, sin capacidad declarada | Ídem |

### A.2 Puntos de publicación

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `emprdr4p7iwlhpky33tswt3k2qdeljyjcdpoysabudmmrz4z32laexad[.]onion` | `domain` | 2026-08-12 | 2026-12-09 | **Vigilancia autorizada.** Sitio de filtración, marcado **disponible** y con título propio del actor. Bloqueo sin efecto práctico: servicio oculto | Telemetría propia del catálogo, 09-12-2026. **Coincide carácter por carácter con el único indicador de red de la fuente primaria** |
| `emprdrcfhpvym7uwqvxky6ympquibzxfxuor6qeexk7lz3sxz5t2ubqd[.]onion` | `domain` | 2026-08-12 | 2026-12-09 | **Vigilancia autorizada.** **Portal de víctimas**, con acceso por el código de la nota; también sirve ficheros. El 09-12 constaba como no disponible y el 29-12 RansomLook lo da por activo. **La fuente primaria NO lo publica** | Ransom-ISAC y telemetría propia. Recolección propia: aparece además en la descripción de una entrada, la del 23-10-2026 |

### A.3 Lo que abusa y NO es suyo — fuera de todo agregado de bloqueo

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `d5764d24e78914ab2a9db6b24e323342d0b37998f43add1a9e49b00992b0d645` | `herramienta` | 2011-12-08 | 2026-12-09 | **JAMÁS bloquear como indicador de adversario.** Controlador de apoyo de Microsoft Defender, **firma verificada de Microsoft**, producto Microsoft Malware Protection, versión 1.1.0013.0, 35.664 octetos. **67 de 69 motores no lo señalan.** Bloqueo legítimo **sólo** en una política de integridad de código o control de aplicaciones, nunca en una lista de indicadores | **Medición propia en VirusTotal, 09-12-2026**, más el catálogo público de controladores vulnerables, categoría `controlador vulnerable` |
| `e788f829b1a0141a488afb5f82b94f13035623609ca3b83f0c6985919cd9e83b` | `herramienta` | 2024-10-07 | 2026-12-09 | **No bloquear como indicador de adversario.** Binario público de una herramienta de tunelización de código abierto, de uso legítimo en administración y pruebas de intrusión. 54 de 70 motores la etiquetan como herramienta de intrusión, **que es lo que es**. Detección con revisión de contexto | **Medición propia en VirusTotal, 09-12-2026** |
| Red privada virtual de malla basada en WireGuard, de proveedor comercial | `servicio` | 2026-11-08 | 2026-12-09 | **Detección de instalación no autorizada.** Producto legítimo. **No bloquear el servicio** sin decisión de política: puede estar en uso legítimo | Fuente primaria `B2` |
| Servicio de túneles de un proveedor de red de distribución | `servicio` | 2026-11-08 | 2026-12-09 | **Detección de uso no autorizado.** Servicio legítimo de uso masivo. **Bloquear el proveedor rompería tráfico propio** | Ídem |
| Suite pública de ejecución remota y su patrón de nombres de salida | `herramienta` | 2026-11-08 | 2026-12-09 | **Detección por patrón, no bloqueo.** Es utillaje legítimo de administración y de pruebas | Ídem |

### A.4 Patrones de caza — lo que no caduca

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| Escritura en `HKLM\SYSTEM\CurrentControlSet\Services\KslD\SharedState`, valor `AllowedProcessName` | `clave` | 2026-03-26 | 2026-12-09 | **Alerta inmediata. Fidelidad máxima: sin uso legítimo conocido.** Es el paso que convierte un controlador firmado en acceso al núcleo (`KJ-1`, §X-2) | Catálogo público de controladores vulnerables, verificado |
| Código de control `0x222044` dirigido a ese controlador | `pattern` | 2026-03-26 | 2026-12-09 | **Caza.** Expone primitivas de lectura de memoria física y virtual | Ídem |
| Servicio de controlador de núcleo registrado con el nombre `SystemKiller` | `pattern` | 2026-12-09 | 2026-12-09 | **Alerta inmediata** | Fuente primaria `B2` |
| Tarea programada `WUCache` creada como cuenta de sistema, con hora fija y ejecutable en carpeta temporal | `pattern` | 2026-11-12 | 2026-12-09 | **Alerta inmediata** | Ídem |
| Clave de ejecución automática con el nombre `WindowsUpdate` apuntando a un ejecutable fuera de la ruta del sistema | `pattern` | 2026-11-12 | 2026-12-09 | **Alerta** | Ídem |
| Tareas programadas con nombre de **ocho letras minúsculas aleatorias** que resuelven nombres de servicios de túnel | `pattern` | 2026-11-08 | 2026-12-09 | **Caza** | Ídem |
| `LocalAccountTokenFilterPolicy` puesta a 1 en más de cinco equipos dentro de una misma ventana de horas | `pattern` | 2026-10-25 | 2026-12-09 | **Alerta.** En el incidente investigado fueron unas 98 máquinas en cuatro horas | Ídem |
| Carga de un controlador **firmado** desde una ruta temporal, con nombre de **dieciséis caracteres alfanuméricos** y extensión de fichero temporal | `pattern` | 2026-12-09 | 2026-12-09 | **Alerta.** Un controlador legítimo no se carga desde ahí | **Derivación propia** de los nombres de subida del controlador, §X-1.2 |
| Reensamblado de un ejecutable por concatenación binaria de **trece** fragmentos en la raíz del disco | `pattern` | 2026-11-12 | 2026-12-09 | **Alerta** | Fuente primaria `B2` |
| Adición de exclusiones de Defender para carpetas temporales seguida, en menos de treinta minutos, de borrado de copias de sombra | `pattern` | 2026-11-12 | 2026-12-09 | **Alerta inmediata.** La secuencia es la firma, no cada paso | Ídem |
| **Ausencia** de latido de tres o más agentes de seguridad en diez minutos y en el mismo segmento | `pattern` | — | — | **Alerta inmediata.** **La única señal que sobrevive a esta clase de herramienta** (`I-2`, §X-2) | **Derivación propia** |
| Valor FNV-1a de 64 bits del nombre de proceso en minúsculas, como índice de tabla de objetivos | `pattern` | 2026-12-09 | 2026-12-09 | **Procedimiento de auditoría propia.** Tabla completa en el `Anexo D` | **Cálculo propio** |

### A.5 Canal de extorsión — recolección propia, no publicado por la fuente primaria

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `xdlmfao@morke[.]ru` | `email` | 2026-09-19 | 2026-10-21 | **Sólo detección en pasarela de correo.** Una coincidencia **en cualquier dirección** significa que alguien de la organización está en contacto con el operador, es decir, que el incidente ya ocurrió. **No es un indicador de prevención** | **Recolección propia** sobre 70 descripciones del catálogo: aparece en 8 de las 9 entradas con contacto |
| `morke[.]ru` | `servicio` | 2025-08-17 | 2026-12-29 | **NUNCA bloqueo como indicador de este actor.** Proveedor de correo compartido, usado también por otro ransomware. Alerta con revisión si aparece en la pasarela. **La versión 1.0 lo daba por bloqueable y se corrige** | Ransom-ISAC, PCrisk y medición propia (`KJ-11`) |
| `188.127.247.117` | `artefacto` | 2026-12-09 | 2026-12-09 | **Detección, NO bloqueo.** Resuelve el anfitrión y el intercambiador de correo del dominio anterior. **El rango es asignación agregada de proveedor**, de modo que el bloqueo alcanzaría a terceros, y bloquear el buzón de negociación no protege nada | **Medición propia** del objeto de rango, no del nombre del sistema autónomo (`CTI-2026-044`) |
| `emperadorlol@proton[.]me` | `email` | 2026-10-11 | 2026-12-06 | **Sólo detección.** **JAMÁS bloquear el dominio del proveedor**: es un servicio de correo legítimo de uso masivo. El indicador es la dirección completa | **Recolección propia**: 3 de 70 entradas |
| `kajsdsalkufsaoiuairw7@outlook[.]com` | `email` | 2026-09-23 | 2026-09-23 | **Sólo detección.** Misma salvedad: el dominio es un servicio legítimo | **Recolección propia**: 1 de 70 entradas |
| `05651c7323273b723588d47455471ee9e27feb5187a30f2933554a705aacb38358` | `artefacto` | 2026-09-23 | 2026-12-06 | **Caza y correlación.** Identificador de mensajería anónima del operador, el más usado: **7 de 70 entradas**. No bloqueable: la red no pasa por el perímetro | **Recolección propia** |
| `05690c095fbbc61a04e6bdb09d92c535f4866f571db2e2d54e31bbb245ac886d43` | `artefacto` | 2026-10-23 | 2026-10-23 | **Caza y correlación.** Segundo identificador del operador | Ídem |
| `052a5fe97f7b1822c2225ba884b5f719c07ec99da7d838421a20958938f54cb539` | `artefacto` | 2026-09-28 | 2026-09-28 | **Caza y correlación.** Tercer identificador | Ídem |
| `054e5b6edf03e8ba012626b5dcd83a7dd47a046760bcd9b9b32d02a039d24d9608` | `artefacto` | 2026-08-22 | 2026-08-22 | **Caza y correlación.** Cuarto identificador | Ídem |
| `3D6EF83C3C4517FE42B212A934D4B08579A5F20522828C4E4818EA117F53063377C4D769640B` | `artefacto` | 2026-09-28 | 2026-09-28 | **Caza y correlación.** Identificador de una segunda plataforma de mensajería | Ídem |
| `852E34CBEBA2D40FD21BAC9F9E588B5194DBA9F31CACF9ECE316403120BE18765D22A8A453C4` | `artefacto` | 2026-08-22 | 2026-08-22 | **Caza y correlación.** Segundo identificador de esa plataforma | Ídem |
| Exigencia de pago en bitcoin o monero **sin dirección de monedero en la configuración del cifrador** | `artefacto` | 2026-12-09 | 2026-12-09 | **Análisis.** Explica que la lista de indicadores no tenga ni una dirección IP ni un dominio claro: **no hay infraestructura de mando que publicar** (§X-5) | Fuente primaria `B2` más recolección propia |

### A.7 Publicados por Ransom-ISAC el 15-12-2026 *(añadidos en la versión 1.1)*

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `910d1bd6d70afa32917a6253559d03c33704dbdb184f5a3f8787ed99fe1a27b0` | `sha256` | 2026-10-16 | 2026-12-15 | **Bloqueo.** Cifrador de Linux | Ransom-ISAC `B2` |
| `7925b7dda0298a92c3d20d727b8e6467aa0d2243709e865fd5d2d91eb1770d0c` | `sha256` | 2026-08-19 | 2026-12-15 | **Bloqueo.** Cifrador de Windows compilado el 19-08-2026 | Ídem |
| `137544471f653ac4914330b6b8a6b95961fd49174bae80df08fa64c08b65d8a9` | `sha256` | 2026-09-20 | 2026-12-15 | **Bloqueo.** Cifrador de Windows compilado el 20-09-2026 | Ídem |
| `dafdf6f52fc9c256298d770b535aed6a8cc444cb61dd04ce4f301af48587b946` | `sha256` | 2026-10-13 | 2026-12-15 | **Bloqueo.** Cifrador de Windows compilado el 13-10-2026 | Ídem |
| `89.19.223[.]126` | `artefacto` | 2026-10-01 | 2026-10-23 | **Búsqueda histórica del 01-10 al 23-10-2026. NUNCA bloqueo automático**: sin observación posterior. Servidor de Cobalt Strike y directorio con el kit de Linux | Ransom-ISAC, confirmado |
| `89.19.223[.]121` | `artefacto` | 2026-08-30 | 2026-09-16 | **Búsqueda histórica. NUNCA bloqueo automático.** Dirección anterior del mismo servidor | Ransom-ISAC, traslado probable |
| `31.59.220[.]14` | `artefacto` | — | — | **Búsqueda histórica de descargas. NUNCA bloqueo automático**: la fuente no fecha la observación. Directorio abierto con archivos de una víctima | Ransom-ISAC, control por el operador probable |
| `172.81.133[.]169` | `artefacto` | 2026-12-09 | 2026-12-09 | **Búsqueda histórica de descargas. NUNCA bloqueo automático**: una sola observación. Directorio abierto con quince archivos de una víctima | Ídem |
| `lumitakes5gcreatinedaily[.]xyz` | `domain` | 2026-10-30 | 2026-12-15 | **Bloqueo.** Dominio registrado para publicar los datos de una víctima | Ransom-ISAC `B2` |
| `itsfileditchfiles[.]st` | `artefacto` | 2026-10-23 | 2026-12-15 | **Alerta con revisión. NUNCA bloqueo automático**: el nombre coincide con el de un servicio público de archivos y no se ha descartado que lo sea | Ransom-ISAC lo da por dedicado; la reserva es nuestra |
| `asojfdhaslkfjsasafyw@onionmail[.]org` | `email` | 2026-12-15 | 2026-12-15 | **Sólo detección.** Contacto en una reclamación argentina. El dominio es un servicio de terceros | Ídem |
| `051930416cfbbe12bb36b9c89665cbfef4169870a6649eff92687f2575b8c0f839` | `artefacto` | 2026-12-15 | 2026-12-15 | **Caza y correlación.** Mensajería anónima del administrador | Ídem |
| `BB715B242A77C6A91155133D77407216E7D1A7FE57A3A39ABF33990FC4942279EBEC5731C3AF` | `artefacto` | 2026-12-15 | 2026-12-15 | **Caza y correlación.** Identificador del administrador en una segunda plataforma, presente en la nota | Ídem |
| `/tmp/enc_state` | `pattern` | 2026-10-16 | 2026-12-15 | **Alerta inmediata en servidores Linux.** Fichero de estado del cifrador | Ídem |
| `_ENC_BG=1` | `pattern` | 2026-10-16 | 2026-12-15 | **Alerta inmediata en servidores Linux.** Variable con que se relanza en segundo plano | Ídem |
| `CN=Pwn3rs Striked` | `pattern` | 2026-10-03 | 2026-12-15 | **Caza en certificados TLS.** Copia pirateada de Cobalt Strike que usan muchos actores: **no atribuye a Emperador** | Ídem |

### A.6 Lo que NO se publica, y por qué

- **Las demás direcciones y dominios de Cobalt Strike del artículo de Ransom-ISAC.** La propia
  fuente declara que no hay vínculo demostrado con Emperador.
- **Los nombres internos de las compilaciones**, porque algunos podrían corresponder a víctimas.

- **Ninguna de las siete direcciones de correo del damnificado** que la extracción automática
  devolvió, **tres de ellas nominales**. Son datos personales de terceros que no decidieron
  nada, y la regla de `CTI-2026-059` no admite ni la reproducción censurada. No se publica el
  nombre del damnificado, ni su dominio, ni el número de sus empleados afectados.
- **Los nombres de las 70 organizaciones reclamadas**, ni sus dominios. Son reclamaciones sin
  confirmar. El `Anexo F` da el procedimiento para que cualquiera lo compruebe **sobre su propio
  dominio**.
- **Los dos hashes ajenos** que el documento de la fuente arrastra de otros informes suyos
  (§X-1.3). Reproducirlos los propagaría atribuidos a quien no corresponde.
- **El inventario de datos que el adversario dice poseer** de cada víctima, que en varias
  descripciones incluye categorías de datos personales y cifras de registros de personas.
- **El nombre propietario con que un proveedor comercial de inteligencia rotula a este actor en
  un producto de pago.** El designador del proveedor que publicó la investigación **sí** se
  reproduce, porque figura en un documento público de distribución libre.

## Anexo B — El expediente en bruto

| Magnitud | Valor |
|---|---|
| Identificador del actor en el censo | `emperador` |
| Alta de la marca | 2026-08-12 |
| Reclamaciones al 08-12-2026 | 70 |
| Primera · última | 2026-08-12 · 2026-12-08 |
| Nombre alternativo declarado por el censo | ninguno |
| Herramientas declaradas por el censo | **lista vacía** |
| Técnicas declaradas por el censo | **lista vacía** |
| Espejos registrados | 2 — uno disponible con título, uno no disponible sin título |
| Entradas con captura de pantalla | 64 de 70 (91,4 %) |
| Entradas con referencia de prensa | **0 de 70** |
| Entradas con campo de rescate | **0 de 70** |
| Entradas con campo de volumen | **0 de 70** |
| Hashes publicados por la fuente primaria | 28 |
| De ellos, sin expediente en VirusTotal | 26 |
| Objetivos en la tabla del matador de defensas | 1.210 |
| Resueltos por la fuente primaria | 138 (11,4 %) |
| Nombres de proceso calculados en el `Anexo D` | 106 |

## Anexo C — Latinoamérica

| País | Entradas | Proporción del expediente |
|---|---|---|
| Brasil | 8 | 11,4 % |
| México | 2 | 2,9 % |
| Argentina | 2 | 2,9 % |
| Uruguay | 1 | 1,4 % |
| Colombia | 1 | 1,4 % |
| **Chile** | **0** | **0,0 %** |
| **Total** | **14** | **20,0 %** |

**La proporción latinoamericana del 20,0 % es alta para un actor sin foco regional declarado**,
y conviene leerla con la lección de `CTI-2026-070`: **alta proporción regional no es alta
relevancia chilena.** Aquí la proporción regional es una quinta parte del expediente y la
relevancia chilena directa es cero. Las dos cosas son compatibles y la segunda es la que decide
§3.5.

---

## Anexo D — Cómo saber si tu producto de seguridad está en la lista de objetivos de un matador de defensas, sin que nadie te lo diga

**El problema que resuelve.** Las herramientas de esta familia no llevan los nombres de sus
objetivos en claro: llevan **valores de dispersión** de esos nombres. Por eso un informe de
proveedor puede decir «al menos treinta fabricantes» sin poder decir **cuáles son los otros**:
en este caso resolvió **138** entradas de **1.210**, el 11,4 %, y las **1.072** restantes
quedaron sin nombre. Un fabricante que no aparece en la lista de treinta no puede concluir que
no es objetivo, y un defensor no puede saber si el producto que tiene instalado se va a apagar.

**Por qué tiene solución.** La función que esta herramienta usa —**FNV-1a de 64 bits**— es
pública, **no lleva clave**, no lleva sal, es determinista y cuesta microsegundos. Eso significa
que **no es de un solo sentido contra un diccionario**. No se puede invertir un valor
arbitrario, pero sí se puede **comprobar un candidato**: se calcula el valor del nombre que se
quiere probar y se busca en la tabla. Con un diccionario de nombres de proceso de productos de
seguridad, respaldo y análisis, se resuelve todo lo que el diccionario cubra.

**El procedimiento, en seis pasos.**

1. **Enumerar los nombres de proceso reales del parque.** No los del folleto del fabricante: los
   que aparecen en la lista de procesos de los equipos. Incluir los de los agentes de respaldo,
   los de las consolas de monitorización y los de las herramientas de análisis, porque las
   tablas de esta familia los incluyen —en este caso, una de las entradas resueltas es un
   depurador.
2. **Normalizar como lo hace la herramienta.** En este caso, **minúsculas, con la extensión
   incluida**. La normalización es parte del algoritmo y equivocarla produce cero coincidencias
   con tabla correcta, que es el fallo más fácil de cometer.
3. **Calcular FNV-1a de 64 bits** de cada nombre normalizado. Doce líneas de código; el
   `Anexo E` las trae.
4. **Guardar la tabla propia**, con el nombre y su valor. Es un activo reutilizable: la función
   es la misma en varias herramientas de esta familia, de modo que la tabla sirve para la
   siguiente sin volver a calcularla.
5. **Cuando se disponga de un ejemplar** —propio, de un intercambio, o de una plataforma de
   muestras—, extraer la tabla de valores del binario y **cruzarla con la propia**. Cada
   coincidencia es un objetivo confirmado con nombre.
6. **Interpretar las dos respuestas, que no son simétricas.** Una coincidencia **prueba** que el
   producto es objetivo. La ausencia de coincidencia **no prueba** que no lo sea: puede ser que
   el nombre de proceso normalizado sea otro, o que la herramienta use otra variante de la
   función. **Comprobar primero con un nombre que se sepa que está en la tabla**, como control
   positivo, antes de dar valor a cualquier ausencia.

**Las tres trampas, medidas o razonadas.**

- **La normalización.** Si la herramienta usa minúsculas y se calcula con la capitalización
  original, el resultado es cero coincidencias con una tabla perfectamente correcta. Es el fallo
  silencioso de este método.
- **La variante de la función.** FNV-1a de 64 bits tiene un primo y un desplazamiento inicial
  canónicos, y existen variantes de 32 bits y versiones con parámetros distintos. Si el control
  positivo del paso 6 falla, la variante es otra.
- **La confusión entre «no está en mi tabla» y «no es objetivo».** Es el paso 6, y es el error
  que convierte este método en falsa tranquilidad. **El método resuelve objetivos; no descarta
  ninguno.**

**Lo que este anexo NO es.** Los 106 valores de la tabla siguiente son **nuestros cálculos sobre
nombres de proceso de productos conocidos**, no objetivos confirmados de este actor. **Ninguno
se ha cruzado contra el ejemplar**, porque esta cartera no lo tiene. Son el instrumento, no el
hallazgo: sirven para que quien tenga el ejemplar obtenga el hallazgo en un minuto.

### D.1 Tabla FNV-1a de 64 bits de 106 nombres de proceso, calculada para este informe

| Proceso | FNV-1a 64 (hex) |
|---|---|
| MsMpEng.exe | 0x2ec22cae5856e936 |
| NisSrv.exe | 0xba517b2226212f80 |
| MpDefenderCoreService.exe | 0xc83588c31b4218dd |
| SecurityHealthService.exe | 0xe3b1c3adf6eb5ab2 |
| ccSvcHst.exe | 0x985a873839dbcb68 |
| ccSvcHst64.exe | 0x6bcb491eec32aaf2 |
| Smc.exe | 0x8af81dbda7c408b4 |
| SmcGui.exe | 0x02e32eb7ccd94cb3 |
| SepMasterService.exe | 0x75849611986d18aa |
| CSFalconService.exe | 0xf90f5a5e067cdf7b |
| CSFalconContainer.exe | 0x1737b93b9df46433 |
| SentinelAgent.exe | 0x2a5e37d6d2a937a0 |
| SentinelServiceHost.exe | 0x95d1605230587310 |
| SentinelStaticEngine.exe | 0xe1a872e676ef0eb3 |
| SentinelHelperService.exe | 0xca1e4bbfabb3b3ea |
| SophosHealth.exe | 0x5ac9e9dece88d6ad |
| SAVService.exe | 0x8955cf61e8470f92 |
| SophosFS.exe | 0xbeede21fb6f6df9c |
| SophosFileScanner.exe | 0xbd1887f63418aee9 |
| SEDService.exe | 0x5f13a3962110fe08 |
| ekrn.exe | 0xf9b632573069707b |
| egui.exe | 0x183aa0beb32136f5 |
| eguiProxy.exe | 0x1a8846cd624303fb |
| avp.exe | 0xc034e5e992a74354 |
| avpui.exe | 0x6158fa28a7a74bd2 |
| kavfs.exe | 0x40f9ae417e147390 |
| ksde.exe | 0x852051447c43a306 |
| mcshield.exe | 0x9d1d0e63d80eaf8a |
| masvc.exe | 0xdb65b68f6d2c4ea5 |
| macmnsvc.exe | 0xafb79b25886db49d |
| mfemms.exe | 0x2cc713c7309419c2 |
| mfevtps.exe | 0xfd5a5488d6bea294 |
| coreServiceShell.exe | 0x8fb880f322b880ff |
| ds_agent.exe | 0x621855f6b86c76a0 |
| TmCCSF.exe | 0xc552b0566968289b |
| uiWatchDog.exe | 0xffd8bf5d61495fc6 |
| PccNTMon.exe | 0x7e7a7746b3e2b411 |
| vsserv.exe | 0x7f5a0ab40be2e8d0 |
| bdagent.exe | 0xb56e0a50f9bff36e |
| bdservicehost.exe | 0xcee17dce58d981ce |
| EPSecurityService.exe | 0x1f1cf798b6947ba3 |
| EPUpdateService.exe | 0x587aec6368cf1eae |
| 360tray.exe | 0x605ec444ea89b7ca |
| ZhuDongFangYu.exe | 0x82863372927fa996 |
| 360sd.exe | 0x9ca65ca02bc6b5fd |
| QHSafeTray.exe | 0xc2a043f329891f17 |
| QQPCRTP.exe | 0x17def94c134559fa |
| QQPCTray.exe | 0x87a3662726628ad0 |
| HipsTray.exe | 0x5c3b9f48dcd5d5e5 |
| HipsDaemon.exe | 0xfcb65be85ce28159 |
| HipsMain.exe | 0x51d2d8fa6e0faee8 |
| wsctrl.exe | 0x3bbd86bec3c4bc60 |
| usysdiag.exe | 0x7b29aa58b5c4052c |
| ollydbg.exe | 0xa16cd36dd11c8bf2 |
| x64dbg.exe | 0x944facb6f978a5f2 |
| x32dbg.exe | 0x6196970bece2d9f3 |
| procmon.exe | 0xc274ef461fc53033 |
| procmon64.exe | 0x2334d5700be5a631 |
| procexp.exe | 0x13ed80e542433c9a |
| procexp64.exe | 0x0229d9a13d3d6298 |
| wireshark.exe | 0x6ea31e2f07f2c893 |
| tcpdump.exe | 0x9e5866c8f86f64d8 |
| idaq.exe | 0x54b510bf55896e38 |
| idaq64.exe | 0x055263751aa945c2 |
| ida64.exe | 0x7162bbca73306a1f |
| elastic-agent.exe | 0xccd389440892cdfa |
| elastic-endpoint.exe | 0xae7f3fd3a100a3fc |
| filebeat.exe | 0xb6cbc7db28517b99 |
| winlogbeat.exe | 0xe8a9e2eeb8fcef2b |
| CylanceSvc.exe | 0xe89f5f920b367af4 |
| CylanceUI.exe | 0x68a64dad5cf5429c |
| xagt.exe | 0x85118e279bbe14af |
| xagtnotif.exe | 0xe4b1fe7e8e148f4f |
| Traps.exe | 0xb7ac4b5383e14c1d |
| cyserver.exe | 0x76035ede51cd3e68 |
| cytray.exe | 0x8761d5a5ba04c76f |
| CyveraService.exe | 0x4f48bf193f5603aa |
| amsvc.exe | 0x27d86d77165cab0d |
| avgsvc.exe | 0xa9a4eb895e8d6875 |
| AVGSvc.exe | 0xa9a4eb895e8d6875 |
| avastsvc.exe | 0xfe0bc931e1ff0ce2 |
| AvastSvc.exe | 0xfe0bc931e1ff0ce2 |
| MBAMService.exe | 0x86248e56de0d20bd |
| mbamtray.exe | 0xd37b2382507aa676 |
| MBAMProtection.exe | 0x354f668c506208b5 |
| cb.exe | 0x18fdaaaf0f954e7e |
| RepMgr.exe | 0xe99fd90cb16b32b8 |
| RepUtils.exe | 0xf7a868860acd2943 |
| RepUx.exe | 0xf3e054989657b2bb |
| RepWSC.exe | 0x0983304752dd907d |
| sqlservr.exe | 0x220c9efe3a4c1f99 |
| sqlwriter.exe | 0xbf8629b8f07e3e1e |
| oracle.exe | 0xb0cb75f159908539 |
| postgres.exe | 0x8d675f81406b7620 |
| mysqld.exe | 0xaa850d886df77b15 |
| veeam.exe | 0xc7253d890b5cfb8f |
| VeeamDeploymentSvc.exe | 0x3704240b0c22c5e2 |
| vmms.exe | 0x79634959dc35412e |
| vmwp.exe | 0x9a81d9e0a3c20edd |
| bengine.exe | 0xf84d48ceea590835 |
| beserver.exe | 0x381ccda74bf80585 |
| benetns.exe | 0x2499d250b4554cda |
| pvlsvr.exe | 0x94feb827778151b4 |
| raw_agent_svc.exe | 0x78e5c02b38e54a24 |
| Microsoft.Exchange.Store.Worker.exe | 0x53589b6aff094265 |
| MSExchangeHMWorker.exe | 0x54ec1dda68118a57 |

<!-- cti:note type="info" -->

> **Control positivo obligatorio antes de usar la tabla.** El nombre del motor de Microsoft
> Defender —`msmpeng.exe`— está entre los **138** objetivos que la fuente primaria sí resolvió,
> porque ese producto figura nominalmente en su lista. **Ése es el control:** si al cruzar la
> tabla propia contra un ejemplar la fila de `msmpeng.exe` no coincide, lo que falla es la
> normalización o la variante de la función, **no la tabla de objetivos**. Comprobar eso primero
> ahorra la conclusión equivocada de que ningún producto del parque es objetivo.

## Anexo E — Reproducibilidad

**Todo lo que este informe mide se reproduce con cuatro consultas y doce líneas de código.** No
hay ninguna medición que dependa de una fuente de pago, de un intercambio privado ni de una
capacidad que no esté al alcance de cualquiera.

```
# 1 · El histórico completo del actor: 70 entradas al 08-12-2026
GET https://api.ransomware.live/v2/groupvictims/emperador
    (cabecera User-Agent propia: cortesía con un servicio gratuito de tercero)

# 2 · La telemetría viva de los dos espejos, con ESTADO y TÍTULO
GET https://api.ransomware.live/v2/groups
    → filtrar name == "emperador", leer locations[].available Y locations[].title
    LEER EL TÍTULO JUNTO CON EL ESTADO: la regla de CTI-2026-073

# 3 · El cruce de los 28 hashes (requiere clave gratuita)
GET https://www.virustotal.com/api/v3/files/<sha256>
    cabecera x-apikey
    → last_analysis_stats, signature_info.verified, signature_info.signers
    Límite de tasa de la cuenta gratuita: 4 por minuto. 28 hashes ≈ 8 minutos.

# 4 · La identificación del controlador y su mecanismo de abuso
GET https://www.loldrivers.io/api/drivers.json
    → buscar la etiqueta del controlador; leer Commands.Command y Commands.Description
    Da la CLAVE DE REGISTRO y el CÓDIGO DE CONTROL, que es §X-2.
```

**El sexto instrumento de fechado, que es el hallazgo metodológico de este informe:**

```python
import datetime, statistics

def adelanto_mediano(entradas):
    """Devuelve la mediana, en días, de (fecha de ataque - descubrimiento).
    Si el resultado es de orden de minutos u horas, el campo de fecha de
    ataque de esa marca es un segundo sello del recolector y NO sirve para
    fechar nada. Si es de orden de semanas, es una fecha declarada y sirve,
    con el correctivo de CTI-2026-062 para las entradas incoherentes."""
    f = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    d = [(f(e["attackdate"]) - f(e["discovered"])).total_seconds() / 86400
         for e in entradas if e.get("attackdate") and e.get("discovered")]
    return statistics.median(d), min(d), max(d)

# Medido el 09-12-2026:
#   Emperador, 70 entradas : mediana -0,040 d (-57,7 min), techo -2,6 d  → DEGENERADO
#   ALPHV,    731 entradas : mediana -70,3 d                             → SANO
```

**Y la función del `Anexo D`, completa:**

```python
def fnv1a64(nombre):
    """FNV-1a de 64 bits. Normalización: minúsculas, extensión incluida."""
    h = 0xcbf29ce484222325
    for b in nombre.lower().encode():
        h ^= b
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

assert fnv1a64("MsMpEng.exe") == 0x2ec22cae5856e936   # control positivo
```

## Anexo F — Procedimiento para una organización concreta

**Para comprobar si figura entre las 70 reclamaciones, sin que este informe publique ningún
nombre de víctima:**

```
1. GET https://api.ransomware.live/v2/groupvictims/emperador

2. Buscar el dominio PROPIO en el campo `domain`.
   ATENCIÓN: 50 de las 70 entradas NO tienen dominio en ese campo (§O-3).
   Por tanto, buscar TAMBIÉN el nombre propio en el campo `victim`
   y en el campo `description`, que es texto libre.

3. Si hay coincidencia, los campos útiles y los inútiles:
   `discovered`  — útil: cuándo lo vio el rastreador
   `attackdate`  — INÚTIL en esta marca: es un segundo sello del
                   recolector, 57,7 minutos antes (§X-4)
   `country`     — vacío en 17 de 70, y miente en las dos direcciones
   `ransom`      — vacío en 70 de 70. La exigencia, si está, va en
                   la descripción en texto libre
   `claim_url`   — la reclamación original en el servicio oculto

4. Lo que una coincidencia significa: que el adversario la RECLAMÓ.
   No significa que hubiera brecha, ni que los datos se publicaran.
```

**Y para la exposición al vector de §X-2, que es lo que sí se puede cerrar antes:**

```
1. Auditoría sobre la clave de registro de §A.4, primera fila.
   Coste nulo, falso positivo casi nulo, cierra el vector de KJ-1.

2. Inventario de controladores de núcleo cargados desde rutas
   temporales. Un controlador legítimo no se carga desde ahí.

3. Alerta por AUSENCIA de latido de agentes (§A.4, penúltima fila).
   Es la única señal que sobrevive al bucle de cinco segundos.

4. Revisar si LocalAccountTokenFilterPolicy está a 1 en el parque,
   y si la contraseña de administrador local se comparte entre
   filiales. Es el mecanismo del pivote de §E-5.

5. Para el portal de acceso remoto y la consola del cortafuegos:
   segundo factor obligatorio y bloqueo por intentos. El adversario
   probó seis usuarios con UNA contraseña: un bloqueo por tasa por
   cuenta no lo detecta, y uno por origen sí.
```

## Anexo G — Control

### G.1 Compuertas

| Compuerta | Resultado |
|---|---|
| `tools/cti_gate.py` | Pendiente de la construcción; se consigna en `G.2` |
| `tools/cti_attack.py` | **31 técnicas verificadas vigentes contra la versión 20.1, tras cuatro rechazos.** La compuerta bloqueó `T1562.001`, `T1562.002`, `T1562.004` y `T1070.001` por revocación; se sustituyeron por `T1685`, `T1685.001`, `T1686` y `T1685.005`, **con cambio de táctica a degradación de defensas**. Ningún identificador entre acentos invertidos |
| `tools/cti_enriquecer.py` | Pendiente de la construcción; se consigna en `G.2` |
| Higiene de agregados | **Comprobada empíricamente tras construir**, y encontró dos fallos propios. Los dos hashes de ficheros legítimos de `A.3` **no** aparecen en `ioc_hash.txt` y la dirección de `A.5` **no** aparece en `ioc_ipv4.txt`, como debe ser. Pero el extractor **levanta en fila propia cada literal entre acentos invertidos** de la celda de indicador, y la primera versión de `A.4` produjo así dos indicadores inservibles —un `.tmp` suelto con la acción «alerta», y la palabra de la cuenta de sistema suelta con «alerta inmediata»—. **Corregido quitando los acentos invertidos de los dos literales genéricos.** Es la quinta trampa de marcado de esta cartera: **un acento invertido alrededor de una palabra común fabrica un indicador que alerta sobre todo**, y la compuerta no lo detecta. Se encuentra leyendo `ioc_index.csv` con un lector de CSV y mirando la columna de valor |

### G.2 Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.1** | **2026-12-29** | **Dos correcciones y una fuente nueva, Ransom-ISAC, del 15-12-2026.** Primera corrección: el dominio de correo que la versión 1.0 atribuía al actor es de un proveedor compartido; sale de la lista de bloqueo y deja de contar como señal de origen. Segunda: el actor sí tiene portal de víctimas, de modo que no contradice el criterio de `CTI-2026-042`. Se añaden el cifrador de Linux, el servidor donde apareció (§X-7), quince reclamaciones nuevas —ninguna latinoamericana ni chilena, una de Trinidad y Tobago— (§O-6), siete técnicas y el `Anexo A.7`. **`caduca` no se extiende**: no se ha revalidado el análisis del matador de defensas | `KJ-7` y `KJ-11` modificados; `KJ-13` y `KJ-14` nuevos. `G-3` cerrada, `G-2` resuelta en parte, `I-5` retirado |
| 1.0 | 2026-12-09 | Emisión inicial, el mismo día de la publicación de la fuente primaria. **Cuatro hallazgos propios que ninguna fuente publica:** la identificación medida de los **dos de 28 hashes que no son artefactos del adversario**, con firma verificada de Microsoft en uno de ellos (`KJ-1`, `KJ-2`); la **inversión** de que los 26 artefactos propios no tienen expediente en VirusTotal y los 2 que lo tienen no son suyos (`KJ-3`); el **sexto instrumento de fechado**, degenerado en esta marca y sano en ALPHV, con umbral y control positivo (`KJ-8`, §X-4); y el **canal de extorsión completo** de recolección propia, con el dominio `.ru` registrado un año antes de la primera víctima (`KJ-11`). Incluye el `Anexo D` con la **tabla FNV-1a de 106 nombres de proceso**, que convierte la brecha `G-6` en un procedimiento ejecutable (`KJ-4`, `KJ-5`); el **cero chileno comprobado por tres vías** con su silencio acotado a 13 entradas (`KJ-6`); el **racimo de transporte de diciembre** que la cobertura no menciona (`KJ-7`); la **caducidad de la cifra de víctimas de la prensa**, medida en seis días y un 13 % (`KJ-9`); la **reclamación doblemente reivindicada con su dirección resuelta** (`KJ-10`); el **filtro de datos personales** que la extracción de descripciones exige (`KJ-12`); y la **corrección del criterio de triaje de `CTI-2026-042`** con predicción falsable fechada en agosto de 2027 (§X-6) | — |

### G.3 Lo que este informe corrige de la propia cartera

**Dos cosas, y las dos se dicen aquí porque la regla de esta cartera es que una corrección de
medición propia se consigna en el control de cambios y en el cuerpo.**

**Primera: la prueba de fecha de ataque de `CTI-2026-062` tiene un punto ciego.** Aquella prueba
—«si la fecha de ataque es posterior al descubrimiento, es artefacto»— **sigue siendo correcta
para el expediente en que se escribió**, y sus seis entradas incoherentes siguen siendo seis.
Pero **no detecta el caso simétrico**, que es el de esta marca: fechas anteriores por minutos.
Aplicada a estas 70 entradas da cero incoherencias y las declara limpias. **Ningún juicio de
`CTI-2026-062` se mueve**, y se comprobó midiendo las 731 entradas de nuevo: allí la mediana del
adelanto es de 70,3 días y el campo sí lleva información. Lo que se añade es el umbral de §X-4.

**Segunda, retirada en la versión 1.1: este actor tiene portal, de modo que no prueba nada contra
el criterio de `CTI-2026-042`.** Lo que sigue es el texto original. **El criterio de triaje de
`CTI-2026-042` estaba mal acotado.** «Correo ⇒ herramienta»
no se sostiene frente a un actor que contacta por correo y tiene sitio de filtración, catálogo
de setenta reclamaciones, cifrador propio versionado y matador de defensas propio. El enunciado
corregido —indicador de **fase** del aparato de negociación, no de **naturaleza** del actor— está
en §X-6 con su predicción falsable. **Esto sí mueve lectura ajena:** cualquier informe que haya
clasificado un actor como herramienta apoyándose sólo en ese criterio debería revisarse, y
`I-5` fija la fecha en que se comprobará si el criterio corregido aguanta.

## Anexo H — Relación con el resto de la cartera

| Informe | Relación |
|---|---|
| `CTI-2026-073` | **Contraejemplo técnico exacto.** Allí el nivel técnico se omitió porque la marca no suministra cifrador; aquí hay cadena completa, 31 técnicas y aun así la lista de indicadores exige corrección. Y de allí viene la regla de **leer el título junto con el estado** del espejo, aplicada en `A.2` |
| `CTI-2026-068` | **Cuarta medición de la serie de higiene de indicadores, y la primera sobre un fichero con firma digital válida.** Las tres anteriores eran direcciones de nube y hashes sin firma; ésta es un componente de Microsoft que 67 de 69 motores dan por inocuo |
| `CTI-2026-062` | **Corregido en su punto ciego**, no en su juicio. Ver `G.3` y §X-4. Y es el control positivo que convierte el hallazgo en instrumento con umbral |
| `CTI-2026-042` | Su criterio de triaje **se mantiene**: la objeción de la versión 1.0 se retira en §X-6 |
| `CTI-2026-019` | Una consola de ARTEX en un servidor con datos de una víctima. **Uso por este actor posible, no probado** (§X-7) |
| `CTI-2026-055` | Su tercer eje —la **dirección** de una reclamación cruzada— resuelto con una consulta en §O-3 |
| `CTI-2026-059` | Su regla de datos personales **convertida en filtro mecánico** en §X-3, a raíz de las siete direcciones del damnificado |
| `CTI-2026-044` | Su discriminante de red de distribución frente a alojamiento, aplicado en `A.5`: se midió el **objeto de rango**, no el nombre del sistema autónomo |
| `CTI-2026-070` | Su lección de que **alta proporción regional no es alta relevancia chilena**, confirmada aquí con un 20,0 % latinoamericano y un cero nacional |
| `CTI-2026-052` | Su comprobación de datos reciclados, aplicada en §O-3 **con su alcance declarado**: 28,6 % |
| [[cti-eje-accesoremoto]] | **Casilla de este informe**, con la variante de dirección de §E-5: el acceso remoto de la segunda víctima atacado desde dentro de la primera |

## Anexo I — Realimentación del consumidor

Este informe se corrige si se recibe: **un ejemplar del matador de defensas**, que permitiría
cruzar la tabla del `Anexo D` y cerrar `G-6`; el **vector de acceso inicial** de cualquiera de
las víctimas, que cerraría `G-1`; **la herramienta de exfiltración**, que cerraría `G-2`;
**confirmación o desmentido de cualquiera de las organizaciones reclamadas** (`I-7`); la
**incorporación del controlador a la lista de bloqueo del fabricante**, que cerraría `G-7` y
convertiría `KJ-1` en histórico; o **cualquier reclamación chilena**, que movería `KJ-6` y §3.5.

**Y una petición concreta a quien use este expediente.** Si va a ingerir la lista de 28 hashes
de la fuente primaria, **no la ingiera entera**: dos de esas filas señalan ficheros legítimos, y
una de ellas es un componente firmado de Microsoft Defender. Están identificadas en `A.3` con su
medición. **Y si publica un producto derivado con una cifra de víctimas de este actor, declare la
fecha de la medición y no la de su publicación**: la cifra de 63 que circula desde el 09-12-2026
corresponde al 2 de diciembre, y el catálogo creció un 13 % en esa ventana.
