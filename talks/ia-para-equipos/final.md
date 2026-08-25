---
presentation: "Agentes Inteligentes - Master in Management (MiM), IAE Business School, Universidad Austral"
class: "IA para equipos de trabajo"
research: research/corpus/
description: Slides are grouped into Sections. Each Section contains one or more Slides.
presenter: "Paulo Veiga, Marco Sorondo y Claudio Righetti"
audience: "Profesionales y estudiantes de negocios con fundamentos de programación - Master in Management (MiM). Ya construyeron a Faro en las clases anteriores: dominan Skills, Conectores, Schedule y Artifacts a nivel individual."
duration: "3.5 h (contenido + misión y debrief)"
date: "Viernes 28 de agosto de 2026"
---

# Thesis

**Claim:** El conocimiento que un equipo produce con IA vale poco si vive en el chat de una persona. La clase enseña a distinguir el conocimiento estático del dinámico, presenta la forma de trabajar que los equipos de software usan hace décadas (colaboradores identificados, documentos versionados, cambios firmados) como el estándar para el conocimiento de cualquier equipo, y la pone en práctica con OpuLens: un workspace compartido que funciona desde cualquier IA, sin credenciales por persona ni costo.

**Why it matters:** Los alumnos ya automatizaron su trabajo individual. El salto que les falta es el que las organizaciones pagan caro cuando no lo dan: la persona que armó todo se va, y el conocimiento se va con ella. Salen de la clase sabiendo montar un espacio común donde el trabajo del equipo sobrevive a las personas, a las conversaciones y al proveedor de IA.

**Presenter feedback:**

---

# Agenda

**Narrative arc:** La clase abre recuperando lo conquistado: Faro trabaja solo, con las piezas que aprendieron en las clases anteriores (1). Ahí aparece el problema nuevo: todo Faro depende de una persona, igual que dependía del pasante (2). Para resolverlo hay que separar dos tipos de conocimiento: el estático, que los Projects de Claude y ChatGPT ya resuelven bien, y el dinámico, donde se plasma el trabajo y donde todas las herramientas actuales tienen huecos (3). La respuesta viene de los equipos de software: colaboradores identificados, documentos versionados, cambios firmados. Esa forma de trabajar es el estándar; las herramientas cambian (4). OpuLens la implementa para equipos de conocimiento: mismo workspace desde Claude o ChatGPT, con firma e historial, sin credenciales ni costo, con demo colaborativa en vivo (5). Una lámina retoma los plugins de la clase pasada con la lectura de equipo: el paquete de trabajo compartible (6). Y el cierre abre la misión: Faro deja de ser de una persona y pasa a ser de Atlas (7).

**Sections (in delivery order):**

- 1. Recap: lo que ya construyeron
- 2. El problema del equipo
- 3. Conocimiento estático y dinámico
- 4. La forma de trabajar de los equipos de software
- 5. OpuLens
- 6. Plugins: el paquete de trabajo
- 7. La misión: Faro es de Atlas

**Presenter feedback:**

---

# 1. Recap: lo que ya construyeron

**Goal of this section:** Recuperar en diez minutos las piezas de las clases anteriores desde el estado actual de Faro, sin re-enseñar ninguna.

**Presenter feedback:**

---

## 1. Faro hasta hoy

### Content

- **El email del lunes llega solo**: conectores (Massive, Gmail) y una tarea programada lo arman cada semana.
- **El tablero en PDF acompaña al email**: Cowork trabaja sobre la carpeta real del equipo y genera el formato final.
- **Todo el flujo está empaquetado**: las Skills `buscar-accion`, `reporte-semanal` y `publicar-tablero` corren sin que nadie las explique de nuevo.

### Sources

- corpus/mission-faro-es-de-atlas.md.md
- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Abrir desde el logro y no desde un temario: Faro funciona. Recorrer el estado con nombres propios (el email, el tablero, las tres Skills) para que la sala reconozca su propio trabajo de las clases 1 a 4. Este es el único repaso narrativo; la lámina siguiente repasa las piezas como vocabulario.

### Presenter feedback

---

## 2. Las piezas que lo hacen posible

### Content

- **Skills** - el procedimiento repetible, escrito una vez.
- **Conectores** - el acceso a sistemas reales: noticias, mail, calendario.
- **Schedule** - el trabajo que se dispara solo, con cadencia fija.
- **Artifacts** - el resultado que se consulta sin volver al chat.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md

