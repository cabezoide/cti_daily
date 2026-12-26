---
tlp: "TLP:CLEAR"
pap: "PAP:AMBER"
id: "CTI-2026-014"
version: "1.10"
tipo: "Perfil de operación de extorsión"
foco_regional: "Chile con ONCE víctimas medidas, una de ellas generación eléctrica · Latinoamérica"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
actor: "TheGentlemen · Storm-2697"
fecha: "2026-09-15"
caduca: "2027-02-01"
autor: "Célula CTI"
distribucion: "**Actualizado el 2026-12-26 (v1.10): las dos fechas de caza que este informe daba, el 25-11 y el 02-12-2026, se retiran.** Eran los días en que el grupo publicó, no los días en que entró. Se añaden `KJ-20`, `KJ-21` y §E-2.7, con la tanda de 61 reclamaciones del 25-12-2026: dos bancos provinciales argentinos del mismo grupo controlante que un tercero reclamado el 04-12, ninguno confirmado y sin nombrar aquí. **Caducidad NO extendida.** Actualizado el 2026-12-21 (v1.9) con una corrección que esta cartera se hace a sí misma: la cadencia de las tandas de este actor no es suya, sino del recolector. El intervalo entre entradas consecutivas dentro de una tanda es una constante de **20,8 a 21,0 segundos** repetida en doce tandas de tamaños entre 13 y 50 entradas, con desviación típica de hasta **0,12 segundos sobre 22 entradas**, de modo que los «nueve minutos y dos segundos» de `KJ-11` y los «catorce minutos y cuarenta y cinco segundos» de `KJ-14` son el número de entradas multiplicado por el paso de escritura del observador. Se **modifican** `KJ-11` y `KJ-14` —cae la cifra de ritmo, se mantienen el volumen y la fecha de ataque común— y se añaden `KJ-17`, `KJ-18`, `KJ-19` y la sección §E-2.6 con la tercera tanda masiva, la del **17-12-2026**: **31 entradas**, entre ellas **Vale** (Brasil, minería) y **Cemex** (México, cemento), ninguna confirmada por su organización. Se mide además de dónde salen las descripciones de sus víctimas: **635 de sus 1.185 entradas del censo de 2026 (53,6 %) llevan un enlace a un agregador comercial de datos de empresa**, y 635 de las 647 que lo llevan en todo el censo son suyas. **Caducidad NO extendida:** la revalidación técnica sigue siendo la del 01-12-2026. Actualizado el 2026-12-06 (v1.8) con la SEGUNDA tanda masiva en cinco días —**44 reclamaciones en catorce minutos y cuarenta y cinco segundos el 04-12-2026**, veinticuatro países y nueve latinoamericanas, con 33 de las 44 declarando el mismo 02-12-2026 como fecha de ataque— y, sobre todo, con la **corrección del recuento chileno en las dos direcciones**. El censo etiquetaba nueve víctimas chilenas: una de ellas se describe a sí misma como empresa colombiana de Dosquebradas, y en cambio **dos organizaciones chilenas estaban escondidas bajo etiqueta de México y de Alemania**. Una de las dos es **una generadora eléctrica de unos 260 MW**, y el Coordinador Eléctrico Nacional registró el 27-08-2026 la indisponibilidad de dos centrales térmicas en Los Vilos por «pérdida de supervisión y telecontrol» a causa de ataque cibernético, comunicada por un centro de control cuyo nombre coincide con el de la empresa reclamada; **ninguna fuente une las dos cosas y este informe tampoco las une**. El recuento chileno pasa de 9 a 11, y la reclamación chilena nueva de la tanda es un despacho contable de Providencia. Se añaden `KJ-14`, `KJ-15`, `KJ-16`, §E-2.5, §O-6.2 y la hipótesis de caza `H-15`. **Caducidad NO extendida:** la revalidación técnica sigue siendo la del 01-12-2026. Revalidado el 2026-12-01 (v1.7): el cifrador autopropagante en Go queda confirmado por el análisis de un fabricante de mayo de 2026, no se ha identificado capacidad de día cero —lo que hace del parcheo una medida eficaz contra este actor—, y se añaden el alias GOLD SHERWOOD y la suite GentleKiller (§O-2.2, KJ-12). Caducidad extendida a 2027-02-01 con revalidación PARCIAL declarada. Actualizado el 2026-12-01 con la campaña en tanda del 30-11-2026 —27 reclamaciones en nueve minutos, catorce países y cinco latinoamericanas, corroborada de forma independiente por una segunda fuente que describe 37 en menos de 48 horas— y con el delta de victimología: 1.066 víctimas de 2026 y 132 latinoamericanas (§E-2.4, `KJ-11`). Actualizado el 2026-11-19 con medición propia de victimología (§E-2.3: 1.020 víctimas reclamadas en 2026 y 129 latinoamericanas, 9 de ellas chilenas) y con las dos reivindicaciones de alto perfil del mes (§E-2.2): la de NVIDIA, listada sin prueba y negada por la compañía, y la de DirecTV, que no aparece en ninguna fuente. Reclasificado a TLP:CLEAR el 2026-11-16 por decisión del emisor. Elaborado sin telemetría propia ni datos de cliente: no contiene información identificable de la organización emisora ni de terceros. Difusión libre, conservando la atribución de las fuentes y las salvedades metodológicas del informe. Se mantiene PAP:AMBER: los indicadores del Anexo A llevan acción permitida individual y no deben cargarse en bloqueo automático sin verificación previa contra telemetría propia."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-014
## TheGentlemen: RaaS de alto volumen con cifrador auto-propagante y acceso por borde de red
### Once víctimas chilenas una vez corregido el campo de país del censo, y una de ellas genera electricidad

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-014` |
| Versión / fecha | `1.10` — 2026-12-26 |
| Tipo de producto | Perfil de operación de extorsión |
| Niveles cubiertos | Estratégico · Operacional · Táctico · Técnico |
| Foco regional | Chile · Latinoamérica |
| Marcado de difusión | `TLP:CLEAR` · `PAP:AMBER` |
| Ventana de observación | 2025-07-17 → 2026-09-15 |
| Base de colección | 17 fuentes externas todo-fuente (OSINT, TECHINT de proveedor, CLOSINT derivado de filtración adversaria, CERT nacional). **Sin telemetría propia incorporada** |
| Caducidad / revisión | 2027-02-01, o antes si se confirma rebranding |
| Productos relacionados | — (emisión inicial) |
| Paquete legible por máquina | Pendiente de generar (véase §14) |

<!-- cti:note type="warn" -->

> **Limitación estructural de este producto.** Se ha elaborado exclusivamente con
> fuentes abiertas y de proveedor. No incorpora telemetría de la organización, por
> lo que **la sección de exposición propia (§Operacional-4) está sin rellenar** y
> los juicios sobre riesgo para nosotros son condicionales, no evaluados.

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** TheGentlemen es, a la fecha de este informe, **la segunda operación de
ransomware-como-servicio más activa del mundo por volumen de víctimas
publicadas**, solo por detrás de Qilin, con ~868 víctimas reivindicadas en 12
meses. Valoramos **casi con certeza (95–99 %)** que siga operativa durante los
próximos seis meses en ausencia de acción policial.
**Confianza: alta.** *Base:* concordancia de cinco fuentes independientes (A-2 a C-2) sobre la tendencia, pese a discrepancias en las cifras absolutas.

**KJ-2.** El vector de acceso inicial dominante es **el borde de red: appliances
Fortinet sin parchear (CVE-2024-55591) y portales VPN/SSL sin MFA**. El grupo
mantiene un inventario de aproximadamente **14.700 dispositivos FortiGate ya
comprometidos** que distribuye a sus afiliados. Valoramos **muy probable
(80–95 %)** que una intrusión de este actor contra nosotros comenzara por esa vía.
**Confianza: alta.** *Base:* coincidencia de Unit 42, Sophos, Group-IB y Halcyon.

**KJ-3.** El cifrador **se auto-propaga sin intervención del operador**: con unas
credenciales de dominio válidas, un solo host comprometido intenta 21 operaciones
de ejecución remota contra cada máquina alcanzable. Esto está **confirmado por
análisis de binario**. Valoramos **casi con certeza** *(≥99 %)* el mecanismo
descrito, por estar verificado en el binario. **Confianza: alta.**
*Implicación de doctrina:* la premisa clásica de contención —"aislar el host
paciente cero y luego investigar"— **no es válida contra este actor**. La ventana
de contención efectiva se mide en minutos.

**KJ-4.** La **mediana de permanencia entre acceso inicial y cifrado es de
aproximadamente 2 días**, con casos observados por debajo de 24 horas. Valoramos
**probable (55–80 %)** que un proceso de respuesta que dependa de escalado manual
en horario laboral llegue tarde.
**Confianza: moderada.** *Base:* Sophos (A-2, telemetría de IR propia); una fuente secundaria discrepa al alza (3–5 días).

**KJ-5.** La filtración de su infraestructura interna del **4 de mayo de 2026 no
ha degradado su operación** —el volumen de víctimas siguió creciendo después—.
Valoramos **probable (55–80 %)** un rebranding o pivote de infraestructura en los
próximos 6–12 meses, lo que **invalidará los indicadores técnicos de este informe
pero no sus TTP**.
**Confianza: moderada.** *Base:* precedente de LockBit y ALPHV; razonamiento por analogía, no por observación directa.

**KJ-6.** Las cifras públicas **subestiman el volumen real de víctimas en torno a
un 54 %**: un servidor C2 incautado apuntaba a más de 1.570 víctimas frente a las
**1.020 publicadas en el sitio de filtración a 19-11-2026** —la cifra original de
este juicio eran ~868 y un 45 %, medida en septiembre—. **Y en la versión 1.4 el
dato gana corroboración**: la ficha del propio rastreador que medimos recoge por
su cuenta que **un servidor de mando y control comprometido en 2026 reveló más de
1.570 víctimas vinculadas**, lo que convierte la fuente única original en dos
fuentes concordantes sobre la misma cifra. Valoramos **muy probable**
*(80–95 %)* que las cifras públicas subestimen el volumen real, y **casi con
certeza** *(≥99 %)* los dos recuentos de partida.
**Confianza: elevada de baja a MODERADA en la versión 1.4**, por la concordancia de dos fuentes sobre la cifra de 1.570 y porque el denominador es ahora medición propia. *Base:* la fuente original más la ficha del rastreador. **Sigue sin confirmación independiente del contenido de ese servidor**, y el juicio es sobre un recuento ajeno, no sobre brechas verificadas.

**KJ-7.** **TheGentlemen opera en Latinoamérica con víctimas confirmadas en al
menos doce países, Chile incluido**, donde reivindicó el ataque a un organismo
público en febrero de 2026. El contexto agrava el juicio: **Chile atraviesa el
peor momento de ransomware de su historia registrada** —agosto de 2026 marcó el
máximo histórico mensual de víctimas y los ocho primeros meses de 2026 ya superan
cualquier año completo anterior—. Valoramos **muy probable (80–95 %)** que la
presión sobre organizaciones chilenas se mantenga o aumente en el próximo
trimestre.
**Confianza: alta.** *Base:* monitorización de CronUp (ATRc®) y alerta oficial del CSIRT Nacional/ANCI, corroboradas por ESET y a3sec.

**Qué cambiaría estos juicios:** (a) una detención o incautación de
infraestructura confirmada por autoridades; (b) la aparición de un cifrador con
un esquema criptográfico distinto bajo la misma marca —indicaría cambio de
desarrollador—; (c) observación de acceso inicial por phishing masivo, que
contradiría el modelo actual centrado en borde de red.

**KJ-8.** **Las dos reivindicaciones de alto perfil de noviembre de 2026 no están al mismo nivel, y ninguna de las dos es una brecha confirmada.** El **18 de noviembre de 2026** el grupo añadió a **NVIDIA** a su sitio de filtración con una cuenta atrás de unas 234 horas —vencimiento el 28 de noviembre— **sin publicar ni un fichero de muestra, ni un documento, ni una cifra de rescate**; y la compañía declaró que **no ha encontrado indicio de que sus sistemas o redes se vieran afectados**, añadiendo que investiga **un incidente separado que podría haber afectado a uno de sus proveedores de servicios**. De **DirecTV**, en cambio, **no hay ninguna fuente**: no aparece en el sitio de filtración según la cobertura localizada, ni en los rastreadores, ni en prensa especializada. Valoramos **casi con certeza** *(≥99 %)* que el listado de NVIDIA exista, **poco probable** *(20–45 %)* que corresponda a un compromiso directo de esa compañía, y **muy poco probable** *(5–20 %)* que la reivindicación sobre DirecTV exista como tal. **Confianza: alta para los hechos del listado; moderada para la lectura del alcance.** *Base:* fuentes 23 a 26, más la declaración de la propia compañía. **Y el dato que más pesa en el juicio es del historial del propio actor**: una de las fuentes señala que **el grupo ha exagerado reivindicaciones y ha identificado mal a organizaciones objetivo con anterioridad**. §E-2.2 desarrolla la lectura y qué hacer con ella.

**KJ-9.** **Medición propia del 19-11-2026: es el actor de mayor dispersión geográfica de toda la cartera —90 países— y el segundo de mayor exposición regional, con 129 víctimas latinoamericanas y nueve chilenas.** Sobre **1.020 víctimas reclamadas en 2026**, el reparto latinoamericano es: **Brasil 36**, México 24, Argentina 18, Colombia 11, **Chile 9**, Perú 8, Ecuador 5, Venezuela 4, Puerto Rico 4, Belice 3, Paraguay 2, y una cada uno en Bolivia, Nicaragua, Guatemala, Panamá y República Dominicana — **dieciséis países de la región**. Y **46 de sus registros llevan referencia de prensa**. Valoramos **casi con certeza** *(≥99 %)* las cifras, con la salvedad de que son reclamaciones y no brechas verificadas. **Confianza: alta para el recuento.** *Y la comparación que importa, sobre los mismos datos y el mismo día:* **Qilin tiene 20 víctimas chilenas frente a nuestras 9**, de modo que **en exposición chilena este actor es el segundo y no el primero**; pero **en número de países de la región alcanzados —dieciséis— no tiene rival**. *Consecuencia:* para una organización con operación multinacional en la región, **es el actor con más probabilidad de alcanzar alguna de sus filiales** (§E-2.3).

**KJ-10.** **Su inventario de capacidades publicado tiene 55 técnicas en 13 tácticas, y añade tres elementos que el informe original no recogía y que cambian una hipótesis de caza.** El primero: **una cadena completa de relevo de NTLM** —`PetitPotam`, `ntlmrelayx`, `RelayKing`, `Responder`— que es un camino a administración de dominio **sin explotar ninguna vulnerabilidad de software**. El segundo: **`Velociraptor`, una herramienta legítima de respuesta a incidentes y análisis forense**, usada ofensivamente, lo que significa que **su presencia en un servidor puede parecer trabajo del propio equipo de seguridad**. El tercero: **`Censys` y `Shodan`** como herramientas de reconocimiento, es decir, **servicios de escaneo de Internet usados para elegir objetivo antes de tocarlos**. Valoramos **casi con certeza** *(≥99 %)* el contenido del inventario **como dato
publicado** —y **no lo verificamos**—, y **probable** *(55–80 %)* que las tres
capacidades nuevas estén en uso real. **Confianza: alta para el registro, baja
para el uso.** *Consecuencia:* se añade la hipótesis de caza `H-13` (`T-4`) sobre relevo de NTLM, y una advertencia operativa: **`Velociraptor` en un servidor que no esté en el inventario de respuesta a incidentes es una anomalía, no una tranquilidad.**

**KJ-11 (modificado en v1.9; RETIRADA en v1.10 la lectura de la fecha común).** *El 25-11-2026 es el día en que el grupo publicó estas entradas, no el día en que entró (`KJ-20`). Siguen en pie el recuento, los países y los sectores; no usar esa fecha para cazar.* **Veintisiete reclamaciones suyas aparecieron juntas el 30-11-2026 —catorce países y cinco latinoamericanas, con 23 de las 27 declarando el mismo día de ataque—, y una segunda fuente independiente describe la misma campaña como 37 víctimas en menos de 48 horas.** La tanda apareció ante el recolector entre las **08:18:23 y las 08:27:25 UTC**; **la versión 1.6 leyó esos nueve minutos y dos segundos como ritmo de publicación del actor y era una lectura equivocada**: son 26 intervalos de 20,9 segundos, el paso con que el recolector escribe las entradas de este sitio, y `KJ-17` lo mide. Lo que sobrevive de la ventana es que **las 27 eran nuevas para el observador en el mismo recorrido**, no a qué velocidad las publicó el adversario. Con con **27 de 27 con dominio** y **0 de 27 con captura de pantalla**; veintitrés de las veintisiete declaran **la misma fecha de ataque, el 25-11-2026**. Doce días antes hubo otra tanda menor: **13 entradas en cuatro minutos**, once de ellas con desplazamiento de un día. Valoramos **muy probable** *(80–95 %)* que las veintitrés con fecha común correspondan a **una campaña de explotación comprimida en el tiempo y no a veintitrés intrusiones independientes**, y la razón de que no sea mera especulación sobre el campo de fecha es doble: **este actor es el segundo que menos rellena ese campo de toda la cartera** —coincidencia del 39,5 % sobre 1.066 registros, frente al 92,4 % de Qilin (`CTI-2026-046` §O-3.2)—, de modo que cuando declara una fecha suele estar declarando algo; y **un tercero observó la misma compresión temporal de forma independiente**. **Confianza: moderada** — la compresión está corroborada por dos fuentes, pero **ninguna fuente identifica la vía de acceso de la campaña**, y sin eso no podemos distinguir una explotación masiva de un lote de accesos comprado (`O-7`, `H-14`). *Consecuencia operativa:* si fue explotación masiva de un dispositivo de borde —la vía que `KJ-2` ya documenta para este actor—, **el 25-11-2026 es una fecha de caza concreta** y las organizaciones de la región con el mismo producto perimetral deben revisar ese día en sus registros (§E-2.4).

**KJ-12 (nuevo en v1.7).** **Explota vulnerabilidades conocidas con exploits públicos y no se le ha identificado capacidad de día cero, y ése es el juicio más útil de esta revalidación porque convierte el parcheo en una medida eficaz contra este actor.** Las intrusiones observadas por fuentes de proveedor usan **vulnerabilidades ya publicadas con prueba de concepto disponible**, y ninguna fuente le atribuye un día cero. Valoramos **probable** *(55–80 %)* que no disponga de capacidad de día cero propia. **Confianza: moderada, y conviene ser explícito sobre por qué: esto es una ausencia de evidencia, no una evidencia de ausencia.** Un día cero empleado con discreción contra pocas víctimas no aparecería en la literatura. *Consecuencia operativa, que es la contraria a la de `CTI-2026-015` `KJ-3`:* **contra este actor la ventana de parcheo es la defensa**, porque todo lo que explota tuvo antes un boletín. Lo que no protege es llegar tarde: `KJ-2` documenta su velocidad entre la publicación del exploit y su uso.

**KJ-13 (nuevo en v1.7).** **El cifrador autopropagante, que es el juicio central de este informe, queda confirmado por el análisis de un fabricante, y el inventario del operador incluye una suite de neutralización de EDR como servicio a los afiliados.** Un análisis de **mayo de 2026** titulado explícitamente «disección de un cifrador autopropagante en Go» documenta un **cifrador en Go para Windows con XChaCha20 y mecanismos de clave basados en Curve25519**, su **módulo de autopropagación** y sus indicadores; el alcance declarado cubre **Windows, Linux, almacenamiento conectado en red y BSD, con un motor de cifrado separado para VMware ESXi**. Y el operador mantiene **`GentleKiller`, una suite centralizada de neutralización de productos de detección** que ofrece a sus afiliados, junto con **un fondo compartido de dispositivos FortiGate comprometidos y credenciales de VPN validadas**. Valoramos **casi con certeza** *(≥99 %)* la existencia y las características del cifrador, por análisis de binario de un fabricante. **Confianza: alta para el cifrador; moderada para `GentleKiller` y el fondo de accesos**, que son descripciones de proveedor sin muestra publicada. *Consecuencia, y es la que reordena la respuesta:* **el servicio que el operador vende no es el cifrador, es el conjunto** —autopropagación, matador de EDR y accesos ya validados—, de modo que **un afiliado poco hábil obtiene aquí un resultado que no sabría construir**, que es exactamente el riesgo que `CTI-2026-016` `KJ-2` describe para otra marca.


---

**KJ-14 (modificado en v1.9; RETIRADA en v1.10 la lectura de la fecha común).** *El 02-12-2026 es también un día de publicación (`KJ-20`). Siguen en pie el recuento y los países; no usar esa fecha para cazar.* **Cuarenta y cuatro reclamaciones suyas aparecieron juntas el 04-12-2026, su segunda tanda masiva en cinco días, y 33 de las 44 declaran el mismo día de ataque.** La tanda apareció entre las **19:23:59 y las 19:38:44 UTC** del 04-12-2026; **la coincidencia de ritmo con la tanda del 30-11 —0,050 entradas por segundo en las dos— que la versión 1.8 presentó como hallazgo no dice nada del actor**, porque 0,050 entradas por segundo es 1/20,6 s y 20,6 s es el paso de escritura del recolector (`KJ-17`). Con con **24 países** y **nueve latinoamericanas**: Brasil 3, México 3, Argentina 2 y **una chilena**. **Treinta y tres de las 44 declaran el 02-12-2026 como fecha de ataque**, el mismo patrón de fecha común que `KJ-11` midió para el 25-11-2026. Valoramos **casi con certeza** *(≥99 %)* las cifras de la tanda, que son medición propia sobre el histórico por grupo, y **muy probable** *(80–95 %)* que las 33 con fecha común correspondan a una campaña comprimida y no a 33 intrusiones independientes, por la misma razón que `KJ-11`: este actor rellena el campo de fecha de forma informativa. **Confianza: alta para el recuento, moderada para la lectura de la fecha** — ninguna fuente ha identificado todavía la vía de acceso de esta tanda, igual que con la anterior. *Base:* §E-2.5, medición propia del 06-12-2026. *Consecuencia operativa:* **el 02-12-2026 es una segunda fecha de caza concreta**, y la cadencia de dos tandas masivas en cinco días dice que la ventana entre campañas de este actor se ha acortado (`H-15`).

**KJ-15 (nuevo en v1.8).** **Tiene once víctimas chilenas y no nueve, y el error no era de más sino de menos: dos organizaciones chilenas estaban archivadas bajo etiqueta de México y de Alemania.** El censo etiqueta como chilenas **diez** entradas con fecha de ataque en 2026, de las que **una no lo es** —`encisoltda.com`, que su propia descripción presenta como *«a trusted Colombian company»* de Dosquebradas—. Y en sentido contrario, dos entradas que el censo **no** etiqueta de Chile describen organizaciones chilenas: **`espinos.energy`, etiquetada de México**, descrita como *«a Chilean power generation company operating under the Potencia Chile brand»* con unos **260 MW instalados**; y **`verbux.com`, etiquetada de Alemania**, descrita como empresa chilena de servicios informáticos de Providencia, Santiago, con un dominio `.cl` que el propio censo no usó. El recuento corregido es **once**. Valoramos **casi con certeza** *(≥99 %)* las tres reasignaciones, porque cada una se lee en la descripción de su propia entrada y dos de las tres se confirman por el dominio, y **no evaluada** la veracidad de cualquiera de las once reclamaciones. **Confianza: alta para la nacionalidad, ninguna para el hecho.** *Base:* §E-2.5 y §O-6.2, medición propia del 06-12-2026. *Consecuencia:* la comparación con Qilin que §E-2.3 establece **se estrecha pero no se invierte** —once frente a veintiuna—, y la lección de método es que **un filtro por país sobre este censo pierde víctimas nacionales además de inventarlas**, de modo que las dos direcciones del defecto hay que medirlas por separado.

**KJ-16 (nuevo en v1.8).** **Una de sus once víctimas chilenas es una generadora eléctrica, y el operador del sistema registró en esas fechas la pérdida de telecontrol de dos centrales térmicas; nadie ha unido las dos cosas y este informe no las une.** Este actor reclamó `espinos.energy` el **26-08-2026**, y un tercero de inteligencia la identifica como energética chilena ese mismo día. Por separado, una publicación sectorial que revisó 360 de los 365 informes diarios del **Coordinador Eléctrico Nacional** del año documenta que el **27-08-2026 a las 21:30** las centrales térmicas **Olivos y Espinos, en Los Vilos (Coquimbo)**, quedaron indisponibles para despacho por **«pérdida de supervisión y telecontrol»** y con causa comunicada **«a causa de ataque cibernético»**, declarada por el centro de control rotulado **«Espinos (Potencia)»**. La misma revisión registra ese año **un solo otro episodio** atribuido a ciberataque en los informes diarios: un parque solar de 103 MW y su batería de 98 MW / 312 MWh, desconectados desde el **27-08-2026 a las 13:10** y todavía al **0 % de disponibilidad dos meses después**, más un transformador de 220/23 kV desconectado a la misma hora. Valoramos **casi con certeza** *(≥99 %)* que los registros de indisponibilidad existen y dicen lo que dicen, y **probable** *(55–80 %)* que la empresa reclamada y el centro de control que declaró la pérdida de telecontrol sean la misma, por coincidencia de nombre de central, de localidad y de fecha. **No evaluada** cualquier relación causal entre la reclamación de este actor y la indisponibilidad: **la fuente sectorial no atribuye el incidente a ningún grupo y dice expresamente que no consta comunicación pública sobre su origen**, y el episodio del parque solar no está atribuido a nadie. **Confianza: alta para los registros, moderada para la identidad de la empresa, ninguna para la causalidad.** *Base:* §O-6.2. *Consecuencia:* **es el primer caso de esta cartera en que una reclamación de extorsión contra una organización chilena coincide en nombre, lugar y semana con una pérdida de telecontrol registrada por el operador del sistema eléctrico**, y la brecha que lo cierra o lo descarta es documental y está nombrada en `G-12`: pedir al Coordinador las dos solicitudes de desconexión de curso forzoso citadas.

**KJ-17 (nuevo en v1.9).** *Donde este juicio deja en pie la «fecha de ataque común», léase `KJ-20`: es fecha de publicación.* **La cadencia de sus tandas no es suya: es el paso de escritura del recolector multiplicado por el número de entradas, y eso retira la cifra de ritmo de `KJ-11` y de `KJ-14` sin tocar el volumen ni la fecha de ataque común.** El intervalo entre entradas consecutivas dentro de una tanda de este actor es **una constante de 20,8 a 21,0 segundos** desde mediados de junio de 2026, repetida en **doce tandas de tamaños entre 13 y 50 entradas**, con desviación típica de **0,12 segundos sobre 22 entradas** en el caso más extremo y por debajo de medio segundo en seis de ellas. Las ventanas que este informe publicó como hallazgo son exactamente ese producto: **26 intervalos de 20,9 segundos son los nueve minutos y dos segundos de la tanda de 27**, y **43 intervalos de 20,6 segundos son los catorce minutos y cuarenta y cinco segundos de la tanda de 44**. La constante **no distingue a este actor, distingue al sitio que se recorre**: vale unos 36 segundos para `clop`, unos 34 para `safepay` en ocho tandas repartidas por ocho meses, unos 37 para `krybit`, unos 19 para `incransom`; y **cambia para este mismo actor a lo largo del año** —de 43 a 56 segundos en enero y febrero, a 13 segundos en mayo, a 21 desde mediados de junio—, que es un cambio de configuración del observador y no de conducta del adversario. Sobre los **156 racimos de ocho o más entradas** del censo de 2026, **127 (81,4 %)** tienen intervalo mediano entre 12 y 40 segundos y **39 tienen desviación típica por debajo de un segundo**. Valoramos **casi con certeza** *(≥99 %)* que la ventana observada mide el paso de escritura del recolector y no el ritmo de publicación del adversario, y **casi con certeza** *(≥99 %)* las constantes medidas. **Confianza: alta**, y la razón de que lo sea es que hay corroboración externa que no depende de nuestros datos: un tercero que cubrió la tanda del 17-12-2026 advierte expresamente que esa ventana **es cuándo el rastreador las capturó y no cuándo el grupo las publicó**, y sitúa la mayoría de las publicaciones **dos días antes, repartidas a lo largo de unas cuatro horas**. *Base:* §E-2.6, medición propia del 21-12-2026 sobre el censo completo. *Consecuencia, y es doble.* Para este informe: **lo único que sobrevive de una ventana de tanda es que esas entradas eran nuevas para el observador en el mismo recorrido**, lo que acota por arriba cuándo aparecieron en el sitio y nada más; el volumen por día y la fecha de ataque común siguen en pie porque **no se apoyan en este campo**. Para la cartera: **toda cifra de «N entradas en M minutos» hay que dividirla por N antes de citarla**, y si el cociente cae en la banda de 12 a 40 segundos no es una medida del adversario — esta cartera la publicó en `CTI-2026-046`, `CTI-2026-053`, `CTI-2026-069` y `CTI-2026-072`, y en `CTI-2026-069` ya se había escrito la sospecha sin medirla.

**KJ-18 (nuevo en v1.9).** **Las descripciones de sus víctimas no salen del material robado: la mayoría sale de un agregador comercial de datos de empresa, y eso rebaja lo que una ficha rica puede probar.** **635 de sus 1.185 entradas del censo de 2026 —el 53,6 %— llevan en la descripción un enlace a ZoomInfo**, un servicio comercial de perfiles de empresa, y la cifra de facturación con que encabeza sus fichas de alto perfil procede de ahí. El control que hace del dato una propiedad del actor y no del recolector es el reparto: **de las 647 entradas que llevan ese enlace en todo el censo de 2026, 635 son suyas**, el 98,1 %, frente a cinco de `incransom`, cuatro de `exitium` y tres de `beast`; si lo añadiera el recolector estaría repartido. Y **la práctica se abandona en octubre**: del 56 al 92 % mensual entre enero y septiembre, baja al 25,2 % en octubre, al 1,8 % en noviembre y al 5,9 % en diciembre, mientras el encabezado de facturación persiste. Valoramos **casi con certeza** *(≥99 %)* el recuento y el reparto, y **muy probable** *(80–95 %)* que la descripción se componga antes de verificar nada de lo exfiltrado, por estar tomada de una fuente pública ajena a la víctima. **Confianza: alta para la medición; moderada para la lectura.** *Base:* §E-2.6. *Consecuencia:* una ficha detallada de este actor **no es evidencia de posesión de datos**, sino de haber consultado un directorio de empresas, lo que concuerda con lo que `KJ-8` ya estableció por otra vía —el listado de NVIDIA, negado por la compañía y sin un solo fichero de muestra— y con que **0 de las 31 entradas de la tanda del 17-12-2026 traigan captura de pantalla**.

**KJ-19 (nuevo en v1.9).** **Su tercera tanda masiva, la del 17-12-2026, reclama a las dos mayores industrias pesadas de la región —una minera brasileña y una cementera mexicana— y ninguna de las dos lo ha confirmado ni lo ha negado.** Treinta y una entradas aparecieron juntas, **30 de 31 con dominio, 0 de 31 con captura de pantalla y 1 de 31 con referencia de prensa**, con las fechas de ataque declaradas **repartidas entre el 11 y el 16 de diciembre** y una entrada que declara enero de 2025. Entre ellas, dos de países prioritarios: **Vale** —Brasil, minería, con 671.938 ficheros y 1,1 TB reclamados— y **Cemex** —México, cemento, con 3,9 millones de ficheros reclamados—; la tanda incluye además a Intel, a un embotellador independiente de Coca-Cola en Florida, a Digital Realty y a otras siete empresas con facturación declarada por encima de los mil millones de dólares. **Cuatro fuentes secundarias cubren la tanda y ninguna encuentra declaración de ninguna de las empresas nombradas**, ni comunicado, ni presentación regulatoria; es silencio y no negativa. Valoramos **casi con certeza** *(≥99 %)* que los listados existen y dicen lo que dicen, y **no evaluada** la veracidad de cualquiera de las 31 reclamaciones. **Confianza: alta para los listados, ninguna para los hechos.** *Base:* §E-2.6. *Consecuencia, y conviene decirla entera:* este es el tercer lote consecutivo en que el actor presenta cifras de volumen sin publicar una sola muestra, y a la vez **el patrón de la fecha de ataque común que `KJ-11` y `KJ-14` midieron no se repite aquí** —el día más frecuente reúne 11 de 31 frente a 23 de 27 y 33 de 44—, de modo que **la lectura de campaña comprimida no se transfiere a esta tanda** y tampoco se sostiene ya para las dos anteriores: `KJ-20` retira las fechas de caza de noviembre y del 2 de diciembre.

**KJ-20 (nuevo en v1.10).** **Publica sus reclamaciones en sesiones seguidas de una a tres horas, y el campo que el censo llama «fecha de ataque» registra esas sesiones, no las intrusiones.** Las horas de ese campo van en fila, a pocos minutos una de otra: 28 entradas entre las 22:47 del 17-12 y la 01:10 del 18-12, y 22 entradas entre las 20:42 y las 23:18 del 22-12, siempre UTC. Las tandas de `KJ-11` y `KJ-14` tienen la misma forma. Valoramos **muy probable** *(80–95 %)* que el campo sea la hora de publicación. **Confianza: moderada.** *Base:* medición propia del 26-12-2026 sobre cuatro tandas (§E-2.7); un observador independiente detectó una entrada del 04-12 a las 09:48 UTC, 74 minutos después de la hora del campo y casi diez horas antes de que la recogiera nuestro censo. *Consecuencia:* **el día de la intrusión no se conoce en ninguna tanda.** `H-14` y `H-15` quedan retiradas: quien revisó sólo esos días y no encontró nada no puede darse por limpio.

**KJ-21 (nuevo en v1.10).** **Ha reclamado en catorce días tres bancos provinciales argentinos que comparten grupo controlante.** El primero apareció el 04-12-2026 y los otros dos se publicaron el 18-12 con tres minutos de diferencia. Valoramos **probable** *(55–80 %)* que los tres procedan de un mismo acceso, sea del grupo o de un proveedor común. **Confianza: baja.** *Base:* las propias fichas del actor, dos de las cuales nombran al mismo controlante, y un análisis de tercero que los agrupa; ningún banco ha confirmado ni desmentido, y no hay muestras. *Consecuencia:* una entidad que comparta servicios, proveedor o dominio de confianza con otra ya reclamada debe tratar esa reclamación como propia y revisar los accesos entre ambas (§E-2.7).

## 2. Resumen ejecutivo

TheGentlemen es un grupo criminal de habla rusa, con ánimo exclusivamente de
lucro, que en catorce meses ha pasado de no existir a copar aproximadamente el
10 % de todos los ataques de ransomware reivindicados a escala mundial. No innova:
**industrializa**. Su ventaja competitiva son tres decisiones de negocio.

Primera, paga a sus afiliados **el 90 % del rescate**, frente al 70–80 % habitual
del sector, lo que le ha permitido captar operadores experimentados de programas
rivales. Segunda, **entrega el acceso ya hecho**: en lugar de exigir a sus
afiliados que consigan la entrada, les reparte un inventario de miles de
cortafuegos Fortinet previamente comprometidos, eliminando la parte más lenta y
más cara de una intrusión. Tercera, su cifrador **se propaga solo por la red**,
de modo que un afiliado con poca pericia técnica puede provocar un cifrado de
dominio completo.

Para nosotros, esto se traduce en tres consecuencias concretas. **Una:** el
riesgo se concentra en los activos perimetrales —VPN, cortafuegos, portales de
acceso remoto—, que son precisamente los que no tienen agente EDR y peor
telemetría generan. **Dos:** el margen de reacción es de unas 48 horas desde el
acceso hasta el cifrado, y menos de 24 en el peor caso observado; cualquier
proceso de respuesta que dependa de escalado humano en horario de oficina llega
tarde. **Tres:** el grupo ataca deliberadamente la infraestructura de respaldo
(Veeam, VMware ESXi) antes de cifrar, por lo que la copia de seguridad solo es
una defensa si está fuera del dominio y es inmutable.

**Decisión que se solicita a Dirección:** aprobar (a) una revisión extraordinaria
de la exposición perimetral con plazo de 30 días, (b) la validación de la
inmutabilidad y el aislamiento de las copias de seguridad, y (c) la autorización
de contención automatizada fuera de horario —aislar un host sin esperar
aprobación humana—, que es la única contramedida proporcionada a la velocidad de
propagación descrita en §Técnico-3.

---

## 3. Alcance y limitaciones

**Requisitos atendidos.** Perfilado de un actor de alta actividad con relevancia
potencial para nuestra superficie expuesta; caracterización de su modelo de
acceso inicial; extracción de contenido de detección accionable.

**Fuera de alcance.** Evaluación de nuestra exposición real (requiere telemetría
propia); valoración de terceros y proveedores; análisis de la viabilidad de pago.

**Limitaciones de la colección.**
- **Ninguna fuente primaria propia.** Todo procede de terceros.
- **Las cifras de víctimas proceden del sitio de filtración del propio
  adversario**, que es una fuente que él controla: puede inflar (reivindicaciones
  falsas), omitir (víctimas que pagaron) y duplicar. Se usan como indicador de
  tendencia, no como recuento.
- **Parte del material sobre estructura interna procede de datos filtrados por un
  tercero criminal** (§Operacional-5). Un adversario puede haber salado esa
  filtración. Se le asigna credibilidad limitada.
- **Discrepancia no resuelta sobre el liderazgo** del grupo entre dos proveedores
  de primer nivel (§Operacional-2).
- **Sesgo de proveedor:** una de las fuentes es el fabricante cuyo producto
  constituye el vector principal, y otra es un proveedor con incentivo comercial
  a dramatizar la escala. Ambos marcados en el Anexo B.
- **Cobertura regional asimétrica.** Los datos de Chile son de buena calidad
  (CERT nacional + proveedor local con monitorización continua). Los del resto de
  Latinoamérica proceden en su mayoría de un único análisis regional, por lo que
  **la ausencia de víctimas reportadas en un país no es evidencia de ausencia de
  actividad**, sino probablemente de menor cobertura de reporte.

---

# NIVEL ESTRATÉGICO
### Para: Consejo, CISO, Riesgo, Legal · Horizonte: 6–24 meses

## E-1. Qué representa este actor en el panorama

TheGentlemen no es una amenaza *nueva* en términos técnicos; es la evidencia de
**tres cambios estructurales del mercado criminal que ya afectan a cualquier
organización expuesta a Internet**:

**La barrera de entrada ha desaparecido.** El grupo vende no solo el cifrador,
sino el acceso. Un afiliado ya no necesita saber explotar un cortafuegos: recibe
una lista de dispositivos ya comprometidos. Esto desacopla la capacidad ofensiva
de la pericia técnica, y explica por qué el volumen crece más rápido que la
sofisticación.

**La marca ya no informa.** El grupo nació escindido de Qilin —sus operadores
eran el afiliado «ArmCorp»— tras una disputa por 48.000 USD de comisiones
impagadas. Sus miembros rotan, colaboran con LockBit, DragonForce y otros, y
someten a ingeniería inversa los cifradores de Babuk, Qilin, LockBit 5.0 y Medusa
para incorporar lo mejor de cada uno. **Defenderse "de TheGentlemen" es un error
de marco: hay que defenderse de los comportamientos, porque los afiliados y las
técnicas sobreviven a las marcas.**

**La IA ya está integrada en el flujo de trabajo ofensivo.** Las comunicaciones
internas filtradas muestran uso corriente de asistentes comerciales y de modelos
abiertos sin restricciones para desarrollo de código y de scripts. La consecuencia
defensiva no es alarmista sino concreta: **las heurísticas que dependen de
"errores del atacante" —redacción defectuosa, código torpe— pierden valor**.

## E-2. Victimología: dónde cae y qué significa para nosotros

| Dimensión | Distribución observada (a 2026-09-15) |
|---|---|
| **Países** | EE. UU. 156 · Alemania 40 · Tailandia 39 · Francia 38 · Reino Unido 37 · 70+ países en total |
| **Sectores** | Manufactura 171 · Tecnología 114 · Servicios profesionales 108 · Sanidad 76 · Retail 68 |
| **Exclusión** | Rusia y CEI, por prohibición interna de los operadores |

Dos lecturas relevantes para el cálculo de riesgo:

**El grupo es geográficamente indiferente.** A diferencia del patrón habitual del
ransomware —donde en torno al 50 % de las víctimas son estadounidenses—, aquí la
cuota de EE. UU. es marcadamente menor. Esto indica **selección oportunista por
exposición técnica, no por geografía o tamaño**. No existe la protección de «somos
poco interesantes» ni la de «no operamos en el mercado estadounidense»: el
criterio de selección es tener un FortiGate sin parchear accesible desde Internet.

**Ataca sanidad sin restricción.** El grupo no aplica las limitaciones
autoimpuestas que algunos programas de RaaS declararon históricamente. Sanidad es
su cuarto sector.

## E-2.2 Actualización de noviembre de 2026: dos reivindicaciones de alto perfil, y lo que sostiene cada una

Esta sección se añade en la versión 1.3 y es la aplicación directa de dos métodos que esta cartera desarrolló después de la emisión original de este informe: el del `Anexo D` de `CTI-2026-041` —**cómo leer lo que publica un extorsionador cuando es la única fuente**— y el criterio 7 del `Anexo D` de `CTI-2026-042` —**¿hay víctimas verificables por un tercero?**—.

### El listado de NVIDIA

**Los hechos observables.** El **18 de noviembre de 2026**, el grupo añadió a **NVIDIA** a su sitio de filtración, con una **cuenta atrás de unas 234 horas** que vence el **28 de noviembre**. El listado **no incluye ficheros de muestra, ni documentos robados, ni una cifra de rescate**.

**La respuesta de la compañía.** NVIDIA declaró que **no ha encontrado indicación de que sus sistemas o redes se vieran afectados**, que continúa vigilando la situación, y que **investiga un incidente separado que podría haber afectado a uno de sus proveedores de servicios**.

**Y el contexto que la propia cobertura aporta y que es el dato más informativo:** el mismo sitio de filtración lista a **Jentech**, proveedor de NVIDIA, el **6 de octubre**, y a **FPT Software** el **27 de octubre**.

**La lectura, aplicando el marco de `CTI-2026-041`:**

| Afirmación | Quién lo dice | Incentivo | Credibilidad |
|---|---|---|---|
| El listado existe, con cuenta atrás al 28 de noviembre | **Hecho observable** por terceros | — | **Alta** |
| NVIDIA fue comprometida | **El atacante**, sin publicar ni un fichero | **Máximo para exagerar**: es la marca de mayor valor reputacional que podría reclamar | **Baja** |
| Los sistemas y redes de NVIDIA no se vieron afectados | **La compañía** | Minimizar | **Media-alta**, y es una afirmación **negativa y verificable a posteriori**, que es costosa de hacer en falso |
| Un **proveedor de servicios** puede haber sido afectado | **La compañía**, voluntariamente | **Ninguno para admitirlo.** Es una admisión que le resta | **Alta.** Lo que una víctima admite sin necesidad es lo más creíble que dice |
| Dos proveedores de NVIDIA figuran listados semanas antes | **Hecho observable** | — | **Alta** |

**Las dos últimas filas, juntas, dan la hipótesis más económica y es la que este informe sostiene:** **el grupo probablemente tiene material de un proveedor y ha listado la marca del cliente final.** Es un patrón conocido en este mercado —listar el nombre con más valor reputacional de la cadena— y encaja con los tres datos a la vez: la ausencia de muestras, la negativa específica de la compañía sobre *sus* sistemas, y los dos proveedores previamente listados. Valorado en `KJ-8` como *poco probable* que haya compromiso directo.

**Y el factor que inclina el juicio, que es de historial y no de este caso:** una de las fuentes señala que **este grupo ha exagerado reivindicaciones y ha identificado mal a organizaciones objetivo con anterioridad**. Un actor con ese historial que publica una marca de primer nivel **sin una sola muestra** está haciendo lo que ya se le ha visto hacer.

### El listado de DirecTV

**No se localizó ninguna fuente.** La reivindicación sobre **DirecTV** no aparece en la cobertura especializada localizada, ni en los rastreadores de sitios de filtración consultados, ni en prensa. Se buscó expresamente junto al nombre del grupo.

**Y conviene enunciar con precisión qué significa este «no», porque hay tres explicaciones y conducen a decisiones distintas:**

| Explicación | Qué implicaría |
|---|---|
| **El listado no existe** | La afirmación es un error de atribución o una confusión con otro grupo o con otro incidente |
| **El listado existe y es demasiado reciente** para haber sido recogido | Reaparecería en días. **Es el disparador `I-a` de abajo** |
| **El listado existió y se retiró** | Suele indicar **pago**, y en ese caso no habrá fuente pública nunca |

Valoramos **muy poco probable** *(5–20 %)* que la reivindicación exista en la forma afirmada, y **se consigna como no corroborada en lugar de omitirse**, que es la regla de esta cartera: una afirmación que no se sostiene se documenta con lo que se buscó, para que nadie repita el trabajo ni la dé por buena.

### El volumen acumulado, y por qué las cifras no concuerdan

La emisión original de este informe situaba ~868 víctimas acumuladas a septiembre de 2026. Los recuentos de noviembre difieren entre rastreadores, y la discrepancia es informativa:

| Recuento | Cifra | Fecha |
|---|---|---|
| Un rastreador de sitios de filtración | **1.123 víctimas en 95 países** | 2026-11-18 |
| Un informe de proveedor | **1.012 reivindicaciones** entre enero y el 27 de octubre | 2026-10-27 |
| Otro análisis | **1.002 víctimas**, con **135 en los últimos 30 días** | 2026-10-19 |

**Las tres son recuentos de reivindicaciones y no de brechas verificadas**, y conviene no promediarlas: miden cosas ligeramente distintas con criterios de deduplicación distintos. Lo que las tres sostienen a la vez es el orden de magnitud —**más de mil**— y la tendencia: **el grupo sigue siendo uno de los de mayor volumen del mercado**, y Microsoft lo sitúa entre los de mayor número de víctimas reclamadas de los últimos tres meses.

**Y una observación que `KJ-6` ya anticipaba y que esta actualización refuerza en sentido contrario al esperado:** aquel juicio sostenía que las cifras públicas *subestiman* el volumen real. El caso de NVIDIA muestra el error opuesto —**una reivindicación que probablemente sobreestima el alcance de un compromiso concreto**— y las dos cosas son compatibles: **un sitio de filtración puede tener menos víctimas de las que hubo y, a la vez, atribuirse más de lo que consiguió en un caso concreto.** La primera distorsión viene de quien paga y no aparece; la segunda, de quien lista una marca que no comprometió.

### Lo que esta actualización pide hacer

| # | Acción | Quién | Coste |
|---|---|---|---|
| 1 | **No tratar el listado de NVIDIA como una brecha confirmada** en ningún material interno o externo. Es un listado sin prueba, con negativa específica de la compañía | CTI | Cero |
| 2 | **Vigilar el vencimiento del 28 de noviembre.** Si publica datos, el juicio de `KJ-8` se puede cerrar en un sentido o en otro mirando **de quién son los documentos**: si son de un proveedor, confirma la hipótesis de este informe | CTI | Bajo |
| 3 | **Revisar si alguno de los dos proveedores listados —o cualquier otro de la cadena— es también proveedor nuestro.** Es la única acción de esta actualización con efecto defensivo directo, y aplica a cualquier organización, no sólo a las del sector | Riesgo de terceros | Bajo |
| 4 | **Devolver la corrección sobre DirecTV** a quien aportó la afirmación, con lo que se buscó | CTI | Cero |

**Disparadores de reevaluación añadidos en esta versión.** `I-a`: aparición de un listado de **DirecTV** en el sitio de filtración del grupo o en un rastreador, que refutaría la parte negativa de `KJ-8`. `I-b`: publicación de datos tras el vencimiento del 28 de noviembre, **con identificación de a quién pertenecen**. `I-c`: confirmación por NVIDIA o por el proveedor afectado del alcance real del incidente de cadena de suministro. `I-d`: retirada del listado sin publicación, que sugeriría pago y cerraría la vía pública.

## E-2.3 Medición propia del 19 de noviembre de 2026

> **Esta sección se añade en la versión 1.4.** Las cifras de §E-2 son de
> proveedor y de septiembre de 2026. Las que siguen son **medición propia**
> sobre un rastreador público, tomadas el 19-11-2026, y permiten comparar a
> este actor con el resto de la cartera **sobre el mismo conjunto de datos y la
> misma metodología**.

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `1.020` | Víctimas reclamadas en 2026 | Frente a ~868 medidas en septiembre. **Segunda del top 10 tras Qilin (1.221)** |
| `129` | **Víctimas latinoamericanas** | **El 12,6 %: la proporción regional más alta del top 10** |
| `16` | **Países de la región alcanzados** | **Sin rival en la cartera.** Qilin alcanza 13 |
| `9` | Víctimas chilenas | **Segundo tras Qilin, que tiene 20** |
| `90` | Países alcanzados en total | **La mayor dispersión geográfica de toda la cartera** |
| `46` | Registros con referencia de prensa | Indicio de confirmación por terceros |
| `55` | Técnicas documentadas, en 13 tácticas | Segundo inventario del top 10 tras Qilin (71) |
| `41 %` | Entradas con fecha de ataque igual a la de publicación | **Declara fecha anterior y distinta en el 59 %.** · **Y es lo que hace útil a este actor:** el campo es derivado y su valor por omisión es el día de observación (`CTI-2026-046` §O-3.2), de modo que **una coincidencia baja significa que el campo SÍ aporta información aquí** — es el segundo actor más informativo de la cartera tras `settra` (0 %) |
| `19 / 41` | Víctimas de 7 días por fecha de ataque / por publicación | **Retirado en v1.10: mide el retraso del censo, no la distancia entre ataque y publicación (`KJ-20`).** Lectura original: **×2,2** (`CTI-2026-046` §O-3.1). **Y para este actor la divergencia es real**, no artefacto del campo, precisamente porque su coincidencia es baja (§O-3.2 del mismo informe) |
| `50` | Pico de publicaciones en un día (31-10-2026) | **Publica en tandas**, como INC Ransom |

### El reparto regional: dieciséis países

| País | 2026 | | País | 2026 |
|---|---|---|---|---|
| **Brasil** | **36** | | Puerto Rico | 4 |
| **México** | **24** | | Belice | 3 |
| **Argentina** | **18** | | Paraguay | 2 |
| Colombia | 11 | | Bolivia · Nicaragua · Guatemala · Panamá · R. Dominicana | 1 cada uno |
| **Chile** | **9** → **11** *(corregido en v1.8, §E-2.5)* | | | |
| Perú | 8 | | **Total** | **129** |
| Ecuador | 5 | | | |
| Venezuela | 4 | | | |

### Lo que la comparación con Qilin establece, y corrige una impresión

| Dimensión | **TheGentlemen** | **Qilin** | Quién gana |
|---|---|---|---|
| Víctimas 2026 | 1.020 | **1.221** | Qilin |
| **Proporción latinoamericana** | **12,6 %** | 10,0 % | **TheGentlemen** |
| Víctimas latinoamericanas | 129 | 122 | TheGentlemen, por poco |
| **Víctimas chilenas** | 9 | **20** | **Qilin, con diferencia** |
| **Países de la región alcanzados** | **16** | 13 | **TheGentlemen** |
| Países en total | **90** | 81 | **TheGentlemen** |
| Técnicas documentadas | 55 | **71** | Qilin |
| Ritmo de publicación | **En tandas** (50 en un día) | **Sostenido** (máx. 19) | — |

> **La corrección de impresión que esta tabla obliga a hacer, y conviene
> decirla: en exposición CHILENA este actor es el segundo, no el primero.**
> Veinte víctimas chilenas de Qilin frente a nueve de éste. La versión 1.1 de
> este informe incorporó el eje chileno y lo trató como el dato regional
> central; **con datos comparables, el dato regional central de este actor no
> es Chile: es la amplitud.** Dieciséis países de la región y noventa en total
> —las dos cifras más altas de la cartera— describen una operación que **no
> elige geografía**, y por eso alcanza a dieciséis países donde Qilin alcanza
> trece.
>
> **La consecuencia práctica es para una organización multinacional: contra
> Qilin, la pregunta es si se opera en Chile o México; contra este actor, la
> pregunta es si se opera en algún sitio.**

### Lo que el inventario añade al expediente

Tres elementos del inventario publicado no estaban en las versiones anteriores:

| Elemento | Qué es | Qué obliga |
|---|---|---|
| **`PetitPotam` · `ntlmrelayx` · `RelayKing` · `Responder`** | **Una cadena completa de relevo de NTLM**: camino a administración de dominio **sin explotar ninguna vulnerabilidad de software** | **Nueva hipótesis de caza `H-13`** (`T-4`). Y las medidas son de configuración: firma de LDAP, protección extendida de la autenticación, y deshabilitar NTLM donde se pueda |
| **`Velociraptor`** | **Herramienta legítima de respuesta a incidentes y análisis forense**, usada ofensivamente | **Su presencia en un servidor puede parecer trabajo del propio equipo de seguridad.** La medida es un **inventario de en qué equipos está autorizada**, y alerta fuera de él |
| **`Censys` · `Shodan`** | **Servicios de escaneo de Internet**, usados para reconocimiento | **El reconocimiento ocurre sin tocar nuestra red y no deja rastro en nuestros registros.** La única contramedida es **reducir la superficie que esos servicios indexan**, que es una medida de higiene de perímetro |

> **La fila de `Velociraptor` es la que más conviene retener, porque invierte
> una intuición.** La presencia de una herramienta forense en un servidor
> comprometido se suele leer como señal de que **alguien está investigando**.
> Aquí puede ser señal de que **alguien está dentro**, y la única forma de
> distinguirlo es un inventario de dónde la ha desplegado el propio equipo.

## E-2.4 La campaña en tanda del 30 de noviembre de 2026 *(añadida en la versión 1.6)*

> **Esta sección se añade en la versión 1.6.** `E-2.3` midió el acumulado al
> 19-11-2026. Lo que sigue es el delta al 01-12-2026 y, sobre todo, **la tanda
> que lo produce**, que es lo que tiene valor operativo.

### El delta

<!-- cti:stats -->

| Cifra | 19-11-2026 | 01-12-2026 | Lectura |
|---|---|---|---|
| Víctimas reclamadas en 2026 | 1.020 | **1.066** | +46 en doce días |
| Víctimas latinoamericanas | 129 | **132** | +3 |
| **Brasil** | 36 | **38** | El mayor de la región para este actor |
| México · Colombia | 24 · 11 | **26 · 13** | +2 cada uno |
| **Chile** | **9** | **9** | Sin cambio entonces. **La v1.8 corrige esta casilla a once: véase §E-2.5** |
| Países alcanzados | 90 | **89** | Medido de nuevo sobre el censo del año |

**La lectura regional no cambia, y conviene repetirla porque es contraintuitiva:**
este actor sigue siendo **el de mayor dispersión regional de la cartera —132
víctimas latinoamericanas, 16 países— y sigue teniendo menos de la mitad de las
víctimas chilenas de Qilin (9 frente a 21)**. Gana en amplitud, no en Chile.

### La tanda, que es el hallazgo

| Medida | Tanda del **30-11-2026** | Tanda del **24-11-2026** |
|---|---|---|
| Entradas | **27** | 13 |
| Ventana de observación | **08:18:23 → 08:27:25 UTC** | 18:51:57 → 18:56:06 UTC |
| Duración | **9 min 02 s** | 4 min 09 s |
| Países distintos | **14** | — |
| Latinoamericanas | **5** (BR 2, CO 2, MX 1) | 1 (MX) |
| **Con dominio** | **27 de 27** | — |
| **Con captura de pantalla** | **0 de 27** | — |
| Con referencia de prensa | 1 de 27 | — |
| **Fecha de ataque declarada común** | **23 de 27 declaran el 25-11-2026** | 11 de 13 a un día |

**Las cinco latinoamericanas de la tanda del 30-11**, todas con dominio y todas
declarando el 25-11-2026 como fecha de ataque:

| País | Sector |
|---|---|
| **Brasil** | Servicios profesionales |
| **Brasil** | **Gobierno y defensa** |
| **Colombia** | **Salud** |
| **Colombia** | Otros |
| **México** | Tecnología |

**No se reproducen los nombres**, conforme a la regla de higiene de
`CTI-2026-048` §E-4: son reclamaciones de sitio de filtración y ninguna
organización ha confirmado nada. Sí conviene decir que **una fuente
independiente nombra la víctima colombiana del sector salud**, lo que la hace
verificable por un tercero, y que **las 27 traen dominio**, de modo que toda la
tanda es verificable por quien quiera hacerlo.

### Por qué la fecha común de 23 entradas es una señal y no ruido

Es la pregunta que decide si esto vale algo. **Veintitrés organizaciones de trece
países y doce sectores no se comprometen el mismo día por casualidad**, pero
tampoco basta con que el adversario escriba la misma fecha: el campo de fecha de
ataque del rastreador es **derivado**, y en dos tercios de los registros del año
es simplemente el día de observación (`CTI-2026-046` §O-3.2).

**Dos razones para tomarlo en serio en este caso concreto, y una para no pasarse.**

1. **Este actor es de los que menos rellenan ese campo.** Su coincidencia es del
   **39,5 % sobre 1.066 registros**, frente al 92,4 % de Qilin, el 95,8 % de
   `BrainCipher` o el 100 % de `pixelleaks`. Sólo `settra` (0 % sobre 122) es más
   informativo. **Cuando este actor declara una fecha, suele estar declarando
   algo.** Y el desplazamiento de la tanda —cinco días exactos— cae en un valor
   que sólo tiene el **1,6 %** de la masa del censo: no es el valor por omisión.
2. **Un tercero observó la misma compresión temporal sin nuestros datos.** Una
   fuente independiente describe una campaña de este actor con **37 supuestas
   víctimas en menos de 48 horas**, y entre las latinoamericanas que nombra está
   la víctima colombiana del sector salud que nuestra tanda contiene. **Las dos
   mediciones no coinciden en la cifra** —27 en nueve minutos frente a 37 en 48
   horas—, lo que es esperable porque miden ventanas distintas, **pero coinciden
   en el hecho**: hubo una campaña comprimida.
3. **Y la razón para no pasarse:** *ninguna fuente dice cómo entró.* Sin vía de
   acceso, una campaña comprimida es compatible con dos cosas muy distintas —la
   explotación masiva de un dispositivo de borde, que es la vía que `KJ-2` ya
   documenta para este actor, o **un lote de accesos comprado a un corredor y
   ejecutado en serie**—. Este informe **no elige** entre las dos (`H-14`).

<!-- cti:note type="warn" -->

> ⚠ **RETIRADO en v1.10: el 25-11-2026 es la fecha en que el grupo publicó, no la de las
> intrusiones (`KJ-20`).** El argumento de esta sección y el aviso que sigue se conservan
> como registro y **no deben ejecutarse**.
>
> **Lo que hay que hacer con esto, y tiene fecha.** Si la hipótesis de
> explotación masiva es la correcta, **el 25-11-2026 es una fecha de caza
> concreta**. Una organización de la región con el mismo tipo de dispositivo
> perimetral que `KJ-2` describe debería **revisar los registros de
> autenticación y de VPN de los días 24 a 26 de noviembre de 2026** antes de que
> roten. No es una recomendación genérica de higiene: es una ventana de siete
> días que se cierra.


## E-2.5 La tanda del 4 de diciembre y la corrección del recuento chileno *(añadida en la versión 1.8)*

> **Esta sección se añade en la versión 1.8.** Trae dos cosas: la segunda tanda masiva de
> este actor en cinco días, y una corrección del recuento chileno que va en las dos
> direcciones y que obliga a cambiar cómo esta cartera lee el campo de país del censo.

### La tanda del 04-12-2026

<!-- cti:stats -->

| Medida | 30-11-2026 (`KJ-11`) | **04-12-2026** |
|---|---|---|
| Reclamaciones | 27 | **44** |
| Ventana | 9 min 2 s | **14 min 45 s** |
| Entradas por segundo | 0,050 | **0,050** |
| Países | 14 | **24** |
| Latinoamericanas | 5 | **9** |
| Chilenas | 0 | **1** |
| Con fecha de ataque común | 23 de 27 (25-11) | **33 de 44 (02-12)** |

**La cadencia NO es el hallazgo, y la versión 1.9 lo corrige.** Las dos tandas aparecen
«a un ritmo idéntico hasta la tercera cifra decimal» porque **0,050 entradas por segundo
es uno partido por 20,6 segundos, y 20,6 segundos es el paso con que el recolector escribe
las entradas de este sitio** (`KJ-17`): el ritmo coincide entre tandas de tamaño distinto
porque no depende del tamaño ni del actor, sino del observador. **La fila «entradas por
segundo» de la tabla de arriba se conserva como está publicada y queda retirada como
medida del adversario.** Lo que el lote sí establece son dos tandas masivas separadas por
cinco días y el patrón de una fecha de ataque común para tres cuartas partes del lote, que
se apoya en otro campo.

**Y una advertencia de recuento que esta cartera tiene que repetirse.** Un tercero fechó
el **26-10-2026** el «récord» de este actor en **41 reclamaciones en un día**. Nuestro
propio histórico lo desmiente dos veces: **el 31-10-2026 publicó 50** —cinco días después
de aquel artículo— y el 04-12-2026 publicó 44. **La tanda de hoy es la segunda mayor del
expediente, no la mayor**, y la cifra de récord de un tercero caducó en menos de una
semana. La cifra que aguanta es la serie y no el máximo: un máximo caduca con la tanda
siguiente, y aquí ha caducado dos veces en seis semanas.

| Las cinco mayores tandas del expediente, por día de observación | Entradas |
|---|---|
| 2026-10-31 | **50** |
| **2026-12-04** | **44** |
| 2026-07-01 | 41 |
| 2026-05-06 | 40 |
| 2026-10-09 | 37 |

### La reclamación chilena de la tanda

Una de las nueve latinoamericanas es chilena: **`gajardoconsultores.cl`**, servicios
profesionales, publicada el **04-12-2026** con fecha de ataque declarada el
**02-12-2026** —dentro del lote de 33 que comparten ese día—. La descripción del censo la
presenta como un **despacho contable y tributario muy pequeño de Providencia, Santiago**,
activo desde 1993 y de **uno a unos pocos empleados**.

> **Lo que este informe no reproduce, y por qué.** La entrada del censo trae la
> **identificación fiscal de la sociedad y el nombre del profesional que la dirige**. No
> se reproducen, ni censurados: la regla de higiene de esta cartera (`CTI-2026-048` §E-4,
> `CTI-2026-049` Anexo D) excluye la identificación fiscal y los datos de personas
> físicas, y aquí no aportan nada al juicio. El dominio sí se publica porque es el
> identificador que permite a un tercero comprobar la reclamación.

**Y hay una lectura de perfil que conviene no perder:** un despacho contable de uno a
pocos empleados no es un objetivo elegido por su tamaño ni por su rescate esperable. Es
coherente con el perfil de explotación masiva de dispositivo de borde de `KJ-2` y con la
fecha común de `KJ-14`: **lo que selecciona a esta víctima es probablemente su perímetro,
no su balance**. Para el tejido chileno de pequeña empresa, que es casi todo el tejido,
eso significa que **el tamaño no protege**.

### La corrección del recuento chileno, en las dos direcciones

El censo etiqueta **diez** entradas de este actor como chilenas con fecha de ataque en
2026. Leídas una por una contra la descripción de su propia entrada:

| Dirección del error | Dominio | Etiqueta del censo | Lo que dice su propia descripción |
|---|---|---|---|
| **Sobra** | `encisoltda.com` | Chile | *«a trusted Colombian company»*, de Dosquebradas |
| **Falta** | `espinos.energy` | **México** | *«a Chilean power generation company operating under the Potencia Chile brand»*, ~260 MW |
| **Falta** | `verbux.com` | **Alemania** | empresa chilena de servicios informáticos de Providencia, Santiago, **con dominio `.cl` propio** |

**Diez etiquetadas, menos una que no lo es, más dos que sí: once.** El reparto
latinoamericano de §E-2.3 cambia en consecuencia —Chile 11, Colombia +1, México −1—, y
la comparación con Qilin **se estrecha de 9 contra 21 a 11 contra 21 y no se invierte**.

> **Las dos direcciones del defecto no se miden igual, y ésa es la lección.** Buscar
> etiquetas chilenas falsas cuesta leer 48 descripciones. Buscar chilenas escondidas
> obliga a leer **las 10.155 entradas del censo**, porque la víctima puede estar bajo
> cualquier etiqueta —aquí aparecieron bajo México y bajo Alemania—. De las **siete** entradas del censo
> de 2026 no etiquetadas de Chile cuya descripción las sitúa en Chile, **sólo dos
> resisten el examen**: las otras cinco son multinacionales con una planta en Chile, una
> operadora regional que lista Chile entre sus mercados, una transportista argentina con
> ruta a Chile, una empresa israelí y **una descripción marcada `[AI generated]` que
> llama «aerolínea chilena» a una empresa con dominio italiano**. El discriminante es si
> el gentilicio califica **a la organización** o a una planta, una ruta o un mercado.

**El estado del campo de descripción, medido sobre el censo de 2026 completo**, que es lo
que fija hasta dónde llega el instrumento:

| Medida | Entradas | Proporción |
|---|---|---|
| Censo de 2026 | 10.155 | |
| Descripción vacía o `N/A` | **1.367** | **13,5 %** |
| Descripción marcada **`[AI generated]`** | **863** | **8,5 %** |
| Descripción utilizable y humana | ~7.925 | ~78 % |

**Para el 22 % restante el campo de país es lo único que hay**, y ya se ha visto que se
equivoca en las dos direcciones. El alcance del defecto en el conjunto de la cartera está
medido en `CTI-2026-071` §X-6: **57 de 661 entradas de país prioritario, el 8,6 %, y es
un suelo**.

## E-2.6 La tanda del 17 de diciembre, y la cadencia que no era del actor *(añadida en la versión 1.9)*

> **Esta sección se añade en la versión 1.9 y trae una corrección de método antes que un
> dato nuevo.** La cifra que las versiones 1.6 y 1.8 presentaron como el hallazgo —el ritmo
> de publicación de las tandas— **mide al recolector y no al adversario**, y la medición que
> lo demuestra está abajo. Después viene la tanda del 17-12-2026, que es la tercera masiva
> del expediente y la que más alto apunta.

### La corrección: el intervalo entre entradas es una constante del sitio recorrido

El 17-12-2026 aparecieron 31 entradas de este actor entre las **00:35:37 y las 00:43:40
UTC**. Visto por encima es la firma de siempre: ocho minutos, treinta y una entradas. Visto
por dentro, los intervalos entre entradas consecutivas son **21,0 · 20,7 · 21,2 · 24,5 ·
20,9 · 20,1 · 19,7 · 21,4 · 21,0 · 21,9 · 20,0 · 20,8 · 20,8 · 20,9 · 20,7 · 20,6 · 21,0**
segundos, dieciocho entradas seguidas dentro de una banda de dos segundos. **Un operador
que pega reclamaciones en un sitio de filtración no produce eso.** Un proceso que recorre
un sitio y escribe un registro cada veintiún segundos, sí.

La constante se repite tanda tras tanda y es **del sitio, no del actor**:

<!-- cti:stats -->

| Actor | Tandas medidas en 2026 | Intervalo mediano | Desviación típica más baja |
|---|---|---|---|
| **thegentlemen** (desde 2026-06-15) | 12 | **20,8–21,0 s** | **0,12 s sobre 22 entradas** |
| `safepay` | 8 | 33,4–35,5 s | 0,38 s sobre 9 entradas |
| `krybit` | 3 | 35,8–37,6 s | 0,59 s sobre 12 entradas |
| `BrainCipher` | 4 | 33,9–36,3 s | 1,11 s sobre 8 entradas |
| `clop` | 4 | 34,3–36,4 s | 1,14 s sobre 25 entradas |
| `incransom` | 1 | 19,2 s | 1,54 s sobre 49 entradas |
| `Deadlock` | 3 | 19,3–22,2 s | 0,45 s sobre 9 entradas |

Y **se mueve con la configuración del observador, no con la conducta del adversario**: para
este mismo actor el intervalo vale **43 a 56 segundos** en enero y febrero de 2026, **21 a
25** en abril, **13** en mayo, y **21** de forma estable desde mediados de junio. El
adversario no cambió de ritmo tres veces en un semestre para volver al mismo número: cambió
el recolector.

**El alcance, medido sobre el censo entero antes de anunciarlo.** De los **156 racimos de
ocho o más entradas** que el censo de 2026 contiene, **127 (81,4 %) tienen intervalo mediano
entre 12 y 40 segundos** y **39 tienen desviación típica por debajo de un segundo**. La
banda de 12 a 40 segundos es, por tanto, **el espacio donde vive la pausa de cortesía de un
recolector**, y cualquier «tanda» cuyo cociente de minutos entre entradas caiga ahí no
describe al adversario.

**Las cifras de este informe, divididas.** 27 entradas en 9 min 2 s son 20,9 s por entrada;
44 en 14 min 45 s son 20,6 s; 13 en 4 min 9 s son 20,8 s; 31 en 8 min 3 s son 16,1 s de
media con mediana de 20,1 s. **Las cuatro son la misma constante**, y la coincidencia que
la versión 1.8 celebró —«idéntico hasta la tercera cifra decimal»— era la coincidencia de un
número con él mismo.

<!-- cti:note type="warn" -->

> ⚠ **Corroboración que no depende de nuestros datos, y es la que cierra el juicio.** Un
> tercero que cubrió esta misma tanda advierte expresamente que la ventana del rastreador
> **es cuándo el rastreador las capturó y no cuándo el grupo las publicó**, y cita a su vez
> a un cuarto que sitúa la mayoría de las publicaciones **el 14 de diciembre, repartidas a
> lo largo de unas cuatro horas** — dos días antes de la ventana de ocho minutos que
> nosotros medimos. Las dos observaciones coinciden: los ocho minutos son del observador.

### La tanda del 17-12-2026

<!-- cti:stats -->

| Medida | 30-11-2026 (`KJ-11`) | 04-12-2026 (`KJ-14`) | **17-12-2026** |
|---|---|---|---|
| Entradas | 27 | 44 | **31** |
| Países distintos | 14 | 24 | **17** |
| Latinoamericanas | 5 | 9 | **2** |
| Chilenas | 0 | 1 | **0** |
| Con dominio | 27 de 27 | — | **30 de 31** |
| **Con captura de pantalla** | **0 de 27** | — | **0 de 31** |
| Con referencia de prensa | 1 de 27 | — | **1 de 31** |
| **Fecha de ataque más frecuente** | **23 de 27** (25-11) | **33 de 44** (02-12) | **11 de 31** (14-12) |

**El patrón de la fecha común se rompe en esta tanda, y hay que decirlo.** Las dos tandas
anteriores concentraban tres cuartas partes del lote en un solo día de ataque declarado;
ésta reparte las 31 entradas entre **el 11, el 12, el 14, el 15 y el 16 de diciembre**, con
un máximo de 11, más **una entrada que declara el 8 de enero de 2025**, once meses antes de
su aparición. La lectura de campaña comprimida que `KJ-11` y `KJ-14` sostienen para
noviembre y para el 2 de diciembre **no se transfiere aquí**, y este informe no la extiende.

### Las dos reclamaciones regionales, y por qué sí se nombran

| País | Sector | Volumen reclamado por el actor | Estado |
|---|---|---|---|
| **Brasil** | Minería y metales | **671.938 ficheros · 1,1 TB** | Sin confirmar ni negar |
| **México** | Materiales de construcción | **3,9 millones de ficheros** | Sin confirmar ni negar |

Se nombran —**Vale** y **Cemex**— por la misma razón por la que §E-2.2 nombra a NVIDIA: son
organizaciones que **el propio actor desenmascaró y mantiene desenmascaradas**, con cuatro
fuentes secundarias cubriéndolas y prensa nacional mexicana recogiendo el caso. **Las otras
veintinueve no se nombran**, conforme a la regla de higiene de `CTI-2026-048` §E-4: son
pequeñas y medianas organizaciones sin cobertura, y nombrarlas las expondría más de lo que
ya lo están.

**Lo que ninguna fuente aporta, y es lo que haría falta.** Ninguna de las cuatro encuentra
declaración, comunicado ni presentación regulatoria de ninguna de las empresas nombradas;
es **silencio, no negativa**. Ninguna describe vía de acceso, CVE ni muestra. Un tercero
añade a la ficha de las dos reclamaciones regionales un recuento de **credenciales
corporativas expuestas en registros de ladrones de información** —con portales de
federación de identidad, concentrador de VPN y aplicación de gestión de activos entre los
servicios afectados—, pero conviene no confundir las dos cosas: **una credencial robada en
un registro de infostealer no es prueba de que esta intrusión ocurriera ni de que fuera esa
la vía**; es, a lo sumo, coherente con lo que `KJ-2` ya documenta sobre el borde de red.

### Un tercer control: tres de estas treinta y una ya estaban reclamadas por otro actor

De los 30 dominios de la tanda, **tres habían sido reclamados antes por una marca distinta
dentro del mismo censo de 2026**: un despacho jurídico estadounidense reclamado por `pear`
**siete días antes**, un fabricante taiwanés de electrónica industrial reclamado por `chaos`
el 29-09-2026, y una energética saudí reclamada por `incransom` el 24-02-2026. Son **3 de
30, el 10 %**, y no deciden nada por sí solas —una organización puede ser víctima dos veces,
y `CTI-2026-055` documenta el fenómeno—, pero marcan **qué entradas hay que mirar primero**
si alguna vez se quiere saber cuánto de este catálogo es material ajeno.

## E-2.7 La tanda del 25 de diciembre: tres bancos de un mismo grupo y una fecha que no era de ataque *(añadida en la versión 1.10)*

El 25-12-2026 entraron en el censo **61 reclamaciones** de este actor, la mayor tanda del
expediente por día de observación (la anterior era de 50, el 31-10-2026). Las 61 traen
dominio y una trae referencia de prensa. **No son actividad de un día:** el censo recogió
de una vez lo publicado desde el 17 de diciembre.

### Qué significa la «fecha de ataque» de este actor

| Tanda | Entradas en la sesión | Primera hora del campo (UTC) | Última | Duración |
|---|---|---|---|---|
| Observada el 30-11 | 20 | 24-11 23:55 | 25-11 01:33 | 1 h 38 min |
| Observada el 04-12 | 30 | 02-12 05:08 | 02-12 08:04 | 2 h 56 min |
| Observada el 25-12 | 28 | 17-12 22:47 | 18-12 01:10 | 2 h 23 min |
| Observada el 25-12 | 22 | 22-12 20:42 | 22-12 23:18 | 2 h 35 min |

Dentro de cada sesión las entradas se suceden con minutos de separación. Es el ritmo de
alguien que carga fichas, no el de decenas de intrusiones en países distintos. Tres
observaciones ajenas al censo encajan: la detección independiente del 04-12 que recoge
`KJ-20`; un rastreador que fecha el 22 y el 23 de diciembre entradas que nuestro censo no
vio hasta el 25; y el tercero que ya situaba en el 14 de diciembre, a lo largo de unas
cuatro horas, casi toda la tanda del 17 (§E-2.6).

**Límites.** Las filas del 30-11 y del 04-12 se contaron por el formato de la ficha, sin
comprobar una a una la marca, y por eso no igualan los 23 y 33 de `KJ-11` y `KJ-14`. Una
entrada del 25-12 no encaja: su campo dice 15 de diciembre y un rastreador la fecha el 24.

**Qué cambia.** Los cinco días entre el 25-11 y el 30-11 no eran ventaja del atacante, sino
retraso del censo. También cae el «×2,2» de §E-2.3 como divergencia real entre ataque y
publicación.

### Las reclamaciones regionales: tres de cinco etiquetas de país estaban mal

| Etiqueta del censo | Lo que dice la ficha | Recuento corregido |
|---|---|---|
| Argentina · finanzas | Banco provincial argentino | Argentina |
| **Bolivia** · finanzas | Banco provincial **argentino**, con código del banco central de ese país | **Argentina** |
| **Argentina** · finanzas | Empresa **canadiense** de programas para disputas de pago | Fuera de la región |
| Brasil · transporte | Concesionario brasileño de camiones | Brasil |
| **Brasil** · salud | Grupo farmacéutico **portugués** | Fuera de la región |

Quedan **tres** reclamaciones latinoamericanas, no cinco, y **ninguna boliviana**; un medio
regional publicó la del banco como boliviana. En los 61 dominios no hay ninguno `.cl`.
**No se nombran las entidades**, conforme a `CTI-2026-048` §E-4: no hay muestra ni
confirmación.

**Sobre el grupo bancario.** El 14-12-2026 un tercero informó de una supuesta base de
clientes del primer banco en venta en un foro. La prensa local no pudo comprobarla ni
relacionarla con este actor, y aquí tampoco se relaciona. El banco respondió sin confirmar
ni desmentir. En mayo de 2026 otra marca de extorsión, la de `CTI-2026-072`, había
reclamado al grupo controlante: puede ser coincidencia, y ninguna fuente une los dos casos.

## E-2.1 Foco regional: Chile y Latinoamérica

### El actor en la región

TheGentlemen no trata a Latinoamérica como periferia. Su expansión regional
—Colombia primero, después Argentina y Chile— es coherente con su criterio global
de selección: **exposición técnica, no relevancia económica**.

| País | Víctima / sector | Fecha |
|---|---|---|
| **Chile** | Organismo público de derechos humanos (Instituto Nacional de Derechos Humanos) | Feb 2026 |
| Argentina | Instituto público de investigación científica | Feb 2026 |
| Colombia | Dos organizaciones: sanidad y medios de comunicación | Mar 2026 |
| Brasil · Perú · Ecuador · Venezuela · Guatemala · Rep. Dominicana · Costa Rica · Panamá · México | Presencia confirmada, detalle no publicado | 2026 |

> **Lectura clave.** Las tres primeras víctimas latinoamericanas conocidas son
> **organismos públicos e instituciones de investigación**, no grandes
> corporaciones. Esto es consistente con KJ-2 y refuerza el juicio: el grupo entra
> por donde el perímetro está sin parchear, y el sector público regional concentra
> appliances de borde con ciclos de actualización largos.

### El contexto chileno: por qué este informe es urgente aquí

Chile ha dejado de ser un objetivo oportunista para integrarse en campañas
sostenidas alineadas con la dinámica global. Los datos de monitorización continua
del mercado local dibujan un deterioro sin precedentes:

| Indicador | Valor |
|---|---|
| **Agosto 2026** | **Máximo histórico mensual**: al menos 10 organizaciones afectadas |
| Enero–agosto 2026 | Ya supera el total de **cualquier año completo anterior** |
| Promedio mensual 2026 | ~4 víctimas/mes — **cuadruplica** el promedio de 2023 |
| Dic 2025 – mar 2026 | 13 organizaciones atacadas en 4 meses · 15 publicaciones · 9 grupos distintos |
| Grupos activos simultáneamente en Chile | Qilin · Inc Ransom · **The Gentlemen** · Akira · Direwolf · Aurora · LockBit5 · Leakeddata · DragonForce · Pear |
| Sectores más golpeados | Salud · Educación · Servicios profesionales · Manufactura · Sector público |

Casos públicos del periodo que ilustran el patrón: una clínica privada (Devman,
dic 2025, ~250 GB exfiltrados), el sector energético (Anubis, ene 2026), varias
empresas de logística, comercio y agroindustria (Qilin, Lynx/Minteye), hotelería,
y en septiembre de 2026 un hospital clínico universitario (Direwolf).

**Los vectores de acceso observados en Chile coinciden con el perfil de este
informe y añaden uno propio de la región:**

1. **Credenciales comprometidas y VPN sin MFA** — incluido al menos un caso
   documentado donde usuario y contraseña eran idénticos.
2. **Superficies expuestas sin parchear** — el patrón de KJ-2.
3. **Cloud y SaaS mal configurados, señaladamente Microsoft 365** — vector con
   **más peso en Chile que en la media global** reflejada en §Táctico.
4. **Credenciales procedentes de infostealers**, según la alerta del CERT nacional.
5. **Re-victimización**: organizaciones atacadas más de una vez.

> **Implicación para nuestro plan de detección.** El peso del compromiso de
> identidad en M365 en el escenario chileno significa que **las hipótesis de caza
> de §Táctico deben complementarse con vigilancia del plano de identidad en la
> nube** —autenticaciones anómalas, reglas de reenvío de correo, consentimientos
> OAuth—, que el análisis global centrado en el cifrador no cubre.

### Obligación regulatoria (Chile)

Chile cuenta desde 2024 con Ley Marco de Ciberseguridad y con la **Agencia
Nacional de Ciberseguridad (ANCI)**, que opera el CSIRT Nacional. Las entidades
sujetas a la ley tienen **deber de reportar incidentes de efecto significativo en
plazos muy breves —del orden de horas para la alerta temprana—**.

> ⚠ **Verificar con Legal** el plazo exacto vigente y si nuestra organización está
> dentro del ámbito de aplicación. Este informe no sustituye ese análisis. El
> punto relevante para Dirección es que **el reloj regulatorio empieza a correr
> antes de que el análisis técnico haya concluido**, lo que exige tener decidido
> de antemano quién declara un incidente como significativo.
>
> Canal del CSIRT Nacional / ANCI: `+56 2 1510` · `soc@anci.gob.cl`

**El CSIRT Nacional emitió alerta específica sobre este actor** (`AIA26-00012`,
10 de febrero de 2026, TLP:CLEAR), lo que constituye reconocimiento oficial de la
amenaza en el país y refuerza la exigibilidad de las medidas de §Técnico-8.

## E-3. Tendencia y pronóstico

<!-- cti:chart title="Víctimas publicadas por mes" cap="Fuente: sitio de filtración del adversario. Indicador de tendencia, no recuento." -->

| Periodo | Víctimas publicadas/mes |
|---|---|
| Últimos meses de 2025 | < 20 |
| Enero 2026 | 48 |
| Febrero 2026 | 91 |
| Junio 2026 | 117 |
| Julio 2026 | 169 |

Alcanzó en cinco meses el volumen que a Akira le costó doce y a Qilin dieciocho.

**Escenario más probable** *(probable, 55–70 %; confianza moderada)* — Continuidad
con crecimiento moderado. El grupo mantiene el modelo de 90 %, sigue explotando
appliances de borde y añade CVE nuevos a medida que se publican. El volumen se
estabiliza en la horquilla de 100–170 víctimas mensuales.

**Alternativa creíble** *(poco probable, 20–35 %)* — **Rebranding**. La filtración
de mayo de 2026 expuso su cadena de herramientas completa a investigadores y
fuerzas de seguridad. El precedente del sector indica que esto suele preceder a un
cambio de marca con continuidad de personal. *Consecuencia defensiva:* los
indicadores caducan, los TTP no.

**Baja probabilidad / alto impacto** *(remoto, 5–10 %)* — Acción policial
coordinada con detenciones. Reduciría el volumen de forma transitoria; el
precedente de LockBit sugiere reconstitución parcial en meses.

## E-4. Decisiones que este informe pide al nivel estratégico

| # | Decisión | Fundamento | Plazo |
|---|---|---|---|
| E-a | Revisión extraordinaria de superficie perimetral expuesta, con inventario nominal de appliances y su versión | KJ-2: el 100 % del acceso inicial documentado pasa por ahí | 30 días |
| E-b | Validar que las copias de seguridad son inmutables y están **fuera del dominio de Windows** | El actor destruye respaldos antes de cifrar, con credenciales de dominio | 30 días |
| E-c | Autorizar contención automatizada 24×7 sin aprobación humana previa | KJ-3 + KJ-4: la propagación es automática y la mediana de permanencia es de 2 días | 60 días |
| E-d | Extender la exigencia de MFA en acceso remoto a **proveedores y terceros** por vía contractual | La ausencia de MFA en VPN es el habilitador documentado | Trimestre siguiente |
| E-e | Asumir en el plan de continuidad un escenario de **cifrado simultáneo de dominio completo, incluida la capa de virtualización** | El cifrador tiene variantes para ESXi, Linux, NAS y BSD | Próximo ejercicio |
| E-f | **Confirmar con Legal el ámbito de aplicación de la Ley Marco y el plazo de reporte a la ANCI**, y designar nominalmente quién declara un incidente «de efecto significativo» | El plazo de alerta temprana corre en horas, antes de que exista análisis técnico concluyente | 30 días |
| E-g | Extender el alcance de la revisión de identidad a **Microsoft 365** (MFA resistente a phishing, revisión de consentimientos OAuth, reglas de reenvío) | Vector con peso específico mayor en el escenario chileno que en el global | 60 días |
| E-h | Suscribir la organización a las alertas del **CSIRT Nacional / ANCI** y a monitorización regional continua | La alerta `AIA26-00012` sobre este actor se publicó 7 meses antes que buena parte del análisis internacional | 15 días |

---

# NIVEL OPERACIONAL
### Para: Jefatura de SOC, Respuesta a Incidentes, Threat Hunting · Horizonte: semanas–meses

## O-1. Identificación y alias

| Designación | Origen | Grado de equivalencia |
|---|---|---|
| The Gentlemen / TheGentlemen | Autodenominación (sitio de filtración) | Referencia |
| **Storm-2697** | Microsoft | Equivalente |
| **GOLD SHERWOOD** | Sophos | Equivalente *(añadido en v1.7)* |
| ArmCorp | Identidad previa como afiliado de Qilin | Antecesor, no equivalente |
| «Spikey Scorpius» | Unit 42 | **Ambiguo** — la redacción de la fuente no permite determinar si designa a TheGentlemen, a ArmCorp o a Qilin. **No usar hasta aclaración** |

> **Nota de tradecraft.** El cuarto alias se deja marcado como ambiguo en lugar de
> resolverlo por conveniencia. Fusionar alias mal atribuidos es una de las
> principales fuentes de error en correlación de inteligencia.

## O-2. Estructura y atribución

| Eje de atribución | Valoración | Confianza |
|---|---|---|
| Clúster técnico | Actividad coherente: mismo cifrador, misma nota, mismo esquema criptográfico | **Alta** |
| Grupo organizado | ~20 miembros, 8 en el núcleo, con roles diferenciados | **Moderada** |
| Nexo estatal | **Ninguno.** Motivación exclusivamente económica | **Alta** |
| Identidad nominal | Alias de foro conocidos; sin identificación real pública | **Baja** |
| Origen geográfico | Habla rusa; prohibición de atacar CEI | **Moderada** (inferencia por comportamiento, no por evidencia directa) |

**Roles identificados en la filtración interna:** `zeta88` como administrador
—percibe el 10 % de cada rescate—; `Wick` y `mAst3r` como operadores de intrusión;
`Kunder` como validador de accesos; `qbit`, `quant`, `Protagor` y `JeLLy` en
funciones de soporte y herramientas; `hastalamuerte` como corredor de accesos
iniciales colaborador.

> **⚠ Discrepancia de fuentes no resuelta.** Group-IB presenta a `hastalamuerte`
> como **administrador principal** del grupo, mientras que el análisis de la
> filtración interna lo sitúa como **colaborador externo de acceso inicial**, con
> `zeta88` en la administración. Ambas fuentes son de calidad. Posibles
> explicaciones: (a) cambio de rol entre el periodo analizado por cada una;
> (b) `hastalamuerte` es el rostro público y `zeta88` el operador real;
> (c) error de una de las dos. **No se resuelve en este informe.** Impacto
> práctico: ninguno sobre la defensa, relevante solo para correlación con futuros
> informes y para eventual acción legal.

## O-2.2 Revalidación del 1 de diciembre de 2026, y su alcance exacto *(añadida en la versión 1.7)*

> **Por qué existe esta sección.** La versión 1.6 caducaba el **2026-12-15**.
> Lo que sigue es lo que se comprobó para extender esa fecha, y **lo que no se
> comprobó**, que importa igual.

### Lo que se confirma, y es el juicio central del informe

| Elemento | Qué dice la fuente nueva | Grado |
|---|---|---|
| **Cifrador autopropagante** | Un análisis de fabricante de **mayo de 2026**, titulado «disección de un cifrador autopropagante en Go», documenta el binario, su **módulo de autopropagación** y sus indicadores | **Confirmado por análisis de binario** |
| **Criptografía** | **XChaCha20** con mecanismos de clave basados en **Curve25519** | Confirmado. Es la **misma combinación** que `CTI-2026-016` documenta para LockBit 5.0 — coincidencia de diseño, no de código, y no se infiere nada de ella |
| **Alcance de plataformas** | **Windows, Linux, almacenamiento conectado en red y BSD**, con **motor separado para VMware ESXi** | Confirmado |
| **`GentleKiller`** | Suite **centralizada** de neutralización de productos de detección, mantenida por el operador **como servicio a sus afiliados** | Descripción de proveedor, sin muestra publicada |
| **Fondo de accesos** | **Dispositivos FortiGate comprometidos y credenciales de VPN validadas**, compartidos con los afiliados | Descripción de proveedor |
| **Alias** | **GOLD SHERWOOD** (Sophos) | Añadido a `O-1` como equivalente |
| **Sin capacidad de día cero** | Las intrusiones observadas usan **vulnerabilidades publicadas con prueba de concepto disponible**; ninguna fuente le atribuye un día cero | `KJ-12`. **Es ausencia de evidencia** |
| **Sin acción policial** | **Ninguna detención, acusación, sanción ni incautación** al 01-12-2026 | Contrasta con `CTI-2026-015`, donde sí hubo (§`KJ-12` de ese informe) |

### La curva de actividad, medida

| Mes | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Reclamaciones | 33 | 86 | 49 | 84 | 90 | 76 | **177** | 113 | 105 | 143 | 110 |

**1.066 en el año, 110 en noviembre y 40 en los últimos siete días.** No hay
declive: la segunda mitad del año está por encima de la primera en todos los
meses salvo uno. **Este actor es lo contrario de `CTI-2026-046`**, y la
comparación importa porque los dos se miden sobre el mismo conjunto de datos.

### Qué NO se ha revalidado

<!-- cti:note type="warn" -->

> ⚠ **La revalidación es PARCIAL y la caducidad se extiende al 2027-02-01 por
> eso.** Lo que sigue sin verificación nueva:

- **Los indicadores del `Anexo A`**, incluidos los de la alerta del CSIRT
  Nacional `AIA26-00012`. **Su caducidad efectiva es la de cada indicador, no
  la del documento.**
- **`CVE-2025-7771` en `ThrottleStop.sys`** y el resto del inventario de BYOVD
  de `T-2`: ninguna fuente nueva lo confirma ni lo refuta.
- **`H-13`, el relevo de NTLM** añadido en la versión 1.4, que sigue siendo
  hipótesis de caza y no observación.
- **Las dos reivindicaciones de alto perfil de `E-2.2`** —la negada por la
  compañía y la que no aparece en ninguna fuente—: su estado es el mismo que en
  noviembre.
- **La identidad nominal del administrador.** Sigue siendo atribución de
  proveedor sobre alias de foro. Lo único nuevo es el vínculo con Qilin, que
  ahora **también** consta en `CTI-2026-015` §O-2.1, en su revalidación del mismo día.


## O-3. Modelo de negocio: por qué escala

**Reparto 90/10.** Anunciado en el foro RAMP en septiembre de 2025 y corroborado
por la filtración interna, donde el administrador percibe el 10 %. Es el reparto
más agresivo del mercado y explica la captación de operadores veteranos.
*(Group-IB indica 70/30; valoramos que corresponde a una condición anterior o a un
nivel distinto de afiliado — discrepancia menor, sin efecto defensivo.)*

**Acceso entregado, no exigido.** Es la diferencia de fondo con un RaaS clásico.
El operador reparte entre sus afiliados:
- Un inventario de **~14.700 dispositivos FortiGate comprometidos**, distribuido como documento HTML.
- **969 credenciales de VPN validadas** por fuerza bruta.
- Scripts, herramientas de evasión de EDR y guía técnica.

**Criterios de selección de víctima** documentados internamente: capacidad de pago
alta; presión legal o regulatoria que incentive pagar; parque relevante de cuentas
VPN de Fortinet; servicios críticos; autenticación débil o integración LDAP
expuesta.

**Reconocimiento previo de honeypots.** Su diccionario de fuerza bruta incluye
combinaciones deliberadamente absurdas para detectar si el dispositivo es un
señuelo antes de invertir esfuerzo. *Consecuencia:* un honeypot perimetral mal
construido será descartado por el atacante y no generará inteligencia.

## O-4. Nuestra exposición

> **⬛ SECCIÓN SIN EVALUAR — requiere telemetría interna.**
>
> Esta es la sección que convierte un informe genérico en inteligencia útil, y es
> la que este producto **no puede rellenar** con las fuentes disponibles. Debe
> completarse antes de dar el informe por cerrado. Preguntas a responder:
>
> | # | Pregunta | Fuente | Responsable |
> |---|---|---|---|
> | X-1 | ¿Exponemos appliances Fortinet a Internet? ¿Qué versión de FortiOS? ¿Parcheadas frente a CVE-2024-55591? | Inventario + escaneo externo | TI/Redes |
> | X-2 | ¿Hay algún portal de acceso remoto **sin MFA**, incluidos los de proveedores? | Gestión de identidad | IAM |
> | X-3 | ¿Existen cuentas administrativas en los appliances con nombres anómalos (`support_fortinet`, `badmin`, `forti-api`, cuentas «guest»)? | Config de los dispositivos | TI/Redes |
> | X-4 | ¿Nuestro Veeam/backup usa credenciales de dominio? ¿Es inmutable? ¿Está fuera del dominio? | Backup | Infraestructura |
> | X-5 | ¿Tenemos SMB1 habilitado en algún segmento? ¿Y `EveryoneIncludesAnonymous`? | GPO / auditoría | Sistemas |
> | X-6 | ¿Registramos y alertamos la creación de servicios y tareas programadas remotas? | SIEM/EDR | SOC |
> | X-7 | ¿Qué cobertura de EDR tenemos en hosts ESXi y NAS? | Inventario | Infraestructura |

## O-5. Acontecimiento de mayo de 2026: la filtración interna

| Fecha | Hecho |
|---|---|
| 2026-05-04 | El administrador reconoce públicamente en Exploit.in el compromiso de su base de datos interna |
| 2026-05-05 | La cuenta `n7778` pone a la venta «The Gentlemen – Hacked Data for Sale» en el foro Cracked por 10.000 USD en BTC |
| — | Contenido: registros de chat, listado de afiliados, transcripciones de negociación, discusiones de herramientas y credenciales de servidor. Ventana 2025-11-07 → 2026-04-30 |
| — | Los investigadores obtuvieron ~44,4 MB de un conjunto total estimado en ~16,22 GB |

**Valoración.** La filtración expuso la cadena de herramientas completa del grupo.
No obstante, **julio de 2026 fue su mes de mayor actividad (169 víctimas)**, es
decir, posterior a la filtración. Valoramos por tanto que **el impacto operativo
fue nulo o marginal (confianza moderada)** y que su principal efecto será
acelerar un eventual rebranding (KJ-5).

*Nota de fuente:* estos datos proceden de una filtración publicada por un actor
criminal. No puede descartarse contaminación deliberada. Se tratan con credibilidad 3.

## O-6. Cronología del actor

<!-- cti:timeline -->

| Fecha | Acontecimiento |
|---|---|
| ~2025 (1S) | Opera como «ArmCorp», afiliado de Qilin |
| 2025-07-17 | Primera muestra Windows del cifrador subida a VirusTotal — desarrollo propio ya en marcha estando aún en Qilin |
| 2025-07-22 | Arbitraje en el foro RAMP contra Qilin por 48.000 USD de comisiones |
| 2025-07 (mediados) | Sitio de filtración operativo, aún sin anuncio público |
| 2025-09 (inicio) | Anuncio público del sitio de filtración — 94 víctimas |
| 2025-09-10 | Publicación de la variante específica para ESXi |
| 2025-09-21 | Se añade temporizador en segundo plano y propagación agresiva por WMI |
| 2025-12 | Disputa pública con el afiliado `Devman` sobre prácticas de OpSec |
| 2026-01 → 2026-05 | 328 víctimas; ~10 % de las reivindicaciones mundiales |
| 2026-05-04/05 | Filtración de su base de datos interna |
| 2026-05 | Acuerdo con BreachForums para captación de pentesters y corredores de acceso |
| 2026-06 | 117 víctimas en el mes |
| 2026-07 | **Pico: 169 víctimas**; total acumulado ~683 |
| 2026-09-15 | ~868 víctimas acumuladas; actividad sostenida |
| 2026-10-06 | Listado de **Jentech**, proveedor de NVIDIA |
| 2026-10-19 | ~1.002 víctimas según un análisis, con **135 en los 30 días previos** |
| 2026-10-27 | Listado de **FPT Software**. Y 1.012 reivindicaciones acumuladas en el año según otro recuento |
| 2026-11-18 | **Listado de NVIDIA**, con cuenta atrás de ~234 h al 28 de noviembre, **sin ficheros de muestra, sin documentos y sin cifra de rescate**. ~1.123 víctimas en 95 países según un rastreador. **La compañía declara no haber encontrado indicio de afectación de sus sistemas, e investiga un incidente separado en un proveedor de servicios** (§E-2.2) |

## O-6.1 Actividad confirmada en Chile y Latinoamérica

### Cronología regional

<!-- cti:timeline -->

| Fecha | Hecho |
|---|---|
| 2026-02-04 | Detección del ataque a un **organismo público chileno de derechos humanos** (INDH). Primer caso confirmado del actor en Chile |
| 2026-02 | Argentina: instituto público de investigación científica |
| **2026-02-10** | **El CSIRT Nacional / ANCI de Chile publica la alerta `AIA26-00012` sobre The Gentlemen** (TLP:CLEAR) |
| 2026-02 | El actor es el **segundo grupo más activo del mundo** en el mes, con 78 víctimas |
| 2026-02-26 | CronUp publica el análisis del deterioro del escenario chileno: 13 organizaciones en 4 meses, 9 grupos |
| 2026-03 | Colombia: dos organizaciones —sanidad y medios de comunicación— |
| 2026-03-26 | ESET documenta la expansión latinoamericana del actor |
| 2026-04-07 | a3sec emite boletín regional: expansión Colombia → Argentina → Chile |
| 2026-08 | **Chile registra su máximo histórico mensual de víctimas de ransomware** (≥10 organizaciones) |
| 2026-09-04 | CronUp confirma la continuidad del pico; The Gentlemen sigue entre los grupos activos en el país |

### Lo que aporta el CERT nacional que no aporta el análisis internacional

La alerta `AIA26-00012` describe un perfil de intrusión **parcialmente distinto**
al de los informes globales, y la diferencia es operativamente relevante:

| Aspecto | Informes internacionales | **CSIRT Nacional de Chile** |
|---|---|---|
| Acceso inicial | Explotación de CVE en appliance (T1190) | **Cuentas válidas (T1078) con credenciales procedentes de infostealers** |
| Movimiento lateral | PsExec, SMB, WMI | **RDP (T1021.001)** hacia servidores internos |
| Señal temprana | Artefactos del cifrador | **Autenticaciones VPN exitosas desde geografías inusuales fuera de Chile** y ráfagas de autenticación fallida contra cuentas privilegiadas |

> **Valoración analítica.** Esto **no contradice** los informes internacionales:
> refleja que los afiliados que operan en la región **no siempre necesitan
> explotar un CVE**, porque disponen de credenciales válidas compradas a corredores
> de acceso o extraídas de registros de infostealers. Es una vía más barata y más
> silenciosa que la explotación.
>
> **Consecuencia práctica:** parchear CVE-2024-55591 **no cierra el vector
> chileno**. Si no hay MFA, un parche perfecto no impide la entrada. Esto eleva la
> prioridad de las decisiones E-d, E-g y de la hipótesis de caza H-10.

### Indicadores y recomendaciones del CSIRT Nacional (AIA26-00012)

**Indicadores citados oficialmente:**
- Tarea programada `gentlemen_system`
- Volúmenes anómalos de tráfico RDP
- Múltiples intentos fallidos de autenticación contra cuentas privilegiadas

**Medidas recomendadas** —coincidentes con §Técnico-8, con dos añadidos propios:
MFA en VPN, acceso administrativo y sistemas críticos · **restricciones
geográficas en el SSL VPN de Fortinet** · EDR con protección contra manipulación ·
mínimo privilegio · respaldos inmutables y fuera de línea (3-2-1) · **pruebas
mensuales de restauración** · segmentación de Directorio Activo, hipervisores y
respaldos · restricción de SMB, RDP y SSH entre segmentos internos.

> La **restricción geográfica del SSL VPN** es la medida de mayor relación
> eficacia/coste para una organización chilena frente a este actor concreto, dado
> el indicador de autenticaciones desde fuera del país.

### Diferencias con el perfil global, y qué significan

| Hallazgo regional | Divergencia respecto al perfil global | Implicación |
|---|---|---|
| Peso de **Microsoft 365** como superficie comprometida en Chile | Los informes globales sobre este actor apenas lo mencionan | Añadir vigilancia de identidad en la nube (no cubierta por §Táctico) |
| Acceso vía **infostealers** | Los informes globales priorizan CVE de borde | Vigilar credenciales corporativas en volcados de infostealers |
| **Re-victimización** observada en Chile | No documentada globalmente para este actor | Una organización ya atacada sigue siendo objetivo: el acceso puede persistir |
| Sector público como primera víctima regional | Globalmente domina manufactura | El sector público chileno concentra riesgo por ciclos de parcheo largos |

> **Nota de tradecraft.** Estas divergencias pueden deberse a (a) diferencias
> reales de comportamiento de los afiliados que operan en la región, o (b) a un
> sesgo de observación: el CERT nacional ve incidentes reportados por
> organizaciones chilenas, mientras que los proveedores globales ven su propia
> base de clientes. **No se resuelve con las fuentes disponibles**; se consigna
> porque afecta a cómo se ponderan las recomendaciones.

## O-6.2 La reclamación de la generadora, y lo que el operador del sistema registró *(añadida en la versión 1.8)*

<!-- cti:note type="warn" -->

> **Esta sección junta dos expedientes que ninguna fuente junta.** Se escribe así a
> propósito: el valor está en la coincidencia, y el riesgo está en leerla como causalidad.
> Cada fila dice quién lo afirma.

| Cuándo | Qué | Quién lo afirma | Grado |
|---|---|---|---|
| **26-08-2026** | Este actor publica la reclamación de `espinos.energy` | El propio actor, en su sitio de filtración | reclamación, no verificada |
| **26/27-08-2026** | Un tercero de inteligencia la identifica como **energética chilena** y reproduce el comunicado del actor: marca Potencia Chile, ~260 MW, central térmica en Los Vilos, hidroeléctricas, solares y una batería | Proveedor de inteligencia comercial; la descripción detallada es **texto del propio actor** reproducido | `C3`; el detalle es del adversario |
| **27-08-2026, 13:10** | Un parque solar de **103 MW** y su batería de **98 MW / 312 MWh** entran en desconexión forzada. Causa comunicada: **«ciberataque a las instalaciones»**. Solicitud de desconexión de curso forzoso identificada | **Coordinador Eléctrico Nacional**, informes diarios, causa **comunicada por el operador** | `B2`; no es investigación técnica |
| **27-08-2026, misma hora** | Un **transformador de 220/23 kV** de una subestación se desconecta **«debido a ciberataque»**, con su propia solicitud identificada | Igual | `B2` |
| **27-08-2026, 21:30** | Las centrales térmicas **Olivos y Espinos, en Los Vilos (Coquimbo)**, quedan indisponibles para despacho por **«pérdida de supervisión y telecontrol»**, **«a causa de ataque cibernético»**. Lo comunica el centro de control rotulado **«Espinos (Potencia)»** | Igual | `B2` |
| **27-10-2026** | El parque solar y su batería siguen al **0 % de disponibilidad**: **dos meses** | Igual | `B2` |

### Lo que esto establece y lo que no

**Establece** que el operador del sistema eléctrico chileno registró, en sus informes
diarios, **indisponibilidad de generación y de transmisión con causa declarada de
ciberataque**, y que en uno de los episodios el mecanismo declarado es **pérdida de
supervisión y telecontrol**, que es un efecto sobre la capa de control y no sobre la
ofimática. Y establece que la revisión de 360 de los 365 informes diarios del año no
encontró **ningún otro** episodio atribuido a ciberataque: son excepcionales en el
registro.

**No establece**, y es importante decirlo con la misma fuerza:

1. **Que este actor causara ninguna de las indisponibilidades.** La fuente sectorial **no
   atribuye el incidente a ningún grupo** y afirma expresamente que no consta
   comunicación pública sobre su origen. La única atribución existente es **la del propio
   actor sobre su propia reclamación**.
2. **Que la empresa reclamada y el centro de control que declaró la pérdida de
   telecontrol sean la misma.** Coinciden el nombre de la central, la localidad y la
   semana; **ninguna fuente afirma la identidad**. Lo valoramos **probable** y no más.
3. **Que los tres episodios del 27-08 estén relacionados entre sí.** La propia fuente dice
   que el documento no lo establece.
4. **Que hubiera cifrado, extorsión consumada o filtración de datos** en ninguno de los
   casos.

> **Por qué esto entra en el informe aun sin estar cerrado.** Porque el camino por el que
> se encontró es reproducible y porque **el coste de no mirarlo es asimétrico**: una
> reclamación de extorsión contra una generadora chilena que el censo archivó bajo México
> no habría aparecido en ninguna revisión regional, incluidas las seis anteriores de este
> expediente. La pregunta que queda abierta es documental y barata: **pedir al operador
> del sistema las dos solicitudes de desconexión citadas** (`G-12`).

## O-7. Hipótesis alternativas consideradas

**H1 — Es un RaaS genuino con afiliados independientes.** *(Hipótesis retenida.)*
Consistente con el programa público, el reparto 90/10, el reclutamiento en foros
y la variabilidad de TTP entre incidentes.

**H2 — Es un equipo central compacto que simula un programa de afiliados.**
No descartable. Una fuente observa que la «precisión operativa» es más propia de
un equipo coordinado que de afiliados heterogéneos, y la filtración muestra solo
ocho miembros nucleares. *Inconsistencia:* el volumen de 169 víctimas mensuales
es difícil de sostener con ocho personas. **Se valora poco probable (20–35 %).**

**H3 — Existe un patrocinio o tolerancia estatal.** *(Descartada.)* No hay
evidencia. La exclusión de la CEI es característica común de la criminalidad
rusófona y **no constituye por sí sola indicio de patrocinio**. Se consigna
explícitamente para evitar que se reabra sin evidencia nueva.

**Supuesto clave que sostiene buena parte del informe:** que las víctimas
publicadas en el sitio de filtración son reales y no reivindicaciones infladas. Si
fuera falso, la magnitud del actor estaría sobrestimada —aunque no su capacidad
técnica, que está corroborada por análisis de binario independiente.

**Pre-mortem.** Si dentro de seis meses este informe resulta equivocado, la causa
más probable será haber tratado un ecosistema de afiliados rotatorios como si
fuera una organización estable, y haber orientado la defensa a la marca en lugar
de al comportamiento.

## O-8. Indicadores y señales de alerta

| # | Indicador observable | Qué señalaría | Disciplina | Responsable |
|---|---|---|---|---|
| I-1 | Aparición de nuestra organización o de un proveedor nuestro en su sitio de filtración | Compromiso ya consumado en la cadena | OSINT | Célula CTI |
| I-2 | Publicación de un CVE crítico en appliance de borde que nosotros exponemos | Ventana de explotación de días | OSINT / KEV | Vulnerabilidades |
| I-3 | Nueva marca de RaaS con cifrador Go + Curve25519/XChaCha20 y nota análoga | Rebranding consumado (KJ-5) | TECHINT | CTI |
| I-4 | Venta de accesos a nuestra geografía/sector en RAMP, Rehub o Exploit.in | Preparación de acceso inicial | CLOSINT | CTI |
| I-5 | Autenticación correcta en VPN desde ASN inhabitual fuera de horario | Uso de credencial comprometida | Telemetría propia | SOC |
| I-6 | Cuenta administrativa nueva en un appliance perimetral | Puerta trasera post-explotación | Telemetría propia | TI/Redes |
| I-7 | **Autenticación VPN exitosa desde geografía inusual fuera de Chile** | Uso de credencial comprometida — indicador oficial del CSIRT Nacional | Telemetría propia | SOC |
| I-8 | **Aparición de credenciales corporativas en volcados de infostealers** | Vector de acceso regional documentado | OSINT / CLOSINT | CTI |
| I-9 | **Nueva alerta del CSIRT Nacional / ANCI sobre este actor o sobre un CVE de borde** | Reconocimiento oficial de campaña activa en el país | CERT nacional | CTI |
| I-10 | Publicación de una organización chilena de nuestro sector en cualquier sitio de filtración | Campaña sectorial en curso | OSINT | CTI |

---

# NIVEL TÁCTICO
### Para: Analistas de SOC, Ingeniería de Detección, Threat Hunting · Horizonte: días–semanas

## T-1. Cadena de intrusión

Del borde de red al cifrado de dominio completo, en una mediana de dos días.

<!-- cti:stages title="Tres etapas, un solo movimiento continuo" dwell="next" -->

| Etapa | Título | Elementos |
|---|---|---|
| Etapa 01 · Borde | Entrada por el perímetro | `CVE-2024-55591` en FortiGate; VPN sin MFA; Cuenta backdoor: `support_fortinet`, `badmin`, `forti-api`; Persistencia RMM: AnyDesk, Cloudflared, MeshCentral, Datto |
| Etapa 02 · Dominio | Reconocimiento y credenciales | Advanced IP Scanner, SoftPerfect, Nmap; Credenciales: NetExec, DonPAPI, DPAPI, relay NTLM, Chrome; Movimiento lateral: RDP, PsExec, SMB |
| Etapa 03 · Impacto | Neutralizar, exfiltrar, cifrar | Matar EDR por BYOVD: `ThrottleBlood.sys`, `viragt64.sys`; Destruir respaldos: Veeam, VSS, ESXi; Exfiltrar: `avastrclone.exe`, Restic, MinIO, WinSCP; **Cifrar y auto-propagar**: NETLOGON, GPO, 21 métodos |

**Permanencia:** mediana ≈ **2 días** · mínimo observado **< 24 h** — una vez arranca el cifrador, la ventana de contención efectiva se mide en **minutos**.

## T-2. Mapa MITRE ATT&CK

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado en este actor |
|---|---|---|---|
| Acceso inicial | T1190 | Exploit Public-Facing App | CVE-2024-55591 (FortiOS/FortiProxy), CVE-2025-32433 (Erlang/OTP SSH), CVE-2025-55182 |
| Acceso inicial | T1133 | External Remote Services | SSL VPN sin MFA, RDP expuesto |
| Acceso inicial | T1078.002 | Valid Accounts: Domain | Cuenta administrativa de FortiGate comprometida |
| Acceso inicial | T1110.001 | Password Guessing | Diccionario Fortinet + detección de honeypots |
| Ejecución | T1059.001 | PowerShell | Comandos codificados en Base64 para evasión y despliegue |
| Ejecución | T1059.003 | Windows Command Shell | `cmd.exe` para servicios y procesos |
| Ejecución | T1047 | WMI | `WMIC` y `Win32_Process` para ejecución remota |
| Ejecución | T1053.005 | Scheduled Task | Tareas con patrón `gentlemen*`, `UpdateUser`, `UpdateSystem` |
| Persistencia | T1219 | Remote Access Software | AnyDesk, MeshCentral, Datto RMM, Cloudflared como servicio |
| Persistencia | T1547.001 | Registry Run Keys | `GupdateS` (HKLM), `GupdateU` (HKCU) |
| Persistencia | T1136.002 | Create Account: Domain | Cuentas tipo `MicrosoftSupporte` con acceso a SQL/Veeam |
| Persistencia | T1098 | Account Manipulation | Reseteo de contraseña root en ESXi |
| Escalada de privilegios | T1068 | Exploitation for Privilege Escalation | CVE-2025-7771 en `ThrottleStop.sys`: controlador firmado y vulnerable cargado para escalar (BYOVD). **La versión anterior lo mapeaba a `T1548.008`, que no existe en ATT&CK** |
| Escalada | T1484.001 | Domain Policy Modification | GPO vía `gpme.msc` para distribución dominio-completo |
| Escalada | T1068 | Exploitation for Priv Esc | BadSuccessor, CVE-2025-32463, CVE-2024-37085 (ESXi) |
| Degradación de defensas | T1685 | Disable or Modify Tools | `Set-MpPreference -DisableRealtimeMonitoring`; exclusión de `C:\` |
| Degradación de defensas | T1686 | Disable or Modify System Firewall | `Set-NetFirewallProfile -Enabled False` |
| Degradación de defensas | T1685.001 | Disable or Modify Windows Event Log | `wevtutil`; registro AutoLogger/GlobalLogger de WMI |
| Evasión | T1014 | Rootkit / BYOVD | `ThrottleBlood.sys`, `viragt64.sys`, `nogbc.sys`, `G11.sys` |
| Evasión | T1036.005 | Masquerading | `avastrclone.exe`, `svchost32.exe`, EDR killers con nombre de AV |
| Evasión | T1112 | Modify Registry | `RestrictSendingNTLMTraffic=0`, `DisableRestrictedAdmin=0`, `EveryoneIncludesAnonymous=1` |
| Degradación de defensas | T1685.005 | Clear Windows Event Logs | Security, System, Application (EID 1102 / 104) |
| Acceso credenciales | T1003.004 | DPAPI Backup Key | Impacket `dpapi.py`, DonPAPI |
| Acceso credenciales | T1555 | Credentials from Password Stores | `ChromeKB3.exe`, bases de datos de Veeam (CVE-2023-27532) |
| Acceso credenciales | T1557.001 | LLMNR/NBT-NS Poisoning y SMB Relay | Módulo `coerce_plus` de NetExec; PetitPotam, PrinterBug |
| Descubrimiento | T1018 | Remote System Discovery | Advanced IP Scanner, SoftPerfect (crackeado), Nmap 7.97 |
| Descubrimiento | T1087.002 | Domain Account Discovery | `1.bat` enumerando 60+ cuentas |
| Descubrimiento | T1615 | Group Policy Discovery | `gpresult`, `repadmin` |
| Mov. lateral | T1021.001 | RDP | Habilitado por registro; manipulación de grupo RDP |
| Mov. lateral | T1021.002 | SMB / Admin Shares | PsExec; `C$`; `NETLOGON` |
| Mov. lateral | T1021.006 | WinRM / PS Remoting | `Invoke-Command` |
| Mov. lateral | T1570 | Lateral Tool Transfer | Copia a `C:\Temp` + recurso oculto `share$` |
| Mov. lateral | T1550.002 | Pass the Token | `--spread ""` reutiliza el token de sesión actual |
| C2 | T1071.001 | Web Protocols | WebDAV; SystemBC en puertos no estándar |
| C2 | T1572 | Protocol Tunneling | Chisel (SOCKS) |
| Recolección | T1074.001 | Local Data Staging | `C:\ProgramData\data\`, `C:\PerfLogs`, `C:\Temp` |
| Exfiltración | T1048 | Exfil over Alternative Protocol | Rclone (SFTP), Restic, MinIO `mc`, WinSCP, FileZilla, MEGAsync |
| Impacto | T1489 | Service Stop | 80+ servicios: Veeam, SQL, backup, EDR, virtualización |
| Impacto | T1490 | Inhibit System Recovery | `vssadmin delete shadows`, `wmic shadowcopy delete` |
| Impacto | T1486 | Data Encrypted for Impact | Cifrador Go; Windows, Linux, ESXi, NAS, BSD |
| Impacto | T1561 | Disk Wipe | Argumento `--wipe` |
| Impacto | T1491.001 | Internal Defacement | Fondo de escritorio `%TEMP%\gentlemen.bmp` |

## T-3. Dónde atacamos en la Pirámide del Dolor

<!-- cti:pyramid -->

| Nivel | Contenido de este informe | Valor |
|---|---|---|
| Hashes | Anexo A | **Trivial de eludir.** Cada build cambia. Solo retrohunt |
| IP / dominios | Anexo A | **Bajo.** Rotación rápida, VPS bulletproof |
| Artefactos de red/host | Nombres de tareas, claves Run, `share$`, extensiones | **Medio.** Duraderos entre builds |
| Herramientas | Rclone, NetExec, AnyDesk, PsExec, BYOVD | **Alto**, pero son legítimas: detectar por contexto, no por presencia |
| **TTP** | **§T-4** | **Máximo.** Aquí debe concentrarse el esfuerzo |

> Las detecciones propuestas en §T-4 se sitúan deliberadamente en los dos niveles
> superiores. Las del Anexo A son complementarias y caducan.

## T-4. Hipótesis de caza prioritarias

<!-- cti:accordion critical="^(H-1|H-2|H-3|H-4|H-8)$" regional="^H-1[0-2]$" -->

**H-1 — Preparación de evasión (la señal más fiable).**
Buscar exclusiones amplias de Defender, especialmente `-ExclusionPath C:\`, y
`Set-MpPreference -DisableRealtimeMonitoring`. *Ningún administrador legítimo
excluye la unidad completa.* Precisión muy alta; casi sin falsos positivos.

**H-2 — Carga de driver vulnerable (BYOVD).**
Carga de driver firmado no presente en la línea base, seguida en minutos de
terminación de procesos de EDR. Buscar `ThrottleBlood.sys`, `viragt64.sys`,
`nogbc.sys`, `G11.sys`; y genéricamente, cualquier driver nuevo escrito en
`C:\Windows\Temp`, `C:\PerfLogs` o `C:\ProgramData`.

**H-3 — Recurso SMB oculto creado en un endpoint.**
Creación del recurso `share$` apuntando a `C:\Temp`, junto con modificación del
registro para acceso anónimo. **Es firma del mecanismo de auto-propagación.**
Un endpoint de usuario no comparte carpetas.

**H-4 — Ráfaga de ejecución remota multi-método.**
El cifrador intenta 21 operaciones por host objetivo. Buscar el **patrón temporal**:
un mismo origen creando servicios (`DefSvc`, `UpdateSvc`, `UpdateSvc2`), tareas
programadas y procesos WMI contra múltiples destinos en una ventana de minutos.
Alta fidelidad: es un comportamiento que ninguna herramienta de administración
legítima reproduce.

**H-5 — Habilitación de SMB1 y relajación de LSA.**
`Enable-WindowsOptionalFeature -FeatureName SMB1Protocol` o
`EveryoneIncludesAnonymous=1`. En 2026 esto es **siempre** anómalo.

**H-6 — Servicios de descubrimiento de red activados en masa.**
Arranque de `fdrespub`, `fdPHost`, `SSDPSRV`, `upnphost` en varios hosts a la vez,
con habilitación de reglas de cortafuegos de Detección de redes.

**H-7 — Exfiltración enmascarada.**
Proceso con nombre de producto de seguridad (`avastrclone.exe`, `acronis.exe`,
`sophos.exe`) que establece conexiones salientes de gran volumen. Contrastar
nombre de archivo contra firma digital y ruta esperada.

**H-8 — Preparación anti-recuperación.**
`vssadmin delete shadows /all /quiet` o `wmic shadowcopy delete`, y comandos
`sc config` contra `VeeamBackupSvc`, `SQLWriter`, `BackupExecAgent`. **Si esto se
detecta, el cifrado es inminente: la respuesta debe ser automática.**

**H-9 — Retrohunt en el perímetro.**
Buscar cuentas administrativas creadas en appliances Fortinet con nombres
`support_fortinet`, `badmin`, `forti-api`, o cuentas `guest` con acceso SSLVPN no
registrado. Cubrir **hacia atrás** hasta la fecha de parcheo de CVE-2024-55591.

**H-10 — Acceso por credencial válida (vía regional prioritaria).**
Derivada de la alerta `AIA26-00012` del CSIRT Nacional. Es la hipótesis de mayor
prioridad para una organización chilena, porque **el parcheo no la cubre**:
- Autenticación VPN **exitosa** desde ASN o país fuera del perfil operativo —con
  atención específica a conexiones desde fuera de Chile.
- «Viaje imposible»: dos autenticaciones geográficamente incompatibles.
- Ráfagas de autenticación fallida contra cuentas privilegiadas seguidas de un
  éxito.
- Cuentas de servicio o genéricas autenticando de forma interactiva en VPN.
- Cruce con volcados de *infostealers*: credenciales corporativas expuestas.

**H-11 — Compromiso de identidad en Microsoft 365.**
No documentada en el análisis global de este actor, pero con peso específico en el
escenario chileno:
- Reglas de reenvío o de ocultación de correo creadas por el usuario.
- Consentimientos OAuth a aplicaciones de terceros no aprobadas.
- Descarga masiva desde SharePoint/OneDrive fuera de patrón.
- Registro de un nuevo método de MFA inmediatamente tras un inicio de sesión
  desde geografía anómala.

**H-12 — Retrohunt de re-victimización.**
Si la organización ha sufrido un incidente previo, buscar persistencia residual:
cuentas creadas en el periodo del incidente anterior, herramientas de RMM no
inventariadas, claves SSH y tokens no rotados. La re-victimización está
documentada en el escenario chileno.

### H-13 · Relevo de NTLM *(añadida en la versión 1.4)*

| Campo | Contenido |
|---|---|
| **Hipótesis** | Un adversario ha forzado autenticación de una cuenta de equipo y la ha relevado contra un servicio que no exige firma, obteniendo privilegios sin explotar ninguna vulnerabilidad de software |
| **Por qué** | `KJ-10`: el inventario publicado incluye **`PetitPotam`, `ntlmrelayx`, `RelayKing` y `Responder`**, que son la cadena completa |
| **Cómo se comprueba** | Autenticaciones NTLM entrantes hacia servicios de directorio o de certificados **desde equipos que no son servidores**; conexiones a `MS-EFSRPC` no esperadas; solicitudes de certificado a nombre de cuentas de equipo |
| **Qué significa un positivo** | **Camino abierto a administración de dominio.** Incidente de prioridad máxima |
| **Medidas, y son de configuración y no de producto** | Firma de LDAP y de SMB obligatoria · **protección extendida de la autenticación** en los servicios de certificados y de directorio · deshabilitar NTLM donde la compatibilidad lo permita · auditoría de solicitudes de certificado por cuenta de equipo |

> **Es la hipótesis de caza más rentable que esta actualización añade, y por una
> razón concreta: la cadena de relevo de NTLM no depende de que falte un
> parche.** Funciona contra sistemas completamente actualizados cuya
> configuración no exija firma, de modo que **un programa de parcheo impecable
> no la cierra**. Las cuatro medidas de la fila anterior sí.

### H-14 · El lote del 25 de noviembre de 2026 *(añadida en la versión 1.7; RETIRADA en la 1.10)*

> ⚠ **No ejecutar con esta ventana.** El 25-11-2026 es el día de publicación (`KJ-20`). La
> comprobación útil es la misma sobre una ventana más larga: accesos perimetrales de las
> semanas **anteriores** a la publicación, sin día de partida conocido.

| Campo | Contenido |
|---|---|
| **Hipótesis** | Las **veintitrés** reclamaciones de la tanda del 30-11-2026 que declaran el **25-11-2026** como fecha de ataque corresponden a **una campaña única** y no a veintitrés intrusiones independientes. Y hay **dos variantes que esta hipótesis NO distingue**: (a) explotación masiva de un dispositivo de borde en una ventana corta, o (b) **un lote de accesos comprado a un corredor y ejecutado en serie** |
| **Por qué** | `KJ-11`: veintitrés organizaciones de **trece países y doce sectores** no comparten día de compromiso por azar. Y el campo de fecha de este actor **sí es informativo** —coincide con el día de observación sólo en el 39,5 % de sus 1.066 registros, frente al 92,4 % de Qilin (`CTI-2026-046` §O-3.2)—, de modo que cuando declara una fecha suele estar declarando algo. El desplazamiento de **cinco días** cae además en un valor con apenas el 1,6 % de la masa del censo |
| **Cómo se comprueba** | **Registros de autenticación y de VPN del 24 al 26 de noviembre de 2026**, con prioridad en los dispositivos perimetrales que `KJ-2` nombra. Señales que separan las dos variantes: una **ráfaga de intentos de explotación contra el mismo punto final en muchas organizaciones** apunta a (a); **un inicio de sesión válido, sin fase previa de explotación y desde una dirección nueva**, apunta a (b) — que es el patrón del fondo de credenciales de VPN validadas de `KJ-13` |
| **Qué significa un positivo** | Compromiso de borde de red con **once meses de antelación perdidos** respecto a la publicación. Incidente de prioridad máxima, y **la variante (b) implica que la credencial puede seguir siendo válida** |
| **Medidas** | Rotación de credenciales de VPN y de cuentas de servicio perimetrales · revisión de la configuración de los FortiGate expuestos frente al fondo de accesos de `KJ-13` · segundo factor resistente a suplantación en el acceso remoto · retención de registros de VPN superior a la ventana de este actor |

> ⚠ **Esta hipótesis tiene fecha de caducidad real, y es la razón de que se
> añada con prioridad.** Los registros de autenticación del 24 al 26 de
> noviembre de 2026 **rotan**, y en muchas organizaciones la retención del
> perímetro es de treinta a noventa días. **Comprobarla en diciembre es posible;
> en marzo, probablemente no.** Es el único elemento de esta revalidación que
> pierde valor por esperar.

### H-15 · El lote del 2 de diciembre de 2026 y la cadencia de cinco días *(añadida en la versión 1.8; RETIRADA en la 1.10)*

> ⚠ **No ejecutar con esta ventana.** El 02-12-2026 es también un día de publicación
> (`KJ-20`), y sin él tampoco se sostiene la previsión de una tanda cada cinco días.

| Campo | Contenido |
|---|---|
| **Hipótesis** | Treinta y tres organizaciones de la tanda del 04-12-2026 declaran el **02-12-2026** como día de ataque. Si la vía fue explotación de dispositivo perimetral, hay actividad de explotación concentrada ese día |
| **Por qué** | `KJ-14`: es el **segundo** lote con fecha común en cinco días, tras el del 25-11-2026 de `KJ-11`. Dos lotes con el mismo patrón y el mismo ritmo de publicación a cinco días de distancia hacen de la cadencia un objeto de caza, no una anécdota |
| **Cómo se comprueba** | **Registros de autenticación, de VPN y de los dispositivos de borde del 1 al 3 de diciembre de 2026**, con la misma separación de variantes que `H-14`: ráfaga de explotación contra el mismo punto final frente a inicio de sesión válido sin fase previa. **Y la comprobación nueva: comparar la ventana del 24–26 de noviembre con la del 1–3 de diciembre** — si el patrón de acceso es el mismo en las dos, se trata de una campaña sostenida y cabe esperar la siguiente alrededor del **9 de diciembre de 2026** |
| **Qué la refutaría** | Ausencia de actividad perimetral anómala en las dos ventanas, que devolvería el campo de fecha a la categoría de valor declarativo sin respaldo |
| **Medidas** | Las de `H-14`, más **vigilancia reforzada en la ventana prevista de la siguiente tanda** y revisión del perímetro de las filiales regionales: nueve de las 44 son latinoamericanas |

## T-5. Brechas de visibilidad que hay que cerrar primero

| Brecha | Por qué importa aquí |
|---|---|
| Sin EDR en appliances de borde | Es el punto de entrada y no genera telemetría |
| Sin registro de creación de servicios remotos (EID 7045) centralizado | Es uno de los 8 métodos de propagación |
| Sin auditoría de creación de recursos compartidos | H-3 es indetectable sin ella |
| Sin cobertura en ESXi / NAS | Existen variantes específicas del cifrador |
| Registro de PowerShell (ScriptBlock, EID 4104) desactivado | La evasión y la propagación pasan por ahí |
| Logs del appliance no centralizados | El actor borra los locales |
| **Sin geolocalización ni alerta sobre autenticaciones VPN exitosas** | Es el indicador oficial del CSIRT Nacional y la vía de acceso regional (H-10) |
| **Sin monitorización de identidad en Microsoft 365** | Superficie con peso propio en el escenario chileno (H-11) |
| **Sin vigilancia de credenciales corporativas en volcados de infostealers** | Alimenta el acceso por cuenta válida antes de cualquier explotación |

---

# NIVEL TÉCNICO
### Para: Ingeniería de detección, automatización, TIP/SIEM · Vida útil: días–semanas

## X-1. El cifrador

| Propiedad | Valor |
|---|---|
| Lenguaje / ofuscación | Go, ofuscado con **Garble** |
| Criptografía | **Curve25519 efímera por archivo + XChaCha20**. ECDH con clave pública del operador embebida; nonce derivado de los primeros 24 bytes de la pública efímera; se añade la pública efímera en Base64 al pie del archivo |
| Archivos > 1 MB | Tres fragmentos; el último byte del nonce se XOR-ea con el índice de fragmento (0,1,2) para evitar reutilización de flujo |
| Recuperación sin clave | **Inviable.** Clave efímera por archivo; no hay fallo criptográfico conocido |
| Extensión | **Variable por build**, 6 caracteres — observadas `.umc16h`, `.7mtzhh`. Coincide con el nombre del binario: `locker_<ext>_windows_amd64.exe` |
| Nota de rescate | `README-GENTLEMEN.txt` |
| Plataformas | Windows, Linux, ESXi, NAS, BSD |
| Autenticación | Contraseña de 8 bytes embebida en el build (p. ej. `9VoAvR7G`); sin ella responde `bad args` y termina |

**Argumentos de línea de comandos** — su presencia en una línea de proceso es, por
sí sola, indicador de alta fidelidad:

| Argumento | Efecto |
|---|---|
| `--password <pwd>` | Obligatorio |
| `--path <rutas>` | Objetivos separados por comas |
| `--T <minutos>` | Retardo antes de cifrar (evasión de sandbox y de turno de SOC) |
| `--silent` | No cambia fondo de escritorio |
| `--system` | Cifra unidades locales como SYSTEM |
| `--shares` | Recursos mapeados y UNC |
| `--full` | Dos fases: sistema + recursos |
| `--spread <dom/user:pass>` | **Auto-propagación.** Con `""` reutiliza el token actual |
| `--fast` / `--superfast` / `--ultrafast` | 9 % / 3 % / 1 % / 0,3 % por fragmento |
| `--keep` | No se autoelimina |
| `--wipe` | Sobrescribe espacio libre en bloques de 64 MB vía `wipefile.tmp` |

## X-2. Artefactos de host persistentes entre builds

> **Esto es lo que hay que detectar.** A diferencia de los hashes, estos artefactos
> sobreviven a la recompilación.

```
TAREAS PROGRAMADAS   UpdateSystem · UpdateUser · gentlemen_system · gentlemen*
SERVICIOS            DefSvc · UpdateSvc · UpdateSvc2
CLAVES RUN           HKLM\...\Run\GupdateS     HKCU\...\Run\GupdateU
RECURSO SMB          share$  →  C:\Temp        (+ acceso anónimo por registro)
VARIABLE ENTORNO     LOCKER_BACKGROUND=1
FONDO ESCRITORIO     %TEMP%\gentlemen.bmp
AUTOBORRADO          <ruta_binario>.bat  (retardo mediante ping ICMP)
ESPACIO LIBRE        wipefile.tmp
STAGING              C:\Temp · C:\PerfLogs · C:\ProgramData\data\
```

**Registro modificado:**
```
HKLM\SYSTEM\CurrentControlSet\Control\Lsa\MSV1_0  RestrictSendingNTLMTraffic = 0
HKLM\SYSTEM\CurrentControlSet\Control\Lsa         DisableRestrictedAdmin     = 0
HKLM\SYSTEM\CurrentControlSet\Control\Lsa         EveryoneIncludesAnonymous  = 1
HKLM\SYSTEM\...\Terminal Server\WinStations\RDP-Tcp  SecurityLayer = 1
HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run   GupdateU
```

## X-3. Cadena de auto-propagación (detalle)

1. **Preparación local** — copia el binario a `C:\Temp`, crea el recurso oculto
   `share$` y habilita acceso anónimo por registro.
2. **PsExec** — usa una copia embebida o la descarga de Sysinternals Live.
3. **Descubrimiento** — enumera estaciones, servidores y controladores de dominio;
   arranca `fdrespub`, `fdPHost`, `SSDPSRV`, `upnphost`; habilita las reglas de
   cortafuegos de Detección de redes.
4. **Evasión remota previa** — ejecuta en cada objetivo:
   ```powershell
   Set-MpPreference -DisableRealtimeMonitoring $true;
   Add-MpPreference -ExclusionPath 'C:\';
   Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False;
   Enable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol -NoRestart;
   reg add 'HKLM\SYSTEM\CurrentControlSet\Control\Lsa' /v EveryoneIncludesAnonymous /t REG_DWORD /d 1 /f
   ```
5. **Ejecución — 8 familias de método, 21 operaciones por host:**
   copia remota por `C$` · PsExec · `WMIC process call create` (3 variantes) ·
   tareas programadas en contexto de usuario (3) · tareas en contexto SYSTEM (3) ·
   servicios `DefSvc`/`UpdateSvc`/`UpdateSvc2` · PowerShell remoting por WinRM ·
   WMI `Win32_Process`.
   Cada método intenta cargar desde `\\<origen>\share$\<payload>` y desde
   `C:\Temp\<payload>`. **Basta un éxito para que el ciclo se repita desde el nuevo host.**

## X-4. Anti-forense

```cmd
vssadmin delete shadows /all /quiet
wmic shadowcopy delete
wevtutil cl System  &  wevtutil cl Application  &  wevtutil cl Security
del /f /q %SystemRoot%\Prefetch\*.pf
del  %AppData%\Microsoft\Windows\PowerShell\PSReadline\ConsoleHost_history.txt
:: + logs de RDP, logs de diagnóstico de Defender, papelera de reciclaje
```
Termina **más de 50 procesos** y deshabilita **más de 80 servicios** (`taskkill /IM`,
`sc stop`): virtualización, bases de datos, respaldo, EDR, SAP, Office, correo,
servidores web, navegadores, acceso remoto.

## X-5. Lógica de detección prioritaria (pseudocódigo para portar a Sigma/KQL/SPL)

```
D-1  CRÍTICO  Exclusión total de Defender
     process.name == "powershell.exe"
     AND cmdline CONTAINS_ANY ("ExclusionPath C:\", "ExclusionPath 'C:\'",
                               "DisableRealtimeMonitoring $true")
     → Aislar host. Falsos positivos ≈ 0.

