---
tlp: "TLP:CLEAR"
pap: "PAP:WHITE"
id: "CTI-2026-077"
version: "1.1"
tipo: "Perfil de operación de extorsión"
foco_regional: "Colombia y Brasil, con sanidad en ambos · ninguna reclamación chilena en 42 entradas"
niveles: ["Estratégico", "Operacional", "Táctico", "Técnico"]
autor: "Célula CTI"
actor: "WhiteArmor · `whitearmor`"
fecha: "2026-12-23"
caduca: "2027-02-21"
distribucion: "Dos análisis primarios leídos en original: ZenoX, sobre el servidor de la operación colombiana, y CloudSEK, sobre el panel de afiliados y el cifrador. Se cruzan con las 39 entradas del censo público, medición propia del 23-12-2026, y con las tres publicadas hasta el 28-12-2026. ATENCIÓN: hay datos clínicos de pacientes expuestos en infraestructura del operador. Este informe no reproduce su ruta, ni el sitio de filtración, ni el nombre de instituciones que no han confirmado el incidente. Quien investigue NO debe acceder a ese material."
---

# INFORME DE CIBERINTELIGENCIA — CTI-2026-077
## WhiteArmor borra las historias clínicas que roba, y su propio cifrador impide recuperar los archivos aunque se pague
### En dos meses pasó de una marca desconocida a golpear cinco instituciones de salud en Colombia y dos organizaciones que lo han confirmado en Brasil

---

## 0. Cabecera de control

<!-- cti:meta -->

| Campo | Valor |
|---|---|
| Identificador | `CTI-2026-077` |
| Versión | **1.1 — 2026-12-28** (emisión inicial, 2026-12-23) |
| Clasificación | `TLP:CLEAR` · `PAP:WHITE` |
| Tipo | Perfil de operación de extorsión |
| Actor | **WhiteArmor**, marca de extorsión visible desde finales de octubre de 2026, con panel de afiliados y compra de accesos |
| Lo que la distingue | **Amenaza con publicar, pero además destruye.** Borra bases de datos sin cifrarlas y dispone de un cifrador que inutiliza los archivos de forma irreversible en dos de sus tres modos |
| Foco regional | **Colombia 4 entradas, todas de sanidad; Brasil 4, dos de sanidad.** Chile: ninguna |
| Horizonte | **Activa.** Última entrada en el censo, 27-12-2026 |
| Caducidad | **2027-02-21 (60 días).** Es una marca de dos meses y cambia cada semana |
| Origen de los datos | ZenoX (16-12-2026) y CloudSEK (17-12-2026), leídos en original; medición propia del censo público; notas de tres organizaciones afectadas, por vía de prensa |
| Relación con otros informes | `CTI-2026-071`: otro actor que golpeó una institución pública de la región sin publicarla. `CTI-2026-046`: otra marca que carga controladores vulnerables para cegar la defensa |
| Autor | Célula CTI |

---

## 1. Juicios clave

<!-- cti:kj -->

**KJ-1.** **WhiteArmor robó unos 896 GB a cinco instituciones de salud colombianas y borró las bases de datos de tres, sin usar ningún programa malicioso.** Las cinco compartían el mismo sistema de historia clínica, UROSOFT. Entró por fallos de esa aplicación, ejecutó órdenes con una función legítima de la base de datos y salió con credenciales de médicos. Valoramos **casi con certeza** *(≥99 %)* el robo y **muy probable** *(80–95 %)* el borrado en las tres. **Confianza: alta** para el robo, porque las cifras del servidor coinciden exactamente con las que la marca publicó. *Base:* §O-2, ZenoX, y censo propio. *Consecuencia:* un antivirus no habría visto nada; el registro de la base de datos, sí.

**KJ-2.** **El objetivo no era una clínica, sino la plataforma que todas usaban.** Resuelto el acceso a la primera, las demás cayeron en nueve días. El material expuesto incluye el código de la aplicación, sus configuraciones y sus credenciales. Valoramos **probable** *(55–80 %)* que otra institución con el mismo sistema sea atacada en los próximos seis meses, por este grupo o por cualquiera que haya descargado esos datos. **Confianza: moderada.** *Base:* §E-2. *Consecuencia:* la pregunta para una institución chilena no es si usa UROSOFT, sino **cuántas otras comparten su sistema y qué pasa si cae el de una**.

**KJ-3.** **Pagar no devuelve los archivos cuando el cifrador trabaja en modo parcial o de cabecera.** En esos modos cifra pequeños fragmentos y destruye el resto; el descifrador del propio grupo sólo recupera los fragmentos. Todas las versiones sobrescriben además el original y borran las copias locales. Valoramos **muy probable** *(80–95 %)* que una víctima cifrada en esos modos pierda los datos aunque pague. **Confianza: alta** para el diseño, comprobado sobre muestras; **baja** para su uso real, porque no hay ninguna víctima conocida que haya sido cifrada. *Base:* §X-1, CloudSEK. *Consecuencia:* **la recuperación depende sólo de copias que el atacante no alcance**, y la negociación no debe contarse como plan de recuperación.

**KJ-4.** **La marca funciona con afiliados y compra accesos a empleados y revendedores.** El 03-11-2026 publicó en su propio sitio un anuncio que ofrece dinero o porcentaje por accesos a VPN, nube e identidad, y que recluta personal interno en banca, seguros, telecomunicaciones, comercio y logística. CloudSEK accedió después al panel de afiliados. Valoramos **casi con certeza** *(≥99 %)* que exista ese modelo. **Confianza: alta**, por dos fuentes independientes, una de ellas el propio actor. *Base:* §O-3. *Consecuencia:* **no hay un único modo de entrada**: cada afiliado trae el suyo, y las TTP de Colombia no describen a toda la marca.

**KJ-5.** **El operador de Colombia negoció con el contacto central de la marca, lo que apunta a su núcleo y no a un afiliado suelto.** El identificador que dejó en las clínicas es el mismo que la marca publica en 24 de sus 39 entradas, incluidas las de Maersk y el hospital brasileño; sólo una entrada lleva otro. Además llamó «cliente cero» a su primera víctima, un término del panel. Valoramos **probable** *(55–80 %)* que fuera el núcleo o alguien muy cercano. **Confianza: baja**, porque la marca pudo imponer su contacto a un afiliado. *Base:* §O-4. **Que ZenoX y CloudSEK den los mismos dos servidores no cuenta como prueba**: CloudSEK los lista precisamente porque alojan los datos de Colombia.