### Speaker notes

Recap de vocabulario, no re-enseñanza: cada pieza ya tuvo su clase. Preguntar a la sala qué pieza usaron desde la clase pasada, dos o tres respuestas al vuelo. Cierre de la sección con la pregunta que abre la clase: todo esto funciona para cada uno de ustedes. ¿Qué pasa cuando lo necesita el equipo?

### Presenter feedback

---

# 2. El problema del equipo

**Goal of this section:** Instalar el problema del día: el trabajo con IA de una persona no se comparte solo, y las formas caseras de compartirlo fallan.

**Presenter feedback:**

---

## 1. Todo depende de una persona

### Content

- El Project vive en **una cuenta**. La carpeta, en **un disco**. Las decisiones, en **una cabeza** y en chats que nadie más puede leer.
- Si esa persona se va de vacaciones, el equipo queda ciego. Si renuncia, pasa lo del pasante de Atlas: hay que reconstruir todo.

<!-- generate-image: right | la silla vacía: un engranaje central que falta y detiene al resto -->

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Contar la escena con el caso que ya vivieron: en la misión de la clase 1, el pasante se fue y dejó una carpeta de archivos sueltos; hubo que reconstruir el conocimiento desde cero. Ahora el que concentra todo es el alumno que construyó a Faro. El jefe de Atlas lo dice en la misión de hoy: "si te vas de vacaciones, Atlas se queda ciega". El problema tiene nombre en cualquier organización: conocimiento clave en una sola persona.

### Presenter feedback

---

## 2. Las soluciones caseras fallan

### Content

- **Mandar archivos por mail** - a los tres días hay cuatro versiones y nadie sabe cuál vale.
- **Compartir la contraseña** - todos escriben como la misma persona; nadie sabe quién hizo qué. Ya lo sufrieron en las misiones grupales.
- **Una carpeta compartida** - los archivos están, pero el contexto de trabajo (qué se decidió, qué falta, por qué) sigue en el chat de cada uno.

### Sources

- corpus/niveles-adopcion-claude-teams.md.md
- corpus/escenarios.md.md

### Speaker notes

Las tres salidas que cualquier equipo intenta primero, con su falla concreta. La segunda les toca de cerca: en las misiones trabajaron con una cuenta compartida por grupo y vivieron el pisarse, el historial mezclado, el no saber quién tocó qué. Dejar planteado que el problema tiene dos capas: dónde viven los documentos y cómo se registra quién los cambia. La sección siguiente separa qué conocimiento necesita qué solución.

### Presenter feedback

---

# 3. Conocimiento estático y dinámico

**Goal of this section:** Dar el criterio que ordena la clase: el conocimiento estático ya tiene solución en los Projects de los proveedores; el dinámico, donde se plasma el trabajo, sigue abierto.

**Presenter feedback:**

---

## 1. Dos tipos de conocimiento

### Content

- **Estático** - documentos fijos, de poca variabilidad: manuales, protocolos, plantillas, políticas. Se cargan una vez y se consultan muchas.
- **Dinámico** - los documentos donde se plasma el trabajo: borradores, análisis, informes en curso, decisiones. Evolucionan todo el tiempo y los tocan varias manos.

![Un criterio divide el conocimiento por su ritmo de cambio: estático (manuales, plantillas, políticas, protocolos) frente a dinámico (borradores, análisis, informes, decisiones)](images/s3-1-1-conocimiento-estatico-dinamico.svg)
<!-- ascii-source:
              ¿ESTE CONOCIMIENTO CAMBIA?

     casi nunca                    todo el tiempo
         |                               |
      ESTATICO                        DINAMICO
   manuales, plantillas,        borradores, analisis,
   politicas, protocolos        informes, decisiones
         |                               |
   se carga y se consulta       se edita entre varios
-->
<!-- ascii-note:
intent: dar el criterio de partida de la clase: separar conocimiento por su ritmo de cambio
emphasize: la pregunta del tope; las dos ramas al mismo nivel
labels: estático, dinámico, ejemplos por rama, qué se hace con cada uno
-->

### Sources

- corpus/niveles-adopcion-claude-teams.md.md
- corpus/opulens-get-started.md.md

