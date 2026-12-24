---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-061"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "Estados Unidos 44 % en 2026 · **Chile: 1 reclamación, mal clasificada como Brasil** · 32 latinoamericanas en el histórico"
niveles: ["Estratégico", "Operacional", "Técnico"]
autor: "Célula CTI"
actor: "DragonForce · dragonforce"
fecha: "2026-11-19"
caduca: "2027-01-22"
distribucion: "Revalidado el 2026-12-23 con medición propia sobre un segundo rastreador, ransomware.live. **La afirmación de que no tenía relevancia chilena queda refutada**: hay una reclamación contra una empresa chilena del 29-06-2026 que el rastreador rotula como brasileña (`KJ-6`). La marca lleva 54 días sin publicar, el silencio más largo de su historia, y sus veinte sitios siguen caídos, sin que conste detención ni cierre (`KJ-3`). El modelo de marca propia para afiliados queda documentado por Sophos y Acronis (`KJ-1`). Se añade el mapa ATT&CK, con análisis de terceros. La caducidad se extiende 30 días, a 2027-01-22: el cese no se puede confirmar ni descartar (`E-6`). No se reproduce ningún nombre de víctima. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-061

## Cincuenta y cuatro días en silencio, y una reclamación chilena que el rastreador atribuye a Brasil

