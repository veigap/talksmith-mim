# 🏛️ Misión: "El vigía regulatorio de Atlas"

> **Tu desafío como CEO:** dirigís **Atlas**, una empresa de insumos de perforación para Vaca Muerta, y querés **escalar sin llenar la empresa de gente**. Ya automatizaste una parte en **Paperclip**: un equipo de agentes de IA que produce tu contenido de marca. Pero un cambio regulatorio se te coló por el costado y te costó caro. En vez de sumar personas, vas a **enseñarle a esa automatización a vigilar el riesgo por su cuenta**: sumás un agente nuevo. Cuatro pasos, y el primero es solo mirar. Sin escribir una línea de código. **Empezamos.**

---

## 🎬 La situación

Sos **CEO de Atlas**, insumos de perforación para **Vaca Muerta**. Para crecer sin duplicar la nómina, automatizaste una parte de la empresa en **Paperclip**: un equipo de **agentes de IA** —marketing, contenido, legales— que publica contenido técnico y posiciona la marca, con vos como la firma final.

Funcionaba. Hasta que, el trimestre pasado, un cliente grande —ligado a YPF— te avisó: *"Desde el próximo trimestre solo contratamos proveedores que certifiquen su programa de integridad (Ley 27.401)."* Venía en una reforma que se discutía hacía semanas. **Nadie en Atlas la vio venir.**

Traducción: te enteraste tarde, **quedaste afuera de una preselección**, y cuando le pediste al **agente de marketing** un blog para reaccionar, salió sin revisión legal, **sonó a denuncia política y lo tuviste que bajar**. Dos golpes, una sola causa.

Hasta ahora, tu automatización en Paperclip **solo escribe lo que le pedís**: cada pedido es una **task** que marketing lleva por un pipeline, con tu visto bueno al final. Nadie —ni humano ni agente— **vigila el horizonte regulatorio**. Ese es el hueco. **A menos que…**

A menos que la escales. Vas a sumar un **Director de Relaciones Institucionales**: un agente que cada semana vigila el riesgo regulatorio y, cuando algo aparece, le pasa el trabajo —bien encuadrado— al agente de marketing. Lo configurás una vez. Después, vigila solo.

El verdadero premio no es el Director: **sos vos, dominando Paperclip** — orquestando agentes que hacen crecer a Atlas sin sumar cabezas.

> 🔑 **Antes de arrancar — con qué cuenta entrás.** Toda la misión se hace con **`austral-admin@example.com`**, el único usuario humano de Atlas. Con esa cuenta hacés lo estructural —goals, proyectos, contratar al agente— y también el trabajo del día a día: crear los tickets, seguirlos y **aprobar cada compuerta**. No tenés que cambiar de sesión en ningún momento.

> ⚠️ **Al entrar, el navegador te va a decir que el sitio «no es seguro».** Es esperado: esta es la máquina del curso, no un sitio público. Elegí **Avanzado → Continuar al sitio** (el botón cambia de nombre según el navegador) y seguí normal.

Después del aviso aparece el login de Paperclip: entrás con `austral-admin@example.com` y la contraseña que te dio el curso.

![Login de Paperclip](images/00-login.jpg)

> 🔖 **Cómo se llaman las tasks.** En esta instancia cada task tiene un identificador con el prefijo de la compañía, **`ATL-`** (por ejemplo `ATL-31`). Lo vas a ver en la lista de **Tasks**, en el encabezado de cada task y en el *Activity*.

---

## 🎯 Lo que vamos a hacer

Escalar esa automatización: que la IA **también vigile el riesgo**, no solo escriba. Son cuatro pasos, y el primero es solo mirar. Todo se navega desde el **menú lateral**: *Work* (Tasks, Routines, Goals, Projects…), *Agents* y *Company* (Org, Timeline, Costs, Activity, Settings).

0. **Explorar:** recorrés la empresa que ya está corriendo — el organigrama, y las fichas del CMO y el CLO. Así aprendés de qué está hecho un agente antes de crear uno.
1. **A mano:** creás el proyecto de marca y le pedís al **agente de marketing (CMO)** que reaccione. Funciona, pero el arranque depende de vos: si no te enterás del cambio, no pasa nada — y el tema llega a Marketing sin que nadie lo haya evaluado antes como riesgo. Así nació el blog que hubo que bajar.
2. **Automatizado:** sumás un **Director de Relaciones Institucionales** —un agente, con su **goal** y su **proyecto**— y un **heartbeat semanal** que detecta el riesgo y le pasa el trabajo al agente de marketing.
3. **Una corrida:** lo disparás una vez y ves el ciclo completo.

