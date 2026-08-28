---
topic: Plugins y extensiones de Claude, qué empaqueta un plugin, cómo evaluarlo antes de instalarlo y cómo se administran en una organización
language: Español
sources:
  - talk: claude-cowork-part2
    date: 2026-08-11
    contributed: Los cuatro componentes de un plugin con la pregunta práctica que responde cada uno, el criterio de elección por trabajo concreto, la revisión previa a instalar, las cuatro políticas de administración por organización, los once plugins oficiales de Anthropic y el estado del directorio.
  - talk: ia-para-equipos
    date: 2026-08-28
    contributed: La lectura de equipo del plugin (un conjunto de conectores y skills que replican una forma de trabajar), el ejemplo completo de ventas con tres skills encadenadas, y el límite cross-AI (los plugins no cruzan de proveedor; el conocimiento del equipo va al workspace neutral).
last_updated: 2026-08-28
---

# Plugins y extensiones de Claude

Un plugin es un paquete que extiende lo que Claude puede hacer, instalable en un paso. El directorio oficial lo formula así: *«Plugins bundle multiple MCPs, skills, and tools into a single download.»* Disponible en Cowork y en Code; **no se usan en Chat**.

## Qué empaqueta

| Componente | Pregunta práctica | Ejemplo |
|---|---|---|
| **Skill** | ¿Cómo se hace el trabajo? | Preparar un brief comercial |
| **Connector** (servidor MCP) | ¿Dónde están los datos? | Drive, Slack o el CRM |
| **Agente** (subagente) | ¿Quién toma una parte? | Revisar fuentes o formato |
| **Hook** | ¿Qué corre solo y cuándo? | Un control al cerrar la sesión |

Los componentes son archivos, así que un plugin es fácil de construir, editar y compartir. Después de instalarlo se pueden habilitar o deshabilitar sus componentes uno por uno. Si incluye un conector que necesita autenticación, la pide al instalar.

**Instalación:** Customize → Plugins → Browse plugins. El marketplace por defecto es el catálogo oficial de Anthropic y se pueden agregar otros por URL, o subir un plugin desde archivo. Límites documentados: 200 MB por paquete, 5.000 archivos por plugin y 25 marketplaces.

**Disponibilidad:** todos los planes pagos (Pro, Max, Team, Enterprise). Los plugins se guardan localmente en la máquina.

## Cómo elegir uno

Por trabajo concreto, no por catálogo. Tres cosas tienen que estar claras antes de mirar la lista:

- **Tarea repetida** que ya existe, por ejemplo preparar la reunión comercial de cada semana.
- **Fuentes identificadas**, por ejemplo el CRM y el canal de Slack del equipo.
- **Entrega definida**, por ejemplo un brief de una página con fuente y fecha por afirmación.

## Revisar antes de instalar

- **Origen:** quién mantiene el plugin.
- **Accesos:** qué datos puede leer o modificar.
- **Componentes:** qué Skills, conectores, agentes y hooks activa.
- **Distribución:** quién decide su uso dentro de la organización.

Riesgos declarados por las fuentes oficiales, que valen como criterio de compra y de seguridad:

- Un plugin puede incluir **servidores MCP locales que corren en la computadora con los mismos permisos que cualquier otro programa** que la persona ejecute. La recomendación oficial es instalar plugins de fuentes confiables.
- El directorio mezcla plugins de Anthropic, de terceros con nombre propio y de la comunidad. La revisión automática es básica: solo los que tienen la insignia **Anthropic Verified** pasaron por una revisión adicional de calidad y seguridad. La advertencia del propio directorio: *«Community plugins may install unverified, third party software that could be malicious or result in unintended behavior.»* Cada plugin publica enlaces para revisar su contenido antes de instalar.
- Los conectores llegan a los servicios externos a través de la infraestructura cloud de Anthropic.

## Administración en una organización

Los propietarios de planes Team y Enterprise pueden distribuir un catálogo curado y controlar exactamente qué ve cada miembro. Cuatro políticas por plugin:

| Política del administrador | Efecto para el miembro |
|---|---|
| Instalado por defecto | Lo tiene desde el inicio y puede desinstalarlo |
| Disponible | Lo instala si lo necesita |
| No disponible | No lo ve en el catálogo |
| Obligatorio | Se instala solo y no puede removerlo |

