---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-065"
version: "1.0"
tipo: "Perfil de actor de nexo estatal con efecto en tecnología de operación"
foco_regional: "Chile · Latinoamérica"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
actor: "CyberAv3ngers · Storm-0784 · Hydro Kitten · UNC5691 · TGR-STA-1128"
fecha: "2026-12-01"
caduca: "2027-02-01"
autor: "Célula CTI"
distribucion: "Elaborado con fuentes abiertas TLP:CLEAR más DOS MEDICIONES PROPIAS fechadas el 2026-12-01: el censo de exposición de tecnología de operación en Chile y cinco países de la región, y el control de cordura que lo valida. La colección se disparó al revisar un mapa de priorización de un proveedor comercial de inteligencia; ese mapa NO se cita como fuente y ninguna afirmación de este informe se apoya en él —es disparador de colección, no evidencia—, conforme a la regla de higiene de fuentes restringidas de CTI-2026-031 §B.1. El nombre propietario con el que ese proveedor rotula al actor NO se reproduce: todos los alias de §O-1 son públicos y atribuidos a quien los publicó. El alias `Bauxite` se omite del encabezado por no haberse verificado y se conserva en §O-1 marcado como tal. ADVERTENCIA DE SEGURIDAD OPERATIVA: los 363 dispositivos contados en §E-3 son equipos VÍCTIMA de organizaciones chilenas legítimas. No se identifica ninguno, no se publica ninguna dirección, y los artefactos de §A.2 llevan tipo artefacto precisamente para que NO entren en ninguna lista de bloqueo. Bloquearlos cortaría el servicio de la propia víctima. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-065
## CyberAv3ngers: Chile no tenía ni un dispositivo de la campaña de 2023, y tiene treinta y siete de la campaña de 2026
### El actor no elige país, elige puerto abierto — y entre 2023 y 2026 cambió de familia de autómata hacia exactamente la que Chile sí expone

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-065` |
| Versión | 1.0 — 2026-12-01 |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` *(con la excepción expresa de `A.2`)* |
| Tipo | Perfil de actor de nexo estatal con efecto en tecnología de operación |
| Foco regional | Chile · Latinoamérica |
| Niveles | Estratégico · Operacional · Táctico · Técnico |
| Ventana de observación | **2023-10 → 2026-12-01.** Octubre de 2023, primeras desfiguraciones de autómatas; diciembre de 2023, aviso oficial; febrero de 2024, sanciones; abril y julio de 2026, ampliación a tres fabricantes más; 30-11-2026, el análisis de los 65 anfitriones |
| Medición propia | **2026-12-01**, censo de exposición de tecnología de operación en seis países, con control de cordura |
| Caduca | 2027-02-01 |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** **Este actor no selecciona por país: selecciona por puerto abierto, y por eso la ausencia de víctima chilena no es ausencia de riesgo chileno.** Las dos fuentes oficiales y el análisis de proveedor coinciden en que el acceso se obtuvo mediante **credenciales por defecto o ausencia de credenciales** sobre autómatas **expuestos directamente a internet**, no mediante selección previa de objetivo. Valoramos **muy probable** *(80–95 %)* que la victimología publicada —Estados Unidos, Israel, Reino Unido, Irlanda— refleje **dónde hay dispositivos expuestos de las familias que el actor sabe manejar**, y no una preferencia geográfica del operador. **Confianza: alta.** *Base:* §O-2, §E-2. *Consecuencia:* la pregunta defensiva correcta no es «¿nos han atacado?» sino «¿cuántos de nuestros dispositivos cumplen su criterio de selección?», y esa sí tiene respuesta numérica (§E-3).

**KJ-2.** **Y la respuesta, medida hoy, es que el riesgo chileno se multiplicó por treinta y siete entre las dos campañas — no porque Chile cambiara, sino porque el actor cambió de familia.** Nuestro censo del 01-12-2026 encuentra en Chile **cero** dispositivos Unitronics expuestos, que es la familia de la campaña de 2023, y **27 autómatas Rockwell/Allen-Bradley por EtherNet/IP más 10 Siemens S7**, que son dos de las tres familias a las que el actor migró en 2026. Valoramos **casi con certeza** *(≥99 %)* que la campaña de 2023, con el criterio de selección que tuvo, **no podía alcanzar a ninguna organización chilena**, y **muy probable** *(80–95 %)* que la de 2026 sí pueda. **Confianza: alta** para el recuento, **moderada** para la inferencia de alcance. *Base:* medición propia §E-3 con su control §X-1. *Consecuencia:* un expediente chileno que hubiera cerrado este actor en 2024 por «sin víctimas en la región» habría acertado entonces y estaría equivocado ahora, **y nada en la victimología publicada avisa del cambio** — sólo avisa el cruce entre la familia de dispositivo y el censo propio.

**KJ-3.** **El aviso oficial que fundó este expediente retiró sus propios indicadores por obsoletos, y eso invierte el sentido de lo que vale de él.** La agencia estadounidense publicó `AA23-335A` el 01-12-2023, lo actualizó el 18-12-2024 y **eliminó de él los indicadores de compromiso**, declarando expresamente que estaban obsoletos y remitiendo a la versión histórica. Valoramos **casi con certeza** *(≥99 %)* que lo reutilizable de ese aviso sean **las mitigaciones y el criterio de selección**, no sus indicadores. **Confianza: alta.** *Base:* la propia página del aviso, §B-1. *Consecuencia:* es el reverso exacto del error que `CTI-2026-044` documentó —allí la ausencia en un canal de telemetría se confundió con retirada del adversario—; aquí **un emisor oficial retira indicadores que siguen circulando en recopilaciones de terceros**, y quien los ingiera hoy alimenta su detección con lo que el propio emisor descartó. El método está en el `Anexo D`.

**KJ-4.** **El actor tiene arma propia y en su campaña reciente eligió no usarla, lo que inutiliza la mitad del arsenal defensivo habitual.** Dispone de un implante modular documentado —`IOCONTROL`, con ficha `S9046` en el marco de referencia— desplegado entre octubre de 2023 y agosto de 2024 contra varios cientos de sistemas de gestión de combustible. Y sin embargo el análisis del 30-11-2026 describe dieciocho meses de campaña **sin vulnerabilidad explotada y sin malware con nombre**: software comercial de estación de ingeniería, pasarelas de supervisión y herramientas de licenciamiento. Valoramos **probable** *(55–80 %)* que una defensa basada en firma de binario y reputación de fichero no produzca **ninguna** detección contra la operación vigente. **Confianza: moderada**, por fuente única para el tramo de 2026 (`G-2`). *Base:* el análisis de proveedor del 30-11-2026 para el modo B y la ficha `S9046` del marco de referencia para el modo A, §O-6.1. *Consecuencia:* **renunciar a un implante propio durante dieciocho meses, teniéndolo, es optimizar contra el análisis forense**; la detección tiene que apoyarse en conducta de protocolo industrial y en cambio de lógica (§X-3), y las firmas de `S9046` quedan como red de seguridad histórica, no como detección primaria. §O-6 desarrolla los dos modos.

**KJ-5.** **La atribución del tramo de 2026 no está cerrada, y la damos por abierta deliberadamente.** Un perfil de proveedor advierte que el aviso de 2026 **no afirma** que el grupo de 2026 sea CyberAv3ngers; en el episodio de julio de 2026 la reivindicación es conjunta con otra persona y las agencias **sospechan** de Irán sin atribución formal. Valoramos **posible** *(40–60 %)* que bajo esta etiqueta convivan un operador estatal y una persona de reivindicación oportunista. **Confianza: baja.** *Base:* §O-1, §3.5. *Consecuencia:* se escribe «la actividad» y no «el grupo» siempre que la fuente no sostenga lo segundo, y ningún juicio de este informe depende de que sean el mismo operador.

**KJ-6.** **El recuento por puerto, que es como casi todo el mundo mide esto, exagera la exposición por un factor de mil novecientos.** Nuestra primera medición, hecha sólo por puerto, dio **618.083** dispositivos Unitronics en el mundo; con la huella correcta son **323**. Valoramos **casi con certeza** *(≥99 %)* que cualquier cifra de «autómatas expuestos» obtenida contando un puerto sin confirmar el protocolo esté inflada en uno a tres órdenes de magnitud. **Confianza: alta**, es medición propia con control. *Consecuencia:* se consigna como el **sexto** error de medición de telemetría de tercero de esta cartera, y el control que lo detecta cuesta tres consultas (§X-1).

**KJ-7.** **El conjunto de dispositivos que este actor sabe operar es dos órdenes de magnitud más ancho que «autómatas», y la exposición chilena a ese conjunto es de 7.156 equipos.** El implante modular de `KJ-4` trae módulos para encaminadores, interfaces de operador y cámaras de red de seis fabricantes, no sólo para autómatas. Nuestro censo del 01-12-2026 encuentra en Chile **5.928 cámaras Hikvision, 1.225 dispositivos D-Link y 3 Phoenix Contact** expuestos. Valoramos **casi con certeza** *(≥99 %)* el recuento y **posible** *(40–60 %)* que esas familias formen parte del conjunto objetivo real y no sólo del conjunto previsto por el desarrollador. **Confianza: alta** para la cifra, **baja** para su significado. *Base:* medición propia del 01-12-2026 con el control de §X-1, tabulada en §O-7.1, contra la lista de familias con módulo del `Anexo` del marco. *Consecuencia:* se publica con su propia refutación en §O-7.2, porque la cifra grande es la menos accionable del informe.

**KJ-8.** **Y la cifra que sí merece atención no es la grande: Chile está relativamente sobre-expuesto justamente en las dos familias de mayor consecuencia.** Chile concentra el **0,91 %** de los autómatas Rockwell expuestos del mundo y el **0,87 %** de los D-Link, frente al **0,28 %** de las cámaras y el **0,41 %** del agregado de sistemas de control. Valoramos **probable** *(55–80 %)* que esa diferencia sea real y no artefacto de cobertura del buscador. **Confianza: moderada.** *Base:* §O-7.3. *Consecuencia:* es un factor de tres sobre cuotas todas inferiores al 1 %, de modo que **no se sobreinterpreta**; pero apunta en dirección contraria a la tranquilizadora y no cambia las medidas, que siguen siendo las de §E-5.

> **Qué cambiaría estos juicios.** Tres falsadores concretos: **(1)** que aparezca una víctima chilena o latinoamericana confirmada por la propia organización, lo que convertiría `KJ-1` de inferencia en hecho y obligaría a reescribir `KJ-2` al alza; **(2)** que el fabricante o la agencia publiquen una vulnerabilidad explotada con identificador, lo que acotaría `KJ-4` todavía más y devolvería valor a la defensa por firma; **(3)** que nuestro censo repetido a tres meses muestre los 37 dispositivos de `KJ-2` reducidos a cero, lo que indicaría que la exposición chilena era transitoria y no estructural.

---

## 2. Resumen ejecutivo

Este expediente existe por una pregunta mal planteada. La pregunta habitual ante un actor
de nexo estatal sin víctimas en la región es si merece atención, y la respuesta por
victimología es que no: no hay ninguna organización chilena ni latinoamericana entre las
víctimas publicadas de este actor, en tres años de actividad y en cuatro países.

**La pregunta correcta es otra, y la cartera ya tiene el método para hacerla.** El
`Anexo D` de `CTI-2026-036` establece que cuando la respuesta a «¿nos atacan?» es un no
documentado, quedan tres preguntas con respuesta: si somos infraestructura, si somos el
camino hacia la víctima real, y si tendríamos el dato en caso de que la respuesta fuera
sí. Aquí la primera basta, porque **este actor no elige víctima: elige dispositivo**. El
acceso, en las dos campañas y según las dos agencias, se obtuvo sobre autómatas
programables **accesibles desde internet con la contraseña de fábrica o sin contraseña**.
Con un criterio de selección así, la victimología no describe preferencias del adversario:
describe el reparto mundial de dispositivos expuestos.

De modo que el riesgo chileno es medible sin esperar a una víctima chilena, y lo medimos.
El 01-12-2026 contamos la exposición de las familias de autómata que este actor ha
atacado, en Chile y en cinco países más de la región, y el resultado tiene una forma que
no esperábamos: **Chile no expone ni un solo dispositivo de la familia de la campaña de
2023, y expone treinta y siete de las familias de la campaña de 2026.** La campaña que
desfiguró autómatas de agua potable en Pensilvania e Irlanda no tenía, literalmente, nada
que tocar en Chile. La que reescribe lógica de seguridad desde 2026 sí lo tiene.

Ese desplazamiento es el producto de este informe, y no se ve desde ninguna fuente de
victimología. Sólo aparece al cruzar **qué familia de dispositivo ataca el actor en cada
momento** con **qué familias expone el país** — dos datos que viven en sitios distintos y
que nadie cruza porque pertenecen a disciplinas distintas.

El informe añade dos correcciones de método que valen fuera de este caso. La primera es
que **el aviso oficial fundacional retiró sus propios indicadores por obsoletos**, lo que
convierte a quien los ingiera hoy en consumidor de material que su emisor descartó. La
segunda es que **nuestra propia primera medición estaba inflada mil novecientas veces** por
contar puertos en vez de protocolos, y se publica el control de tres consultas que lo
detecta, porque es el error que cualquiera repetiría.

Y una advertencia que gobierna todo el Anexo A: los 363 dispositivos contados **son
víctimas**, no infraestructura del adversario. No se identifica ninguno y sus artefactos
llevan tipo `artefacto` para que no lleguen a ninguna lista de bloqueo. Bloquear uno de
ellos no estorba al actor: deja sin telemetría a la organización chilena que lo opera.

---

## 3. Alcance y limitaciones

### 3.1 Qué cubre

Perfil de la actividad que la persona pública **CyberAv3ngers** reivindica y que cinco
proveedores y dos agencias rotulan con seis nombres distintos (§O-1), desde las primeras
desfiguraciones de autómatas de octubre de 2023 hasta el análisis de infraestructura del
30-11-2026. Cubre el criterio de selección, el desplazamiento de familia de dispositivo
entre las dos campañas, el efecto declarado sobre procesos físicos, y **la exposición
chilena y regional a ese criterio, medida por nosotros**.

### 3.2 Qué no cubre

No cubre la operación de información del actor —la reivindicación en redes, la
desfiguración como mensaje— salvo donde afecta a la atribución (`KJ-5`). No cubre el
programa cibernético iraní en conjunto: **esta cartera no tiene ningún expediente de nexo
iraní**, y esa laguna se consigna como requisito en `G-5` en vez de resolverse de pasada
aquí. No cubre ingeniería inversa de artefacto, porque según la fuente principal **no hay
artefacto propio que invertir** (`KJ-4`).

### 3.3 Procedencia y método

Dos clases de material, y conviene no confundirlas:

- **Fuentes abiertas de terceros**, valoradas en el `Anexo B`. Dos avisos oficiales, un
  anuncio de sanciones, un análisis de proveedor con el centro de producto de un
  fabricante, y cobertura secundaria. Donde la fuente primaria no se leyó en original se
  dice en su fila.
- **Medición propia**, fechada el 01-12-2026 y reproducible con el procedimiento del
  `Anexo F`: censo de exposición por familia de autómata en seis países sobre un
  buscador de dispositivos, con **control de cordura previo** (§X-1).

> **El mapa que disparó la colección no es una fuente de este informe.** La revisión que
> originó el expediente se hizo sobre un mapa de priorización de un proveedor comercial.
> Ese mapa **no se cita, no se reproduce y no sostiene ninguna afirmación**: sirvió para
> saber qué buscar, y todo lo que se afirma aquí se apoya en material público atribuido.
> El nombre propietario con que ese proveedor rotula a este actor tampoco se reproduce.
> Es la misma decisión que `CTI-2026-031` tomó con un informe de licencia restringida, y
> por la misma razón: un informe `TLP:CLEAR` no puede apoyarse en lo que su lector no
> puede comprobar.