D-2  CRÍTICO  Recurso oculto de propagación
     (net share OR Win32_Share create) AND share_name == "share$"
     AND path CONTAINS "\Temp"
     → Aislar host y bloquear SMB saliente del host.

D-3  CRÍTICO  Servicios de la cadena de propagación
     EID 7045 AND service_name IN ("DefSvc","UpdateSvc","UpdateSvc2")
     → Aislar host de origen.

D-4  CRÍTICO  Argumentos del cifrador
     cmdline MATCHES "--password\s+\S{8}" AND cmdline CONTAINS_ANY ("--spread","--superfast","--ultrafast","--wipe")
     → Matar proceso y aislar.

D-5  ALTO     Persistencia por clave Run
     registry_path ENDSWITH "\CurrentVersion\Run" AND value_name IN ("GupdateS","GupdateU")

D-6  ALTO     Tareas de la cadena
     EID 4698 AND task_name IN ("UpdateSystem","UpdateUser") OR task_name STARTSWITH "gentlemen"

D-7  ALTO     Reactivación de SMB1 / relajación de LSA
     cmdline CONTAINS_ANY ("SMB1Protocol", "EveryoneIncludesAnonymous",
                           "RestrictSendingNTLMTraffic", "DisableRestrictedAdmin")

D-8  ALTO     Anti-recuperación  → respuesta AUTOMÁTICA, no escalado manual
     cmdline CONTAINS_ANY ("vssadmin delete shadows", "wmic shadowcopy delete",
                           "wbadmin delete", "bcdedit /set recoveryenabled no")
     OR (sc config AND target IN ("VeeamBackupSvc","SQLWriter","BackupExecAgent"))

