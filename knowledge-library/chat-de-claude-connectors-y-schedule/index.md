---
topic: El chat de IA extendido, superficies de Claude, context augmentation, búsqueda web, Connectors, Claude in Chrome y tareas programadas
language: Español
sources:
  - talk: claude-desktop-chat
    date: 2026-08-11
    contributed: Quién es Anthropic y las cuatro superficies de Claude, el concepto de context augmentation con sus dos palancas, la búsqueda web y su regla de uso, la familia de Connectors (curados contra externos, directorio, autorización, alta por MCP), Claude in Chrome y sus casos de gestión, y Schedule con la pregunta de dónde corre.
last_updated: 2026-08-11
---

# El chat de Claude extendido: Connectors y tareas programadas

Cómo se lleva un chat de uso diario desde «responde de memoria» hasta «consulta fuentes reales, ejecuta acciones y trabaja solo con una cadencia fija». El paso siguiente, cuando el agente baja a la computadora y trabaja sobre archivos, está en [`../claude-cowork/index.md`](../claude-cowork/index.md).

## Quién es Anthropic

- Empresa de IA fundada en enero de 2021 en San Francisco por siete ex empleados de OpenAI, entre ellos Dario y Daniela Amodei. Creadora de Claude.
- Se define como empresa de investigación y seguridad de IA, y presenta el foco en seguridad como su diferencial frente a otros laboratorios.
- Es una **Public Benefit Corporation**, con mandato de balancear ganancias y misión. Entre sus inversores figuran Google y Amazon.
- Elementos propios que suele nombrar: Constitutional AI, trabajo en interpretabilidad y alineación, Acceptable Use Policy y Responsible Scaling Policy.

Las URLs de Constitutional AI, RSP y AUP quedaron pendientes de re-verificación en la última ronda del Talk de origen.

## Las cuatro superficies de Claude

| Superficie | Qué es | Para quién |
|---|---|---|
| **Chat / Web** (claude.ai) | El asistente conversacional de uso diario, en el navegador | Todos |
| **Claude Code** | Agente en la terminal, coding de punta a punta | Perfiles técnicos |
| **Claude Cowork** | Claude instalado en la computadora, trabajo multipaso sobre carpetas y archivos reales | Quien no programa |
| **Claude Design** | Prototipos, mockups y slides a partir de una idea (research preview, abril de 2026) | Quien no tiene formación de diseño |

Las cuatro corren sobre los mismos modelos. Cowork y Claude Code comparten además la misma base técnica: Anthropic describe a Cowork como construido «sobre las mismas bases que Claude Code», con el mismo motor de agente por debajo.

La app de escritorio y el chat del navegador son el mismo producto: mismo modelo, misma cuenta, conversación sincronizada. Las diferencias aparecen en la periferia, no en la pestaña Chat: lo que la app de escritorio alcanza en la computadora y la pestaña Cowork que trae al lado.

## Context augmentation: el concepto que ordena todo

De fábrica el chat responde desde su **memoria de entrenamiento**, una foto congelada hasta la fecha de corte. De ahí sus dos límites conocidos: información vieja (lo posterior al corte no existe) y alucinación (inventa con confianza).

**In-context learning:** el modelo adapta su comportamiento con lo que ve en el prompt, sin que se actualicen sus pesos ni se lo reentrene. Enriquecer ese contexto es la única palanca disponible, y hay dos formas de hacerlo:

1. **Buscar en la web.** El chat consulta información actual y cita sus fuentes. Es la más universal y viene integrada en casi todos los chats.
2. **Conectar el chat a los sistemas del usuario.** Mail, calendario, documentos, sistemas internos. Además de traer información, ejecuta acciones.

La mecánica interna de por qué el prompt es la única palanca está en [`../como-genera-texto-un-llm/index.md`](../como-genera-texto-un-llm/index.md).

## Búsqueda web

Viene activada o activable en Claude, ChatGPT y Gemini. Para una misma pregunta hay dos modos de responder, y quien pregunta decide cuál. El indicador de búsqueda y las fuentes citadas marcan el punto de verificación.

