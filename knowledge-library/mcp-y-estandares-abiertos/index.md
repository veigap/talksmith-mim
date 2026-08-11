---
topic: MCP y estándares abiertos, qué es el Model Context Protocol, su cronología verificada y por qué la neutralidad es un argumento de compra
language: Español
sources:
  - talk: agent-fundamentals
    date: 2026-08-11
    contributed: La definición oficial y la analogía USB-C desde modelcontextprotocol.io, la cronología primaria del primer año de MCP, la donación a la Agentic AI Foundation y las cuatro cifras del deck corregidas contra la fuente.
  - talk: claude-desktop-chat
    date: 2026-08-11
    contributed: MCP visto desde el usuario final: los Connectors externos como la familia que pasa por MCP, el alta de un conector propio y los directorios donde buscar servidores publicados.
last_updated: 2026-08-11
---

# MCP y estándares abiertos

MCP es el cerrojo que le dio manos a los modelos. Este archivo cura qué es, cuándo pasó cada cosa y por qué a un manager le importa. Cómo se usa desde el producto está en [`../chat-de-claude-connectors-y-schedule/index.md`](../chat-de-claude-connectors-y-schedule/index.md); los riesgos que abre, en [`../amenazas-era-agentes/index.md`](../amenazas-era-agentes/index.md).

## Qué es

Definición oficial, textual: *«MCP (Model Context Protocol) is an open-source standard for connecting AI applications to external systems.»* Conecta aplicaciones de IA con tres categorías de cosas: **fuentes de datos** (archivos locales, bases), **herramientas** (buscadores, calculadoras) y **flujos de trabajo** (prompts especializados).

La analogía está en la documentación y se puede usar tal cual: *«Think of MCP like a USB-C port for AI applications. Just as USB-C provides a standardized way to connect electronic devices, MCP provides a standardized way to connect AI applications to external systems.»*

Dos precisiones que el material del curso tenía flojas: la fuente dice **aplicaciones** de IA, no modelos, y suma **workflows** al par datos-herramientas.

Antes de MCP, cada conexión se programaba a medida contra cada proveedor. Con MCP, la misma conexión sirve para cualquier aplicación que hable el protocolo. La frase del sitio para el efecto de red: *«build once and integrate everywhere»*.

**Piezas del vocabulario:** un **servidor** expone datos y herramientas; un **cliente** es la aplicación que se conecta; las **MCP Apps** son aplicaciones interactivas que corren dentro de clientes de IA, una tercera superficie más nueva que el par cliente-servidor.

## Cronología verificada (primer año)

Fuente primaria: el post de Anthropic del **9 de diciembre de 2025** y su infografía «One year of MCP».

| Período | Hito |
|---|---|
| **Nov 2024** | Primera versión de la especificación. Lanza con soporte en Claude |
| Dic 2024 – feb 2025 | Adopción temprana en Cursor y otras herramientas de código. Más de **2.000** servidores MCP públicos activos |
| **Mar – may 2025** | Segunda especificación (auth empresarial, HTTP streaming, contenido multimodal). **ChatGPT, Gemini y Microsoft Copilot integran MCP**; Google, Microsoft, AWS y OpenAI se comprometen a colaborar. Más de **4.000** servidores |
| Jun – jul 2025 | Tercera especificación (salidas estructuradas, prompts interactivos, seguridad endurecida). Claude lanza su directorio MCP |
| Ago – oct 2025 | Hosting empresarial de MCP en Google Cloud, Azure y Cloudflare. Arranca el Registry oficial. Más de **10.000** servidores públicos activos |
| **Nov – dic 2025** | Cuarta especificación (tareas asincrónicas, agentic sampling, descubrimiento empresarial). **97 millones+ de descargas mensuales de SDK** (Python y TypeScript). **MCP se suma a la Linux Foundation** |

## La donación a la Agentic AI Foundation

El 9 de diciembre de 2025 Anthropic donó MCP a la **Agentic AI Foundation (AAIF)**, un fondo dirigido bajo la **Linux Foundation**, **co-fundado por Anthropic, Block y OpenAI**, con apoyo de Google, Microsoft, AWS, Cloudflare y Bloomberg. En la AAIF, MCP se suma a goose (Block) y AGENTS.md (OpenAI) como proyectos fundadores. El modelo de gobernanza del protocolo no cambia.

Otros datos del mismo post: Claude tiene un directorio con más de **75 conectores** basados en MCP; existe un Registry oficial impulsado por la comunidad para descubrir servidores.

**Por qué es una decisión de compra.** Cuando el protocolo de conexión es neutral, el costo de cambiar de proveedor baja. Es el mismo argumento de cualquier negociación de contrato de software. El dato que más pesa no es el volumen de descargas: **la fundación quedó co-fundada por tres competidores directos**, y eso es lo que vuelve creíble que el costo de cambio baje. La bajada práctica para llevarse: si el proveedor no habla MCP, lo que se compra es lock-in.