### 3.4 Limitaciones

1. **Un censo de exposición no es un censo de vulnerabilidad.** Que 27 autómatas Rockwell
   chilenos respondan desde internet no dice que tengan la contraseña de fábrica. Dice que
   cumplen **la primera** de las dos condiciones del criterio del actor. La segunda no es
   medible sin tocar el dispositivo, y no se toca. Es `G-1`.
2. **El buscador de dispositivos tiene su propia cobertura**, y no es completa ni
   uniforme por país. El recuento es un **suelo**, no un total, con la lógica del
   `Anexo D` de `CTI-2026-061`.
3. **La atribución del tramo de 2026 está abierta** (`KJ-5`), y con ella la continuidad
   entre las dos campañas. Si fueran dos operadores, `KJ-2` seguiría en pie como hecho de
   exposición pero perdería su lectura como «desplazamiento del mismo actor».
4. **El análisis del 30-11-2026 es fuente única** para `KJ-4`. Es `G-2`.
5. **No hay víctima regional que contrastar.** Todo lo regional de este informe es
   exposición medida, no incidente observado, y se escribe siempre así.

### 3.5 Lo que el requisito afirmaba, y lo que las fuentes sostienen

El expediente nació de una lista de actores de un mapa de priorización, con un rótulo
propietario y sin más contexto. Lo que ese punto de partida daba por supuesto, contrastado:

| # | Afirmación implícita en el punto de partida | Veredicto | Base |
|---|---|---|---|
| 1 | «Es un actor relevante que la cartera no cubre» | **Corroborado** | No hay expediente, y la actividad tiene dos avisos oficiales y sanciones. §O-1 |
| 2 | «El rótulo del mapa identifica a un grupo» | **Parcialmente corroborado** | Identifica una **actividad** sobre la que hay seis nombres y una atribución abierta en su tramo reciente. `KJ-5` |
| 3 | Implícito: «sin víctimas regionales, es de baja prioridad para Chile» | **NO corroborado, y es el juicio que este informe invierte** | El criterio de selección es por dispositivo expuesto, no por país; la exposición chilena a la campaña vigente es de 37 dispositivos. `KJ-1`, `KJ-2`, §E-3 |
| 4 | Implícito: «los indicadores del aviso oficial son utilizables» | **NO corroborado** | El emisor los retiró por obsoletos el 18-12-2024. `KJ-3` |
| 5 | Implícito: «hay malware que detectar» | **NO sostenida por la fuente principal** | Describe software comercial de ingeniería, sin vulnerabilidad ni malware nombrado. `KJ-4` |
| 6 | «Bauxite es uno de sus alias» | **No verificado** | Circula en cobertura secundaria; **no se confirmó** en publicación del proveedor al que se atribuye. Se conserva en §O-1 marcado como no verificado, y no se usa en ningún juicio |


---

# NIVEL ESTRATÉGICO

## E-1. Qué es esta actividad, y por qué un actor sin víctimas regionales merece expediente

Hay dos clases de actor de nexo estatal. La primera elige a quién atacar y luego busca
cómo entrar; su victimología es informativa, porque refleja intención, y si no estás en
ella probablemente no te buscan. La segunda clase invierte el orden: **busca una condición
técnica en internet y ataca lo que la cumple**. Su victimología no refleja intención sino
disponibilidad, y no estar en ella no significa nada salvo que, hasta la fecha, no
cumplías la condición.

Esta actividad es inequívocamente de la segunda clase, y las fuentes lo dicen sin
ambigüedad. La agencia estadounidense describe el acceso de 2023 como obtenido sobre
dispositivos que usaban **«contraseñas por defecto o ninguna contraseña»**. El análisis de
proveedor de 2026 atribuye el éxito a **debilidades básicas y no a selección sofisticada**,
y recomienda como medida principal **eliminar la exposición directa a internet** de los
activos de tecnología de operación. Un caso documentado —un autómata en Pensilvania—
estaba accesible desde internet con credenciales de fábrica y sin pasarela de seguridad
delante.

Esa es la razón del expediente. **Para un actor que selecciona así, la pregunta «¿tenemos
víctimas?» es la pregunta equivocada, y hay una correcta que sí se puede responder con un
número.** La cartera ya formalizó este razonamiento: el `Anexo D` de `CTI-2026-036` lo
escribió para un adversario que no tenía a la región por objetivo, y su primera pregunta
—«¿somos infraestructura?»— es exactamente la que aquí se responde que sí. El `Anexo D`
de `CTI-2026-034`, sobre plataformas que no son de nadie, aporta la segunda mitad: un
autómata expuesto no pertenece a la superficie que alguien vigila, porque está en la
frontera entre el área de operaciones y el área de sistemas, y es de ambas y de ninguna.

### E-1.1 Lo que hace el actor, en una frase por etapa

<!-- cti:stages title="De la desfiguración al proceso físico" dwell="next" -->

| Etapa | Qué hizo | Cuándo |
|---|---|---|
| Mensaje | Desfiguración de la pantalla del autómata con consigna política, sin tocar el proceso | Desde oct-2023 |
| Interrupción | Pérdida de servicio por parada del autómata; un caso con ~180 hogares dos días sin agua | Nov-dic 2023 |
| Manipulación | Reescritura de lógica de control **y de lógica de seguridad**, degradación de alarmas, pérdida de visión y de control | 2026 |
| Exfiltración | Extracción de ficheros de proyecto de ingeniería, documentada por primera vez | Jul-2026 |

La progresión importa más que cualquiera de sus escalones. **Un actor que desfigura una
pantalla está enviando un mensaje; uno que reescribe lógica de seguridad y degrada alarmas
está construyendo la capacidad de causar daño físico y de que nadie lo vea venir.** La
fuente de 2026 es explícita en una salvedad que este informe conserva: describe un
**riesgo** de seguridad física, no una prueba de que se haya causado daño.

## E-2. El criterio de selección, que es lo único que hay que entender de este actor

Si el acceso se obtiene por credencial de fábrica sobre dispositivo expuesto, entonces el
conjunto de víctimas posibles del actor es, con muy poca pérdida, **el conjunto de
dispositivos de las familias que sabe manejar que están expuestos a internet**. Y eso
tiene tres consecuencias que gobiernan todo lo demás.

**Primera: la geografía es un subproducto.** Los cuatro países con víctimas publicadas
—Estados Unidos, Israel, Reino Unido, Irlanda— no son una lista de enemigos declarados
seleccionada por un analista de objetivos; dos de ellos lo son y dos lo son mucho menos. Lo
que comparten es densidad de autómatas pequeños expuestos en servicios públicos
municipales de pequeño tamaño, que son precisamente los que no tienen equipo de seguridad.

**Segunda: la familia de dispositivo es el verdadero eje de riesgo**, y es una variable que
el actor cambia. En 2023 la familia era Unitronics. En 2026 la actividad aparece sobre
autómatas Rockwell/Allen-Bradley —con explotación de una vulnerabilidad de 2021— y se
amplía después a Schneider Electric y Siemens. **Cada cambio de familia reparte de nuevo el
riesgo por el mundo**, porque la cuota de mercado de cada fabricante no es uniforme por
región.

**Tercera, y es la que justifica el `KJ-2`: ese reparto se puede medir antes de que haya
una víctima.** No hace falta esperar al incidente para saber si el cambio de familia nos
alcanza. Basta contar.

## E-3. El censo chileno y regional, que es el hallazgo

Medimos el 01-12-2026 la exposición a internet de las familias de autómata implicadas, en
Chile y en cinco países más de la región, con huella de protocolo confirmada y no por
puerto (§X-1 explica por qué esa distinción vale un factor de mil novecientos).

<!-- cti:table highlight="Chile" -->

| Familia de dispositivo | Campaña | Chile | Brasil | México | Argentina | Perú | Colombia | Mundo |
|---|---|---|---|---|---|---|---|---|
| Unitronics *(PCOM)* | **2023** | **0** | 0 | 0 | 0 | 0 | 0 | 323 |
| Rockwell/Allen-Bradley *(EtherNet/IP)* | **2026** | **27** | — | — | — | — | — | 2.952 |
| Siemens S7 *(S7comm)* | **2026** | **10** | — | — | — | — | — | 5.852 |
| Modbus *(familia Schneider y otros)* | **2026** | **76** | — | — | — | — | — | 29.167 |
| **Total identificado como ICS** | — | **363** | — | — | — | — | — | **87.927** |

> **Nota de lectura.** Los recuentos por país de las tres familias de 2026 se midieron en
> Chile con huella confirmada; para los otros cinco países sólo se dispone del recuento por
> puerto, que §X-1 demuestra inservible, de modo que **se dejan en blanco en vez de
> rellenarse con una cifra mala**. Es la decisión que `CTI-2026-042` tomó con los
> indicadores que no pudo leer en original, y por la misma razón.

**Lo que dice este censo, y lo que no.**

Dice que **la campaña de 2023 no tenía nada que tocar en Chile.** Cero dispositivos
Unitronics expuestos, frente a 323 en el mundo. Un expediente chileno escrito en 2024 que
hubiera concluido «este actor no nos alcanza» habría sido **correcto**, y es importante
decirlo: no fue un error de análisis, fue un juicio bien fundado que dejó de ser verdad.

Dice también que **la campaña de 2026 sí tiene.** Treinta y siete dispositivos de las dos
familias que las fuentes documentan con mayor precisión —27 Rockwell por EtherNet/IP y 10
Siemens S7—, más 76 respondiendo Modbus, protocolo que cubre la familia Schneider junto con
muchos otros fabricantes y que por eso se cuenta aparte y no se suma al titular.

Y **no** dice que esos 37 dispositivos sean vulnerables. Cumplen la primera condición del
criterio del actor —estar expuestos— y la segunda —credencial de fábrica— no es medible sin
tocarlos, cosa que no se hace. Es la limitación `3.4.1` y la brecha `G-1`. El
`Anexo D` de `CTI-2026-061` aplica aquí: **el 37 es un suelo**, porque la cobertura del
buscador no es completa.

### E-3.1 Por qué 363 es un número pequeño que no tranquiliza

Chile tiene 363 dispositivos identificados como sistemas de control industrial expuestos,
sobre 87.927 en el mundo: el **0,41 %**. Es una cuota baja, coherente con el tamaño del
país, y la tentación es leerla como buena noticia.

No lo es, por una razón de aritmética del adversario. **A un actor que selecciona por
condición técnica no le importa tu cuota: le importa tu valor absoluto, porque cada
dispositivo es un objetivo independiente y el coste marginal de probar uno más es casi
cero.** Veintisiete autómatas Rockwell chilenos expuestos son veintisiete pruebas de
credencial de fábrica, y basta que una funcione. La cuota de mercado protege a quien
compite por atención; no protege a quien es atacado por barrido.

## E-4. Qué dice de los operadores lo que no hacen

Tres negativos documentados, y cada uno es más informativo que la mayoría de los positivos.

**No usan malware propio.** La fuente de 2026 describe software comercial de estación de
ingeniería, pasarelas de supervisión y herramientas de licenciamiento; **sin vulnerabilidad
explotada y sin malware con nombre** en sus hallazgos. Es `KJ-4`, y es la decisión de un
operador que entiende que en tecnología de operación **la herramienta legítima del
ingeniero es la mejor herramienta del atacante**, porque hace exactamente lo que hace falta
y no la detecta nadie.

**No ocultan la autoría.** Reivindican. Eso es raro en nexo estatal y sitúa a esta
actividad en la familia de operaciones donde el efecto psicológico forma parte del
objetivo. También es lo que hace posible la confusión de `KJ-5`: una persona pública que
reivindica es una marca, y **una marca la puede usar más de uno**.

**No han tocado la región.** En tres años. Con la lectura de `KJ-1`, eso no es contención
deliberada: es que hasta 2026 la región no cumplía su criterio en la familia que atacaba.

## E-5. Decisiones que este informe pide

<!-- cti:cards -->

| Decisión | Quién | Por qué ahora |
|---|---|---|
| **Inventariar autómatas propios expuestos a internet**, por fabricante y protocolo, no por puerto | Operaciones industriales con sistemas | Es la única medida que responde a `KJ-2` sobre el propio perímetro; el procedimiento está en el `Anexo F` y cuesta minutos |
| **Cambiar credenciales de fábrica** en todo autómata e interfaz de operador alcanzable | Operaciones industriales | Es la segunda condición del criterio del actor, y la única de las dos que depende enteramente del defensor |
| **No ingerir los indicadores de `AA23-335A`** desde recopilaciones de terceros | Ingeniería de detección | El emisor los retiró por obsoletos; `KJ-3` |
| **Sustituir detección por artefacto por detección por cambio de lógica** en el entorno de operación | Ingeniería de detección | `KJ-4`: no hay binario que firmar |
| **Abrir expediente de nexo iraní en la cartera** | Célula CTI | `G-5`: cero expedientes en 51 informes, y cuatro actores de esa región en la lista de colección |

---

# NIVEL OPERACIONAL

## O-1. Identificación y alias

<!-- cti:table highlight="no verificado" -->

| Nombre | Quién lo asigna | Relación |
|---|---|---|
| `CyberAv3ngers` | **La propia persona pública**, autoasignado | Es la marca reivindicadora, no una designación de analista. Todo lo demás son etiquetas puestas desde fuera sobre la actividad que esa marca reivindica |
| `Storm-0784` | Microsoft | Equivalente según cobertura secundaria. El prefijo `Storm-` de ese fabricante indica precisamente **clúster en desarrollo, sin atribución consolidada** |
| `Hydro Kitten` | CrowdStrike | Equivalente según cobertura secundaria. El sufijo `Kitten` de ese fabricante indica nexo iraní |
| `UNC5691` | Mandiant | Equivalente según cobertura secundaria. El prefijo `UNC` indica **clúster sin categorizar**, es decir, sin atribución a motivación ni a patrocinador |
| `TGR-STA-1128` | Unit 42 / Palo Alto Networks | Designación del tramo de 2026. El análisis del 30-11-2026 la usa y la declara «también conocida como CyberAv3ngers y Storm-0784» |
| `CL-STA-1128` | Atribuido a WatchGuard en cobertura secundaria | **Dudoso.** El prefijo `CL-STA` pertenece al esquema de Unit 42, no al de ese otro proveedor; lo más probable es un error de la cobertura al transcribir `TGR-STA-1128`. Se consigna para que no se propague |
| `Bauxite` | Atribuido a Dragos | **NO VERIFICADO.** Circula en cobertura secundaria; no se localizó publicación del proveedor al que se atribuye. No se usa en ningún juicio de este informe |
| `IRGC-CEC` · Shahid Kaveh | Gobiernos de EE. UU. y Francia | **No es un alias del clúster**: es la organización patrocinadora señalada, y una unidad dentro de ella. Confundir el patrocinador con el clúster es el error que `CTI-2026-032` tuvo que deshacer con un alias agregado |

> **Nota de tradecraft.** Este expediente de alias es **sucio**, y conviene decirlo en vez
> de presentarlo ordenado. De los seis nombres de analista, **tres** llevan en su propio
> prefijo la declaración de que la atribución no está cerrada —`Storm-`, `UNC`, `TGR-`—,
> uno es casi con seguridad un error de transcripción y otro no se pudo verificar. Es el
> contrario exacto del caso de `CTI-2026-025`, donde la tabla de alias era «inusualmente
> limpia». **Cuando cinco proveedores rotulan la misma conducta y tres admiten en el rótulo
> que no la han atribuido, la conducta está mejor establecida que el actor** — y por eso
> este informe habla de «la actividad» salvo donde la fuente sostenga otra cosa.