**Regla práctica:** si la respuesta pudo cambiar desde el entrenamiento, la búsqueda es obligatoria. Precios, noticias, versiones, papers, normativa.

La documentación de Anthropic lo enmarca así: la búsqueda amplía el conocimiento de Claude con datos en tiempo real y cada respuesta incluye citas para verificar las fuentes.

## Connectors

**Connector** es una extensión que conecta el chat a un sistema externo: mail, calendario, documentos, sistemas internos. El concepto vale igual en ChatGPT, Gemini y Claude. Se activa desde la biblioteca de Connectors y la mayoría requiere autenticación.

**Un Connector no es pasivo.** Además de traer información expone **acciones**, así que la IA hace. Estado de verificación por acción, tal como quedó en el Talk de origen:

- **Dejar un borrador de mail en Gmail**: verificado.
- **Agendar un evento en Calendar**: verificado de primera mano por el presentador (2026-07-09).
- **Abrir un ticket (Jira, ServiceNow) o mandar un mensaje de Slack**: capacidad del ecosistema documentada, sin conector puntual probado. No prometer demo en vivo sin chequear antes.

Cuidado con las autorizaciones y los permisos: un mail enviado sin revisión humana puede generar muchos problemas.

### Dos familias

| | Out of the box | Externos |
|---|---|---|
| Quién los prepara | Vienen listos con el producto | Los conecta el equipo |
| Ejemplos | Búsqueda web, Claude in Chrome, Gmail, Calendar, Drive | CRM, ERP, base interna, servicio de un tercero |
| Cómo se activan | Biblioteca de Connectors | Protocolo MCP |
| Curación | Revisados por Anthropic antes de entrar al directorio oficial | **Sin curación.** La documentación oficial los describe como servicios «no verificados por Anthropic» |

De ahí el criterio de confianza: autorizar un Connector externo le da acceso a los datos del usuario, así que conviene reservarlo para servicios confiables.

El **directorio oficial** lista los conectores listos para usar, incluidos proveedores de datos sectoriales, por ejemplo un proveedor de noticias financieras. El flujo básico es buscar el servicio, conectar y autorizar, igual que conectar una cuenta de correo a una aplicación nueva. Para dar de alta un conector propio hace falta la URL del servidor MCP y, si el servicio lo pide, sus credenciales: quien monta el servidor es el equipo técnico y quien lo agrega y lo usa puede ser cualquiera.

Estándar, cronología y directorios de servidores publicados: [`../mcp-y-estandares-abiertos/index.md`](../mcp-y-estandares-abiertos/index.md).

## Claude in Chrome

Extensión de Chrome que abre un panel al costado de la página y ve lo mismo que ve el usuario. Trabaja **dentro de la sesión del navegador ya iniciada**, en los sitios donde el usuario ya está identificado, y por eso entra a sistemas web que no tienen API ni exportación. Navega, hace clic, completa formularios y encadena pasos entre pestañas. Trae conocimiento incorporado de Slack, Google Calendar, Gmail, Google Docs y GitHub. Se habilita desde la biblioteca de Connectors en Claude Desktop.

Disponibilidad según la documentación oficial: planes pagos (Pro, Max, Team, Enterprise) y solo en Chrome de escritorio.

**Dónde rinde**, con el patrón común de los cuatro casos (un sitio web sin exportación ni integración, más una tarea repetitiva sobre esa misma pantalla):

- Cargar en un sistema web lo que llegó por mail o en una planilla, campo por campo.
- Comparar proveedores abiertos en varias pestañas y consolidarlos en un cuadro.
- Leer un hilo de correo, agendar la reunión y dejar la respuesta escrita.
- Relevar un portal que no exporta (listados de precios, licitaciones, estados de pedido) y volcarlo a una tabla.

**Riesgo declarado por el proveedor:** la inyección de prompts es el riesgo principal de las IAs que navegan. Anthropic aplica clasificadores sobre el contenido entrante y sobre cada acción, y aun así documenta que «las chances de un ataque siguen siendo distintas de cero». Recomienda sitios confiables, un perfil de navegador separado y revisar las acciones propuestas. Desarrollo del tema en [`../amenazas-era-agentes/index.md`](../amenazas-era-agentes/index.md).