### La marca se apagó tras un declive de seis meses. Que la operación haya cesado no está acreditado, porque sus afiliados pueden publicar con nombre propio

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-061` |
| Versión | 1.1 — 2026-12-23 |
| Tipo | Perfil de operación de extorsión |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Fecha de emisión | 2026-11-19 |
| Caducidad | 2027-01-22 |
| Niveles | Estratégico · Operacional · Técnico |
| Actor | DragonForce · dragonforce |
| Entradas | 144 en la ventana de emisión (cti.fyi) · **667 en el histórico, ninguna desde el 30-10-2026** (ransomware.live) |
| Infraestructura | **20 sitios · 0 disponibles** · 54 días sin publicar |
| Hallazgo principal | **Silencio récord de la marca**, y un recuento que sigue siendo un suelo |
| Relevancia regional | **1 reclamación chilena** (29-06-2026) · 32 LATAM en el histórico (4,8 %) |
| Autor | Célula CTI |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** *(modificado en 1.1)* **Su recuento de víctimas es un suelo, porque sus afiliados pueden publicar con marca propia; el tamaño de lo oculto no se conoce.** El modelo ya no descansa en una ficha de proveedor: **Sophos** documenta que los afiliados operan «bajo sus propias marcas» con la infraestructura de DragonForce, y **Acronis** halló muestras de Devman generadas con su constructor. En cambio, la prueba de la versión 1.0 pierde fuerza. Devman declaró en 2025 que había dejado DragonForce meses antes, de modo que sus 184 entradas **no se pueden sumar** a las de la matriz. Y RansomBay, la marca que el catálogo vincula a DragonForce, no tiene ninguna entrada propia. Valoramos **muy probable** *(80–95 %)* que el modelo exista y **posible** *(40–60 %)* que esconda un volumen relevante. **Confianza: moderada.** *Consecuencia:* las cifras de esta marca son lo que ella publicó, no lo que la operación produjo, y la diferencia no se puede estimar. *Base:* Sophos, Acronis y ANY.RUN, leídos en original, y medición propia (`E-2`).

**KJ-2.** *(modificado en 1.1: se rebaja la probabilidad)* **Una cifra de víctimas de un sitio de filtración no es una medida: puede inflar o puede ocultar.** La inflación está medida en tres expedientes de la cartera. La ocultación se deduce del modelo de `KJ-1` y no se ha observado una víctima concreta que falte. Valoramos **muy probable** *(80–95 %)* que ambos mecanismos estén presentes; la versión 1.0 decía *casi con certeza*, más de lo que `KJ-1` permite. **Confianza: moderada.** *Consecuencia:* toda comparación de volumen entre actores debe controlar los dos efectos, **y también la fuente**: en la misma ventana, dos rastreadores dan 144 y 151 entradas de esta marca, y 3 y 12 latinoamericanas. *Base:* `CTI-2026-050`, `056` y `060`, y medición propia (`E-2.2`).

**KJ-3.** *(revalidado y reforzado en 1.1)* **La marca lleva 54 días sin publicar, el silencio más largo de sus tres años, y sus veinte sitios siguen caídos.** Su mayor pausa anterior fue de 44 días, a comienzos de 2024; en 2026 no había pasado de trece. No fue un corte repentino: publicó 148 entradas en el segundo trimestre, 69 en el tercero y 10 en octubre. Otros dos rastreadores coinciden en que no hay nada posterior al 30 o 31 de octubre. **No encontramos detención, incautación ni anuncio de cierre.** Valoramos **probable** *(55–80 %)* que la marca haya dejado de operar como sitio de publicación y **posible** *(40–60 %)* que la operación siga por otras vías. **Confianza: alta para el silencio, baja para su causa**, porque con el sitio caído los rastreadores tampoco verían entradas nuevas. *Consecuencia:* no dar por desaparecida la amenaza: su cifrador y sus afiliados no dependen de ese sitio. *Base:* ransomware.live, RansomLook y Breachsense, 23-12-2026 (`E-3`).

**KJ-4.** *(revalidado en 1.1 con otra fuente, y acotado)* **Mientras publicó, lo hizo de forma repartida: 56 días de actividad en la ventana, con mediana de una entrada diaria.** El segundo rastreador confirma el patrón, con un pico de 23 el 27 de mayo. La diferencia con los demás era menor de lo que decía la versión 1.0: `krybit` tiene 54 días en esta fuente y no 14, porque las tandas de noviembre **eran cargas acumuladas de cti.fyi**. El retraso de cero días entre fecha declarada y descubrimiento no se usa ya como dato del actor, porque mide al rastreador. Valoramos **casi con certeza** *(≥99 %)* el recuento. **Confianza: alta.** *Consecuencia:* el reparto es compatible con varios operadores en paralelo, pero **no lo demuestra**. *Base:* medición propia (`O-3`).

**KJ-5.** *(revalidado en 1.1 con otra fuente)* **Sólo dos de sus veinte direcciones llevan prefijo legible, de modo que buscar por prefijo encuentra una décima parte.** El catálogo de ransomware.live contiene las mismas veinte cifras y las mismas dos direcciones con prefijo. **La sede de publicación desde septiembre de 2026 no es una de ellas**: las 22 últimas entradas salieron de `xjhmtitnrdrg…`, que la versión 1.0 no recogía. Valoramos **casi con certeza** *(≥99 %)* la observación. **Confianza: alta.** *Consecuencia:* usar el prefijo como única vigilancia daría falsa tranquilidad. *Base:* medición propia (`O-4`, `A.1`).

**KJ-6.** *(refutado y sustituido en 1.1)* **Sí tiene relevancia chilena: el 29 de junio de 2026 reclamó una empresa chilena de programas para el agro.** La versión 1.0 decía «ninguna chilena». La entrada está en ransomware.live, pero **con Brasil como país**, y por eso ningún filtro por país la encuentra. Un aviso de proveedor y un investigador la identifican como chilena, y sus ofertas de empleo la sitúan en Santiago. En la misma ventana hay 12 entradas latinoamericanas de 151 (7,9 %), no 3 de 144, y 32 en el histórico. Valoramos **muy probable** *(80–95 %)* que la empresa sea chilena; no estimamos si la intrusión ocurrió, porque sólo hay reclamación. **Confianza: moderada.** *Consecuencia:* prioridad baja mientras dure el silencio, pero **un cero por país en un rastreador no prueba ausencia**: hay que buscar también por nombre, dominio y prensa. *Base:* medición propia, DeXpose y búsqueda abierta (`E-4`).

**KJ-7.** *(modificado en 1.1)* **Las reclamaciones que comparte con Devman tienen una dirección clara, y eso apunta a traspaso y no a publicación simultánea.** Cuatro víctimas aparecieron primero en Devman, entre el 28 de enero y el 2 de febrero de 2026, y después en DragonForce, entre 25 y 33 días más tarde. **Devman dejó de publicar el 4 de febrero.** La versión 1.0 conocía una coincidencia y la leyó como dos caras de la misma operación. Las 24 víctimas contestadas de cti.fyi no se pueden repetir; en el censo de 2026 medimos 21 coincidencias de dominio con 12 grupos, seis de ellas con TheGentlemen. Valoramos **probable** *(55–80 %)* que los casos de Devman pasaran a DragonForce tras su parada, por reincorporación o por cesión de los datos. **Confianza: moderada para la secuencia, baja para la causa.** *Consecuencia:* quien haya sufrido a una marca que cierra puede reaparecer en otra semanas después. *Base:* medición propia (`O-5`).

**KJ-8.** *(nuevo en 1.1)* **En intrusiones con su cifrador se ha visto un canal de mando oculto en los servidores de Microsoft Teams, que un bloqueo por destino no detecta.** Symantec describió en junio de 2026 una puerta trasera que pide un acceso anónimo de Teams y usa sus servidores de retransmisión para enlazar con el atacante. Lab52 describió en octubre una segunda, con MQTT como canal de reserva. En el mismo caso de Symantec se usaron **controladores vulnerables firmados** para detener las defensas. Valoramos **muy probable** *(80–95 %)* que la técnica se usara en al menos una intrusión con DragonForce, y **posible** *(40–60 %)* que sea común entre sus afiliados. **Confianza: moderada**, porque la atribución es de proveedor. *Consecuencia:* alertar cuando un proceso que no sea Teams conecte con sus servidores de retransmisión, y activar la lista de controladores vulnerables bloqueados. Sirve contra cualquier actor, aunque esta marca no vuelva. *Base:* Symantec y Lab52, leídos en original (`X-1`).

---

## 2. Resumen ejecutivo

**Al 23 de diciembre de 2026 DragonForce lleva 54 días sin publicar.** Es su silencio más largo desde que se le sigue, en diciembre de 2023, y llega tras un declive: 148 entradas en el segundo trimestre, 69 en el tercero y 10 en octubre. Sus veinte sitios siguen caídos. No hemos encontrado detención ni anuncio de cierre.

**Eso no equivale a que la operación haya terminado.** DragonForce alquila su cifrador y su infraestructura a afiliados que pueden publicar con su propia marca. Si siguen activos, sus víctimas aparecen en otro sitio o no aparecen.

El modelo está hoy mejor documentado que en noviembre: lo describen Sophos y Acronis, y no sólo una ficha anónima. Lo que ha perdido peso es la prueba propia de la versión 1.0, porque el afiliado que se usó de ejemplo, Devman, declaró en 2025 que ya había dejado el programa.

**Chile sí figura entre sus reclamaciones**, y la versión 1.0 decía lo contrario. Es una empresa de programas para el agro, listada el 29 de junio de 2026. El rastreador la rotula como brasileña, así que un filtro por país no la muestra.

**La relación con Devman se aclara.** Cuatro víctimas suyas reaparecieron en DragonForce entre 25 y 33 días después, justo cuando Devman dejaba de publicar. Apunta a un traspaso, no a dos marcas que publican a la vez.

**Lo más aprovechable para la defensa es técnico.** En intrusiones con su cifrador se ha visto un canal de mando escondido en los servidores de Microsoft Teams y controladores vulnerables para apagar el antivirus (`KJ-8`, `X-1`).

**Decisión que se pide:** mantener la vigilancia sin concluir cese, y volver a medir antes del 22 de enero de 2027.

---

## 3. Alcance y limitaciones

### 3.1 Base de la medición

Las 144 entradas, los 20 sitios y las 24 víctimas contestadas de la emisión proceden de la API de cti.fyi consultada el 19 de noviembre de 2026. **Esa fuente exige hoy licencia y sus cifras no se pueden volver a comprobar.** La revalidación usa **ransomware.live**, consultada el 23 de diciembre de 2026: 667 entradas desde el 13-12-2023. Son dos rastreadores distintos, y una diferencia de recuento entre ellos **no es un cambio del actor**.

### 3.2 Límites

- **El modelo de marca propia lo documentan proveedores**, no esta cartera. Lo que no está medido es cuántas víctimas publica por esa vía (`KJ-1`).
- **El país y el sector son enriquecimiento derivado**, con 75 % de cobertura.
- **Sólo el 70 % de las entradas lleva dominio** (101 de 144).
- **No se leyó el sitio de filtración**, por norma de esta cartera; además figura caído.
- **No conocemos confirmación de la víctima chilena.** Para el resto no se ha buscado una a una.
- **Una segunda fuente da cifras incompatibles y no se usa:** CTIWatch atribuye 673 víctimas en su cabecera y 628 en la prosa de la misma página, y declara última actividad en marzo de 2026 — **la misma fecha que asigna a otros tres actores** (`CTI-2026-054` `§O-8.2`).
- **La primera entrada observada cae en el borde de la ventana**, de modo que este expediente la medición de noviembre no recoge el inicio del actor. En ransomware.live su primera entrada es del 13-12-2023.

### 3.3 Higiene

No se reproduce ningún nombre ni dominio de víctima. Sí se nombran las **marcas de afiliado** que el perfil del proveedor cita y que existen como expedientes públicos en la fuente, porque son el objeto del hallazgo de `KJ-1` y no son víctimas.

### 3.4 Veredicto por nivel

| Nivel | Veredicto | Motivo |
|---|---|---|
| Estratégico | **Utilizable con la salvedad del recuento** | `KJ-1` hace de toda cifra un suelo |
| Operacional | **Parcial** | Cadencia e infraestructura sí; el alcance real del modelo no |
| Táctico | **Utilizable, de terceros** | Mapa ATT&CK de `X-1` |
| Técnico | **Parcial** | Análisis de proveedor; sin muestra ni indicadores propios |

---

# NIVEL ESTRATÉGICO

> **`E-1` y las tablas de `O-2` conservan la medición de noviembre sobre cti.fyi, que ya no se puede repetir. Lo vigente al 23-12-2026 está en `E-6`**, y donde ambas discrepan manda `E-6`.

## E-1. Cifras

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `144` | Entradas publicadas por **esta marca** | **Suelo, no techo** (`KJ-1`) |
| `50` | **Días con actividad en 164** | **El más distribuido del lote** |
| `1` | Mediana de entradas por día | Máximo: 24 el 18-07 según cti.fyi; 23 el 27-05 según ransomware.live |
| `0,0 d` | Retraso mediano declarado→visto | Mide al rastreador, no al actor (`KJ-4`) |
| `20 / 0` | **Sitios registrados / activos** | `KJ-3` |
| `20` | Días sin publicar al 19-11 | **54 al 23-12-2026** |
| `27` | Países | **Estados Unidos sólo 33 %** |
| `3` | Entradas latinoamericanas en cti.fyi | **12 en ransomware.live, una de ellas chilena** (`KJ-6`) |
| `101 / 144` | Entradas con dominio (70 %) | — |
| `24` | **Víctimas contestadas en que participa** | **Tercer actor del conjunto** (`KJ-7`) |
| `2 / 20` | Sitios con prefijo legible | **Práctica mixta** (`KJ-5`) |

## E-2. El recuento como suelo

DragonForce ofrece a sus afiliados cifrador, sitio de filtración y negociación, y les permite operar **con marca propia**. Lo documentan Sophos y Acronis, y Trend Micro recoge que lo promueve desde marzo de 2025. Acronis señala además muestras de Devman hechas con el constructor de DragonForce.

**Lo que se ha comprobado sobre esa afirmación** *(tabla actualizada en 1.1)*:

| Comprobación | Resultado |
|---|---|
| Devman existe como expediente en la fuente | **Sí, con 184 entradas** entre abril de 2025 y el 4 de febrero de 2026 (ransomware.live) |
| ¿Era afiliado mientras publicaba? | **Según él, no.** ANY.RUN recoge en julio de 2025 que había dejado DragonForce «meses» antes |
| ¿Coincide con la marca matriz en alguna víctima? | **Sí, en cuatro**, siempre Devman primero (`O-5`) |
| ¿Publica RansomBay, la marca que el catálogo vincula a DragonForce? | **No consta ninguna entrada** en ransomware.live |

**La conclusión es más estrecha que la de la versión 1.0.** El modelo existe, pero no tenemos ninguna víctima concreta publicada bajo otra marca mientras su autor era afiliado de ésta.

### E-2.1 Qué significa para la cifra

Si el modelo funciona como se declara, **las víctimas de esta operación se reparten entre la marca matriz y un número desconocido de marcas de afiliado**. Las 144 entradas son la parte que la matriz publicó.

**Y la distancia hasta el total no se puede acotar desde fuera**, por tres razones:

1. **No se sabe cuántos afiliados hay**, ni cuántos eligen marca propia.
2. **Las marcas de afiliado no se distinguen de operaciones independientes** sin un dato que las vincule. Las decenas de marcas pequeñas que aparecieron en el semestre —`CTI-2026-054` `§E-1.2` cuenta sesenta y ocho candidatas a nuevas— podrían incluir afiliados de ésta o de otras plataformas, y **nada en sus catálogos lo diría**.
3. **Un afiliado puede publicar en los dos sitios o en uno solo**, y sólo el caso de los dos es detectable.

### E-2.2 El par con el informe anterior, que es la lección del lote

| Actor | Mecanismo | Efecto sobre la cifra |
|---|---|---|
| `Storm` (`CTI-2026-060`) | Cuenta matriz y filiales como víctimas separadas: un grupo bancario ocupa **cuatro entradas** | **Infla**: 89 es un techo |
| `BrainCipher` (`CTI-2026-056`) | Cuenta ficheros como víctimas | **Infla por cien**: 432 son 429 ficheros |
| `Vortex` (`CTI-2026-050`) | Lista la misma víctima dos veces con nombres distintos | **Infla**: 35 entradas, 26 descripciones |
| **`dragonforce`** | **Los afiliados publican bajo marca propia** | **Oculta**: 144 es un suelo |

**Los cuatro apuntan a lo mismo con signos opuestos: el número de entradas de un sitio de filtración no es el número de víctimas.** La inflación está medida; la ocultación, deducida del modelo (`KJ-2`).

La consecuencia práctica es incómoda y conviene escribirla sin rodeos: **los rankings de actores por volumen que esta cartera y toda la literatura del sector utilizan no comparan lo que dicen comparar.** `CTI-2026-046` `Anexo D` ya había establecido que un ranking de siete días sufre cuatro distorsiones de fecha; éstas son distorsiones de **conteo**, y son independientes de aquéllas.

No se sigue de ahí que los rankings sean inútiles. Se sigue que **una diferencia de menos de un factor de dos entre dos actores no es informativa**, y que una comparación sólo es defendible después de aplicar los filtros de `CTI-2026-056` `Anexo D` y `CTI-2026-060` `Anexo D`.

## E-3. Veinte sitios caídos y 54 días de silencio *(reescrita en 1.1)*

Veinte direcciones registradas, **ninguna disponible** al 23 de diciembre de 2026. RansomLook, por separado, tampoco ve ninguna en pie en treinta días. La última entrada es del 30 de octubre.

**Hubo una mudanza antes del silencio.** Hasta agosto de 2026 todas las entradas recientes salían de `z3wqggtxft7i…`, cuyo título es ahora «Migration completed». Desde el 6 de septiembre salieron de `xjhmtitnrdrg…`. La nueva sede estuvo activa menos de dos meses.

| Medida del silencio | Valor |
|---|---|
| Días sin publicar al 23-12-2026 | **54** |
| Mayor pausa anterior | 44 días, de enero a febrero de 2024 |
| Mayor pausa de 2026 hasta entonces | 13 días |
| Mediana entre días con publicación en 2026 | 2 días |
| Entradas por trimestre en 2026 | 105 · 148 · 69 · 10 |

Caben cuatro explicaciones, y no podemos decidir entre ellas:

1. **La marca se ha retirado.** Encaja con el declive de seis meses.
2. **Los afiliados se han ido.** Encaja con lo mismo, y no exige que cierre nada.
3. **Se ha mudado otra vez y los rastreadores no la han encontrado.** Ya se mudó en septiembre. En ese caso el silencio es nuestro, no suyo.
4. **Una acción policial no anunciada.** No hay ningún indicio.

**El caso de `CTI-2026-058` aconseja prudencia.** Allí doce días de silencio se leyeron como posible cese y el actor reanudó a los pocos días. Aquí la señal es mucho más fuerte, porque supera todas sus pausas anteriores. Queda además una posibilidad que allí no existía:

**Que la operación siga funcionando y la marca matriz no publique.** Si los afiliados publican bajo sus propios nombres, el cierre del sitio de la plataforma **no detiene la operación**: detiene una de sus caras públicas. Las víctimas seguirían apareciendo, en catálogos de otras marcas, sin que nada las conecte con esta.

**No se puede inferir el cese de la operación** a partir de la caída de los sitios de una plataforma que permite publicar en otra parte.

> **Y una consecuencia de método para el recolector diario de la cartera.** Una vigilancia que mida «actividad de DragonForce» contando entradas de su expediente **leerá cero y concluirá inactividad**, cuando lo único que se puede concluir es que esa marca no publica. Es la misma clase de error que la trampa del valor por omisión de `CTI-2026-044` `§O-2.2`: una consulta que devuelve vacío porque está mirando el sitio equivocado.

## E-4. Relevancia regional: hay una reclamación chilena, oculta por un error de país *(corregida en 1.1)*

| País | Entradas |
|---|---|
| Estados Unidos | 48 (33 %) |
| Reino Unido | 10 |
| India | 7 |
| China · Alemania | 4 cada uno |
| Emiratos Árabes Unidos · Canadá · Países Bajos | 3 cada uno |
| Otros 19 países | 26 |
| Sin país | 36 |

La tabla es la de cti.fyi en noviembre. En ransomware.live, para la misma ventana, hay 151 entradas, 41 países, 47 estadounidenses (31,1 %) y **12 latinoamericanas (7,9 %)**: Brasil 4, Argentina 4, México 3 y Perú 1.

**Una de las cuatro brasileñas es chilena.** Se listó el 29 de junio de 2026. Un aviso de proveedor del día siguiente y un investigador que sigue estos sitios la dan como chilena, y sus ofertas de empleo la sitúan en Santiago, con operación también en Perú y Argentina. El actor amenazaba con publicar los datos si no le contactaban. No conocemos respuesta de la empresa ni sabemos si llegó a publicarlos.

**Hay además un antecedente por la vía de Devman.** Dos entradas chilenas de sanidad, de diciembre de 2025, figuran en su catálogo; el caso está tratado en `CTI-2026-042`. No se cuentan como de DragonForce, porque Devman decía haber dejado ya el programa.

| Histórico de ransomware.live | Entradas |
|---|---|
| Total | 667 |
| Latinoamérica | **32 (4,8 %)** |
| Brasil, incluida la mal clasificada | 10 |
| Argentina · México · R. Dominicana | 8 · 5 · 3 |
| Costa Rica · Colombia · Guatemala · Perú · Puerto Rico | 2 · 1 · 1 · 1 · 1 |
| Sin país | 26 |

Sectores: Manufactura 24, Servicios profesionales 21, Tecnología 16, Otros 9, Sanidad 9. Ninguno por encima del 17 %: sin concentración.

**Para la cartera: vigilancia, no prioridad**, por el silencio de la marca y no por falta de casos. Qilin sigue siendo el actor principal en Chile (`CTI-2026-015`).

**La lección es de método.** La versión 1.0 concluyó «ninguna chilena» filtrando por un campo que la fuente rellena por su cuenta. Un cero en ese campo no es una ausencia. Con 26 entradas sin país y al menos una equivocada, pueden existir otras.

## E-5. Decisiones que este informe pide

1. **No usar ninguna cifra de esta marca en comparaciones de volumen sin la salvedad de `KJ-1`.** Es un suelo.
2. **Y no usar ninguna cifra de volumen de sitio de filtración sin los dos filtros** de `CTI-2026-056` y `CTI-2026-060`. Es la conclusión del lote (`E-2.2`).
3. **No interpretar el silencio de esta marca como cese de la operación** (`E-3`). Afecta al recolector diario.
4. **No aplicar todavía la quinta clase** que `O-5` proponía para `CTI-2026-055`: el caso en que se basaba tiene otra lectura.
5. **Perseguir `G-2`:** identificar qué marcas pequeñas del semestre son afiliadas de esta plataforma. Es la pregunta que convertiría el suelo en una estimación.
6. **Para Chile: buscar por nombre y dominio, no sólo por país**, en los rastreadores que se usen de alerta.
7. **Aplicar los dos controles de `KJ-8`**: conexiones a servidores de retransmisión de Teams desde procesos ajenos, y bloqueo de controladores vulnerables.

## E-6. Revalidación del 23 de diciembre de 2026: qué se ha comprobado y qué no

Medición propia sobre ransomware.live, por fecha de descubrimiento. El campo de fecha de ataque es estimado y no se usa.

| Tramo | Entradas | Estados Unidos | LATAM |
|---|---|---|---|
| Histórico, desde 13-12-2023 | 667 | 311 (46,6 %) | 32 |
| Año 2026 | 332 | 145 (43,7 %) | 14 |
| Ventana de la versión 1.0 | 151 | 47 (31,1 %) | 12 |
| Desde el 31-10-2026 | **0** | — | — |

### Qué se ha revalidado y qué NO

| Juicio | Veredicto | Base |
|---|---|---|
| `KJ-1` · recuento como suelo | **MODIFICADO** | El modelo gana fuente primaria; la prueba con Devman la pierde |
| `KJ-2` · la cifra no es medida | **MODIFICADO** | Se mantiene, con probabilidad rebajada: la ocultación es deducida |
| `KJ-3` · silencio e infraestructura | **REVALIDADO** | 54 días, récord propio; tres rastreadores coinciden |
| `KJ-4` · cadencia repartida | **REVALIDADO** | 56 días de actividad en la segunda fuente; la ventaja sobre `krybit` casi desaparece |
| `KJ-5` · prefijo | **REVALIDADO** | Las mismas 2 de 20 |
| `KJ-6` · sin relevancia chilena | **REFUTADO** | Una reclamación chilena rotulada como brasileña |
| `KJ-7` · víctimas contestadas | **MODIFICADO** | Cuatro coincidencias con Devman, todas en la misma dirección |

**Lo que NO se ha podido comprobar:**

- Si la operación ha cesado, y por qué calló la marca (`G-4`).
- Las 24 víctimas contestadas de cti.fyi, su cobertura de captura y su retraso declarado.
- Qué marcas activas hoy son afiliadas suyas (`G-2`).
- Si la intrusión en la empresa chilena ocurrió.

La caducidad se extiende **30 días, hasta el 2027-01-22**. El juicio sobre el silencio es frágil: una sola entrada nueva lo cambia.

---

# NIVEL OPERACIONAL

## O-1. Identificación

| Campo | Valor | Procedencia |
|---|---|---|
| Nombre | DragonForce · dragonforce | Títulos de sus propios sitios |
| Primera entrada observada | 2026-05-19 | **Borde de la ventana**: el actor es anterior |
| Última entrada observada | **2026-10-30** | Medición propia |
| Aparición | 2023; primera entrada en ransomware.live, 13-12-2023 | Acronis y medición propia |
| Linaje | **LockBit 3.0 al principio, después Conti v3 modificado** | **Acronis, con análisis de muestras**; Trend Micro coincide |
| Modelo | **Alquiler de cifrador e infraestructura a afiliados, que pueden usar marca propia** | Sophos, Acronis y Trend Micro (`E-2`) |
| Marcas vinculadas | Devman (dejó el programa, según él) y RansomBay (sin entradas) | ANY.RUN, Acronis y ransomware.live |
| Utillaje | Controladores vulnerables, puerta trasera por Teams, herramientas públicas | Acronis, Symantec, Lab52 y Trend Micro (`X-1`) |
| Sitios | **20 registrados · 0 disponibles** | Medición propia, 23-12-2026 |

**Sobre el linaje.** La versión 1.0 no podía corroborarlo. Acronis lo hace: documenta un solapamiento extenso con las funciones filtradas de Conti y sitúa el origen en el constructor filtrado de LockBit 3.0. Eso explica en parte el modelo, porque un constructor se puede entregar a un afiliado sin cederle el código.

## O-2. El catálogo

| Medición | Valor | Lectura |
|---|---|---|
| Con captura | **144 / 144 (100 %)** | Nivel 3 de la escala de prueba |
| Con dominio | 101 / 144 (70 %) | Intermedio en el lote |
| Con país | 108 / 144 (75 %) | Cobertura insuficiente para concluir ausencias (`KJ-6`) |
| Con fecha declarada | **134 / 144 (93 %)** | Ya no se usa para medir retraso (`KJ-4`) |
| Con revisión posterior | 3 / 144 (2 %) | **Apenas edita**, como `safepay` |
| Con historial de título | 0 | No desenmascara progresivamente |

## O-3. Cadencia: el más distribuido del lote

*(Tabla sustituida en 1.1 por la medición sobre ransomware.live, misma ventana. BrainCipher no se ha vuelto a medir.)*

| Actor | Días con actividad | Mediana/día | Máximo |
|---|---|---|---|
| **dragonforce** | **56** | **1** | 23 |
| krybit | 54 | 2 | 14 |
| safepay | 31 | 3 | 10 |
| Storm | 22 | 3 | 11 |
| Booba Project | 20 | 3 | 10 |

Sigue siendo el más repartido, **pero por poco**: cti.fyi daba 14 días a `krybit` y esta fuente le da 54. Las tandas que cti.fyi atribuía a `krybit` y `Storm` —45 y 73 entradas en un día— eran cargas acumuladas de la fuente (`CTI-2026-057` y `CTI-2026-060`, versión 1.1).

**Es compatible con `KJ-1`, y no más que eso.** Un flujo fino es lo que cabría esperar de varios operadores en paralelo. Pero `krybit` muestra casi la misma forma, y `CTI-2026-058` ha tenido que retirar un argumento idéntico.

**El pico propio tenía el mismo defecto.** cti.fyi situaba veinticuatro entradas el 18 de julio; ese día ransomware.live registra una, y reparte 32 entre el 7 y el 16 de julio. El resto de la cadencia sí coincide: 50 y 56 días, con mediana de una. En la segunda fuente el máximo es de veintitrés, el 27 de mayo.

## O-4. Infraestructura: veinte sitios, práctica mixta

Veinte direcciones registradas, **ninguna disponible**. En noviembre los títulos eran «DragonForce | Blog», «DragonForce | Leaks» y «DragonForce | Recovery». En ransomware.live, dos de ellas —la antigua sede de publicación y el portal de negociación— se titulan ahora «Migration completed».

**Dos de las veinte llevan prefijo legible**, con las cadenas `dragonfor` y `dragongo`. Las dieciocho restantes son aleatorias.

Aplicando el `Anexo D` de `CTI-2026-057`:

| Paso | Resultado |
|---|---|
| 1. Prefijo compartido de 4+ caracteres | **Sí**, `dragon` en dos direcciones |
| 2. Descartar coincidencia | Confirmado: generación dirigida |
| 3. Longitud útil | Seis caracteres, dentro del intervalo aprovechable |
| 4. ¿En toda la infraestructura o sólo en la cara pública? | **Sólo en 2 de 20 (10 %)** |
| 5. Condición de caducidad | No aplica: ya está en minoría |

**El paso 4 es el que decide, y aquí el resultado es negativo.** Un patrón de prefijo que cubre el 10 % de la infraestructura conocida no es una vigilancia: es un atajo que encontraría una de cada diez direcciones nuevas. Usarlo como único método daría **falsa tranquilidad**, que es exactamente el riesgo contra el que advierte el paso 5 de aquel método.

Es el contraste limpio con `krybit`, donde las cinco direcciones conocidas comparten el prefijo `krybi` (`CTI-2026-057`, versión 1.1). **La misma técnica, el mismo método de evaluación, y conclusiones opuestas** — y eso es lo que hace útil al método.

## O-5. Las reclamaciones cruzadas, y la quinta clase que queda en suspenso *(corregida en 1.1)*

**Medición del 23-12-2026.** Las 24 víctimas contestadas de cti.fyi no se pueden repetir. Cruzando dominios contra el censo de 2026 de ransomware.live salen **21 coincidencias con 12 grupos**: TheGentlemen 6, Devman 4, Qilin 2 y nueve grupos con una. La de Devman es la única con dirección constante:

| Víctima | En Devman | En DragonForce | Diferencia |
|---|---|---|---|
| A | 2026-01-29 | 2026-02-23 | 25 días |
| B | 2026-01-29 | 2026-02-28 | 30 días |
| C | 2026-01-28 | 2026-03-02 | 33 días |
| D | 2026-02-02 | 2026-03-03 | 29 días |

Devman publicó por última vez el 4 de febrero de 2026. **Cuatro de cuatro en el mismo sentido, y en el mes siguiente a su parada**, encajan con una reincorporación o una cesión de datos. En `CTI-2026-042` ya se recogía la valoración de que su operador había vuelto a ser afiliado de otros. No se ha comprobado si las muestras publicadas son las mismas.

**Lo que sigue es el análisis de la versión 1.0**, hecho con una sola coincidencia.

Este actor participa en **veinticuatro víctimas contestadas**, lo que lo sitúa como tercer actor del conjunto completo medido en `CTI-2026-055`, tras `lockbit3` (283) y `dispossessor` (263) si se descuentan los pares de alias.

| Coaparece con | Veces |
|---|---|
| `qilin` | 3 |
| `play` | 3 |
| `incransom` | 2 |
| `clop` | 2 |
| **`devman`** | **1** |
| `ransomhub`, `bianlian`, `cactus`, `conti`, `lynx`, `darkleakmarket`, `leakbazaar` | 1 cada uno |

`CTI-2026-055` separó cuatro fenómenos detrás de «dos grupos reclamaron la misma víctima»: alias de expediente, rebranding sucesivo, reventa parcial y colisión genuina. **La coaparición con su propio afiliado declarado no encaja en ninguno.**

| Clase | Por qué no encaja |
|---|---|
| Alias de expediente | **No**: son dos marcas reales y deliberadas, no un error de indexación del rastreador |
| Rebranding sucesivo | **No**: coexisten, no se suceden; y el solapamiento de catálogo es mínimo, no del 85 % |
| Reventa parcial | **No**: no hay transferencia de datos entre dos actores; hay un acceso y dos publicadores |
| Colisión genuina | **No**: no son operaciones independientes |

**La quinta clase propuesta: dos marcas de la misma operación por diseño del modelo de negocio.** Su firma sería solapamiento bajo, separación corta y **ausencia de dirección**. *(Corregido en 1.1:)* el caso que la motivó **no la cumple**, porque la dirección es constante. Queda como hipótesis sin ejemplo, y Devman pasa a leerse como reventa o traspaso, una clase que `CTI-2026-055` ya tenía.

Y tiene una consecuencia incómoda: **esa firma es casi indistinguible de la del acceso de origen común** que `CTI-2026-055` `§O-4` atribuyó al par Qilin/TheGentlemen. Las dos producen solapamiento bajo con dirección aleatoria. Lo único que las separa es si existe una declaración de modelo que las vincule — y esa declaración viene de una ficha de proveedor no corroborada.

**Por eso `G-3` sigue abierta** y no se recomienda aplicar esa clase a otros expedientes.

## O-6. Clasificación

Triaje de `CTI-2026-042` `Anexo D`: cumple **seis criterios de siete**. Sitio de filtración con víctimas nombradas, infraestructura propia extensa, continuidad de tres años, portal de negociación, modelo de negocio documentado y análisis primario con muestra. Queda sin acreditar la confirmación por la víctima, que no se ha buscado de forma sistemática.

**Clase: plataforma con operación distribuida, con la marca en silencio.** No es una marca que ataca, es una plataforma que habilita a otros.

## O-7. Hipótesis y pre-mortem

**H-1.** *El modelo de marca propia funciona como se describe.* **Muy probable** *(80–95 %)*. Apoyo: Sophos, Acronis y Trend Micro. En contra: no hay ninguna víctima atribuible a un afiliado con marca propia en activo.

**H-2.** *La operación sigue activa bajo marcas de afiliado pese al silencio de la matriz.* **Posible** *(40–60 %)*. Es la tercera lectura de `E-3` y sólo existe si `H-1` es cierta.

**H-3.** *La marca ha dejado de operar.* **Probable** *(55–80 %)*. Apoyo: 54 días de silencio, veinte sitios caídos y seis meses de declive. En contra: ya se mudó en septiembre y una segunda mudanza no detectada daría la misma imagen.

**H-4.** *Algunas de las marcas nuevas del semestre son afiliadas de esta plataforma.* **Posible** *(40–60 %)*. Es `G-2`, y **la hipótesis cuya verificación cambiaría más cosas**: convertiría el suelo de `KJ-1` en una estimación y reclasificaría varios expedientes del lote.

### Pre-mortem

*Si este informe se equivoca, será en `KJ-3`.* El silencio lo miden rastreadores que dependen de encontrar el sitio. **Si la marca publica en una dirección que ninguno conoce, los 54 días son ceguera nuestra.** Por eso el juicio separa el hecho, con confianza alta, de su causa, con confianza baja.

*El pre-mortem de la versión 1.0 señalaba la coaparición única de `KJ-1`, y acertó*: al medirla mejor, cambió de significado. Lo que no previó fue `KJ-6`, el juicio que resultó falso.


---

# NIVEL TÉCNICO

## X-1. Mapa MITRE ATT&CK

**Todo procede de terceros.** **[T]** Trend Micro, 29-10-2025; **[A]** Acronis, 04-11-2025, con muestras; **[S]** Symantec, 16-06-2026, una intrusión; **[L]** Lab52, 01-10-2026, dos puertas traseras; **[D]** Darktrace, 05-11-2025, una intrusión cuya nota se atribuye a DragonForce sin confirmación. Al ser una plataforma de afiliados, **el mapa es la suma de varios operadores y no el guion de uno**. Sólo Trend Micro publica identificadores; los de las demás fuentes son asignación nuestra sobre lo que describen.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Acceso inicial | T1190 | Exploit Public-Facing Application | Fallos conocidos, sobre todo de Ivanti Connect Secure [T]; probable fallo en un servidor SQL [S] |
| Acceso inicial | T1078 | Valid Accounts | Cuentas comprometidas [T]; primer uso de la cuenta de administrador [D] |
| Acceso a credenciales | T1110 | Brute Force | Prueba de credenciales de administrador en la red interna [D] |
| Acceso a credenciales | T1003.001 | OS Credential Dumping: LSASS Memory | Mimikatz y LaZagne [T] |
| Ejecución | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | Órdenes y cargas, incluido Cobalt Strike [T] |
| Ejecución | T1053.005 | Scheduled Task/Job: Scheduled Task | Tarea programada que mantiene la segunda puerta trasera [L] |
| Sigilo | T1574.001 | Hijack Execution Flow: DLL | Biblioteca maliciosa cargada por un programa legítimo [S][L] |
| Sigilo | T1055 | Process Injection | Puerta trasera inyectada en `DbgView64.exe` [S] |
| Degradación de defensas | T1685 | Disable or Modify Tools | Controladores vulnerables que detienen procesos de seguridad [T][A][S] |
| Descubrimiento | T1018 | Remote System Discovery | AdFind y Advanced IP Scanner [T] |
| Descubrimiento | T1046 | Network Service Discovery | Exploración de la red interna [D]; Netscan [S] |
| Movimiento lateral | T1021.001 | Remote Services: Remote Desktop Protocol | RDP [T] |
| Movimiento lateral | T1021.002 | Remote Services: SMB/Windows Admin Shares | Sesiones y escritura por SMB [D] |
| Mando y control | T1090.002 | Proxy: External Proxy | Conexión a través de servidores de retransmisión de Microsoft Teams [S][L] |
| Mando y control | T1071.005 | Application Layer Protocol: Publish/Subscribe Protocols | MQTT como canal de reserva [L] |
| Exfiltración | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage | Subida a MEGA [T] |
| Exfiltración | T1048 | Exfiltration Over Alternative Protocol | Envío por SSH a un servidor externo [D] |
| Impacto | T1486 | Data Encrypted for Impact | ChaCha20 con clave por fichero, protegida con RSA [A] |
| Impacto | T1490 | Inhibit System Recovery | Borrado de copias de volumen y del arranque de recuperación [T] |
| Impacto | T1489 | Service Stop | Parada de servicios [T] |
| Impacto | T1657 | Financial Theft | Reclamación con amenaza de publicar: 667 entradas. Observación propia sobre rastreador |

### X-1.1 Los dos controles que más rinden

**Teams como tapadera.** El tráfico va a servidores legítimos de Microsoft, así que bloquear destinos no sirve y rompería Teams. La señal es **qué proceso conecta**: uno que no sea Teams ni el navegador.

**Controladores vulnerables.** Acronis nombra `truesight.sys` y `rentdrv2.sys`; Symantec añade los de `CVE-2023-52271`, `CVE-2025-61155` y `CVE-2025-1055`. La medida es la lista de bloqueo de controladores vulnerables de Windows, además de alertar por controladores nuevos.

**Una vía de acceso con atribución dudosa.** Huntress vio en 2026 el cifrador de DragonForce en un caso iniciado con `CVE-2025-5777` (Citrix). No puede decir si el intruso era un afiliado o un vendedor de accesos, y por eso no entra en el mapa. Parchear ese fallo sigue siendo prioritario.

---

## 14. Brechas de inteligencia y requisitos de colección

**G-1. El modelo está documentado, pero no hay ninguna víctima atribuible a un afiliado activo con marca propia.** De eso depende saber cuánto oculta el recuento (`KJ-1`).
→ **I-1.** Cumplido en parte: hay análisis primario del modelo y cuatro coincidencias más con Devman, que resultaron ser otra cosa. **Pendiente:** identificar una marca afiliada en activo.

**G-2. No sabemos qué marcas del semestre son afiliadas de esta plataforma.** Es `H-4`, y lo que convertiría el suelo en estimación.
→ **I-2.** Aplicar el método de tres ejes de `CTI-2026-055` `Anexo D` entre esta marca y las sesenta y ocho candidatas a nuevas del semestre, buscando **solapamiento bajo con coincidencia de carga o de formato de entrada**. **Sin hacer al 23-12-2026.** Disparador: antes del 22 de enero de 2027.

**G-3. No sabemos si la quinta clase de `O-5` se distingue del acceso de origen común** sin recurrir a una declaración de modelo no corroborada.
→ **I-3.** Comparar las firmas de los dos fenómenos sobre casos conocidos. **Si no se distinguen, fundir las clases** en `CTI-2026-055`.

**G-4. No sabemos si la operación cesó o continúa bajo otras marcas.** El plazo del 3 de diciembre venció sin entradas nuevas: refuerza el silencio, no lo explica.
→ **I-4.** Volver a medir el 22 de enero de 2027. **Disparador anticipado:** una entrada nueva, un sitio nuevo o un anuncio policial.

**G-5. CERRADA el 23-12-2026.** El linaje está corroborado con muestras por Acronis (`O-1`).
→ **I-5.** Cumplido.

**G-6. RESUELTA en contra de lo que decía el informe.** Hay una reclamación chilena (`KJ-6`). Queda abierto cuántas entradas más llevan el país equivocado.
→ **I-6.** Revisar una a una las 26 entradas sin país y las 10 brasileñas del histórico.

**G-7. Los indicadores publicados por Symantec y Lab52 no se han incorporado.** Son de intrusiones de 2025 y 2026, y no se ha comprobado titularidad ni vigencia.
→ **I-7.** Leerlos de la tabla original y pasarlos por las reglas de higiene antes de incluirlos.

---

# ANEXOS

## Anexo A — Indicadores

### A.1 — Infraestructura

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `dragonforxxbp3awc7mzs5dkswrua3znqyx5roefmi4smjrsdi22xwqd.onion` | **«DragonForce \| Leaks», con prefijo legible.** Inactivo al 2026-11-19 | Alta como registro | 90 días | Vigilancia |
| domain | `dragongoztkdfmnd7jkchznd3fvkpdmeh4vhbt6p3usrlsoy5dw2bhyd.onion` | Segunda dirección con prefijo. Inactiva | Alta como registro | 90 días | Vigilancia |
| domain | `z3wqggtxft7id3ibr7srivv5gjof5fwg76slewnzwwakjuf3nlhukdid.onion` | **Sede de publicación hasta agosto de 2026.** Su título es hoy «Migration completed». Caída | Alta como registro | 90 días | Vigilancia |
| domain | `xjhmtitnrdrgzw4vmsghirdoo2fk35a3tzj4enlmah4pvehdspydsiyd.onion` | **Última sede de publicación conocida**, desde el 06-09-2026: 22 entradas. Caída al 2026-12-23 | Alta como registro | 2027-01-22 | Vigilancia |
| domain | `3pktcrcbmssvrnwe5skburdwe2h3v6ibdnn5kbjqihsg6eu6s6b7ryqd.onion` | **«DragonForce \| Recovery»: el portal de negociación.** Inactivo | Alta como registro | 90 días | Vigilancia |
| artefacto | **20 de 20 sitios caídos y 54 días sin publicar al 2026-12-23** | `KJ-3`. **El silencio no acredita el cese** (`E-3`) | **Alta para el hecho, baja para la causa** | **2027-01-22** (`I-4`) | Vigilancia |
| pattern | **Prefijo `dragon` en 2 de 20 direcciones (10 %)** | **Patrón de caza insuficiente.** Falla el paso 4 del método de `CTI-2026-057` `Anexo D` (`O-4`) | Alta como observación | Sin caducidad | **No usar como única vigilancia** |

### A.2 — El modelo, y sus consecuencias de medición

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| artefacto | **El recuento de entradas de esta marca es un SUELO, no un techo** | `KJ-1`. Los afiliados pueden publicar con marca propia, según Sophos y Acronis; volumen desconocido | **Moderada** | 90 días | **No comparar volumen sin la salvedad** |
| artefacto | **Cuatro víctimas de Devman reaparecen en DragonForce entre 25 y 33 días después** | `KJ-7`. Coincide con la última publicación de Devman, el 04-02-2026 | Alta como medición, **baja para la causa** | 2027-01-22 | Análisis |
| pattern | **Dos marcas de la misma operación por diseño del modelo: solapamiento bajo, separación corta, sin dirección** | **Hipótesis sin ejemplo** desde la versión 1.1 (`O-5`): el caso de Devman no la cumple | **Baja** | Hasta resolver `I-3` | **No aplicar todavía** |
| artefacto | **Una consulta de actividad de esta marca que devuelva cero NO significa inactividad de la operación** | `E-3`. **Afecta al recolector diario** de la cartera. Misma clase de error que la trampa del valor por omisión de `CTI-2026-044` | **Alta como juicio** | Sin caducidad | **Corregir la vigilancia automática** |
| artefacto | **Cadencia repartida: 56 días de actividad, mediana 1/día, máximo 23** | Compatible con varios operadores en paralelo, sin demostrarlo (`O-3`) | Alta como medición | 2027-01-22 | Análisis |
| pattern | **Proceso ajeno a Teams que conecta con los servidores de retransmisión de Microsoft Teams** | `KJ-8`. Descrito por Symantec y Lab52 | Moderada como control | Sin caducidad | **Alerta. NUNCA bloquear el destino**: es servicio legítimo |

### A.3 — Victimología

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **144 entradas · 100 % captura · 70 % dominio · 93 % fecha declarada** | **Suelo, no medida** (`KJ-1`) | Alta como recuento de entradas | 90 días | Medición con salvedad |
| cartera | **Estados Unidos 145 de 332 en 2026 (43,7 %)** | En la ventana de emisión, 48 de 144 según cti.fyi y 47 de 151 según ransomware.live | Alta como recuento | 2027-01-22 | Medición |
| cartera | **1 reclamación chilena (29-06-2026), rotulada como Brasil** · 32 LATAM en el histórico (4,8 %) | `KJ-6`. Sin confirmación conocida de la empresa | **Moderada** | 2027-01-22 | **Buscar por nombre y dominio, no sólo por país** |
| cartera | **Sin concentración sectorial**: máximo 17 % | Manufactura 24, Servicios profesionales 21, Tecnología 16 | Alta como recuento | 90 días | Medición |
| cartera | **21 coincidencias de dominio con 12 grupos en el censo de 2026** | `KJ-7`. Las 24 de cti.fyi no se pueden repetir | Alta como recuento | 2027-01-22 | Análisis |
| cartera | **Retraso mediano 0,0 días** | Mide al rastreador, no al actor (`KJ-4`) | Alta | — | **No usar para estimar margen** |

## Anexo B — Fuentes y valoración

| # | Fuente | Grado | Qué aportó | Salvedad |
|---|---|---|---|---|
| 1 | API de cti.fyi, entradas, ficha de grupo y reclamaciones cruzadas, 2026-11-19 | **Medición propia** sobre datos de proveedor | Las 144 entradas, los 20 sitios, la cadencia, las 24 víctimas contestadas y **la coaparición con el afiliado** | Evaluada en `CTI-2026-054`. **El campo de separación horaria no se usa**: está mal en el 41 % |
| 2 | Ficha de perfil del grupo, misma fuente | **Proveedor, con indicio de redacción sintética** | **El modelo de marca blanca y los nombres de afiliado**, que son el objeto de `KJ-1`; el linaje y el utillaje | Sustituida en 1.1 por las fuentes 7 a 9 para el modelo y el linaje |
| 3 | CTIWatch, ficha pública, 2026-11-19 | Proveedor, prosa generada automáticamente | **Nada utilizable** | 673 frente a 628 víctimas en la misma página; última actividad en marzo, **idéntica a la de otros tres actores** |
| 4 | `CTI-2026-055` | Propio | El método de tres ejes y las cuatro clases que `O-5` amplía a cinco | Emitido el mismo día |
| 5 | `CTI-2026-060` · `CTI-2026-056` · `CTI-2026-050` | Propio | **Los tres casos de inflación que `E-2.2` empareja con este caso de ocultación** | — |
| 6 | `CTI-2026-057` Anexo D · `CTI-2026-042` Anexo D · `CTI-2026-015` | Propio | El método de prefijo de `O-4`, el triaje de `O-6`, el contexto chileno de `E-4` | — |
| 7 | [Sophos](https://www.sophos.com/en-us/blog/dragonforce-targets-rivals-in-a-play-for-dominance), 2025 | Proveedor, leído en original | Los afiliados operan «bajo sus propias marcas»; RansomBay; la caída prolongada de 2025 | La página no muestra fecha exacta |
| 8 | [Acronis](https://www.acronis.com/en-us/tru/posts/the-dragonforce-cartel-scattered-spider-at-the-gate/), 2025-11-04 | **Proveedor, con muestras**, leído en original | Linaje, cifrado, controladores vulnerables y muestras de Devman | Sin identificadores ATT&CK |
| 9 | [Trend Micro](https://www.trendaisecurity.com/en-us/resources-insights/research/ransomware-spotlight-dragonforce), 2025-10-29 | Proveedor, leído en original | La mayor parte de `X-1` | Agrega a varios afiliados |
| 10 | [ANY.RUN](https://any.run/cybersecurity-blog/devman-ransomware-analysis/), 2025-07-01 | Proveedor, con muestra, leído en original | Relación entre Devman y DragonForce | La salida del programa la afirma el propio Devman |
| 11 | [Symantec](https://www.security.com/blog-post/dragonforce-msteams-backdoor), 2026-06-16 · [Lab52](https://lab52.io/blog/backdoors-in-the-dungeon-turn-mqtt-abused-by-dragonforce/), 2026-10-01 | **Proveedores, con muestras**, leídos en original | `KJ-8` | Lab52 enlaza la segunda puerta trasera con DragonForce **de forma indirecta** |
| 12 | [Darktrace](https://www.darktrace.com/blog/tracking-a-dragon-investigating-a-dragonforce-affiliated-ransomware-attack-with-darktrace), 2025-11-05 · [Huntress](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware), 2026-07-09 | Proveedores, con intrusiones propias, leídos en original | Procedimientos de `X-1` y la cautela de `X-1.1` | Los dos advierten de que la afiliación no está confirmada |
| 13 | ransomware.live, históricos, censo de 2026 y catálogo de sitios, 2026-12-23 | **Medición propia** sobre datos de rastreador | Toda la sección `E-6` | **País enriquecido, con al menos un error** (`KJ-6`) |
| 14 | [RansomLook](https://www.ransomlook.io/group/dragonforce) y [Breachsense](https://www.breachsense.com/ransomware-groups/dragonforce/), 2026-12-23 | Rastreadores | Contraste del silencio | Las dos páginas nombran víctimas. No son independientes si el sitio está caído |
| 15 | Aviso de proveedor (30-06-2026), publicación de un investigador y ofertas de empleo de la empresa | Secundarias | La nacionalidad de `KJ-6` | **No se enlazan porque nombran a la víctima** |

## Anexo C — Léxico de probabilidad y confianza

ICD 203. **Casi con certeza** ≥99 % · **muy probable** 80–95 % · **probable** 55–80 % · **posible** 40–60 % · **improbable** 20–45 % · **muy improbable** 5–20 %. La **confianza** califica la base de prueba. Aquí: alta para los recuentos, la cadencia y el estado de la infraestructura; **moderada para `KJ-1`, `KJ-6`, `KJ-7` y `KJ-8`**, que dependen de proveedores o de identificación indirecta; **baja para la causa del silencio** y para la del traspaso de Devman.

## Anexo D — Cómo saber si el recuento de un actor es un techo o un suelo

Procedimiento que cierra los de `CTI-2026-056` y `CTI-2026-060`. Quince minutos, y debe aplicarse **antes** de cualquier comparación de volumen entre actores.

**Paso 1 — Buscar los dos efectos de inflación.** ¿Los títulos son nombres de fichero? (`CTI-2026-056` `Anexo D`). ¿Hay varias entradas que comparten los primeros términos de una razón social? (`CTI-2026-060` `Anexo D`). Si alguno aparece, **el recuento es un techo** y hay que descontar.

**Paso 2 — Buscar el efecto de ocultación, que casi nadie busca.** ¿Declara el actor, o declara la literatura, un programa de afiliados que publiquen bajo marca propia? Si sí, **el recuento es un suelo**. La señal más barata está en el propio perfil del proveedor: las palabras «marca blanca», «marca local» o «afiliados con su propia marca».

**Paso 3 — Comprobar la cadencia, que discrimina sin depender de declaraciones.** Un flujo fino y distribuido en muchos días —mediana baja, pico moderado— es compatible con varios operadores en paralelo. Un volcado o unas pocas tandas grandes es compatible con un equipo cerrado acumulando. *(Corregido en 1.1:)* **es un indicio débil**, porque la forma de la cadencia cambia con el rastreador (`O-3`). No basta por sí solo.

**Paso 4 — Mirar las coapariciones con marcas pequeñas.** Si una marca grande coaparece en reclamaciones cruzadas con marcas de muy bajo volumen y sin dirección sistemática, **esas marcas son candidatas a afiliadas**. *(Corregido en 1.1:)* **medir antes la dirección**: si una marca va siempre primero y ya no publica, es un traspaso, como Devman (`O-5`).

**Paso 5 — Y declarar en qué dirección está el sesgo, aunque no se pueda cuantificar.** «144 es un suelo de magnitud desconocida» es una afirmación útil. «144 víctimas» no lo es, porque induce a comparar.

> **El paso que cambia la práctica es el segundo, y su conclusión es que los dos sesgos no se compensan.** Un actor que desagrega ficheros infla por cien; uno que distribuye la publicación deshincha en una proporción que no se puede medir. **Promediar sobre muchos actores no cancela nada**, porque los dos mecanismos no están repartidos al azar: dependen del modelo de negocio y del formato del sitio, que son propiedades estables de cada actor.
>
> La consecuencia para los rankings por volumen —los de esta cartera incluidos— es que **una diferencia inferior a un factor de dos entre dos actores no es informativa**, y que las comparaciones defendibles exigen los tres filtros: los dos de inflación y el de ocultación.

## Anexo E — Marcos de referencia empleados

ICD 203. Escala de Almirantazgo con los grados propios de la cartera. TLP 2.0 y PAP. Triaje de actor nuevo de `CTI-2026-042` `Anexo D`, con el criterio de contacto como discriminante. Método de tres ejes de `CTI-2026-055` `Anexo D`, ampliado a cinco clases en `O-5`. Método de evaluación de prefijo legible de `CTI-2026-057` `Anexo D`, con resultado negativo en `O-4`. Métodos de detección de inflación de `CTI-2026-056` y `CTI-2026-060`, cerrados en el `Anexo D` de este informe. MITRE ATT&CK v20.2, con mapa desde la versión 1.1 (`X-1`), basado en cinco análisis de proveedor.

## Anexo F — Paquete legible por máquina

| Medición | Procedimiento |
|---|---|
| Entradas | `GET /api/v1/posts?group=dragonforce&since=2026-05-19&limit=500` — **cti.fyi exige licencia desde diciembre de 2026** |
| Infraestructura | `GET /api/v1/groups/dragonforce` → `locations[]` con `title` y `site_status` |
| Cadencia | Agrupar `discovered[:10]` → 50 claves, mediana 1, máximo 24 |
| Retraso | Mediana de `discovered − published` sobre las 134 con ambas fechas → 0,0 días |
| Reclamaciones cruzadas | `GET /api/v1/cross-claims?group=dragonforce&limit=500` → 24 agrupaciones |
| **Verificación del afiliado** | Filtrar las 24 agrupaciones por `groups` que contengan la marca del afiliado → **1 resultado**; después `GET /api/v1/groups/{afiliado}` para su catálogo propio |
| Prefijos | Contar direcciones cuyos primeros 6 caracteres sean `dragon` → **2 de 20** |
| **Revalidación de 1.1** | `GET https://api.ransomware.live/v2/groupvictims/dragonforce` (y `/devman`) y `/v2/victims/2026`; agrupar por `discovered[:10]` y cruzar por `domain`. **No usar `attackdate` ni fiarse de `country`** |

