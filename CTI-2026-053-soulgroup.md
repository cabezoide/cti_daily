---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-053"
version: "1.3"
tipo: "Perfil de operación de extorsión"
foco_regional: "EE. UU. · España · Argentina · Panamá · 0 chilenas"
niveles: ["Estratégico", "Operacional"]
autor: "Célula CTI"
actor: "SoulGroup · Soulgroup"
fecha: "2026-11-19"
caduca: "2027-01-22"
distribucion: "Elaborado con fuentes abiertas. Revalidado el 2026-12-23 (v1.3) sobre ransomware.live: 18 de las 26 entradas de la tanda inicial (69 %) estaban ya publicadas por insomnia, y desde entonces el actor ha añadido entradas que no proceden de ese catálogo. Las cifras de v1.1 tomadas de cti.fyi no son reverificables: esa fuente exige hoy licencia. No existe análisis técnico de este actor. No se reproduce ningún nombre de víctima. Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-053

## SoulGroup abrió su sitio con el catálogo de otro actor y después empezó a publicar entradas que no vienen de él

### Dieciocho de sus veintiséis entradas iniciales eran de insomnia; las diez posteriores son sólo cuatro organizaciones nuevas, y sigue sin haber análisis técnico

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-053` |
| Versión | 1.3 — 2026-12-23 (emisión inicial: 2026-11-19) |
| Clasificación | `TLP:CLEAR` · **`PAP:WHITE`** — un único indicador, el dominio público de su sitio de filtración |
| Objeto | **`SoulGroup`**, también `Soul` y `Soul Group`: sitio de extorsión dado de alta en el rastreador el 2026-11-19 y **activo al 2026-12-18**, fecha de su última entrada |
| Antigüedad observada | **Entradas desde el 4 o 5 de noviembre de 2026** según tres rastreadores; **dominio registrado el 2026-05-05** (`E-6.4`) |
| Foco regional | Estados Unidos, con España, Turquía, Filipinas, Canadá y Egipto. **Latinoamérica: una organización argentina y una panameña. Ninguna chilena** (`KJ-4`) |
| Lo que lo distingue | **La mayor parte de su catálogo inicial ya la había publicado otro actor** (`KJ-7`), y revela por etapas a sus víctimas nuevas (`KJ-9`) |
| **Qué es este informe** | Nació como **registro de línea base** del primer día. Desde v1.3 incluye la comparación a 34 días (`E-6`). **Sigue sin ser un perfil técnico: no hay base** |
| Caducidad | **2027-01-22** (30 días desde la revalidación del 2026-12-23) |
| Autor | Célula CTI |

<!-- cti:note type="warn" -->

> ⚠ **Cómo leer este documento desde la versión 1.3.**
>
> Los **juicios de `§1`**, el resumen y la sección `E-6` están puestos al día al
> **23 de diciembre de 2026**. Las secciones `E-1` a `E-3`, `O-2` a `O-5` y el
> `Anexo A` son **el registro del 19 de noviembre** y se conservan porque son la
> línea base con la que se compara: **describen lo que se veía ese día, no lo que
> es cierto hoy**. Donde difieran, manda `E-6`.
>
> **Lo que no ha cambiado:** nadie ha publicado un análisis técnico de este
> actor. No se conoce su acceso inicial, ni sus herramientas, ni si cifra.

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1 (modificado en 1.3).** **La tanda inicial de veintiséis entradas llegó hecha, y no apareció el 19 de noviembre: ese día la vio nuestro rastreador.** Otros tres rastreadores fechan sus primeras entradas el 4 o el 5 de noviembre, y cinco entradas de la tanda llevan plazos que vencían entre el 8 y el 17 de noviembre, antes de que las viéramos. Valoramos **casi con certeza** *(≥99 %)* que el sitio publicaba antes del día 19. **Confianza: alta.** *Base:* medición propia sobre ransomware.live, contrastada con ZeroHour, Ransomnews y Breachsense (`E-6.1`). *Corrección:* la duración de «trece minutos» de la versión 1.0 no es del actor. Las veintiséis entradas están separadas por unos cuarenta y cinco segundos constantes, que es el paso de escritura del recolector, y la fecha de ataque coincide con la de observación en 36 de 36 casos, de modo que ese campo no informa de nada.

**KJ-2 (modificado en 1.3).** **La discrepancia entre la portada y la API del rastreador fue transitoria y ya no existe.** El 19 de noviembre la API respondía que el grupo no tenía víctimas mientras la portada las listaba; hoy devuelve 36 entradas. Valoramos **casi con certeza** *(≥99 %)* que fue un retraso de ingesta y no una propiedad del actor. **Confianza: alta.** *Base:* cuatro consultas propias en noviembre y una descarga del 23 de diciembre. *Consecuencia:* la lección de método se mantiene —**no concluir que un actor no existe porque una API recién consultada no lo tenga**— (`O-2`).

**KJ-3 (modificado en 1.3).** **Ya hay varias fichas independientes sobre este actor, pero ninguna contiene un análisis técnico.** Lo recogen Breachsense, Ransomnews, ZeroHour, WatchGuard, SOCRadar y Mallory, que cuentan entre 25 y 37 entradas. Ninguna describe acceso inicial, herramientas ni muestra; ZeroHour y Mallory declaran expresamente que no se conocen. Valoramos **muy probable** *(80–95 %)* que a esta fecha no exista análisis técnico público. **Confianza: moderada**, porque es una ausencia y sólo prueba lo que buscamos. *Base:* búsquedas del 23 de diciembre y lectura de cinco de esas fichas (`Anexo B`). *Consecuencia:* todas leen el mismo sitio de filtración, así que **corroboran que el actor publica, no que sus reclamaciones sean ciertas**.

**KJ-4 (modificado en 1.3).** **Su presencia latinoamericana son dos organizaciones, una argentina y una panameña, y ninguna chilena.** La panameña **ya la había publicado insomnia más de tres meses antes**; la argentina no aparece en ningún otro catálogo del año. El rastreador muestra además una entrada en Colombia que **es un error de enriquecimiento**: su propia descripción sitúa la sede en Egipto y repite los datos de otra entrada egipcia de la tanda inicial. Valoramos **muy probable** *(80–95 %)* que haya exactamente dos organizaciones latinoamericanas reclamadas en el catálogo visible. **Confianza: moderada**: el país es enriquecimiento de la fuente y una entrada carece de él. *Base:* medición propia sobre los campos de país y las descripciones. *Consecuencia:* la única acción regional nueva es para Argentina; en Panamá, el incidente que hay que revisar es el anterior (`E-6.3`).

**KJ-5 (modificado en 1.3).** **El peso de la sanidad en su catálogo es heredado: siete de sus nueve entradas sanitarias proceden de insomnia.** Las otras dos son de la tanda inicial, y desde el 19 de noviembre no ha publicado ninguna. Fuera de lo heredado quedan doce organizaciones, repartidas en al menos siete países, con manufactura como sector más repetido. Valoramos **probable** *(55–80 %)* que el actor no tenga preferencia sectorial propia. **Confianza: baja**, porque son doce casos y el sector es enriquecimiento de la fuente. *Base:* medición propia del cruce de catálogos (`E-6.2`). *Consecuencia:* **las fichas que lo presentan como actor orientado a sanidad describen a insomnia**.

**KJ-6 (modificado en 1.3).** **El objeto ya se puede evaluar como publicador, pero no como intrusor.** Sabemos de dónde sale la mayor parte de su catálogo, a qué ritmo crece y cómo revela a sus víctimas. No sabemos cómo entra, si entra él, si cifra ni cómo se le contacta. Valoramos **muy probable** *(80–95 %)* que siga sin haber base para un perfil de capacidades. **Confianza: alta.** *Base:* revisión de las fuentes del `Anexo B` y triaje de `CTI-2026-042`. *Consecuencia:* se mantiene en lista de vigilancia, con seguimiento activo porque sigue publicando.

**KJ-7 (modificado en 1.3).** **La mayor parte de la tanda inicial es el catálogo de insomnia vuelto a publicar, y una segunda fuente lo confirma con más casos que la primera.** En ransomware.live, **dieciocho de las veintiséis entradas iniciales (69 %)** ya figuraban como víctimas de insomnia, siempre con este actor en segundo lugar. La última de esas publicaciones de insomnia es del 15 de septiembre, siete semanas antes de la primera entrada conocida de SoulGroup. insomnia sigue publicando: su última entrada es del 21 de diciembre. Valoramos **muy probable** *(80–95 %)* que se trate de republicación, y **muy improbable** *(5–20 %)* que sean dieciocho accesos propios independientes. **Confianza: alta para el solapamiento, moderada para la interpretación.** *Base:* medición propia por dominio y razón social normalizada. *Corrección:* **los «94 días» de la versión 1.1 no son un dato del actor**: dependen del día en que cada rastreador cargó las entradas (`E-6.2`). *Límite:* **no sabemos cómo llegó el material** —compra, operador común o copia—. Halcyon clasifica a insomnia como intermediario de datos que publica para descarga gratuita, lo que hace viable la simple copia.

**KJ-8 (nuevo en 1.3).** **Ya no es sólo un republicador: lo que ha publicado después no procede de insomnia y lleva otra forma.** De las diez entradas posteriores al 19 de noviembre, ninguna está en el catálogo de otro actor del año. Y hay una marca que separa las dos poblaciones: **las dieciocho entradas heredadas carecen de plazo de pago, mientras que lo llevan seis de las otras ocho iniciales y las diez posteriores**. Valoramos **probable** *(55–80 %)* que el actor tenga una fuente propia de víctimas además del material heredado. **Confianza: moderada para la separación, baja para el origen**: no estar en otro catálogo visible no prueba un acceso propio. *Base:* medición propia sobre el censo de 2026 de ransomware.live (`E-6.2`). *Consecuencia:* **una entrada suya con plazo se trata como incidente posiblemente nuevo; una sin plazo, como posible reaparición de uno anterior**.

**KJ-9 (nuevo en 1.3).** **Publica primero una silueta sin nombre y revela la identidad cuando vence el plazo, lo que infla el recuento y da un aviso temprano.** Las 36 entradas corresponden a **30 organizaciones**: hay cinco casos en que una descripción anónima reaparece con nombre, entre dos y dieciséis días después y siempre con el plazo ya vencido. Valoramos **muy probable** *(80–95 %)* el emparejamiento de los cinco casos. **Confianza: moderada.** *Base:* medición propia; coinciden plazo, facturación o plantilla en las dos entradas de cada caso (`E-6.2`). *Consecuencia:* las diez entradas posteriores a la tanda son **cuatro organizaciones nuevas en 34 días**. Quien reconozca su organización en una descripción anónima tiene días, no semanas.

---

## 2. Resumen ejecutivo

SoulGroup es un sitio de extorsión que nuestro rastreador dio de alta el 19 de noviembre de 2026 con veintiséis entradas de golpe. La versión inicial de este informe fijó la línea base de ese día para poder decidir más tarde si era una operación o un escaparate. **Treinta y cuatro días después la respuesta es que tiene parte de las dos cosas.**

**La tanda inicial era en su mayoría ajena.** Dieciocho de las veintiséis entradas (69 %) ya las había publicado `insomnia` entre abril y septiembre. La versión 1.1 lo midió con una fuente que hoy exige licencia; esta versión lo repite con otra y encuentra más casos, no menos.

**Lo posterior no lo es.** Desde el 19 de noviembre ha añadido diez entradas y ninguna figura en el catálogo de otro actor. Pero diez entradas no son diez víctimas: el sitio publica primero una descripción anónima y revela el nombre cuando vence el plazo, así que corresponden a **cuatro organizaciones nuevas**, en Estados Unidos, Turquía y Filipinas. El catálogo completo son 36 entradas y **30 organizaciones**.

**Para Latinoamérica, dos casos: Argentina y Panamá.** El panameño procede de insomnia y remite a un incidente anterior. El rastreador muestra también una entrada colombiana que es un error de clasificación: la empresa es egipcia. **No hay ninguna organización chilena.**

**Sigue sin existir análisis técnico.** Seis rastreadores y proveedores tienen ficha del actor y ninguno describe cómo entra, con qué herramientas ni si cifra. Lo único bloqueable es el dominio de su sitio, que está en la web abierta.

**Qué hacer:** si una organización aparece en este catálogo, lo primero es mirar si la entrada tiene plazo de pago y si ya figuraba en insomnia. Eso separa un incidente posiblemente nuevo de la reaparición de uno anterior.

---

## 3. Alcance y limitaciones

### 3.1 Qué cubre

**Desde v1.3, la comparación a 34 días de `E-6`.** Y lo que se pudo observar de `SoulGroup` el 19 de noviembre de 2026: el volumen y la cadencia de su tanda inicial, la dispersión sectorial y geográfica de sus reclamaciones, la discrepancia entre el front-end y la API de su única fuente, y su clasificación provisional. **Y el registro de línea base del `Anexo A`.**

### 3.2 Qué NO cubre, que es casi todo

| Fuera de alcance | Por qué |
|---|---|
| **Un perfil de capacidades** | **No hay base**: ninguna fuente describe su técnica |
| **Cadena de intrusión, TTP, herramientas, cifrado, canal de negociación** | **Nada de eso está registrado ni observado** |
| **La veracidad de sus reclamaciones** | Ninguna confirmada por nadie |
| **Los nombres de las víctimas** | **No se reproducen** (`CTI-2026-048` `E-4`). Son reclamaciones sin confirmar |
| **La composición exacta por país** | **Medida en v1.3**, con un error de clasificación corregido y una entrada sin país (`KJ-4`) |
| **Indicadores** | Uno solo, el dominio del sitio (`Anexo A`). No hay hashes, direcciones de mando y control ni muestras |
| **Nivel técnico** | **Se omite.** El táctico se limita a las dos técnicas observables de `T-1` |

### 3.3 Limitaciones de la colección

<!-- cti:note type="warn" -->

> ⚠ **Siete limitaciones de la emisión del 19 de noviembre.** Las número 2, 3,
> 5, 6 y 7 quedaron resueltas en v1.3 al servir la API los registros; la 4 lo
> está en parte (`KJ-3`). **La que permanece es no conocer nada de su técnica.**
>
> 1. **Horas de existencia observada.**
> 2. **Fuente única, y con registro incompleto de sí misma** (`KJ-2`).
> 3. **La API de víctimas no devolvía datos**, de modo que no pudimos medir
>    campos presentes y ausentes como en los seis informes anteriores de la
>    serie. **Las cifras de este informe son de lectura de portada**, no de
>    datos estructurados.
> 4. **Cero fuentes independientes.**
> 5. **Las veintiséis entradas del ranking no las pudimos enumerar todas**:
>    leímos diez en la captura de portada y localizamos otras cinco por fichas
>    de terceros que reproducen la misma fuente.
> 6. **La composición por país es de segunda mano** (`KJ-4`).
> 7. **Y el informe se escribe el mismo día**, de modo que **no hay ninguna
>    perspectiva temporal**: no sabemos si el catálogo seguirá creciendo, se
>    detendrá o desaparecerá.

### 3.4 Qué aporta

| Aporte | Dónde |
|---|---|
| **El registro de línea base** del primer día: volumen, cadencia, fechas y campos | `Anexo A` |
| **La tanda de 26 entradas en 13 minutos**, medida con marcas de tiempo | `KJ-1` |
| **La discrepancia entre el front-end y la API de un mismo rastreador** — hallazgo de método | `KJ-2` |
| **La única posible víctima argentina de los seis actores nuevos** | `KJ-4` |
| **La clasificación provisional honesta**: un criterio de siete | `KJ-6` |
| **Un protocolo para las primeras veinticuatro horas de un actor nuevo** | `Anexo D` |

### 3.5 Veredicto

<!-- cti:table highlight="NO EVALUABLE|NO SOSTENIDO|propio" -->

| # | Elemento | Veredicto | Base |
|---|---|---|---|
| 1 | `SoulGroup` es una operación de extorsión caracterizable | **EN PARTE** (v1.3) | Como publicador, sí; como intrusor, no (`KJ-6`) |
| 2 | Tiene tantas víctimas como entradas | **NO SOSTENIDO** | 36 entradas son **30 organizaciones**, y 18 de ellas proceden de insomnia (`KJ-7`, `KJ-9`) |
| 3 | Es un sitio sembrado con material ajeno | **SOSTENIDO para 18 de 26 entradas iniciales; NO para las posteriores** (v1.3) | `KJ-7`, `KJ-8` |
| 4 | Hay fuentes independientes sobre él | **SÍ como fichas; NO SOSTENIDO como análisis** (v1.3) | Seis fichas, ninguna técnica (`KJ-3`) |
| 5 | Su victimología es evaluable | **SÍ, con salvedades** (v1.3) | La API ya devuelve los registros (`KJ-2`), con un país mal asignado (`KJ-4`) |
| 6 | Tiene exposición latinoamericana | **MUY PROBABLE y mínima** (v1.3) | Argentina y Panamá; ninguna chilena (`KJ-4`) |
| 7 | Merece un perfil de capacidades | **NO SOSTENIDO** | Sin análisis técnico público (`KJ-6`) |
| 8 | La API de un rastreador refleja siempre lo que muestra su portada | **NO SOSTENIDO — hallazgo de método** | El 19-11 no lo hacía; hoy sí (`KJ-2`) |

---

# NIVEL ESTRATÉGICO
### Para: CTI, CISO · Horizonte: 2 semanas

## E-1. Qué se pudo observar el 19 de noviembre, y nada más

> **Registro histórico.** Cifras del día de emisión; las vigentes están en `E-6`.

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `26` | Entradas que el ranking le asigna | Tercer puesto del top 10 |
| `~13 min` | **Ventana en que se publicaron las entradas legibles** | Entre las 14:09 y las 14:22 UTC del 2026-11-19 |
| `10` | Entradas que pudimos leer en la captura de portada | Más cinco localizadas por fichas de terceros |
| `6` | Sectores distintos en esas diez entradas | **Sin concentración** (`KJ-5`) |
| `3` | Países en sus entradas | **EE. UU., España y Argentina** |
| `0` | **Fuentes independientes** | `KJ-3` |
| `0` | TTP, herramientas, muestras, indicadores y descripciones registradas | |
| `0` | Registros que devolvía su API de víctimas | **Mientras su portada los listaba** (`KJ-2`) |
| `1 / 7` | **Criterios de triaje que cumple** | Método de `CTI-2026-042` `Anexo D` (`KJ-6`) |
| `30 d` | Caducidad con que se emitió | Revalidado el 2026-12-23 (`E-6.5`) |

## E-2. La tanda inicial, y por qué el 19 de noviembre no se podía interpretar

> **Superado.** La pregunta se respondió en `E-5` y `E-6.2`: la mayor parte era
> material ajeno. El campo que sí discrimina es el plazo de pago, no la fecha de
> ataque.

**El hecho:** veintiséis entradas publicadas en una ventana de unos trece minutos, todas con fecha de ataque igual a la de publicación.

**Las dos explicaciones, y lo que cada una implicaría:**

| Explicación | Qué implicaría | Qué la apoyaría |
|---|---|---|
| **Operación que acumuló víctimas antes de abrir escaparate** | Hay un actor con capacidad de intrusión sobre veintiséis organizaciones, no caracterizado por nadie | **Fechas de ataque anteriores y distintas** — y no las hay |
| **Sitio sembrado con material ajeno, antiguo o inventado** | No hay capacidad de intrusión; la respuesta es de comunicación | **Coincidencia del material con brechas ya divulgadas** — comprobable sólo por las víctimas |

**Ningún dato disponible discrimina**, y la razón es precisa: **la única variable que distinguiría las dos hipótesis es la fecha de acceso, y este actor no la declara en ninguna entrada.** `CTI-2026-052` se encontró con el mismo problema y `CTI-2026-049` con lo contrario —un actor que declara fecha distinta en el 100 % de sus entradas—, lo que convierte ese campo en el discriminante más útil de toda la serie.

> **Y conviene una comparación que sitúa este caso en el lote: de los seis
> actores nuevos, tres publicaron más del 40 % de su catálogo en su primer
> día** —`Vortex` el 40 %, `Curious Worm` el 50 %, y éste el 100 %—. **La
> tanda inicial no es una anomalía: es cómo nacen estos sitios.** Lo que varía
> es si después crecen a ritmo, y eso sólo se ve con el tiempo. **Es la razón
> del `Anexo D`.**

## E-3. Lo único con relevancia regional

### E-3.1 La víctima argentina reclamada

> **Actualizado en v1.3:** el campo de país confirma la entrada argentina y añade
> una panameña. El plazo de la argentina venció el 11 de noviembre y el sitio la
> marca como publicada (`E-6.3`).

**Lo que hay:** las entradas de este actor abarcan **Estados Unidos, España y Argentina** según los campos de país del rastreador, en la lectura que pudimos hacer. **Es el único de los seis actores nuevos del lote con una posible víctima argentina**; los demás reparten así su exposición latinoamericana: `pixelleaks` tres mexicanas, `settra` tres brasileñas y una mexicana y una ecuatoriana, `n0n` seis brasileñas, `Vortex` y `curious worm` ninguna.

**Lo que no hay:** confirmación directa. **No pudimos obtener los campos de país de la API**, de modo que `KJ-4` descansa en la lectura de la portada y en fichas de terceros que reproducen la misma fuente.

| # | Acción | A quién | Coste | Cuándo |
|---|---|---|---|---|
| **1** | **Si operamos en Argentina o España: comprobar si aparecemos listados** | CISO · CTI | **Muy bajo** | **Hoy.** Es la única acción con urgencia de este informe |
| **2** | **Si aparecemos: comprobar primero si el material coincide con una brecha ya divulgada** | CISO · Legal | Bajo | Antes de cualquier otra cosa (`CTI-2026-052` `Anexo D`) |
| **3** | **Tener respuesta de comunicación preparada** | Comunicación | Medio | Antes de necesitarla: este actor publicó sin aviso previo |

## E-4. Decisiones que este informe pide

| # | Decisión | A quién | Coste | Por qué |
|---|---|---|---|---|
| **1** | **Mantenerlo en lista de vigilancia, con revisión el 2027-01-22** (modificada en v1.3) | CTI | Bajo | Sigue publicando, con cuatro organizaciones nuevas en 34 días (`KJ-9`), pero sin base técnica (`KJ-6`) |
| **2** | ~~Registrar la línea base y reevaluar a dos semanas~~ **Hecho en v1.3** | CTI | — | `E-6` |
| **3** | **Si operamos en Argentina, Panamá o España: comprobar listado, y si aparecemos, contrastar con insomnia** | CISO | Muy bajo | `E-6.3` |
| **4** | **No citar su recuento como número de víctimas** (modificada en v1.3) | CTI | Cero | Más de la mitad de sus organizaciones son de otro catálogo (`KJ-7`) |
| **5** | **Y al consultar cualquier rastreador: no concluir desde la API sin mirar el front-end** | CTI | Cero | `KJ-2`: la API decía que este actor no tenía víctimas |

---

# NIVEL OPERACIONAL

## O-1. Identificación, con lo poco que hay

| Campo | Valor |
|---|---|
| Nombre | **`SoulGroup`** · también `Soulgroup` |
| Alias | **`Soul`** y **`Soul Group`**, usados por otros rastreadores para el mismo sitio |
| En el rastreador desde | **2026-11-19** — el día de emisión de este informe |
| Sitios de filtración | **Uno, activo, en la web abierta** (`Anexo A`) |
| Descripción en el rastreador | **Ninguna** |
| TTP registradas | **Ninguna** |
| Herramientas registradas | **Ninguna** |
| Cifrado | **Sin información.** WatchGuard lo clasifica como *crypto-ransomware* sin aportar base |
| Canal de negociación | **Sin información.** Es el criterio 1 del triaje de `CTI-2026-042` y **no lo pudimos determinar**, lo que impide incluso clasificarlo entre «operación» y «herramienta» |
| Fuentes independientes | **Seis fichas, ningún análisis técnico** (`KJ-3`) |
| Aviso gubernamental | Ninguno |

## O-2. La dificultad de colección, y por qué se cuenta

**Lo que ocurrió, en orden:**

1. La **portada** del rastreador, capturada el 19-11-2026, listaba entradas de este actor con marcas de descubrimiento entre las **14:09 y las 14:22 UTC**.
2. La consulta a la **interfaz de víctimas por grupo** devolvió `{"error": "No victims found for group 'soulgroup'."}`, y lo mismo con la grafía `SoulGroup`.
3. La **instantánea de víctimas recientes** —cien registros— **no contenía ninguna entrada de este actor**, y su rango temporal terminaba a las **11:25 UTC**, antes de las publicaciones.
4. Pedida **una segunda vez** quince minutos más tarde, devolvió **exactamente el mismo contenido y el mismo tamaño**: venía de caché.
5. La **ficha de grupos** sí registraba al actor, con fecha de alta de hoy, un sitio activo y **ningún otro campo**.

**La conclusión de método, y es la aportación transferible de este informe:**

> **El front-end y la API de un mismo rastreador pueden no coincidir, y la
> diferencia puede ser de horas.** Un analista que consulte únicamente la API
> —que es lo razonable, porque devuelve datos estructurados— **concluirá que un
> actor con veintiséis reclamaciones publicadas no existe.**
>
> Es la hermana de la trampa de `CTI-2026-044` `O-2.2`, donde una consulta sin
> parámetros devolvía en silencio una sola familia. **La forma del error es la
> misma: la herramienta responde correctamente a una pregunta que no era la que
> se quería hacer.** Y la contramedida es la misma y es el control 1 del
> `Anexo D` de ese informe: **comparar la consulta con la vista para humanos en
> el mismo minuto.**

## O-3. Lo que se pudo leer de su catálogo

**Sin nombrar a nadie**, las diez entradas legibles en la captura de portada corresponden a: dos organizaciones de **sanidad**, una de **energía y servicios públicos**, dos de **tecnología**, dos de **servicios profesionales**, una de **manufactura**, una de **comercio minorista** y una sin sector asignado. **Todas con fecha de ataque 2026-11-19** y marcas de descubrimiento entre las 14:09 y las 14:22 UTC.

Fichas de terceros que reproducen la misma fuente añaden otras cinco, entre ellas **una organización española** y **una que por su denominación corresponde a Latinoamérica**, además de otra de **gestión sanitaria** y una **tecnológica**.

**No hay en ninguna de ellas:** cifra de rescate, tamaño de datos, referencia de prensa, ni fecha de acceso distinta de la de publicación.

## O-4. Clasificación provisional del 19 de noviembre

> **Superada en `E-5.1` y `E-6.2`.** La clasificación vigente es **republicador
> con catálogo propio incipiente**.

**Aplicando los siete criterios del `Anexo D` de `CTI-2026-042`:**

| # | Criterio | `SoulGroup` |
|---|---|---|
| **1** | ¿Cómo contacta la víctima con el adversario? | **No determinado.** No pudimos ver el canal |
| **2** | ¿Hay sitio de filtración con víctimas nombradas? | **Sí** — el único criterio que cumple |
| **3** | ¿Existe análisis primario con muestra desmontada? | **No** |
| **4** | ¿Lo ha nombrado alguna autoridad? | **No** |
| **5** | ¿Las herramientas públicas identifican la familia? | **No aplicable**: no se conoce malware |
| **6** | ¿Hay linaje de código o de personal? | **Desconocido** |
| **7** | ¿Hay víctimas verificables por un tercero? | **No.** Ninguna confirmación |

**Resultado: uno de siete.** Clase: **reclamación sin respaldo, pendiente de evidencia.** Lo que merece, según el propio método, es **una línea en una lista de vigilancia**, y es exactamente lo que `E-4.1` recomienda.

> **Y conviene decir por qué se emite un informe para algo que merece una
> línea.** Porque el requisito pedía los ocho actores del top 10, y **la
> respuesta correcta a «perfila este actor» cuando no hay base es un documento
> que lo diga, no un silencio ni un perfil inventado.** Este informe es
> deliberadamente el más corto de la cartera, no tiene niveles táctico ni
> técnico, y su valor está en el `Anexo A` y en el `Anexo D`.

## O-5. Hipótesis y pre-mortem

> **Estado al 2026-12-23.** `H-1` se cumple para dieciocho entradas de la tanda.
> `H-2` no se puede confirmar, pero gana peso con lo publicado después. `H-3`
> sigue abierta. **`H-4` está refutada: no desapareció.** `H-5` pierde su base: la
> dispersión era de insomnia. Las etiquetas de la tabla son las de noviembre.

<!-- cti:cards -->

| Hipótesis | Argumento y estado | Etiqueta |
|---|---|---|
| **H-1 — Sitio sembrado con material ajeno, antiguo o inventado** | **Retenida al mismo nivel que su contraria.** Veintiséis entradas en trece minutos, sin fechas de acceso, sin confirmaciones | `Aprox. igual de probable · 40–60 %` |
| **H-2 — Operación real que acumuló víctimas antes de abrir escaparate** | **Retenida al mismo nivel.** Es como nacieron otros tres sitios de este lote | `Aprox. igual de probable · 40–60 %` |
| **H-3 — Es una marca nueva de un actor conocido** | **Sin evidencia, y es el patrón que la cartera ha visto cinco veces.** Lo que habría que buscar: solapamiento de víctimas con otro actor en los próximos días | `Aprox. igual de probable · 40–60 %` |
| **H-4 — Desaparecerá en dos semanas sin volver a publicar** | **Retenida.** Es el destino de una parte de los sitios que nacen con una tanda | `Posibilidad real · 40–60 %` |
| **H-5 — La dispersión sectorial indica siembra** | **Retenida como indicio débil y marcada como tal.** Una operación con capacidad suele mostrar algún sesgo derivado de cómo obtiene el acceso | `Posibilidad real · 40–60 %` |

**Pre-mortem — si este informe se equivoca, será porque:**

1. **Alguien lo citó como si fuera un perfil de actor.** **Es el riesgo 1**, y la cabecera y `O-4` existen para prevenirlo.
2. **No se registró la línea base hoy**, y en dos semanas no habrá con qué comparar (`E-4.2`).
3. **Una organización argentina o española no comprobó si estaba listada** porque el informe parecía menor.
4. **Se concluyó desde la API que el actor no tenía víctimas** (`KJ-2`).
5. **Se abrió un expediente de seguimiento** y se gastó esfuerzo en un objeto de un criterio de siete.
6. **O el objeto resultó ser una operación grande y real**, y haber recomendado una línea en una lista de vigilancia fue insuficiente. **Es el riesgo simétrico y se asume**: con un criterio de siete, la apuesta correcta es la vigilancia, aunque a veces pierda.

---

## E-5. Lo que v1.1 descubrió: el catálogo venía de otro sitio

> **Medición de cti.fyi, hoy no reverificable.** El solapamiento y su dirección se
> confirmaron en v1.3 con otra fuente. **Las separaciones en días no se sostienen**:
> salen de fechas de carga del rastreador (`E-6.2`).

**Añadido el 19 de noviembre de 2026, horas después de la emisión inicial.** La
incorporación de una segunda fuente a la cartera —`CTI-2026-054`— permitió
someter este actor a la comprobación que `G-3` y el disparador `I-3` pedían, y
el resultado responde la pregunta que `KJ-1` había dejado abierta entre dos
hipótesis. **No era ninguna de las dos.**

| Medición | Resultado |
|---|---|
| Entradas de este actor en la ventana de seis meses | 27 |
| De ellas, víctimas ya publicadas por `insomnia` | **16 (59 %)** |
| Casos en que este actor publica después | **16 de 16 (100 %)** |
| Separación mediana | **94,0 días** |
| Separación mínima / máxima | 57 / 94 días |
| `insomnia` sigue publicando | **Sí**, 23 entradas en el semestre, la última el 14-11-2026 |

Las dieciséis son organizaciones estadounidenses de sanidad, servicios
jurídicos y administración local, más una española y una alemana, publicadas
por `insomnia` entre el 9 de agosto y el 15 de septiembre y reaparecidas aquí
**el 11 de noviembre**.

### E-5.1 Dos correcciones a la versión 1.0

**Primera, y es una corrección a una medición propia.** `KJ-1` midió una ventana
de «aproximadamente trece minutos» para la publicación de las veintiséis
entradas. En la segunda fuente, **veinticinco de las veintisiete llevan la misma
marca de observación exacta**. Lo que medimos no fue la duración de la
publicación: fue **el intervalo entre dos sondeos del rastreador**. Es la lección
de `CTI-2026-045` `§O-5.2` —las marcas de tiempo son horas de observación—
aplicada ahora contra nuestro propio informe. La tanda sigue siendo un hecho;
su duración de trece minutos, no.

**Segunda, sobre la clasificación.** `O-4` clasificó el expediente como
**«reclamación sin respaldo, pendiente de evidencia»**, la clase más baja del
método de `CTI-2026-042`. Con `KJ-7` la clasificación cambia a **marca
republicadora**: hay respaldo para dieciséis de sus veintisiete entradas, pero
**el respaldo es de otro actor**. El triaje pasa de **uno** a **tres criterios
de siete** cumplidos: tiene sitio con víctimas nombradas, tiene ahora una
víctima verificable por tercero —las dieciséis lo son, en el catálogo de
insomnia—, y tiene un linaje identificable, aunque sea de procedencia y no de
código.

### E-5.2 Qué cambia para una víctima

**Si una organización aparece en este catálogo, lo primero que debe comprobar es
si ya apareció en `insomnia` entre agosto y septiembre de 2026.** En dieciséis
de veintisiete casos la respuesta es sí, y entonces **no hubo un segundo acceso**:
los datos son los de agosto, y el incidente que hay que revisar es aquél.

Para las once entradas restantes la pregunta sigue abierta y es la de `G-3` en su
forma nueva: **o son accesos propios de este actor, o proceden de un tercer
catálogo que no hemos contrastado.**

### E-5.3 Y una tercera fuente da una tercera fecha

**Añadido en v1.2.** Consultada una tercera fuente el mismo día, la tanda
inicial de este actor queda fechada así:

| Fuente | Fecha que atribuye | Entradas que cuenta |
|---|---|---|
| El rastreador de v1.0 | **2026-11-19** | 26 |
| cti.fyi (`E-5`) | **2026-11-11** | 27 |
| CTIWatch | **2026-11-04** | 25 |

**Quince días entre los extremos.** Las tres cifras de entradas son casi
iguales —26, 27, 25—, señal de que las tres miran el mismo catálogo; lo que
difiere es cuándo lo vio cada una. **Ninguna de las tres es la fecha del
adversario.**

Esto obliga a una corrección más de v1.0, y afecta al título del informe: la
afirmación de que este actor «apareció hoy» era cierta **para nuestro
observador**, no para el actor. Según CTIWatch llevaba quince días publicado
cuando lo vimos. El hecho —una tanda que llega hecha— se mantiene; **su fecha,
no**.

El análisis completo está en `CTI-2026-054` `§O-9`. La ficha de CTIWatch sobre
este actor tiene además un defecto que conviene consignar aquí: **mezcla una
familia de malware de Malpedia actualizada en octubre de 2025 con esta
operación de noviembre de 2026**. Si se hubiera tomado por corroboración de
linaje, el error habría sido grave (`CTI-2026-054` `§O-8.3`).


## E-6. Treinta y cuatro días después: la comparación con la línea base *(añadida en v1.3)*

Medición propia del 23 de diciembre de 2026 sobre ransomware.live. **Es otra
fuente que la de `E-5`**, de modo que sus recuentos no se restan entre sí.

### E-6.1 Qué ha pasado desde el 19 de noviembre

| Medición | 19-11 | 03-12 (día 14) | 23-12 |
|---|---|---|---|
| Entradas | 26 | 31 | **36** |
| Organizaciones distintas | 26 | 28 | **30** |
| Entradas ya publicadas por insomnia | 18 | 18 | **18** |
| Fecha de ataque igual a la de observación | 26 de 26 | 31 de 31 | **36 de 36** |

**Lectura con la regla del `Anexo D`:** creció, pero con todas las fechas iguales
al día de observación. Eso manda mantener la vigilancia y buscar solapamientos,
que es lo que hace `E-6.2`. El campo de fecha **no lo escribe el actor**: lo
rellena el rastreador, así que no servía como discriminante.

**La fecha de aparición.** ZeroHour y Ransomnews sitúan la primera entrada el 4 de
noviembre y Breachsense el 5. WatchGuard dice octubre, sin aportar base. Coincide
con la fecha que CTIWatch daba en `E-5.3`.

### E-6.2 Dos poblaciones dentro del mismo catálogo

| Grupo | Entradas | Con plazo de pago | Organizaciones | Países |
|---|---|---|---|---|
| Tanda inicial, ya en insomnia | 18 | **0** | 18 | EE. UU. 17, Panamá 1 |
| Tanda inicial, resto | 8 | **6** | 8 | España 2, EE. UU. 2, Argentina, Canadá, Egipto, una sin país |
| Posteriores al 19-11 | 10 | **10** | **4 nuevas** | EE. UU. 2, Turquía 1, Filipinas 1 |

**El plazo de pago separa los dos orígenes mejor que ningún otro campo.** Ninguna
entrada heredada lo lleva. De las dos iniciales que no lo llevan ni están en
insomnia, una tiene descripción anónima y no se puede cruzar.

Dos entradas de la tanda coinciden además con otros actores: una de las ocho
restantes la publicó `AiLock` 261 días antes, y una de las dieciocho heredadas
figura también en `thegentlemen`. **En total, 19 de las 26 iniciales (73 %) ya
eran públicas.**

**Las revelaciones por etapas.** Cinco organizaciones aparecen primero sin nombre
y después con él, a los 2, 5, 6, 8 y 16 días. En los cinco casos el plazo había
vencido. Una de ellas tuvo dos siluetas antes del nombre. Por eso diez entradas
son cuatro organizaciones nuevas: la quinta revelación es de una entrada de la
tanda inicial.

**La separación en días no es una medida del actor.** En ransomware.live hay entre
65 y 226 días, con mediana de 108, pero todas se cuentan hasta el 19 de noviembre,
que es cuando ese rastreador cargó la tanda completa. Si el sitio publicaba ya el
4 de noviembre, sobran unos quince. **Lo que se sostiene es el orden**: la última
coincidencia en insomnia es del 15 de septiembre, anterior a cualquiera de las
fechas de aparición de SoulGroup.

**Lo mismo invalida los 94 días de `E-5`.** Allí, 25 de 27 entradas llevaban una
única marca de observación, la de una carga acumulada de cti.fyi. La misma fuente
dio cadencias falsas para otros actores (`CTI-2026-057`, `CTI-2026-060`). Sus 16
coincidencias incluían una española y una alemana que ransomware.live no refleja,
y **no podemos conciliarlas**: cti.fyi exige hoy licencia.

### E-6.3 Latinoamérica y Chile

| País | Organizaciones | Situación |
|---|---|---|
| **Argentina** | 1, servicios financieros | Con plazo vencido el 11 de noviembre; el sitio la marca como publicada. No figura en otro catálogo del año |
| **Panamá** | 1, distribución de telecomunicaciones | **Heredada de insomnia**, que la publicó a finales de julio. Sin plazo |
| Colombia | **0** | El rastreador muestra una, pero la descripción sitúa la sede en Egipto |
| **Chile** | **0** | Ninguna en los datos ni en la búsqueda web por actor, país y año |

### E-6.4 El dominio

El sitio está en la **web abierta**, no en Tor: `codice-ledger.io`. El registro
público del dominio da como alta el **5 de mayo de 2026**, con el registrador
NICENIC y servidores de nombres de Cloudflare, y hay certificados desde ese mismo
día. **Seis meses separan el registro de las primeras entradas conocidas.** No
sabemos qué alojó entretanto ni si lo registró el mismo operador. No se visitó.

### E-6.5 Qué se ha revalidado y qué NO

<!-- cti:note type="warn" -->

> ⚠ **La caducidad se extiende 30 días, hasta el 2027-01-22.** Se revalidó el
> juicio principal (`KJ-7`) y se volvieron a medir todos los demás. El plazo es
> corto porque el actor sigue publicando.

| Juicio | Estado al 23-12-2026 | Por qué |
|---|---|---|
| `KJ-1` · tanda inicial | **MODIFICADO** | La tanda es real; su fecha y su duración eran de nuestro observador |
| `KJ-2` · portada frente a API | **MODIFICADO** | La API ya devuelve los registros: fue un retraso |
| `KJ-3` · sin fuentes independientes | **REFUTADO en su forma original, MODIFICADO** | Hay seis fichas; sigue sin haber análisis técnico |
| `KJ-4` · alcance regional | **MODIFICADO** | Argentina confirmada en el dato, Panamá añadida, Colombia descartada |
| `KJ-5` · sin concentración sectorial | **MODIFICADO** | La sanidad es el sector más repetido, pero heredada |
| `KJ-6` · no evaluable | **MODIFICADO** | Evaluable como publicador, no como intrusor |
| `KJ-7` · republicación de insomnia | **REVALIDADO y reforzado** | 18 de 26 en una segunda fuente |
| Separación de 94 días (`E-5`) | **REFUTADO como medida del actor** | Es la distancia entre fechas de carga del rastreador |
| Demás cifras de `E-5` tomadas de cti.fyi | **NO REVALIDADO** | La fuente exige licencia |
| Veracidad de las reclamaciones | **NO REVALIDADO** | No se contactó a ninguna ni se buscó su confirmación caso por caso |

---

# NIVEL TÁCTICO

## T-1. Mapa MITRE ATT&CK

**Dos técnicas, y no hay base para más.** Ninguna fuente describe la intrusión. No
se incluye el cifrado (T1486): WatchGuard clasifica al actor como
*crypto-ransomware*, pero no aporta evidencia.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Desarrollo de recursos | T1583.001 | Acquire Infrastructure: Domains | Dominio propio en la web abierta para el sitio de filtración, registrado el 2026-05-05. **Medición propia** sobre el registro público (`E-6.4`) |
| Impacto | T1657 | Financial Theft | Extorsión con plazo de pago y revelación escalonada de la víctima. **Medición propia** sobre las entradas del sitio que recoge ransomware.live (`KJ-9`) |

## 14. Brechas de inteligencia y requisitos de colección

| # | Brecha | Impacto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | ~~No se pudo enumerar su catálogo completo~~ → **CERRADA en v1.3** | — | La API devuelve 36 entradas (`E-6.1`) | — |
| **G-2** | **No se conoce el canal de contacto con la víctima** | Es el criterio 1 del triaje y **el más discriminante**: impide clasificar entre operación y herramienta | Lectura del sitio de filtración. Requiere acceso a la red oscura | **1** |
| **G-3** | ~~**Cero fuentes independientes**~~ → **RESUELTA PARCIALMENTE en v1.1.** Una segunda fuente corrobora 16 de las 27 entradas, **como catálogo de otro actor** (`E-5`) | Ya no es cierto que nada sea corroborable | Hecho. Queda la forma nueva en `G-7` | — |
| **G-4** | ~~No sabemos si el catálogo crecerá~~ → **CERRADA en v1.3**: creció, despacio | — | `E-6.1` | — |
| **G-7** | **No sabemos el origen de las entradas que NO están en `insomnia`**: ocho iniciales y las cuatro organizaciones posteriores. Una de las ocho estaba en `AiLock` | Decide si el actor tiene acceso propio (`KJ-8`) | Confirmación de una víctima o informe de incidente. El cruce con el censo de 2026 ya está hecho | **1** |
| **G-5** | ~~La composición por país es de segunda mano~~ → **CERRADA en v1.3** | — | `E-6.3` | — |
| **G-6** | **No hay herramientas, muestras ni indicadores de intrusión** | Ninguna detección posible más allá del dominio del sitio | Informe de incidente de una víctima | **1** |

**Disparadores de reevaluación.** `I-1`: **que el catálogo crezca a ritmo en los próximos catorce días** —apoyaría `H-2`—. **CUMPLIDO en parte: cinco entradas en catorce días, que son dos organizaciones nuevas** (`E-6.1`). `I-2`: **que no publique nada más en catorce días** —apoyaría `H-1` y `H-4`—. **No se cumplió.** `I-3`: **solapamiento de víctimas con otro actor conocido** —apoyaría `H-3`—. **CUMPLIDO el 19-11-2026: dieciséis víctimas comunes con `insomnia`, dirección unánime; dieciocho en la medición de v1.3** (`E-5`, `KJ-7`). `I-4`: aparición de la primera ficha de proveedor o de prensa. **CUMPLIDO: seis fichas, ninguna técnica** (`KJ-3`). `I-5`: confirmación o negación de una víctima. **Sin novedad.** `I-6`: que una víctima identifique el material como de una brecha anterior ya divulgada, lo que confirmaría la siembra. **Nuevo en v1.3**, `I-7`: una entrada sin plazo de pago posterior al 19 de noviembre, o una con plazo que ya figure en otro catálogo; cualquiera de las dos debilitaría `KJ-8`.

---

# ANEXOS

## Anexo A — Registro de línea base del 19 de noviembre de 2026

> **Actualizado en v1.3:** se añade el dominio del sitio. El resto de filas son la
> línea base del 19 de noviembre y **no describen el estado actual** (`E-6`).
>
> **Este anexo era el contenido principal de la versión 1.0.** No son indicadores: es
> la fotografía del primer día, con la hora, para que en dos semanas se pueda
> comparar. **Es lo único de este expediente que no se puede obtener después.**

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `codice-ledger.io` | **Sitio de filtración de SoulGroup, en la web abierta y activo al 2026-12-23** según ransomware.live. Registrado el 2026-05-05, tras Cloudflare: **bloquear el dominio, no sus direcciones** (`E-6.4`) | Alta | 90 días | Bloqueo y alerta de resolución DNS |
| cartera | **Alta en el rastreador: 2026-11-19.** Un sitio de filtración, activo | El punto de partida de toda comparación futura | Alta | — | **Registro** |
| cartera | **26 entradas según el ranking de siete días del sitio**, consultado a las 16:20 UTC del 2026-11-19 | **La cifra de referencia.** Si en dos semanas son 26, el sitio está muerto; si son 200, es una operación | Alta como lectura | **Comparar el 2026-12-03** | **Registro y comparación** |
| cartera | **Diez entradas legibles con marcas de descubrimiento entre las 14:09 y las 14:22 UTC** | **La cadencia de la tanda inicial: veintiséis en unos trece minutos** (`KJ-1`) | Alta | — | Registro |
| cartera | **Todas las entradas legibles con fecha de ataque 2026-11-19, igual a la de publicación** | **El dato que impide discriminar entre operación y siembra** (`E-2`). Si aparecen entradas con fecha anterior y distinta, **eso es `I-1`** | Alta | — | **Registro y vigilancia del campo** |
| cartera | **Seis sectores distintos en diez entradas; sin concentración** | `KJ-5`, indicio débil | Moderada | — | Registro |
| cartera | **Países observados: EE. UU., España, Argentina** | `KJ-4`, **de segunda mano** (`G-5`). **La única relevancia regional del expediente** | **Moderada** | — | **Comprobación inmediata si se opera en esos países** |
| cartera | **Cero: descripción, TTP, herramientas, muestras, indicadores, cifras de rescate, tamaños de datos, referencias de prensa y fuentes independientes** | **La lista de ausencias es el perfil.** Cualquiera de ellas que aparezca es un disparador | Alta | — | **Registro.** Cada cero es un disparador |
| cartera | **Su API de víctimas devolvía «no se encontraron víctimas» mientras su portada las listaba** | `KJ-2`, verificado con cuatro consultas, dos de ellas servidas desde caché | **Alta** | — | **Lección de método** (`O-2`) |
| cartera | **No se reproduce ningún nombre de víctima** | Reclamaciones de horas, sin confirmar, sobre organizaciones nombradas. Regla de `CTI-2026-048` `E-4` | — | — | No ingerir |

## Anexo B — Fuentes y valoración

| Fuente | Disciplina | Fiab. | Cred. | Grado | Notas |
|---|---|---|---|---|---|
| **`B-1` — Captura de la portada del rastreador** (2026-11-19) y su ficha de grupos | OSINT técnico · **medición propia** | **B** | **3** | **Medición propia, sobre lectura de portada** | **La única fuente real del informe.** Credibilidad degradada a 3 respecto de los informes anteriores de la serie porque **no son datos estructurados**: son texto extraído de una página, y su API no los servía (`KJ-2`) |
| **`B-2` — Fichas de víctima de terceros que reproducen la misma fuente** | OSINT · compilación | **C** | **4** | Compilación derivada | Añaden cinco nombres y los campos de país de `KJ-4`. **No son una segunda fuente: reproducen `B-1`**, y por eso no corroboran nada |
| **`B-3` — Datos comparativos del mismo rastreador para los otros actores del lote** | OSINT técnico · medición propia | **B** | **2** | Medición propia | Lo que permite situar la tanda inicial de este actor junto a las de `Vortex` y `Curious Worm` (`E-2`) |
| **`B-4` — API de cti.fyi**, endpoints de reclamaciones cruzadas y de entradas (2026-11-19). **Añadida en v1.1** | OSINT técnico · **medición propia** sobre datos de proveedor | **B** | **2** | **Medición propia** | **La segunda fuente que v1.0 no tenía, y la que resuelve el informe:** corrobora 16 de las 27 entradas **como catálogo de `insomnia`** (`E-5`, `KJ-7`). Evaluada en `CTI-2026-054` con seis defectos documentados; **ninguno afecta a esta medición**, que no emplea su campo de separación horaria |

**Fuentes añadidas en v1.3**, consultadas el 2026-12-23:

| Fuente | Fiab. | Cred. | Qué aportó | Lectura |
|---|---|---|---|---|
| **`B-5`** — API de ransomware.live: históricos de SoulGroup e insomnia y censo de 2026 | B | 2 | Toda la medición de `E-6` | Original |
| **`B-6`** — [ZeroHour](https://zerohour.day/group/soul) · [Ransomnews](https://ransomnews.com/ransomtracker/group/soul/) · [Breachsense](https://www.breachsense.com/ransomware-groups/soulgroup/) | C | 3 | Primera entrada el 4 o 5 de noviembre; entre 31 y 37 entradas; alias `Soul` | Extracto automático, no la página completa |
| **`B-7`** — [WatchGuard](https://watchguard.com/wgrd-security-hub/ransomware-tracker/soul-group) · [Mallory](https://mallory.ai/actors/01a1f547-c5ca-7e8f-9838-a710f6ddbf1a) | C | 3 | Ausencia de técnica conocida. WatchGuard anota importes de 100.000 y 180.000 dólares **sin asociarlos a ningún caso** | Extracto automático, no la página completa |
| **`B-8`** — [Halcyon, ficha de insomnia](https://www.halcyon.ai/threat-group/insomnia) | B | 3 | insomnia como intermediario de datos, sin cifrador y con descarga gratuita | Original |
| **`B-9`** — Registro RDAP del dominio y transparencia de certificados | A | 2 | Fecha de alta, registrador y servidores de nombres | Original |

> **La nota que sigue es de la versión 1.0.** Con `B-5` a `B-9` ya hay más de una
> fuente, aunque todas las fichas leen el mismo sitio de filtración.
>
> **Esta es la estructura de fuentes más débil de toda la cartera, y conviene
> enunciarlo sin matizarlo: hay una fuente, de lectura de portada, y una
> compilación que la reproduce.** `B-2` **no corrobora** `B-1`: cita a `B-1`.
> **Un informe con una sola fuente y ninguna corroboración posible no puede
> sostener un perfil**, y de ahí que `O-4` clasifique y no describa.

## Anexo C — Léxico de probabilidad y confianza

<!-- cti:bars title="Probabilidad estimativa" -->

| Etiqueta | Valor |
|---|---|
| Casi con certeza (≥99 %) | 99 |
| Muy probable (80–95 %) | 88 |
| Probable (55–80 %) | 68 |
| Aproximadamente igual de probable (40–60 %) | 50 |
| Poco probable (20–45 %) | 32 |
| Muy poco probable (5–20 %) | 12 |
| Remoto (≤5 %) | 4 |

**Confianza**: **alta** —fuentes múltiples corroboradas, método expuesto—; **moderada** —fuente única de calidad, o inferencia propia sobre datos verificables—; **baja** —dato ausente o inferencia indirecta—.

> **La categoría que este informe necesita y que el léxico no tiene: NO
> EVALUABLE.**
>
> «Poco probable» y «aproximadamente igual de probable» son juicios: afirman
> algo sobre el mundo a partir de evidencia. **Cuando la evidencia es de horas y
> de una fuente, el analista no tiene un juicio débil: no tiene juicio.** Y
> escribir «aproximadamente igual de probable» en ese caso **simula una
> indeterminación medida donde sólo hay ignorancia.**
>
> **La regla que se adopta:** `NO EVALUABLE` se usa en `§3.5` para los
> elementos sobre los que no hay base, y se distingue de `SIN RESOLVER`, que
> significa que hay evidencia en los dos sentidos y no basta. **La diferencia
> importa porque la acción es distinta: lo no evaluable necesita colección; lo
> sin resolver necesita una prueba discriminante.**

## Anexo D — Protocolo de las primeras veinticuatro horas de un actor nuevo

**El problema.** Cuando un sitio de filtración aparece, **la única cosa que un analista externo puede hacer de forma útil no es analizarlo: es fotografiarlo.** Las propiedades que permitirán decidir, dos semanas después, si era una operación o un escaparate **son propiedades del cambio**, y el cambio sólo se mide contra una línea base que hay que capturar ahora. **Pasadas las primeras horas, esa línea base ya no se puede obtener.**

**Qué registrar hoy, en seis campos y diez minutos:**

| # | Campo | Por qué importa en dos semanas |
|---|---|---|
| **1** | **Número de entradas, con la hora exacta de la consulta** | **La métrica de crecimiento.** Si no cambia, el sitio está muerto; si se multiplica, es una operación |
| **2** | **Cadencia de la tanda inicial**: cuántas entradas en cuántos minutos | **La firma del nacimiento.** Veintiséis en trece minutos es un fondo preparado, no una semana de trabajo |
| **3** | **Proporción de entradas con fecha de ataque distinta de la de publicación** | **El discriminante más útil de toda esta serie.** Un actor que empieza a declarar fechas anteriores está aportando datos comprobables; uno que nunca lo hace, no |
| **4** | **Dispersión sectorial y geográfica** | Un sesgo que aparece con el tiempo indica **cómo obtiene el acceso**; la dispersión persistente apunta a material heterogéneo de origen ajeno |
| **5** | **La lista de ceros**: qué campos están vacíos —rescate, tamaño, prensa, muestras, TTP— | **Cada cero es un disparador.** El primer campo que se llene dice en qué dirección evoluciona el objeto |
| **6** | **El canal de contacto con la víctima** | **El criterio más discriminante del triaje** de `CTI-2026-042`: portal es operación, correo es herramienta. **En este caso no se pudo obtener, y es `G-2`** |

**Y la regla de decisión a dos semanas:**

| Si a los catorce días… | Entonces |
|---|---|
| **El catálogo no ha crecido** | **Sitio sembrado o abandonado.** Cerrar la línea de vigilancia |
| **Ha crecido a ritmo, con fechas de ataque anteriores y distintas** | **Operación real.** Abrir expediente |
| **Ha crecido en tandas, todo con fecha del día** | **Sigue sin discriminar.** Mantener vigilancia y buscar solapamiento de víctimas con otros actores |
| **Ha desaparecido** | **Registrar y cerrar.** Y buscar el mismo material bajo otra marca, que es el patrón que esta cartera ha visto cinco veces |

**Advertencia añadida en v1.3:** los campos 2 y 3 miden al rastreador mientras no se demuestre lo contrario. En este caso la cadencia era el paso de escritura del recolector y la fecha de ataque, un valor por omisión (`KJ-1`). **El plazo de pago sí lo escribe el actor**, y fue lo que discriminó.

**Las tres advertencias de uso.**

1. **Este protocolo no analiza: prepara el análisis.** Es deliberado. **La tentación en el primer día es escribir un perfil, y un perfil de un objeto de horas es una ficción con estructura de informe.**
2. **El campo 3 es el que más rinde y el que nadie mira.** De los seis actores nuevos de esta serie, uno declara fecha de ataque distinta en el 100 % de sus entradas y dos en el 0 %. **Esa diferencia separó, en esta serie, a la operación mejor evidenciada de las dos peores.**
3. **Y la decisión por omisión a los catorce días debe ser cerrar, no continuar.** Una lista de vigilancia que sólo crece deja de ser una lista de vigilancia. **El coste de cerrar una línea que luego resulta importante es un expediente tardío; el de mantener cuarenta líneas abiertas es no mirar ninguna.**

## Anexo E — Marcos de referencia empleados

- **ICD 203**, con la adición de la categoría **`NO EVALUABLE`** del `Anexo C`, distinta de `SIN RESOLVER`: la primera pide colección, la segunda pide una prueba discriminante.
- **Código Admiralty/OTAN**, con credibilidad degradada a **3** para la fuente propia por tratarse de lectura de portada y no de datos estructurados, y con la observación de que `B-2` **no corrobora** `B-1` sino que la reproduce.
- **Triaje de un grupo recién nombrado**, `Anexo D` de `CTI-2026-042`, aplicado en `O-4`: **un criterio de siete**, clase «reclamación sin respaldo».
- **MITRE ATT&CK**: dos técnicas observables desde v1.3 (`T-1`). El nivel técnico se omite: no hay un solo dato que lo sostenga.
- **Protocolo de las primeras veinticuatro horas**, propio de este informe (`Anexo D`): seis campos, diez minutos, y una regla de decisión a catorce días cuyo valor por omisión es **cerrar**.

## Anexo F — Paquete legible por máquina

Las tablas `cti:ioc` alimentan `ioc_index.csv`. **Cuatro advertencias:**

1. **Hay un solo indicador, el dominio del sitio de filtración** (v1.3). `PAP:WHITE`. No señala una intrusión, sino una visita al sitio. **Las otras nueve filas del `Anexo A` son un registro de línea base**, no indicadores, y van con tipo `cartera` para que **no entren en los agregados planos**.
2. **No se reproduce ningún nombre de víctima.**
3. **La fila con mayor valor del anexo es la lista de ceros**: cada campo vacío es un disparador, y el primero que se llene dirá en qué dirección evoluciona el objeto.
4. **Este informe caduca el 2027-01-22.** La comparación a catorce días prevista para el 2026-12-03 se hizo en v1.3 (`E-6.1`).

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| 1.3 | 2026-12-23 | **Revalidación completa con otra fuente, ransomware.live.** **Confirma y refuerza `KJ-7`**: 18 de las 26 entradas iniciales ya eran de insomnia, frente a las 16 de 27 de v1.1. **Añade `KJ-8`**: lo publicado después no procede de insomnia, y el plazo de pago separa las dos poblaciones. **Añade `KJ-9`**: revela a sus víctimas por etapas, de modo que 36 entradas son 30 organizaciones. **Modifica `KJ-1` a `KJ-6`**, y entre ellos corrige varias afirmaciones propias: el actor no apareció el 19 de noviembre, la ausencia total de fuentes ya no es cierta y la sanidad de su catálogo es heredada. **Retira los 94 días de separación con insomnia**, que eran fechas de carga de cti.fyi. **`KJ-4`**: Argentina y Panamá; la entrada colombiana del rastreador es una empresa egipcia; ninguna chilena. Disparadores: `I-1` CUMPLIDO en parte, `I-4` CUMPLIDO, `I-3` ya CUMPLIDO en v1.1. Cierra `G-1`, `G-4` y `G-5`. Añade el mapa ATT&CK (`T-1`) y el dominio del sitio como único indicador. Cambia título, resumen y foco regional. **La caducidad se extiende al 2027-01-22**: se volvieron a comprobar todos los juicios; no son reverificables las cifras de cti.fyi (`E-6.5`) | Célula CTI |
| 1.2 | 2026-11-19 | **Añade `§E-5.3`: una tercera fuente fecha la tanda el 4 de noviembre**, frente al 11 de cti.fyi y el 19 de v1.0 — **quince días entre los extremos**, con las tres contando 25, 27 y 26 entradas. **Corrige el supuesto de v1.0 de que el actor «apareció hoy»**: apareció hoy para nuestro observador. Consigna la colisión de nombres de la ficha de CTIWatch con una familia de Malpedia de 2025 | La fecha de `KJ-1` deja de ser un hecho del actor |
| 1.1 | 2026-11-19 | **Se responde la pregunta central del informe, y en contra de las dos hipótesis de `KJ-1`.** Incorpora `KJ-7` y `§E-5`: **el 59 % del catálogo de este actor (16 de 27 entradas) estaba ya publicado por `insomnia` entre agosto y septiembre de 2026**, con dirección unánime en 16 de 16 casos y separación mediana de **94 días**. **Cambia la clasificación** de «reclamación sin respaldo» a **marca republicadora**, y el triaje de **uno a tres criterios de siete**. **Corrige una medición propia de v1.0:** la ventana de «trece minutos» de `KJ-1` era el intervalo entre dos sondeos del rastreador, no la duración de la publicación. Cierra `G-3` parcialmente, degrada `G-4` a prioridad 2 y abre **`G-7`** sobre las once entradas sin contrastar. **El disparador `I-3` se cumplió.** La caducidad **no se extiende**: ningún juicio sobre capacidad del actor se ha revalidado | Célula CTI |
| 1.0 | 2026-11-19 | Emisión inicial, **octava y última de la serie `046`–`053`**, y la más corta de la cartera. Incluye: la **tanda de veintiséis entradas en trece minutos** con marcas de tiempo (`KJ-1`); el **hallazgo de método de la discrepancia entre el front-end y la API de un mismo rastreador**, verificado con cuatro consultas, dos de ellas servidas desde caché (`KJ-2`, `O-2`); la constatación de **cero fuentes independientes** (`KJ-3`); la **única posible víctima argentina de los seis actores nuevos del lote**, con la salvedad de que el dato es de segunda mano (`KJ-4`); la **clasificación provisional honesta: un criterio de siete, clase «reclamación sin respaldo»** (`KJ-6`, `O-4`); la **omisión completa de los niveles táctico y técnico**, primera vez en la cartera; la adición de la categoría **`NO EVALUABLE`** al léxico (`Anexo C`); el **registro de línea base** del `Anexo A`, que es el contenido principal; y el **protocolo de las primeras veinticuatro horas** del `Anexo D` | Célula CTI |

> **Nota sobre esta emisión, y cierra la serie.** Este informe es
> deliberadamente el más corto y el más pobre de la cartera, porque su objeto
> lo es. **El requisito pedía los ocho actores del top 10 de un ranking de
> siete días, y el tercer puesto de ese ranking resultó ser un sitio de horas
> sin una sola fuente independiente.** La respuesta correcta a «perfila este
> actor» cuando no hay base no es el silencio ni un perfil inventado: es un
> documento que lo diga, que registre lo que se pudo medir, y que fije la fecha
> en que habrá que volver a mirar.
>
> **Y ése es también el juicio de la serie entera sobre su propio punto de
> partida:** de los ocho actores del top 10, **dos tenían historia, inventario
> y —en un caso— aviso gubernamental; cinco habían aparecido en las últimas
> seis semanas; y uno apareció el día de emisión.** El ranking no estaba
> equivocado: medía publicaciones, que es lo que dice medir. **Lo que no se
> puede hacer es leerlo como un orden de prioridades.**

## Anexo H — Realimentación del consumidor

1. **Si su organización aparece en este catálogo: ¿la entrada tenía plazo de pago, y figuraba antes en insomnia?** Es la comprobación que confirmaría o tumbaría `KJ-8`.
2. **¿Alguna víctima ha confirmado o negado una intrusión propia de este actor?** Cerraría `G-7`, la brecha principal.
3. **¿Alguien dispone de una nota de rescate, un canal de contacto o una muestra?** Permitiría empezar el perfil de capacidades que hoy no existe (`KJ-6`).
4. **¿Reconoció su organización en una descripción anónima antes de que publicaran el nombre?** Ayudaría a medir cuánto aviso da la revelación por etapas (`KJ-9`).
5. **¿Alguien ha encontrado un actor que declare de verdad su fecha de ataque?** El `Anexo D` confiaba en ese campo; en este caso lo rellenaba el rastreador (`E-6.1`).

*Fin del informe `CTI-2026-053` v1.3.*