**KJ-6.** **La sanidad brasileña ya está entre sus víctimas, y eso eleva el riesgo regional.** ZenoX señalaba esa aparición como la señal que agravaría su pronóstico, y consideraba que aún no se había producido. El censo la registra el 02-12-2026, y el hospital afectado confirmó el 09-12-2026 el acceso y la extracción de datos, sin nombrar al grupo. Valoramos **muy probable** *(80–95 %)* que la marca siga buscando sanidad en Latinoamérica durante el primer trimestre de 2027. **Confianza: moderada.** *Base:* §O-5. *Consecuencia:* las clínicas y hospitales chilenos deben tratarlo como amenaza vigente aunque no haya ningún caso nacional.

**KJ-7.** **Chile no aparece en ninguna de sus 39 entradas, y eso informa poco.** Doce no declaran país y veintiocho no llevan dominio, de modo que una víctima chilena podría pasar inadvertida; se revisó el texto de las 39 y ninguna menciona Chile. Valoramos **posible** *(40–60 %)* que aparezca una reclamación chilena en los próximos seis meses. **Confianza: baja.** *Base:* §O-5, medición propia. *Consecuencia:* la prioridad se justifica por sector y por método, no por victimología nacional.

**KJ-8.** **El número de víctimas que circula está inflado por el propio actor.** Las 39 entradas incluyen el anuncio de su dominio, el de compra de accesos, contraseñas de archivos y hasta cuatro publicaciones sobre el mismo ataque colombiano. Descontadas, quedan **unas 27 organizaciones distintas**. Valoramos **muy probable** *(80–95 %)* que la cifra real de organizaciones reclamadas esté entre 25 y 29. **Confianza: alta** para el recuento; una reclamación no es una brecha. *Base:* §O-1, medición propia. *Consecuencia:* no citar 39, ni 41, como número de víctimas. Cifras del 23-12-2026; §O-6 recoge las tres organizaciones añadidas después.

**KJ-9.** **La marca sigue activa y vuelve a pedir millones por datos robados de la nube, sin mencionar cifrado.** El 27-12-2026 el censo registró su reclamación contra un fabricante químico mundial: 150 GB de documentos de recursos humanos, cinco millones de dólares y plazo hasta el 09-01-2027. Usa el mismo contacto que en Colombia. Valoramos **probable** *(55–80 %)* que hubiera acceso a algún almacén de datos de la empresa, por el historial de §O-5. **Confianza: baja**: sólo consta la palabra del actor y la empresa no se ha pronunciado. *Base:* §O-6, censo propio. *Consecuencia:* **revisar qué almacenes de archivos en la nube son accesibles con una sola clave**, sobre todo los de recursos humanos.

> **Qué cambiaría estos juicios.** Cuatro hechos: **(1)** una víctima cifrada con el programa de la marca, que movería `KJ-3` de diseño a daño; **(2)** una segunda operación con las mismas claves de acceso y otro afiliado, que decidiría `KJ-5`; **(3)** una reclamación chilena; **(4)** la incautación de sus servidores, que además cortaría la exposición de los datos clínicos.

---

## 2. Resumen ejecutivo

<!-- cti:detalle -->

WhiteArmor apareció a finales de octubre de 2026. Dos meses después ha reclamado ataques contra una naviera mundial, un fabricante de electrónica, un hospital brasileño de referencia y cinco instituciones de salud colombianas. **Varias de esas víctimas lo han confirmado.** No es una marca inventada.

El caso colombiano muestra cómo trabaja. Las cinco instituciones usaban el mismo sistema de historia clínica. El operador encontró en él fallos básicos, consiguió ejecutar órdenes en el servidor de la base de datos y descifró contraseñas de médicos que se repetían en cientos de cuentas. Durante días descargó historias clínicas haciéndose pasar por ellos. **El 19 de noviembre borró las bases de datos de tres de ellas, con las copias de seguridad que tenía a su alcance**, y dejó un plazo de 24 horas. Según el grupo, nadie respondió; cuatro días después lo había publicado todo.

Los archivos describen a **742.729 pacientes**. Puede haber duplicados, pero la pérdida de confidencialidad es irreversible: el operador dejó sus servidores abiertos durante casi un mes y más de cinco mil direcciones los consultaron.

La segunda mitad de la historia la aportó CloudSEK un día después, tras entrar en el panel que usan los afiliados. **La marca tiene también un cifrador propio**, para Windows y Linux, con una característica que debería figurar en cualquier plan de crisis: en dos de sus tres modos destruye la mayor parte de cada archivo. El descifrador que entregaría a quien pague no puede devolver lo que ya no existe.

No se conoce ninguna víctima cifrada con ese programa. El propio grupo dice, al reclamar el hospital brasileño, que prefiere robar datos y extorsionar. **Pero en Colombia destruyó sin necesidad de cifrar**, y la herramienta está terminada.

Para Chile no hay ninguna víctima publicada. El riesgo viene por otra vía: la sanidad de dos países vecinos en seis semanas, y un método que no depende de nada específico de Colombia. Bases de datos con permisos excesivos, contraseñas compartidas entre médicos y copias en el mismo servidor existen en cualquier país.

<!-- cti:cards -->

| Decisión que se pide | Por qué | Plazo |
|---|---|---|
| **Comprobar que existe una copia que nadie pueda borrar desde la red** | Es la única vía de recuperación frente a este actor (`KJ-1`, `KJ-3`) | `15 días` |
| **Quitar a las aplicaciones el permiso de administrador de su base de datos** | Corta el paso de un fallo web al control del servidor (`KJ-1`) | `30 días` |
| **Preguntar al proveedor de historia clínica qué comparte con otros clientes** | El ataque escala por plataforma (`KJ-2`) | `30 días` |

---

## 3. Alcance, fuentes y veredicto

### 3.1 Qué pregunta responde

1. ¿Qué hace WhiteArmor cuando entra, y se puede recuperar lo perdido? §O-2 y §X-1.
2. ¿Quién ejecutó la operación colombiana? §O-4.
3. ¿Qué debe hacer una institución de salud chilena? §E-3.

### 3.2 Qué no responde