En Enterprise el acceso se puede ajustar por grupo, y gana la configuración más permisiva. Los miembros no pueden editar los plugins administrados por la organización, lo que evita cambios en conflicto sobre herramientas compartidas.

## Los once plugins oficiales de Anthropic para Cowork

Open source, uno por rol (2026):

| Plugin | Qué resuelve |
|---|---|
| Productivity | Tareas, calendario y flujo diario |
| Enterprise search | Buscar en las herramientas y la documentación de la empresa |
| Sales | Investigar prospectos y preparar oportunidades |
| Finance | Analizar estados financieros y construir modelos |
| Data | Consultar, visualizar e interpretar datos |
| Legal | Revisar documentos y marcar riesgos |
| Marketing | Redactar contenido y planificar campañas |
| Customer support | Clasificar casos y redactar respuestas |
| Product management | Escribir specs y priorizar roadmaps |
| Biology research | Buscar literatura y planificar experimentos |
| Plugin Create / Customize | Construir y modificar plugins propios |

**Por dónde empezar** con un público de gestión: Sales, Finance, Marketing, Legal y Productivity.

El directorio completo (claude.com/plugins) supera los cien plugins, con fuerte sesgo hacia desarrollo de software. Los plugins de negocio para Cowork son los once de la lista.

## Para qué más sirve un plugin

Además de extender capacidades, es el mecanismo de **persistencia**: los archivos de una sesión de Cowork no le sobreviven, y empaquetar un subagente o una Skill en un plugin los deja instalados y disponibles siempre. Ver [`../claude-cowork/index.md`](../claude-cowork/index.md).

## Imágenes

- `talks/claude-cowork-part2/images/s4-1-1-plugin-cuatro-componentes.png`. El plugin como paquete de Skills, conectores, agentes y hooks.

## References

- [`../../talks/claude-cowork-part2/final.md`](../../talks/claude-cowork-part2/final.md). Sección 4 completa.
- [`../../talks/claude-cowork-part2/research/corpus/cowork-plugins-guide.web.md`](../../talks/claude-cowork-part2/research/corpus/cowork-plugins-guide.web.md). Componentes, instalación, marketplaces y límites.
- [`../../talks/claude-cowork-part2/research/corpus/use-plugins.web.md`](../../talks/claude-cowork-part2/research/corpus/use-plugins.web.md). Alcance por producto, servidores MCP locales y disponibilidad por plan.
- [`../../talks/claude-cowork-part2/research/corpus/manage-org-plugins.web.md`](../../talks/claude-cowork-part2/research/corpus/manage-org-plugins.web.md). Las cuatro políticas de administración y el ajuste por grupo.
- [`../../talks/claude-cowork-part2/research/corpus/cowork-plugins-blog.web.md`](../../talks/claude-cowork-part2/research/corpus/cowork-plugins-blog.web.md). Los once plugins oficiales con su función.
- [`../../talks/claude-cowork-part2/research/corpus/plugins-directory.web.md`](../../talks/claude-cowork-part2/research/corpus/plugins-directory.web.md). Proceso de revisión, insignia Anthropic Verified y advertencia sobre plugins de la comunidad.


## La lectura de equipo (y el límite cross-AI)

Definición de trabajo del Día 5: *un plugin es un conjunto de conectores y skills que, en su conjunto, permiten replicar una forma de trabajar con varios procesos*. El ejemplo desplegado: un equipo de ventas con Apollo, Canva, Gmail y Claude in Chrome como conectores, y tres skills que los orquestan (`/outreach-diario`: nicho → empresas con Apollo → 100 contactos → email personalizado por contacto → formato de marca en Canva → envío por Gmail; `/trends-semanales`; `/engagement-linkedin`). Empaquetado, ese sistema evoluciona en un lugar y se comparte con colegas, o se provee como servicio a clientes. El límite que define dónde usarlo: los plugins son una pieza de Claude y no cruzan a otra IA — en un equipo multi-IA el plugin distribuye la operatoria de quienes usan Claude, y el conocimiento vive en el workspace que todos alcanzan (ver [`../equipos-aumentados-y-conocimiento-compartido/index.md`](../equipos-aumentados-y-conocimiento-compartido/index.md)).