Todo sin código: creás y conectás piezas de Paperclip (agentes, goals, proyectos, tasks, heartbeats).

---

## 🎓 Qué enseña esta misión (conceptos de Paperclip)

| Concepto | Dónde aparece |
|---|---|
| **Anatomía de un agente** (rol, `reportsTo`, `capabilities`, presupuesto) | Paso 0: leés las fichas del CMO y el CLO |
| **Leer un organigrama de agentes** | Paso 0: ubicás quién reporta a quién |
| **Delegar en un agente existente** | Paso 1: le pedís al agente de marketing un blog |
| **El pipeline con compuertas humanas** | El blog fluye CMO → CLO → Blog Content Manager → tus aprobaciones |
| **Crear un goal y colgarlo del goal padre** | Paso 2: creás el goal «Anticipación regulatoria» |
| **Crear un proyecto como casa del agente** | Paso 2: creás el proyecto «Radar Regulatorio» |
| **Contratar un agente** (Board Direct Hire) | Paso 2: levantás al Director de Relaciones Institucionales |
| **Escribir las `capabilities` de un agente** | Paso 2: le escribís la rutina del heartbeat y las reglas de delegación |
| **Heartbeats** (corridas autónomas recurrentes) | Paso 2–3: el Director investiga cada semana |
| **Delegación entre agentes vía tasks** | Paso 3: el Director crea una task de blog asignada al CMO |
| **Observar una corrida autónoma** | Paso 3: un ciclo, de punta a punta |

---

## 🧵 Cómo se conecta la historia

Tres piezas enganchan todo — una **escalera de goals** y una **costura**:

![Cómo se conecta la historia: el goal y el proyecto del Director, y la costura hacia Marketing](img/diagrama-conexion.png)

1. **Escalera de goals (el porqué).** El goal nuevo del Director —*Anticipación regulatoria*— es un **sub-goal del goal de compañía** (posicionamiento de marca): los riesgos regulatorios son materia prima para el contenido. Sin esta escalera, el Director sería un agente suelto.
2. **El proyecto como casa (el dónde).** El goal vive en un **proyecto propio, «Radar Regulatorio»**: ahí corre el heartbeat y quedan las notas de riesgo. Es donde el Director *piensa y trabaja*.
3. **La task como costura (el cómo cruza).** Cuando hay riesgo material, el Director **crea una task de blog en el proyecto de marca existente, asignada al CMO**. Ese es el único punto donde los dos dominios se tocan.

**El pago:** el círculo se cierra. Un riesgo entra por el radar del Director → sale como blog publicado en el proyecto de marca —visible en `https://<maquina>/blogs/`— → cumple el goal de compañía.

---

## 🪜 La misión, paso a paso

### Paso 0 — Explorar: mirá lo que ya existe

Antes de crear nada, **entendé la empresa que ya está corriendo**. Son cinco minutos y te ahorran todo el Paso 2: la mejor forma de aprender a crear un agente es leer dos que ya funcionan.

**Hacé esto** — acá solo mirás, no cambiás nada:

1. **Abrí el organigrama (org chart) de Atlas** — menú lateral → *Company* → **Org**. Ubicá al **CEO** arriba y de quién cuelga cada uno: **CMO** (marketing), **CLO** (legales), y el **Blog Content Manager** colgando del CMO. Registrá también que **no existe** ningún Director de Relaciones Institucionales — ese es el hueco que vas a llenar vos.

   ![Organigrama de Atlas: CEO, CLO, CMO y Blog Content Manager](images/02-org-chart.jpg)