## Anexo G — Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.1** | **2026-12-23** | **Revalidación completa sobre un segundo rastreador, porque cti.fyi exige licencia.** Se corrige un error de fondo: la versión 1.0 negaba relevancia chilena y hay una reclamación del 29-06-2026 rotulada como Brasil. La marca suma 54 días de silencio, su récord. El modelo de marca propia gana fuente primaria, y el caso de Devman pasa de publicación simultánea a traspaso. Se añaden `E-6`, `KJ-8`, el nivel técnico con mapa ATT&CK (`X-1`) y la última sede de publicación | **Refutado: `KJ-6`. Modificados: `KJ-1`, `KJ-2` (probabilidad rebajada) y `KJ-7`. Revalidados: `KJ-3`, `KJ-4` y `KJ-5`. Nuevo: `KJ-8`.** `caduca` pasa a 2027-01-22, 30 días, porque el juicio del silencio es frágil. Sin comprobar: si la operación cesó (`G-4`) y qué marcas son afiliadas (`G-2`) |
| 1.0 | 2026-11-19 | Emisión inicial. Incluye **el recuento como suelo por el modelo de marca blanca, verificado con una coaparición** (`KJ-1`, `E-2`), **el par con `CTI-2026-060` que establece que una cifra de sitio de filtración no es una medida en ninguna dirección** (`KJ-2`, `E-2.2`), los veinte sitios caídos y por qué el silencio significa menos aquí (`KJ-3`, `E-3`), la cadencia más distribuida del lote (`KJ-4`), el fallo del patrón de prefijo en el paso 4 (`KJ-5`, `O-4`), y **la quinta clase de reclamación cruzada** (`KJ-7`, `O-5`) | — |

## Anexo H — Realimentación del consumidor

Este informe se corrige si se recibe: una entrada o un sitio nuevos posteriores al 30 de octubre, que resolverían `G-4`; la identificación de una marca afiliada en activo (`I-1`, `I-2`); una declaración de la empresa chilena de `KJ-6`; u otras entradas con el país equivocado (`I-6`).

El requisito principal es **`I-4`**, porque decide si este expediente pasa a histórico. El de más alcance sigue siendo **`I-2`**: identificar a los afiliados cambiaría el recuento de varias marcas pequeñas.