### Speaker notes

Este es el criterio que ordena todo el día. Pedir ejemplos a la sala: el manual de onboarding es estático; el informe que el equipo está escribiendo esta semana es dinámico. Marcar dónde vive el valor: el conocimiento dinámico es el trabajo mismo del equipo, y es el que más duele perder. La clase anterior enseñó que los archivos son la fuente de verdad; hoy la pregunta es qué pasa cuando esa fuente de verdad la editan varios a la vez.

### Presenter feedback

---

## 2. El estático ya está resuelto

### Content

| | Claude Projects | ChatGPT Projects |
|---|---|---|
| Conocimiento común | Archivos + instrucciones del proyecto | Archivos + instrucciones del proyecto |
| Escala | RAG en planes pagos (hasta 10x) | Hasta 40 archivos según plan |
| Compartir | Team/Enterprise: permisos ver / editar | Todos los planes: acceso chat / editar |
| Disponible | Todos los planes (free: 5 proyectos) | Todos los planes |

### Sources

- corpus/claude-projects-docs.web.md
- corpus/chatgpt-projects-docs.web.md

### Speaker notes

Estado 2026, con la documentación oficial en la mano: los dos proveedores resolvieron el conocimiento común estático, y bastante mejor que hace un año. Claude sumó RAG a los proyectos pagos (la búsqueda escala hasta 10 veces el límite de contexto) y permisos de edición en Team y Enterprise. ChatGPT abrió el compartir proyectos a todos los planes en octubre de 2025, con dos niveles de acceso. Para un manual, una plantilla o una política, cualquiera de los dos alcanza: se cargan los archivos, el equipo pregunta, el proyecto responde. La honestidad acá compra la credibilidad para la crítica de la lámina siguiente.

### Presenter feedback

---

## 3. El dinámico sigue abierto

### Content

**En los Projects, los archivos son fuentes que se consultan. El trabajo vivo necesita documentos que se editan.**

- **Sin historial por documento** - un archivo se sube, se borra, se vuelve a subir. Nadie ve qué cambió entre versiones ni quién lo cambió.
- **Sin firma por acción** - las conversaciones tienen autor; las ediciones del conocimiento, no.
- **Los chats se ramifican, no convergen** - en ChatGPT cada uno explora su rama; ningún documento consolida el trabajo de todos.
- **Silo de un proveedor** - lo que se construye en Claude Projects queda en Claude; lo de ChatGPT, en ChatGPT.

### Sources

- corpus/claude-projects-docs.web.md
- corpus/chatgpt-projects-docs.web.md
- corpus/opulens-get-started.md.md

### Speaker notes

La crítica precisa, sin caricatura: los Projects colaboran, pero colaboran sobre fuentes estáticas. La doc de ChatGPT lo dice textual: los chats compartidos se ramifican ("branched, not collaborated on synchronously"); los archivos se suben y se borran enteros. Ninguno de los dos versiona un documento de trabajo con historia de ediciones, autores y posibilidad de volver atrás. Y ambos encierran: un equipo donde la mitad usa Claude y la otra mitad ChatGPT no tiene dónde encontrarse. Los conectores a herramientas externas (GitHub, Notion, Box) intentan cubrir el hueco con sus propias fricciones: GitHub está pensado para código, Notion pide su plan pago, Box está verde. Mencionarlos y seguir; la salida de la clase viene por otro lado.

### Presenter feedback

---

## 4. Los niveles de adopción

### Content

1. **Individual** - cada uno con su IA sobre sus archivos. Donde estaban hasta hoy.
2. **Conocimiento común** - el estático compartido en un Project. Resuelto por los proveedores.
3. **Trabajo colaborativo** - varios editando el conocimiento dinámico. El hueco de la lámina anterior.
4. **A medida** - infraestructura propia de conocimiento para toda la operación.

### Sources

- corpus/niveles-adopcion-claude-teams.md.md
- corpus/escenarios.md.md

### Speaker notes

El mapa de madurez que ordena dónde está cada equipo. Ilustrar con dos escenarios del material de la cátedra: una consultora chica opera en los niveles 1 y 2 (metodología común en un Project, cada consultor con su IA); una logística de 200 personas con documentación que cambia a diario necesita el nivel 4. La clase de hoy trabaja el salto del 2 al 3, que es donde la mayoría de los equipos se traba. Adelantar sin desarrollar: la herramienta que van a usar hoy cubre del 1 al 4.