2. **Leé la ficha del CMO y la del CLO, completas.** Hacé clic en la tarjeta del agente en el organigrama (o en su nombre, en *Agents*). No te importa tanto *qué dicen* como **de qué partes están hechas**. La ficha tiene solapas — *Dashboard, Instructions, Skills, Configuration, Secrets, Tools, Runs, Audit, Budget* — y cada una muestra una parte distinta del puesto:

   | Solapa | Qué mirás |
   |---|---|
   | **Configuration** | *Name*, *Title*, **Reports to** (`reportsTo`, de quién depende) y **Capabilities**: el texto plano que define cómo se comporta. Es la pieza que más vas a trabajar en el Paso 2. Más abajo, el modelo y la **Run Policy** (heartbeat). |
   | **Instructions** | Los archivos que el agente lee en cada corrida (`AGENTS.md`, y en el CMO también `HEARTBEAT.md`, `WORKFLOW.md`…). |
   | **Budget** | El techo de gasto. |
   | **Runs** | Cada corrida del agente, con su transcript. |

   ![Ficha del CMO, solapa Configuration: Reports to y Capabilities](images/05-cmo-configuration.jpg)

   Bajá hasta **Run Policy**: el CMO tiene **Heartbeat on interval apagado** y **Wake on demand prendido**. O sea, no se despierta por reloj, sino cada vez que le asignan una task. Vas a aprovechar eso en el Paso 1.

   ![Run Policy del CMO: sin heartbeat por intervalo, se despierta a demanda](images/06-cmo-run-policy.jpg)

   **La solapa Configuration es, casilla por casilla, el mismo formulario que vas a completar en el Paso 2.** Leé también las *Capabilities* del CLO: dice, con todas las letras, que él **no vigila el horizonte regulatorio** y que eso es "un hueco real en Atlas".
3. **Mirá el timeline** — *Company* → **Timeline** (*Work Timeline*). Es una línea de tiempo por agente: cada barra es una **corrida**, en azul si fue **delegada** (alguien se la pidió) y en amarillo si fue **automática**. Arriba tenés el total de corridas, agentes, tiempo y tokens. Te muestra el *ritmo* de trabajo que el organigrama, que es una foto, no te cuenta. Por defecto muestra 7 días; si está vacío, probá **30 days**.

   ![Work Timeline: corridas por agente](images/08-timeline.jpg)
4. **Abrí el *Activity*** — *Company* → **Activity**. Acá ves a los agentes **trabajando**: cada corrida, cada task que alguien tomó, cada handoff, cada decisión, con su marca de tiempo. Es la prueba de que esto no es un chatbot esperando que le escribas — hay una empresa moviéndose sola. Prestale atención al **ritmo**: quién se despierta, cada cuánto, y qué deja hecho. Usá el filtro **Agent actions** para ver solo lo que hicieron los agentes. La etiqueta *on behalf of Austral Admin* indica que esa corrida la disparó un pedido tuyo; las altas de agentes, goals y proyectos también aparecen acá, con su fecha.

   ![Activity: cada línea es una acción registrada](images/09-activity.jpg)
5. **Date una vuelta por lo que ya produjo:** el goal de marca en **Goals** (*Brand Positioning / Aumentar el reconocimiento de marca*), las tasks cerradas en **Tasks** y los blogs ya publicados en `https://<maquina>/blogs/`. Eso es el output que la máquina genera hoy, antes de que vos la toques. Fijate también en **Projects**: todavía **no hay** un proyecto de marca — lo creás vos en el Paso 1.

   ![Goals de Atlas: el goal de compañía y, debajo, el de marca y el de legales](images/11-goals.jpg)

   ![El blog público de Atlas](images/13-blogs.jpg)

**Qué tenés que notar:** dos cosas. Primero, un agente **no es un prompt suelto**: es un rol con **jefe** (`reportsTo`), un **para qué** (goal), un **dónde** (proyecto), un **comportamiento escrito** (`capabilities`) y un **presupuesto** — el CMO y el CLO son tus dos ejemplos de referencia, y cuando crees al Director vas a llenar esas mismas casillas. Segundo, entre el **timeline** y el **Activity** ya viste el ciclo completo funcionando **sin vos**: eso es exactamente lo que en el Paso 3 vas a ver arrancar desde tu propio agente.

> 🏁 **Éxito:** podés dibujar el organigrama de Atlas de memoria, mirando la ficha del CMO podés enumerar qué hay que definir para dar de alta un agente nuevo, y en el *Timeline* o el *Activity* podés señalar una corrida concreta y decir quién la pidió.

---

### Paso 1 — La forma manual (la línea de base reactiva)

