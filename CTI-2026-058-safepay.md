---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-058"
version: "1.2"
tipo: "Perfil de operación de extorsión"
foco_regional: "Alemania, primer país en 2026 (61 de 229, 26,6 %) · **Chile 2 reclamaciones** · 43 latinoamericanas en el histórico"
niveles: ["Estratégico", "Operacional", "Técnico"]
autor: "Célula CTI"
actor: "safepay · SafePay"
fecha: "2026-11-19"
caduca: "2027-01-22"
distribucion: "Revalidado el 2026-12-23 con medición propia sobre un segundo rastreador, ransomware.live. **El actor no cesó ni migró**: publicó 38 entradas entre el 21-11 y el 22-12-2026, desde la misma dirección, y una es la **segunda reclamación chilena**. Se corrigen dos lecturas propias: el interruptor de idioma sí está documentado en muestra (`KJ-6`), y la «regularidad sin tandas» no se reproduce (`KJ-3`). Se conserva la advertencia de higiene de la versión 1.1: cuatro de las nueve direcciones IP del aviso AA26-293A son de Cloudflare, GitHub y Google, y una quinta de acceso residencial (`A.4`). La caducidad se extiende 30 días, a 2027-01-22, con la causa de la concentración alemana y el sector y país de las víctimas sin verificar (`E-5`). No se reproduce ningún nombre ni dominio de víctima. Difusión libre conservando la atribución y las salvedades de §3."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-058

## Sigue activo, Alemania es su primer país en 2026 y ya suma dos reclamaciones chilenas