### Presenter feedback

---

# 4. La forma de trabajar de los equipos de software

**Goal of this section:** Presentar el estándar de trabajo colaborativo sobre documentos (colaboradores, versiones, firmas) como una práctica independiente de cualquier herramienta.

**Presenter feedback:**

---

## 1. El estándar existe hace décadas

### Content

**Los equipos de software resolvieron este problema hace mucho: miles de personas editando los mismos archivos sin pisarse y sin perder nada. La práctica se llama control de versiones.**

- La clase pasada lo definimos al pasar: un repositorio es la carpeta versionada donde vive el código **y su historia**.
- Lo que vamos a hacer hoy: aplicar esa práctica al conocimiento de cualquier equipo, sin código de por medio.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md
- corpus/opulens-get-started.md.md

### Speaker notes

Anclar en lo ya sembrado: la clase pasada, en el bloque de Claude Code, definieron repositorio como carpeta con historia, donde se ve quién cambió qué y se puede volver atrás. Los desarrolladores trabajan así desde los años 70; la herramienta dominante hoy se llama git, y GitHub es un servicio que la aloja. El punto de la sección: la práctica vale para cualquier documento que edite un equipo, y sobrevive a las herramientas. Las tres láminas siguientes la desarman en sus tres conceptos.

### Presenter feedback

---

## 2. Colaboradores

### Content

- **Personas identificadas** con permiso de escritura sobre el conocimiento del equipo. Cada una entra con su propia identidad.
- Lo contrario de la cuenta compartida de las misiones: acá **cada cambio tiene un autor con nombre**.
- Sumar o quitar un colaborador es una decisión explícita del equipo, con registro.

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El concepto más simple de los tres y el que más contrasta con lo que vivieron: en las misiones compartieron una cuenta y todos escribían como la misma persona. Un colaborador es lo opuesto: identidad propia, permiso explícito, autoría visible. La pregunta de control para cualquier herramienta de equipo: ¿puedo saber quién hizo este cambio? Si la respuesta es no, no hay colaboradores; hay una cuenta con muchas manos.

### Presenter feedback

---

## 3. Versiones

### Content

**El historial de Google Docs, que ya usan, aplicado a todo el conocimiento del equipo.**

- **Un solo archivo, muchas versiones** - se acabó `informe_FINAL_v3_AHORA-SI(2).docx`.
- **Cada versión registra** quién cambió, cuándo y qué.
- **Volver atrás es una operación normal**, no un rescate desesperado.

<!-- generate-image: right | capas de un mismo documento apiladas en el tiempo, cada capa con su marca de autor -->

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

El ancla es el historial de versiones de Google Docs: todos lo usaron alguna vez para rescatar un párrafo borrado. Pedir que levanten la mano quienes tienen hoy en su computadora un archivo con "FINAL" y un número en el nombre; siempre son mayoría. Ese archivo es el síntoma de trabajar sin versionado. Lo que Google Docs hace dentro de un documento, el estándar lo hace para todo el conocimiento del equipo: cada cambio queda registrado con autor y momento, cualquier versión se recupera. En la misión van a romper un documento a propósito y traerlo de vuelta.

### Presenter feedback

---

## 4. El conocimiento se comparte a través de las IAs

### Content

- **El colaborador de 2026 es la persona con su asistente.** Cada uno trabaja desde la IA que prefiera.
- **La conversación es descartable; el documento persiste.** El chat de hoy no lo lee nadie mañana; el documento versionado queda para el equipo.
- **La consecuencia práctica:** el conocimiento del equipo tiene que vivir donde todas las IAs puedan leerlo y escribirlo.

![Personas con distintas IAs (Claude, ChatGPT, otra IA) convergen en un mismo conocimiento del equipo: documentos versionados, firmados y compartidos](images/s4-4-1-ias-convergen-conocimiento.svg)
<!-- ascii-source:
   PERSONA A          PERSONA B          PERSONA C
   + Claude           + ChatGPT          + otra IA
      |                  |                  |
      +------------------+------------------+
                         |
              CONOCIMIENTO DEL EQUIPO
             documentos versionados y
                firmados, compartidos