- **No identifica a ninguna persona** (`G-1`).
- **No acredita que el cifrador se haya usado** contra una víctima (`G-2`).
- **No nombra a las instituciones colombianas.** ZenoX las nombra; ninguna ha confirmado el incidente y el dato no cambia ninguna medida. **Sí se nombra a Maersk y ClickBus**, que lo han reconocido públicamente. El hospital brasileño confirmó el acceso pero no el autor, y se describe sin nombre. Se nombra el producto UROSOFT porque sus demás clientes necesitan saberlo.

### 3.3 Dos fuentes que vieron mitades distintas

| | ZenoX, 16-12-2026 | CloudSEK, 17-12-2026 |
|---|---|---|
| Qué observó | El servidor desde el que se atacó a las clínicas | El panel de afiliados y las muestras que genera |
| Qué concluyó sobre el cifrado | «Ninguna muestra de cifrador documentada públicamente» | **Hay cifrador, uno por víctima** |
| Qué concluyó sobre el autor | Alguien con acceso a la marca; no decide entre núcleo y afiliado | No se pronuncia sobre Colombia |
| Límite principal | Ve sólo el lado del atacante; otros entraron en el servidor el 15 y 16 de diciembre | No observó ninguna víctima cifrada |

**No se contradicen: se completan.** La frase de ZenoX era correcta el día en que se escribió y dejó de serlo al siguiente. Quien lea sólo el primero concluirá que basta con vigilar la fuga de datos; quien lea sólo el segundo, que es un programa de cifrado más. **La marca hace las dos cosas y decide según el caso.**

CloudSEK tiene un conflicto que conviene declarar: el 22-12-2026 WhiteArmor publicó que había robado 18 GB a la propia CloudSEK, y la acusó de haber intentado negociar la no publicación. Es la palabra de un extorsionador contra la de quien lo investigó. **No afecta al análisis de las muestras**, que cualquiera puede repetir con los hashes y las reglas publicadas.

### 3.4 Una corrección a la cronología publicada

ZenoX sitúa la reclamación de una de las cinco instituciones «más tarde», después del grupo de cuatro clínicas. **El censo registra lo contrario: fue la primera, el 08-11-2026, once días antes.** El propio actor lo confirma en la entrada del 19-11-2026, donde escribe que «la última vez» nadie contestó, y al llamarla después «cliente cero». La copia de sus datos es del 6 y 7 de noviembre, lo que encaja.

**No es un detalle.** Cambia el relato: hubo once días entre la primera reclamación pública y el borrado en las demás. Quien usara la misma plataforma tuvo ese margen para reaccionar.

### 3.5 Veredicto

<!-- cti:table highlight="ALTA" -->

| Dimensión | Veredicto | Base |
|---|---|---|
| **Relevancia para Chile — victimología** | **NINGUNA medida** | `KJ-7` |
| **Relevancia para Chile — sector y método** | **ALTA** para sanidad y para quien comparta plataforma con otros | `KJ-2`, `KJ-6` |
| **Relevancia para Latinoamérica** | **ALTA** | Ocho entradas de 39, el 21 % |
| **Robo de datos** | **CONFIRMADO** por víctimas en al menos tres casos | §O-5 |
| **Destrucción de datos** | **SOSTENIDA** por análisis primario en tres instituciones | `KJ-1` |
| **Uso del cifrador** | **NO DEMOSTRADO** | `KJ-3`, `G-2` |
| **Recuperación pagando** | **NO FIABLE** | `KJ-3` |
| **Actividad** | **EN CURSO** | Última entrada en el censo, 27-12-2026 (`KJ-9`) |

---

# NIVEL ESTRATÉGICO

## E-1. Una marca que castiga el silencio

Casi todas las marcas de extorsión amenazan con publicar. WhiteArmor añade dos cosas. **Destruye antes de negociar**, para que la presión no dependa de que la víctima tema la publicidad. Y publica gratis con rapidez: en Colombia pasaron cuatro días entre el ultimátum y la publicación total.

Su conducta es errática. Exige desde 140.000 hasta 20 millones de dólares, insulta a sus víctimas, publica datos sin negociar y responde a quienes lo investigan. **Eso tiene una consecuencia práctica: no se puede negociar suponiendo que cumplirá.** Quien necesite ganar tiempo debe hacerlo restaurando, no conversando.

## E-2. El riesgo de plataforma

<!-- cti:table highlight="todas" -->

| Lo que tenían en común | Qué permitió |
|---|---|
| El mismo sistema de historia clínica | Un solo estudio de fallos sirvió para **todas** |
| La aplicación entraba en la base de datos como administrador | Un fallo web se convirtió en control del servidor |
| Contraseñas por defecto repetidas | Cinco contraseñas abrían cerca de 990 cuentas en una institución; una sola abría 532 en otra |
| Copias de seguridad en el mismo servidor o al alcance de la red | Se robaron en un caso y se borraron en otros |

**En Chile la pregunta es de concentración.** Muchas instituciones de salud medianas contratan el mismo sistema a proveedores locales. Un fallo en ese producto no produce un incidente: produce tantos como clientes. Ninguna institución puede verlo sola, y por eso la medida 5 de §E-3 es sectorial.

## E-3. Decisiones

| # | Decisión | A quién | Coste | Contra qué |
|---|---|---|---|---|
| **1** | **Una copia fuera de línea o inmutable, probada con una restauración real** | Operaciones | Medio | El borrado y el cifrador |
| **2** | **Retirar el permiso de administrador a la cuenta con que la aplicación entra en la base de datos** | Desarrollo · Bases de datos | Bajo | El paso de fallo web a control del servidor |
| **3** | **Impedir que los servidores de base de datos y de copias salgan a internet** | Redes | Bajo | La extracción de cientos de gigabytes |
| **4** | **Eliminar cuentas clínicas compartidas y contraseñas por defecto; segundo factor para el acceso externo** | Identidad · Dirección médica | Medio, por el cambio de hábitos | La descarga masiva con cuentas de médicos |
| **5** | **Exigir al proveedor de historia clínica**: contraseñas con función lenta y sal, secretos únicos por cliente y aviso inmediato a todos si cae uno | Compras, idealmente varias instituciones juntas | Bajo | El riesgo de plataforma |
| **6** | **Bloquear el controlador `pxscan.sys`** con la lista de controladores vulnerables | Ingeniería de puesto | Bajo | La ceguera de la defensa en Windows |
| **7** | **Escribir en el plan de crisis que pagar a este actor no garantiza recuperar** | Dirección · Legal | Cero | Una decisión tomada a ciegas |