## O-2. El criterio de acceso, documentado por las dos agencias

La coincidencia entre el aviso de 2023 y el de 2026 es el fundamento de `KJ-1`, y conviene
verla literal:

- **2023.** El acceso a los autómatas se obtuvo sobre dispositivos que usaban
  **contraseña por defecto o ninguna**. La recomendación principal del aviso, en su
  versión vigente, es **aplicar las mitigaciones a cualquier autómata expuesto a internet,
  y no sólo a los de esa marca**, porque en 2024 los actores atacaron múltiples familias
  expuestas.
- **2026.** El análisis atribuye el éxito a **debilidades básicas y no a selección
  sofisticada**, y su recomendación principal es **eliminar la exposición directa a
  internet** de los activos de tecnología de operación.

**Tres años, dos agencias, dos campañas, mismo diagnóstico.** La estabilidad de ese
diagnóstico a través del cambio de familia de dispositivo es lo que permite tratar el
criterio de selección como un rasgo del actor y no como una circunstancia.

### O-2.1 La vulnerabilidad de 2021, y por qué no cambia el cuadro

En el tramo de 2026 aparece la explotación de una vulnerabilidad de autómatas Rockwell
publicada en 2021. Es tentador leerla como una subida de nivel técnico, y no lo es:
**explotar una vulnerabilidad de cinco años en un dispositivo expuesto a internet pertenece
a la misma economía que probar la contraseña de fábrica.** Ninguna de las dos exige
desarrollo, ninguna exige conocimiento del objetivo, y las dos escalan por barrido. El
cuadro de `KJ-1` se mantiene.

## O-3. El desplazamiento de familia, campaña a campaña

<!-- cti:timeline -->

| Fecha | Hecho | Alcance |
|---|---|---|
| `2023-10` | Primeras desfiguraciones de autómatas reivindicadas por la persona pública | Israel |
| `2023-11-25` | Caso de Pensilvania: autómata de agua accesible desde internet con credencial de fábrica y sin pasarela | EE. UU. |
| `2023-12` | Caso del condado de Mayo: ~180 hogares, dos días sin agua | Irlanda |
| `2023-12-01` | Publicación del aviso oficial `AA23-335A` sobre autómatas Unitronics | Multinacional |
| `2024-02-02` | Sanciones a seis responsables de la unidad cibernética del cuerpo de guardia revolucionaria | EE. UU. |
| `2024-12-18` | **Actualización del aviso: se RETIRAN sus indicadores por obsoletos** | — |
| `2026` | Aviso `AA26-097A`: reescritura de lógica de control y de seguridad, alarmas degradadas, pérdida de visión y control | EE. UU. · R. Unido |
| `2026-07` | Ampliación documentada a Schneider Electric y Siemens; **primera exfiltración de ficheros de proyecto** | — |
| `2026-07` | Episodio de Minnesota: reivindicación conjunta; agencias sospechan de Irán **sin atribución formal** | EE. UU. |
| `2026-11-30` | Análisis de 18 meses con el centro de producto del fabricante: **>65 anfitriones, 11 puertos, 6 proveedores europeos de alojamiento** | Multinacional |
| `2026-12-01` | **Medición propia:** censo de exposición chilena y regional | Chile · región |

El eje de esta cronología no es la escalada de efecto, aunque también la haya. Es el
**cambio de familia de dispositivo**, porque es lo único que redistribuye el riesgo
geográficamente. Y ocurre entre 2023 y 2026 sin que ninguna fuente lo presente como el
dato principal, porque desde el punto de vista de un defensor estadounidense no lo es: allí
hay dispositivos expuestos de todas las familias. **Desde Chile sí lo es, y es la diferencia
entre cero y treinta y siete.**

## O-4. La infraestructura del tramo de 2026

El análisis del 30-11-2026 mapea **más de 65 anfitriones controlados por el atacante**,
sobre **once puertos distintos**, repartidos en **seis proveedores europeos de
alojamiento**. Tres lecturas:

**La dispersión entre seis proveedores** es la misma conducta que `CTI-2026-045` midió en
una familia de red de bots cuando pasó de concentrarse en dos proveedores a repartirse por
países: encarece la retirada coordinada, porque obliga a tramitar con seis interlocutores.

**Los once puertos** son coherentes con operar herramienta comercial de ingeniería y no
implante propio: cada herramienta trae su puerto, y no hay un protocolo único que firmar.

**El alojamiento europeo** para una operación atribuida a nexo iraní contra objetivos
estadounidenses y británicos no dice nada de la nacionalidad del operador. Dice que compró
donde se compra barato y con poca fricción, que es lo que `CTI-2026-044` documentó en
treinta y tres familias.

> **Los anfitriones no se transcriben.** La fuente los cuenta pero no los enumera
> íntegramente en material accesible, y transcribir una lista parcial leída de cobertura
> secundaria es exactamente lo que `CTI-2026-032` prohibió tras un anexo ilegible: un
> carácter mal leído produce un indicador que no detecta nada. Es `G-3`.

## O-5. Hipótesis alternativas y pre-mortem

<!-- cti:accordion critical="H2" regional="H3" -->

| Hipótesis | En qué consistiría | Valoración |
|---|---|---|
| **H1 — Una marca, dos operadores** | Que el tramo de 2023 y el de 2026 sean operaciones distintas que comparten persona reivindicadora. Lo apoya que el aviso de 2026 no afirme que sea el mismo grupo, y que en julio de 2026 la reivindicación sea conjunta con un tercero | `Posible · 40–60 %` |
| **H2 — El cambio de familia no es del actor, es del observador** | Que el actor siempre atacara varias familias y que 2023 pareciera «la campaña Unitronics» sólo porque fue lo que se investigó primero. **Es la hipótesis que más dañaría a `KJ-2`**, porque convertiría el desplazamiento en un artefacto de cobertura. En contra: el aviso de 2023 es específico de una familia y el de 2024 amplía explícitamente a otras, lo que sugiere ampliación real y no corrección de sesgo | `Poco probable · 20–45 %` |
| **H3 — La exposición chilena es transitoria** | Que los 37 dispositivos sean equipos de prueba, maquetas de integrador o direcciones reasignadas, y no sistemas en producción. No se puede descartar sin tocarlos. **Falsador barato:** repetir el censo a tres meses y ver si persisten | `Posible · 40–60 %` |
| **H4 — Hay víctima regional no publicada** | Que exista compromiso en la región sin reivindicación ni notificación. Este actor **reivindica**, lo que lo hace menos probable que en un actor silencioso, pero la reivindicación selectiva existe | `Poco probable · 20–45 %` |

---

# NIVEL TÁCTICO

## T-1. La cadena, y dónde se interrumpe de verdad

La cadena de esta actividad es inusualmente corta, y su brevedad es el dato táctico
principal: **no hay fase de reconocimiento dirigido, no hay fase de entrega, no hay fase de
instalación.** Eso elimina las tres etapas donde la detección tradicional es más fuerte.

<!-- cti:stages title="Cadena observada, con el punto de intervención real" dwell="next" -->

| Paso | Qué ocurre | ¿Se puede detectar? | ¿Se puede impedir? |
|---|---|---|---|
| 1. Descubrimiento | Barrido de internet en busca del protocolo industrial | **No, por el defensor** — ocurre fuera, y el barrido es indistinguible del de los buscadores legítimos | **Sí: no estar expuesto.** Es la única medida que actúa aquí |
| 2. Acceso | Credencial de fábrica, ausencia de credencial, o vulnerabilidad pública antigua | Débilmente: muchos autómatas no registran autenticación | **Sí: cambiar la credencial.** Depende sólo del defensor |
| 3. Acción sobre el objetivo | Cambio de lógica, degradación de alarma, parada, desfiguración, extracción de proyecto | **Sí, y es donde hay que mirar** — el cambio de lógica es un evento raro y registrable | Parcialmente: control de cambios en ingeniería |
| 4. Reivindicación | Publicación del efecto | No aplica | No |

**La asimetría es brutal y es buena noticia.** De los cuatro pasos, los dos primeros se
impiden por completo con dos medidas que no cuestan licencia ni producto —no exponer y
cambiar la contraseña— y el tercero es detectable con telemetría que muchas plantas ya
generan y nadie lee. **Este es uno de los pocos adversarios de nexo estatal cuyo acceso
inicial se cierra enteramente con higiene.**

## T-2. Mapa MITRE ATT&CK

Se usa la matriz **ICS**, que es la que corresponde al efecto observado. Las técnicas de la
matriz Enterprise no describen bien lo que ocurre dentro de un autómata.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Base en este expediente |
|---|---|---|---|
| Acceso inicial | T0822 | External Remote Services | Autómata alcanzable desde internet, §O-2 |
| Acceso inicial | T0883 | Internet Accessible Device | Es el criterio de selección completo, `KJ-1` |
| Evasión / Acceso | T1694.001 | Default Credentials | «Contraseña por defecto o ninguna», aviso de 2023. **Sustituye a `T0812`, revocada** |
| Recolección | T0845 | Program Upload | Extracción de ficheros de proyecto, jul-2026 |
| Recolección | T0882 | Theft of Operational Information | Ídem |
| Ejecución | T0821 | Modify Controller Tasking | Reescritura de lógica de control, aviso de 2026 |
| Impedir respuesta | T0836 | Modify Parameter | Reescritura de **lógica de seguridad**, aviso de 2026 |
| Impedir respuesta | T0878 | Alarm Suppression | «Alarmas degradadas», aviso de 2026 |
| Deterioro de control | T0831 | Manipulation of Control | Ídem |
| Deterioro de control | T0827 | Loss of Control | «Pérdida de control», aviso de 2026 |
| Deterioro de visión | T0832 | Manipulation of View | Desfiguración de pantalla de operador, 2023 |
| Deterioro de visión | T0815 | Loss of View | «Pérdida de visión», aviso de 2026 |
| Inhibir función de seguridad | T0880 | Loss of Safety | Efecto declarado de la reescritura de lógica de seguridad |
| Inhibir función | T0814 | Denial of Service | Parada de autómata, caso de Irlanda |
| *(software)* | S9046 | **IOCONTROL** | Implante modular del modo A, §O-6. Ficha de software, no técnica |

> **Validación de versión, hecha — y una revocación encontrada.** La matriz ICS se
> reorganizó en la versión 20 del marco y esta cartera documentó 33 referencias revocadas por
> ese cambio, de modo que los identificadores se validaron contra el catálogo vigente el
> 01-12-2026. **Trece de los catorce están vivos en la versión 20.1. El decimocuarto,
> `T0812` (Default Credentials), está REVOCADO y su sustituta es `T1694.001`**, que es la que
> figura arriba. Conviene decir cómo se encontró, porque es la lección: **una comprobación de
> que el identificador existe en el catálogo NO detecta una revocación** —el identificador
> revocado sigue existiendo, con una marca—. Lo detectó la regla `G7.4` de la compuerta de
> esta cartera, que comprueba la marca y no la existencia. `S9046` no aparece en el catálogo
> de técnicas porque es ficha de **software**, que es un índice distinto.

## T-3. Dónde atacamos en la Pirámide del Dolor

<!-- cti:pyramid -->

| Nivel | Indicador | ¿Sirve aquí? |
|---|---|---|
| Valores de resumen criptográfico | Ninguno publicado, y según `KJ-4` **no hay binario propio** | **Inútil** |
| Direcciones de red | Los 65 anfitriones del tramo de 2026, no transcritos (`G-3`); los del aviso de 2023, **retirados por su emisor** (`KJ-3`) | **Inútil o inaccesible** |
| Nombres de dominio | Sin publicación relevante | **Inútil** |
| Artefactos de red y de anfitrión | Protocolo industrial desde origen externo; herramienta de ingeniería donde no debería haberla | **Útil** |
| Herramientas | Software comercial de estación de ingeniería y de licenciamiento | **Útil, y es lo más alto que se alcanza** |
| Tácticas y procedimientos | **Exponer, probar credencial, reescribir lógica** | **Lo único que no puede cambiar sin dejar de ser este actor** |

**Este es el caso extremo de la pirámide: los tres niveles inferiores valen cero.** No por
falta de investigación, sino porque el actor no usa artefacto propio y su emisor oficial
retiró los indicadores. Toda la defensa útil vive en los tres niveles superiores, y eso
decide §X-3.

## T-4. Hipótesis de caza

**H-1 — ¿Respondemos un protocolo industrial a internet?** Censar las direcciones públicas
propias contra los puertos y huellas de §X-1. Es la hipótesis que responde `KJ-2` sobre el
propio perímetro, y la única cuya respuesta negativa cierra el asunto. **Coste: minutos.**

**H-2 — ¿Hay credenciales de fábrica vivas?** Inventario de autómatas e interfaces de
operador contra la lista de credenciales por defecto del fabricante. No requiere
herramienta: requiere la lista y el inventario.

**H-3 — ¿Ha cambiado la lógica de algún controlador sin orden de trabajo?** Comparar el
estado actual de la lógica contra la copia de referencia. **Es la caza de mayor valor del
informe**, porque detecta el paso 3 de §T-1, que es el único que el actor no puede ejecutar
sin dejar rastro. Requiere que exista copia de referencia, que es a menudo lo que falta.

**H-4 — ¿Hay software de estación de ingeniería ejecutándose donde no hay ingenieros?**
Según `KJ-4` ésa es la herramienta del actor. Su presencia fuera del puesto de ingeniería
es anómala por definición.

**H-5 — ¿Se han extraído ficheros de proyecto?** Transferencias salientes desde el
segmento de operación con volumen compatible con un proyecto de ingeniería. Documentado
desde julio de 2026.

## T-5. Brechas de visibilidad

1. **Muchos autómatas no registran autenticación**, de modo que el paso 2 de §T-1 puede no
   dejar traza alguna. Es la razón de que `H-3` valga más que `H-2` como detección.
2. **La frontera entre el área de operaciones y el área de sistemas** es donde vive este
   riesgo, y es la que ninguna de las dos vigila. Es la lección del `Anexo D` de
   `CTI-2026-034`.
3. **Sin copia de referencia de la lógica no hay `H-3`.** Y la copia de referencia es un
   requisito de ingeniería, no de seguridad, lo que lo deja fuera del presupuesto habitual.

---

# NIVEL TÉCNICO

## X-1. El control de medición, que vale más que la medición

Esta sección existe porque **nuestra primera medición estuvo mal por un factor de mil
novecientos**, y publicar el error con su control es más útil que publicar sólo el
resultado corregido.

### X-1.1 El error

La primera pasada contó dispositivos **por puerto**: cuántos anfitriones responden en el
20256 de Unitronics, en el 44818 de EtherNet/IP, en el 102 de S7, en el 502 de Modbus.
Resultado para Unitronics en el mundo: **618.083**.

Esa cifra es absurda y se puede saber que lo es sin saber nada de autómatas: **implicaría
que hay más autómatas Unitronics expuestos que servidores de cualquier servicio común en
muchos países.** Un puerto alto no está reservado; lo usa cualquier cosa. Contar el puerto
cuenta todo lo que hay detrás, que es sobre todo ruido.

### X-1.2 El control, en tres consultas

<!-- cti:table highlight="disparate" -->

| Consulta | Resultado | Qué prueba |
|---|---|---|
| Un servicio ubicuo, en el mundo | 18.357.849 | Que la fuente responde y que el orden de magnitud global es creíble |
| El mismo servicio, filtrado al país | 42.926 | Que el filtro de país **se aplica** |
| El mismo servicio, con un código de país **inexistente** | **0** | Que el filtro no se ignora en silencio. **Es la consulta que casi nadie hace, y la única que detecta un filtro roto** |