-->
<!-- ascii-note:
intent: mostrar que cada persona trabaja con su IA y todas convergen en el mismo conocimiento
emphasize: la capa de abajo como punto de encuentro; las IAs distintas arriba
labels: personas con IAs distintas, conocimiento del equipo
-->

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

La pieza nueva que ningún manual de git trae: el que edita ya no es solo la persona, es la persona pidiéndoselo a su asistente. En un equipo real conviven cuentas de Claude, de ChatGPT y de lo que venga; obligar a todos a la misma IA es tan realista como obligarlos al mismo teléfono. De ahí el requisito que descalifica a los Projects de los proveedores para este rol: el punto de encuentro tiene que ser neutral. Cerrar la sección: colaboradores, versiones y neutralidad de IA son el estándar. Falta la herramienta.

### Presenter feedback

---

# 5. OpuLens

**Goal of this section:** Presentar OpuLens como implementación del estándar y verlo funcionar en vivo con dos IAs distintas sobre el mismo documento.

**Presenter feedback:**

---

## 1. Un workspace compartido para el equipo

### Content

- **Documentos versionados** - cada cambio es una versión nueva, con autor, momento y resumen. Nada se pierde en silencio.
- **Cross-AI** - el mismo workspace desde Claude, ChatGPT o cualquier IA que hable MCP. Es un conector, como los que ya usan.
- **Cross-device** - computadora, web o teléfono: el mismo estado vivo.
- **La firma** - toda acción exige el nombre real de quien la pide. El historial vale lo que valen sus firmas.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

Presentarlo sin vueltas: OpuLens implementa el estándar de la sección anterior para equipos que trabajan sobre documentos. Técnicamente es un conector MCP, la misma pieza que ya saben enchufar; al conectarlo, cualquier IA ve los documentos del equipo, su historia y sus reglas. Detenerse en la firma, que es el rasgo distintivo: la IA nunca firma como "Claude"; firma con el nombre de la persona que pidió el cambio. Ahí se resuelve lo que en las cuentas compartidas era imposible: saber quién hizo qué aunque todos usen asistentes.

### Presenter feedback

---

## 2. Cómo se trabaja adentro

### Content

1. **Leer antes de editar** - la IA lee el documento y edita sobre la versión que leyó.
2. **Si alguien editó en el medio, hay conflicto, no pisada** - se relee y se reaplica el cambio. Nadie destruye el trabajo de otro sin enterarse.
3. **Cada edición deja un resumen** - "agregué la sección de riesgos", no "update". Los compañeros leen esos resúmenes en el historial.
4. **Todo se recupera** - historial completo por documento; los borrados también quedan registrados y son reversibles.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

La mecánica de trabajo seguro, que es el estándar hecho rutina. El punto 2 es el que diferencia esto de una carpeta compartida: dos personas editando a la vez no se pisan; la segunda recibe un aviso y reaplica sobre lo nuevo. No hace falta que memoricen la mecánica: sus IAs la conocen y la aplican solas. Lo que sí tienen que exigir como usuarios: resúmenes de edición con contenido, porque son lo que el equipo lee para entender qué pasó en la semana.

### Presenter feedback

---

## 3. Sin fricción para empezar

### Content

- **Sin credenciales por persona** - se conecta el workspace del equipo y listo. Nadie carga contraseñas de nadie.
- **Sin costo para el equipo** - no hay plan pago por asiento que frene la adopción.
- **Hoy, acá**: cada grupo va a tener su workspace andando en minutos, con cada integrante desde su propia cuenta.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

El contraste operativo con las alternativas del nivel 3: GitHub pide setup técnico, Notion pide el plan de equipo pago, los Team plans piden asientos. Acá la barrera de entrada es conectar un conector, cosa que hacen desde la clase 1. Esto importa más allá del aula: la adopción de herramientas de equipo muere en la fricción del primer día. Transición a la demo: vamos a verlo.

### Presenter feedback

---

## 4. Demo: dos IAs, un documento

### Content

**Demo en vivo.**

- Un docente edita un documento del workspace desde **Claude**. Otro lo abre desde **ChatGPT**: el cambio está ahí, con firma.
- El segundo edita; el historial muestra los dos autores, cada uno con su resumen.
- Remate: se revierte una edición y el documento vuelve a su estado anterior.

### Sources

- corpus/opulens-get-started.md.md