**Las decisiones 1 y 2 habrían bastado en Colombia** para que el robo no se convirtiera en destrucción. No habrían evitado la fuga de datos; para eso están la 3 y la 4.

---

# NIVEL OPERACIONAL

## O-1. El catálogo, depurado

<!-- cti:stats -->

| Cifra | Qué mide | Contexto |
|---|---|---|
| `39` | Entradas en el censo público, del 23-10 al 22-12-2026 | Por fecha de observación. ZenoX recogió de 25 a 41 según el rastreador |
| `4` | Entradas que no son ninguna víctima | Anuncio del dominio, compra de accesos y dos de «verificación» |
| `8` | Entradas que repiten una víctima ya publicada | Segundas entregas, ampliaciones y contraseñas de archivos |
| `27` | **Organizaciones distintas reclamadas, aproximadamente** | Contando como una el grupo de cuatro clínicas |
| `8` | Entradas latinoamericanas | Colombia 4 y Brasil 4. **Una de las brasileñas figura en el censo como argentina**: es un partido político de Brasil |
| `0` | Entradas chilenas | Revisado por país, dominio y texto |

## O-2. Colombia, día por día

<!-- cti:timeline -->

| Fecha | Hecho | Fuente |
|---|---|---|
| 2026-11-06 | Copia de la primera institución desde su servidor de respaldo, en 17 minutos. **No se sabe cómo entró en él** | ZenoX |
| 2026-11-08 | **Primera reclamación pública**: dos millones de dólares | Censo, medición propia |
| 2026-11-10 | Exploración de dominios de clínicas con la misma plataforma | ZenoX |
| 2026-11-13 | Volcado completo de la segunda institución | ZenoX |
| 2026-11-15 | Caen otras dos. En una obtiene control total y **desactiva la copia diaria, cuatro días antes de borrar** | ZenoX |
| 2026-11-17 | Intento fallido contra un almacenamiento en red con una vulnerabilidad publicada cinco días antes | ZenoX |
| 2026-11-19 | **Borrado en tres instituciones** entre las 11:54 y las 12:30 UTC. En una cuarta se preparó y no consta que se ejecutara | ZenoX |
| 2026-11-19 | Reclamación contra el grupo de cuatro clínicas: cuatro millones de dólares y 24 horas | Censo |
| 2026-11-20 | Primera entrega de datos | Censo |
| 2026-11-23 | **Publicación total de las cinco**, observada a las 04:21 UTC | Censo |
| 2026-12-16 | Los servidores del operador seguían abiertos | ZenoX |
| 2026-12-17 y 18 | **El mismo servidor reparte programas contra bases PostgreSQL ajenas**, con la técnica usada en Colombia | ThreatFox, dato de Blackfish Security |

**La actividad no terminó con la publicación.** Un mes después del borrado, un sensor de terceros registró que ese servidor ofrecía scripts de reconocimiento mediante `COPY … TO PROGRAM`. Puede ser el mismo operador buscando nuevas víctimas, u otro: ZenoX vio que extraños habían entrado en la máquina el 15 y el 16. **Para quien defiende da igual**: cualquier PostgreSQL expuesto a internet es objetivo hoy.

**La copia desactivada el día 15 fue el aviso.** Una alerta sobre la tarea de respaldo habría dado cuatro días.

**Sobre los datos de pacientes.** La exposición abierta duró al menos desde el 21-11-2026 y registró más de cinco mil direcciones distintas. Las instituciones afectadas deben considerar la fuga completa desde esa fecha, y avisar a los pacientes sin esperar a ninguna negociación.

## O-3. Cómo se organiza la marca

| Pieza | Qué se sabe | Fuente |
|---|---|---|
| **Compra de accesos** | Anuncio propio del 03-11-2026: busca VPN, Okta, Azure, raíz de nube, herramientas de clientes y servidores de integración. **Excluye empresas de menos de 500 millones de dólares y de la Comunidad de Estados Independientes** | Censo |
| **Personal interno** | Recluta empleados de banca, seguros, telecomunicaciones, comercio, hoteles, transporte y educación | Censo |
| **Panel de afiliados** | Generador de cifradores, sala de negociación, publicación con temporizador y direcciones de cobro | CloudSEK |
| **Reparto** | Casi todo para el afiliado; una fuente habla de un 5 % para la marca | CloudSEK · fuente única citada por ZenoX |
| **Dos niveles de usuario** | Administrador y afiliado. El generador se restringió a los administradores durante el periodo observado | CloudSEK |

**Las clínicas colombianas incumplen la regla de los 500 millones.** O la regla es publicidad, o quien atacó no estaba sujeto a ella. Es un indicio menor a favor del núcleo en §O-4.

## O-4. ¿Núcleo o afiliado?

<!-- cti:table highlight="coinciden" -->

| Evidencia | Apunta a | Peso |
|---|---|---|
| Los dos servidores de la operación **coinciden** en ZenoX y CloudSEK | Nada por sí solo | **Nulo.** CloudSEK los incluye porque publican los datos colombianos, y ya se atribuían a la marca en público desde el 24-11-2026. El servidor propio de la marca es otro, y no consta en Colombia |
| De las 25 entradas que publican un identificador de Session, **24 llevan el mismo**, clínicas incluidas. Sólo una lleva otro, la de una empresa de inteligencia artificial del 01-11-2026 | Núcleo | **Medio-alto.** Muestra que un tercero puede publicar con contacto propio, y que en Colombia no fue así |
| La página de datos llama «cliente cero» a la primera institución, término que usa el panel | Núcleo, o afiliado que conoce el panel | Medio |
| Escribe en español, trabaja con hora de Bogotá y calcula en pesos colombianos | Un hispanohablante, probablemente en Colombia; **no dice qué papel tiene** | Medio |
| El resto de víctimas son multinacionales y las técnicas declaradas son otras | Afiliado | Medio |

<!-- cti:cards -->

| Hipótesis | Argumento | Etiqueta |
|---|---|---|
| **H1 — Núcleo de la marca, o alguien muy cercano** | Comparte el canal de contacto con el resto de la marca | `Probable · 55–80 %` |
| **H2 — Afiliado con autonomía** | El modelo existe, el perfil regional es distinto y los servidores no se han visto en otros casos | `Poco probable · 20–45 %` |
| **H3 — Imitador** | Las cifras y el sitio coinciden exactamente | `Casi imposible · ≤ 1 %` |