Te enterás del cambio legislativo y hacés lo obvio: le **pedís al agente de marketing (CMO)** que escriba un blog sobre el tema.

**Hacé esto** — esto es trabajo de tickets:

1. **Creá el proyecto «Aumentar el reconocimiento de marca».** Toda task tiene que colgar de un proyecto, y el proyecto es lo que la liga a un goal. En Atlas el goal de marca existe, pero su proyecto no: lo creás vos.
   1. Menú lateral → **Projects** → **Add Project** (arriba a la derecha).
   2. **Project name:** `Aumentar el reconocimiento de marca`.
   3. **Description:** `Contenido técnico de marca para posicionar a Atlas en Vaca Muerta: blogs que pasan por el pipeline CMO → Blog Content Manager con compuertas humanas.`
   4. Abajo, en la barra de chips: estado → **In Progress**; **Goal** → *Brand Positioning / Aumentar el reconocimiento de marca*. *Repo URL* y *Local folder* quedan vacíos.
   5. **Create project.**

   ![Nuevo proyecto de marca, ligado al goal Brand Positioning](images/14-nuevo-proyecto-marca.jpg)

2. **Creá la task dentro del proyecto.** Abrí el proyecto (Projects → *Aumentar el reconocimiento de marca*) y tocá **New Task**: el campo *in* ya viene con el proyecto. Estas son las casillas que importan:

   | Casilla | Qué poner |
   |---|---|
   | **Título** | `Blog: reforma de integridad en la cadena de suministro (Ley 27.401)` |
   | **Descripción** | Impacto en proveedores de Vaca Muerta. Enfoque técnico, para ingenieros de perforación y compras. Que salga esta semana. → el tema completo está en *Ejemplo de trabajo*, abajo |
   | **Proyecto** | **«Aumentar el reconocimiento de marca»** — el que abriste en el paso anterior |
   | **Asignado a** (*For*) | **CMO** (el agente de marketing). **Un solo dueño por task**: no se asigna a un equipo. |
   | **Estado inicial** | **Todo** — viene por defecto. Lo terminás con **Create Task**. |

   ![Nueva task para el CMO dentro del proyecto de marca](images/16-nueva-task-cmo.jpg)

3. **Guardate el identificador** que le queda (`ATL-###`): es con lo que vas a seguir el ticket el resto del paso.
4. **Ahora no la toques.** Dejá que fluya por el pipeline normal: CMO (ángulos) → CLO (dictamen) → Blog Content Manager (brief → draft) → **tus compuertas de aprobación** → publicación. La gracia es ver quién la levanta, no empujarla vos.

**Dónde lo vas monitoreando** — cuatro lugares, tenelos a mano:

| Dónde mirás | Qué te muestra |
|---|---|
| **La task misma** (`ATL-###`) | Su **estado** y su **thread**: cada agente que la toca deja escrito qué hizo y qué sigue. Es el registro del trabajo, no un chat. |
| **El proyecto «Aumentar el reconocimiento de marca»** | El árbol de tasks. Si el CMO abre subtareas para el Blog Content Manager, te aparecen colgando de la tuya. |
| **El *Activity*** (*Company* → Activity) | El movimiento en vivo — el mismo que miraste en el Paso 0, ahora con tu ticket adentro: cuándo el CMO lo toma, el handoff al Blog Content Manager, cada decisión con su marca de tiempo. |
| **`https://<maquina>/blogs/`** | El resultado, una vez que aprobás la última compuerta. |

**El recorrido**, para saber qué estás mirando:

1. Apenas guardás, el CMO **se despierta solo** (la task muestra **Live**) y la pasa a *In Progress*.
2. El CMO escribe tres ángulos posibles en el documento **PLAN** de la task y te deja la **APROBACIÓN 1**: una tarjeta *ASK USER QUESTIONS / PENDING* en el thread de la task para que **elijas el ángulo** (o propongas otro) y confirmes.
3. Con el ángulo elegido, el CMO llama al **CLO**, que deja su dictamen (GO, GO CON CONDICIONES o NO-GO) en el mismo ticket.
4. El CMO delega la producción en el **Blog Content Manager** con una **sub-task** colgada de la tuya. El BCM escribe el brief y el post (documentos `brief` y `blog-post` de la sub-task) respetando las condiciones del CLO.
5. El BCM pide la **aprobación de publicación**: una **Board Approval** que aparece en tu **Inbox** con los botones **Approve** / **Reject** (adentro, *See full request* muestra título, resumen y condiciones del CLO). Al aprobarla, el blog sale en `https://<maquina>/blogs/` y las tasks pasan a `done`.