D-9  ALTO     Borrado de rastro
     EID 1102 (Security cleared) OR EID 104 (System/App cleared)
     OR cmdline CONTAINS "wevtutil cl"
     OR file_delete PATH CONTAINS "\Prefetch\"

D-10 ALTO     BYOVD
     driver_load AND (driver_name IN ("ThrottleBlood.sys","viragt64.sys","nogbc.sys","G11.sys")
                      OR driver_path CONTAINS_ANY ("\Temp\","\PerfLogs\","\ProgramData\"))

D-11 MEDIO    Enmascaramiento con nombre de producto de seguridad
     process.name IN ("avastrclone.exe","acronis.exe","sophos.exe","g111.exe","svchost32.exe")
     OR (process.name MATCHES "(avast|acronis|sophos|defender|eset)" AND signer NOT IN allowlist)

D-12 MEDIO    Ráfaga de ejecución remota multi-método
     COUNT(DISTINCT dest_host) > 5
     WHERE (EID 7045 OR EID 4698 OR wmic_process_create) AND source_host == X
     WITHIN 10 minutes
```

```
D-13 ALTO     Autenticación VPN desde geografía inusual  [origen: CSIRT Nacional AIA26-00012]
     vpn_auth.result == "success"
     AND geo_country NOT IN (paises_operativos)
     → Verificación fuera de banda con el titular de la cuenta. No basta con alertar.

D-14 MEDIO    Fuerza bruta contra cuenta privilegiada seguida de éxito
     COUNT(auth.result=="failure" AND account IN privileged) > 10 WITHIN 15 minutes
     FOLLOWED BY auth.result=="success" SAME account WITHIN 60 minutes
```

> **Regla de operación derivada de KJ-3/KJ-4.** D-1 a D-4 y D-8 deben ejecutar
> **aislamiento automático** del host, sin escalado humano previo. Con una mediana
> de permanencia de 2 días y propagación automática, un flujo que dependa de
> validación manual fuera de horario llega tarde.

## X-6. Consultas de caza

**Microsoft Defender XDR (KQL)** — exclusiones amplias:
```kql
DeviceProcessEvents
| where FileName in~ ("powershell.exe","pwsh.exe")
| where ProcessCommandLine has_any ("ExclusionPath C:\\","DisableRealtimeMonitoring",
                                    "EnableControlledFolderAccess Disabled")
| project Timestamp, DeviceName, AccountName, ProcessCommandLine, InitiatingProcessFileName
```

**Recurso de propagación:**
```kql
DeviceProcessEvents
| where ProcessCommandLine has "share$"
   or (ProcessCommandLine has "net share" and ProcessCommandLine has @"C:\Temp")
| project Timestamp, DeviceName, ProcessCommandLine
```

**Ráfaga multi-método (correlación):**
```kql
DeviceEvents
| where ActionType in ("ServiceInstalled","ScheduledTaskCreated")
| summarize Destinos=dcount(DeviceName), Metodos=make_set(ActionType)
    by InitiatingProcessRemoteSessionDeviceName, bin(Timestamp, 10m)
| where Destinos > 5
```

## X-7. Nombres de detección de proveedor

| Proveedor | Firma |
|---|---|
| Microsoft | `Ransom:Win64/Gentlemen` · `Ransom:Win64/Gentlemen.SH!MTB` · `Trojan:Win32/MpTamperBulkExcl.H` |
| Trend | `Ransom.Win64.GENTLEMAN.THHAIBE` · `Trojan.Win64.KILLAV.THHBHBE` · `HackTool.Win32.PowerRun.THHBHBE` |

## X-8. Mitigaciones de configuración con efecto directo

| Control | Corta |
|---|---|
| MFA obligatorio en **todo** acceso remoto, terceros incluidos | Acceso inicial por credencial |
| Parcheo de CVE-2024-55591 + **auditoría de cuentas creadas** en el appliance | Vector primario y su puerta trasera |
| Protección contra manipulación (Tamper Protection) de Defender | D-1 |
| Lista de bloqueo de drivers vulnerables (HVCI / WDAC / Microsoft vulnerable driver blocklist) | BYOVD |
| SMB1 deshabilitado y **bloqueado por política** | Paso 4 de la propagación |
| Firma SMB obligatoria y `RestrictSendingNTLMTraffic` forzado por GPO | Relay NTLM, PetitPotam, PrinterBug |
| Bloquear creación de procesos por PsExec y WMI (regla ASR) | 4 de los 8 métodos de propagación |
| Restringir `C$` / admin shares entre estaciones | Copia remota |
| Cuentas de respaldo **fuera del dominio**, repositorio inmutable | Destrucción de respaldos |
| EDR en modo bloqueo + interrupción automática de ataque | Ventana de 2 días |
| Segmentación que impida SMB estación↔estación | Auto-propagación |
| **Restricción geográfica en el SSL VPN** (recomendación explícita del CSIRT Nacional) | Acceso por credencial comprometida desde fuera del país |
| **MFA resistente a phishing en Microsoft 365** + revisión de consentimientos OAuth | Vector de identidad con peso regional |
| Rotación de credenciales cruzada con volcados de infostealers | Acceso por cuenta válida (T1078) |

---

## 14. Brechas de inteligencia y requisitos de colección

| # | Brecha | Impacto | Requisito propuesto | Prioridad |
|---|---|---|---|---|
| G-1 | **Exposición propia sin evaluar** (§O-4) | El informe no puede cuantificar nuestro riesgo | Responder X-1 a X-7 con inventario y telemetría | **Crítica** |
| G-2 | IOC de red muy escasos y de vida corta | Detección técnica limitada | Suscripción a fuente con C2 de este actor; unirse a canal ISAC sectorial | Alta |
| G-3 | Conflicto de fuentes sobre liderazgo | Afecta a correlación futura | Solicitar aclaración a proveedores; seguimiento de RAMP/Exploit.in | Baja |
| G-4 | Sin muestra propia del cifrador | No podemos validar detecciones contra binario real | Solicitar muestra a ISAC o proveedor; alternativamente pruebas atómicas | Alta |
| G-5 | Cifras de víctimas no verificables (fuente controlada por el adversario) | Magnitud posiblemente sesgada | Contraste con datos de aseguradoras/reguladores | Media |
| G-6 | CVE atribuidos por agregación de proveedor sin evidencia publicada | Riesgo de parchear por ruido | Verificar cada CVE contra informe con evidencia antes de priorizar | Media |
| G-7 | Sin datos sobre variantes Linux/ESXi/NAS con el detalle de la de Windows | Cobertura de detección incompleta en virtualización | Solicitar análisis específico | Alta |
| G-8 | **Sin IOC técnicos asociados al caso chileno** (la alerta nacional es conductual, sin hashes ni IP) | No podemos hacer retrohunt específico del incidente regional | Solicitar al CSIRT Nacional / ANCI los IOC bajo el marcado que corresponda; explorar canal sectorial | **Alta** |
| G-9 | **Cobertura desigual del resto de LATAM**: ausencia de datos ≠ ausencia de actividad | Subestimación del riesgo en la cadena de suministro regional | Monitorizar CERT de los países donde operamos o tenemos proveedores | Media |
| G-10 | **Desconocemos si nuestras credenciales corporativas figuran en volcados de infostealers** | Es el vector de acceso documentado en Chile, y es previo a cualquier explotación | Contratar o activar vigilancia de credenciales filtradas | **Crítica** |
| G-12 | **No se han pedido las solicitudes de desconexión de curso forzoso del operador del sistema eléctrico** que `KJ-16` y §O-6.2 citan de segunda mano | Es lo único que puede confirmar o descartar la identidad de la empresa reclamada y el alcance real del episodio | Solicitud documental al Coordinador Eléctrico Nacional, con los dos identificadores citados en §O-6.2 | **Alta** |
| G-13 | **De las entradas del censo que usamos, el 13,5 % no tiene descripción y el 8,5 % la tiene generada por una máquina** | Para esas entradas el campo de país es la única fuente de nacionalidad, y `KJ-15` demuestra que se equivoca en las dos direcciones | Recontar la victimología nacional sobre el subconjunto con descripción humana y publicar los dos recuentos por separado | Media |
| G-11 | Ámbito de aplicación de la Ley Marco y plazo exacto de reporte a la ANCI sin confirmar | Riesgo de incumplimiento en las primeras horas de un incidente | Consulta a Legal (decisión E-f) | **Alta** |

---

# ANEXOS

## Anexo A — Indicadores de compromiso

> ⚠ **Leer antes de usar.** Los indicadores siguientes son el componente de **menor
> valor y más perecedero** de este informe. El cifrador se recompila por víctima:
> los hashes son válidos para retrohunt, **no** para bloqueo preventivo. La defensa
> real está en §T-4 y §X-5.

### A.1 Hashes — cifrador y componentes

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Uso |
|---|---|---|---|---|
| SHA-256 | `22b38dad7da097ea03aa28d0614164cd25fafeb1383dbc15047e34c8050f6f67` | Cifrador Gentlemen | Alta | Retrohunt |
| SHA-256 | `f918535f974591ef031bd0f30a8171e3da27a6754e6426a8ba095f83195661c8` | `G_hlm7jj_windows_amd64.exe` | Alta | Retrohunt |
| herramienta | `078163d5c16f64caa5a14784323fd51451b8c831c73396b967b4e35e6879937b` | **PsExec embebido.** Tipo `herramienta` y no `SHA-256` **deliberadamente**: con tipo de hash entraría en `ioc_hash.txt`, que es una lista de bloqueo, y PsExec es utillaje legítimo de administración. La medida es el inventario, no el bloqueo | Alta | **No bloquear** — herramienta legítima |
| SHA-256 | `fe1033335a045c696c900d435119d210361966e2fb5cd1ba3382608cfa2c8e68` | Bitmap del fondo de escritorio | Alta | Retrohunt |
| SHA-1 | `c12c4d58541cc4f75ae19b65295a52c559570054` | Cifrador (muestra Trend) | Alta | Retrohunt |

### A.2 Hashes — evasión de EDR y drivers vulnerables

<!-- cti:ioc search="no" -->

| Tipo | Valor | Contexto | Uso |
|---|---|---|---|
| SHA-256 | `a348f5fa048a09188bd706fd3d4efca978990caf3355ecfee501c9f1e19c0efd` | `acronis.exe` (EDR killer) | Bloqueo |
| SHA-256 | `3c71537b64487bbf4d1793f72c75d332650d09a77b71e4d884ff15c266a847f6` | `y7D0.exe` (EDR killer) | Bloqueo |
| SHA-256 | `50f2cdf16f05da9253fa2d6eb60d5a42da14c02c551c0874c9e953d4119da69c` | `sophos.exe` (EDR killer) | Bloqueo |
| SHA-256 | `81053c2c3be8b7dbf7d5087dba05c940b3ee4fd95524272651c816b72c5a9443` | `g111.exe` (EDR killer) | Bloqueo |
| SHA-256 | `0be8f415a485b11747bcfd71c9cd9781e090354728f076791ed6845b69ed78fb` | `nogbc.sys` (driver vulnerable) | Lista de bloqueo de drivers |
| SHA-256 | `2d91a78e739891c9854c254f5b2a6b84c0e167dfa253466cbccd2cdd1c20145d` | `G11.sys` (driver vulnerable) | Lista de bloqueo de drivers |
| SHA-1 | `c0979ec20b87084317d1bfa50405f7149c3b5c5f` | `All.exe` (anti-AV) | Bloqueo |
| SHA-1 | `df249727c12741ca176d5f1ccba3ce188a546d28` | `Allpatch2.exe` (anti-AV a medida) | Bloqueo |
| SHA-1 | `e00293ce0eb534874efd615ae590cf6aa3858ba4` | `PowerRun.exe` (escalada) | Bloqueo |
| MD5 | `d65c293efb5e6d033c83b2ac472bf0cb` | SoftPerfect Network Scanner crackeado | Bloqueo |
| MD5 | `42c062d6299ca9f76554441a29429404` | `VCENTER.ps1` — desactiva HA/DRS y apaga VM | Bloqueo |

### A.3 Infraestructura de red

<!-- cti:ioc search="no" -->

| Tipo | Valor | Contexto | Confianza | Caducidad | **Acción permitida** |
|---|---|---|---|---|---|
| ipv4:puerto | `193.233.202[.]17:44729` | C2 (proxy SOCKS vía tarea programada) | Media | **Caducado — observación de 2025** | Solo retrohunt |
| ipv4:puerto | `77.110.122[.]137:37182` | C2 | Media | **Caducado — observación de 2025** | Solo retrohunt |

> **Advertencia operativa.** Solo se dispone públicamente de dos direcciones, ambas
> antiguas. El grupo usa VPS *bulletproof*, Amnezia VPN y Cloudflare Tunnel. **No
> construir la defensa sobre bloqueo de IP.** Además, bloquear infraestructura
> compartida —Cloudflare, MEGA, servicios de RMM— tiene impacto operativo:
> restringir por política de uso, no por lista negra.

### A.4 Artefactos de nombre (mayor vida útil que los hashes)

```
README-GENTLEMEN.txt · gentlemen.bmp · wipefile.tmp · share$ · 1.bat
All.exe · Allpatch2.exe · PowerRun.exe · ThrottleBlood.sys · viragt64.sys
avastrclone.exe · svchost32.exe · ChromeKB3.exe · userpassfort.py · VCENTER.ps1
locker_<6 caracteres>_windows_amd64.exe · G_<6 caracteres>_windows_amd64.exe
Cuentas backdoor en appliance: support_fortinet · badmin · forti-api · guest
Cuentas de dominio: MicrosoftSupporte
```

## Anexo B — Fuentes y valoración

> La numeración de esta tabla es propia del anexo y agrupa fuentes; no coincide
> con la de la lista bibliográfica del final del documento.

| # | Fuente | Fecha | Disciplina | Fiab. | Cred. | Sesgo declarado |
|---|---|---|---|---|---|---|
| 1 | Microsoft Security Blog — análisis del cifrador Go | 2026-05-28 | TECHINT (análisis de binario) | **A** | **1** | Telemetría propia amplia; promociona su producto |
| 2 | Unit 42 (Palo Alto) — «No Manners Here» | 2026-07-10 | TECHINT + OSINT | **A** | **2** | — |
| 3 | Sophos — «Ungentlemanly behavior» | 2026-09 | TECHINT + telemetría de IR | **A** | **2** | Base de casos propios, no representativa del universo |
| 4 | Trend Micro — «Unmasking The Gentlemen» | 2025-09-09 | TECHINT (caso de IR único) | **A** | **2** | **Un solo incidente**: no generalizar la victimología (Tailandia) |
| 5 | Huntress — TTP de evasión | 2026 | TECHINT | **A** | **2** | Sesgo hacia PYME |
| 6 | Group-IB — «Hastalamuerte / Gentlemen RaaS» | 2026 | CLOSINT + HUMINT | **B** | **2** | **Conflicto con la fuente 7 sobre liderazgo** y sobre el reparto 70/30 |
| 7 | KELA — análisis de la filtración interna | 2026-05-14 | CLOSINT (datos de origen adversario) | **B** | **3** | Material filtrado por un criminal; posible contaminación deliberada |
| 8 | Halcyon — evaluación de amenaza | 2026 (mediados) | OSINT comercial | **B** | **3** | Incentivo comercial a enfatizar la escala |
| 9 | Picus Security | 2026-07-06 | OSINT derivado | **B** | **3** | Derivado en gran medida de la fuente 1; **no es corroboración independiente** |
| 10 | FortiGuard Labs | 2026-09-15 | OSINT agregado | **B** | **4** | **Doble cautela:** listado de 14 CVE sin evidencia publicada por CVE; además el fabricante es el del producto que constituye el vector principal |
| 11 | ransomware.live | 2026-09-15 | OSINT (raspado de DLS) | **C** | **2** | **Fuente controlada por el adversario.** Contiene además un artefacto evidente («primera víctima: 2023-02-28»), que se descarta |
| 12 | Darkfield / SOCRadar / Smarttech247 | 2026 | OSINT (raspado de DLS) | **C** | **3** | Metodologías de recuento divergentes |
| **13** | **CSIRT Nacional / ANCI (Chile) — alerta `AIA26-00012`** | 2026-02-10 | **CERT nacional oficial** | **A** | **1** | Máxima fiabilidad y autoridad en el ámbito chileno. Refleja incidentes **reportados** en Chile: no es una muestra del universo global |
| **14** | **CronUp Ciberseguridad (Chile) — «Chile en el radar del ransomware»** | 2026-02-26 | OSINT + monitorización propia (ATRc®) | **A** | **2** | Proveedor nacional con monitorización continua del país; la mejor cobertura disponible del escenario chileno. Proveedor comercial de servicios de CTI |
| **15** | **CronUp — Panorama semanal de ciberseguridad** | 2026-09-04 | OSINT + ATRc® | **A** | **2** | Dato más reciente disponible sobre el pico de agosto de 2026 |
| **16** | ESET WeLiveSecurity (C. Ali Bravo) — expansión LATAM | 2026-03-26 | OSINT + TECHINT | **B** | **2** | Fuente regional con investigación propia; base de telemetría con fuerte implantación en LATAM |
| **17** | a3sec — boletín de alerta regional | 2026-04-07 | OSINT derivado | **B** | **3** | Integrador regional; contenido en parte derivado de las fuentes 4 y 16 — **no es corroboración independiente** |
| — | securityarsenal · tech-insider · decryptiondigest · bmsp.tech · paubox | 2026 | OSINT derivado | **D** | **4** | Contenido derivado sin investigación original. **No usados como base de ningún juicio** |

### B.1 Nota sobre la discrepancia de cifras

| Fuente | Cifra | Fecha de corte |
|---|---|---|
| Group-IB | 94 | 2025-09 |
| Halcyon | ~300 (66+ países) | 2026 (mediados) |
| KELA | 328 (ene–may) | 2026-05 |
| Unit 42 | 580 (77 países) | 2026-07-07 |
| Sophos | 683 | 2026-07 |
| Darkfield | 838 | 2026-09-09 |
| ransomware.live | 868 | 2026-09-15 |
| Smarttech247 | ~330 (70+ países) | 2026-09 |
| — *sin publicar* — | **>1.570** (servidor C2 incautado) | 2026 |

**Valoración:** la serie temporal es internamente coherente salvo la fuente 12,
cuya cifra parece corresponder a un corte anterior o a un criterio de recuento
distinto. Se adopta **~868 como cifra de referencia a 2026-09-15**, con la
advertencia explícita de que procede del sitio del propio adversario, y que la
cifra de 1.570 —de fuente única, no corroborada— sugiere que las víctimas reales
podrían casi doblar a las publicadas.

### B.2 Nota sobre la convergencia y divergencia regional

Las fuentes 13 a 17 **convergen** con las internacionales en lo esencial —el actor,
su modelo de doble extorsión, su presencia en la región— y **divergen** en el
vector de acceso predominante: el CERT chileno documenta cuentas válidas con
credenciales de infostealers y RDP, mientras los proveedores globales priorizan la
explotación de CVE en appliances de borde.

Esta divergencia **eleva la confianza en el perfil combinado** en lugar de
reducirla: dos observadores con visibilidad distinta describen dos vías de entrada
que coexisten. La conclusión defensiva es acumulativa, no alternativa —hay que
cerrar ambas—, y así se refleja en §Estratégico E-4 y §Técnico X-8.

## Anexo C — Léxico de probabilidad y confianza

**Probabilidad estimativa** — cuán probable es que el hecho sea cierto:

| Término | Rango |
|---|---|
| Remoto / casi con certeza no | 1–5 % |
| Muy poco probable | 5–20 % |
| Poco probable | 20–45 % |
| Posibilidad real | 45–55 % |
| Probable | 55–80 % |
| Muy probable | 80–95 % |
| Casi con certeza | 95–99 % |

**Nivel de confianza** — cuán sólida es la base analítica:

| Nivel | Criterio |
|---|---|
| Alta | Varias fuentes de calidad corroboradas, sin brechas relevantes |
| Moderada | Fuentes creíbles con corroboración parcial o brechas conocidas |
| Baja | Fuente única, sin corroborar, o dependiente de supuestos |

## Anexo D — Marcos empleados

MITRE ATT&CK · Cyber Kill Chain · Pirámide del Dolor (Bianco) · ICD 203
(estándares analíticos) · Técnicas Analíticas Estructuradas: ACH, verificación de
supuestos clave, pre-mortem · TLP 2.0 · PAP · Admiralty Code (OTAN)

## Anexo E — Paquete legible por máquina

Pendiente. Generar bundle STIX 2.1 y evento MISP con los indicadores del Anexo A,
aplicando las taxonomías `tlp`, `PAP`, `admiralty-scale` y `estimative-language`, y
**fijando fecha de caducidad en los objetos de red** conforme a las advertencias
de A.3.

## Anexo F — Control de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| **1.10** | **2026-12-26** | **Se retiran las dos fechas de caza del informe.** El campo «fecha de ataque» de este actor registra sus sesiones de publicación, no las intrusiones (`KJ-20`, §E-2.7). **Se modifican `KJ-11`, `KJ-14` y el cierre de `KJ-19`**, y quedan retiradas `H-14`, `H-15` y el aviso de §E-2.4, que se conservan marcados. Se añade `KJ-21`: tres bancos provinciales argentinos del mismo grupo controlante reclamados en catorce días, sin confirmar y sin nombrar. Se registra la tanda de 61 reclamaciones del 25-12-2026 y se corrigen tres de sus cinco etiquetas regionales de país: la de Bolivia es argentina, y otras dos son de Canadá y de Portugal. Se ponen al día la versión y la caducidad de la cabecera, que seguían en 1.5 y 2026-12-15. **No se extiende `caduca`: no se ha revalidado ningún juicio técnico** |
| **1.9** | **2026-12-21** | **La cadencia de las tandas no era del actor: era del recolector, y se retira como medida.** El intervalo entre entradas consecutivas dentro de una tanda de este actor es una constante de **20,8 a 21,0 segundos** desde mediados de junio de 2026, repetida en **doce tandas de tamaños entre 13 y 50 entradas**, con desviación típica de **0,12 segundos sobre 22 entradas**; los «nueve minutos y dos segundos» de `KJ-11` y los «catorce minutos y cuarenta y cinco segundos» de `KJ-14` son 26 y 43 intervalos de esa constante. La constante es **del sitio recorrido y no del actor** —unos 36 s para `clop`, 34 para `safepay` en ocho tandas de ocho meses, 19 para `incransom`— y **cambia para el mismo actor con la configuración del observador**. Alcance medido antes de anunciarlo: **127 de los 156 racimos de ocho o más entradas del censo de 2026 (81,4 %) caen en la banda de 12 a 40 segundos por entrada, y 39 tienen desviación típica por debajo de un segundo**. **Se MODIFICAN `KJ-11` y `KJ-14`**: cae la cifra de ritmo y la inferencia de «proceso de publicación automatizado» que se apoyaba en ella, **se mantienen intactos el volumen por día y la fecha de ataque común**, que se apoyan en otro campo. Se añade **`KJ-17`** con la medición y con la corroboración externa que no depende de nuestros datos —un tercero advierte que la ventana del rastreador es cuándo capturó las entradas, no cuándo el grupo las publicó, y sitúa las publicaciones dos días antes a lo largo de unas cuatro horas—. Se añade **`KJ-18`**: **635 de sus 1.185 entradas del censo de 2026 (53,6 %) llevan en la descripción un enlace a un agregador comercial de perfiles de empresa**, y **635 de las 647 que lo llevan en todo el censo son suyas (98,1 %)**, que es el control que hace del dato una propiedad del actor y no del recolector; la práctica se abandona en octubre de 2026. Se añade **`KJ-19`** con la tercera tanda masiva, la del **17-12-2026**: **31 entradas, 30 con dominio, 0 con captura**, dos regionales —**Vale**, Brasil, minería, 1,1 TB reclamados, y **Cemex**, México, cemento, 3,9 millones de ficheros— **ninguna confirmada ni negada por su organización**, más Intel, Digital Realty y un embotellador independiente de Coca-Cola en Florida; **y el patrón de fecha de ataque común NO se repite** (11 de 31 frente a 23 de 27 y 33 de 44), de modo que la lectura de campaña comprimida no se extiende a esta tanda. Se añade **§E-2.6** con las tres mediciones y un tercer control: **3 de los 30 dominios ya estaban reclamados por otra marca** dentro del mismo censo. **Caducidad NO extendida:** añadir victimología y corregir una lectura no es revalidar los juicios técnicos, que siguen siendo los del 01-12-2026 |
| **1.8** | **2026-12-06** | **La segunda tanda masiva en cinco días, y la corrección del recuento chileno en las dos direcciones.** Se añaden §E-2.5, §O-6.2, `H-15` y tres juicios. **`KJ-14`: 44 reclamaciones en 14 min 45 s el 04-12-2026** —24 países, nueve latinoamericanas, 33 de las 44 con el 02-12-2026 como fecha de ataque común—, a un ritmo de publicación idéntico al de la tanda de 27 del 30-11-2026, lo que hace de la cadencia de cinco días un objeto de caza y da una segunda fecha concreta. **Y se desmiente de paso una cifra de récord de tercero**: un artículo del 26-10-2026 fijaba el máximo de este actor en 41 en un día, y nuestro propio histórico tiene 50 el 31-10-2026 y 44 el 04-12-2026, así que la tanda de hoy es la segunda y no la primera. **`KJ-15`: el recuento chileno pasa de 9 a 11, y el error iba en las dos direcciones** — `encisoltda.com`, contada como chilena, se describe como empresa colombiana de Dosquebradas; y dos organizaciones chilenas estaban archivadas bajo etiqueta de **México** (`espinos.energy`, generadora de ~260 MW) y de **Alemania** (`verbux.com`, informática de Providencia, con dominio `.cl` propio que el censo no usó). Buscar la segunda dirección obliga a leer las 10.155 entradas del censo y no sólo las 48 etiquetadas de Chile, y de las siete candidatas sólo dos resisten el examen. **`KJ-16`: una de las once es una generadora eléctrica, y el Coordinador Eléctrico Nacional registró el 27-08-2026 la indisponibilidad de las centrales térmicas Olivos y Espinos (Los Vilos) por «pérdida de supervisión y telecontrol» a causa de ataque cibernético, comunicada por el centro de control «Espinos (Potencia)»** — más un parque solar de 103 MW con su batería al 0 % durante dos meses y un transformador de 220/23 kV, ninguno de los dos atribuido a nadie. **La fuente sectorial no atribuye el incidente a ningún grupo y este informe no lo atribuye:** se publica la coincidencia de nombre, lugar y semana como **probable** identidad de empresa y **no evaluada** causalidad, con la brecha documental que lo resolvería nombrada en `G-12`. Se añade `G-13` con el estado medido del campo de descripción del censo. **Caducidad NO extendida:** esta versión añade victimología y no revalida ningún juicio técnico |
| **1.7** | **2026-12-01** | **Revalidación para evitar la caducidad del 2026-12-15.** Se añade §O-2.2 con el alcance exacto de lo comprobado, y dos juicios. **`KJ-13`: el cifrador autopropagante —el juicio central de este informe— queda confirmado por el análisis de un fabricante de mayo de 2026** titulado «disección de un cifrador autopropagante en Go», con **XChaCha20 y mecanismos de clave Curve25519**, módulo de autopropagación e indicadores, y alcance **Windows, Linux, almacenamiento conectado en red y BSD con motor separado para ESXi**. Se añade al inventario del operador **`GentleKiller`, una suite centralizada de neutralización de EDR ofrecida como servicio a los afiliados**, y **un fondo compartido de dispositivos FortiGate comprometidos y credenciales de VPN validadas**: lo que el operador vende **no es el cifrador sino el conjunto**, de modo que un afiliado poco hábil obtiene aquí un resultado que no sabría construir. **`KJ-12`: no se le ha identificado capacidad de día cero** —explota vulnerabilidades publicadas con prueba de concepto disponible—, **y ése es el juicio más útil de la revalidación porque convierte la ventana de parcheo en una defensa eficaz contra este actor**; se consigna expresamente que es **ausencia de evidencia y no evidencia de ausencia**. Se añade **`GOLD SHERWOOD`** (Sophos) a la tabla de alias de `O-1` como equivalente. Curva medida: **1.066 en 2026, 110 en noviembre, 40 en los últimos siete días, sin declive** — lo contrario de `CTI-2026-046`. **Ninguna acción policial** contra este actor, a diferencia de Qilin. **`caduca` SE EXTIENDE a 2027-02-01 con revalidación PARCIAL declarada:** NO se han revalidado los indicadores del `Anexo A` —incluidos los de la alerta `AIA26-00012`, cuya caducidad efectiva es la de cada indicador—, ni `CVE-2025-7771` en `ThrottleStop.sys` ni el resto del BYOVD de `T-2`, ni `H-13`, ni el estado de las dos reivindicaciones de alto perfil de `E-2.2`. **Se añade la hipótesis de caza `H-14`** sobre el lote del 25-11-2026, que `KJ-11` dejaba planteado sin dueño, y que **no distingue** entre explotación masiva y lote de accesos comprado pero **sí dice qué señal separa las dos** —ráfaga de explotación frente a inicio de sesión válido sin fase previa—. Es **el único elemento de esta revalidación con caducidad real**: los registros de VPN del 24 al 26 de noviembre rotan en treinta a noventa días |
| **1.6** | **2026-12-01** | **La campaña en tanda del 30-11-2026, corroborada por una segunda fuente, y el delta de victimología.** Se añade §E-2.4 y `KJ-11`: **27 reclamaciones observadas en nueve minutos y dos segundos** (08:18:23 → 08:27:25 UTC), **catorce países**, **27 de 27 con dominio**, **0 de 27 con captura**, y **23 de las 27 declarando la misma fecha de ataque, el 25-11-2026**; más una tanda menor de 13 entradas en cuatro minutos el 24-11. **Cinco de las veintisiete son latinoamericanas** —Brasil ×2, incluida una de gobierno y defensa; Colombia ×2, incluida una de salud; México ×1—, todas con dominio y **sin nombres reproducidos** conforme a `CTI-2026-048` §E-4. **Una fuente independiente describe la misma campaña como 37 víctimas en menos de 48 horas y nombra la víctima colombiana de salud**, de modo que la compresión temporal está corroborada por dos mediciones que no comparten datos. Delta del censo: **1.066 víctimas de 2026 y 132 latinoamericanas** (frente a 1.020 y 129 el 19-11), con **Chile sin cambio en 9** — el actor sigue ganando en amplitud y no en Chile. **Se añade la lectura nueva de dos filas de §E-2.3** a la luz de `CTI-2026-046` §O-3.2: la coincidencia del `41 %` deja de ser sólo una propiedad del actor y pasa a ser **la razón por la que su campo de fecha es informativo** —es el segundo actor menos relleno de la cartera tras `settra`—, y la divergencia `19 / 41` de ×2,2 se marca como **real y no artefacto** por ese mismo motivo. **No se extiende `caduca`:** sigue en 2026-12-15 —a catorce días—, porque esta versión añade victimología y una campaña, y no revalida los juicios técnicos de septiembre. **Queda pendiente la decisión de reemisión antes de esa fecha** |
| **1.5** | **2026-11-21** | **Alineamiento con MITRE ATT&CK v20.1.** ATT&CK reorganizó la matriz y este informe citaba identificadores que la fuente ha **revocado**: `T1070.001` → `T1685.005`, `T1562.001` → `T1685`, `T1562.004` → `T1686`. **Y corrige dos errores de origen que la comprobación contra el catálogo destapó:** `T1548.008` **no existe en ATT&CK**, y el procedimiento que describía —CVE-2025-7771 en `ThrottleStop.sys`, un controlador firmado y vulnerable— es `T1068`; y `T1562.008` era *Disable Cloud Logs*, mientras que el procedimiento escrito (`wevtutil`, registro AutoLogger/GlobalLogger de WMI) es el de eventos de **Windows**, de modo que migra a `T1685.001` y no a `T1685.002` como indicaría la tabla de revocación. **No se extiende `caduca`: se ha puesto al día la nomenclatura de los TTP, no revalidado ningún juicio.** Lo comprueba en adelante la familia `G7` de `tools/cti_gate.py` | Célula CTI |
| 1.0 | 2026-09-15 | Emisión inicial. Todo-fuente externa; §O-4 pendiente de telemetría propia |
| 1.1 | 2026-09-15 | **Incorporación del eje regional Chile/LATAM** (fuentes 13–17): nuevo KJ-7; §E-2.1 con contexto chileno y obligación regulatoria; §O-6.1 con cronología regional y contraste con la alerta `AIA26-00012` del CSIRT Nacional; hipótesis de caza H-10 a H-12; detecciones D-13 y D-14; decisiones E-f a E-h; brechas G-8 a G-11. **Cambio de juicio:** el acceso inicial deja de considerarse exclusivamente por explotación de CVE — se añade la vía de cuenta válida con credenciales de infostealer como concurrente y no cubierta por el parcheo |
| 1.4 | 2026-11-19 | **Medición propia de victimología** sobre un rastreador público (§E-2.3, nuevos `KJ-9` y `KJ-10`): **1.020 víctimas reclamadas en 2026, 129 latinoamericanas en dieciséis países de la región y 90 países en total** —las dos cifras de dispersión más altas de la cartera—, con nueve víctimas chilenas. **Y una corrección de impresión que la comparación obliga a hacer: en exposición chilena este actor es el SEGUNDO**, con nueve frente a las veinte de Qilin; su dato regional central no es Chile sino **la amplitud**. **Se eleva `KJ-6` de confianza baja a moderada** y se recalcula su cifra del 45 % al **54 %**, porque el denominador es ahora medición propia (1.020 en lugar de ~868) y porque **la ficha del rastreador corrobora por su cuenta la cifra de más de 1.570 víctimas reveladas por un servidor de mando y control comprometido**, convirtiendo una fuente única en dos concordantes. Se añaden además tres elementos del inventario publicado que no estaban: **la cadena completa de relevo de NTLM** —de la que sale la nueva hipótesis de caza `H-13`, que **funciona contra sistemas totalmente parcheados** y se cierra con configuración—, **`Velociraptor` usado ofensivamente**, cuya presencia puede confundirse con trabajo del propio equipo de seguridad, y **`Censys` y `Shodan`** como reconocimiento que no deja rastro en nuestros registros. **La caducidad no se extiende**: sigue en 2026-12-15 | Célula CTI |
| 1.3 | 2026-11-19 | **Actualización de victimología con las dos reivindicaciones de alto perfil de noviembre de 2026** (§E-2.2, nuevo `KJ-8`, cuatro filas nuevas en §O-6, fuentes 23–26). **La de NVIDIA está listada y no está confirmada**: sin ficheros de muestra, sin documentos y sin cifra de rescate, con negativa específica de la compañía sobre sus propios sistemas y con dos proveedores suyos listados semanas antes — de donde sale la hipótesis de que el grupo tenga material de un proveedor y haya listado la marca del cliente. **La de DirecTV no aparece en ninguna fuente** y se consigna como no corroborada con lo que se buscó, en lugar de omitirse. Se añaden los disparadores `I-a` a `I-d`. **La caducidad NO se extiende**: sigue en 2026-12-15, porque esta versión añade victimología y no revalida los juicios técnicos del documento, que son de septiembre de 2026 y necesitan revisión propia. **Sin cambios en los indicadores del Anexo A** |
| 1.2 | 2026-11-16 | **Reclasificación de TLP:AMBER a TLP:CLEAR** por decisión del emisor, para publicación en el repositorio abierto `cti_daily`. Verificado previamente que el documento no contiene referencias a la organización emisora ni a marcas asociadas, telemetría propia, direccionamiento interno, nombres de personas ni datos de terceros. **Sin cambios en los juicios analíticos ni en los indicadores.** Se mantiene PAP:AMBER |

## Anexo G — Realimentación del consumidor

| Pregunta | Respuesta |
|---|---|
| ¿Respondió a su requisito? | |
| ¿Qué decisión tomó o cambió? | |
| ¿Qué faltó? | |
| ¿Llegó a tiempo? | |

---

## Fuentes consultadas

1. [Microsoft Security Blog — The Gentlemen ransomware: dissecting a self-propagating Go encryptor](https://www.microsoft.com/en-us/security/blog/2026/05/28/the-gentlemen-ransomware-dissecting-a-self-propagating-go-encryptor/) (2026-05-28)
2. [Unit 42 — No Manners Here: The Ruthless Rise of The Gentlemen Ransomware](https://unit42.paloaltonetworks.com/the-gentlemen-ransomware/) (2026-07-10)
3. [Sophos — Ungentlemanly behavior: Insights into a ransomware operation](https://www.sophos.com/en-us/blog/ungentlemanly-behavior-insights-into-a-ransomware-operation) (2026-09)
4. [Trend Micro — Unmasking The Gentlemen Ransomware](https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/unmasking-the-gentlemen-ransomware) (2025-09-09)
5. [Huntress — The Gentlemen Ransomware: Defense Evasion TTPs](https://www.huntress.com/blog/the-gentlemen-ransomware-defense-evasion-ttps)
6. [Group-IB — How Hastalamuerte Operates: The Gentlemen's Attack Methods](https://www.group-ib.com/blog/hastalamuerte-gentlemen-raas-ttps/)
7. [KELA — Inside The Gentlemen Leak](https://www.kelacyber.com/blog/the-gentlemen-ransomware-internal-chat-leak-analysis-2026/) (2026-05-14)
8. [Halcyon — Threat Assessment: The Gentlemen Ransomware Group](https://www.halcyon.ai/ransomware-research-reports/threat-assessment-the-gentlemen-ransomware-group)
9. [Picus Security — How The Gentlemen Ransomware Spreads and Encrypts Entire Networks](https://www.picussecurity.com/resource/blog/how-the-gentlemen-ransomware-spreads-and-encrypts-entire-networks) (2026-07-06)
10. [FortiGuard Labs — The Gentlemen Ransomware Threat Actor](https://www.fortiguard.com/threat-actor/6387/the-gentlemen-ransomware) (2026-09-15)
11. [Ransomware.live — Thegentlemen](https://www.ransomware.live/group/Thegentlemen) (2026-09-15)
12. [SOCRadar — Inside The Gentlemen Ransomware Leak](https://socradar.io/blog/gentlemen-ransomware-leak/)
13. [Smarttech247 — Escalated Activity from The Gentlemen Ransomware Group](https://www.smarttech247.com/threat-intel-reports/escalated-activity-from-the-gentlemen-ransomware-group)
14. [Darkfield — thegentlemen ransomware group](https://darkfield.orizon.one/groups/thegentlemen)
15. [BankInfoSecurity — Tables Turned: Gentlemen Ransomware Group Suffers Data Leak](https://www.bankinfosecurity.com/tables-turned-gentlemen-ransomware-group-suffers-data-leak-a-31654)

### Fuentes regionales — Chile y Latinoamérica

16. [CSIRT Nacional / ANCI (Chile) — Alerta AIA26-00012: The Gentlemen Ransomware](https://csirt.gob.cl/alertas/aia26-00012/) (2026-02-10, TLP:CLEAR)
17. [CronUp Ciberseguridad — Chile en el radar del ransomware: meses que cambiaron el escenario](https://www.cronup.com/chile-en-el-radar-del-ransomware-meses-que-cambiaron-el-escenario/) (2026-02-26)
18. [CronUp Ciberseguridad — Panorama de ciberseguridad: semana del 31 de agosto al 04 de septiembre de 2026](https://www.cronup.com/panorama-de-ciberseguridad-semana-del-31-de-agosto-al-04-de-septiembre-de-2026/) (2026-09-04)
19. [CronUp Ciberseguridad — Panorama de ciberseguridad: semana del 24 al 28 de agosto de 2026](https://www.cronup.com/panorama-de-ciberseguridad-semana-del-24-al-28-de-agosto-de-2026/)
20. [ESET WeLiveSecurity — The Gentlemen: la nueva generación de ransomware que ataca a medida](https://www.welivesecurity.com/es/ransomware/the-gentlemen-la-nueva-generacion-de-ransomware-que-ataca-a-medida/) (2026-03-26)
21. [a3sec — «The Gentlemen»: la creciente operación de RaaS constituye una grave amenaza en América Latina](https://a3sec.com/alertas/the-gentlemen-ransomware-as-a-service-amenaza-en-america-latina) (2026-04-07)
22. [NetProvider — Ransomware en Chile y Latinoamérica 2026: ataques que cambiaron el escenario](https://www.netprovider.com/post/ransomware-en-chile-2026-ataques-que-cambiaron-el-escenario) (2026-03-10) — *fuente derivada, cita a CronUp*

### Fuentes de la actualización de noviembre de 2026 (versión 1.3)

23. [BleepingComputer — NVIDIA investigating Gentlemen ransomware breach claims](https://www.bleepingcomputer.com/news/security/nvidia-investigating-gentlemen-ransomware-breach-claims/) (2026-11) — **fuente de la declaración de la compañía**: no ha encontrado indicio de afectación de sus sistemas o redes, e investiga un incidente separado en un proveedor de servicios
24. [SecurityWeek — Nvidia Responds to Gentlemen Ransomware Claim](https://www.securityweek.com/nvidia-responds-to-gentlemen-ransomware-claim/) (2026-11) — corrobora la respuesta de la compañía y la ausencia de muestras en el listado
25. [Check Point Research — Thus Spoke…The Gentlemen](https://research.checkpoint.com/2026/thus-spoke-the-gentlemen/) (2026) — sitúa al grupo entre los de mayor volumen del mercado
26. [Ransomware.live — Thegentlemen](https://www.ransomware.live/group/thegentlemen) (2026-11-18) — recuento de 1.123 reivindicaciones en 95 países. **Recuento de reivindicaciones, no de brechas verificadas**

### Fuentes de la actualización del 26 de diciembre de 2026 (versión 1.10)

27. Skylance Security, aviso global del 2026-12-04 sobre la primera reclamación bancaria — detección independiente a las 09:48 UTC y composición del grupo bancario. Título y enlace omitidos porque nombran a la entidad
28. [Galaxy Warden — rastreador de The Gentlemen](https://www.galaxywarden.com/blog/threat/gentlemen) (consultado el 2026-12-26) — fecha el 22 y el 23-12 entradas que el censo recogió el 25
29. La Mecha (prensa regional argentina), 2026-12-16 y 2026-12-18 — respuesta del banco; no pudo comprobar la base en venta. Títulos y enlaces omitidos por el mismo motivo
30. CiberLATAM, 2026-12-25, nota que atribuye uno de los bancos a Bolivia — **contradicha por la ficha del propio actor**, que describe un banco argentino. Enlace omitido por el mismo motivo