La tercera es la decisiva. Un filtro de país que se ignore devolvería la cifra mundial en
todas las filas y el analista leería cifras nacionales enormes sin sospechar nada. **Un
cero ante un código inexistente es la prueba de que el filtro discrimina.**

### X-1.3 La corrección

Confirmado el filtro, se sustituye el recuento por puerto por **recuento por puerto
conjugado con confirmación de protocolo industrial**:

<!-- cti:bars title="El mismo objeto, medido de dos maneras — mundo" -->

| Familia | Sólo por puerto | Con huella de protocolo | Factor |
|---|---|---|---|
| Unitronics | 618.083 | **323** | **×1.913** |
| Rockwell EtherNet/IP | 613.103 | **2.952** | ×208 |
| Siemens S7 | 521.043 | **5.852** | ×89 |
| Modbus | 432.615 | **29.167** | ×15 |

**El factor de inflación no es constante**, y eso es lo que hace peligroso el método malo:
no se puede corregir con un divisor. Va de 15 a 1.913 según lo común que sea el puerto, de
modo que **comparar dos familias medidas por puerto compara sobre todo sus niveles de
ruido**.

### X-1.4 Por qué se consigna como el sexto error de esta cartera

`CTI-2026-044` documentó cinco errores al medir una interfaz de telemetría de tercero. Éste
es de la misma familia y es el sexto: **tomar por medida del objeto lo que es medida del
canal.** El puerto es el canal; el protocolo es el objeto. La nota de cartera sobre
telemetría viva recoge los controles, y éste añade el séptimo: **conjugar siempre con
confirmación de protocolo, y validar el filtro con un valor imposible.**

## X-2. Artefactos de red del perfil

No hay indicadores de compromiso utilizables, por las dos razones de §T-3. Lo que hay son
**condiciones observables en la propia red**, que es otra cosa y se declara como tal:

- Respuesta a **PCOM** en el 20256 desde una dirección pública propia.
- Respuesta a **EtherNet/IP** en el 44818, con identidad de dispositivo que revela
  fabricante y modelo sin autenticación previa.
- Respuesta a **S7comm** en el 102.
- Respuesta a **Modbus** en el 502, que no identifica fabricante por sí solo.
- Sesión de **software de estación de ingeniería** originada fuera del puesto de ingeniería.

Todas son condiciones del **defensor**, no del atacante. Por eso van al `Anexo A` con tipo
`artefacto` y `pattern`, nunca como dirección a bloquear.

## X-3. Lógica de detección

Dado que los tres niveles inferiores de la pirámide valen cero, la detección se construye
sobre conducta. Las reglas van en pseudocódigo porque el motor varía por planta.

```
# ---- D1: exposición propia (preventiva, no detectiva) ----------------
# Se ejecuta contra el inventario de direcciones públicas PROPIAS.
# Cualquier resultado distinto de vacío es un hallazgo.
para cada direccion in rango_publico_propio:
    si responde(direccion, puerto=20256) y protocolo_confirmado == "PCOM":      alerta("autómata expuesto")
    si responde(direccion, puerto=44818) y protocolo_confirmado == "ENIP":      alerta("autómata expuesto")
    si responde(direccion, puerto=102)   y protocolo_confirmado == "S7COMM":    alerta("autómata expuesto")
    si responde(direccion, puerto=502)   y protocolo_confirmado == "MODBUS":    alerta("autómata expuesto")

# ---- D2: cambio de lógica de controlador (la de mayor valor) ---------
# Detecta el paso 3 de T-1, el único que el actor no puede evitar.
# La CONJUNCIÓN es lo que la hace poco ruidosa: un cambio de lógica
# dentro de una ventana de mantenimiento aprobada NO es un hallazgo.
si evento in {descarga_de_programa, escritura_de_logica, cambio_de_modo_a_PROGRAM}
   y origen NO in puestos_de_ingenieria_conocidos
   y momento NO in ventanas_de_mantenimiento_aprobadas:
       alerta_critica("modificación de lógica no autorizada")       # T0821 / T0836

# ---- D3: supresión de alarma -----------------------------------------
# El adversario degrada la alarma para que el efecto no se vea.
# Una alarma que DEJA de llegar no genera evento por sí misma: hay que
# vigilar la ausencia, y ésa es la trampa.
si tasa_de_alarmas(zona) cae_por_debajo_de linea_base(zona) * 0.2
   y proceso_sigue_activo(zona):
       alerta_critica("posible supresión de alarma")                 # T0878

# ---- D4: herramienta de ingeniería fuera de sitio --------------------
si proceso in software_de_estacion_de_ingenieria
   y anfitrion NO in puestos_de_ingenieria_conocidos:
       alerta("herramienta de ingeniería en anfitrión inesperado")   # KJ-4

# ---- D5: extracción de proyecto --------------------------------------
si transferencia_saliente.origen in segmento_de_operacion
   y transferencia_saliente.destino NO in destinos_aprobados
   y volumen compatible_con proyecto_de_ingenieria:
       alerta("posible extracción de fichero de proyecto")           # T0845 / T0882
```

**D2 es la regla que hay que implantar si sólo se puede implantar una.** Es la que detecta
el efecto que esta actividad busca, es poco ruidosa porque el cambio de lógica es
intrínsecamente raro, y no depende de ningún indicador que pueda caducar.

## X-4. Mitigaciones, por orden de efecto

<!-- cti:table highlight="Elimina" -->

| Medida | Efecto | Coste |
|---|---|---|
| **Retirar el autómata de internet**; si hace falta acceso remoto, cortafuegos o red privada delante | **Elimina** los pasos 1 y 2 de §T-1 por completo | Reconfiguración de red |
| **Cambiar toda credencial de fábrica** en autómatas e interfaces de operador | **Elimina** la segunda condición del criterio del actor | Horas de operación |
| Doble factor para acceso a la red de operación, donde sea aplicable | Reduce el acceso por credencial | Medio |
| Mantener actualizado el soporte lógico del fabricante | Cierra la vía de la vulnerabilidad pública antigua de §O-2.1 | Ventana de parada |
| Copia de referencia de la lógica de cada controlador | **Habilita `H-3` y `D2`**, que son la detección de mayor valor | Trabajo de ingeniería |
| Segmentación entre operación y sistemas corporativos | Limita el movimiento, no el acceso inicial | Alto |

Las dos primeras son las del aviso oficial vigente, y son **gratuitas en licencia**. Es el
caso raro en que el consejo oficial, despojado de sus indicadores caducados, sigue siendo
exactamente el correcto.

## O-6. IOCONTROL: el actor sí tiene arma propia, y en 2026 eligió no usarla

`KJ-4` dice que la campaña de 2026 se ejecutó con herramienta comercial de ingeniería y sin
malware nombrado. Es cierto **de esa campaña**, y sería gravemente engañoso leerlo como que
este actor no tiene capacidad de desarrollo. **La tiene, tiene nombre y tiene ficha en el
marco de referencia.**

### O-6.1 Qué es

Un equipo de investigación industrial analizó en diciembre de 2024 un implante modular al
que llamó **IOCONTROL**, obtenido de un sistema de gestión de combustible, y lo vinculó a
esta misma persona pública. El marco MITRE ATT&CK lo registra como software con
identificador **`S9046`**, lo que significa que la atribución pasó el listón de un
catálogo de referencia y no se queda en afirmación de proveedor.

Sus rasgos, según la fuente primaria y el catálogo:

- **Ejecución remota de órdenes del sistema operativo** y **autoborrado**.
- **Modular**, y aquí está lo que importa: no es un implante para una familia de autómata,
  sino para un conjunto de plataformas empotradas que incluye **encaminadores, autómatas,
  interfaces de operador y cámaras de red** de fabricantes como **D-Link, Hikvision, Red
  Lion, Phoenix Contact, Teltonika y Unitronics**.
- Desplegado contra **varios cientos** de sistemas de gestión de combustible de dos marcas
  en Israel y Estados Unidos, con capacidad declarada de **interrumpir el suministro de
  combustible y extraer datos de tarjeta** de los terminales de pago.
- **Cómo se desplegó no se determinó.** La propia fuente lo dice, y es una laguna
  importante: sin vector de despliegue no se puede construir prevención específica.

Cronología: los ataques a la primera marca se documentan de mediados de octubre de 2023 a
finales de enero de 2024, y una muestra localizada en un servicio público de análisis apunta
a una recampaña en julio y agosto de 2024.

### O-6.2 Por qué cambia la lectura del actor, y no en la dirección esperada

La tentación es leer IOCONTROL como agravante —«además tiene malware»— y la lectura
correcta es más interesante. **Este actor dispone de dos modos de operación y ha usado el
más barato cuando podía usar el más caro.**

<!-- cti:table highlight="Modo B" -->

| | **Modo A — implante propio** | **Modo B — vivir de la tierra** |
|---|---|---|
| Instrumento | `IOCONTROL`, modular, con autoborrado | Software comercial de estación de ingeniería, pasarelas, herramientas de licenciamiento |
| Ventana observada | Oct-2023 → ago-2024 | Dieciocho meses hasta nov-2026 |
| Objetivo típico | Plataformas empotradas: combustible, cámaras, encaminadores | Autómatas y sistemas de control expuestos |
| Detectable por firma | **Sí** | **No** |
| Coste de desarrollo | Alto | Cero |
| Qué deja al defensor | Un fichero que analizar | Registros de conducta, si existen |

**Y la elección del modo B en la campaña reciente es el dato.** `CTI-2026-064` estableció un
principio al evaluar una prueba criptográfica: *la elección de la prueba más débil pudiendo
elegir la más fuerte es el dato, porque usar la fuerte es gratis*. Aquí el principio se
aplica invertido y da lo mismo: **la elección de la herramienta menos detectable pudiendo
usar un implante propio indica que la prioridad del operador es la permanencia, no el
efecto inmediato.** Un implante propio da capacidades que la herramienta de ingeniería no
da, pero deja un fichero; quien renuncia a él durante dieciocho meses está optimizando
contra el análisis forense.

> **Consecuencia defensiva, y es incómoda.** Una organización que busque a este actor por
> firma de `IOCONTROL` estará buscando el modo que el actor abandonó hace dos años.
> La detección del modo B es la de §X-3, y no tiene nada que ver.

### O-6.3 La corrección que esto impone a `KJ-4`

`KJ-4` se emite, por tanto, acotado a la campaña de 2026 y no al actor. La formulación
correcta es: **este actor opera mayoritariamente sin malware propio desde 2024**, no «este
actor no tiene malware». La diferencia decide si tiene sentido mantener firmas, y la
respuesta es que sí —`S9046` sigue siendo material válido— pero **como red de seguridad
histórica, no como detección primaria**.

## O-7. El conjunto de plataformas, que es mucho más ancho que «autómatas»

La modularidad de `IOCONTROL` obliga a rehacer la pregunta de exposición de §E-3. Si el
actor sabe operar sobre cámaras de red y encaminadores empotrados además de autómatas,
entonces **el conjunto de dispositivos que cumplen su criterio no son los 37 autómatas
chilenos: es un conjunto dos órdenes de magnitud mayor.**

### O-7.1 El segundo censo

Medido el 01-12-2026 con el mismo procedimiento y el mismo control de §X-1:

<!-- cti:table highlight="Chile" -->

| Familia del conjunto de plataformas | Chile | Mundo | Cuota chilena |
|---|---|---|---|
| Cámaras de red Hikvision | **5.928** | 2.129.912 | 0,28 % |
| Dispositivos D-Link | **1.225** | 140.861 | **0,87 %** |
| Phoenix Contact | **3** | 2.024 | 0,15 % |
| Teltonika | **0** | 2.137 | 0 % |
| Red Lion | **0** | 482 | 0 % |
| Unitronics *(control de coherencia)* | **0** | 1.370 | 0 % |
| **Total del conjunto** | **7.156** | **2.276.786** | **0,31 %** |

### O-7.2 Y por qué 7.156 vale MENOS que 37, no más

Aquí hay una trampa de lectura que este informe prefiere desactivar antes que explotar.
**Siete mil dispositivos suena mucho peor que treinta y siete, y como señal de riesgo vale
considerablemente menos.** Tres razones:

**Primera, la densidad mundial.** Hay 2,1 millones de cámaras de esa marca expuestas en el
mundo. Ser una de 2,1 millones no es ser un objetivo: es ser parte del ruido de fondo de
internet. Los 323 Unitronics del mundo, en cambio, son un conjunto que un operador puede
recorrer entero en una tarde. **La cardinalidad del conjunto global decide si pertenecer a
él significa algo**, que es exactamente el método del `Anexo D` de `CTI-2026-051`.

**Segunda, la evidencia de uso.** `IOCONTROL` se desplegó documentadamente contra
**sistemas de gestión de combustible**, no contra cámaras. Que el implante tenga módulo
para una familia dice que el desarrollador lo previó, no que la operación lo use. Confundir
capacidad con empleo es el error que `CTI-2026-042` señaló al tratar a tres actores como
comparables.

**Tercera, la consecuencia.** Una cámara comprometida da observación y un punto de apoyo;
un autómata comprometido da **control de un proceso físico y de su lógica de seguridad**.
El `Anexo D` de `CTI-2026-034` es explícito en que no todo dispositivo expuesto es
equivalente, y aquí la asimetría de consecuencia es de varios órdenes.

**De modo que el orden de prioridad defensiva queda al revés del orden de magnitud:**
primero los 37 autómatas, después los 3 Phoenix Contact, y los 7.153 restantes como
problema de higiene general y no como exposición a este actor en particular.

### O-7.3 La cuota que sí es llamativa

Dicho eso, hay una cifra del segundo censo que merece atención, y no es la grande. Chile
concentra el **0,87 %** de los dispositivos D-Link expuestos del mundo y el **0,91 %** de
los autómatas Rockwell, frente a un **0,28 %** en cámaras y un **0,41 %** en el agregado de
sistemas de control. Es decir: **Chile está relativamente SOBRE-expuesto en las dos
familias de mayor consecuencia y sub-expuesto en la de menor.**

Con los denominadores en juego la diferencia es modesta y no se sobreinterpreta —es un
factor de tres sobre cuotas todas inferiores al uno por ciento—, pero apunta en la dirección
contraria a la tranquilizadora, y la contramedida es la misma de §E-5.

## O-8. Qué significa esto para el sector chileno de servicios esenciales

Este informe no nombra organizaciones y no las ha identificado. Lo que sí se puede decir, y
es relevante para la decisión, es **a qué clase de operador pertenecen estadísticamente los
dispositivos contados**.

Las familias de §E-3 —autómatas de gama media y baja expuestos directamente a internet, sin
pasarela— son características de **instalaciones pequeñas y medianas sin personal de
seguridad dedicado**: plantas elevadoras, estaciones de tratamiento rurales,
subestaciones menores, sistemas de riego, climatización de edificios. Es exactamente el
perfil de las víctimas documentadas del actor: una compañía municipal de agua en
Pensilvania, un esquema rural de abastecimiento en el condado de Mayo con unos 180 hogares.
**No son los grandes operadores los que aparecen en este expediente, sino los pequeños**, y
la razón es la de `KJ-1`: el actor no elige por importancia, elige por exposición, y la
exposición correlaciona inversamente con el tamaño del equipo técnico.

Eso tiene dos consecuencias prácticas.