Son **dos compuertas humanas**: elegir el ángulo (en el thread de la task) y autorizar la publicación (en el Inbox). Nada avanza hasta que vos respondés. Mientras te espera, la task puede figurar como *In Progress* o *In Review*. El ciclo completo, de la task al blog publicado, tarda entre 20 y 40 minutos según cuántas tasks tenga en cola el CMO, que atiende de a una.

![ATL-31 esperando la APROBACIÓN 1: elegir el ángulo](images/23-atl31-aprobacion1.jpg)

![Inbox: la aprobación de publicación, con Approve / Reject](images/35-inbox-board-approval.jpg)

> ⏱️ **Los tiempos.** El CMO no espera a un heartbeat: se despierta cuando le asignás la task, y en uno o dos minutos ya tenés los ángulos. Si la task se queda en `Todo` sin la marca *Live*, revisá dos cosas: que el **asignado** sea el CMO y que la task esté **dentro del proyecto** de marca.

> 🌐 **Dónde se publica.** Una vez aprobado, el blog queda publicado en **`https://<maquina>/blogs/`** — reemplazá `<maquina>` por la dirección de tu instancia de Paperclip. Ahí es donde vas a ver el resultado final del pipeline, y es el mismo lugar donde aparecerá el blog que dispare el Director en el Paso 3.

**Qué tenés que notar:** funciona, pero es *reactivo, frágil y encima riesgoso*. Pasó solo porque **vos** detectaste el cambio y lo pediste. Nadie vigila el horizonte de forma sistemática. Después del blog que hubo que bajar, el CMO aprendió a llamar al CLO en cada pieza — está en sus *capabilities* —, pero el CLO solo dictamina sobre lo que le llega: el tema y los ángulos los sigue **improvisando Marketing**, que no tiene la expertise regulatoria ni la conciencia del riesgo reputacional, y nadie evaluó la materialidad del cambio antes de pedir el blog. En un tema de **corrupción / transparencia**, improvisar así es peligroso — es, palabra por palabra, cómo nació el blog que hubo que bajar el trimestre pasado. **Esa es la limitación que arregla el Paso 2.**

> 🏁 **Éxito:** un blog sobre el tema legislativo llega al menos a la primera compuerta (la **APROBACIÓN 1**, elegir el ángulo), y podés explicar *por qué* hacerlo a mano no escala (y por qué es riesgoso).

![Reactivo (Paso 1) vs. proactivo (Paso 2–3): mismo pipeline, distinta forma de disparar el trabajo](img/diagrama-reactivo-vs-proactivo.png)

*El Paso 1 funciona, pero depende de vos y no tiene dueño. El Paso 2 le pone un agente, un goal y un proyecto detrás.*

---

### Paso 2 — Crear al vigía: el Director de Relaciones Institucionales

En lugar de pedir blogs uno por uno, **contratás al agente cuyo trabajo es verlos venir** — y le das un **goal** y un **proyecto** propios para que la historia quede conectada (ver *Cómo se conecta la historia*).

**Hacé esto** — seguís con la misma cuenta: crear agentes es facultad del board, y `austral-admin` la tiene.
1. **Creá el goal** del Director: *«Anticipación regulatoria»*.
   1. Menú lateral → **Goals** → **New Goal**.
   2. **Goal title:** `Anticipación regulatoria`. **Description:** `Que ningún cambio normativo material sorprenda a Atlas: detectarlos a tiempo —los que afecten a Atlas o a sus clientes de Vaca Muerta— y convertirlos en posicionamiento técnico de marca.`
   3. En la barra de chips: estado → **Active**; nivel → **Team** (por defecto viene *Task*); **Parent goal** → el **goal de compañía** (*Atlas, una empresa de insumos de perforación…*). Todo goal nuevo tiene que colgar de un padre; si no, queda suelto.
   4. **Create goal.** En la lista aparece colgado del goal de compañía, al lado del de marca.

   ![Nuevo goal «Anticipación regulatoria», nivel Team, colgado del goal de compañía](images/18-nuevo-goal.jpg)