### Speaker notes

Guion de la demo, tres minutos por paso. Paso 1: Paulo en Claude agrega una línea al documento de demo, firmada. Marco en ChatGPT lo lee sin refrescar nada; la línea está. Paso 2: Marco edita desde ChatGPT; abrir el historial y mostrar las dos firmas con sus resúmenes. Paso 3: pedirle a cualquiera de las dos IAs que revierta la última edición; mostrar que la reversión también queda firmada. Ese tercer paso es el trailer del milestone 3 de la misión. Tener el documento de demo preparado de antemano en el workspace de la cátedra.

### Presenter feedback

---

## 5. Un conector, los cuatro niveles

### Content

| Nivel | Cómo lo cubre |
|---|---|
| 1 - Individual | Tus documentos, con historia que sobrevive a cada chat |
| 2 - Conocimiento común | Los documentos de referencia del equipo, consultables desde cualquier IA |
| 3 - Colaborativo | Varios editando lo mismo, con firmas, conflictos seguros y reversión |
| 4 - A medida | Infraestructura propia del equipo, extensible a pedido |

### Sources

- corpus/opulens-get-started.md.md
- corpus/niveles-adopcion-claude-teams.md.md

### Speaker notes

Cerrar la sección volviendo al mapa de adopción de la sección 3: la misma herramienta acompaña los cuatro niveles, así que el equipo no cambia de infraestructura al madurar. En el nivel 2 conviene ser justos: los Projects de los proveedores también lo cubren, y bien; la diferencia aparece cuando el equipo mezcla IAs o necesita historial. El nivel 4 incluye funcionalidades a medida que se piden en lenguaje natural y un ingeniero implementa. La pregunta de la lámina para llevarse: ¿en qué nivel está tu equipo y qué le falta para el siguiente?

### Presenter feedback

---

# 6. Plugins: el paquete de trabajo

**Goal of this section:** Retomar los plugins de la clase anterior con la lectura de equipo: empaquetar skills y conectores para que otro reutilice un flujo completo.

**Presenter feedback:**

---

## 1. Empaquetar el trabajo de Faro

### Content

- **Ya lo vieron**: un plugin agrupa Skills, conectores, agentes y hooks en una unidad instalable.
- **La lectura de equipo**: es la forma de regalar un flujo completo. Las tres Skills de Faro más sus conectores, en un solo paquete: quien lo instala tiene a Faro andando en minutos.
- **El límite que importa hoy**: los plugins son una pieza de Claude. El compañero que trabaja en ChatGPT no puede instalarlos. Por eso el conocimiento del equipo va en el workspace neutral; el plugin empaqueta la operatoria de quienes usan Claude.

### Sources

- corpus/clase-anterior-cowork-part2-final.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Una lámina sola y con honestidad de ingeniero. Los plugins ya tuvieron su bloque completo la clase pasada (componentes, evaluación, gobernanza); hoy solo cambia el ángulo: pensarlos como el envase del trabajo de Faro para regalárselo a un colega. Y en el mismo movimiento, el límite: el paquete es de Claude y no cruza a ChatGPT, así que en un equipo multi-IA el plugin distribuye la operatoria, y el conocimiento vive en el workspace que todos alcanzan. En la misión no van a armar plugins; van a hacer el movimiento más importante: mudar el conocimiento.

### Presenter feedback

---

# 7. La misión: Faro es de Atlas

**Goal of this section:** Abrir la misión del día: convertir a Faro en un activo del equipo, con el conocimiento en el workspace común y la prueba de que cualquiera puede continuar el trabajo.

**Presenter feedback:**

---

## 1. El encargo del jefe

### Content

- El tablero fue un éxito: el área comercial y el directorio lo quieren también. Y el jefe vio el riesgo antes que ustedes: **"Si te vas de vacaciones, Atlas se queda ciega. Quiero que Faro sea del equipo."**
- **Dos empleados por grupo**: el dueño histórico de Faro (en Claude) y un compañero que se suma **desde ChatGPT**, cada uno con su cuenta. Los demás pueden sumarse con la IA que prefieran.
- El enunciado completo está en el PDF de la misión.

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Presentar la misión como el cierre del arco de Faro: en la parte 1 el pasante se fue y hubo que reconstruir; hoy el equipo se asegura de que eso no pueda pasar de nuevo. Remarcar el diseño de roles: por primera vez en el curso, dos integrantes trabajan con IAs distintas sobre el mismo conocimiento, cada uno con identidad propia. Es la clase entera puesta en práctica.

