---
source_file: niveles-adopcion-claude-teams.md
source_type: article
ingested_at: 2026-08-25
---

# IA para Equipos de Trabajo: cómo trabajar con Claude — deck de niveles de adopción (junio 2026)

## Provenance
- Original location: research/articles/niveles-adopcion-claude-teams.md
- Format: markdown (deck Marp, ~25 láminas con notas de orador)
- Author / source (if known): Marco Sánchez Sorondo (material propio, carpeta `Claude Enterprise/`)
- Date of original (if known): 2026-06-26

## Key claims
- El corazón conceptual: pensar el uso de Claude como **casos de trabajo**, no como "una app más". Dos preguntas definen casi todo: (1) ¿el conocimiento es **interno** o **externo** a la empresa? (2) ¿trabajo **solo** sobre los documentos o **en equipo**?
- **Taxonomía de 4 casos**: ① conocimiento común interno → Claude Team Project · ② conocimiento común externo → Web Search / curl · ③ trabajo individual sobre documentos → Claude Cowork · ④ trabajo colaborativo sobre documentos → conector GitHub / Notion / Box.
- Los casos **se combinan**; la combinación clave es ③+①: trabajar individualmente en Cowork sobre el conocimiento común interno de un Team Project, importándolo al chat. "La potencia real aparece cuando juntás un caso con otro."
- Team Projects (caso ①) presentado como "el nivel **más rudimentario**": conocimiento de poca variabilidad, solo el creador edita, "editar" = borrar y resubir a mano, y "contra fuerte: hay un límite de storage por proyecto" → curar lo esencial. [NOTA: claims desactualizados — ver Inconsistencias.]
- Conectores puente para ④: GitHub (cualquier archivo, "difícil: pensado para código"), Notion (`.md` y tablas, requiere plan de equipo pago), Box ("GitHub a prueba de errores", sin probar), Drive ("hoy no sirve para equipo": solo lee/escribe el creador, no accede a compartidas, sin RAG, inestable).
- "Conectores comunes" (release 22-jun): una sola configuración para el equipo; tradeoff: las ediciones **no quedan firmadas**; workaround: pedirle a Claude que ponga la firma del usuario.
- **La solución superadora: MCP propio** con storage dedicado + RAG + versionado colaborativo (quién cambió qué y cuándo). "Construible en poco tiempo. Es el destino natural de la adopción." Resuelve los tres dolores: tope de storage de Team, firmas de conectores comunes, falta de RAG de Drive.
- **Niveles de adopción**: 1 Individual (Cowork) → 2 + Conocimiento común (Team Projects + Web Search) → 3 + Colaboración (conectores puente) → 4 + A medida (MCP propio). "Cada equipo avanza a su ritmo. No hace falta saltar al final de una."
- Cierre accionable: "elegí *un* caso de tu día a día y probalo antes de la próxima reunión". "La adopción se gana con una primera victoria, no con un gran plan."

## Definitions and terminology
- **Caso de trabajo**: necesidad real mapeada a herramienta, en vez de "qué botón aprieto".
- **Conector puente**: conecta a Claude con un servicio donde el equipo edita en simultáneo.
- **Plugins / Skills de Cowork**: "power-ups: amplían lo que Claude sabe hacer sobre tus documentos", sin programar.
- **Sin RAG** (en criollo, sobre Drive): "no busca con inteligencia adentro del documento; tiene que tragarse todo. Lento y frágil."

## Evidence and examples
- Tabla resumen caso → herramienta → estado/límite (la "slide para fotografiar").
- Ejemplo de combinación: importar el Team Project a un chat de Cowork, incluso varios a la vez.

## Inconsistencies / open questions
- **Desactualizado vs doc oficial de Claude (jul 2026)**: los Projects pagos ahora tienen RAG ("Enhanced project knowledge", hasta 10x); en Team/Enterprise hay permisos de colaboración (can view / can edit) — ya no es "solo el creador edita". Ver `claude-projects-docs.web.md`.
- **Desactualizado vs ChatGPT (oct 2025+)**: ChatGPT Projects hoy se comparten con niveles edit/chat en todos los planes. Ver `chatgpt-projects-docs.web.md`.
- Preguntas abiertas del propio deck (hoy resueltas por decisión del presenter): Notion y Box quedan solo mencionados; el "MCP propio pendiente de construir" hoy existe: es OpuLens.
- Decisiones del presenter para la clase 2026: Notion/Box/GitHub solo mencionados; Claude Tag fuera; el eje interno/externo se profundiza con la distinción estático/dinámico.

## Images / diagrams
(ninguna — deck de texto)

## Raw / preserved excerpts
> En vez de "qué botón aprieto", arranquemos por **qué necesito hacer**.

> **Ejemplo clave — ③ + ①:** Trabajar individualmente (Cowork) sobre el conocimiento común interno de la empresa (Team Project), importando ese proyecto a tu chat.

> Un **MCP propio** con: **Storage** dedicado para los documentos. **RAG**: búsqueda inteligente dentro del contenido. **Versionado colaborativo**: quién cambió qué, y cuándo. > Construible en poco tiempo. Es el destino natural de la adopción.

> **Tradeoff:** las ediciones **no quedan firmadas**. *Workaround:* se le puede pedir a Claude que ponga la **firma** del usuario.

> 1. **Individual** — Cowork sobre tus archivos. 2. **+ Conocimiento común** — Team Projects (interno) y Web Search (externo). 3. **+ Colaboración** — conectores puente (GitHub / Notion / Box). 4. **+ A medida** — MCP propio con storage, RAG y versionado.