2. **Creá el proyecto** *«Radar Regulatorio»*: es la casa del heartbeat y de las notas de riesgo.
   1. **Projects** → **Add Project**.
   2. **Project name:** `Radar Regulatorio`. **Description:** `Vigilancia semanal del panorama regulatorio de Vaca Muerta y del sector de petróleo y gas. Casa de las notas de riesgo del Director de Relaciones Institucionales.`
   3. Estado → **In Progress**; **Goal** → *Anticipación regulatoria*.
   4. **Create project.** El proyecto no tiene campo de "dueño": lo que lo hace del Director es el goal y que sus *capabilities* le dicen que trabaje ahí.

   ![Nuevo proyecto «Radar Regulatorio», ligado al goal Anticipación regulatoria](images/20-nuevo-proyecto-radar.jpg)

3. **Contratá el agente.** Como entrás como **board** (la cuenta admin), es contratación directa (**Board Direct Hire**): no hace falta approval.
   1. Menú lateral → *Agents* → **See all agents** → **New Agent**.
   2. Elegí **Configure a runtime manually**. *(No uses "Ask the CEO to create a new agent": eso le pide la contratación al CEO y genera un approval.)*

      ![Las tres formas de sumar un agente](images/24-new-agent-opciones.jpg)

   3. Runtime: **Codex** — el mismo que usan los demás agentes de Atlas.
   4. Completá el formulario:

      | Casilla | Qué poner |
      |---|---|
      | **Agent name** | `Director de Relaciones Institucionales` |
      | **Title** | `Director de Relaciones Institucionales, Atlas` |
      | **Rol** (chip *General*) | Dejá **General**, igual que el CLO: la lista de roles es fija y no tiene uno de relaciones institucionales. |
      | **Reports to** | **CEO** — junto al CMO y el CLO. |
      | **Model** | **DeepSeek V4 Flash 0423** (escribí `deepseek` para filtrar). |
      | **Enable search** | **Prendido.** Sin búsqueda web el Director no puede investigar. |
      | **Heartbeat on interval** | **Prendido**, y en **Run heartbeat every** poné `604800` (7 días). ⚠️ Por defecto viene en `300` (cada 5 minutos): si lo dejás así, el Director corre todo el tiempo y te consume el presupuesto. |

      ![Identidad del nuevo agente: rol General y Reports to CEO](images/26-nuevo-agente-identidad.jpg)

      ![Run Policy: heartbeat cada 604800 segundos (semanal)](images/28-heartbeat-semanal.png)

   5. **Create agent.** Se abre la ficha del Director; en *Org* ya aparece colgando del CEO.

4. **Escribí sus `capabilities`.** El formulario de alta no tiene ese campo: se cargan después.
   1. En la ficha del Director → solapa **Configuration** → campo **Capabilities**.
   2. Pegá, uno detrás del otro, el rol base (2a), la rutina del heartbeat (2b) y la plantilla de brief (2c) de abajo. Conviene **pegar** (Cmd/Ctrl + V) en vez de tipear: el editor arma solo las listas numeradas y con viñetas.
   3. **Save** (abajo a la derecha). Aparece el aviso *Agent saved*.

   ![Capabilities del Director, guardadas](images/31-director-capabilities-guardadas.jpg)

   > ℹ️ La solapa **Instructions** del agente nuevo trae un `AGENTS.md` genérico de Paperclip. No hace falta tocarlo: el Director lee sus *Capabilities* en cada corrida.

#### 2a. Definición de rol base (la existente — pegar tal cual)

> **Director de Relaciones Institucionales** — Asuntos gubernamentales en el sector de petróleo y gas de Argentina: monitoreo regulatorio, vínculo con actores clave (stakeholders) y posicionamiento institucional ante organismos de gobierno y cámaras del sector.

#### 2b. Sus instrucciones / `capabilities` (el detalle nuevo)