## O-5. Qué está confirmado por las víctimas

<!-- cti:table highlight="Confirmado" -->

| Organización | Qué reconoce | Qué no reconoce |
|---|---|---|
| **Maersk** | **Confirmado**: acceso a un sistema heredado de una adquisición | Que se hayan expuesto datos sensibles |
| **ClickBus**, Brasil | **Confirmado** el 22-12-2026: acceso a parte de su base de datos, con nombres y correos | El volumen que alega el grupo, de 20,3 millones de consumidores |
| **Un hospital privado de São Paulo** | **Confirmado** el 09-12-2026: acceso y extracción de parte de su base. Es su segundo incidente en dos meses | El volumen; **niega evidencia de acceso a la historia clínica**, mientras el grupo alega 225.035 historias. No nombra al grupo |
| **Foxconn** | Compromiso de servidores, según CloudSEK | No verificado aquí en la fuente original |
| **Cinco instituciones colombianas** | **Nada público** al 23-12-2026 | — |

**El patrón es consistente: el acceso resulta cierto y el volumen resulta discutido.** Ante una reclamación de esta marca, lo prudente es dar por probable el acceso e investigar, sin aceptar sus cifras.

## O-6. Lo publicado entre el 23 y el 28 de diciembre

**Ninguna de estas organizaciones ha confirmado nada en lo que se ha podido leer**, y por eso se describen sin nombre.

| Fecha en el censo | Organización | Qué reclama el actor |
|---|---|---|
| 24-12-2026 | Comercio en línea, Noruega | Acceso al panel de alojamiento y a la base de datos. Firma una **colaboración con «SystemInvaders»**, nombre sin otra referencia pública conocida |
| 25-12-2026 | Ferrocarril de mercancías, Estados Unidos | Unas 180.000 filas de empleados, visitas, proveedores, flota y nóminas |
| 27-12-2026 | **Fabricante químico mundial**, con sede operativa en Estados Unidos | 259.591 archivos, 150 GB, de un almacén en la nube de recursos humanos. **5 millones de dólares, plazo 09-01-2027** |
| 28-12-2026 | **Clínica de fertilidad, Noruega**. Sólo la recoge DeXpose; aún no está en el censo | 38.000 filas de datos sensibles; 500.000 dólares |

- **Ninguna entrada es latinoamericana.** El censo suma 42 y la cuenta regional no cambia: ocho.
- **Vuelve a sanidad**, esta vez en Europa. Refuerza `KJ-6` en cuanto al sector, no en cuanto a la región.
- **Ningún texto leído menciona cifrado.** Bitdefender decía el 08-12-2026 que no había informes de uso de cifradores por esta marca. `G-2` sigue abierta.
- **La «fecha de ataque» del 25-12-2026** que dan los rastreadores para el fabricante químico es una estimación suya. No debe usarse para acotar una búsqueda.

---

# NIVEL TÁCTICO

## T-1. Dos formas de hacer daño

<!-- cti:stages title="Operación colombiana, sin programa malicioso" dwell="next" -->

| Etapa | Qué hizo | Dónde se ve |
|---|---|---|
| **1 · Entrada** | Inyección SQL y descarga de ficheros sin autenticación | Errores de base de datos en respuestas web |
| **2 · Control** | Órdenes de sistema con `COPY … TO PROGRAM` desde la base de datos | **Registro de PostgreSQL**; un intérprete de órdenes hijo de `postgres` |
| **3 · Credenciales** | Contraseñas en MD5 sin sal, descifradas en horas | No se ve: ocurre en su servidor |
| **4 · Recogida** | Historias clínicas en PDF con cuentas de médicos, a intervalos de 0,5 a 2 segundos | Un usuario que abre miles de ingresos distintos de madrugada |
| **5 · Salida** | Cientos de gigabytes por HTTP y SSH | Tráfico saliente desde servidores que no deberían tenerlo |
| **6 · Destrucción** | Desactiva la copia, borra bases, usuarios y respaldos, y sustituye la portada | Cambio en la tarea programada, **cuatro días antes** |

Cuando el afiliado usa el cifrador, el final es distinto: ciega la defensa, borra copias, cifra o destruye y llena el disco para impedir la recuperación. §X-1 lo detalla.

## T-2. Mapa MITRE ATT&CK

La columna de procedimiento distingue la fuente: **[Z]** observado en Colombia por ZenoX; **[C]** presente en las muestras analizadas por CloudSEK, sin víctima conocida.

<!-- cti:matrix -->

| Táctica | ID | Técnica | Procedimiento observado |
|---|---|---|---|
| Reconocimiento | T1595 | Active Scanning | Dominios de clínicas con la misma plataforma [Z] |
| Desarrollo de recursos | T1650 | Acquire Access | Anuncio de compra de accesos e internos; medición propia |
| Desarrollo de recursos | T1587.001 | Develop Capabilities: Malware | Cifrador propio en Rust para Windows y Linux [C] |
| Acceso inicial | T1190 | Exploit Public-Facing Application | Inyección SQL y descarga sin autenticación en la historia clínica [Z] |
| Acceso inicial | T1078 | Valid Accounts | Cuentas de médicos con contraseñas descifradas o compartidas [Z] |
| Ejecución | T1059.004 | Command and Scripting Interpreter: Unix Shell | Órdenes como `postgres` mediante `COPY … TO PROGRAM` [Z] |
| Persistencia | T1098.004 | Account Manipulation: SSH Authorized Keys | Claves propias en servidores de base de datos y de copias [Z] |
| Persistencia | T1136 | Create Account | Usuarios de base de datos `whitearmor` y `zqdump` [Z] |
| Persistencia | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | Valor `WindowsUpdate` en las claves `Run` [C] |
| Persistencia | T1053.005 | Scheduled Task/Job: Scheduled Task | Tarea `WindowsUpdateTask` al iniciar sesión [C] |
| Escalada de privilegios | T1068 | Exploitation for Privilege Escalation | Controlador vulnerable `pxscan.sys`, `CVE-2025-60349` [C] |
| Acceso a credenciales | T1110.002 | Brute Force: Password Cracking | Contraseñas en MD5 sin sal [Z] |
| Acceso a credenciales | T1552.001 | Unsecured Credentials: Credentials In Files | Fichero de configuración con la clave de la base de datos [Z] |
| Descubrimiento | T1046 | Network Service Discovery | Red interna desde el servidor de base de datos [Z] |
| Movimiento lateral | T1021.004 | Remote Services: SSH | Del servidor de base de datos al web [Z] |
| Recolección | T1119 | Automated Collection | Descarga automática de historias clínicas [Z] |
| Exfiltración | T1048 | Exfiltration Over Alternative Protocol | HTTP a puertos altos y sincronización por SSH [Z] |
| Degradación de defensas | T1685 | Disable or Modify Tools | Termina procesos de Bitdefender y congela sensores en Linux [C] |
| Degradación de defensas | T1685.005 | Disable or Modify Tools: Clear Windows Event Logs | Borra los registros principales, de PowerShell y de Sysmon [C] |
| Impacto | T1490 | Inhibit System Recovery | Copia diaria desactivada y respaldos borrados [Z]; instantáneas y arranque de recuperación [C] |
| Impacto | T1485 | Data Destruction | Bases, usuarios y motor de base de datos eliminados [Z]; destrucción de la mayor parte de cada archivo [C] |
| Impacto | T1486 | Data Encrypted for Impact | Extensión `.wa` [C] |
| Impacto | T1491.002 | Defacement: External Defacement | Portada sustituida por el mensaje de extorsión [Z] |
| Impacto | T1657 | Financial Theft | Extorsión por publicación, en Bitcoin o Monero |