### No cesó: 38 entradas en un mes desde la misma dirección. La lectura de cese de noviembre se retira

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-058` |
| Versión | 1.2 — 2026-12-23 |
| Tipo | Perfil de operación de extorsión |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Fecha de emisión | 2026-11-19 |
| Caducidad | 2027-01-22 |
| Niveles | Estratégico · Operacional · Técnico |
| Actor | safepay · SafePay |
| Entradas | 134 en la ventana de emisión (cti.fyi) · **651 en el histórico y 38 desde el 20-11-2026** (ransomware.live) |
| Concentración | **Alemania, primer país en 2026: 61 de 229 (26,6 %)** · en el histórico lo es Estados Unidos: 224 de 651 (34,4 %) |
| Relevancia regional | **2 reclamaciones chilenas** (05-10 y 21-11-2026) · 43 LATAM en el histórico (6,6 %) |
| Infraestructura | 5 sitios · **1 disponible**, el de publicación · última entrada 2026-12-22 |
| Autor | Célula CTI |

---

## 1. BLUF — Juicios clave

<!-- cti:kj -->

**KJ-1.** *(modificado en 1.2)* **Alemania es su primer país en 2026, pero no en su historia, y no es el único actor con ese rasgo.** En la misma ventana de la versión 1.0, un segundo rastreador da 44 alemanas de 135 (32,6 %) frente a 21 estadounidenses. En todo 2026 son **61 de 229 (26,6 %)** frente a 38. En el histórico completo manda Estados Unidos, 224 de 651 (34,4 %) frente a 143 (22,0 %), porque en 2025 era su primer país con 168 de 376. La exclusividad que afirmaba la versión 1.0 **queda refutada**: otros tres actores con 50 entradas o más en 2026 tienen también a Alemania en primer lugar. Desde el 20 de noviembre la proporción baja a 6 de 38 (15,8 %), muestra demasiado corta para llamarla tendencia. Valoramos **casi con certeza** *(≥99 %)* el recuento; el país es enriquecimiento de la fuente. **Confianza: alta.** *Consecuencia:* una organización alemana debe tenerlo entre sus primeros actores: es el **segundo por reclamaciones en Alemania en 2026**, con 61, tras Qilin, con 80. *Base:* medición propia sobre ransomware.live, 23-12-2026 (`E-2`, `E-5`).

**KJ-2.** *(modificado en 1.2)* **Hay dos reclamaciones chilenas, no una: la del 5 de octubre y otra del 21 de noviembre de 2026.** La segunda, clasificada como tecnología y descrita por la fuente como financiación a pymes, apareció dos días después de emitirse este informe. De la primera, un investigador independiente que examinó lo publicado describe finiquitos y contratos con datos personales; la empresa no se había pronunciado al 28 de octubre. En el histórico hay **43 entradas latinoamericanas de 651 (6,6 %)**: Argentina 13, México 10, Colombia 7, Perú 5. Valoramos **muy probable** *(80–95 %)* que ambas organizaciones sean chilenas, y **no estimamos** si la segunda intrusión ocurrió: sólo hay reclamación. **Confianza: moderada.** *Consecuencia:* el riesgo para Chile es bajo en volumen —2 de 49 reclamaciones chilenas de 2026, frente a 21 de Qilin— pero **ya no es un caso aislado**, y un listado puede acabar en publicación de datos de trabajadores. *Base:* medición propia y tres fuentes abiertas (`E-2.2`).

**KJ-3.** *(modificado en 1.2: la lectura de regularidad queda refutada)* **Publica por tandas pequeñas, de ocho a diez entradas, y no en flujo continuo.** El máximo de diez en un día se sostiene en la ventana medida, pero no en su historia: tuvo 30 el 30-03-2025. Y dos de cada tres entradas de la ventana, **90 de 135, cayeron en días de ocho o más**; desde el 20 de noviembre son 35 de 38, en cuatro días. Es la proporción más alta de los cinco actores del lote que se han podido volver a medir. También se retira la consecuencia de que «no hay ventana entre compromiso y publicación»: el retraso de cero días mide cuánto tarda el rastreador en ver la entrada, **no cuánto pasa desde la intrusión**. Valoramos **casi con certeza** *(≥99 %)* las mediciones. **Confianza: alta.** *Consecuencia:* desde fuera no se conoce el margen entre intrusión y publicación. Sí hay margen entre el listado y la filtración: en el primer caso chileno los datos salieron después del listado, y en una reclamación del 21 de diciembre el actor fijó un plazo de unas tres semanas. *Base:* medición propia (`O-3`).

**KJ-4.** *(resuelto en 1.2)* **El actor sigue activo: el cese queda refutado y no hubo migración.** Publicó 38 entradas en siete días distintos entre el 21 de noviembre y el 22 de diciembre de 2026, todas desde la misma dirección que se daba por caída, y esa dirección figura hoy disponible. El disparador `I-1`, del 3 de diciembre, se cumplió con resultado positivo. El silencio que motivó la alarma era ordinario: en 2026 sus pausas tienen mediana de cinco días, uno de cada diez huecos llega a catorce y el mayor fue de veinticuatro. Las otras cuatro direcciones **no cayeron a la vez**: al menos dos son sedes anteriores, usadas en 2025 y sustituidas una tras otra. Valoramos **casi con certeza** *(≥99 %)* que está activo. **Confianza: alta.** *Consecuencia:* se vigila como operación en curso, y un silencio inferior a unos 24 días no significa nada. *Base:* medición propia (`E-3`).

**KJ-5.** *(modificado en 1.2)* **El prefijo legible identifica su sitio actual, pero no sirve como única vigilancia.** Todas las entradas con enlace desde el 19 de agosto de 2025, 373, salieron de `safepaypfxntwixwjrlcscft433ggemlhgkkdupi2ynhtcmvdgubmoyd.onion`. Antes usó otras dos sedes **sin prefijo**, y de sus cinco direcciones conocidas sólo una lo lleva. La condición de caducidad que fijaba `X-1` —la aparición de un sitio suyo sin prefijo— **ya estaba cumplida al emitirse el informe**. Valoramos **casi con certeza** *(≥99 %)* la observación. **Confianza: alta.** *Consecuencia:* buscar direcciones que empiecen por `safepay` puede dar un acierto, pero su ausencia no prueba nada. *Base:* medición propia sobre los enlaces y el catálogo de sitios (`X-1`).

**KJ-6.** *(modificado en 1.2: se retira la rebaja de la versión 1.1)* **El interruptor de idioma existió en muestras analizadas; no sabemos si sigue en las actuales.** Huntress lo describe en el cifrador recuperado en una intrusión: consulta `GetSystemDefaultUILanguage` y se detiene ante idiomas cirílicos. Bitdefender describe una comprobación parecida, sobre el teclado. Xcitium y ThreatLocker afirman que **las muestras posteriores la eliminaron**, sin aportar hash ni fecha. La versión 1.1 lo rebajó a *improbable* porque `AA26-293A` no lo menciona: **fue un error de método**, porque el silencio de un aviso no refuta un análisis de muestra, y ese análisis no se buscó. Valoramos **muy probable** *(80–95 %)* que existiera en las primeras muestras. **Confianza: alta para las primeras muestras, baja para las actuales.** *Consecuencia:* la recomendación de `X-2` **se mantiene y gana apoyo**: no cambiar el idioma de los sistemas como defensa, porque dos proveedores afirman que el adversario ya retiró la comprobación. *Base:* cuatro análisis de proveedor (`X-2`, `Anexo B`).

**KJ-8.** *(nuevo en 1.1, revalidado en 1.2 contra el original)* **Existe un aviso conjunto de seis agencias sobre este actor, publicado el 20 de octubre de 2026, que la versión 1.0 no conocía, y eleva todo el expediente de «perfil declarado por un proveedor» a «actor con fuente primaria gubernamental».** `AA26-293A` —«#StopRansomware: SafePay Ransomware»— lo firman el **FBI**, **CISA**, el **Servicio Secreto de Estados Unidos**, el **Landeskriminalamt de Renania-Palatinado** (Alemania), la **National Crime Agency** británica y la **North West Regional Organised Crime Unit**. Declara que el grupo ha afectado a **«al menos 600 víctimas»** de «múltiples sectores de infraestructura crítica» **desde agosto de 2024**, y nombra como regiones alcanzadas **«Norteamérica, Sudamérica, Europa y Australia»**. Valoramos **casi con certeza** *(≥99 %)* el contenido del aviso. **Confianza: alta.** *Consecuencias, tres:* **(a)** la presencia del cuerpo policial de un Land alemán entre los firmantes **corrobora de forma independiente la concentración alemana de `KJ-1`**, que la versión 1.0 midió sin saber que la policía alemana estaba en el caso; **(b)** **Sudamérica figura como región alcanzada en un documento oficial**, lo que sitúa la relevancia regional del expediente por encima de las reclamaciones chilenas de `KJ-2` —aunque el aviso **no nombra ningún país** de la región—; y **(c)** el aviso documenta **cinco CVE** y el vector de acceso, lo que cierra la brecha `G-4` (`O-7`, `A.5`).

**KJ-9.** *(nuevo en 1.1; titularidad comprobada de nuevo el 23-12-2026, sin cambios)* **Y el hallazgo que más importa de este aviso no es lo que dice del actor, sino lo que le pasaría a quien ingiriera sus indicadores sin leerlos: cuatro de sus nueve direcciones IP pertenecen a Cloudflare, GitHub y Google.** Resueltas por `whois` y RDAP contra los registros regionales el 21 de noviembre de 2026: `104.26.2.223` es **CLOUDFLARENET (Cloudflare, Inc.)**; `140.82.114.4` es **GitHub, Inc.**; `185.199.108.133` es **GitHub, Inc.** (el rango de GitHub Pages); `173.194.194.94` es **Google LLC**. Una quinta, `5.255.11.134`, es un **conjunto de acceso ADSL de YemenNet** (`AS30873`). **De las nueve, el aviso califica una sola como mando y control**: `88.119.167.239` —«soc.dll command and control»—, alojada en UAB Bacloud (Lituania). Las otras llevan descripciones de rol que **no son de infraestructura del adversario**: tres dicen «SafePay victim intrusion», una «Hosting victim data», dos «Used in exfiltration» y una «Client login panels». Valoramos **casi con certeza** *(≥99 %)* la titularidad verificada. **Confianza: alta.** *Consecuencia:* **una lista de bloqueo perimetral alimentada con las nueve direcciones del aviso bloquea Cloudflare, GitHub, GitHub Pages y Google**, y además un rango residencial yemení que a estas alturas pertenece casi con seguridad a otro abonado. **El aviso no tiene la culpa y conviene decirlo**: advierte expresamente —«recomendamos a las organizaciones investigar o verificar las direcciones IP antes de actuar, por ejemplo bloqueando»— y declara que los indicadores «deben interpretarse como infraestructura observada históricamente dentro de la ventana de actividad», que fija entre **noviembre de 2024 y agosto de 2026**. **El fallo posible está en la ingesta, no en la redacción** (`A.4`).

**KJ-10.** *(modificado en 1.2: la segunda mitad queda refutada)* **Los cuatro elementos del perfil que el aviso no mencionaba sí están documentados por un análisis de muestra.** Huntress describe el **solapamiento extenso con el código filtrado de LockBit Black**, la nota **`readme_safepay.txt`**, la **ofuscación XOR en tres pasos** y el enlace por **red TON**, con el hash de la biblioteca analizada. La versión 1.1 los dio por probables inexactitudes del perfil: era incorrecto. Siguen corroborados por `AA26-293A` el acceso por VPN y RDP con credencial válida —con entrada desde direcciones de «Mullvad»—, `ShareFinder.ps1`, WinRAR y RClone, la extensión `.SafePay` y el cifrador en biblioteca, y el aviso añade el cifrado híbrido ChaCha20 con RSA. Valoramos **muy probable** *(80–95 %)* que el perfil describa bien las primeras muestras. **Confianza: moderada**, porque el perfil pudo redactarse a partir de ese mismo análisis y entonces no serían dos fuentes. *Consecuencia:* **que un aviso oficial no mencione algo no es prueba en contra**; antes de rebajar un juicio por esa vía hay que buscar el análisis de muestra. *Base:* Huntress y `AA26-293A`, leídos el 23-12-2026 (`X-3`, `Anexo B`).

**KJ-7.** *(revalidado en 1.2, con otra base)* **Es un equipo cerrado y no un programa de afiliados.** Bitdefender no encuentra publicidad, reclutamiento ni presencia en foros, Huntress lo describe igual, y el catálogo de ransomware.live recoge que el propio grupo niega operar como servicio. La versión 1.0 lo apoyaba en la ausencia de tandas, y **ese argumento se retira** (`KJ-3`). Bitdefender sitúa además el paso de acceso a cifrado en 24 horas o menos. Valoramos **muy probable** *(80–95 %)* que sea un equipo cerrado. **Confianza: moderada**, porque descansa en proveedores y en lo que el grupo dice de sí mismo. *Consecuencia:* sus procedimientos deberían variar menos que los de un programa con afiliados, y por eso el mapa de `X-4` es más aprovechable que el de una plataforma. *Base:* Bitdefender, Huntress y ransomware.live (`O-4.1`).

---

## 2. Resumen ejecutivo

**Al 23 de diciembre de 2026 SafePay sigue activo.** Publicó 38 entradas desde el 21 de noviembre, las últimas el 22 de diciembre, y lo hizo desde la misma dirección que en noviembre se daba por caída. La hipótesis de cese queda refutada, y con ella la de migración.

**Alemania es su primer país en 2026**, con 61 de 229 entradas, frente a 38 de Estados Unidos. Es un rasgo de este año: en 2025 el primero era Estados Unidos, y lo sigue siendo en el histórico. Tampoco es exclusivo, como decía la versión 1.0. Por qué se concentra ahí —si elige el país o si su vía de acceso está allí— sigue sin saberse.

**Chile suma dos reclamaciones**, del 5 de octubre y del 21 de noviembre de 2026. De la primera se han publicado datos laborales, según un investigador que los examinó. Ninguna de las dos está confirmada por la empresa, que sepamos. En el conjunto de América Latina hay 43 en el histórico, con Argentina y México a la cabeza.

**Publica en tandas de ocho a diez entradas**, no en flujo continuo. Lista primero a la víctima y amenaza con filtrar después, de modo que entre el listado y la publicación de los datos hay un plazo. Cuánto pasa entre la intrusión y el listado no se puede medir desde fuera, y este informe retira la afirmación de que no había margen.

**La defensa está en el acceso remoto.** El aviso conjunto `AA26-293A` documenta la entrada con credenciales de VPN robadas, fuerza bruta y cinco vulnerabilidades en sistemas expuestos, y el borrado de las copias de seguridad antes del cifrado. `X-4` lo recoge por técnicas.

**Dos lecturas propias se corrigen.** La versión 1.1 rebajó la existencia del interruptor de idioma y dio por inexactos cuatro datos del perfil del proveedor sólo porque el aviso oficial no los citaba. Un análisis de muestra los documenta todos.

La recomendación práctica no cambia: **no usar el idioma del sistema como defensa**. Dos proveedores afirman que las versiones recientes del cifrador ya no lo comprueban (`X-2`).

---

## 3. Alcance y limitaciones

### 3.1 Base de la medición

Las 134 entradas y los 5 sitios de la emisión proceden de la API de cti.fyi consultada el 19 de noviembre de 2026. **Esa fuente exige hoy licencia y sus cifras no se pueden volver a comprobar.** La revalidación usa **ransomware.live**, consultada el 23 de diciembre de 2026: 651 entradas desde el 19-11-2024. Son dos rastreadores distintos: que uno dé 134 y el otro 135 en la misma ventana, o 13 y 21 estadounidenses, **no es un cambio del actor**.

### 3.2 Límites

- **El país y el sector son enriquecimiento derivado**, con cobertura del 86 % para país. `KJ-1` y `KJ-2` heredan ese límite.
- **La captura de pantalla sólo acompaña al 55 % de las entradas** (74 de 134), proporción notablemente menor que en `krybit` (100 %) o `Storm` (100 %). No se sabe si es decisión del actor o del raspador.
- **No se leyó el sitio de filtración**, por norma de esta cartera.
- **No conocemos confirmación de ninguna víctima chilena.** Para el resto no se ha buscado una a una.
- **El análisis de muestra es de terceros.** Esta cartera no ha examinado ninguna. Véanse `KJ-6`, `KJ-10` y `Anexo B`.
- **Una segunda fuente da cifras incompatibles y no se usa**: CTIWatch atribuye a este actor 618 víctimas en su cabecera y 521 en la prosa de la misma página, y declara su última actividad en marzo de 2026 — la misma fecha que asigna a otros tres actores (`CTI-2026-054` `§O-8.2`).

### 3.3 Higiene

No se reproduce ningún nombre ni dominio de víctima, **incluidas las dos chilenas de `KJ-2`**. No han confirmado nada y nombrarlas aquí amplificaría una reclamación de adversario. La comprobación la puede hacer cualquier organización sobre su propio dominio sin necesidad de que este informe lo publique.

### 3.4 Veredicto por nivel

| Nivel | Veredicto | Motivo |
|---|---|---|
| Estratégico | **Utilizable** | Concentración y cadencia medidas con cobertura alta |
| Operacional | **Utilizable** | Actividad comprobada al 22-12-2026 (`KJ-4`) |
| Táctico | **Utilizable, de terceros** | Mapa ATT&CK de `AA26-293A` y Huntress (`X-4`) |
| Técnico | **Parcial** | Análisis de proveedor, sin muestra propia; `X-2` es una recomendación negativa |

---

# NIVEL ESTRATÉGICO

> **`E-1` a `E-3` y `O-1` a `O-3` conservan la medición de noviembre sobre cti.fyi, que ya no se puede repetir. Lo vigente al 23-12-2026 está en `E-5`**, y donde ambas discrepan manda `E-5`.

## E-1. Cifras

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `134` | Entradas en la ventana | Octavo del semestre |
| `39` | **Entradas alemanas (29,1 %)** | Estados Unidos, 13 en esta fuente y 21 en ransomware.live (`KJ-1`) |
| `49` | Alemania + Suiza + Bélgica | **36,6 % del catálogo** |
| `28` | Países distintos | 27 en ransomware.live |
| `1` | Reclamación chilena en la ventana | **Hoy son dos** (`KJ-2`) |
| `133 / 134` | Entradas con dominio (99 %) | Comprobación inmediata por la víctima |
| `74 / 134` | Entradas con captura (55 %) | **La proporción más baja del lote tras BrainCipher** |
| `29` | **Días de actividad en 172** | Mediana 3/día, máximo 10; **publica por tandas** (`KJ-3`) |
| `0,0 d` | Retraso mediano declarado→visto | **No mide el tiempo desde la intrusión** (`KJ-3`) |
| `5 / 0` | Sitios registrados / activos al 19-11 | **Hoy `5 / 1`** (`KJ-4`) |
| `12` | Días sin publicar, según la versión 1.0 | **Eran siete** (corregido en 1.1); reanudó el 21-11 |

## E-2. La concentración alemana

| País | Entradas | Proporción |
|---|---|---|
| **Alemania** | **39** | **29,1 %** |
| Estados Unidos | 13 | 9,7 % |
| Italia | 8 | 6,0 % |
| Japón | 7 | 5,2 % |
| Suiza | 7 | 5,2 % |
| Reino Unido | 7 | 5,2 % |
| México | 4 | 3,0 % |
| Bélgica | 3 | 2,2 % |
| Otros 20 países | 46 | 34,3 % |

**Alemania triplica a Estados Unidos en esta fuente y lo duplica en ransomware.live.** Con 134 entradas y 28 países no es ruido de muestra pequeña. *(Corregido en 1.2:)* la versión 1.0 lo llamaba anomalía única en la cartera, y no lo es. En 2026, de los actores con 50 entradas o más, ocho no tienen a Estados Unidos en primer lugar, y cuatro —éste incluido— tienen a Alemania. SafePay es el de mayor proporción alemana de los cuatro.

Las dos explicaciones compatibles:

**Selección deliberada por geografía.** Un actor puede preferir una jurisdicción por capacidad de pago, por cobertura de seguro, por régimen de notificación obligatoria, o por idioma de negociación. Alemania puntúa alto en las cuatro.

**Concentración de la vía de acceso.** Si el acceso procede de credenciales de VPN y RDP robadas —como documenta `AA26-293A`— y esas credenciales proceden de un lote concreto, la geografía de las víctimas es la geografía del lote y no una decisión del actor.

**No se pueden distinguir con estos datos**, y la distinción es operativamente relevante: en el primer caso una organización alemana está más expuesta por ser alemana; en el segundo, lo está por usar un producto o un proveedor concretos. Va a `G-2`.

### E-2.1 Los sectores no concentran

Tecnología 24, Manufactura 22, Servicios profesionales 14, Otros 12, Sanidad 11. Ninguno por encima del 18 %. **La concentración de este actor es geográfica y no sectorial**, lo que debilita ligeramente la hipótesis de selección deliberada: un actor que elige por capacidad de pago suele mostrar también sesgo de sector.

### E-2.2 La víctima chilena, y qué hacer con ella

Nueve entradas latinoamericanas (6,7 %): cuatro mexicanas, **una chilena**, y el resto repartido.

*(Actualizado en 1.2)* Con la del 21 de noviembre son **dos reclamaciones chilenas**.

| Fecha del listado | Sector según la fuente | Lo que se sabe |
|---|---|---|
| 2026-10-05 | Distribución de climatización | Un investigador describe finiquitos y contratos con nombres, RUT y firmas entre lo publicado días después. Sin declaración de la empresa al 28-10-2026 |
| 2026-11-21 | Financiación a pymes | Sólo la reclamación, recogida por varios rastreadores. Sin muestras ni confirmación conocidas |

En el censo de 2026 de ransomware.live hay 49 reclamaciones chilenas: 21 de Qilin, 10 de TheGentlemen y 2 de SafePay. No cambia la prioridad nacional, que sigue siendo Qilin (`CTI-2026-015`). Sí cambia una cosa: **si se filtran datos laborales, los afectados son personas**, y la organización debe prever la notificación que le corresponda.

## E-3. Los cinco sitios: ni caída simultánea ni cese *(reescrita en 1.2)*

| Dirección | Estado | Uso |
|---|---|---|
| `safepaypfxntwixwjrlcscft433ggemlhgkkdupi2ynhtcmvdgubmoyd.onion` | **Disponible al 23-12-2026** | Sede desde el 19-08-2025: 373 entradas |
| `j3dp6okmaklajrsk6zljl5sfa2vpui7j2w6cwmhmmqhab6frdfbphhid.onion` | Retirada | Sede de mayo a agosto de 2025: 144 entradas |
| `nz4z6ruzcekriti5cjjiiylzvrmysyqwibxztk6voem4trtx7gstpjid.onion` | Retirada | Sede de enero a abril de 2025: 88 entradas |
| Otras dos | Retiradas | Sin entradas enlazadas; no sabemos cuándo se usaron |

La versión 1.0 leyó «cinco de cinco inactivas» como una caída en bloque. **No lo era.** El actor cambió de sede al menos dos veces en 2025 y las antiguas quedaron registradas. La única relevante, la actual, responde.

Con eso se resuelven las tres lecturas que se dejaron abiertas:

1. **Cese: refutado.** 38 entradas entre el 21 de noviembre y el 22 de diciembre de 2026.
2. **Migración: refutada para este episodio.** Las 38 salieron de la misma dirección.
3. **Interrupción rutinaria: es la que encaja**, y la versión 1.0 la consideró la menos probable. En 2026 los huecos entre días con publicación tienen mediana de 5 días y percentil 90 de 14; el mayor fue de 24, en febrero.

> **La cautela sobre el campo de disponibilidad se confirmó.** `CTI-2026-054` `§O-7.1` ya advertía de que se contradice en el 31 % de los casos. La señal fiable fue la aparición de entradas nuevas, no ese campo. Seguimos sin comprobar el sitio directamente.

## E-4. Decisiones que este informe pide

1. **Para una organización alemana: es el segundo actor por reclamaciones en su país en 2026.** Revisar el acceso remoto con el mapa de `X-4`.
2. **Para una organización chilena:** hay dos reclamaciones en tres meses. Exigir factor resistente a suplantación en la VPN y guardar una copia de seguridad fuera de la red.
3. **No adoptar la contramedida de configuración regional.** Véase `X-2`. Es una recomendación negativa explícita y es la aportación más útil del nivel técnico.
4. **Vigilar por entradas nuevas, no por el estado del sitio ni sólo por el prefijo** de `X-1`.
5. **Volver a medir antes del 22 de enero de 2027**, tras el plazo que el actor fijó para mediados de enero en su reclamación de diciembre.

## E-5. Revalidación del 23 de diciembre de 2026: qué se ha comprobado y qué no

Medición propia sobre ransomware.live. El campo de fecha de ataque de esa fuente es estimado y no se usa: todo se cuenta por fecha de descubrimiento.

| Tramo | Entradas | Alemania | Estados Unidos | LATAM | Chile |
|---|---|---|---|---|---|
| Histórico, desde 19-11-2024 | 651 | 143 (22,0 %) | **224 (34,4 %)** | 43 | 2 |
| Año 2025 | 376 | 81 (21,5 %) | **168 (44,7 %)** | 25 | 0 |
| Año 2026 | 229 | **61 (26,6 %)** | 38 (16,6 %) | 15 | 2 |
| Ventana de la versión 1.0 | 135 | **44 (32,6 %)** | 21 (15,6 %) | 9 | 1 |
| Desde el 20-11-2026 | 38 | **6 (15,8 %)** | 5 (13,2 %) | 4 | 1 |

De las 61 alemanas de 2026, 46 llevan dominio `.de`. Las otras 15 dependen por completo del enriquecimiento de la fuente.

### Qué se ha revalidado y qué NO

| Juicio | Veredicto | Base |
|---|---|---|
| `KJ-1` · Alemania | **MODIFICADO** | Primer país en 2026, no en el histórico; la exclusividad se refuta |
| `KJ-2` · Chile | **MODIFICADO** | Segunda reclamación el 21-11-2026 |
| `KJ-3` · regularidad | **REFUTADO en su lectura** | El 67 % de las entradas cae en días de ocho o más; el retraso de cero días no mide lo que se decía |
| `KJ-4` · cese o migración | **REFUTADO: sigue activo** | 38 entradas nuevas desde la misma dirección |
| `KJ-5` · prefijo | **MODIFICADO** | Una de cinco direcciones; la condición de caducidad ya se cumplía |
| `KJ-6` · interruptor de idioma | **MODIFICADO** | Documentado en muestra; se retira la rebaja de 1.1 |
| `KJ-7` · equipo cerrado | **REVALIDADO** | Otra base: Bitdefender, Huntress y lo que el grupo declara |
| `KJ-8` · aviso conjunto | **REVALIDADO** | Leído de nuevo en el original; no consta revisión posterior al 20-10-2026 |
| `KJ-9` · titularidad de las IP | **REVALIDADO** | `whois` y RDAP repetidos sobre las nueve |
| `KJ-10` · contraste del perfil | **REFUTADO en parte** | Los cuatro elementos «sin apoyo» están en un análisis de muestra |

**Lo que NO se ha podido comprobar:**

- La causa de la concentración alemana (`G-2`). `I-2` sigue sin hacerse.
- Las cifras de cti.fyi: cobertura de captura, revisiones y cambios de título de `O-2`.
- Si el cifrador actual conserva el interruptor de idioma.
- Si las dos intrusiones chilenas ocurrieron como el actor las cuenta.

La caducidad se extiende **30 días, hasta el 2027-01-22**: el actor está activo y publica cada pocos días.

---

---

# NIVEL OPERACIONAL

## O-1. Identificación

| Campo | Valor | Procedencia |
|---|---|---|
| Nombre | safepay · SafePay | Prefijo de su dirección y extensión declarada |
| Primera entrada observada | 2026-05-19 | Medición propia — **borde de la ventana**, el actor es anterior |
| Última entrada observada | **2026-12-22** | Medición propia sobre ransomware.live, 23-12-2026 |
| Aparición | **Agosto de 2024** según `AA26-293A`; otoño de 2024 según proveedores | Aviso oficial y proveedores |
| Linaje | Solapamiento extenso con el código filtrado de LockBit Black | **Análisis de muestra de Huntress** |
| Modelo | **Equipo cerrado, no RaaS** | Bitdefender, Huntress y declaración del grupo (`KJ-7`) |
| Acceso | Credenciales de VPN y RDP, fuerza bruta y vulnerabilidades expuestas | **`AA26-293A`** |
| Permanencia | 24 horas o menos hasta el cifrado | Bitdefender, 2025 |
| Negociación | Portal por Tor (`AA26-293A`) **y enlace por red TON** (Huntress) | Aviso oficial y análisis de muestra |
| Sitios | 5 registrados · **1 disponible** | Medición propia, 23-12-2026 (`E-3`) |

**Sobre el borde de la ventana.** La primera entrada observada cae el 19 de mayo, que es el primer día del recorte de seis meses. Eso significa que **el actor ya estaba activo antes** y que este expediente no mide su inicio. Es el artefacto de recorte documentado en `CTI-2026-054` `§E-1.2`, y se consigna para que nadie lea «primera entrada 19 de mayo» como fecha de aparición.

## O-2. El catálogo

| Medición | Valor | Lectura |
|---|---|---|
| Con dominio | **133 / 134 (99 %)** | **Comprobable por la víctima** |
| Con captura | 74 / 134 (55 %) | La segunda proporción más baja del lote |
| Con país | 115 / 134 (86 %) | Base sólida para `KJ-1` |
| Con fecha declarada | 102 / 134 (76 %) | — |
| Con revisión posterior | 3 / 134 (2 %) | **Apenas edita sus entradas** |
| Con historial de título | 0 | **No desenmascara progresivamente** |

Dos observaciones.

**La primera: el título es el dominio, como en `krybit`.** Eso sitúa el catálogo en los niveles medios de la escala de prueba de `CTI-2026-048` `Anexo D` y lo hace comprobable en minutos por el afectado. Es el rasgo que convierte `KJ-1` y `KJ-2` en accionables y no sólo en informativos.

**La segunda: no hay ni un cambio de título en 134 entradas.** El actor publica el dominio completo desde el principio y no lo desenmascara por partes, como otros de `CTI-2026-054` `§E-3`. *(Corregido en 1.2:)* de ahí **no se sigue que no gradúe la presión**. La gradúa de otro modo: lista, amenaza con un plazo y filtra después. El aviso conjunto añade **llamadas telefónicas** a la víctima.

## O-3. Cadencia: tandas de ocho a diez entradas *(corregida en 1.2)*

La tabla de la versión 1.0, tomada de cti.fyi, situaba a este actor como el más regular del lote. Repetida sobre ransomware.live en la misma ventana, el orden cambia:

| Actor | Entradas | Días con actividad | Mediana/día | Máximo en un día | Entradas en días de 8 o más |
|---|---|---|---|---|---|
| **safepay** | 135 | 31 | 3 | 10 | **90 (67 %)** |
| krybit | 151 | 54 | 2 | 14 | 47 (31 %) |
| dragonforce | 151 | 56 | 1 | 23 | 46 (30 %) |
| Storm | 89 | 22 | 3 | 11 | 19 (21 %) |
| Booba Project | 70 | 20 | 3 | 10 | 10 (14 %) |
| BrainCipher | — | — | — | — | No medido de nuevo |

**Es el que más concentra sus publicaciones, no el que menos.** Las tandas gigantes que cti.fyi atribuía a `krybit` y `Storm` —45 y 73 entradas en un día— **eran cargas acumuladas de la fuente, no conducta del actor**: en ransomware.live nunca pasan de 14 y 11, como recogen ya `CTI-2026-057` y `CTI-2026-060` en su versión 1.1.

**La cadencia de SafePay no tenía ese defecto.** Las dos fuentes coinciden: 29 y 31 días de actividad, mediana de tres y máximo de diez. Lo que falló fue la comparación, porque los demás actores estaban mal medidos.

El retraso mediano de cero días entre fecha declarada y descubrimiento **no informa sobre la víctima**: mide cuándo ve la entrada el rastreador.

> **Se retira la conclusión de que «no hay intervalo».** La versión 1.0 dedujo que toda la secuencia cabía en cuarenta y ocho horas. Lo único documentado es el tramo de acceso a cifrado: 24 horas o menos, según Bitdefender. El tiempo entre la intrusión y el listado es desconocido.

La recomendación se mantiene, con esa otra base: con menos de un día entre acceso y cifrado, la detección tiene que estar en **el uso de la credencial de acceso remoto**.

## O-4. Clasificación

Triaje de `CTI-2026-042` `Anexo D`: cumple **seis criterios de siete**. Sitio de filtración con víctimas nombradas, infraestructura propia y activa, continuidad de dos años, portal de negociación, análisis primario con muestra y aviso oficial. Queda sin acreditar la confirmación por la propia víctima, que no se ha buscado de forma sistemática.

**Clase: marca con operación, activa.**

### O-4.1 El carácter de equipo cerrado, con otra base

La versión 1.0 lo dedujo de la cadencia: un programa de afiliados produciría tandas y aquí no habría ninguna. **Sí las hay** (`O-3`), así que ese argumento no vale.

El juicio se sostiene por otra vía: Bitdefender no encuentra publicidad ni reclutamiento, Huntress lo describe como grupo cerrado y el propio grupo niega ser un servicio. Es `KJ-7`.

## O-5. Hipótesis y pre-mortem

**H-1.** *La concentración alemana refleja la vía de acceso y no una selección de objetivo.* **Posible** *(40–60 %)*. Apoyo: no hay concentración sectorial, lo que un actor que elige por capacidad de pago suele mostrar. En contra: Alemania puntúa alto en todos los criterios por los que un actor elegiría.

**H-2.** *El actor ha cesado.* **Refutada** el 23-12-2026 (`KJ-4`).

**H-3.** *El actor está migrando infraestructura.* **Refutada** para este episodio: misma dirección.

**H-4.** *Es un equipo cerrado.* **Muy probable** *(80–95 %)*. Es `KJ-7`.

**H-5.** *El interruptor de idioma existe.* **Muy probable** *(80–95 %)* en las primeras muestras; sin determinar en las actuales. Es `KJ-6`.

### Pre-mortem

*El pre-mortem de la versión 1.0 acertó.* Señalaba `KJ-4` como el juicio más frágil, porque dependía de un campo de disponibilidad poco fiable. Así fue. El modo de fallo que **no** previó fue el de `KJ-6` y `KJ-10`: tratar el silencio de un aviso como prueba.

*Hoy el punto frágil es `KJ-1`.* Si la fuente resuelve dominios `.de` a Alemania aunque la organización opere en otro país, la concentración está inflada. En 2026 son 46 de 61. Es `I-2`.

---

# NIVEL TÉCNICO

## X-1. El prefijo legible, y su límite

Las 373 entradas con enlace desde el 19 de agosto de 2025 se sirvieron desde una sola dirección:

```
safepaypfxntwixwjrlcscft433ggemlhgkkdupi2ynhtcmvdgubmoyd.onion
```

Los siete primeros caracteres son legibles, lo que indica generación dirigida. **Pero sólo ocurre en una de sus cinco direcciones conocidas**: las dos sedes anteriores con entradas enlazadas no llevan prefijo (`E-3`).

**Valor operativo, limitado:** una dirección nueva que empiece por `safepay` sería candidata a ser suya. No encontrarla no significa nada, porque ya ha usado sedes sin prefijo.

**La condición de caducidad estaba cumplida de antemano.** La versión 1.0 la fijó en «la aparición de un sitio suyo sin prefijo». Hay cuatro, todos anteriores.

## X-2. El interruptor de idioma, y por qué no se debe convertir en contramedida

Huntress documenta que el cifrador **consulta `GetSystemDefaultUILanguage` y se detiene ante idiomas cirílicos**. Bitdefender describe la comprobación sobre el teclado. Xcitium (30-10-2025) y ThreatLocker (31-07-2025) afirman que las muestras posteriores la eliminaron, sin hash que lo acredite.

De ahí surge una tentación que este informe quiere atajar explícitamente, porque es una contramedida que algunos equipos han adoptado y que **no debe adoptarse**:

**Primer motivo: sólo funcionaría contra un actor.** Una configuración regional elegida para disuadir a este cifrador no tiene efecto sobre los otros cinco actores de este lote, ni sobre Qilin, ni sobre ninguno que no implemente esa comprobación. Es una defensa de alcance uno.

**Segundo motivo, y es el decisivo: depende de que el adversario mantenga una decisión que puede revertir en una compilación.** El interruptor existió porque al actor le conviene, no porque esté obligado. **Según dos proveedores, ya lo retiró.** Hacerlo cuesta una línea de código y una nueva compilación. **Una defensa que el adversario puede anular unilateralmente y en horas no es una defensa: es una suposición.**

**Tercer motivo, de coste:** cambiar la configuración regional de los sistemas de producción tiene efectos reales sobre ordenación, formatos de fecha, codificación y comportamiento de aplicaciones. Es un coste cierto contra un beneficio hipotético y revocable.

> **Recomendación: no.** Y la lección general, que va más allá de este actor: **una contramedida basada en un comportamiento deliberado del adversario tiene por vida útil el tiempo que el adversario tarde en cambiar de opinión.** Las contramedidas que valen se apoyan en lo que el adversario **necesita** hacer —autenticarse, moverse, extraer datos—, no en lo que elige hacer.

## X-3. Los elementos del perfil y qué hacer con cada cosa

| Elemento declarado | Qué permite |
|---|---|
| Extensión `.safepay` · nota `readme_safepay.txt` | **Comprobación por la víctima.** Posterior al cifrado: no es detección |
| Credenciales de VPN y RDP robadas como acceso | **El único punto con holgura temporal** (`O-3`). Autenticación resistente a suplantación en todo acceso remoto |
| 24 horas o menos entre acceso y cifrado (Bitdefender) | **La revisión diaria de bitácoras llega tarde**; hace falta alerta, no revisión |
| `ShareFinder.ps1` para reconocimiento | Nombre de guion público y reutilizado. **Débil como indicador**, útil como patrón de comportamiento: enumeración de recursos compartidos desde una cuenta que no suele hacerla |
| WinRAR y Rclone para exfiltración | Herramientas legítimas. **Lo detectable es el volumen y el destino, no el binario** |
| Cifrador en biblioteca, ejecutado con binarios firmados del sistema (`regsvr32.exe`, según Huntress) | **Alerta** por carga de una biblioteca desde ruta de usuario. Hay hash publicado de una muestra antigua, de poco valor |
| Ofuscación por triple XOR | Detalle de análisis, **sin valor defensivo** |
| Negociación por Tor **y por red TON** | **El elemento más interesante y el menos aprovechable.** Un canal de negociación sobre una cadena de bloques pública implica trazas públicas, pero no hay identificador que seguir |

**Los tres que generan acción son el acceso remoto, el volumen de salida y la ejecución de bibliotecas con binarios del sistema**, y ninguno es específico de este actor.

---

## X-4. Mapa MITRE ATT&CK

**[A]** aviso conjunto `AA26-293A`, tablas 6 a 16; **[H]** Huntress, dos intrusiones con muestra. Nada de este mapa es observación propia.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Acceso inicial | T1133 | External Remote Services | VPN y otros servicios remotos, con entrada desde direcciones de «Mullvad» [A]; acceso por RDP [H] |
| Acceso inicial | T1190 | Exploit Public-Facing Application | Cinco CVE en sistemas expuestos, con guiones automáticos (`O-7.1`) [A] |
| Acceso a credenciales | T1110 | Brute Force | Ataques de fuerza bruta contra contraseñas [A] |
| Ejecución | T1059.001 | Command and Scripting Interpreter: PowerShell | PowerShell en la red de la víctima [A]; intento con `ShareFinder.ps1` [H] |
| Ejecución | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | Órdenes por consola [A][H] |
| Ejecución | T1569.002 | System Services: Service Execution | PsExec en equipos remotos [A] |
| Persistencia | T1098 | Account Manipulation | Privilegios de administrador en cuentas existentes [A] |
| Escalada de privilegios | T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control | Elevación mediante un objeto COM [A][H] |
| Sigilo | T1218 | System Binary Proxy Execution | Ejecución a través de binarios firmados del sistema [A] |
| Sigilo | T1027.002 | Obfuscated Files or Information: Software Packing | Ejecutable empaquetado [A] |
| Sigilo | T1070.004 | Indicator Removal: File Deletion | El cifrador puede borrarse tras actuar [A] |
| Degradación de defensas | T1685 | Disable or Modify Tools | Desactivación de Windows Defender y otras protecciones [A][H] |
| Descubrimiento | T1135 | Network Share Discovery | Enumeración de recursos compartidos [H] |
| Descubrimiento | T1614.001 | System Location Discovery: System Language Discovery | `GetSystemDefaultUILanguage`, en muestra antigua; vigencia desconocida (`KJ-6`). Asignación nuestra sobre lo descrito por [H] |
| Movimiento lateral | T1021.001 | Remote Services: Remote Desktop Protocol | RDP con cuenta válida [A] |
| Movimiento lateral | T1021.002 | Remote Services: SMB/Windows Admin Shares | SMB con cuenta válida [A] |
| Movimiento lateral | T1021.006 | Remote Services: Windows Remote Management | Órdenes remotas por WinRM [A] |
| Recolección | T1560.001 | Archive Collected Data: Archive via Utility | WinRAR y 7-Zip [A][H] |
| Exfiltración | T1048 | Exfiltration Over Alternative Protocol | WinSCP y RClone [A]; FileZilla [H] |
| Exfiltración | T1567 | Exfiltration Over Web Service | OneDrive [A] |
| Impacto | T1486 | Data Encrypted for Impact | ChaCha20 con RSA, total o parcial [A] |
| Impacto | T1490 | Inhibit System Recovery | Parada de copias de volumen y borrado de copias en red [A] |
| Impacto | T1657 | Financial Theft | Rescate, sitio de filtración y llamadas a la víctima. Descrito en [A]; asignación nuestra |

---

## O-7. El aviso conjunto AA26-293A, y qué cambia

<!-- cti:detalle -->

El 20 de octubre de 2026 —veintinueve días antes de que se emitiera la versión 1.0 de este informe, y sin que su redacción lo recogiera— seis agencias publicaron `AA26-293A`, «#StopRansomware: SafePay Ransomware». **Que un expediente de esta cartera se emitiera sin citar un aviso conjunto existente es un fallo de colección propio, y queda consignado como tal** en el `Anexo G`.

**Lo que el aviso añade sobre el actor.** Al menos 600 víctimas de múltiples sectores de infraestructura crítica desde agosto de 2024, en Norteamérica, Sudamérica, Europa y Australia. Acceso inicial por exposición de credenciales, ataques de fuerza bruta y explotación de acceso por VPN —con el detalle operativo de que **los operadores entran desde direcciones del proveedor comercial de VPN «Mullvad»**, usando cuentas obtenidas por phishing—. Cinco CVE, todos en sistemas expuestos a Internet. Movimiento lateral con PsExec, WinRM y RDP. Cifrado híbrido ChaCha20 con RSA y extensión `.SafePay`. Parada de las copias de volumen, reinicio de los NAS a valores de fábrica y, en algunos casos, borrado de todas las copias de seguridad en red.

### O-7.1 Los cinco CVE, y la cautela sobre el producto

El aviso lista cinco identificadores y **no nombra el producto afectado de ninguno**: los da con su CWE y los describe como vulnerabilidades «de productos de dispositivo de borde» (los dos primeros) y «en sistemas expuestos a Internet» (los tres siguientes).

| CVE | CWE | Cómo lo describe el aviso |
|---|---|---|
| `CVE-2020-3259` | CWE-200 | «CVE conocidos de productos de dispositivo de borde» |
| `CVE-2023-20269` | CWE-288 | «CVE conocidos de productos de dispositivo de borde» |
| `CVE-2023-27532` | CWE-306 | Explotación «en sistemas expuestos a Internet» |
| `CVE-2024-40711` | CWE-502 | Explotación «en sistemas expuestos a Internet» |
| `CVE-2024-40766` | CWE-284 | Explotación «en sistemas expuestos a Internet» |

**La cautela:** la correspondencia de estos identificadores con productos concretos —concentradores de acceso remoto, copias de seguridad, cortafuegos— es de dominio público en el registro CVE y en el catálogo de vulnerabilidades explotadas conocidas, **pero no la hace este aviso**. Quien priorice parcheo debe resolver cada identificador contra el registro y no contra este informe ni contra el aviso. Lo que sí se puede afirmar sin añadir nada: **los cinco son de sistemas de cara a Internet, y ninguno requiere que el adversario tenga ya un pie dentro**.

### O-7.2 El eje del acceso remoto, por tercera vez

El vector declarado por el aviso —credencial válida contra VPN, más RDP en el movimiento lateral— coloca a este actor en el mismo eje que la cartera ya había identificado en dos expedientes anteriores. **El dato nuevo y accionable es el de Mullvad:** si los operadores entran por un proveedor comercial de VPN conocido, entonces **el origen del acceso es caracterizable sin conocer al adversario**. Una autenticación correcta desde una dirección de salida de un servicio comercial de VPN, contra un concentrador corporativo y a horas que no corresponden al titular, es una señal construible con lo que cualquier organización ya registra.

**Y la consecuencia defensiva:** con 24 horas o menos entre acceso y cifrado, según Bitdefender, la detección tiene que estar en el acceso y no en la exfiltración.

## 14. Brechas de inteligencia y requisitos de colección

**G-1. CERRADA el 23-12-2026.** El actor no cesó ni migró (`KJ-4`).
→ **I-1.** Cumplido: el disparador del 3 de diciembre se resolvió con entradas nuevas desde el 21 de noviembre. **Nuevo disparador:** un silencio superior a 24 días, su mayor pausa de 2026.

**G-2. No sabemos si la concentración alemana es selección o vía de acceso.** Decide si una organización alemana está expuesta por ser alemana o por usar un producto concreto.
→ **I-2.** Comprobar si las 39 entradas alemanas comparten proveedor de acceso remoto, rango de alojamiento o sector. **Sigue sin hacerse al 23-12-2026.** Es la pregunta de más valor del expediente.

**G-3. Las entradas latinoamericanas no están verificadas.** En Chile, la primera tiene una revisión independiente de lo filtrado; la segunda, sólo la reclamación.
→ **I-3.** Buscar declaraciones de las dos empresas chilenas o del CSIRT nacional. **Disparador:** la publicación de datos de la segunda.

**G-4. CERRADA en parte.** Hay análisis de muestra (Huntress) y aviso oficial. **Queda abierto** si el cifrador actual conserva el interruptor de idioma.
→ **I-4.** Buscar análisis de una muestra de 2026 con hash. **Disparador:** cualquier informe que aporte uno.

**G-5. CERRADA el 23-12-2026.** El prefijo legible sólo está en una de sus cinco direcciones (`KJ-5`).
→ **I-5.** Retirado.

**G-6. La captura de pantalla sólo acompaña al 55 % de las entradas** y no se sabe si es decisión del actor o del raspador.
→ **I-6.** Comparar con la cobertura de captura que da el otro rastreador de la cartera para el mismo actor.

---

# ANEXOS

## Anexo A — Indicadores

### A.1 — Infraestructura

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| domain | `safepaypfxntwixwjrlcscft433ggemlhgkkdupi2ynhtcmvdgubmoyd.onion` | **Sede de publicación desde el 19-08-2025**: 373 entradas. **Disponible al 2026-12-23** | Alta como registro | 90 días | Vigilancia |
| pattern | **Dirección de servicio oculto v3 con prefijo `safepay`** | **Sólo en 1 de 5 direcciones conocidas** (`X-1`). Un acierto informa; una ausencia, no | Baja como método | 2027-01-22 | **No usar como única vigilancia** |
| artefacto | **38 entradas entre el 2026-11-21 y el 2026-12-22, desde la misma dirección** | `KJ-4`. **Activo: ni cese ni migración** | **Alta** | 2027-01-22 | Vigilancia |

### A.2 — Comprobables por la víctima, y la recomendación negativa

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| pattern | **Extensión de fichero `.safepay`** | Documentada por `AA26-293A` y Huntress. Posterior al cifrado | **Alta** | Sin caducidad | **Comprobación por la víctima** |
| filename | `readme_safepay.txt` | Nota de rescate, documentada en muestra por Huntress | **Alta** | Sin caducidad | Comprobación por la víctima |
| pattern | **Entrada cuyo título es el dominio, sin enmascarar y sin revisión posterior** | 133 de 134 con dominio, **0 con cambio de título**: no desenmascara por partes (`O-2`) | Alta | 90 días | **Comprobación por la víctima** |
| pattern | **Autenticación remota por VPN o RDP con credencial válida robada** | Vector documentado por `AA26-293A`. **El punto útil de detección**: 24 h o menos hasta el cifrado (`O-3`) | Alta como control | Sin caducidad | **Factor resistente a suplantación en todo acceso remoto** |
| pattern | **Enumeración de recursos compartidos desde una cuenta que no la realiza habitualmente** | `ShareFinder.ps1` declarado. **El nombre del guion es débil; el comportamiento no** | Moderada como control | Sin caducidad | Alerta |
| artefacto | **NO adoptar configuración regional de Europa del Este como contramedida** | **Recomendación negativa explícita** (`X-2`): alcance uno, ya retirada en muestras posteriores según dos proveedores, y con coste operativo cierto | **Alta como juicio** | Sin caducidad | **No implementar** |

### A.3 — Victimología

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| cartera | **Alemania, 61 de 229 en 2026 (26,6 %)** · Estados Unidos 38 | `KJ-1`. Primer país en 2026, no en el histórico. En la ventana de emisión, 39 de 134 según cti.fyi | Alta como recuento | 2027-01-22 | **Comprobación si opera en Alemania** |
| cartera | **49 de 134 en Alemania, Suiza y Bélgica (36,6 %)** | El eje completo | Alta como recuento | 90 días | Medición |
| cartera | **2 reclamaciones chilenas** (05-10 y 21-11-2026) · 43 LATAM en el histórico (6,6 %) | `KJ-2`. Sin confirmación conocida de las empresas | **Moderada**: país derivado | 2027-01-22 | **Comprobación inmediata del propio dominio** |
| cartera | **67 % de las entradas en días de ocho o más** · máximo 10 en la ventana | **Publica por tandas** (`O-3`) | Alta | 2027-01-22 | Análisis |
| cartera | **Retraso mediano declarado→visto de 0,0 días** | Mide al rastreador, **no el tiempo desde la intrusión** (`KJ-3`) | Alta | — | **No usar para estimar margen** |
| cartera | **Sin concentración sectorial**: ninguno por encima del 18 % | Debilita la hipótesis de selección por capacidad de pago (`E-2.1`) | Alta como recuento | 90 días | Análisis |
| artefacto | **Una segunda fuente da 618 y 521 víctimas en la misma página** | Y «visto por última vez» en marzo, **la misma fecha que asigna a otros tres actores** (`§3.2`) | Alta como observación | — | — |

### A.4 — Los indicadores de `AA26-293A`, con su titularidad verificada

<!-- cti:ioc -->

> **Antes de leer la tabla.** El aviso declara que sus indicadores se observaron **entre noviembre de 2024 y agosto de 2026** y que «deben interpretarse como infraestructura observada históricamente dentro de la ventana de actividad». **Esa ventana se cerró en agosto de 2026.** Por tanto, y aplicando la regla de caducidad de esta cartera, **ninguna de las nueve direcciones va a bloqueo hoy, ni siquiera la única calificada como mando y control.** La columna de acción permitida lo refleja. La titularidad se resolvió por `whois` y RDAP contra los registros regionales el **21-11-2026** y se repitió el **23-12-2026** sin cambios. *(Corregido en 1.2:)* tres direcciones figuraban con tipo `ipv4` y entraban en el agregado de bloqueo, en contra de esta misma nota; pasan a `artefacto`.

| Tipo | Valor | Titular verificado | Rol que le da el aviso | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|---|
| `artefacto` | `88.119.167.239` | UAB Bacloud (LT) | **«soc.dll command and control»** — **la única calificada como C2** del aviso. **Tipo `artefacto` y no `ipv4` deliberadamente:** su ventana de observación cerró en agosto de 2026, la acción permitida es búsqueda retrospectiva y no bloqueo, y con tipo `ipv4` entraría en el agregado plano, que es una lista de bloqueo | Alta como registro del aviso | **Ventana cerrada en 08-2026** | **Búsqueda retrospectiva en registros. NO bloqueo por antigüedad** |
| `artefacto` | `37.10.71.188` | servinga GmbH (DE) | «Used in exfiltration» | Alta como registro | Ventana cerrada | Búsqueda retrospectiva. **NO bloqueo por antigüedad** |
| `artefacto` | `77.37.49.40` | HOSTINGER LT | «SafePay victim intrusion» | Alta como registro | Ventana cerrada | Búsqueda retrospectiva. **NO bloqueo por antigüedad** |
| `artefacto` | `167.235.225.149` | Hetzner (`CLOUD-FSN1`) | «Client login panels» | Alta como registro | Ventana cerrada | Búsqueda retrospectiva. **NO bloqueo por antigüedad** |
| `artefacto` | `104.26.2.223` | **Cloudflare, Inc.** (`CLOUDFLARENET`) | «SafePay victim intrusion» | **Alta: titularidad verificada** | — | **NUNCA bloqueo.** Red de distribución compartida por millones de sitios |
| `artefacto` | `140.82.114.4` | **GitHub, Inc.** | «SafePay victim intrusion» | **Alta: titularidad verificada** | — | **NUNCA bloqueo.** Bloquearlo rompe el desarrollo de la organización |
| `artefacto` | `185.199.108.133` | **GitHub, Inc.** (GitHub Pages) | «SafePay victim intrusion» | **Alta: titularidad verificada** | — | **NUNCA bloqueo** |
| `artefacto` | `173.194.194.94` | **Google LLC** | «Hosting victim data» | **Alta: titularidad verificada** | — | **NUNCA bloqueo.** Y nótese el rol: **datos de la víctima**, no del adversario |
| `artefacto` | `5.255.11.134` | **YemenNet**, conjunto ADSL (`AS30873`) | «Used in exfiltration» | **Alta: titularidad verificada** | — | **NUNCA bloqueo.** Dirección de acceso residencial, presumiblemente dinámica y hoy de otro abonado |
| `artefacto` | **4 hostnames de equipo** (`WIN-…`) | — | Equipos observados en intrusiones | Moderada | Ventana cerrada | **Búsqueda en inventario propio.** Son nombres por omisión de Windows: coincidencia débil |
| `pattern` | **Acceso inicial desde direcciones de salida del proveedor comercial de VPN «Mullvad»** | — | Vector declarado por el aviso | **Alta como registro del aviso** | Sin caducidad | **Alerta: autenticación correcta desde salida de VPN comercial contra el concentrador corporativo** |

### A.5 — Herramientas del aviso: inventario, no bloqueo

<!-- cti:ioc -->

> **Regla de la casa, y esta vez la suscribe el propio aviso**, que advierte: «estas herramientas y aplicaciones no deben atribuirse como maliciosas sin evidencia analítica». **Ninguna entra en los agregados planos de indicadores.**

| Tipo | Valor | Contexto | Confianza | Acción permitida |
|---|---|---|---|---|
| `herramienta` | **PsExec · WinRM · RDP** | Movimiento lateral con utillaje del sistema | Alta como registro | **Inventario y control de uso. No bloqueo** |
| `herramienta` | **ScreenConnect · AnyDesk · TeamViewer** | El aviso los documenta usados «para transferir el programa dañino al sistema de la víctima» | Alta como registro | **Inventario: ¿están autorizados y quién los usa?** |
| `herramienta` | **7-Zip · WinRAR · FileZilla · RClone · WinSCP · OneDrive · Backblaze (`b2.exe`)** | Compresión y exfiltración | Alta como registro | **Inventario. Alerta por volumen y destino, no por presencia** |
| `herramienta` | **Mimikatz · `ShareFinder.ps1` · `SharpShares.exe` · NetExec (`nxc.exe`) · PowerShell** | Credenciales y descubrimiento. **`ShareFinder.ps1` corrobora el perfil del proveedor** (`KJ-10`) | Alta como registro | **Alerta por comportamiento: enumeración desde cuenta que no la hace habitualmente** |
| `herramienta` | **`nltest.exe` · `netscan.exe` · `dcsync.exe` · `Socks.exe` · CCleaner · AcronisDiskDirector** | Descubrimiento, túnel y borrado de rastro | Moderada | Inventario |
| `pattern` | **`svchost.exe` ejecutándose fuera de `System32`** | El aviso lo marca como sospechoso **sólo en esa condición** | Alta como control | **Alerta.** Sin la condición de ruta es un falso positivo garantizado |
| `pattern` | **Reinicio de NAS a valores de fábrica · parada de copias de volumen · borrado de copias en red** | Destrucción de la capacidad de recuperación | Alta como registro | **Alerta de máxima prioridad: ocurre antes del cifrado** |

## Anexo B — Fuentes y valoración

| # | Fuente | Grado | Qué aportó | Salvedad |
|---|---|---|---|---|
| 1 | API de cti.fyi, entradas y ficha de grupo, 2026-11-19 | **Medición propia** sobre datos de proveedor | Las 134 entradas, los 5 sitios, la victimología y la cadencia | Evaluada en `CTI-2026-054`. **El estado de los sitios procede de un campo que se contradice con otro en el 31 % de los casos** (`E-3`) |
| 2 | Ficha de perfil del grupo, misma fuente | **Proveedor, con indicio de redacción sintética** | El linaje, el vector, el interruptor de idioma de `KJ-6`, el utillaje de `X-3` | Corroborada después casi por entero por las fuentes 7 y 8 (`KJ-10`), aunque quizá derive de la 8 |
| 3 | CTIWatch, ficha pública, 2026-11-19 | Proveedor, **prosa generada automáticamente** | **Nada utilizable**; contraste negativo en `§3.2` | 618 frente a 521 víctimas en la misma página; última actividad en marzo, **idéntica a la de otros tres actores** |
| 4 | `CTI-2026-015` | Propio | El contexto chileno de `E-2.2`: 20 de 30 víctimas chilenas son de Qilin | — |
| 5 | `CTI-2026-057` | Propio | El método de evaluación del prefijo legible de `X-1`, y el contraste de cadencia de `O-3` | Emitido el mismo día |
| 6 | `CTI-2026-048` Anexo D · `CTI-2026-042` Anexo D | Propio | La escala de prueba y el triaje de `O-4` | — |
| 7 | [`AA26-293A`](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a), 2026-10-20 | **Aviso oficial de seis agencias**, leído en original | Vector, cinco CVE, utillaje, indicadores y las técnicas de `X-4` | No menciona idioma ni linaje. **Ese silencio no prueba nada** (`KJ-10`) |
| 8 | [Huntress](https://www.huntress.com/blog/its-not-safe-to-pay-safepay), actualizado el 2026-07-17 | **Proveedor, con muestra e intrusiones propias**, leído en original | Interruptor de idioma, solapamiento con LockBit Black, nota, XOR y TON | Muestras de las primeras intrusiones |
| 9 | [Bitdefender](https://www.bitdefender.com/en-us/blog/businessinsights/safepay-ransomware-attacks-ttps), 2025-09-04 | Proveedor, leído en original | Equipo cerrado; 24 horas o menos hasta el cifrado | Sin identificadores ATT&CK |
| 10 | [Xcitium](https://threatlabsnews.xcitium.com/blog/safepay-ransomware-family-overview-technical-analysis-ttps-and-xcitiums-protection/), 2025-10-30 · [ThreatLocker](https://www.threatlocker.com/blog/safepay-ransomware-explained-iocs-ttps-and-defense-strategies), 2025-07-31 | Proveedores, leídos en original | La retirada de la comprobación de idioma | **Lo afirman sin hash ni fecha** |
| 11 | ransomware.live, histórico del grupo, censo de 2026 y catálogo de sitios, 2026-12-23 | **Medición propia** sobre datos de rastreador | Toda la sección `E-5` | País enriquecido y fecha de ataque estimada |
| 12 | Prensa y rastreadores sobre los dos casos chilenos, octubre a diciembre de 2026 | Un investigador independiente y dos agregadores | `E-2.2` | **No se enlazan porque nombran a las víctimas** |
| 13 | Prensa especializada, 2026-12-23 | Secundaria | El plazo de mediados de enero de la reclamación del 21-12-2026 | Nombra a la víctima: no se enlaza. Otra crónica da un día distinto |

## Anexo C — Léxico de probabilidad y confianza

ICD 203. **Casi con certeza** ≥99 % · **muy probable** 80–95 % · **probable** 55–80 % · **posible** 40–60 % · **improbable** 20–45 % · **muy improbable** 5–20 %. La **confianza** califica la base de prueba. Aquí: alta para los recuentos; moderada para lo que depende del campo de país y para lo que sólo afirma un proveedor; **baja para la vigencia actual del interruptor de `KJ-6`**.

## Anexo D — Cómo decidir si un actor ha cesado o está migrando

Procedimiento para el caso de `KJ-4`, que se repetirá. Coste: treinta minutos más una espera de catorce días.

**Paso 1 — Comprobar si las direcciones cayeron a la vez o en secuencia.** La caída simultánea de varios servicios ocultos independientes apunta a **abandono deliberado del conjunto**, que es lo que hace quien migra. La caída escalonada apunta a desgaste o a pérdida progresiva de acceso al alojamiento.

**Paso 2 — Comparar el silencio con la cadencia previa.** Doce días no significan lo mismo en un actor que publicaba cada tres días que en uno que publicaba en tandas con huecos de dos meses. **Hay que medir el silencio en unidades de la cadencia propia del actor**, no en días. *(Corregido en 1.2:)* y no con la mediana sola, sino con **la cola**: aquí la mediana de 2026 es de 5 días, pero el percentil 90 es 14 y el máximo 24. **Doce días estaban dentro de lo normal.**

**Paso 3 — Buscar reaparición por patrón antes de concluir.** Si el actor usaba prefijo legible, el patrón permite encontrar infraestructura nueva **sin esperar a que publique**. Es la única comprobación que puede dar un resultado positivo durante el silencio.

**Paso 4 — Comprobar si hay anuncio de autoridad.** Un cese por detención deja rastro oficial, normalmente con días de retraso. Su ausencia no prueba nada; su presencia lo resuelve.

**Paso 5 — Fijar la fecha de decisión antes de empezar a esperar, y qué se concluirá en cada caso.** Sin ese paso, el expediente se queda abierto indefinidamente y el silencio se interpreta como lo que convenga. Aquí se fijó **el 3 de diciembre de 2026**; si no hay publicación ni infraestructura nueva, se reclasifica a **inactivo**; si reaparece, a **migración confirmada**. **Resultado:** publicó desde la misma dirección, un desenlace que las dos opciones no preveían. Conviene incluir siempre «sigue igual».

> **El paso más importante es el segundo, y es el que casi nunca se hace.** «Lleva doce días sin publicar» no es una observación interpretable por sí sola: lo interpretable es si supera las pausas que ya ha hecho antes. La misma idea que `CTI-2026-046` `Anexo D` aplicó a los rankings de siete días —**una cifra absoluta sin su línea de base no dice nada**—, aplicada aquí al silencio en lugar de a la actividad.
>
> Y el quinto es el que evita el peor resultado posible, que no es equivocarse: es **no concluir nunca**.

## Anexo E — Marcos de referencia empleados

ICD 203. Escala de Almirantazgo con los grados propios de la cartera. TLP 2.0 y PAP. Triaje de actor nuevo de `CTI-2026-042` `Anexo D`. Escala de prueba de ocho niveles de `CTI-2026-048` `Anexo D`. Método de evaluación de prefijo legible de `CTI-2026-057` `Anexo D`. Especificación de servicios ocultos versión 3 de Tor. MITRE ATT&CK v20.2, con mapa desde la versión 1.2 (`X-4`), basado en el aviso conjunto y en un análisis de muestra.

## Anexo F — Paquete legible por máquina

| Medición | Procedimiento |
|---|---|
| Entradas | `GET /api/v1/posts?group=safepay&since=2026-05-19&limit=500` — **cti.fyi exige licencia desde diciembre de 2026** |
| Infraestructura | `GET /api/v1/groups/safepay` → `locations[]` |
| Concentración | Agrupar `enriched_metadata.country_iso`; Alemania = 39 de 115 con país |
| Cadencia | Agrupar `discovered[:10]` → 29 claves, mediana 3, máximo 10 |
| Retraso | Mediana de `discovered − published` sobre las 102 con ambas fechas → 0,0 días |
| Estado | Campo `site_status` de cada `location`; **contrástese con `available`**, que discrepa en el 31 % de los casos del lote |
| **Revalidación de 1.2** | `GET https://api.ransomware.live/v2/groupvictims/safepay` y `/v2/victims/2026`; agrupar por `discovered[:10]` y `country`. **No usar `attackdate`** |