**La primera es de alcance regulatorio.** Chile dispone desde 2024 de un marco legal de
ciberseguridad con obligaciones para operadores de servicios esenciales e infraestructura
crítica, con deberes de notificación de incidentes en plazos tasados. Un incidente sobre
lógica de controlador en agua potable o energía cae de lleno en ese ámbito. **Y aquí se
cruza con un hallazgo previo de esta cartera**: `CTI-2026-015` estableció que las fechas de
ataque publicadas por los catálogos de extorsión son derivadas y no permiten fijar el día
del incidente, lo que tiene consecuencia directa sobre los plazos de notificación. En
tecnología de operación el problema es peor, porque **un cambio de lógica puede llevar meses
sin detectarse**, de modo que la fecha de descubrimiento y la del incidente pueden distar
mucho. Quien tenga que notificar necesitará poder datar el cambio, y eso exige la copia de
referencia de §X-4.

**La segunda es de dimensionamiento.** Un operador pequeño no va a desplegar segmentación ni
doble factor en la red de operación a corto plazo. **Las dos medidas que cierran el acceso
inicial de este actor —no exponer y cambiar la credencial de fábrica— están al alcance de
cualquier operador, incluido el que no tiene equipo de seguridad.** Es el mensaje central
de este informe hacia el sector, y es inusualmente optimista: contra este adversario
concreto, la higiene basta para el acceso inicial.

## O-9. Comparación con los expedientes de efecto físico de la cartera

Esta cartera tiene dos expedientes previos que tocan infraestructura con efecto potencial
sobre procesos físicos, y el contraste sitúa a éste.

<!-- cti:table highlight="CTI-2026-065" -->

| | `CTI-2026-036` *(Volt Typhoon)* | `CTI-2026-029` *(Sandworm)* | **`CTI-2026-065`** |
|---|---|---|---|
| Objetivo declarado | Preposicionamiento en infraestructura crítica | Efecto destructivo en conflicto | Dispositivo expuesto, sin selección previa |
| Selección | Dirigida | Dirigida | **Por barrido** |
| Acceso inicial | Credenciales válidas, dispositivos de borde | Cadena compleja | **Credencial de fábrica** |
| Herramienta | Vivir de la tierra | Implantes propios | **Las dos cosas, y eligió vivir de la tierra** |
| Sofisticación requerida del defensor | Alta | Alta | **Baja para prevenir, media para detectar** |
| Exposición chilena medida | No medida en aquel informe | No medida | **Sí: 37 autómatas y 7.156 plataformas** |

**La comparación deja ver lo que este actor tiene de particular: es el menos sofisticado de
los tres y el único cuyo riesgo regional se puede cuantificar sin una víctima.** Y las dos
cosas están relacionadas. Un adversario que selecciona por condición técnica publica, sin
querer, el criterio con el que cualquiera puede medir su propia exposición. Uno que
selecciona por intención, no.

Conviene además señalar una deuda: **ni `036` ni `029` midieron la exposición chilena a las
condiciones técnicas que describían.** El método de §E-3 y §O-7 es retroactivamente
aplicable a los dos, y se consigna como requisito `I-8`.

## X-5. Lo que un autómata revela sin que nadie se autentique

Una parte del riesgo de §E-3 no está en que el dispositivo sea atacable, sino en que
**responde preguntas antes de pedir credenciales**. Conviene explicitarlo porque cambia lo
que significa «sólo está expuesto, pero tiene contraseña».

El protocolo EtherNet/IP, que es el de los 27 autómatas chilenos de mayor consecuencia,
incluye una operación de **identidad** que un dispositivo contesta **sin autenticación
previa**. Lo que devuelve, típicamente, es: identificador de fabricante, código de
producto, **nombre y modelo del equipo**, **revisión de soporte lógico**, número de serie y
estado operativo. El protocolo S7 de la familia Siemens expone un conjunto análogo. Modbus,
en cambio, es mucho más pobre: no lleva identificación de fabricante en el nivel básico, y
por eso §E-3 lo cuenta aparte y no lo suma al titular.

**La consecuencia es que para un atacante la fase de reconocimiento es gratuita y
silenciosa.** Sabe qué modelo tiene delante y con qué versión, y por tanto:

- Qué credenciales de fábrica probar, que son específicas por fabricante y gama.
- Si la revisión declarada es anterior al parche de una vulnerabilidad pública —como la de
  2021 de §O-2.1—, sin necesidad de intentar explotarla.
- Si el equipo pertenece a una familia para la que tiene módulo de implante (§O-6.1).

Y para el defensor tiene una consecuencia simétrica y útil: **el mismo dato que ayuda al
atacante permite al defensor inventariar su propia exposición con precisión de modelo y
versión, sin autenticarse y sin tocar nada.** Es exactamente el disparador `I-1`, y es la
razón de que esa tarea de colección sea barata y segura: se consulta lo que el dispositivo
ya está publicando a quien pregunte.

> **Límite ético y operativo de esta cartera.** La consulta de identidad se hace **sobre el
> propio parque** o sobre el índice de un buscador de terceros. **No se consulta el
> dispositivo de una víctima.** Un autómata expuesto de una organización chilena no es un
> objeto de investigación legítimo para este equipo, y la frontera está en el `Anexo F`.

## X-6. La cardinalidad como discriminante, y por qué 323 asusta más que 2.100.000

§O-7.2 afirmó que siete mil dispositivos valen menos que treinta y siete. Conviene darle el
fundamento cuantitativo, porque es contraintuitivo y porque generaliza.

Para un adversario que ataca por barrido, lo que determina la probabilidad de que **un
dispositivo concreto** sea alcanzado no es cuántos hay en su país, sino **cuántos hay en el
mundo de esa familia**, porque el barrido no respeta fronteras y el esfuerzo se reparte
entre todos los candidatos globales.

<!-- cti:bars title="Probabilidad relativa de ser alcanzado, por familia — modelo de barrido uniforme" -->

| Familia | Candidatos en el mundo | Tiempo de recorrido completo a 10 sondeos/s | Lectura |
|---|---|---|---|
| Unitronics | 323 | **32 segundos** | Recorrible entero, muchas veces al día |
| Red Lion | 482 | 48 segundos | Ídem |
| Phoenix Contact | 2.024 | 3,4 minutos | Ídem |
| Teltonika | 2.137 | 3,6 minutos | Ídem |
| Rockwell EtherNet/IP | 2.952 | **4,9 minutos** | Ídem |
| Siemens S7 | 5.852 | 9,8 minutos | Ídem |
| Modbus | 29.167 | 49 minutos | Recorrible en una jornada |
| D-Link | 140.861 | 3,9 horas | Recorrible, con coste |
| Hikvision | 2.129.912 | **2,5 días** | Recorrible, pero ya no es trivial |

El modelo es deliberadamente tosco —un sondeo uniforme a diez por segundo, sin
paralelismo, que cualquiera multiplica por mil con una máquina modesta— y aun así el
resultado es claro: **para las siete primeras familias, el conjunto global entero se
recorre en menos de una hora.** No hay escondite estadístico. Para un autómata Rockwell
expuesto, la pregunta no es si será sondeado sino cuántas veces al día lo es.

Las cámaras Hikvision son un caso distinto por puro tamaño, y por eso su cifra chilena no
se puede leer como exposición a este actor: pertenecer a un conjunto de 2,1 millones que
media internet sondea continuamente por motivos muy diversos no dice nada sobre un
adversario concreto.

**La regla que se extrae, y vale fuera de este informe:** el riesgo de un dispositivo
expuesto es aproximadamente *inversamente* proporcional al tamaño mundial de su familia,
siempre que el adversario seleccione por barrido. Es la razón por la que las tecnologías de
nicho expuestas son más peligrosas que las masivas, que es lo contrario de lo que sugiere la
intuición de «cuanto más común, más atacado». Se formaliza en el `Anexo D.5`.

## X-7. Por qué la lógica de seguridad no es «más lógica de control»

Los avisos de 2026 distinguen entre reescribir **lógica de control** y reescribir **lógica
de seguridad**, y los resúmenes tienden a juntarlas. No son lo mismo, y la diferencia es la
que separa una avería de un accidente.

La **lógica de control** determina qué hace el proceso: cuándo arranca una bomba, qué
caudal mantiene, qué dosis inyecta. Manipularla produce un proceso mal ejecutado —agua sin
tratar, presión incorrecta, producto fuera de especificación—. Es grave y es reversible.

La **lógica de seguridad** determina qué impide que el proceso haga daño: el enclavamiento
que corta la bomba si la presión supera un umbral, el que impide abrir dos válvulas a la
vez, el que para todo si un sensor deja de responder. **Su función es actuar precisamente
cuando el control ha fallado.** Manipularla no produce ningún efecto visible mientras todo
va bien: produce efecto **la primera vez que algo va mal**, que es cuando la barrera debía
funcionar y no está.

A eso se suma la **degradación de alarmas** que los avisos documentan junto a lo anterior, y
la combinación es la que preocupa: lógica de control alterada para forzar una condición
anómala, lógica de seguridad alterada para que la barrera no actúe, y alarma degradada para
que el operador no lo vea venir. **Las tres cosas juntas describen una capacidad de causar
daño físico con el operador a ciegas**, y por eso la fuente de 2026 habla de riesgo de
seguridad física.

Dos consecuencias para la detección de §X-3:

1. **La regla `D2` debe cubrir explícitamente el controlador de seguridad**, no sólo el de
   control. En muchas plantas son equipos distintos, con su propia cadena de ingeniería, y
   la telemetría del segundo suele estar peor cubierta que la del primero.
2. **La regla `D3`, la de supresión de alarma, vigila una ausencia.** Es la más difícil de
   implantar bien y la más fácil de implantar mal, porque una caída de tasa de alarmas
   también es lo que produce una planta funcionando bien. De ahí la conjunción con
   «proceso sigue activo».

## X-8. El vector de despliegue, que nadie ha determinado

Hay una laguna en el expediente del modo A que conviene no disimular: **cómo llegó
`IOCONTROL` a los sistemas de gestión de combustible no se determinó.** Lo dice la propia
fuente primaria.

Eso importa por una razón práctica. Toda la prevención de este informe —§T-1, §X-4— se
apoya en cerrar el acceso inicial, y el acceso inicial conocido es «dispositivo expuesto más
credencial de fábrica». Si el despliegue del implante hubiera ocurrido por otra vía —cadena
de suministro del fabricante del terminal, acceso de mantenimiento remoto del integrador,
soporte lógico de actualización—, entonces **habría una vía de entrada que las medidas de
§X-4 no cierran**, y no la conocemos.

Valoramos **posible** *(40–60 %)* que el vector del modo A fuera distinto del vector
documentado del modo B. **Confianza: baja**, precisamente porque la fuente declara no
haberlo determinado. Es la brecha `G-7`, y su disparador `I-9` es buscar cualquier
publicación posterior que lo resuelva.

> **Por qué se consigna en vez de omitirse.** Un informe que presentara §X-4 como defensa
> completa estaría afirmando más de lo que las fuentes sostienen. La formulación honesta es:
> **las medidas de §X-4 cierran el acceso inicial documentado, y existe un segundo acceso
> inicial no documentado sobre el que no se puede decir nada.**

---

# NIVEL TÁCTICO — AMPLIACIÓN

## T-6. Prioridad de ingeniería de detección, con su coste

Las cinco reglas de §X-3 no valen lo mismo ni cuestan lo mismo. Puestas en orden de
rendimiento por unidad de esfuerzo:

<!-- cti:table highlight="D2" -->

| Orden | Regla | Qué detecta | Coste de implantación | Ruido esperado |
|---|---|---|---|---|
| **1.º** | `D1` — exposición propia | El paso 1 y 2 de §T-1, **antes** de que ocurran | **Horas.** Es un censo, no una regla | Nulo: cualquier resultado es un hallazgo |
| **2.º** | **`D2` — cambio de lógica** | El paso 3, que es el objetivo del actor | **Días a semanas**, y exige copia de referencia | **Muy bajo**: el cambio de lógica es intrínsecamente raro |
| 3.º | `D4` — herramienta de ingeniería fuera de sitio | El modo B de §O-6 | Días, si hay inventario de puestos | Bajo-medio, según disciplina de la planta |
| 4.º | `D5` — extracción de proyecto | La exfiltración de jul-2026 | Semanas, exige línea base de tráfico | Medio |
| 5.º | `D3` — supresión de alarma | La ocultación del efecto | **Semanas a meses**: exige línea base de tasa de alarmas por zona | **Alto si se implanta mal** |

**`D1` primero, siempre, y no es una regla de detección sino un inventario.** Es la única
medida de la lista cuyo resultado puede ser «no nos aplica», y cuando lo es, ahorra todo lo
demás. Que sea lo más barato y lo más concluyente es lo que la convierte en la primera
recomendación del informe.

**`D2` es la que hay que construir si sólo se construye una**, y su cuello de botella no es
de seguridad sino de ingeniería: sin copia de referencia de la lógica no hay con qué
comparar. Conseguir esa copia suele requerir una conversación con operaciones, no un
presupuesto.

## T-7. Qué hacer a 30, 90 y 180 días

<!-- cti:stages title="Secuencia de implantación" dwell="next" -->

| Plazo | Acción | Responde a |
|---|---|---|
| **30 días** | Censo de direcciones públicas propias contra las cuatro huellas de §A.1. Inventario de autómatas e interfaces de operador con credencial de fábrica | `D1`, `H-1`, `H-2` |
| **30 días** | Retirar de internet todo autómata alcanzable, o poner cortafuegos o red privada delante | §X-4, medidas 1 y 2 |
| **30 días** | Comprobar si la detección propia ingirió los indicadores retirados de §A.2 | `KJ-3` |
| **90 días** | Copia de referencia de la lógica de cada controlador, **incluido el de seguridad** | Habilita `D2`, §X-7.1 |
| **90 días** | Regla `D2` en producción, con ventanas de mantenimiento declaradas | `KJ-2` |
| **90 días** | Inventario de puestos de ingeniería autorizados y regla `D4` | `KJ-4`, modo B |
| **180 días** | Línea base de tráfico saliente del segmento de operación y regla `D5` | Exfiltración de jul-2026 |
| **180 días** | Línea base de tasa de alarmas por zona y regla `D3` | §X-7.2 |
| **180 días** | **Repetir el censo de §E-3 y §O-7** y comparar con esta línea base | Falsador 3 de §1, brecha `G-1` |

La última fila es la que convierte este informe en una serie en vez de una fotografía. **Una
cifra de exposición sin repetición no permite saber si la situación mejora**, y es la única
métrica de este expediente que el propio consumidor puede producir.

## E-6. Los dos modos, leídos como decisión y no como inventario

§O-6 describe que este actor tiene implante propio y herramienta prestada. La lectura
estratégica de ese hecho no es «tiene dos capacidades», sino **qué revela sobre sus
prioridades el haber elegido una durante dieciocho meses**.

Un operador que dispone de implante propio y renuncia a él paga un precio real. Pierde
persistencia controlada, pierde modularidad, pierde la capacidad de volver cuando quiera, y
se ata a que la herramienta de ingeniería del fabricante siga estando donde está. A cambio
gana exactamente una cosa: **que no haya fichero que encontrar**.

Pagar ese precio durante dieciocho meses indica que la amenaza que el operador teme no es
perder acceso, sino **ser identificado y expulsado por un análisis forense**. Y eso es
coherente con dos rasgos más del expediente: la dispersión de la infraestructura en seis
proveedores de alojamiento (§O-4), que encarece la retirada coordinada, y la propia
reivindicación pública, que separa la atribución política —que el actor quiere— de la
atribución técnica —que no—.

**La consecuencia para el defensor es la que §T-3 formaliza:** contra un adversario que ha
decidido no dejar artefacto, el gasto en detección por artefacto no se reduce en eficacia,
se reduce a cero. No es un matiz de rendimiento. Es un cambio de categoría, y obliga a mover
el presupuesto a telemetría de conducta en el entorno de operación, que es donde casi nadie
lo tiene.