### Presenter feedback

---

## 2. Los cinco milestones

### Content

1. **El conocimiento se muda** - separar lo estático de lo dinámico y migrar lo dinámico al workspace, firmado.
2. **Entra el equipo** - el segundo empleado se conecta desde su IA y hace su primer aporte con firma.
3. **El incidente** - un saboteador invierte un número del pulso. Detectarlo recalculando, encontrar la edición culpable en el historial, revertir.
4. **El equipo produce** - una empresa por empleado, análisis firmados, el pulso consolidado entre todos.
5. **La prueba de sucesión** - un empleado continúa el trabajo de otro en una sesión limpia, solo con lo que está en el workspace.

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Recorrer el mapa sin resolverlo: cada milestone ejercita una pieza de la clase (estático/dinámico, colaboradores, versiones y reversión, producción firmada, transferencia de conocimiento). Vale la pena vender el milestone 3: el error plantado tiene consecuencias de negocio (el directorio leería que el mercado sube cuando cae) y se caza con una cuenta, no con suerte. Y el 5 es el examen del arco completo: si el compañero puede continuar el trabajo sin preguntar nada, el conocimiento es del equipo. Tiempos: una hora de trabajo, debrief al cierre.

### Presenter feedback

---

## 3. ¿Preguntas?

### Content

- ¿Preguntas?

### Sources

- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Ronda de preguntas antes de largar la hora de trabajo. Recordar dónde está el enunciado y que el checklist de la misión pide una cuenta de ChatGPT por grupo.

### Presenter feedback

---

# Conclusions

## 1. Lo que se llevan

### Content

- **Un criterio** - separar el conocimiento estático (los Projects lo resuelven) del dinámico (necesita versionado, firmas y neutralidad de IA).
- **Un estándar** - colaboradores identificados, documentos versionados, cambios firmados. Las herramientas cambian; la práctica queda.
- **Una prueba de fuego** - si un compañero no puede continuar tu trabajo en una sesión limpia, el conocimiento sigue siendo tuyo y no del equipo.

### Sources

- corpus/opulens-get-started.md.md
- corpus/mission-faro-es-de-atlas.md.md

### Speaker notes

Cierre en tres piezas, de lo conceptual a lo accionable. La primera ordena qué herramienta usar para qué conocimiento. La segunda es la que sobrevive a cualquier cambio de producto: la forma de trabajar de los equipos de software, aplicada al conocimiento. La tercera es el test que pueden correr el lunes en su trabajo: elegir un proceso propio y preguntarse si otro podría retomarlo mañana. Si la respuesta es no, ya saben qué mudar y cómo.

### Presenter feedback

---

# Open questions

- Preparar el workspace de demo de la cátedra (documento inicial + las dos cuentas de los docentes conectadas) antes de la clase.
- Definir si el quiz de apertura estilo Slido de la clase anterior se repite acá o el recap alcanza (hoy el draft va sin quiz).
- Confirmar la mecánica de acceso de los grupos a OpuLens el día de la clase (¿un workspace por grupo? ¿cómo se los entrega?).
- El README del repo todavía describe el plan viejo del Día 5 (Claude Tag, misión de plugins): decidir con Paulo si se actualiza.
- Láminas 3.2 y 3.3 citan capturas de docs con imágenes sin transcribir (stubs pendientes en corpus/claude-projects-docs.web.md y corpus/chatgpt-projects-docs.web.md); re-verificar si alguna captura de pantalla merece entrar como imagen de lámina.

# Cut material

- Claude Tag (plan original del syllabus): fuera del alcance por decisión del presenter (2026-08-24).
- Subagentes como bloque propio (plan original del syllabus): no entra en la estructura acordada; el recap no lo menciona porque la clase anterior tampoco lo dictó como bloque.
- Ejercicios hands-on de Notion/Box del material de junio: los conectores puente quedan solo mencionados (lámina 3.3).
- Misión original del syllabus (empaquetar un plugin y que un compañero lo instale): reemplazada por "Faro es de Atlas"; la idea del paquete sobrevive como concepto en la sección 6.