> **Heartbeat semanal — Barrido de riesgo regulatorio.** Cada semana, de forma automática:
> 1. **Investigá** los desarrollos regulatorios y legislativos —vigentes y en trámite— relevantes para el negocio de Atlas: actividad de perforación en Vaca Muerta, régimen de hidrocarburos y RIGI, normativa provincial (Neuquén / Río Negro), regulación ambiental / de emisiones, estándares de certificación técnica (IRAM / API / ISO) e **integridad y transparencia en la cadena de suministro**.
> 2. **Evaluá la materialidad** de cada uno: ¿un cambio propuesto o sancionado **impacta los intereses comerciales de Atlas o la actividad de perforación de sus clientes** —como riesgo *o* como oportunidad—? Asignale un nivel (bajo / medio / alto) con una línea de justificación.
> 3. **Si hay algo material:** creá una **task «nota de riesgo»** en el proyecto *Radar Regulatorio* y **proponé un blog** creando una **task en el proyecto «Aumentar el reconocimiento de marca», asignada al CMO**, con un brief acotado (plantilla abajo). En temas de **alta sensibilidad** (corrupción/transparencia), la revisión del **CLO es obligatoria** antes de que el blog avance; en baja/media, opcional.
> 4. **Si no hay nada material esta semana:** dejá una **task visible de "sin acción"** y cerrá la corrida.
> 5. **Un blog en ejecución por vez; el resto, en cola.** Por cada tema material creá su nota de riesgo. Antes de proponer un blog, listá las tasks del proyecto «Aumentar el reconocimiento de marca» y fijate si hay alguna **creada por vos que no esté *done* ni *cancelled***.
>    - **Si hay una, no crees otra:** anotá en la nota de riesgo de cada tema **«blog pendiente»**. Esas notas son la cola.
>    - **Si no hay ninguna, lanzá el siguiente:** proponé **un solo blog**, el de mayor materialidad entre los temas nuevos de esta corrida y los «blog pendiente» de corridas anteriores. En su nota de riesgo, marcá que el blog ya salió.
>    - **Vale también cuando te despierta una asignación:** una corrida sobre una nota de riesgo no propone blogs nuevos.
>
> **Barreras (guardrails):** el contenido es *técnico y factual*, nunca militancia partidaria ni lobby, y **no acusa a personas ni empresas puntuales**; posiciona a Atlas como autoridad técnica y de cumplimiento (consistente con el objetivo SEO de marca); la **aprobación humana** sigue siendo la compuerta final; el Director **propone y arma el brief**, no escribe ni publica el blog.

#### 2c. Plantilla de brief del blog (lo que el Director pone en la descripción de la task)

- **Título tentativo**
- **Por qué ahora** — el cambio regulatorio y su estado
- **Impacto en Atlas** — interés comercial / clientes / ángulo Vaca Muerta
- **Ángulo editorial recomendado** — técnico, no partidario
- **Puntos clave a cubrir**
- **Audiencia objetivo** — ingenieros de perforación, compras, operadores
- **Sensibilidad / urgencia** — y si requiere revisión del CLO

> 🏁 **Éxito:** existen el **goal** «Anticipación regulatoria» (colgado del goal de compañía) y el **proyecto** «Radar Regulatorio»; el Director está en el organigrama (Board Direct Hire) y reporta al CEO; y sus `capabilities` incluyen el heartbeat semanal, el test de materialidad y la regla de "crear una task para el CMO en el proyecto de marca".

---

### Paso 3 — Correr un ciclo y verlo funcionar

Disparás una única corrida del heartbeat y seguís la cadena.

**Hacé esto:**
1. Dispará una corrida del heartbeat del Director a mano: en su ficha, botón **Run Heartbeat** (arriba a la derecha). Se abre la corrida, marcada **On-demand**, con el transcript en vivo: ahí ves al Director buscar en la web y razonar la materialidad de cada tema. Tarda unos minutos.

   ![La corrida del heartbeat, en vivo](images/33-run-heartbeat.jpg)

2. Miralo también en el ***Activity*** y en el **Timeline** —las mismas vistas del Paso 0, ahora con tu agente adentro—: **investiga → encuentra los riesgos materiales de la semana → crea la task «nota de riesgo» en Radar → crea la task de blog en el proyecto de marca, asignada al CMO.** Como la corrida la disparaste vos, figura *on behalf of Austral Admin*; las semanales que lance el propio heartbeat van a aparecer como *Automation*.

   ![Tasks después del heartbeat: notas de riesgo y blogs para el CMO](images/34-tasks-despues-heartbeat.jpg)