## E-7. El coste de haber cerrado este actor en 2024, y por qué no fue un error

Conviene hacer el ejercicio contrafáctico, porque es el que da la medida real del valor de
este informe y porque protege de una conclusión injusta.

Un analista chileno que en 2024 hubiera evaluado a este actor habría encontrado: víctimas en
cuatro países, ninguna en la región; una campaña centrada en una familia de autómata de la
que **Chile no tenía ni una unidad expuesta**; un aviso oficial específico de esa familia; y
ninguna indicación de intención hacia Latinoamérica. **La conclusión correcta con esa
evidencia era cerrarlo, y habría sido correcta.** No por falta de rigor: por ausencia real
de exposición.

Lo que cambió entre 2024 y 2026 no fue el análisis ni la región. **Fue el actor**, que movió
su criterio de selección a familias que Chile sí expone. Y ese cambio tiene una propiedad
que lo hace peligroso: **es invisible desde la victimología**. Las víctimas siguen estando
en los mismos cuatro países, porque es allí donde hay densidad de dispositivos expuestos de
todas las familias. Nada en la lista de víctimas avisa de que el conjunto de países
alcanzables se ha ampliado.

De ahí la lección de cartera, que vale para cualquier actor que seleccione por condición
técnica:

> **Un expediente cerrado por «no nos alcanza» debe reabrirse cuando cambia la condición
> técnica, no cuando cambia la victimología.** Y la condición técnica cambia sin que lo
> anuncie nadie, porque para el defensor que ya estaba expuesto a todas las familias no es
> una noticia.

Esto añade un criterio al triaje de actor nuevo del `Anexo D` de `CTI-2026-042`, cuyos siete
criterios son todos sobre el actor. **El octavo es sobre uno mismo:** *¿la condición técnica
que este actor explota la cumple nuestro parque, hoy?* Es el único criterio de triaje cuya
respuesta cambia sin que el actor haga nada, y el único que exige remedición periódica.

---

## O-11. Las sanciones de 2024, y lo que no cambiaron

En febrero de 2024 el departamento del tesoro estadounidense designó a seis responsables de
la unidad cibernética del cuerpo de guardia revolucionaria iraní, y situó a esa unidad como
nombre principal en la lista. Es la acción de aplicación más contundente que registra este
expediente.

**Y la actividad continuó.** Los avisos de 2026, la ampliación a tres fabricantes más en
julio de ese año, la primera exfiltración de ficheros de proyecto y los dieciocho meses de
campaña que el análisis de noviembre documenta son todos **posteriores** a la designación.

Esta cartera ya tiene el precedente y la lección: `CTI-2026-015` registró la detención de un
miembro de un operador de extorsión **que no cambió nada medible** en su cadencia de
publicación. El patrón se repite aquí con una acción de naturaleza distinta, y la
generalización es la misma:

> **Una acción de aplicación contra personas no reduce la capacidad de un programa
> patrocinado por un Estado, porque las personas son sustituibles y el patrocinio no está
> siendo sancionado en su capacidad operativa.** Lo que una designación cambia es el coste
> financiero y de movilidad de los individuos nombrados, no el acceso a autómatas expuestos
> con credencial de fábrica.

Valoramos **muy probable** *(80–95 %)* que las sanciones no hayan tenido efecto medible
sobre la capacidad de esta actividad. **Confianza: moderada-alta** —se apoya en la
continuidad documentada, no en una medición de capacidad—. *Consecuencia defensiva:* **no
descontar riesgo por acción de aplicación.** Es el error que la cartera ya cometió una vez
y corrigió.

## O-12. Una marca que reivindica es una marca que cualquiera puede usar

`KJ-5` deja la atribución del tramo de 2026 abierta. Conviene desarrollar por qué, porque el
mecanismo es general y esta cartera lo ha visto dos veces más.

Una persona pública que **reivindica** sus acciones construye valor de marca, y ese valor es
apropiable. Tres observaciones del expediente apuntan en esa dirección:

1. **El aviso de 2026 no afirma que el grupo de 2026 sea el mismo** que el de 2023. Lo
   advierte un perfil de proveedor, y es una omisión significativa: las agencias nombran
   cuando pueden.
2. **En el episodio de julio de 2026 la reivindicación es conjunta** con otra persona
   pública. Las agencias **sospechan** de Irán **sin atribución formal**.
3. **Tres de los seis nombres de analista de §O-1 declaran en su propio prefijo que la
   atribución no está cerrada.**

`CTI-2026-064` describió exactamente esta situación con otro nombre: tres objetos distintos
reclamando una marca, y la conclusión de que **la atribución por marca ya no identifica a un
operador**. `CTI-2026-035` tuvo que resolver cuatro cosas compartiendo un nombre. El
mecanismo aquí es el mismo, en su versión estatal.

**La consecuencia metodológica se aplica en todo este informe:** se escribe «la actividad»
donde la fuente no sostiene «el grupo», y **ningún juicio depende de que el operador de 2023
y el de 2026 sean el mismo**. En particular `KJ-2`, que es el juicio central, se sostiene
igual en las dos hipótesis: si son dos operadores, lo que se desplazó no fue el criterio de
un actor sino la composición del conjunto de actores que usan esa marca, y **la exposición
chilena medida es idéntica en los dos casos**. La cifra no depende de la atribución, que es
precisamente lo que la hace útil.

## X-9. Detección del modo A, que sigue haciendo falta aunque esté en desuso

§X-3 cubre el modo B, que es el vigente. El modo A —implante propio— requiere lógica
distinta, y se conserva por la razón de `KJ-4`: **el actor no ha perdido la capacidad, ha
dejado de usarla**, y una campaña futura puede recuperarla.

```
# ---- D6: implante en plataforma empotrada ---------------------------
# El implante del modo A tiene AUTOBORRADO, de modo que la detección por
# fichero en reposo es poco fiable: hay que mirar conducta de red.
si dispositivo in {camara_red, encaminador, interfaz_operador, terminal_pago}
   y conexion_saliente.destino NO in destinos_de_fabricante_conocidos
   y conexion_saliente es persistente_o_periodica:
       alerta("plataforma empotrada con canal saliente no reconocido")   # S9046

# ---- D7: ejecución de órdenes en plataforma que no debería tenerla --
# La capacidad declarada del implante es ejecución remota de órdenes.
# En un equipo empotrado, un intérprete de órdenes activo es anómalo.
si dispositivo in plataformas_empotradas
   y proceso in {interprete_de_ordenes, utilidad_de_red_generica}:
       alerta_critica("ejecución de órdenes en plataforma empotrada")     # S9046

# ---- D8: terminal de pago con tráfico de datos de tarjeta ------------
# Capacidad declarada: extracción de datos de tarjeta del terminal.
si origen in terminales_de_pago
   y transferencia_saliente.destino NO in adquirentes_autorizados:
       alerta_critica("posible extracción de datos de tarjeta")
```

**`D6` es la única de las tres implantable sin acceso al dispositivo**, porque se construye
en el cortafuegos o en el registro de flujos y no en el equipo empotrado, que normalmente no
admite agente. Es la razón de que sea la primera.

> **Advertencia sobre `D8`.** Si dispara, el asunto deja de ser de inteligencia de amenazas
> y pasa a ser un incidente con datos de medio de pago, con sus propias obligaciones
> contractuales y legales. No se trata en este informe.

## E-8. Lo que este expediente descubrió sobre la propia cartera

Un hallazgo de este informe no es sobre el actor sino sobre nosotros, y se consigna porque
es accionable: **en 51 informes no hay ni un expediente de nexo iraní.** Cero coincidencias
para los alias públicos de los cuatro actores más documentados de ese programa.

No es una omisión deliberada ni un juicio de que la región no importe; es el resultado
acumulado de una cartera que creció por dos vías —extorsión con víctimas regionales, y
espionaje de nexo chino y ruso— y que nunca tuvo un disparador para la tercera. El
disparador llegó al revisar una lista de actores y encontrar **cuatro nombres iraníes
seguidos**.

<!-- cti:table highlight="CTI-2026-065" -->

| Nexo | Expedientes en la cartera | Ejemplos |
|---|---|---|
| China | **8** | `027`, `028`, `030`, `034`, `036`, `039`, `017`, `022` |
| Rusia | **4** | `025`, `029`, `037`, `038` |
| Corea del Norte | **1** | `032` |
| Latinoamérica | **4** | `020`, `021`, `023`, `031` |
| **Irán** | **1 — este** | **`CTI-2026-065`** |

**La consecuencia no es escribir cuatro informes más por simetría.** Es reconocer que la
cartera tenía un punto ciego de región y que **no lo habría descubierto desde dentro**,
porque las carteras no detectan sus propias ausencias: detectan lo que entra por sus
disparadores. Se consigna como `G-5` con disparador `I-6`, y el orden de esos cuatro
expedientes debe decidirse con la misma regla de relevancia regional que se aplicó aquí, no
por notoriedad del actor.


## O-13. Los cuatro episodios documentados, leídos uno a uno

La victimología de este actor es pequeña y conviene mirarla caso por caso, porque cada uno
aporta una pieza distinta y juntos sostienen `KJ-1`.

### O-13.1 Pensilvania, noviembre de 2023 — la prueba del criterio

Una autoridad municipal de agua con un autómata **accesible directamente desde internet, con
credenciales de fábrica y sin pasarela de seguridad delante**. El efecto fue una
desfiguración de la pantalla del autómata con consigna política y la parada del equipo; el
tratamiento de agua continuó por operación manual.

**Es el caso que fija el criterio de selección**, porque reúne las dos condiciones en su
forma más pura y porque la víctima es exactamente el perfil de §O-8: pequeña, municipal, sin
equipo de seguridad. No hubo nada dirigido en la selección.

### O-13.2 Condado de Mayo, Irlanda, diciembre de 2023 — la prueba de la consecuencia

Un esquema rural de abastecimiento: **unos 180 hogares, dos días sin agua**. Es el episodio
que convierte este expediente en algo más que vandalismo digital.

Dos lecturas. La primera es que **la consecuencia no escala con el tamaño de la víctima**:
180 hogares sin agua dos días es un daño real a personas concretas, y una instalación de ese
tamaño no tiene, por definición, capacidad de respuesta. La segunda es geográfica e importa
para `KJ-1`: **Irlanda no es parte de ninguna disputa relacionada con el motivo declarado
del actor.** Su aparición en la lista de víctimas sólo se explica por exposición, y es el
contraejemplo que descarta la hipótesis de selección por enemistad.

### O-13.3 Los sistemas de combustible, 2023-2024 — la prueba de la capacidad propia

**Varios cientos** de sistemas de gestión de combustible de dos marcas, en Israel y Estados
Unidos, con el implante del modo A. Capacidad declarada: interrumpir el suministro y extraer
datos de tarjeta de los terminales de pago.

Es el episodio que impide describir a este actor como oportunista sin más. **Varios cientos
de instalaciones de un sector concreto con un implante hecho a medida para su plataforma es
una campaña, no un barrido.** Y es la base de la distinción de dos modos de §O-6: el modo A
se dirigió a un sector; el modo B se dirige a una condición técnica.

### O-13.4 Minnesota, julio de 2026 — la prueba de que la atribución se ensució

Ataque coordinado a servicios de agua, **reivindicado conjuntamente** por esta persona
pública y otra. Las agencias **sospechan** de Irán, **sin atribución formal**.

Es el episodio que sostiene `KJ-5` y §O-12. Una reivindicación conjunta es ambigua por
construcción: puede ser cooperación real, puede ser apropiación de marca por un tercero, y
desde fuera **no hay manera de distinguirlo sin medir infraestructura**. Aplicando la escala
de prueba de ocho niveles del `Anexo D` de `CTI-2026-048`, esta reivindicación no supera los
niveles bajos: hay afirmación y hay efecto observado por terceros, pero **no hay vínculo
publicado entre la una y el otro**.

### O-13.5 Lo que la serie completa sostiene

<!-- cti:table highlight="Irlanda" -->

| Episodio | Qué aporta | Condición de selección |
|---|---|---|
| Pensilvania, nov-2023 | El criterio, en su forma pura | Expuesto + credencial de fábrica |
| **Irlanda, dic-2023** | **La consecuencia real, y el contraejemplo geográfico** | Expuesto + credencial de fábrica |
| Combustible, 2023-24 | La capacidad de desarrollo propio | **Sector, no condición** |
| Minnesota, jul-2026 | La contaminación de la atribución | No determinada |

**Tres de los cuatro episodios son coherentes con selección por condición técnica**, y el
cuarto —el de combustible— es el que obliga a matizar que el actor también sabe hacer
campaña dirigida cuando decide hacerla. `KJ-1` se emite con esa salvedad, y es la razón de su
banda de probabilidad y no de una certeza.

## X-10. Por qué las credenciales de fábrica siguen vivas en tecnología de operación

Todo este informe se apoya en que la medida decisiva —cambiar la contraseña de fábrica— es
barata, y sin embargo lleva tres años sin aplicarse en el parque que este actor recorre. La
contradicción merece explicación, porque de ella depende que la recomendación de §X-4 sea
realista o sea un consejo inútil.

Cinco razones, todas estructurales y ninguna de negligencia individual:

1. **El autómata lo instaló un integrador, no el operador.** La credencial la conoce quien
   hizo la puesta en marcha, a veces hace quince años, y cambiarla sin saber qué sistema
   dependerá de ella es un riesgo de parada que el operador no puede asumir solo.
2. **La contraseña puede estar incrustada en otro sistema.** Una interfaz de operador, un
   historiador o una pasarela pueden autenticarse contra el autómata con esa misma
   credencial. Cambiarla rompe lo que funcionaba, y nada documenta esa dependencia.
3. **El ciclo de vida es de décadas.** Un autómata de 2008 sigue en producción, y su
   modelo de seguridad es el de 2008: se diseñó para una red aislada que dejó de estarlo sin
   que nadie tomara una decisión al respecto.
4. **La exposición a internet rara vez fue una decisión.** Suele ser el residuo de una
   necesidad de telemando resuelta con una regla de traducción de direcciones en un
   encaminador, por un técnico que resolvía un problema real y no estaba diseñando una
   arquitectura.
5. **La responsabilidad está repartida y por tanto es de nadie.** El equipo de operaciones
   responde de la disponibilidad del proceso; el de sistemas, de la red corporativa. **El
   autómata expuesto está en medio.** Es exactamente el hueco que el `Anexo D` de
   `CTI-2026-034` describió como «plataformas que no son de nadie».

**La consecuencia es que la recomendación de §X-4 no es un asunto de seguridad: es un asunto
de inventario y de conversación con el integrador.** Y por eso §T-7 pone el censo en los
primeros 30 días y la copia de referencia de la lógica a los 90: **lo primero que hay que
saber no es la contraseña, es qué depende de ella.**

Un corolario incómodo para quien escriba la recomendación: **«cambien las credenciales por
defecto» es, tal cual, un consejo que el destinatario no puede ejecutar.** La versión
ejecutable es «inventaríen qué sistemas se autentican contra cada autómata, pidan al
integrador la lista de credenciales, y planifiquen el cambio en ventana de parada». Es la
misma medida, y es la diferencia entre un informe que se lee y uno que se aplica.

---

## 14. Brechas de inteligencia y requisitos de colección

