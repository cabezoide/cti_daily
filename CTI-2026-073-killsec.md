---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-073"
version: "1.0"
tipo: "Perfil de marca de extorsión incautada + falso positivo de clase del tercer instrumento"
foco_regional: "Chile con UNA víctima medida, sanidad · Latinoamérica 25 de 286 (8,7 %)"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "KILLSEC · KillSecurity · Kill Security 3.0 · `killsec`"
fecha: "2026-12-02"
caduca: "2027-02-01"
distribucion: "Elaborado con SEIS MEDICIONES PROPIAS fechadas el 02-12-2026: el histórico completo por grupo (286 entradas, frente a las 151 del fichero anual); la telemetría viva del catálogo; la cronología anual y mensual; el control de que la recolección siguió viva tras el silencio; los cuatro instrumentos de fechado; y una revisión del campo de dominio de las 17.958 entradas del censo. **La aportación central es que la telemetría viva corrobora la incautación de una forma que ninguna cobertura puede: el catálogo marca el sitio de filtración como DISPONIBLE y el título de la página que devuelve es «This site has been seized».** Presencia en el feed no es operación, que es el reverso exacto de la regla que esta cartera ya tenía escrita. **La segunda es el control que convierte el silencio en dato: cero entradas de esta marca después del 18-09-2026, mientras las otras tres marcas del mismo lote suman 43, 16 y 1 en la misma ventana.** **La tercera es que el declive PRECEDE a la incautación —de 14,8 entradas al mes en 2024 a 3,1 en 2026— y eso cambia cómo se lee el efecto de la operación policial.** **Y la cuarta es un falso positivo de clase del tercer instrumento, publicado hace dos días, que este expediente dispara: 193 entradas del censo llevan en el campo de dominio algo que no es un dominio, y la contaminación está medida y acotada.** La colección se disparó al revisar un mapa de priorización de un proveedor comercial de inteligencia; ese mapa NO se cita como fuente y ninguna afirmación se apoya en él, conforme a `CTI-2026-031` §B.1, y el nombre propietario con que ese proveedor rotula a este actor NO se reproduce. Difusión libre, conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-073
## KILLSEC: el catálogo marca su sitio como disponible y el título de la página dice que ha sido incautado
### El control que convierte un silencio en dato, el declive que precede a la operación policial, y el falso positivo de clase que el instrumento de anteayer no veía

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-073` |
| Versión | **1.0 — 2026-12-02** |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de marca de extorsión incautada + falso positivo de clase del tercer instrumento |
| Actor | **`KILLSEC`**, también rotulada como servicio de seguridad en sus propios sitios. Nacida como colectivo hacktivista alineado con un movimiento conocido, **giró a extorsión en octubre de 2023** y **lanzó plataforma de afiliados en junio de 2024** con un reparto del 88 % |
| Lo que la distingue | **Es el primer actor de esta cartera cuya incautación se corrobora con telemetría viva en vez de con cobertura.** El catálogo marca su sitio de filtración como **disponible**, y el título de la página que devuelve es **«This site has been seized»** |
| Foco regional | **Chile: UNA víctima medida, en sanidad.** Latinoamérica 25 de 286 (8,7 %). **La India es su segundo país con 50 entradas, el 17,5 %** |
| Horizonte | **Cerrada, con reservas.** Última entrada **18-09-2026**, doce días antes de la fecha de incautación que informan las fuentes. **Y el declive empezó mucho antes** |
| Caducidad | **2027-02-01 (61 días).** Lo que caduca no es el perfil sino la pregunta de si vuelve con otro nombre |
| Origen de los datos | **Seis mediciones propias del 02-12-2026**: histórico por grupo (**286** frente a 151 del anual), telemetría del catálogo, cronología, **el control de recolección viva**, los cuatro instrumentos, y una revisión del campo de dominio de las **17.958** entradas del censo |
| Relación con otros informes | **Es la otra mitad del argumento de `CTI-2026-071` §E-3:** a este actor le apagaron el sitio; aquél diseñó su publicación para que no se pueda apagar. **Y corrige el tercer instrumento de `CTI-2026-070`**, con el control de que las conclusiones ya publicadas no se mueven |
| Paquete legible por máquina | Las tablas `cti:ioc` del `Anexo A` alimentan `ioc_index.csv`: **dos espejos con su estado y su título medidos** —uno de ellos el de la incautación—, y nada más. **Cero direcciones, cero hashes, cero herramientas**: el catálogo declara las dos listas vacías y ninguna fuente consultada publica artefactos |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **La telemetría viva corrobora la incautación, y lo hace de una forma que ninguna cobertura puede.** El catálogo que alimenta nuestra vigilancia registra dos espejos de esta marca. Uno figura como **disponible**, y el título de la página que devuelve es **«This site has been seized»**. El otro, rotulado con el nombre de la segunda versión de la marca, figura como **no disponible**. Valoramos **muy probable** *(80–95 %)* que la infraestructura esté bajo control de un tercero y no del actor, porque un operador no publica ese título sobre su propio sitio. **Confianza: alta.** *Base:* §X-2, consulta propia al catálogo el 02-12-2026. *Consecuencia:* **es la primera incautación de esta cartera corroborada por medición y no por nota de prensa**, y el mecanismo es reproducible por cualquiera en una consulta.

**KJ-2.** **Y de ahí sale una regla de método que es el reverso exacto de la que ya teníamos.** Esta cartera tenía escrito que **la ausencia en el feed no es retirada**. Este expediente añade la simétrica: **la presencia en el feed no es operación.** Un control automático de disponibilidad habría puntuado este sitio como **vivo** el 02-12-2026, porque responde. Valoramos **casi con certeza** *(≥99 %)* que el indicador de disponibilidad del catálogo mida *que algo contesta*, no *que el actor publique*. **Confianza: alta.** *Base:* §X-2. *Consecuencia:* el campo de disponibilidad **no sirve solo para decidir si un actor opera**; hay que leer el título, y por eso `I-2` pide incorporarlo a la vigilancia diaria.

**KJ-3.** **El silencio de esta marca es del actor y no del recolector, y eso hubo que comprobarlo.** Su última entrada es del **18-09-2026**. En la ventana posterior, el mismo recolector ingirió **43** entradas de una de las marcas de este lote, **16** de otra y **1** de la tercera; **de esta, cero**. Valoramos **casi con certeza** *(≥99 %)* que el cese sea real y no un fallo de colección. **Confianza: alta.** *Base:* §O-3, control propio sobre los cuatro históricos del lote. *Consecuencia:* la regla de la cartera —la ausencia en el feed no es retirada— **no se abandona: se satisface con un control**, y el control cuesta una consulta.

**KJ-4.** **Pero el declive precede a la incautación, y eso cambia cómo se lee la operación policial.** Medido: **14,8 entradas al mes en 2024, 11,6 en 2025 y 3,1 en 2026** —un factor 4,8—, y la última entrada cae **doce días antes** de la fecha de incautación que informan las fuentes. Valoramos **probable** *(55–80 %)* que la operación policial cerrara una operación **ya en declive acentuado** y no una en pleno rendimiento. **Confianza: moderada.** *Base:* §O-2, cronología propia, frente a la fecha de incautación de grado `C3`. *Consecuencia incómoda:* **atribuir el cese a la incautación sobreestima su efecto**. Las dos cosas son ciertas —la incautación ocurrió y el actor paró—, y el orden de las magnitudes importa.

**KJ-5.** **El tercer instrumento de esta cartera, publicado hace dos días, tiene un falso positivo de clase, y este expediente lo dispara.** De las **17.958** entradas del censo, **193 (1,07 %)** llevan en el campo de dominio algo que no es un dominio: un punto suelto, marcadores literales como «none» o «not provided», el nombre reservado de documentación `example.com`, y **103 nombres enmascarados con asteriscos**. Víctimas distintas colapsan en la misma cadena, y el instrumento lee republicación donde hay dos víctimas. **Esta marca aporta tres de esas entradas.** Valoramos **casi con certeza** *(≥99 %)* el defecto. **Confianza: alta.** *Base:* §X-1, medición propia sobre el censo completo. *Consecuencia:* el instrumento necesita un filtro de validez de dominio **antes** de contar, y queda escrito en §X-1.2.

**KJ-6.** **Y la contaminación está medida y acotada, que es la mitad que importa.** Afecta a **26 de 228 marcas** y produce **12 pares de valor repetido dentro de una misma marca** —`genesis` con un punto suelto en **16 días distintos** y una marca de pagos con **ocho** patrones enmascarados—. En este expediente cambia la cifra agregada: **de 9 entradas de exceso a 7**. Pero **de los racimos de ocho o más entradas de todo el censo, el número cuyo veredicto se voltea al aplicar el filtro es CERO**, y el 38 % de `CTI-2026-072` sale **idéntico** con filtro y sin él. Valoramos **casi con certeza** *(≥99 %)* que ninguna conclusión ya publicada se mueva. **Confianza: alta.** *Base:* §X-1.1. *Consecuencia:* se corrige el instrumento **sin** reeditar informes, y se dice por qué — que es lo contrario de lo que habría hecho falta si el recuento hubiese volteado un solo veredicto.

**KJ-7.** **El cuarto discriminante da hueco y NO da volcado, que es su caso negativo.** La fecha de alta de la marca en el catálogo es el **21-03-2024** y coincide con su primera entrada; pero el propio catálogo sitúa el giro a extorsión en **octubre de 2023** y el lanzamiento de la plataforma de afiliados en **junio de 2024**. Hay, por tanto, un hueco de unos cinco meses entre actor y sitio. **Y el primer mes del sitio tiene cinco entradas: no hay volcado de acumulado.** Valoramos **muy probable** *(80–95 %)* que el hueco exista y **casi con certeza** *(≥99 %)* que no hubo volcado. **Confianza: alta.** *Base:* §X-3. *Consecuencia:* el cuarto discriminante de `CTI-2026-071` **avisa de un riesgo, no lo declara**: el hueco es condición necesaria de un volcado y no suficiente, y aquí está el ejemplo que lo demuestra.

**KJ-8.** **Chile: una víctima, en sanidad, y coherente con el sector que la marca declara perseguir.** `cofar.cl`, clasificada en sanidad, publicada el **16-01-2025**. Y la sanidad es el tercer sector del expediente con **43 de 286 (15 %)**. Valoramos **casi con certeza** *(≥99 %)* la reclamación y **no evaluada** su veracidad. **Confianza: alta** para el registro, **ninguna** para el hecho. *Base:* §O-4, medición propia. *Consecuencia:* una sola chilena en treinta meses sostiene **BAJO** en §3.5, y el sector es el dato aprovechable: el perfil sectorial de este actor **sí** distingue, y la sanidad chilena es el destinatario natural de §E-4.

**KJ-9.** **La India es su segundo país con 50 entradas, el 17,5 %, y es un rasgo poco común.** Estados Unidos 87, **India 50**, Reino Unido 11, Brasil 10. Valoramos **casi con certeza** *(≥99 %)* el reparto y **posible** *(40–60 %)* que la concentración india proceda de su etapa hacktivista, que las fuentes describen alineada con un movimiento con presencia en esa región. **Confianza: alta** para el reparto, **baja** para la explicación, y por eso es `G-5`. *Base:* §O-5. *Consecuencia:* la proporción india es **el doble** de la latinoamericana completa, lo que confirma que esta marca nunca tuvo foco regional.

**KJ-10.** **Y el recuento público vuelve a fallar, con el segundo coste más alto medido.** El histórico por grupo da **286** entradas; el fichero anual, **151**. Valoramos **casi con certeza** *(≥99 %)* las cifras. **Confianza: alta.** *Base:* medición propia. *Consecuencia:* **la regla `R7` cuesta aquí 135 entradas, el 47 %** —peor en proporción que las 67 del 42 % de `CTI-2026-072`—, porque esta marca empezó en marzo de 2024 y el fichero anual arranca en 2025. **Con el filtro de `KJ-5` aplicado, los dominios distintos son 268**, y ése es el número.

> **Qué cambiaría estos juicios.** Cuatro falsadores: **(1)** que el título del espejo cambie y vuelva a publicar víctimas, lo que refutaría `KJ-1` y `KJ-3` a la vez; **(2)** que aparezca una declaración oficial en original con fecha distinta de la que informan las fuentes, lo que movería `KJ-4`; **(3)** que una marca nueva publique un catálogo con solape alto contra estas 268 víctimas, lo que sería la firma positiva de rebautizo de `CTI-2026-055`; **(4)** que algún racimo del censo voltee su veredicto al aplicar el filtro, lo que obligaría a reeditar informes y refutaría `KJ-6`.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

A esta marca le incautaron el sitio. Lo informan varias fuentes: una operación policial
coordinada a finales de septiembre de 2026, con una decena de países implicados, un volumen
de datos recuperado del orden de cien terabytes y la detención de un presunto operador muy
joven en Europa. Son fuentes de cobertura, y esta cartera no ha leído ninguna declaración
oficial en original.

**Pero no hace falta creer la cobertura para saber que el sitio no es suyo.** El catálogo que
alimenta nuestra vigilancia diaria registra dos espejos. Uno de ellos **figura como
disponible**, y el título de la página que devuelve es **«This site has been seized»**. El
otro, el de la segunda versión de la marca, no responde. Un operador no pone ese título sobre
su propio sitio.

**Y de ahí sale lo más útil del informe, que es una regla.** Esta cartera tenía escrito, desde
que empezó a usar telemetría viva como fuente, que **la ausencia en el feed no es retirada**.
Este expediente aporta la simétrica: **la presencia en el feed no es operación.** Cualquier
comprobación automática de disponibilidad habría marcado este sitio como vivo hoy, porque
contesta. Lo que hay que leer no es si contesta: es qué dice.

**El silencio, por su parte, se comprobó en vez de suponerse.** La última entrada de esta
marca es del 18 de septiembre de 2026. En la ventana posterior, el mismo recolector ingirió
43 entradas de otra marca de este lote, 16 de otra y 1 de la tercera; de ésta, **cero**. El
recolector estaba vivo. El que paró fue el actor.

**Lo que sigue es menos cómodo, y es medición propia.** El declive de esta marca **empezó
mucho antes de la incautación**: 14,8 entradas al mes en 2024, 11,6 en 2025 y **3,1 en 2026**,
un factor 4,8. Y la última entrada cae doce días antes de la fecha que las fuentes dan para la
operación. Las dos cosas son ciertas —la incautación ocurrió y el actor dejó de publicar—,
pero **atribuir el cese a la incautación sobreestima su efecto**: lo que se cerró era una
operación ya menguante.

**Y hay un hallazgo contra nuestro propio instrumental.** Hace dos días esta cartera publicó
su tercer instrumento de fechado: la fracción de un racimo cuyos dominios ya había publicado
antes la misma marca. **Este expediente le encuentra un falso positivo de clase.** De las
17.958 entradas del censo, **193 llevan en el campo de dominio algo que no es un dominio**: un
punto suelto, marcadores literales como «none», el nombre reservado de documentación
`example.com` —que esta marca aporta tres veces— y **103 nombres enmascarados con asteriscos**,
que es el actor destapando a medias. Víctimas distintas colapsan en la misma cadena y el
instrumento lee republicación donde hay dos víctimas distintas.

**La otra mitad del hallazgo es la que importa para no alarmar: está acotada.** Afecta a 26 de
228 marcas y produce 12 pares dentro de una misma marca. En este expediente cambia la cifra
agregada, de 9 entradas de exceso a 7. Pero **de todos los racimos de ocho o más entradas del
censo, los que cambian de veredicto al aplicar el filtro son CERO**, y el 38 % que
`CTI-2026-072` publicó hoy sale idéntico con filtro y sin él. Se corrige el instrumento y **no
hay que reeditar nada** — y eso se dice porque se midió, no porque convenga.

Para Chile hay **una víctima en treinta meses**, `cofar.cl`, en sanidad. El dato aprovechable
no es el número sino el sector: la sanidad es el tercer sector del expediente con el 15 %, y
las fuentes describen una marca que la persigue deliberadamente. **Su segundo país es la
India, con 50 entradas y el 17,5 %** —el doble que toda Latinoamérica junta—, lo que confirma
que nunca tuvo foco regional.

Y este informe es la otra mitad de un argumento que empezó esta mañana. El actor de
`CTI-2026-071` guarda su blog de filtraciones en una cadena de bloques pública precisamente
para que no haya sitio que incautar. **A este se lo incautaron.** Los dos juntos dicen qué
sigue funcionando y qué no, y están en §E-3.

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde este informe

1. **¿Se puede corroborar una incautación con telemetría?** Sí, y §X-2 dice cómo: leer el
   título, no sólo el estado.
2. **¿Cuándo se puede afirmar que un actor ha parado?** §O-3: cuando el control de
   recolección viva lo permite.
3. **¿Cuánto efecto tuvo la operación policial?** §O-2 mide el declive previo y §E-2 dice qué
   se puede y qué no se puede atribuir.
4. **¿Es fiable el tercer instrumento?** §X-1 encuentra su falso positivo de clase y §X-1.1
   mide su alcance.

### 3.2 Qué NO responde

- **No verifica la operación policial en fuente primaria.** Ninguna declaración oficial se
  leyó en original. `G-1`.
- **No verifica la víctima chilena.** `G-2`.
- **No dice si la marca vuelve con otro nombre.** `G-3`, y es la pregunta que caduca.
- **No da vector de acceso inicial, cifrador ni herramientas.** El catálogo declara las dos
  listas **vacías** y ninguna fuente consultada publica artefactos. `G-4`.
- **No explica la concentración india.** `G-5`.

### 3.3 Fuentes y grados

<!-- cti:table highlight="propia" -->

| Fuente | Tipo | Cred. | Info. | Nota |
|---|---|---|---|---|
| **Medición propia — histórico por grupo**, 02-12-2026 | Propia | **A** | **1** | **286** entradas frente a 151 del anual. Base de `KJ-10` |
| **Medición propia — telemetría del catálogo**, 02-12-2026 | Propia | **A** | **1** | **El título «This site has been seized» en un espejo marcado disponible.** Base de `KJ-1` y `KJ-2` |
| **Medición propia — control de recolección viva**, 02-12-2026 | Propia | **A** | **1** | 43, 16 y 1 entradas de las otras tres marcas del lote frente a 0 de ésta. Base de `KJ-3` |
| **Medición propia — cronología anual y mensual**, 02-12-2026 | Propia | **A** | **1** | El declive 14,8 → 11,6 → 3,1. Base de `KJ-4` |
| **Medición propia — campo de dominio del censo completo**, 02-12-2026 | Propia | **A** | **1** | 193 de 17.958. Base de `KJ-5` y `KJ-6` |
| Descripción del catálogo de grupos | OSINT agregado | **D** | **4** | Origen hacktivista, giro a extorsión en octubre de 2023, plataforma de afiliados en junio de 2024, reparto del 88 %, sectores declarados. **Y declara herramientas y técnicas VACÍAS** |
| Cobertura de la operación policial | OSINT | **C** | **3** | Fecha, países implicados, volumen de datos, detención de un presunto operador joven. **No leída en original.** `G-1` |
| `CTI-2026-070` | Propia (cartera) | **A** | **1** | De allí viene el tercer instrumento, y aquí se corrige |
| `CTI-2026-071`, `CTI-2026-072` | Propia (cartera) | **A** | **1** | El cuarto discriminante y el caso positivo del tercero. Los dos se matizan aquí |

### 3.4 Lo que esta cartera hizo distinto esta vez

**Se buscó el defecto del instrumento recién publicado, en vez de usarlo y seguir.** El tercer
instrumento se publicó hace dos días y hoy ya ha dado un caso positivo (`CTI-2026-072`). Antes
de apoyarse en él una tercera vez, se revisó el campo del que depende en las 17.958 entradas
del censo. **Apareció un falso positivo de clase.** Es el mismo procedimiento con que
`CTI-2026-069` encontró el falso negativo del primero.

**Y se midió el alcance del defecto antes de contarlo, no después.** La pregunta que decide si
hay que reeditar informes es si algún veredicto se voltea. Se midió: **cero**. Se publica el
número junto al defecto, porque un defecto sin alcance medido asusta sin informar.

**Se comprobó el silencio con un control en vez de suponerlo.** La cartera tenía la regla
escrita; esta vez se ejecutó.

**Y se separó lo que la incautación explica de lo que no.** §E-2 dice las dos cosas: ocurrió,
y el declive la precede.

### 3.5 Veredicto

<!-- cti:table highlight="BAJO" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — victimología** | **BAJO** | Una víctima en treinta meses, no verificada. `KJ-8` |
| **Relevancia para Chile — sectorial** | **MEDIO** | Sanidad, tercer sector del expediente con el 15 %, y perseguido deliberadamente según las fuentes. `KJ-8` |
| **Relevancia para Latinoamérica** | **BAJO** | 8,7 %, menos de la mitad que la India sola. `KJ-9` |
| **Actividad actual** | **CESADA, con control** | Cero entradas tras el 18-09-2026 con recolección demostradamente viva. `KJ-3` |
| **Fiabilidad del recuento público** | **BAJA** | 286 frente a 151; dominios distintos 268. `KJ-10` |
| **Probabilidad de rebautizo** | **NO EVALUADA** | `G-3`. Es lo que caduca |
| **Capacidad técnica propia** | **NO EVALUABLE** | El catálogo declara herramientas y técnicas vacías; ninguna fuente publica artefactos. `G-4` |
| **Accionabilidad defensiva** | **MUY BAJA** | Nada que firmar. §E-4 es criterio y vigilancia de rebautizo |
| **Aporte metodológico a la cartera** | **ALTO** | La regla simétrica de telemetría, el control de silencio, y el falso positivo acotado del tercer instrumento. `KJ-2`, `KJ-3`, `KJ-5`, `KJ-6` |

---

# NIVEL ESTRATÉGICO

## E-1. De colectivo hacktivista a plataforma de afiliados

<!-- cti:timeline -->

| Período | Qué dicen las fuentes y qué medimos |
|---|---|
| **Antes de octubre de 2023** | Colectivo hacktivista alineado con un movimiento conocido. Grado `D4` |
| **Octubre de 2023** | **Giro a extorsión.** Grado `D4`. Cinco meses antes de que exista el sitio que medimos |
| **21-03-2024** | **Alta de la marca en el catálogo y primera entrada medida, el mismo día.** Cinco entradas ese mes: **no hay volcado de acumulado** (`KJ-7`) |
| **Junio de 2024** | **Lanzamiento de plataforma de afiliados** con reparto del **88 %** y, según otras fuentes, cuota de entrada baja. Grado `D4`/`C3` |
| **Octubre–diciembre de 2024** | **Su máximo: 33, 33 y 28 entradas.** Medido |
| **2025** | **128 entradas**, 11,6 al mes. Medido |
| **2026** | **25 entradas**, 3,1 al mes. Medido |
| **18-09-2026** | **Última entrada del expediente.** Medido |
| **Finales de septiembre de 2026** | **Operación policial coordinada** con una decena de países, un volumen de datos del orden de cien terabytes y la detención de un presunto operador muy joven en Europa. Grado `C3`, **no leída en original** (`G-1`) |
| **02-12-2026** | **El espejo principal responde y su título es «This site has been seized».** El de la segunda versión de la marca, no. Medido |

El trayecto —hacktivismo, giro a lucro, plataforma de afiliados con reparto generoso— es el
mismo de varias marcas de esta cartera, y el reparto del 88 % es alto incluso en ese mercado:
sugiere una marca que compraba volumen de afiliados con margen, no con tecnología.

## E-2. Qué explica la incautación y qué no

<!-- cti:bars title="Entradas por mes · el declive precede a la operación policial" -->

| Período | Entradas/mes |
|---|---|
| **2024 (9 meses activos)** | **14,8** |
| **2025 (11 meses activos)** | **11,6** |
| **2026 (8 meses activos)** | **3,1** |

Y el detalle de 2026, mes a mes: 2, 5, 8, nada, 3, 2, 3, **1**, **1**. Ocho meses con
actividad y ninguno por encima de ocho entradas.

<!-- cti:note type="warn" -->

> **Las dos afirmaciones son ciertas y el orden importa.**
>
> **(1)** Hubo una operación policial a finales de septiembre de 2026 y el sitio está hoy en
> manos de un tercero: eso lo medimos nosotros (`KJ-1`).
>
> **(2)** **El actor ya publicaba a un quinto de su ritmo de 2024 antes de que la operación
> ocurriera**, y su última entrada cae doce días antes de la fecha informada.
>
> De modo que **la incautación no explica el declive: lo remata.** Valoramos **probable**
> *(55–80 %)* que la operación cerrara una actividad ya menguante. Decirlo no resta mérito a
> la operación —retirar infraestructura y recuperar datos tiene valor propio—, pero **medir su
> efecto por el cese de publicaciones lo sobreestima**, porque el cese estaba en curso.
>
> **Y hay una lectura alternativa que no se puede descartar** (`G-6`): que el declive de 2026
> fuese ya consecuencia de una investigación en marcha —presión, afiliados que se van,
> cautela—. Eso invertiría la causalidad sin cambiar las cifras. No tenemos con qué decidirlo.

## E-3. Las dos mitades del argumento sobre si la incautación sigue funcionando

<!-- cti:detalle -->

Este lote de cuatro informes contiene, por casualidad de la colección, los dos extremos del
problema. Conviene ponerlos juntos porque la conclusión no es la que sugiere ninguno por
separado:

<!-- cti:table highlight="no hay sitio que incautar" -->

| | El actor de `CTI-2026-071` | **Este actor** |
|---|---|---|
| Dónde publica | **En dos contratos de una cadena de bloques pública**, leídos por seis puntos de acceso compartidos | En servicios ocultos propios |
| Qué pasa si se incauta la infraestructura | **No hay sitio que incautar.** El sustrato es una red entera de uso legítimo | **El sitio queda en manos de un tercero, y hoy muestra el aviso de incautación** |
| Estado el 02-12-2026 | **Publicando**, última entrada del 01-12-2026 | **Cesado**, última entrada del 18-09-2026 |
| Qué dice de la contramedida | Que **para este diseño no sirve** | Que **para el diseño clásico sigue sirviendo** |

**La conclusión no es que la incautación haya dejado de funcionar.** Es más estrecha y más
útil: **funciona contra quien aloja su propia publicación, y el diseño que la elude ya existe
y está medido.** El primero de los dos actores dice explícitamente que ese es su propósito.

Valoramos **posible** *(40–60 %)* que el diseño en cadena de bloques se extienda a otras
marcas en los próximos doce meses, y es la tarea `I-5`: si se extiende, la retirada de
infraestructura pierde eficacia de forma general y hay que invertir en las otras palancas
—detención, seguimiento de pagos, cooperación— que en este caso también se usaron.

## E-4. Qué hacer, que es poco y es de criterio

<!-- cti:detalle -->

Con el sitio incautado y cero artefactos publicados, no hay defensa técnica específica. Lo
que queda:

1. **Vigilar el rebautizo, no el actor.** `G-3` es la pregunta abierta. El procedimiento es
   el de `CTI-2026-055`: si aparece una marca nueva, cruzar su catálogo contra estas **268**
   víctimas. **Y con la corrección de `CTI-2026-072` §X-2**: mirar también si algún espejo
   conocido reaparece con rótulo nuevo, que es la señal positiva.
2. **Para la sanidad chilena, el dato aprovechable es el sectorial y no el chileno.** Una
   víctima nacional no justifica un programa; **el 15 % sanitario de un actor que la perseguía
   deliberadamente sí justifica revisar** que las medidas genéricas de `CTI-2026-070` §E-4
   —acceso remoto perimetral, cuentas administrativas, escritorio remoto— estén aplicadas en
   los prestadores de salud.
3. **Si alguna organización chilena fue nombrada en este sitio, los datos pueden estar ahora
   en manos de la autoridad que lo incautó.** Es una consecuencia práctica de `KJ-1` que
   conviene conocer: el volumen recuperado que informan las fuentes es del orden de cien
   terabytes, y los procesos de notificación a afectados de operaciones así suelen ser
   posteriores. **No es una acción nuestra, es una expectativa que ajustar.**
4. **Y no dar por muerto al operador por tener el sitio muerto.** La detención que informan
   las fuentes alcanza a una persona; el reparto del 88 % implica afiliados, y los afiliados
   sobreviven a la marca. Es exactamente el tercer sentido del cero de solape de
   `CTI-2026-071` §O-5: **el afiliado se lleva su acceso a otro cifrador.**

## E-5. El coste del fichero equivocado, otra vez

<!-- cti:stats -->

| Fuente del recuento | Entradas |
|---|---|
| **Fichero anual del censo (2025+2026)** | **151** |
| **Histórico por grupo** | **286** |
| Dominios en el campo, con valor | 282 |
| **Dominios válidos tras el filtro de `KJ-5`** | **275** |
| **Dominios distintos válidos** | **268** |

**La regla `R7` cuesta aquí 135 entradas, el 47 %: el caso más caro medido por esta cartera en
proporción**, peor que el 42 % de `CTI-2026-072`. La causa es la misma: la marca nació en
marzo de 2024 y el fichero anual del censo arranca en 2025.

**Y el número que se debe citar es 268**, que incorpora las dos correcciones: el histórico
completo en vez del anual, y el filtro de validez de dominio de `KJ-5`.

---

# NIVEL OPERACIONAL

## O-1. El expediente en cifras

<!-- cti:stats -->

| Magnitud | Valor |
|---|---|
| Entradas en el histórico por grupo | **286** |
| Entradas en el fichero anual | 151 |
| Entradas con dominio | 282 |
| **Con dominio VÁLIDO tras el filtro** | **275** |
| **Dominios distintos válidos** | **268** |
| Sin dominio | 4 |
| **Sin país** | **17 (5,9 %)** |
| Dominios repetidos, sin filtro / con filtro | **8 / 7** |
| Entradas de exceso, sin filtro / con filtro | **9 / 7** |
| Ventana | 2024-03-21 → **2026-09-18** |
| Latinoamérica | **25 (8,7 %)** |
| Chile | **1** |
| **India** | **50 (17,5 %)** |
| Espejos declarados / responden | **2 / 1, y el que responde dice que ha sido incautado** |

**Los 17 registros sin país son el 5,9 %**, la peor tasa de los cuatro actores del lote, y
están repartidos por el tiempo —cuatro en septiembre de 2025, tres en marzo, tres en febrero—
y no concentrados, de modo que no son un suceso único sino colección irregular sostenida.

## O-2. La cronología del declive

| Año | Entradas | Meses con actividad | Media mensual |
|---|---|---|---|
| 2024 | 133 | 9 | **14,8** |
| 2025 | 128 | 11 | **11,6** |
| **2026** | **25** | **8** | **3,1** |

Sus tres mayores meses son **octubre de 2024 (33)**, **noviembre de 2024 (33)** y **septiembre
de 2025 (32)**. Después de septiembre de 2025, ningún mes supera las nueve entradas.

Y sus últimas entradas, para que se vea el final: 1 de mayo, 9 de mayo, 14 de mayo, dos el 3
de junio, tres el 23 de julio, una el 23 de agosto y **una el 18 de septiembre de 2026**.

## O-3. El control que convierte el silencio en dato

<!-- cti:table highlight="cero" -->

| Marca del lote | Última entrada | **Entradas posteriores al 18-09-2026** |
|---|---|---|
| El actor de `CTI-2026-070` | 2026-11-30 | **43** |
| El actor de `CTI-2026-071` | 2026-12-01 | **16** |
| El actor de `CTI-2026-072` | 2026-11-30 | **1** |
| **Este actor** | **2026-09-18** | **cero** |

<!-- cti:note type="info" -->

> **Por qué este control es obligatorio y no un adorno.**
>
> Esta cartera tiene escrito, entre los errores medidos al usar telemetría viva como fuente,
> que **la ausencia en el feed no es retirada**: un actor puede desaparecer del feed porque el
> recolector dejó de verlo, porque cambió de dominio, o porque la fuente se rompió.
>
> El control es barato y concluyente: **si el mismo recolector siguió ingiriendo entradas de
> otras marcas en la misma ventana, el silencio es del actor.** Aquí hay 60 entradas de otras
> tres marcas frente a cero de ésta.
>
> **Y conviene notar el caso límite:** la tercera marca del lote tiene **una** sola entrada en
> esa ventana. Si el control se hubiera hecho sólo contra ella, habría sido mucho más débil.
> **Un control de este tipo necesita al menos una marca con recolección abundante**, y es la
> regla que queda escrita en `I-3`.

## O-4. Chile y Latinoamérica

<!-- cti:detalle -->

| Publicación | Dominio | Sector declarado | Verificación propia |
|---|---|---|---|
| **2025-01-16** | `cofar.cl` | **Sanidad** | **ninguna** |

Y el reparto regional completo: Brasil 10, México 6, Colombia 5, Perú 2, Argentina 1,
**Chile 1**. **Veinticinco de 286, el 8,7 %** — menos de la mitad que la India sola.

**El dato aprovechable es el sector, no el país.** Los sectores del expediente: servicios
profesionales 50, tecnología 50, **sanidad 43 (15 %)**, servicios financieros 36,
manufactura 21, comercio 17, educación 16. Las fuentes describen una marca que perseguía
sanidad, finanzas y administración pública deliberadamente, y **el expediente lo corrobora en
el caso de la sanidad**: 15 % está por encima de lo que la sanidad representa en el censo
general.

## O-5. El reparto geográfico, con un rasgo poco común

<!-- cti:table highlight="India" -->

| País | Entradas | % |
|---|---|---|
| Estados Unidos | 87 | 30,4 % |
| **India** | **50** | **17,5 %** |
| *(sin país)* | 17 | 5,9 % |
| Reino Unido | 11 | 3,8 % |
| Brasil | 10 | 3,5 % |
| Bélgica | 8 | 2,8 % |
| Australia | 7 | 2,4 % |
| México | 6 | 2,1 % |

**La India con el 17,5 % es un segundo país inusualmente alto** para una marca de extorsión de
este tamaño. Valoramos **posible** *(40–60 %)* que proceda de su etapa hacktivista —las
fuentes describen alineamiento con un movimiento con presencia significativa en esa región— y
**posible** *(40–60 %)* que proceda simplemente del perfil de sus afiliados. **No se puede
decidir**, y es `G-5`.

Lo que sí se puede afirmar: **esta marca nunca tuvo foco regional latinoamericano**, y la
proporción chilena del 0,35 % es la menor de los cuatro actores del lote.

---

# NIVEL TÁCTICO

## T-1. Lo que se sabe de su modo de operar

<!-- cti:note type="warn" -->

> **El catálogo declara sus listas de herramientas y de técnicas literalmente VACÍAS**, y
> ninguna otra fuente consultada publica artefactos de esta marca. Lo que sigue es modelo de
> negocio, no modo de operar técnico. Es `G-4`.

| Elemento | Lo declarado por las fuentes | Grado |
|---|---|---|
| Origen | Colectivo hacktivista alineado con un movimiento conocido | `D4` |
| Giro a extorsión | **Octubre de 2023** | `D4` |
| Plataforma de afiliados | **Junio de 2024**, reparto del **88 %** para el afiliado | `D4` |
| Cuota de entrada | Baja, del orden de unos cientos de dólares | `C3` |
| Sectores perseguidos | **Sanidad, servicios financieros y administración pública**, declarado | `D4` |
| Herramientas | **lista vacía en el catálogo** | `D4` |
| Técnicas | **lista vacía en el catálogo** | `D4` |
| Infraestructura | **Dos** espejos. Uno responde con el aviso de incautación; el de la segunda versión de la marca, no | **`A1` propia** |
| Cese | **18-09-2026**, con control de recolección viva | **`A1` propia** |

**Un reparto del 88 % es alto incluso para este mercado**, donde lo habitual ronda el 70–80 %.
Valoramos **probable** *(55–80 %)* que la marca compitiera por afiliados con margen y no con
capacidad técnica, lo que es coherente con que no haya ni una herramienta documentada en
treinta meses.

## T-2. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Base |
|---|---|---|---|
| Impact | T1657 | Financial Theft | Modelo de extorsión con sitio de filtración y plataforma de afiliados. **Asignación nuestra** sobre fuentes `D4`, verificada vigente en v20.1 |
| Resource Development | T1583.001 | Acquire Infrastructure: Domains | Dos servicios ocultos propios medidos, uno hoy en manos de un tercero (§X-2). **Asignación nuestra** sobre medición `A1`, verificada vigente |

<!-- cti:note type="warn" -->

> **Dos filas, y es el segundo informe consecutivo con la tabla más corta de la cartera.** Eso
> ya no es una casualidad del expediente: es un **patrón de clase**.
>
> `CTI-2026-072` llegó a dos filas porque aquella marca **no suministra su propio cifrador**.
> Esta llega a dos porque el catálogo declara sus listas vacías y nadie ha publicado un
> artefacto suyo en treinta meses, con **286 reclamaciones** y un reparto del 88 %.
>
> **La conclusión conjunta de los dos informes:** hay una clase de marca de extorsión —la que
> intermedia entre afiliados en vez de desarrollar— **sobre la que no se puede escribir un
> nivel técnico**, porque no hay nada propio que describir. Para esa clase, el trabajo útil es
> el estratégico y el operacional, y conviene decirlo en vez de rellenar la tabla con técnicas
> genéricas de extorsión que no se han observado.
>
> Las dos filas están **verificadas vigentes** contra v20.1 y en su táctica canónica.

---

# NIVEL TÉCNICO

## X-1. El falso positivo de clase del tercer instrumento

<!-- cti:detalle -->

El tercer instrumento de fechado de esta cartera, publicado en `CTI-2026-070` hace dos días,
mide **la fracción de un racimo cuyos dominios ya había publicado antes la misma marca**. Su
calibración fue casi binaria: 209 de 217 racimos del censo en cero exacto, p95 cero, máximo
31 %. Hoy ha dado su primer positivo en `CTI-2026-072`, con el 38 %.

**El instrumento compara cadenas en el campo de dominio. Si el campo no contiene un dominio,
la comparación es falsa.**

### X-1.1 La medición, sobre las 17.958 entradas del censo

<!-- cti:table highlight="193" -->

| Clase del valor en el campo de dominio | Entradas | % del censo |
|---|---|---|
| Dominio válido | 15.468 | 86,13 % |
| Vacío | 2.297 | 12,79 % |
| **Enmascarado con asteriscos** | **103** | **0,57 %** |
| **Sin punto, luego no es un dominio** | **62** | **0,35 %** |
| **Signo de puntuación suelto** | **19** | **0,11 %** |
| **Marcador literal** —«none», «not provided», «tbd»— | **6** | **0,03 %** |
| **Reservado por la RFC 2606** —`example.com`— | **3** | **0,02 %** |
| **TOTAL no válido y no vacío** | **193** | **1,07 %** |

Y el alcance por marca y el riesgo concreto:

| Medida | Valor |
|---|---|
| Marcas con al menos una entrada no válida | **26 de 228** |
| **Pares de valor no válido repetido DENTRO de una misma marca** | **12** |
| El peor caso | **`genesis`: un punto suelto en 16 días distintos** |
| El segundo | **Una marca de pagos: 8 patrones enmascarados distintos, repetidos en 2 a 4 días cada uno** |
| **Esta marca** | **`example.com` en 2 días distintos, 3 entradas** |

**Los 103 enmascarados merecen mención aparte porque no son un defecto del agregador sino
conducta del actor**: son nombres de víctima publicados a medias —`****medical.com`,
`***m*sic.fi`— mientras el actor negocia. Es la escalera de destape que esta cartera ya tenía
anotada. **Varias víctimas distintas colapsan en la misma cadena**, y para el instrumento
parecen la misma organización publicada dos veces.

### X-1.2 El filtro, y por qué no hay que reeditar nada

<!-- cti:detalle -->

**El filtro.** Antes de contar republicaciones, descartar toda entrada cuyo campo de dominio
esté vacío, sea un signo de puntuación suelto, sea un marcador literal, sea un nombre
reservado por la RFC 2606, **contenga un asterisco** o no contenga ningún punto.

**Y el alcance de la corrección, medido antes de contarla:**

<!-- cti:table highlight="CERO" -->

| Pregunta | Respuesta medida |
|---|---|
| ¿Cambia alguna cifra agregada? | **Sí.** En este expediente, de 9 entradas de exceso a **7**; de 273 dominios distintos a **268** |
| ¿Cambia el veredicto de algún racimo de ocho o más entradas del censo? | **CERO de todos ellos** |
| ¿Cambia el 38 % de `CTI-2026-072`? | **No. Idéntico con filtro y sin él** |
| ¿Hay que reeditar informes publicados? | **No**, y es por lo medido, no por conveniencia |

<!-- cti:note type="info" -->

> **Esto es el mismo procedimiento que `CTI-2026-069` aplicó al primer instrumento, y la
> tercera vez que esta cartera encuentra un defecto en su propio instrumental a los pocos días
> de publicarlo.**
>
> Conviene extraer la regla general, porque las tres veces el hallazgo salió del mismo sitio:
> **revisar el CAMPO del que depende el instrumento, en todo el censo, antes de apoyarse en él
> una tercera vez.** El primer instrumento falló por la hora; el segundo por la fecha de
> ataque; el tercero por el dominio. **Son los tres campos sobre los que mide.**
>
> Y la segunda mitad de la regla es igual de importante: **medir el alcance del defecto antes
> de anunciarlo.** Si el número de veredictos volteados hubiese sido distinto de cero, este
> informe tendría que haber reeditado `CTI-2026-072` el mismo día de su publicación. Es cero,
> y se dice con el número delante.

## X-2. La telemetría de los dos espejos

<!-- cti:table highlight="This site has been seized" -->

| Rótulo medido del sitio | Estado que declara el catálogo | Lectura |
|---|---|---|
| **«This site has been seized»** | **disponible** | **Responde, y lo que sirve es el aviso de incautación.** El actor no controla este sitio |
| Nombre de la segunda versión de la marca | **no disponible** | El sitio de respaldo tampoco opera |

<!-- cti:note type="warn" -->

> **La regla, que es el reverso de la que ya teníamos.**
>
> Esta cartera tenía escrito: **la ausencia en el feed no es retirada** (`KJ-3` la usa y la
> satisface con un control).
>
> Este expediente añade la simétrica: **la presencia en el feed no es operación.** El campo de
> disponibilidad mide *que algo contesta en esa dirección*, no *que el actor publique*. **Un
> control automático de disponibilidad habría marcado esta marca como viva el 02-12-2026.**
>
> **La contramedida es leer el título junto con el estado**, que el catálogo ya proporciona y
> nuestra vigilancia diaria no estaba usando. Es `I-2`, y vale para cualquier actor: un título
> que diga incautación, suspensión o error no es un sitio de filtración operativo.

## X-3. Los cuatro instrumentos sobre este expediente

| Racimo | n | Tasa /s | % por omisión | % >90 d | % republicado | Veredicto |
|---|---|---|---|---|---|---|
| 2024-12-21 | 19 | 0,001 | 100 % | 0 % | 0 % | publicación normal |
| 2025-04-01 | 14 | por debajo | 100 % | 0 % | 0 % | publicación normal |
| 2025-09-22 | 11 | 0,024 | 100 % | 0 % | 0 % | publicación normal |
| **2025-10-23** | **8** | 0,081 | 100 % | 0 % | **75 %** | **republicación medida** |

**Y el racimo del 75 % merece matiz, porque es un aviso sobre el propio instrumento.** Seis de
sus ocho entradas son republicaciones, con separaciones de 64 a 346 días, y **tres de ellas
proceden del mismo día de 2024** —el 21 de diciembre—. Es republicación real.

**Pero 75 % de ocho son seis entradas, y 38 % de sesenta son veintitrés.** La fracción sola
sobrepondera los racimos pequeños. **Queda la regla: informar siempre la fracción y el número
absoluto juntos**, que es `I-4`.

El cuarto discriminante, para el registro: hay hueco entre actor y sitio —giro a extorsión en
octubre de 2023, sitio en marzo de 2024— **y no hay volcado**: el primer mes del sitio tiene
cinco entradas. **El hueco es condición necesaria y no suficiente** (`KJ-7`).

Y un caso límite útil que apareció al mirar los duplicados: un dominio republicado con **dos
días** de separación. Es el escenario de republicación inmediata que la comprobación de
dirección del tercer instrumento está pensada para distinguir del relleno de catálogo, y aquí
está el ejemplo real.

## X-4. Qué buscar

<!-- cti:detalle -->

1. **¿Ha cambiado el título del espejo que responde?** Si deja de decir que ha sido incautado
   y vuelve a mostrar víctimas, `KJ-1` y `KJ-3` caen juntos.
2. **¿Aparece una marca nueva con solape alto contra estas 268 víctimas?** Procedimiento de
   `CTI-2026-055`. Es la señal de rebautizo.
3. **¿Reaparece alguno de los dos espejos conocidos con rótulo nuevo?** Es la señal
   **positiva** de `CTI-2026-072` §X-2, y es más fuerte que el solape de catálogo.
4. **¿Hay notificación a afectados derivada del volumen incautado?** §E-4 punto 3. Para una
   organización chilena nombrada, es la vía por la que podría llegar información real.
5. **Y en nuestro propio instrumental: ¿se aplicó el filtro de §X-1.2 antes de la siguiente
   medición de republicación?** Es `I-1`.

---

## 14. Brechas y necesidades de información

### 14.1 Brechas (G-*)

| Id | Brecha | Efecto |
|---|---|---|
| **G-1** | **La operación policial no se ha verificado en fuente primaria.** Fecha, países, volumen y detención proceden de cobertura `C3`; ninguna declaración oficial se leyó en original | Afecta a `KJ-4`. **Nótese que `KJ-1` NO depende de esto**: la telemetría es nuestra y se sostiene sola |
| **G-2** | **La víctima chilena no está verificada** con la organización ni por fuente independiente | `KJ-8` |
| **G-3** | **No se sabe si la marca vuelve con otro nombre.** Es la pregunta que caduca | §E-4 punto 1 |
| **G-4** | **Cero información técnica.** El catálogo declara herramientas y técnicas **vacías** y ninguna fuente publica artefactos, con 286 reclamaciones en treinta meses | `KJ-10`, §T-2. Es un rasgo de la clase de actor, no sólo de este |
| **G-5** | **No se explica la concentración india del 17,5 %** | `KJ-9`. Dos hipótesis equiprobables y nada con que decidir |
| **G-6** | **La causalidad del declive de 2026 es indecidible.** Pudo preceder a la investigación o ser ya su consecuencia | §E-2. Invierte la lectura sin cambiar las cifras |
| **G-7** | **No se ha comprobado si las 103 entradas enmascaradas del censo se destapan después**, ni si alguna es chilena | §X-1.1. La escalera de destape podría ocultar víctimas regionales |
| **G-8** | **No se sabe cuántos afiliados tenía ni dónde fueron.** Con un reparto del 88 % el número importa | §E-4 punto 4 |

### 14.2 Necesidades de información (I-*)

| Id | Necesidad | Por qué |
|---|---|---|
| **I-1** | **Incorporar el filtro de validez de dominio de §X-1.2 al tercer instrumento antes de su próximo uso** | `KJ-5`. El defecto está medido y la corrección es de una línea |
| **I-2** | **Leer el TÍTULO del espejo junto con su estado de disponibilidad en la vigilancia diaria** | `KJ-2`, §X-2. Hoy la vigilancia usa el estado y no el título, y este expediente demuestra que el estado solo engaña |
| **I-3** | **Formalizar el control de recolección viva**: antes de declarar que un actor cesó, comprobar que el recolector siguió ingiriendo **otra marca con volumen** en la misma ventana | `KJ-3`, §O-3. Y la nota del caso límite: una marca con una sola entrada no sirve de control |
| **I-4** | **Informar siempre la fracción y el número absoluto de republicaciones juntos** | §X-3. El 75 % de este expediente son seis entradas y el 38 % del anterior, veintitrés |
| **I-5** | **Vigilar si el diseño de publicación en cadena de bloques se extiende a otras marcas** | §E-3. Decide si la retirada de infraestructura sigue siendo una palanca general |
| **I-6** | **Comprobar si las 103 entradas enmascaradas del censo se destapan, y si alguna es chilena** | `G-7`. Puede haber víctimas regionales ocultas en el censo que ninguna consulta por país encuentra |
| **I-7** | **Revisar el campo del que depende cada instrumento, sobre el censo completo, antes de apoyarse en él una tercera vez** | §X-1.2. Es la regla general que sale de los tres defectos encontrados: hora, fecha de ataque y dominio |
| **I-8** | **Comprobar en febrero de 2027 si hay rebautizo**, con los dos procedimientos: solape de catálogo y reaparición de espejo con rótulo nuevo | `G-3` |

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:note type="warn" -->

> **Este anexo contiene dos espejos y nada más.** Ni una dirección IP, ni un hash, ni una
> herramienta, ni una extensión de fichero: **el catálogo declara las dos listas vacías** y
> ninguna fuente consultada publica artefactos (`G-4`).
>
> **Y uno de los dos espejos no es infraestructura del actor:** responde con el aviso de
> incautación, de modo que lo que está detrás es de un tercero. Se publica con ese estado
> medido y con prohibición de tratarlo como sitio de filtración activo.

### A.1 Puntos de publicación

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| `ks5424y3wpr5zlug5c7i6svvxweinhbdcqcfnptkfcutrncfazzgz5id[.]onion` | `domain` | 2024-03-21 | 2026-12-02 | **Vigilancia autorizada; NO tratar como sitio de filtración activo.** Responde, y el título que devuelve es **«This site has been seized»**: lo que hay detrás no es del actor (`KJ-1`). Bloqueo sin efecto práctico, servicio oculto | Telemetría del catálogo público, medición propia del 02-12-2026 |
| `kill432ltnkqvaqntbalnsgojqqs2wz4lhnamrqjg66tq6fuvcztilyd[.]onion` | `domain` | 2024-03-21 | 2026-12-02 | **Vigilancia autorizada.** Sitio de respaldo rotulado con la segunda versión de la marca. **No responde** | Ídem |

### A.2 Marcadores de vigilancia, no indicadores de compromiso

<!-- cti:ioc -->

| Indicador | Tipo | Primera obs. | Última obs. | Acción permitida | Base |
|---|---|---|---|---|---|
| Título de página **«This site has been seized»** en un espejo marcado como disponible | `pattern` | 2026-12-02 | 2026-12-02 | **Comprobación de vigilancia, para CUALQUIER actor.** Un título de incautación, suspensión o error sobre un espejo disponible significa que el sitio no opera (`KJ-2`, `I-2`) | Medición propia |
| Reaparición de cualquiera de los dos servicios ocultos **con rótulo nuevo** | `pattern` | — | — | **Vigilancia.** Señal **positiva** de rebautizo, más fuerte que el solape de catálogo (`CTI-2026-072` §X-2) | Procedimiento de esta cartera |
| Marca nueva con solape alto contra las **268** víctimas de este expediente | `pattern` | — | — | **Vigilancia.** Procedimiento de `CTI-2026-055` | Ídem |

### A.3 Lo que NO se publica

- **Nada técnico, porque no existe.** `G-4`. El catálogo declara las dos listas vacías.
- **Los 268 dominios de víctima.** Son víctimas, no infraestructura.
- **Las tres entradas con el dominio reservado `example.com`** no se publican como dominio de
  nada: son el defecto de §X-1, y están ahí descritas.
- **Y no se publica el nombre de ninguna de las 103 víctimas enmascaradas del censo**, ni
  desenmascarado ni a medias.

## Anexo B — El expediente en bruto

| Magnitud | Valor |
|---|---|
| Entradas | **286** |
| Fichero anual | 151 (**R7 cuesta 135, el 47 %**) |
| Dominios válidos / distintos | **275 / 268** |
| Sin dominio | 4 |
| Sin país | **17 (5,9 %)** |
| Repetidos con filtro | 7 (exceso 7) |
| Ventana | 2024-03-21 → **2026-09-18** |
| Alta de la marca | 2024-03-21, **igual a la primera entrada** |
| Giro a extorsión según el catálogo | **octubre de 2023** |
| Plataforma de afiliados | **junio de 2024**, reparto 88 % |
| Mayores meses | oct-2024 (33), nov-2024 (33), sep-2025 (32) |
| Latinoamérica / Chile | **25 (8,7 %) / 1** |
| India | **50 (17,5 %)** |
| Espejos | **2, y el único que responde dice que ha sido incautado** |

## Anexo C — Latinoamérica

| País | Entradas |
|---|---|
| Brasil | 10 |
| México | 6 |
| Colombia | 5 |
| Perú | 2 |
| Argentina | 1 |
| **Chile** | **1** |
| **Total** | **25 de 286 (8,7 %)** |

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
(confirmada) a **6** (no evaluable). `C3` para cobertura; `D4` para el catálogo agregado y
para páginas de proveedor sin fuente primaria.

## Anexo E — Reproducibilidad

| Qué | Cómo |
|---|---|
| Histórico del actor | Punto final de histórico por grupo. **El anual oculta el 47 %** |
| **Telemetría de los espejos, con título** | Campo de ubicaciones del catálogo de grupos. **Hay que leer el título junto con el estado** |
| **Control de recolección viva** | Contar entradas de otras marcas con volumen en la ventana posterior al silencio |
| **El filtro de validez de dominio** | §X-1.2 |
| **El alcance del defecto** | Recorrer los racimos de n≥8 del censo con y sin filtro y contar veredictos volteados. Salió **cero** |
| Verificación ATT&CK | Utillaje propio contra v20.1, por revocación y táctica canónica |

## Anexo F — Los cuatro instrumentos y sus tres defectos encontrados

| # | Instrumento | Campo del que depende | **Defecto encontrado** | Dónde |
|---|---|---|---|---|
| 1 | Tasa de escritura | **La hora** | **Falso negativo de clase:** ingesta lenta y paginada | `CTI-2026-069` |
| 2 | Fechas de ataque | **La fecha de ataque** | **Ciego** cuando está al valor por omisión | `CTI-2026-069`, y aquí los cuatro racimos al 100 % |
| 3 | Duplicados anteriores | **El dominio** | **Falso positivo de clase:** 193 entradas del censo no llevan un dominio en ese campo | **`CTI-2026-073`** |
| 4 | Hueco entre actor y sitio | Una fecha ajena al censo | **Condición necesaria y no suficiente:** aquí hay hueco y no hay volcado | **`CTI-2026-073`** `KJ-7` |

**Los tres defectos salieron del mismo sitio: el campo sobre el que mide cada instrumento.**
De ahí `I-7`.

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
| **1.0** | **2026-12-02** | Primera emisión. Diez juicios. **Primera incautación de la cartera corroborada con telemetría propia**: el catálogo marca el espejo como disponible y su título es «This site has been seized». **Regla simétrica: la presencia en el feed no es operación.** Control de recolección viva que convierte el silencio en dato, con su caso límite. Declive medido que **precede** a la operación policial, con la lectura alternativa declarada. **Falso positivo de clase del tercer instrumento**, con su alcance medido: 193 de 17.958 entradas, 26 de 228 marcas, 12 pares, y **cero veredictos de racimo volteados**. Caso negativo del cuarto discriminante. Segunda tabla ATT&CK de dos filas consecutiva, y la conclusión de clase que se sigue |

## Anexo H — Relación con el resto de la cartera

| Informe | Relación |
|---|---|
| **`CTI-2026-071`** | **Es su contrario y las dos mitades de un argumento** (§E-3): aquel actor diseñó su publicación para que no se pueda incautar; a éste se la incautaron |
| **`CTI-2026-070`** | **Se corrige su tercer instrumento**, con el alcance medido y la constancia de que ninguna conclusión publicada se mueve |
| **`CTI-2026-072`** | Su 38 % sale **idéntico** con el filtro nuevo, que es el control de `KJ-6`. Y su hallazgo de telemetría —espejo con rótulo nuevo— se adopta aquí como procedimiento de vigilancia de rebautizo |
| **`CTI-2026-069`** | Mismo procedimiento: buscar el defecto del instrumento propio recién publicado. Tercera vez que funciona |
| `CTI-2026-055` | Procedimiento de solape para detectar el rebautizo, que es `G-3` |
| `CTI-2026-065` | Censo de exposición, no aplicado aquí por no haber producto que identificar |

---

*Fin de `CTI-2026-073` v1.0. `TLP:CLEAR` · `PAP:WHITE`. Diez juicios. El catálogo marca su
sitio de filtración como disponible y el título de la página dice que ha sido incautado: la
presencia en el feed no es operación, igual que la ausencia no es retirada. El silencio se
comprobó con un control en vez de suponerse, el declive precede a la operación policial, y el
instrumento publicado anteanoche resultó tener un falso positivo de clase que este expediente
dispara — medido, acotado en cero veredictos volteados, y corregido sin reeditar nada.*