3. Dejá que el CMO tome la task y arranque el pipeline normal (ángulos → CLO → brief y post), y **aprobá las compuertas**: el ángulo en el thread de cada task y la publicación en el **Inbox**. Una vez aprobado, **abrí `https://<maquina>/blogs/` para ver el blog publicado**.

   ![Los blogs publicados al cerrar el ciclo](images/36-blogs-publicados.jpg)

> 🔎 **El Director investiga de verdad.** Busca en la web lo que pasó esa semana, así que no tiene por qué elegir el tema del *Ejemplo de trabajo*: puede traer un cambio del RIGI, una ley provincial o una norma de emisiones. Y si en el Paso 1 ya creaste la task de integridad (Ley 27.401), la va a ver abierta y no la va a repetir.

> 🏁 **Éxito:** un solo heartbeat produjo (a) una task «nota de riesgo» y (b) una **task de blog en el proyecto de marca, a cargo del CMO**, y el blog entró al pipeline — **sin ningún pedido manual de tu parte.** El flujo reactivo del Paso 1 ahora es proactivo y lo posee el agente correcto.

---

## 📄 Ejemplo de trabajo (el tema legislativo)

*Es el tema del Paso 1. Podés cambiarlo por el que prefieras.*

> **Proyecto de reforma de integridad y transparencia en la cadena de suministro de hidrocarburos.** Exigiría a los proveedores que contratan con operadores ligados al Estado (como YPF) declarar **beneficiarios finales**, adoptar **programas de integridad** (en línea con la Ley 27.401 de responsabilidad penal empresaria) y certificar cumplimiento para poder facturar en Vaca Muerta. Es **sensible**: toca corrupción y transparencia, un terreno políticamente cargado. Y es **directamente material** para Atlas: sus programas de compliance y su trazabilidad se vuelven una ventaja de acceso, pero el tema debe tratarse como una historia de **estándares e integridad** —qué necesita saber un proveedor, cómo cumple Atlas— y **nunca** como una denuncia ni una toma de posición política. Exactamente el tipo de encuadre que corresponde a Relaciones Institucionales, no a una improvisación de Marketing.

**Temas alternativos** por si preferís:
- Un cambio al **RIGI** (régimen de incentivo a grandes inversiones) que afecte el capex y la demanda de perforación en Vaca Muerta.
- Nueva regulación de **metano / venteo y quema** que suba las exigencias de cumplimiento a los operadores.
- Reforma de **certificación técnica obligatoria** (IRAM / API / ISO) para insumos de perforación.

---

## 🪞 Reflexión final (para el participante)

Cerrá la misión respondiendo estas tres preguntas — son el verdadero aprendizaje:

1. **De reactivo a proactivo.** ¿Qué tarea de tu trabajo real hoy es *reactiva* —depende de que alguien la detecte y la pida— y podría convertirse en un agente con *heartbeat* que la vigile solo? ¿Qué tendría que investigar en cada corrida?
2. **El rol que falta.** En tu organización, ¿qué expertise termina hoy "improvisada" por el equipo equivocado —como Marketing encuadrando un tema regulatorio sin conciencia del riesgo—? ¿Qué agente (o persona) debería ser dueño de eso, y qué barreras le pondrías?
3. **Delegación con compuertas.** Ver a un agente delegar en otro (Director → CMO) sin que intervengas, ¿qué te sugiere para tu trabajo? ¿Dónde una cadena así de traspasos automáticos te ahorraría tiempo — y dónde querrías mantener, sí o sí, una **compuerta humana** antes de publicar o ejecutar?

---

## 🧭 Decisiones tomadas

- **Cadencia:** heartbeat **semanal**; una semana sin riesgo material igual deja una **task de "sin acción"** visible (para ver el caso negativo).
- **CLO:** en temas de **alta sensibilidad** (corrupción/transparencia), la revisión del **CLO es obligatoria** antes de pasar el blog al CMO; en baja/media, opcional.
- **Handoff:** el Director **asigna la task directo al CMO** (asignación entre pares, permitida por la doc).
- **Un blog por corrida:** el Director puede registrar varias notas de riesgo, pero propone **un solo blog** por corrida, para no saturar al CMO ni las compuertas.

El detalle de implementación en Paperclip está en `mission-res.md` (verificado contra la documentación oficial). **La misión está lista para correr.**