| ID | Brecha | Por qué importa | Disparador |
|---|---|---|---|
| `G-1` | **No sabemos si los 37 dispositivos chilenos tienen credencial de fábrica.** Sólo sabemos que están expuestos | Es la diferencia entre «cumple una condición del criterio» y «cumple las dos». Sin ella, `KJ-2` habla de alcance posible y no de vulnerabilidad | `I-1` |
| `G-2` | **El análisis del 30-11-2026 es fuente única** para `KJ-4` y para la infraestructura de §O-4 | Un juicio sobre ausencia de malware apoyado en una sola fuente es frágil: la ausencia puede ser del análisis y no del actor | `I-2` |
| `G-3` | **Los 65 anfitriones no se pudieron leer en original enumerados** | Impide corroborar la dispersión de §O-4 y aportar indicadores de red propios | `I-3` |
| `G-4` | **La continuidad entre la campaña de 2023 y la de 2026 no está establecida** (`KJ-5`, `H1`) | Si son dos operadores, el «desplazamiento de familia» de `KJ-2` es una coincidencia de dos operaciones y no un rasgo del actor | `I-5` |
| `G-5` | **Esta cartera no tiene ningún expediente de nexo iraní en 51 informes** | No es una brecha de este actor sino de la cartera, y se descubrió al construirlo. Hay al menos cuatro actores de esa región en la lista de colección | `I-6` |
| `G-6` | **La exposición regional fuera de Chile no está medida con huella de protocolo** | §E-3 deja cinco columnas en blanco antes que rellenarlas con el método que §X-1 invalida | `I-7` |
| `G-7` | **El vector de despliegue del implante propio NO se determinó**, y lo declara la propia fuente | Si fue distinto del vector documentado, existe un acceso inicial que las medidas de §X-4 no cierran. §X-8 | `I-9` |
| `G-8` | **La exposición chilena a las familias de §O-7 no está contrastada con evidencia de uso** | `KJ-7` tiene confianza alta en la cifra y baja en su significado, y esa asimetría sólo se cierra con un caso documentado | `I-10` |

**Disparadores de recolección.**

- `I-1` — Repetir el censo de §E-3 con confirmación de identidad de dispositivo sobre
  EtherNet/IP, que la expone sin autenticación, para estimar modelo y versión **sin
  autenticarse ni modificar nada**. Es el límite de lo que se puede saber sin tocar.
- `I-2` — Buscar corroboración independiente de la ausencia de malware propio: un segundo
  análisis, o un aviso de fabricante que describa el mismo modo de operación.
- `I-3` — Localizar la publicación original del análisis del 30-11-2026 con el listado
  completo de anfitriones.
- `I-4` — **Hecho el 01-12-2026**, con hallazgo: trece de los catorce identificadores ICS de
  §T-2 están vivos en la versión 20.1 y **uno estaba revocado** (`T0812` → `T1694.001`). La
  tarea viva es repetir la validación **comprobando la marca de revocación y no la mera
  existencia** cuando el marco publique versión nueva.
- `I-5` — Seguir la atribución del tramo de 2026: si alguna agencia cierra la equivalencia,
  `KJ-5` se resuelve y `G-4` se cierra.
- `I-6` — **Abrir expediente de nexo iraní.** Es requisito de cartera, no de este informe.
- `I-7` — Extender el censo con huella de protocolo a Brasil, México, Argentina, Perú y
  Colombia, para situar a Chile en su contexto regional.
- `I-8` — **Aplicar retroactivamente el método de §E-3 a `CTI-2026-036` y `CTI-2026-029`**,
  que describieron condiciones técnicas sin medir la exposición chilena a ellas. Es deuda de
  cartera descubierta aquí (§O-9).
- `I-9` — Buscar publicación posterior que determine el vector de despliegue del modo A
  (`G-7`). Cualquier hallazgo cambia §X-4.
- `I-10` — Buscar un caso documentado de uso del implante modular sobre cámara de red o
  encaminador, que es lo que convertiría `KJ-7` de capacidad prevista en capacidad empleada.

---

# ANEXOS

## Anexo A — Indicadores

> **ADVERTENCIA, Y NO ES RETÓRICA.** Este anexo **no contiene infraestructura del
> adversario**, y es deliberado. Los indicadores del aviso oficial de 2023 fueron
> **retirados por su propio emisor** el 18-12-2024 por obsoletos (`KJ-3`), y los del tramo
> de 2026 no se pudieron leer enumerados en original (`G-3`). Lo que sigue son
> **condiciones observables en la red del defensor** y **patrones de detección**, con tipo
> `artefacto` y `pattern`, que **NO entran en los agregados planos** `ioc_ipv4.txt`,
> `ioc_url.txt` ni `ioc_hash.txt`. Ninguna de las direcciones de los 363 dispositivos
> contados en §E-3 se publica: **son equipos víctima de organizaciones chilenas legítimas**,
> y bloquear uno cortaría el servicio de la propia víctima.

### A.1 Condiciones de exposición propia

<!-- cti:ioc -->

| Valor | Tipo | Descripción | Caducidad |
|---|---|---|---|
| `tcp/20256 + PCOM confirmado` | `pattern` | Autómata Unitronics alcanzable desde internet. Familia de la campaña de 2023. **Cero en Chile** al 01-12-2026 | Permanente mientras exista la familia |
| `tcp/44818 + EtherNet/IP confirmado` | `pattern` | Autómata Rockwell/Allen-Bradley alcanzable desde internet. Familia de la campaña de 2026. **27 en Chile** al 01-12-2026 | Permanente |
| `tcp/102 + S7comm confirmado` | `pattern` | Autómata Siemens S7 alcanzable desde internet. Familia ampliada en jul-2026. **10 en Chile** al 01-12-2026 | Permanente |
| `tcp/502 + Modbus confirmado` | `pattern` | Dispositivo Modbus alcanzable desde internet. No identifica fabricante por sí solo. **76 en Chile** al 01-12-2026 | Permanente |
| `CVE-2021-22681` | `cve` | Vulnerabilidad de autómatas Rockwell explotada en el tramo de 2026, §O-2.1 | Hasta parcheo del parque |

### A.2 Artefactos y falsos positivos declarados

<!-- cti:ioc -->

| Valor | Tipo | Descripción | Caducidad |
|---|---|---|---|
| `363 dispositivos ICS expuestos en Chile` | `artefacto` | Recuento agregado del censo propio del 01-12-2026. **Son víctimas, no adversario.** No se publica ninguna dirección. NO bloquear | Remedir a 3 meses |
| `618.083 / 613.103 / 521.043 / 432.615` | `artefacto` | Los cuatro recuentos **por puerto** de la medición errónea de §X-1. Se publican **para que nadie los reutilice**, no para usarlos | Inválidos desde origen |
| `software de estación de ingeniería` | `herramienta` | Herramienta legítima de fabricante usada por el actor (`KJ-4`). **No es malware y no se bloquea**: se vigila su ubicación | Permanente |
| `pasarela de supervisión` | `herramienta` | Ídem | Permanente |
| `herramienta de licenciamiento` | `herramienta` | Ídem | Permanente |
| `indicadores de AA23-335A` | `artefacto` | **Retirados por su emisor el 18-12-2024 por obsoletos.** Se consignan como material que NO debe ingerirse, porque sigue circulando en recopilaciones de terceros | Caducados por el emisor |

### A.3 Cobertura de cartera

<!-- cti:ioc -->

| Valor | Tipo | Descripción | Caducidad |
|---|---|---|---|
| `CTI-2026-065` | `cartera` | Primer expediente de nexo iraní de la cartera, y primero con medición propia de exposición de tecnología de operación | — |

## Anexo B — Fuentes y valoración

Escala de credibilidad de la fuente (A–F) y de la información (1–6), según el sistema
OTAN descrito en el `Anexo C`.

| Fuente | Tipo | Cred. | Info. | Nota |
|---|---|---|---|---|
| Aviso oficial `AA23-335A`, agencia estadounidense de ciberseguridad, 01-12-2023, act. 18-12-2024 | Oficial | **A** | **1** | Fuente fundacional. **Sus indicadores fueron retirados por el propio emisor**; las mitigaciones y el criterio de acceso siguen vigentes. Es la base de `KJ-3` |
| Aviso oficial `AA26-097A`, 2026 | Oficial | **A** | **2** | Base del efecto de 2026: reescritura de lógica de control y de seguridad, alarmas degradadas, pérdida de visión y control. **No se leyó en original**; se usa a través de cobertura que lo cita, de ahí información 2 |
| Designación de sanciones, departamento del tesoro estadounidense, 02-02-2024 | Oficial | **A** | **1** | Seis responsables de la unidad cibernética del cuerpo de guardia revolucionaria. Base del nexo estatal |
| Análisis de Unit 42 / Palo Alto Networks con el centro de producto de Siemens, 30-11-2026 | OSINT comercial | **B** | **2** | Base de `KJ-4` y §O-4: 18 meses, >65 anfitriones, 11 puertos, 6 proveedores europeos, sin malware ni vulnerabilidad nombrados. **Fuente única**, es `G-2`. **No se leyó en original**: el listado de anfitriones no fue accesible, es `G-3` |
| Perfil de actor de Brandefense | OSINT comercial | **C** | **3** | Fuente de la salvedad de `KJ-5`: advierte que el aviso de 2026 no afirma que el grupo de 2026 sea el mismo. Se usa **sólo** para esa cautela |
| Análisis de Tenable sobre el actor, abr y jul 2026 | OSINT comercial | **B** | **3** | Cronología y ampliación a Schneider y Siemens; primera exfiltración de proyecto |
| Cobertura secundaria de prensa especializada | OSINT | **C** | **3** | Casos de Pensilvania e Irlanda, episodio de Minnesota, tabla de alias de §O-1. **Los alias se marcan por fuente y los no verificados se declaran** |
| **Medición propia — censo de exposición**, 01-12-2026 | Propia | **A** | **1** | §E-3. Buscador de dispositivos, huella de protocolo confirmada, con el control de §X-1. Reproducible con el `Anexo F` |
| **Medición propia — control de cordura**, 01-12-2026 | Propia | **A** | **1** | §X-1.2. Tres consultas, incluida la de código de país inexistente |

### B.1 Fuente consultada y no reproducida

El expediente se disparó al revisar **un mapa de priorización de actores de un proveedor
comercial de inteligencia**, producto de acceso restringido. Conforme a la regla adoptada
en `CTI-2026-031`, ese material **no se cita, no se reproduce y no sostiene ninguna
afirmación** de este informe `TLP:CLEAR`; tampoco se reproduce el nombre propietario con
que rotula a este actor. Sirvió exclusivamente para decidir qué buscar en fuentes
públicas. **Ninguna cifra, fecha ni juicio de este informe procede de él.**

La decisión tiene una consecuencia que conviene explicitar: **la posición del actor en ese
mapa no es evidencia de nada en este expediente.** Un lector que haya visto el mapa no debe
inferir que este informe confirma su valoración; este informe no la ha comprobado y no
puede comprobarla.

## Anexo B.2 — Lo que se buscó y no se encontró

Las ausencias se consignan porque una búsqueda infructuosa es información, y porque sin
esta lista un lector no puede saber si algo falta por inexistencia o por falta de esfuerzo.

| Qué se buscó | Resultado | Consecuencia |
|---|---|---|
| **Víctima chilena o latinoamericana** de este actor, en cualquier fuente | **No existe** en material público | Es el punto de partida del informe, no una laguna: `KJ-1` explica por qué la ausencia no implica ausencia de riesgo |
| Publicación original que use el alias `Bauxite` para este clúster | **No localizada.** Circula sólo en cobertura secundaria | Se conserva en §O-1 marcado **no verificado** y no sostiene ningún juicio |
| Alias `CL-STA-1128` en publicación del proveedor al que se atribuye | **No localizado**, y el prefijo pertenece al esquema de otro proveedor | Se consigna como **probable error de transcripción**, para que no se propague |
| Listado enumerado de los 65 anfitriones del tramo de 2026 | **No accesible** | `G-3`: la dispersión de §O-4 se cita por recuento y **no se transcriben indicadores de red** |
| Texto íntegro del aviso oficial de 2026 | **No leído en original**; se usa a través de cobertura que lo cita | Información 2 en el `Anexo B`, no 1 |
| Vector de despliegue del implante del modo A | **No determinado por la fuente primaria**, que lo dice expresamente | `G-7`, §X-8. Es la laguna que impide presentar §X-4 como defensa completa |
| Caso documentado de uso del implante sobre cámara de red o encaminador | **No encontrado** | Es lo que mantiene `KJ-7` en confianza baja respecto a su significado. `I-10` |
| Expediente de nexo iraní en esta cartera | **Ninguno en 51 informes** | `G-5`, §E-8. Es un hallazgo sobre la cartera, no sobre el actor |

> **Nota sobre el método de búsqueda.** Dos de estas ausencias —el alias no verificado y el
> nombre de la familia de implante— se dieron **inicialmente por inexistentes con una
> búsqueda estándar y aparecieron al repetirla en profundidad**. Esta cartera ya tiene esa
> lección registrada: tres afirmaciones dadas por improbables se corroboraron al
> comprobarlas, y la comprobación cuesta dos minutos. **Las ausencias de esta tabla son las
> que sobrevivieron a la segunda pasada**, no a la primera.

## Anexo C — Léxico de probabilidad y confianza

**Probabilidad.** `casi con certeza` ≥99 % · `muy probable` 80–95 % · `probable` 55–80 % ·
`posible` 40–60 % · `poco probable` 20–45 % · `muy poco probable` 5–20 % ·
`casi con certeza no` ≤1 %.

**Confianza** (en la base, no en la conclusión). `alta`: varias fuentes independientes o
medición propia con control. `moderada`: fuente sólida sin corroboración, o medición con
limitación declarada. `baja`: fuente única débil, o inferencia sobre material incompleto.

**Credibilidad de fuente** A–F, de «completamente fiable» a «no se puede juzgar».
**Credibilidad de información** 1–6, de «confirmada por otras fuentes» a «no se puede
juzgar».

> **Nota.** En este informe la probabilidad y la confianza divergen a propósito en `KJ-4`
> —probable con confianza moderada— porque la afirmación es sólida pero su base es única.
> Y en `KJ-6` convergen en lo alto porque es medición propia con control reproducible.

## Anexo C.1 — Ejemplos trabajados del léxico, para calibrar

El léxico sólo sirve si dos analistas lo aplican igual. Tres juicios de este informe,
explicados:

**`KJ-2` — «casi con certeza» para el pasado, «muy probable» para el presente.** La
afirmación de que la campaña de 2023 no podía alcanzar a Chile es ≥99 % porque es una
deducción sobre una medición propia: cero dispositivos de esa familia, criterio de selección
documentado. La afirmación de que la de 2026 sí puede es 80–95 %, más baja, porque añade un
eslabón inferencial —que la exposición basta para el alcance— que no está medido. **Dos
tramos de la misma frase con bandas distintas es lo correcto cuando uno es deducción y el
otro inferencia.**

**`KJ-7` — confianza alta y baja en la misma frase.** La cifra de 7.156 dispositivos tiene
confianza **alta**: es medición propia con control. Su significado tiene confianza **baja**:
no hay caso documentado de uso sobre esas familias. **Separar la confianza en el dato de la
confianza en su interpretación evita el error más común de un informe de exposición**, que
es dejar que la solidez de la medición contagie a la conclusión.

**`KJ-5` — «posible» con confianza baja, y por qué no se omite.** Un juicio con 40–60 % y
confianza baja parece no valer nada. Vale, porque su función no es afirmar sino **impedir
que otros juicios se apoyen en lo contrario**: al dejar abierta la continuidad entre 2023 y
2026, obliga a que `KJ-2` se sostenga en las dos hipótesis, y §O-12 demuestra que se
sostiene. **Un juicio incierto bien colocado es una restricción sobre el resto del informe.**

## Anexo D — Qué hacer cuando el aviso oficial retira sus propios indicadores