---

# NIVEL TÉCNICO

## X-1. Por qué pagar puede no servir

<!-- cti:table highlight="Nada más" -->

| Modo del cifrador | Qué cifra | Qué devuelve el descifrador del grupo |
|---|---|---|
| Completo | Todo el archivo | El archivo, si el grupo entrega la clave |
| **Parcial** | Los primeros 8 KiB y un bloque de 4 KiB por cada megabyte | Esos fragmentos. **Nada más** |
| **Sólo cabecera** | Los primeros 4 KiB | Esos 4 KiB. **Nada más** |

El programa escribe el resultado en un archivo nuevo, sobrescribe el original con datos aleatorios y lo borra. En los dos modos rápidos **sólo guarda los fragmentos**, de modo que el resto desaparece. En una base de datos de 100 GB, el modo parcial conservaría unos 400 MB.

**No se sabe si es un error o una decisión.** Para la víctima da igual. **Sí importa comprobarlo antes de pagar**: un archivo `.wa` de tamaño muy inferior al original indica que los datos ya no están ahí. Es una comparación de tamaños que se hace en minutos.

Otros rasgos relevantes para la respuesta:

- **No se activa sin un valor secreto** en la línea de órdenes. Un entorno de análisis automático que lo ejecute sin él no verá nada y lo dará por inofensivo.
- **Cada víctima recibe un programa distinto**, por lo que los hashes del cifrador no sirven entre casos.
- **En Linux altera el arranque**: escribe `init=/bin/false` en la configuración de GRUB. El servidor parece sano hasta la siguiente actualización del núcleo. **Revisarlo antes de reiniciar.**
- **Llena el disco** con un fichero de relleno para impedir la recuperación forense.

## X-2. Estado de la infraestructura el 23-12-2026

Medición propia por DNS y encaminamiento. **No se accedió a ningún servidor ni sitio del actor.**

| Objeto | Estado |
|---|---|
| Dominio `whitearmor[.]cc` | Registrado, con servidores de nombres activos y **sin dirección asignada** |
| Dos servidores de la operación colombiana | Prefijos anunciados por el AS 27176, el mismo que declaran ZenoX y CloudSEK |
| Servidor que entrega el controlador y recibe claves | Prefijo anunciado por el AS 198189 |

## X-3. Lógica de detección

<!-- cti:detections -->

**D-1 · CRÍTICO — La base de datos ejecuta órdenes del sistema**

```
parent_process.name == "postgres"
AND process.name IN ("sh","bash","dash","curl","wget","base64","python3","setsid")
```

→ Contención: aislar el servidor. En una aplicación clínica no hay motivo legítimo. Complementar con `COPY … TO PROGRAM`, `pg_read_file` y `CREATE ROLE … SUPERUSER` en el registro de PostgreSQL.

**D-2 · CRÍTICO — Alguien toca la copia de seguridad**

```
file.path IN ("/etc/crontab","/var/spool/cron/*","/etc/cron.d/*")
AND file.change == true AND la línea modificada contiene (pg_dump, backup, respaldo)
```

→ Llamada inmediata al responsable. **En Colombia habría avisado cuatro días antes.**

**D-3 · ALTO — Controlador vulnerable**

```
driver.load.name == "pxscan.sys" OR service.name == "pxscan"
OR registry.path CONTAINS "\\Services\\pxscan\\Files"
```

→ Contención automática. Prevx es un producto retirado; no debería existir en ningún equipo.

**D-4 · ALTO — Médico que no duerme**

```
portal_clinico WHERE accion == "ver_ingreso"
GROUP BY usuario, 1 h HAVING count_distinct(ingreso) > 200
```

→ Bloquear la sesión y llamar al titular. Ajustar el umbral al percentil 99 propio.

**D-5 · ALTO — Sensor de seguridad detenido en Linux**

```
process.name IN (<agentes propios>) AND process.state == "stopped"
OR file.path == "/etc/default/grub" AND file.content CONTAINS "init=/bin/false"
```

→ El programa reanuda los sensores al terminar: **la ventana de observación es corta**. Vigilar desde fuera la falta de latido.

> ⬛ **Son plantillas sin probar contra muestras.** CloudSEK publica además seis reglas YARA en su análisis; conviene tomarlas de la fuente.

---

## 14. Brechas de inteligencia y requisitos de colección

| Id | Brecha | Efecto | Cómo se cierra | Prioridad |
|---|---|---|---|---|
| **G-1** | Identidad del operador | `KJ-5` | Investigación penal | Media |
| **G-2** | Ninguna víctima cifrada conocida | `KJ-3` describe diseño, no daño | Caso de respuesta a incidentes | **Alta** |
| **G-3** | Cómo entró en el servidor de copias de la primera institución | Falta un vector de entrada entero | Análisis de la institución | Alta |
| **G-4** | Si el fallo de UROSOFT está corregido | `KJ-2` | Comunicado del fabricante | **Alta** |
| **G-5** | Doce entradas sin país | `KJ-7`, `KJ-8` | Segunda fuente de rastreo | Media |
| **G-6** | Qué sistemas de historia clínica comparten las instituciones chilenas | §E-2 no se puede cuantificar | Consulta sectorial | **Alta** |