## Schedule

**Schedule** es describir un trabajo una vez y fijarle una cadencia, para que el prompt se ejecute solo sin volver a pedirlo. Ejemplo: «todos los días a las 8:00, resumí mi inbox, lo urgente arriba». Existe en ChatGPT (tasks) y en Claude, y se crea desde la misma conversación: se describe el trabajo, se elige la cadencia y se guarda.

El ciclo completo se apoya en los Connectors: el disparador de calendario ejecuta la tarea, la tarea consulta mail, web o calendario y deja el resultado listo.

### La pregunta antes de confiarle algo: ¿dónde corre?

| Local | Nube |
|---|---|
| Necesita la computadora prendida y la aplicación abierta | Corre sin dispositivo online (beta desde el 7 de julio de 2026, rollout gradual empezando por Max) |
| Si la máquina está apagada o suspendida, la corrida puede perderse | |
| Cuidado con las laptops que se suspenden solas | **Excepción:** una tarea que necesita archivos o aplicaciones locales corre local igual |

La documentación de Anthropic lo dice así: las tareas programadas corren según su cadencia incluso con la computadora dormida o la aplicación cerrada, y «si una tarea programada requiere archivos o aplicaciones locales, solo va a correr localmente».

Fechas y versiones de este bloque son de un punto en el tiempo (julio de 2026) y conviene re-verificarlas contra la documentación oficial antes de presentar.

## Lo que se puede hacer con esto en una semana

Activar la búsqueda, conectar el mail y la agenda, y dejar programado un trabajo recurrente. Alcanza con configurar la cuenta que ya está en uso, sin instalar nada ni escribir código. Y una regla que no se negocia: **ninguna acción que importe se ejecuta sin aprobación humana.**

## Imágenes

- `talks/claude-desktop-chat/images/s1-4-1-cuatro-herramientas.svg`. Las cuatro superficies sobre una base de modelos compartida.
- `talks/claude-desktop-chat/images/s2-1-1-chat-de-memoria.svg`. El chat de fábrica y lo que no ve.
- `talks/claude-desktop-chat/images/s3-1-1-dos-modos-respuesta.svg`. La misma pregunta de memoria o con búsqueda.
- `talks/claude-desktop-chat/images/s4-1-1-chat-aislado-vs-connector.svg`. Chat aislado contra chat conectado.
- `talks/claude-desktop-chat/images/s4-2-1-connector-leer-y-actuar.svg`. Las dos direcciones de un Connector.
- `talks/claude-desktop-chat/images/s4-3-1-connectors-dos-familias.svg`. Curados contra externos.
- `talks/claude-desktop-chat/images/s5-1-1-panel-claude-in-chrome.svg`. El panel lateral sobre la página abierta.
- `talks/claude-desktop-chat/images/s5-2-1-cuando-sirve-chrome.svg`. El patrón común de los casos de uso.
- `talks/claude-desktop-chat/images/s6-1-1-ciclo-schedule.svg`. Disparador, tarea, Connectors y entrega.
- `talks/claude-desktop-chat/images/s6-3-1-schedule-local-o-nube.svg`. La bifurcación local contra nube.
- Capturas de pantalla: `talks/claude-desktop-chat/images/chat-home.png`, `websearch.png`, `connectors_directory.png`, `connector_browser.png`, `custom-connector.png`, `schedule.png`.

## References

- [`../../talks/claude-desktop-chat/final.md`](../../talks/claude-desktop-chat/final.md). Deck completo con las fuentes oficiales citadas lámina por lámina y el registro de qué quedó verificado y qué no.
- Anthropic Support, *Enabling and using web search*: https://support.claude.com/en/articles/10684626-enabling-and-using-web-search
- Anthropic Support, *Use connectors to extend Claude's capabilities*: https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities
- Anthropic Support, *Getting started with custom connectors using remote MCP*: https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp
- Anthropic Support, *Get started with Claude in Chrome* y *Use Claude in Chrome safely*: https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome · https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely
- Anthropic Support, *Schedule recurring tasks in Claude Cowork*: https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