## Anexo G — Control de cambios

| Versión | Fecha | Qué cambió | Qué juicio se movió |
|---|---|---|---|
| **1.2** | **2026-12-23** | **Revalidación completa sobre un segundo rastreador, porque cti.fyi exige licencia.** El actor publicó 38 entradas entre el 21-11 y el 22-12-2026 desde la misma dirección: ni cese ni migración. Segunda reclamación chilena. Se corrigen tres errores propios: el silencio de noviembre estaba dentro de sus pausas normales, las cinco direcciones no cayeron a la vez, y la ausencia de un dato en `AA26-293A` se tomó por prueba en contra cuando Huntress ya lo documentaba con muestra. Se añaden `E-5` y el mapa ATT&CK de `X-4`. Tres IP con la ventana cerrada pasan de `ipv4` a `artefacto` y salen del agregado de bloqueo | **Refutados: la lectura de regularidad de `KJ-3`, el cese de `KJ-4` y la segunda mitad de `KJ-10`. Modificados: `KJ-1`, `KJ-2`, `KJ-5`, `KJ-6`. Revalidados: `KJ-7`, `KJ-8`, `KJ-9`.** `caduca` pasa a 2027-01-22, 30 días, por ser un actor activo. Sin comprobar: la causa de la concentración alemana (`G-2`) |
| **1.1** | **2026-11-21** | **Incorpora el aviso conjunto `AA26-293A` (20-10-2026, seis agencias), que la versión 1.0 no citaba pese a ser veintinueve días anterior: fallo de colección propio, consignado como tal** (`KJ-8`, `O-7`). **Corrige `KJ-4`**: la última entrada no es del 7 de noviembre sino **del 12**, corroborada por CYFIRMA, de modo que el silencio era de siete días al cierre de 1.0 y no de doce; y la dirección de publicación vuelve a figurar disponible, por lo que **el escenario por omisión pasa de cese a continuidad**. **Rebaja `KJ-6`** de *posible* a *improbable*: seis agencias con 600 víctimas no documentan el interruptor de idioma, y la ausencia refuerza la recomendación negativa de `X-2`. **Añade `KJ-9`**, hallazgo propio: **cuatro de las nueve direcciones IP del aviso son de Cloudflare, GitHub y Google, y una quinta un conjunto ADSL residencial**, con titularidad verificada por `whois`/RDAP, de modo que una ingesta ciega bloquearía servicios legítimos de uso masivo —el aviso advierte de verificar antes de bloquear, así que el fallo estaría en la ingesta— (`A.4`). **Añade `KJ-10`**: el perfil del proveedor queda corroborado en cinco elementos y sin apoyo en cuatro. Añade `O-7`, `A.4` y `A.5` | **`KJ-4` corregido · `KJ-6` rebajado a improbable · `KJ-7` apoyado en parte por `KJ-10` · `KJ-8`, `KJ-9`, `KJ-10` nuevos.** `KJ-1` gana corroboración indirecta (la policía alemana firma el aviso). **`caduca` NO se extiende: los juicios técnicos no se revalidaron** |
| 1.0 | 2026-11-19 | Emisión inicial. Incluye la concentración alemana del 29 % con Estados Unidos desplazado (`KJ-1`), la única víctima chilena del lote (`KJ-2`), la cadencia más regular de los seis y su consecuencia invertida sobre el margen de detección (`KJ-3`, `O-3`), los cinco sitios caídos (`KJ-4`), y **la recomendación negativa explícita de `X-2`** sobre la contramedida de configuración regional | — |