**Disparadores de reevaluación.** `I-1`: primera víctima cifrada. `I-2`: reclamación chilena. `I-3`: reaparición de las claves del Anexo A en otra infraestructura. `I-4`: noventa días sin víctimas sanitarias latinoamericanas. `I-5`: incautación de los servidores. `I-6`: confirmación de cualquiera de las instituciones colombianas.

---

# ANEXOS

## Anexo A — Indicadores

<!-- cti:ioc -->

| Tipo | Valor | Contexto | Confianza | Caducidad | Acción permitida |
|---|---|---|---|---|---|
| ipv4 | `172.93.215[.]118` | Servidor de ataque y custodia. ThreatFox lo lista además como «Unknown Loader» por actividad del 17 y 18-12-2026. **Contiene datos clínicos: no acceder** | Alta | 60 días | Bloqueo y retrohunt desde 2026-11-01 |
| ipv4 | `198.44.118[.]17` | Servidor intermedio y de publicación. **Contiene datos clínicos: no acceder** | Alta | 60 días | Bloqueo y retrohunt desde 2026-11-01 |
| ipv4 | `94.183.156[.]10` | Entrega del controlador y recepción de claves de cifrado | Alta | 60 días | Bloqueo y retrohunt desde 2026-10-15 |
| ipv4 | `91.210.146[.]185` | Servidor asociado a la marca, sin función publicada | Media | 60 días | Bloqueo y retrohunt desde 2026-10-15 |
| domain | `whitearmor[.]cc` | Copia del sitio en la web abierta. Sin dirección el 23-12-2026 | Alta | 90 días | Bloqueo |
| email | `whitearmorxd@onionmail[.]org` | Contacto de extorsión | Alta | 180 días | Alerta en correo entrante |
| email | `whitearmorrxd@proton[.]me` | Contacto publicado en la reclamación del 02-12-2026. **Lleva doble erre**, tal como aparece en el censo | Media | 180 días | Alerta en correo entrante |
| pattern | `0547b7f96d469ecb332e89d0108e71c92df5bacff6c4ed5b9801ab5fffe872ee67` | Identificador de Session, presente en 24 de las 39 entradas y en los mensajes dejados en Colombia | Alta | 180 días | Búsqueda en notas y correos |
| artefacto | `154.47.16[.]35` · `154.47.16[.]37` · `154.47.16[.]43` · `154.47.16[.]53` · `154.47.16[.]56` · `146.70.187[.]41` | Salidas de VPN comercial compartidas con usuarios ajenos | Alta | 30 días | Correlación con otros indicios. NUNCA bloqueo |
| artefacto | `138.117.109[.]101` | Dirección de un operador colombiano de internet, autorizada en una clave del atacante. **Puede ser de un tercero** | Media | 30 días | Correlación. NUNCA bloqueo |
| sha256 | `b854c4c2c860b8cf00808ba07b9ebbfff66d483b8a2aa15a94211e57b84ee1f2` | Controlador vulnerable `pxscan.sys` 3.0.5.220 | Alta | — | Bloqueo por política de controladores |
| artefacto | Authentihash SHA-256 `6fac3bc346399255c63792f19a2c9b4983b5d4fa3f4da64764870f0f2489d920` | El mismo controlador `pxscan.sys`. **No es el hash del fichero**: sirve en políticas que comparan la firma Authenticode | Alta | — | Bloqueo por política de controladores |
| artefacto | Certificado TLS `612ad1042fc6f2589ea24cb3c8f4f4e9e386614b` | Huella del certificado de `whitearmor[.]cc`, servido desde `94.183.156[.]10` | Alta | 90 días | Búsqueda de otros servidores con el mismo certificado |
| filename | `whitearmour-edrkiller.exe` | Nombre del programa auxiliar que ciega la defensa | Media | 180 días | Detección por contexto |
| sha256 | `b47411036ca3832f70c70755420dbcbe565b4fc4cd8490e08c2226beab119bcf` | Script de borrado | Alta | — | Bloqueo y retrohunt |
| sha256 | `bfde3dc366b8bcd653fad880e8e3c00340f0d98d5f65b0d2b78c1ed21fcb5c35` | Script de borrado | Alta | — | Bloqueo y retrohunt |
| sha256 | `43f85ab2a147c46a1959f4e5757c338826c9df34f41e0bd4ae0a049cc0d6dc24` | Script de borrado | Alta | — | Bloqueo y retrohunt |
| sha256 | `becffa7cfec70af41624da2985e710196f56fd34fe9a50fe9c0c5bfa1260be33` | Script de borrado web | Alta | — | Bloqueo y retrohunt |
| cve | `CVE-2025-60349` | Prevx `pxscan.sys`: termina procesos desde el núcleo | Alta | — | Bloqueo del controlador |
| cve | `CVE-2026-76954` | Synology DSM, inyección SQL. Intentada sin éxito cinco días después de publicarse | Alta | — | Actualización |
| artefacto | Huellas SSH `bgvrLjoLTOPCDnO4FnuSdMeYJ4BYTsoaKuhWqTfbr+o` · `jAsPUbsoreOR80zN3y7WPVmfVEyaKFA/0H50kJ9XKxM` · `CSis966+Uw8Y1wK6QmoJTuSHpZnq4rbsg9RqJAfwmDg` | Claves del operador. **El indicador más duradero de la operación colombiana** | Alta | 180 días | Búsqueda en `authorized_keys` de todos los servidores |
| pattern | `zc-dump-to-vps` | Comentario de la clave dejada en un servidor de copias | Alta | 180 días | Búsqueda en `authorized_keys` |
| artefacto | Usuarios de base de datos `whitearmor` y `zqdump` | Creados en las víctimas | Alta | 180 días | Búsqueda en `pg_roles` |
| filename | `README_RECOVERY.txt` | Nota de rescate del cifrador | Media | 180 días | Detección por contexto |
| filename | `.igcache.dat` | Clave de cifrado oculta entre la caché gráfica de Windows. **Conservarla: es necesaria para descifrar** | Alta | 180 días | Preservar como evidencia; no borrar |
| pattern | `*.wa` | Extensión de archivos cifrados | Alta | 180 días | Detección de creación masiva |
| filename | `system-update.timer` | Persistencia del cifrador en Linux | Media | 180 días | Detección por contexto |
| useragent | `zcu1-pentest/1.0` | Peticiones de explotación en Colombia | Alta | 90 días | Búsqueda en registros web |
| servicio | `ntfy[.]sh` | Servicio público de avisos usado para seguir la descarga | Alta | — | Alerta si lo usa un servidor. NUNCA bloqueo automático |

