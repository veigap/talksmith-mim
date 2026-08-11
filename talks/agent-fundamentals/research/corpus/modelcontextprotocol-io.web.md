---
source_file: modelcontextprotocol-io (web capture folder)
source_type: web-capture
ingested_at: 2026-08-11
---

# What is the Model Context Protocol (MCP)? — official documentation intro

## Provenance
- Original location: `research/web/modelcontextprotocol-io/`
- Format: html (full capture — `metadata.yaml` + `original.html` 274,712 bytes + `page.md` + `assets/`)
- URL: https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
- Author / source (if known): Model Context Protocol project (official docs site, Mintlify-hosted). Since Dec 2025 the project is stewarded by the Agentic AI Foundation under the Linux Foundation.
- Date of original (if known): documentation version **2026-07-28** (marked "latest" in the site's version selector). The page itself carries no publication date.
- Fetched at: 2026-08-11T21:19:30Z · HTTP 200 · full capture, no fallback needed

## Key claims

- **Definition (verbatim):** "MCP (Model Context Protocol) is an open-source standard for connecting AI applications to external systems. Using MCP, AI applications like Claude or ChatGPT can connect to data sources (e.g. local files, databases), tools (e.g. search engines, calculators) and workflows (e.g. specialized prompts)—enabling them to access key information and perform tasks."
- **The analogy the class can reuse verbatim:** "Think of MCP like a USB-C port for AI applications. Just as USB-C provides a standardized way to connect electronic devices, MCP provides a standardized way to connect AI applications to external systems."
- What MCP enables (verbatim bullets): agents accessing Google Calendar and Notion "acting as a more personalized AI assistant"; "Claude Code can generate an entire web app using a Figma design"; "Enterprise chatbots can connect to multiple databases across an organization, empowering users to analyze data using chat"; "AI models can create 3D designs on Blender and print them out using a 3D printer."
- Why it matters, split by audience (verbatim): **Developers** — "MCP reduces development time and complexity when building, or integrating with, an AI application or agent." **AI applications or agents** — "MCP provides access to an ecosystem of data sources, tools and apps which will enhance capabilities and improve the end-user experience." **End-users** — "MCP results in more capable AI applications or agents which can access your data and take actions on your behalf when necessary."
- **Ecosystem support (verbatim):** "MCP is an open protocol supported across a wide range of clients and servers. AI assistants like Claude and ChatGPT, development tools like Visual Studio Code, Cursor, MCPJam, and many others all support MCP — making it easy to build once and integrate everywhere."
- Three build surfaces are offered: build servers ("expose your data and tools"), build clients ("applications that connect to MCP servers"), and build **MCP Apps** ("interactive apps that run inside AI clients").

## Definitions and terminology

- **MCP** — "an open-source standard for connecting AI applications to external systems."
- **Server** — the side that exposes data and tools ("Create MCP servers to expose your data and tools").
- **Client** — the side that connects ("Develop applications that connect to MCP servers").
- **MCP Apps** — "interactive apps that run inside AI clients"; a third surface alongside servers and clients, newer than the client/server pair the deck describes.
- **Build once, integrate everywhere** — the site's own phrasing for the network-effect argument.
- The three categories MCP connects: **data sources** (local files, databases), **tools** (search engines, calculators), **workflows** (specialized prompts).

## Evidence and examples

- Named clients / hosts supporting MCP: Claude, ChatGPT, Visual Studio Code, Cursor, MCPJam.
- The architecture diagram (see *Images / diagrams*) names concrete implementations on both sides: AI applications — Claude Desktop, LibreChat, Claude Code, Goose, 5ire, Superinterface; data sources and tools — PostgreSQL, SQLite, GDrive, Git, Sentry, Slack, Google Maps.
- The site exposes a machine-readable documentation index at `/llms.txt`.

## Inconsistencies / open questions

### Against the deck (`clase-4-agent-fundamentals-v3.pptx.md`, slide 26 and glossary)

1. **This page carries none of the deck's MCP numbers.** No download count, no server count, no adoption dates. Searching the captured `original.html` for "5,800", "5800", "97M", "November 2024" returns zero hits. The deck's *"~97 M descargas mensuales… más de 5.800 servidores publicados"* cannot be cited to modelcontextprotocol.io. The figures that do exist (and contradict the 5,800) are in the Anthropic donation post — see `anthropic-mcp-agentic-ai-foundation.web.md`.
2. **The deck's definition is faithful.** The glossary entry *"estándar único para conectar modelos con herramientas y datos"* matches the source's "open-source standard for connecting AI applications to external systems." One refinement worth taking: the source says AI **applications**, not models, and adds *workflows* to the tools-and-data pair.
3. **The USB-C analogy is available verbatim** and is a better one-liner than anything currently on slide 26.
4. **Governance:** the page says nothing about the Linux Foundation / AAIF donation the deck mentions; the docs site treats MCP as simply "open-source". The donation fact must be cited to the Anthropic post.

### Other

5. This is a **2026-07-28 documentation snapshot**, i.e. current state, not history. It is the right citation for *what MCP is* and the wrong one for *when things happened*.
6. `page.md` includes navigation chrome inline with the prose (nav bar, version selector, "Copy page" repeated four times, "Was this page helpful? YesNo"), an artefact of the Mintlify DOM. The body text extracted cleanly; the chrome is noise, not an extraction gap.
7. The page's `> ` blockquote immediately under the title is empty in `page.md` — a JS-rendered element that did not survive extraction. Nothing substantive appears lost (the `original.html` at that position holds the docs-index callout, which `page.md` does reproduce).

## Images / diagrams

### `modelcontextprotocol-io.web/images/mcp-simple-diagram.png`
- **Provenance:** `research/web/modelcontextprotocol-io/assets/mcp-simple-diagram.png` (3840×1500 PNG, from `mintcdn.com/mcp/.../images/mcp-simple-diagram.png`). Empty `alt` attribute in the source page.
- **Depiction:** The canonical MCP hub-and-spoke diagram. A blue rounded rectangle in the centre labelled "MCP / Standardized protocol". Three white boxes on the left, grouped under the caption "AI applications", and three on the right under "Data sources and tools". Grey double-headed arrows connect each box to the centre; two arrow clusters are annotated "Bidirectional data flow".
- **Why it matters:** The one-slide answer to "what does a protocol actually buy you" — N applications × M tools collapsing into N + M connections. It is the official visual for the deck's *cerrojo 2 · las manos* section and is far cleaner than a rebuilt version.
- **Transcribed text:** Centre — "MCP / Standardized protocol". Left column (caption "AI applications") — "Chat interface / Claude Desktop, LibreChat"; "IDEs and code editors / Claude Code, Goose"; "Other AI applications / 5ire, Superinterface". Right column (caption "Data sources and tools") — "Data and file systems / PostgreSQL, SQLite, GDrive"; "Development tools / Git, Sentry, etc."; "Productivity tools / Slack, Google Maps, etc.". Arrow annotations — "Bidirectional data flow" (twice).

### `modelcontextprotocol-io.web/images/light.svg` and `modelcontextprotocol-io.web/images/dark.svg`
- Site chrome. The MCP wordmark logo in light and dark variants (1338×195 vector, `alt` = "light logo" / "dark logo"). Identical byte size; no content to transcribe.

## Raw / preserved excerpts

> # What is the Model Context Protocol (MCP)?
>
> MCP (Model Context Protocol) is an open-source standard for connecting AI applications to external systems. Using MCP, AI applications like Claude or ChatGPT can connect to data sources (e.g. local files, databases), tools (e.g. search engines, calculators) and workflows (e.g. specialized prompts)—enabling them to access key information and perform tasks. Think of MCP like a USB-C port for AI applications. Just as USB-C provides a standardized way to connect electronic devices, MCP provides a standardized way to connect AI applications to external systems.

> ## What can MCP enable?
>
> - Agents can access your Google Calendar and Notion, acting as a more personalized AI assistant.
> - Claude Code can generate an entire web app using a Figma design.
> - Enterprise chatbots can connect to multiple databases across an organization, empowering users to analyze data using chat.
> - AI models can create 3D designs on Blender and print them out using a 3D printer.

> ## Why does MCP matter?
>
> Depending on where you sit in the ecosystem, MCP can have a range of benefits.
>
> - **Developers**: MCP reduces development time and complexity when building, or integrating with, an AI application or agent.
> - **AI applications or agents**: MCP provides access to an ecosystem of data sources, tools and apps which will enhance capabilities and improve the end-user experience.
> - **End-users**: MCP results in more capable AI applications or agents which can access your data and take actions on your behalf when necessary.

> ## Broad ecosystem support
>
> MCP is an open protocol supported across a wide range of clients and servers. AI assistants like Claude and ChatGPT, development tools like Visual Studio Code, Cursor, MCPJam, and many others all support MCP — making it easy to build once and integrate everywhere.

> ## Start Building
>
> **Build servers** — Create MCP servers to expose your data and tools
> **Build clients** — Develop applications that connect to MCP servers
> **Build MCP Apps** — Build interactive apps that run inside AI clients