Precisión que vale una cláusula en lámina: la AAIF es un fondo dirigido **dentro de** la Linux Foundation, no un sinónimo de ella.

## Correcciones registradas (2026-08-11)

| Lo que decía el deck | Lo que dice la fuente |
|---|---|
| «~97 M de descargas mensuales, mar 2026» | 97 M+ de descargas mensuales de SDK fechadas en **nov-dic 2025**, en un post del 9 de diciembre de 2025. No existe ninguna cifra de marzo de 2026 en la captura |
| «más de 5.800 servidores publicados» | **Más de 10.000 servidores públicos activos** a diciembre de 2025, umbral ya alcanzado en la banda ago-oct 2025. Los hitos de la fuente son 2.000+ / 4.000+ / 10.000+, y 5.800 no corresponde a ninguno |
| «~100 mil descargas en nov 2024» como línea de base | No aparece ninguna cifra de descargas de nov 2024. El contraste 97 M contra 100 k no se puede sostener |
| «OpenAI mar 2025, Google DeepMind abr 2025, Microsoft» | La fuente agrupa «ChatGPT, Gemini y Microsoft Copilot» en una sola banda **mar-may 2025**, sin meses por proveedor, y acredita a **Gemini / Google**, no a Google DeepMind |
| «nov 2024 nace MCP» | Confirmado |
| «dic 2025, donado a la Agentic AI Foundation (Linux Foundation)» | Confirmado, con la precisión del fondo dirigido |

También conviene distinguir dos métricas que no son la misma: «servidores públicos activos» (lo que cuenta el post) y «servidores publicados» (lo que contaría un registro). Si una lámina lleva un número de servidores, conviene conservar la formulación de la fuente.

**Advertencias de procedencia:** el post es del propio proveedor describiendo la adopción de su propio protocolo, con cifras auto-reportadas y sin nota metodológica para «servidores públicos activos» ni para el conteo de descargas. Y la documentación en modelcontextprotocol.io es una foto del estado actual (versión 2026-07-28): sirve para decir **qué es** MCP y no para fechar **cuándo pasó** cada cosa.

## MCP desde el lado del usuario

En la práctica del curso, MCP aparece bajo el nombre de **Connectors**. La familia de conectores externos, la que una empresa conecta contra sus propios sistemas o los de un tercero, pasa entera por MCP. El alta de uno propio pide la URL del servidor MCP y, si el servicio lo exige, sus credenciales; quien monta el servidor es el equipo técnico y quien lo agrega y lo usa puede ser cualquiera.

Dónde buscar servidores publicados (lista aportada por el presentador, **sin verificar** en la ronda de ingesta; conviene confirmar que siguen activos antes de proyectarla):

| Fuente | Qué ofrece |
|---|---|
| github.com/modelcontextprotocol/servers | Repositorio de referencia mantenido por la comunidad y Anthropic |
| PulseMCP (pulsemcp.com) | Directorio curado, marca cuáles son oficiales del proveedor |
| Smithery (smithery.ai) | Marketplace con instalación asistida |
| Glama (glama.ai/mcp/servers) | Directorio con ranking y metadata por servidor |
| mcp.so | Listado comunitario amplio |

## Imágenes

- `talks/agent-fundamentals/images/s4-5-1-cronologia-de-mcp.png`. La línea de tiempo de MCP como la usa el deck, de tool use a estándar neutral.
- `talks/agent-fundamentals/research/corpus/anthropic-mcp-agentic-ai-foundation.web/images/mcp-one-year-timeline.png`. La infografía original «One year of MCP», que es la fuente primaria de las fechas.
- `talks/agent-fundamentals/research/corpus/modelcontextprotocol-io.web/images/mcp-simple-diagram.png`. El diagrama oficial de hub y radios: N aplicaciones por M herramientas colapsando en N + M conexiones.
- `talks/claude-desktop-chat/images/s4-6-1-flujo-mcp-externos.svg`. El flujo de una llamada a un conector externo a través del protocolo.
- `talks/claude-desktop-chat/images/custom-connector.png`. La pantalla de alta de un conector propio.

## References

- [`../../talks/agent-fundamentals/research/corpus/modelcontextprotocol-io.web.md`](../../talks/agent-fundamentals/research/corpus/modelcontextprotocol-io.web.md). Documentación oficial capturada completa (versión 2026-07-28), con la definición y la analogía verbatim.
- [`../../talks/agent-fundamentals/research/corpus/anthropic-mcp-agentic-ai-foundation.web.md`](../../talks/agent-fundamentals/research/corpus/anthropic-mcp-agentic-ai-foundation.web.md). Post de la donación, cronología transcripta hito por hito y las cuatro discrepancias contra el deck.
- [`../../talks/claude-desktop-chat/final.md`](../../talks/claude-desktop-chat/final.md). Sección 4, Connectors externos y alta de un conector propio.
- https://modelcontextprotocol.io
- https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation
