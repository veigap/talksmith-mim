---
topic: Claude Cowork, delegar sobre archivos reales, y dónde vive cada pieza de contexto (archivos, Projects, Instructions, Skills, Memory, Subagentes)
language: Español
sources:
  - talk: claude-cowork
    date: 2026-08-11
    contributed: Cowork como herramienta de propósito general, el paso de chatear a delegar, el mapa de piezas apiladas, el rol de los archivos .md, Projects y el cambio automático de modo de lectura, Instructions, las tres formas de crear una Skill con la compuerta de guardar, Subagentes y los cuidados de gobernanza.
  - talk: claude-cowork-part2
    date: 2026-08-11
    contributed: La arquitectura del contexto (Project como límite; archivos, Instructions y Memory como ramas), qué es y cómo se administra Memory, el criterio dato-procedimiento-continuidad y la tabla comparativa de las cuatro piezas.
last_updated: 2026-08-11
---

# Claude Cowork: delegar sobre archivos reales

Cowork es Claude instalado en la computadora, trabajando sobre las carpetas y archivos del usuario. Este archivo cura las piezas y el criterio para ubicar cada una. Los resultados consultables están en [`../artifacts-en-claude/index.md`](../artifacts-en-claude/index.md); las extensiones, en [`../plugins-y-extensiones-de-claude/index.md`](../plugins-y-extensiones-de-claude/index.md); el paso previo (chat con Connectors y Schedule), en [`../chat-de-claude-connectors-y-schedule/index.md`](../chat-de-claude-connectors-y-schedule/index.md).

## Qué es y qué cambia

Anthropic lo posiciona como «Claude Code para el resto de tu trabajo», construido sobre las mismas bases que Claude Code y presentado como research preview para usuarios pagos. Analistas de la industria lo llamaron «el nuevo Excel», la habilidad base del trabajo de oficina para los próximos años; esa etiqueta es de un ensayo de analista y no de Anthropic, así que conviene atribuirla ahí.

La barrera de entrada es cero en el sentido literal: se opera en español y no hace falta escribir código.

**Lo que cambia es el rol.** Contraste completo en [`../que-es-un-agente-y-niveles-de-autonomia/index.md`](../que-es-un-agente-y-niveles-de-autonomia/index.md): un mensaje por vez contra describir un resultado; texto en la ventana contra archivos en el disco; hacer cada paso contra revisar el plan y corregir el rumbo.

## El mapa: piezas que se apilan

Cada bloque resuelve un problema conocido y se apila sobre el anterior; cada tarea usa solo los que necesita.

| Pieza | El problema que resuelve |
|---|---|
| El chat | «respondía solo de memoria» |
| Conectores | «quiero información real y que actúe» |
| Schedule | «quiero que corra solo» |
| **Cowork: carpetas** | «quiero que trabaje sobre mis archivos» |
| **Archivos `.md`** | «quiero que la IA entienda mi material» |
| **Projects** | «agrupar el trabajo de un tema» |
| **Instructions** | «no quiero repetir el contexto» |
| **Skills** | «no quiero repetir la tarea» |
| **Subagentes** | «quiero delegar en paralelo» |

## Archivos `.md`: el formato de trabajo

Delegar un resultado significa que el agente trabaja sobre la carpeta: lee el material que hay ahí y escribe ahí mismo sus entregables y sus notas. Lo que hay en una carpeta de trabajo es casi siempre conocimiento e instrucciones, y ese material necesita un formato pensado para que lo lea la máquina. Las aplicaciones de notas están hechas para lectura humana.

Un `.md` es texto plano más unas pocas marcas de estructura (`#` para títulos, `-` para listas, `**negrita**`, `|` para tablas). Se escribe y se lee con cualquier editor, sin formato propietario, y el modelo lo lee de forma nativa porque está entrenado sobre enormes volúmenes de Markdown. Puede llevar arriba una metadata en YAML que declara qué es el archivo y cuándo usarlo, que es exactamente el mecanismo de una Skill.

**Iterar en `.md`, exportar al final.** El trabajo con la IA son muchas vueltas sobre el mismo archivo, y el `.md` es el formato donde cada vuelta sale barata: la IA reescribe el archivo entero sin romper nada porque ve la estructura directa, mientras que en `.docx` o `.xlsx` cada vuelta atraviesa capas de formato y se degrada. El entregable se genera una sola vez, al final, en el formato que pida el destinatario.

**Patrón emparentado, el «LLM wiki» de Andrej Karpathy**: guardar el conocimiento propio en archivos Markdown estructurados que el modelo consulta directo, sin base de datos ni embeddings, con una estructura interna consistente por archivo (título, resumen de una línea, tags, contenido) y un agente como interfaz de consulta. Buenas prácticas que documenta la fuente: resúmenes de una línea (el modelo los lee para decidir relevancia antes de abrir el archivo), terminología consistente, notas enlazadas entre sí, notas cortas y enfocadas (diez notas de mil palabras rinden más que una de diez mil) y una carpeta `inbox/` para captura rápida que después se tría. Advertencia de procedencia: el texto capturado es un post de MindStudio que **recoge** la propuesta de Karpathy sin citarlo ni enlazarlo, y cierra con una promoción de su propio producto; la atribución a Karpathy no está documentada en la fuente.

## Projects

Un Project es un espacio de trabajo autocontenido: **carpeta propia, memoria e instrucciones**. Tres capas persistentes (Instructions, base de conocimiento y chats). Los chats de un Project no comparten contexto entre sí, solo la base de conocimiento. Los Projects de Cowork son locales al escritorio y no tienen sincronización en la nube.

La carpeta se concede con el explorador del sistema, y lo concedido define el alcance: dentro de esas carpetas el agente puede leer, crear y modificar archivos con sus herramientas de archivo.

### ¿Los lee todos?

Dos modos, y el cambio entre ellos es automático:

- **Pocos archivos.** Claude los lee completos, todos, en cada pregunta. Máxima precisión, a costa de ocupar la ventana de contexto entera en cada vuelta.
- **Muchos archivos.** Cuando el conocimiento del Project se acerca al límite de la ventana de contexto, Claude cambia solo de estrategia: busca y trae los fragmentos que hacen falta. La documentación de Anthropic dice que eso multiplica por 10 la capacidad del Project, que la activación es automática y sin configuración, y que la exactitud de las respuestas se mantiene. No hay umbral numérico documentado.
- **Trabajar sobre los archivos.** Consultarlos no alcanza: Claude abre, modifica y guarda dentro de la carpeta concedida.

**Tres reglas prácticas de los presentadores**, no documentadas por Anthropic: subir lo que importa (el relleno «por las dudas» empeora las respuestas), poner nombres de archivo que digan qué hay adentro, y convertir los PDF escaneados antes de subirlos, porque sin capa de texto son imágenes vacías.

## Instructions: el contrato de trabajo

Reglas en lenguaje natural que aplican a todo el Project. Se escriben una vez y valen para todos los chats. Viven en el panel de contexto del Project, en la interfaz, y no son un archivo que se edite a mano. Conviene que sean cortas y claras, y es el lugar de las reglas no negociables.

Tres cosas que una Instruction fija bien:

- **Formato**: cómo se presenta el resultado («informes en español, con resumen ejecutivo al inicio»).
- **Criterio**: qué condición tiene que poder verificarse («toda cifra lleva fuente y fecha»).
- **Límites**: qué no está permitido («no usar datos de clientes ni información bajo NDA»).

Ejemplo completo, con la forma que funciona (rol, destinatario, reglas con viñeta y una regla de oro):

```text
Sos el asistente de informes del equipo comercial.
Preparás el informe mensual para colegas NO técnicos (incluido el jefe),
que se lee en 5 minutos antes de la reunión de cierre de mes.

· Regiones que cubrís: Norte, Centro y Sur.
· Escribís en español, claro y breve, sin jerga.
  Si usás un término técnico, lo explicás en una línea.
· Trabajás con las notas que están en la carpeta notas/.
· REGLA DE ORO: toda cifra lleva su fuente y su fecha.
  NUNCA publicás un número sin decir de dónde salió.
  Si el dato no está en las notas, lo aclarás en el informe.
```

## Memory

Memory es el contexto útil que Claude aprende de las tareas de un mismo Project y recupera en tareas futuras. La documentación de Cowork confirma que está habilitada en Projects, con **alcance por Project**: lo aprendido en uno no se transfiere a otros.

- **De dónde sale:** de lo conversado y corregido en trabajos anteriores. Claude genera las entradas mientras conversa, y las lee, escribe y actualiza sobre la marcha.
- **Qué no es:** ni el historial completo del chat, ni un archivo auditable.
- **Para qué sirve:** preferencias («el equipo prefiere tablas ejecutivas y trabaja en dólares») y contexto reciente («la revisión de julio quedó inconclusa por falta de datos de Brasil»), para que la tarea nueva retome esos puntos sin que nadie los repita.

**Cómo se administra:**

1. Claude incorpora contexto de las tareas del Project y puede usarlo en tareas futuras.
2. Se corrige por prompt: «recordá que el informe usa una tabla ejecutiva» agrega o corrige una preferencia, y el cambio se aplica a la conversación siguiente.
3. En Settings > Memory se ve lo recordado, y se puede editar, borrar, pausar o reiniciar. Pausar conserva lo existente y deja de usarlo y de crear entradas nuevas; reiniciar elimina las memorias de forma permanente, incluidas las de Projects.
4. Lo estable se promueve: una regla obligatoria pasa a Instructions o a un archivo. Contraseñas y datos sensibles quedan fuera de Memory.

## El criterio para ubicar cada pieza de contexto

El Project es el límite («¿dónde vale este contexto?»). Adentro, tres preguntas resuelven casi todo:

| Tipo de contexto | Dónde va | Por qué |
|---|---|---|
| **Datos** | Archivo | Evidencia verificable, con fecha y origen |
| **Procedimiento** | Instruction o Skill | Regla estable o proceso invocable |
| **Continuidad** | Memory | Preferencias y contexto aprendido dentro del Project |

Comparación completa:

| | **Archivos** | **Instructions** | **Skills** | **Memory** |
|---|---|---|---|---|
| **Para qué sirve** | Guardar evidencia y datos | Fijar una regla estable | Ejecutar un proceso reutilizable | Dar continuidad al trabajo |
| **Usalo cuando** | Hay que citar, revisar o auditar | Debe aplicarse en cada tarea | El equipo invoca pasos repetibles | Una tarea futura necesita contexto aprendido |
| **No lo uses para** | Definir cómo debe trabajar Claude | Guardar datos o fuentes | Una regla simple siempre activa | Evidencia, reglas obligatorias o datos sensibles |

El problema que este criterio evita: una regla acordada dentro de un chat queda enterrada en el historial, y de ahí salen la repetición (volver a explicar lo acordado), la inconsistencia (cada entrega con formato distinto) y la búsqueda (revolver el historial para encontrar la regla original).

## Skills

> Todo lo que le explicás a Claude más de una vez es una Skill que deberías escribir una vez.

Una Skill es un instructivo escrito: una tarea explicada en pasos, guardada en un archivo, en español y no en código. Se enseña una vez y después la tarea sale siempre igual, con los mismos pasos y el mismo formato de salida. **Un trabajo por Skill**: si al describirla aparece un «y además», son dos Skills. Vive en la lista de Habilidades y está a mano en cualquier chat, no dentro de uno.

**Cómo se usa una vez guardada:**

- **Explícita:** se tipea `/` en el chat y se elige la Skill como comando.
- **Automática:** se pide la tarea en español y Claude reconoce que el pedido coincide con la **descripción** de la Skill. Por eso la descripción importa tanto: es lo que decide si se dispara sin que nadie la nombre. Este mecanismo de activación semántica está documentado en material interno y sigue pendiente de verificación contra fuente oficial.

**Tres formas de crearla:**

1. **Desde el panel.** Configuración → Habilidades → Agregar. Dos entradas crean una Skill nueva («Crear con Claude», en un ida y vuelta de chat, y escribir las instrucciones directo en la interfaz). Una cuarta entrada importa un ZIP con una Skill existente.
2. **Desde el prompt.** Se abre un chat y se describe lo que se quiere. Claude pregunta por el proceso, y hay que contarlo con el detalle que necesitaría alguien capaz que nunca hizo esa tarea. También pregunta por los casos de uso y por cómo se reconoce un buen resultado. En la misma conversación se suben plantillas, ejemplos de trabajos anteriores, guías de estilo y archivos de datos. Claude escribe el `SKILL.md`, ordena los materiales y genera el código de las operaciones descritas.
3. **Grabando la pantalla.** Se hace la tarea narrándola en voz alta y Claude mira la grabación y propone la Skill (nueva, o actualización de una existente). Captura pantalla, clics, tipeo y voz, hasta unos 10 minutos. Es el camino con la barrera más baja, útil para la tarea que uno hace de memoria y le costaría escribir en pasos. Disponible en planes Pro, Max y Team, en Cowork en Claude para Mac. **Cuidado:** no tipear contraseñas ni información sensible mientras corre la grabación. Ninguna fuente oficial dice qué pasa con la grabación después (retención, uso para entrenamiento).

**La compuerta común, donde se traba todo el mundo:** guardar y habilitar la Skill en la lista de Habilidades. Frenar ahí es la razón número uno de que una Skill «no funcione». Para probarla se pide una tarea que debería resolver; si se activó, aparece «Usando [nombre de la Skill]» en el razonamiento.

## Subagentes

Un **subagente** es un asistente aislado con ventana de contexto propia, sus instrucciones y sus herramientas, que devuelve **un resumen** y no la transcripción.

Ejemplo canónico: ocho propuestas de proveedores, un subagente por propuesta, los ocho corriendo en paralelo, y el agente principal armando la tabla comparativa final.

En Cowork corren por debajo, varios en paralelo, y **no se configuran a mano**: los coordina Claude según la tarea y no hay panel de subagentes. Lo que sí está en manos del usuario es pedir el trabajo en partes separables («compará estas ocho propuestas»), que es lo que habilita el paralelo.

**Para tener un subagente propio** el camino es otro. Un subagente es un archivo Markdown con encabezado YAML de cuatro campos (`name`, `description`, `tools`, `model`, de los cuales solo los dos primeros son obligatorios) y las instrucciones en prosa debajo. La `description` es el disparador: es lo único que decide cuándo Claude delega en él. Y como los archivos de una sesión de Cowork no le sobreviven, para que persista hay que empaquetarlo en un **plugin** (manifiesto `plugin.json` más una carpeta `agents/`).

```markdown
---
name: revisor-de-informes
description: Revisa un informe y marca cifras sin fuente. Usar cuando pidan una revisión.
tools: Read, Grep, Glob
model: sonnet
---

Sos un revisor de informes. Para cada problema: nombrá la cifra,
mostrá dónde está y proponé la corrección.
```

Nadie escribe esto a mano: se le pide a Claude que lo escriba y se revisa que la `description` diga bien cuándo usarlo.

**Procedencia:** la anatomía y las rutas de configuración (`/agents`, `.claude/agents/`) están documentadas para **Claude Code**, no para Cowork, y esa configuración manual no está expuesta en Cowork. La documentación de Cowork sí confirma que un plugin puede aportar subagentes.

## Cuidados de gobernanza