## Anexo B — Fuentes y valoración

| Fuente | Disciplina | Fiab. | Cred. | Notas |
|---|---|---|---|---|
| **ZenoX**, «Operation WhiteArmor», 16-12-2026, https://zenox.ai/en/operation-whitearmor/ | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Primaria sobre Colombia. Declara lo que no pudo confirmar. **Su orden de las reclamaciones no coincide con el censo** (§3.4) |
| **CloudSEK**, «Cracks in the Armor», 17-12-2026, https://www.cloudsek.com/blog/whitearmor-ransomware-affiliate-panel-inside-extortion-operations | OSINT comercial · TECHINT | **B** | **2** | Leída en original. Primaria sobre el panel y el cifrador. Parte en conflicto con el actor (§3.3) |
| **Medición propia** — censo público de reclamaciones, 39 entradas, 23-12-2026 | Propia | **A** | **1** | Base de `KJ-4`, `KJ-6`, `KJ-7` y `KJ-8`. Lo que contienen las entradas es palabra del actor |
| **Medición propia** — DNS y encaminamiento, 23-12-2026 | Propia | **A** | **1** | Base de §X-2 |
| **ThreatFox**, consultado el 23-12-2026 | Telemetría comunitaria | **B** | **3** | Actividad del servidor en diciembre. No la atribuye a la marca |
| **NVD**, `CVE-2025-60349` y `CVE-2026-76954` | Oficial | **A** | **1** | Fechas, producto y efecto |
| **The Record**, sobre Maersk, https://therecord.media/shipping-giant-maersk-says-recent-incident-affected-legacy-system | OSINT | **B** | **2** | Cita la declaración de la empresa |
| **Diário do Transporte**, 22-12-2026, sobre ClickBus | OSINT | **B** | **2** | Confirmación dada al propio medio |
| Prensa tecnológica brasileña, sobre el hospital de São Paulo | OSINT | **C** | **2** | Reproduce la nota del 09-12-2026. **La nota no se leyó en original** |
| **Medición propia** — censo público, 42 entradas, 28-12-2026, y ficha de https://www.ransomware.live/group/Whitearmor | Propia · OSINT | **B** | **3** | Base de `KJ-9` y §O-6. Texto del actor. La ficha pública cuenta 43 |
| **Wasteland**, nota sobre el fabricante químico, wasteland.me | OSINT | **C** | **3** | Se omite la dirección completa porque lleva el nombre. Señala que no hay comunicado de la empresa ni aviso al regulador, y que el actor sólo describe robo de archivos |
| **Bitdefender**, «Threat Debrief», 08-12-2026, https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-threat-debrief-december-2026 | OSINT comercial | **B** | **2** | Leída en original. Sin informes de uso de cifradores. **Anterior a CloudSEK** |
| **DeXpose**, 28-12-2026, dexpose.io | OSINT comercial | **C** | **3** | Fuente única de la clínica noruega. Se omite la dirección por el mismo motivo |

## Anexo C — Lo que no se publica, y por qué

- **La dirección del sitio de filtración y las rutas de los datos.** Contienen historias clínicas, y el informe no debe servir de índice.
- **Los nombres de las instituciones colombianas y del hospital brasileño**, y los indicadores que los llevan dentro: el comentario de una clave, el nombre de tres scripts y los canales de avisos. Se dan sus huellas y hashes, que detectan lo mismo.
- **Los nombres de personas** a las que el actor señala en sus mensajes.
- **Las direcciones residenciales** que CloudSEK vincula al ataque contra ella misma: son de particulares cuyas conexiones se usaron como puente.

## Anexo D — Cómo saber si dos informes hablan del mismo operador

Dos proveedores publicaron con un día de diferencia, sin citarse. Este es el orden en que se comparó, del indicio más fuerte al más débil:

1. **Canal de contacto.** ¿El identificador para negociar es el mismo? Aquí, sí, y además en reclamaciones de otros países.
2. **Infraestructura con función.** ¿La misma dirección aparece en **otro** caso? Aquí, no: las dos fuentes hablan de los mismos datos colombianos. La coincidencia confirma que miran el mismo servidor, no quién lo maneja.
3. **Vocabulario interno.** Palabras que no están en público, como «cliente cero».
4. **Nombre de la marca.** Lo más visible y lo que menos prueba: se copia.

Y un control que evita el error contrario: **comprobar si las fuentes pudieron beber de una tercera.** Aquí sí: las direcciones estaban en un repositorio público desde el 24-11-2026.

## Anexo G — Control de cambios

| Versión | Fecha | Cambio | Autor |
|---|---|---|---|
| **1.1** | **2026-12-28** | **Cuatro reclamaciones nuevas en cinco días, ninguna latinoamericana.** Se **añade** `KJ-9`, sobre el fabricante químico al que exige cinco millones de dólares antes del 09-01-2027, y §O-6, con una clínica noruega y la primera mención de una colaboración con «SystemInvaders». Entran tres indicadores que CloudSEK ya publicaba y la versión 1.0 no recogió: el authentihash del controlador, la huella del certificado y un nombre de programa. Ningún juicio anterior cambia. **`caduca` no se extiende**: añadir víctimas no es revalidar | Célula CTI |
| **1.0** | **2026-12-23** | Primera emisión. Ocho juicios. Reúne dos análisis publicados con un día de diferencia que describen mitades distintas de la marca, y separa lo que une a Colombia con la marca —el canal de contacto— de lo que sólo lo parece —los servidores—. Incorpora actividad del mismo servidor los días 17 y 18 de diciembre. Corrige el orden de las reclamaciones colombianas, depura el catálogo de 39 entradas a unas 27 organizaciones y registra que la sanidad brasileña ya está entre las víctimas | Célula CTI |

*Fin de `CTI-2026-077` v1.1. `TLP:CLEAR` · `PAP:WHITE`.*