## Anexo H — Realimentación del consumidor

Este informe se corrige si se recibe: un factor común entre las entradas alemanas, que resolvería `G-2`; confirmación o desmentido de las empresas chilenas (`I-3`); o una muestra de 2026 que diga si el interruptor de idioma sigue presente (`I-4`).

**Dos peticiones de la versión 1.0 quedaron cumplidas el 21-11-2026 y se dejan escritas en lugar de borrarse**, porque el producto de esta cartera es la cadena de razones:

- *«Una entrada nueva publicada después del 7 de noviembre, que reclasificaría el estado.»* **Cumplida: existía ya al emitirse la versión 1.0** —publicada el 12 de noviembre— y no se vio. `KJ-4` corregido.
- *«Evidencia de que alguno de los cinco sitios responde, que invalidaría `KJ-4` entero.»* **Cumplida del todo el 23-12-2026** (`KJ-4`). En la versión 1.1 se dio por cumplida en parte: la dirección de publicación figura disponible, pero por el mismo campo de la fuente cuya fiabilidad el propio informe acotó en el 31 % de contradicción. Lo que la resolvió fueron las 38 entradas nuevas.

El disparador `I-1`, del 3 de diciembre de 2026, **se resolvió con el actor activo**. El siguiente es un silencio de más de 24 días o, en todo caso, la caducidad del 22 de enero de 2027.