Éste es el método que este informe tuvo que improvisar, generalizado. Es nuevo en la
cartera: `CTI-2026-044` trató la **ausencia** de un indicador en un canal de telemetría, y
la nota de cartera sobre avisos oficiales trató indicadores oficiales **mal construidos**
—direcciones de red de distribución de contenido publicadas como si fueran del adversario—.
**Ninguno de los dos trata el caso en que el emisor oficial retira lo que él mismo
publicó**, que es distinto de los dos y más traicionero.

### D.1 Por qué es traicionero

Un indicador retirado por su emisor **no desaparece**. Queda en: recopilaciones de
terceros que lo ingirieron antes de la retirada; plataformas de intercambio que no
sincronizan retiradas; entradas de blog y resúmenes con fecha anterior; y conjuntos de
datos de entrenamiento. El resultado es que **el indicador sigue circulando con la
autoridad del emisor oficial, y sin su desmentido**.

Y produce un daño asimétrico. Un indicador caducado de dirección de red no suele generar
falsos positivos ruidosos: genera **silencio**, que se lee como ausencia de amenaza. El
defensor cree estar cubierto por una regla que no puede disparar.

### D.2 Los seis pasos

1. **Ir siempre a la página viva del aviso, nunca al PDF guardado.** Las agencias
   actualizan la página y conservan el PDF histórico. Quien trabaja del PDF trabaja de la
   versión que el emisor sustituyó.
2. **Buscar la declaración de retirada explícitamente.** La fórmula habitual es del tipo
   «los indicadores de la publicación inicial se han eliminado por estar obsoletos». Es una
   frase corta en medio de un documento largo y se pasa por alto.
3. **Comparar la versión viva con la histórica**, y **anotar qué se cayó**. Lo retirado es
   tan informativo como lo añadido: dice qué parte del expediente el emisor ya no sostiene.
4. **Marcar lo retirado como material prohibido, no como material ausente.** No basta con
   no usarlo: hay que dejarlo escrito para que un analista posterior no lo reintroduzca
   desde una recopilación de tercero. En esta cartera es una fila de tipo `artefacto` en el
   `Anexo A`.
5. **Reclasificar lo que queda del aviso.** Un aviso sin indicadores no es un aviso vacío:
   conserva criterio de acceso, victimología, efecto y mitigaciones. **Suele ser lo que más
   dura** — aquí, tres años después, las mitigaciones siguen siendo exactamente las
   correctas.
6. **Revisar si la propia cartera lo ingirió.** Si el aviso se usó antes de la retirada,
   hay indicadores propios que descender a `artefacto`. Se comprueba con `grep` sobre los
   agregados planos.

### D.3 La regla general que se extrae

**La vigencia de un indicador la declara su emisor, y el único sitio donde se puede leer esa
declaración es la fuente primaria viva.** Toda copia —recopilación, plataforma de
intercambio, informe de tercero, resumen— es una fotografía con fecha, y ninguna transmite
la retirada posterior.

Esto cierra una simetría con el hallazgo de `CTI-2026-044`:

| Caso | Lo que se observa | El error | La cartera |
|---|---|---|---|
| Telemetría viva | El indicador **desaparece** del canal | Leerlo como retirada del adversario | `CTI-2026-044` |
| Aviso oficial mal construido | El indicador **está** y es de un servicio legítimo | Ingerirlo y cortarse el servicio propio | Nota de avisos oficiales |
| **Aviso oficial retirado** | El indicador **está en copias y no en el original** | Usarlo creyendo que el emisor lo sostiene | **Este informe** |

Las tres se reducen a lo mismo, que es la frase que vale fuera de los tres casos: **el
estado de un indicador es un dato del emisor, no del indicador.**

### D.4 Apéndice: el control de medición por protocolo

Se adjunta aquí porque pertenece al mismo método —no fiarse de la forma del dato— y porque
cuesta tres consultas:

1. Medir un objeto ubicuo **sin filtro**, y comprobar que el orden de magnitud es creíble.
2. Medir el mismo objeto **con el filtro**, y comprobar que baja.
3. Medir el mismo objeto con un **valor de filtro imposible**, y comprobar que da **cero**.

Si el paso 3 no da cero, el filtro se está ignorando y **todas las cifras filtradas son la
cifra global**. Es el control que convirtió 618.083 en 323 (§X-1).

## Anexo D.5 — La prueba de cardinalidad: cuándo pertenecer a un conjunto significa algo

Generalización de §X-6 y de §O-7.2, para reutilizar. Responde a una pregunta que aparece
cada vez que se mide exposición: **¿cuántos de los nuestros cumplen la condición del
adversario, y eso es mucho o poco?**

### D.5.1 El error que corrige

La intuición dice que una tecnología muy extendida es más atacada, y por tanto que tener
5.928 cámaras expuestas es peor que tener 27 autómatas. **Para un adversario que selecciona
por barrido, es al revés**, y la razón es que el barrido se reparte entre todos los
candidatos del mundo, no entre los del país.

### D.5.2 El procedimiento, en cuatro pasos

1. **Medir el conjunto global de la familia**, no sólo el nacional. Es el denominador que
   decide todo y es el que casi nadie mira.
2. **Calcular el tiempo de recorrido completo** a una tasa de sondeo plausible. Si el
   conjunto global se recorre en menos de una hora, **pertenecer a él garantiza ser
   sondeado**, y la exposición equivale a la probabilidad de que la segunda condición
   —credencial, versión— se cumpla.
3. **Separar capacidad prevista de capacidad empleada.** Que un implante traiga módulo para
   una familia no es evidencia de que la operación la ataque. Exigir un caso documentado
   antes de contar esa familia como exposición real.
4. **Ponderar por consecuencia, no por recuento.** Un dispositivo que controla un proceso
   físico y su lógica de seguridad no es equivalente a uno que observa un pasillo.

### D.5.3 La regla

> **El riesgo de un dispositivo expuesto, ante un adversario que selecciona por barrido, es
> aproximadamente inversamente proporcional al tamaño mundial de su familia, y
> directamente proporcional a la consecuencia de su compromiso.** Un recuento nacional sin
> su denominador mundial y sin su factor de consecuencia no es una medida de riesgo: es una
> medida de inventario.

### D.5.4 Dónde se aplica fuera de este informe

A cualquier expediente que afirme «hay N dispositivos vulnerables en el país». Esta cartera
tiene al menos dos candidatos inmediatos —`CTI-2026-036` y `CTI-2026-029`, que describieron
condiciones técnicas sin medir la exposición regional (`I-8`)— y un precedente de método en
el `Anexo D` de `CTI-2026-051`, que usó cardinalidades como huella para otra cosa y del que
esta prueba es la contrapartida defensiva.

## Anexo D.6 — Lista de comprobación antes de publicar una cifra de exposición

Destilado de los errores cometidos **en este mismo informe**:

| # | Comprobación | Qué pasa si se omite | Dónde falló aquí |
|---|---|---|---|
| 1 | ¿Confirmé el protocolo, o sólo conté el puerto? | Inflación de 15 a 1.913 veces, **no corregible con un divisor** | §X-1.1 |
| 2 | ¿Validé el filtro con un valor imposible? | Todas las cifras «nacionales» pueden ser la cifra global | §X-1.2 |
| 3 | ¿Tengo el denominador mundial? | La cifra nacional no es interpretable | `Anexo D.5` |
| 4 | ¿Distingo capacidad prevista de capacidad empleada? | Se cuenta como exposición lo que es sólo un módulo del implante | `KJ-7`, §O-7.2 |
| 5 | ¿Ponderé por consecuencia? | Se prioriza la cifra grande sobre la peligrosa | §O-7.2 |
| 6 | ¿Fechó la medición? | Una cifra de exposición sin fecha no significa nada | `Anexo F.4` |
| 7 | ¿Declaré que es suelo y no total? | Se presenta la cobertura del sensor como el parque real | §3.4.2 |
| 8 | ¿Protegí a las víctimas contadas? | Se publica un directorio de objetivos vulnerables | `Anexo F`, `A.2` |

**La número 8 es la que más fácil se rompe y la de peor consecuencia.** Un censo de
exposición bien hecho **es** una lista de objetivos. Publicarlo con direcciones convierte un
informe defensivo en material ofensivo, y es la razón de que este expediente publique
recuentos y no direcciones.

## Anexo E — Marcos de referencia empleados

- **MITRE ATT&CK for ICS** para §T-2, con la advertencia de versión y la tarea `I-4`.
- **Pirámide del Dolor** (Bianco) para §T-3, aquí en su caso extremo: tres niveles a cero.
- **Escala de probabilidad y confianza** del `Anexo C`, común a toda la cartera.
- **Escala de prueba de ocho niveles** del `Anexo D` de `CTI-2026-048` para valorar
  reivindicaciones; el episodio de julio de 2026 no pasa del nivel bajo por reivindicación
  conjunta sin verificación.
- **`Anexo D` de `CTI-2026-036`** —adversario que no te tiene por objetivo— como armazón de
  §E-1; **`Anexo D` de `CTI-2026-034`** —plataformas que no son de nadie— para §T-5.2;
  **`Anexo D` de `CTI-2026-061`** —techo o suelo— para leer el 37 como suelo.

## Anexo F — Paquete legible por máquina y reproducción del censo

El censo de §E-3 se reproduce con cuatro consultas por familia contra un buscador de
dispositivos, **conjugando puerto con confirmación de protocolo** y filtrando por país.
El procedimiento completo, para que cualquiera lo repita sobre **su propio** país o su
propio rango:

1. Ejecutar el control de §X-1.2 **antes** de cualquier medición. Si la tercera consulta no
   devuelve cero, detenerse: el filtro no funciona.
2. Para cada familia, consultar el puerto conjugado con la etiqueta de sistema de control
   industrial, nunca el puerto solo.
3. Filtrar por código de país de dos letras.
4. Registrar la fecha de medición junto a la cifra. **Una cifra de exposición sin fecha no
   significa nada**, porque el parque cambia.
5. No autenticarse, no escribir, no consultar el dispositivo directamente. El censo se hace
   sobre el índice del buscador, no sobre los equipos.

**Sobre los datos de las víctimas.** No se publica el paquete de direcciones de los 363
dispositivos, ni censurado. Son organizaciones chilenas identificables y no han decidido
nada. Si cuantificar con más precisión exigiera catalogarlas, **se renuncia a la precisión**,
conforme a la regla de higiene de la cartera.

## Anexo F.1 — Procedimiento completo de reproducción del censo

Para que cualquiera lo repita sobre su propio país o su propio rango, sin este equipo y sin
estas claves.

**Paso 0 — El control, que es obligatorio.** Antes de cualquier medición, tres consultas:
un objeto ubicuo sin filtro, el mismo con filtro de país, y el mismo con un **código de país
inexistente**. Si la tercera no devuelve cero, **detenerse**: el filtro no discrimina y
todas las cifras siguientes serían la cifra global. Este paso detecta el error de §X-1 y
cuesta tres consultas.

**Paso 1 — Conjugar puerto con protocolo.** Nunca contar un puerto solo. La consulta debe
exigir **a la vez** el puerto y la confirmación de que el servicio detrás es el protocolo
industrial esperado. El factor entre una y otra forma va de 15 a 1.913 (§X-1.3).

**Paso 2 — Una consulta por familia y país.** Las cuatro familias de `A.1` más las seis de
§O-7.1. Registrar **el número y la fecha**, siempre juntos.

**Paso 3 — Obtener el denominador mundial** de cada familia. Sin él la cifra nacional no es
interpretable (`Anexo D.5`).

**Paso 4 — Calcular el tiempo de recorrido** del conjunto global a una tasa plausible, y
clasificar la familia como «recorrible en menos de una hora» o no. Decide la prioridad.

**Paso 5 — Ponderar por consecuencia.** Controlador de proceso con lógica de seguridad ≫
controlador de proceso ≫ encaminador ≫ cámara. El orden de prioridad defensiva sale de aquí
y **no del recuento** (§O-7.2).

**Lo que NO se hace, y es parte del procedimiento:**

- **No se consulta el dispositivo directamente.** El censo se hace sobre el índice de un
  buscador. Tocar un autómata ajeno —aunque sea sólo para leer su identidad— no es colección
  legítima para este equipo.
- **No se autentica contra nada.** Ni con credenciales de fábrica, ni para «comprobar si
  funcionan». Esa comprobación es el ataque, no la medición, y es la frontera entre `G-1` y
  un delito.
- **No se publican direcciones.** Ni censuradas, ni parcialmente. Un censo de exposición con
  direcciones es un directorio de objetivos (`Anexo D.6`, comprobación 8).
- **No se nombran organizaciones**, ni se infieren a partir del sector o la ciudad que el
  buscador atribuya a la dirección.

## Anexo F.2 — Paquete legible por máquina

El informe no distribuye indicadores de red porque no tiene ninguno utilizable (§A). Lo que
sí es reutilizable mecánicamente son **las cinco huellas de detección de `A.1`** y **las
ocho comprobaciones de `D.6`**, que se consumen como lista de verificación y no como lista
de bloqueo.

> **Recordatorio de higiene, por si este anexo se lee aislado.** Ninguna fila del `Anexo A`
> de este informe debe llegar a un cortafuegos. Las de `A.1` son condiciones a buscar **en
> la propia red**; las de `A.2` son falsos positivos declarados y material caducado
> consignado para que **no** se use. Los tipos `pattern`, `artefacto`, `herramienta` y
> `cartera` existen precisamente para que el constructor de la cartera los excluya de
> `ioc_ipv4.txt`, `ioc_url.txt` e `ioc_hash.txt`.

## Anexo G — Control de cambios

| Versión | Fecha | Qué juicio se movió | Autor |
|---|---|---|---|
| 1.0 | 2026-12-01 | Primera emisión. Establece `KJ-1` a `KJ-6`. **El juicio central es `KJ-2`**, que invierte la conclusión que la victimología sostendría por sí sola: el actor no tiene víctimas regionales y aun así la exposición chilena a su campaña vigente es de 37 dispositivos, frente a cero en la campaña anterior. Aporta **dos mediciones propias** fechadas —el censo de exposición y su control— y **un `Anexo D` nuevo**: qué hacer cuando el aviso oficial retira sus propios indicadores, que cierra el hueco que `CTI-2026-044` y la nota de avisos oficiales dejaban. Consigna el **sexto error de medición** de telemetría de tercero de la cartera. Declara `G-5`: **la cartera no tiene ningún expediente de nexo iraní en 51 informes**, laguna descubierta al construir éste —el grafo ya tenía tres nodos iraníes procedentes de un resumen de proveedor, no de un informe propio—. De los catorce identificadores ICS, trece validan contra ATT&CK v20.1 y **uno estaba revocado** —`T0812`, sustituido por `T1694.001`—, que la compuerta detectó porque comprueba la marca de revocación y no la existencia | Célula CTI |

## Anexo H — Realimentación del consumidor

Tres preguntas cuya respuesta cambiaría este informe, por orden de valor:

1. **¿Cuántos autómatas expuestos tiene usted, por fabricante y protocolo?** Si la respuesta
   es cero, este informe no le aplica y es una buena noticia verificada. Si no lo es, el
   número es su exposición a `KJ-1` y no hace falta esperar a una víctima regional.
2. **¿Tiene copia de referencia de la lógica de sus controladores?** Sin ella no hay `H-3`
   ni `D2`, que son la detección de mayor valor del informe. Es un requisito de ingeniería
   que la seguridad no suele presupuestar.
3. **¿Ha ingerido su detección los indicadores de `AA23-335A`?** Si es así, hay reglas que
   no pueden disparar y que figuran como cobertura. Es `KJ-3`.

Se agradece especialmente la corrección de `G-1`: cualquier dato sobre si los dispositivos
expuestos de la región conservan credenciales de fábrica convertiría el juicio de alcance
en un juicio de vulnerabilidad.