- **Toda salida es un borrador.** Cifras, citas y afirmaciones se verifican contra la fuente.
- **Nada de datos de clientes, financieros, información personal ni material bajo NDA.** La actividad de Cowork **no queda registrada en la Compliance API**; existe registro vía OpenTelemetry solo en planes Team y Enterprise, y los eventos se exportan únicamente si un administrador configura un endpoint OTLP. Por defecto no se registra nada.
- **Capas de guardarraíles:** permisos de carpeta, luego reglas en Instructions, luego solo conectores verificados, y revisión humana al final.

## Imágenes

- `talks/claude-cowork/images/s1-2-1-chat-vs-agente.svg`. Chatear contra delegar.
- `talks/claude-cowork/images/s1-3-1-mapa-piezas-apiladas.svg`. El mapa de piezas apiladas de las dos clases.
- `talks/claude-cowork/images/s2-2-1-md-texto-vs-render.svg`. El mismo `.md` como texto plano y ya formateado.
- `talks/claude-cowork/images/s2-3-1-iteracion-en-md.svg`. Una entrada, muchas vueltas, una entrega.
- `talks/claude-cowork/images/s4-2-1-dos-formas-de-usar-skill.svg`. Invocación explícita y automática.
- `talks/claude-cowork/images/s4-4-1-crear-skill-desde-el-panel.svg`. Las cuatro entradas del menú Agregar y la compuerta de guardar.
- `talks/claude-cowork/images/s4-6-1-flujo-grabar-skill.svg`. Los cuatro pasos de una Skill grabada.
- `talks/claude-cowork/images/s5-1-1-subagentes-fanout.svg`. Reparto en paralelo y resumen combinado.
- `talks/claude-cowork/images/cowork.png`, `context.png`, `instructions.png`. Capturas de la aplicación (toggle Chat/Cowork, panel de contexto, panel de Instructions).
- `talks/claude-cowork-part2/images/s2-2-1-project-tres-componentes.png`. El Project como límite de archivos, Instructions y Memory.
- `talks/claude-cowork-part2/images/s2-9-1-criterio-ubicar-contexto.png`. Dato, procedimiento o continuidad.
- `talks/claude-cowork-part2/images/memory-demo.gif`. Administración de Memory en la interfaz.
- `talks/claude-cowork-part2/images/archivo-md-fuente-verdad.png`, `instructions-contrato.png`, `memoria-continuidad.png`. Asides de las tres piezas.

## References

- [`../../talks/claude-cowork/final.md`](../../talks/claude-cowork/final.md). Deck completo, con la fuente oficial citada lámina por lámina y las decisiones de diseño registradas.
- [`../../talks/claude-cowork-part2/final.md`](../../talks/claude-cowork-part2/final.md). Sección 2, arquitectura del contexto y comparación de las cuatro piezas.
- [`../../talks/claude-cowork-part2/research/corpus/memory-projects-cowork.web.md`](../../talks/claude-cowork-part2/research/corpus/memory-projects-cowork.web.md). Memory habilitada por Project, alcance y localidad.
- [`../../talks/claude-cowork-part2/research/corpus/claude-chat-memory.web.md`](../../talks/claude-cowork-part2/research/corpus/claude-chat-memory.web.md). Cómo se crean, editan, pausan y reinician las entradas de Memory.
- [`../../talks/intro-curso-mim/research/corpus/karpathy-llm-wiki-mindstudio.web.md`](../../talks/intro-curso-mim/research/corpus/karpathy-llm-wiki-mindstudio.web.md). El patrón LLM wiki, con la advertencia de atribución y la plantilla de nota.
- Anthropic Support, *Retrieval augmented generation (RAG) for projects*: https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects
- Anthropic Support, *How to create custom skills*: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Anthropic, *How to create a skill with Claude through conversation*: https://claude.com/resources/tutorials/how-to-create-a-skill-with-claude-through-conversation
- Anthropic Support, *Use Claude Cowork safely*: https://support.claude.com/en/articles/13364135-use-claude-cowork-safely
- Claude Code docs, *Create custom subagents* y *Create plugins*: https://code.claude.com/docs/en/sub-agents · https://code.claude.com/docs/en/plugins
