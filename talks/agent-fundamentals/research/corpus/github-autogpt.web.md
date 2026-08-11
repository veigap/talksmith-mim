---
source_file: github-autogpt (web capture folder)
source_type: web-capture
ingested_at: 2026-08-11
---

# Significant-Gravitas/AutoGPT (GitHub repository)

## Provenance
- Original location: `research/web/github-autogpt/`
- Format: html → markdown transcription only (**partial capture**: `metadata.yaml` + `page.md`; **no `original.html`, no `assets/`**)
- URL: https://github.com/Significant-Gravitas/AutoGPT
- Author / source (if known): Significant Gravitas / the AutoGPT project (repository README and repo metadata)
- Date of original (if known): none — a live repository page. Capture reflects the repo's state on **2026-08-11**. The only date in the content is the origin of AutoGPT Classic, **March 2023**.
- Fetched at: 2026-08-11T21:20:00Z · `capture_method: "session web-fetch (el fetcher directo fue rechazado: HTTP 403 Forbidden)"` · `byte_size: 0` · `original_html: absent`
- Language note: the captured transcription is in **Spanish** except for the quoted mission statement; the repository README is in English.

## Key claims

- Repo metadata at capture time: **186.5 k stars · 46.1 k forks**, primary language **Python**.
- Mission statement, quoted in English in the capture: "AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the tools, so that you can focus on what matters."
- What it is now: an open-source platform to build, deploy and run AI agents that execute complete workflows. The user describes the desired outcome in natural language or uses a visual builder, then runs agents **on demand, on a schedule, or triggered by events**.
- Two paths: **AutoGPT Platform** (managed, paid — hosted service with model access included, managed infrastructure and 45+ integrations) and **self-hosted** (free; the user supplies infrastructure and API keys, community support).
- Four product surfaces: **AutoPilot** (describe the work in natural language; the conversation becomes a working agent) · **Agents** (dashboard with runs, statuses, costs and required actions) · **Marketplace** (community agents ready to customise) · **Build** (visual canvas with drag-and-drop blocks for precise flow control).
- Integrations named: Gmail, Google Calendar, Google Docs, Google Sheets, GitHub, Slack, Discord, Notion, HubSpot, Linear, Airtable, Jira, Salesforce, Stripe, Webflow, "and 30+ others".
- **Licensing is split:** `autogpt_platform/` is under **Polyform Shield 1.0.0** (free for personal and internal business use; may not be resold as a competing hosted service); `classic/` and the rest are **MIT**.
- **The legacy component:** "AutoGPT Classic", the original autonomous agent from **March 2023**, remains available under MIT in the `classic/` directory.

## Definitions and terminology

- **AutoGPT Classic** — the original March-2023 fully-autonomous agent; now an archived directory, not the product.
- **AutoPilot** — natural-language-to-agent surface; the conversation itself becomes the running agent.
- **Blocks** — the drag-and-drop units of the visual Build canvas.
- **Polyform Shield 1.0.0** — a source-available (not OSI-open-source) licence: free for personal and internal business use, prohibits reselling as a competing hosted service. Worth naming precisely, because the repo is commonly described as "open source" while its main platform directory is not.
- **Triggers** — the three run modes: on demand, scheduled, event-driven.

## Evidence and examples

- Scale of the phenomenon: 186,500 stars and 46,100 forks make this one of the most-starred repositories on GitHub — a usable proxy for how large the March-2023 autonomy wave was.
- The product's own architecture is the evidence for the class's argument: **the current AutoGPT is not an autonomous agent.** It is a workflow builder with explicit triggers, a visual canvas, a marketplace of pre-built agents, and a supervision dashboard that surfaces **runs, statuses, costs and required actions**. "Required actions" is a human-in-the-loop queue. Full autonomy is in `classic/`.
- The capture's own reading, verbatim (transcription, `## Relevancia para la clase`): "Este repo es el rastro vivo del *cerrojo 1* del bloque de Historia: el intento ruidoso de autonomía total de marzo de 2023 que se volvió viral y fracasó (loops, gasto, nada terminado). Lo que el repositorio muestra hoy es la corrección de rumbo — la autonomía total quedó archivada en `classic/` y el producto actual se apoya en flujos de trabajo definidos, disparadores explícitos y un tablero de supervisión. Es la lección de management de la lámina, documentada por el propio proyecto: la autonomía sin verificación no es un producto."

## Inconsistencies / open questions

### Against the deck (`clase-4-agent-fundamentals-v3.pptx.md`)

1. **No numeric claim in the deck depends on this source**, so there is nothing to contradict. It supports the history block (*cerrojo 1*) qualitatively.
2. **The deck's implied narrative — "AutoGPT went viral in March 2023 and failed" — is only half-documented here.** The repository confirms the March 2023 origin, the enormous star count, and that full autonomy has been demoted to a `classic/` directory. It does **not** document the failure modes the class attributes to it (infinite loops, runaway spend, nothing finished): the README naturally does not describe its own predecessor as a failure. **The "loops / gasto / nada terminado" characterisation in the capture's "Relevancia para la clase" section is the capturer's editorial gloss, not a claim by the source.** If the slide states those failure modes as fact, it needs a different citation (contemporary reporting or post-mortems); what this record supports is the *pivot*, which is arguably the stronger evidence anyway.
3. **Careful with "open source".** If the class calls AutoGPT open source, note that the platform directory is Polyform Shield 1.0.0 (source-available), not MIT. Only `classic/` and the remainder are MIT. A one-line correction, but this is a licensing-literate audience.
4. **Star and fork counts are point-in-time (2026-08-11)** and will drift. If a slide prints them, date them.

### Other

5. **Provenance limitation — no `original.html`.** The direct fetcher was rejected with **HTTP 403 Forbidden**, so the page was captured through the session's web-fetch tool. `metadata.yaml` records `byte_size: 0` and `original_html: absent`. No stored raw copy exists to re-verify against; re-checking requires re-fetching.
6. **The transcription mixes source content with authored interpretation.** Sections `## Qué es` through `## Componente heredado` transcribe the README; `## Relevancia para la clase` is analysis written during capture. Downstream roles should cite only the former as source material. Flagged here rather than deleted, per lossless handling.
7. The transcription is in Spanish; the README is in English. Only the mission statement is preserved in the original English. Do not present the Spanish sentences as verbatim quotes.
8. No images or assets captured (`assets: []`), so the README's screenshots of AutoPilot / the Agents dashboard / the Build canvas are absent. If the deck wants a screenshot of the supervision dashboard — a genuinely good visual for "autonomy with a human queue" — it must be captured separately.
9. Undated in the source: when the pivot from Classic to the platform happened, and when the Polyform licence was adopted. The repo shows the end state, not the timeline.

## Images / diagrams

No images. The capture contains no `assets/` folder (`assets: []` in `metadata.yaml`) because the partial fetch path retrieved text only. The companion folder `github-autogpt.web/images/` exists and is empty.

## Raw / preserved excerpts

Complete transcription as captured (`page.md`), verbatim:

> **Repositorio:** `Significant-Gravitas/AutoGPT`
> **Estrellas:** 186,5 k · **Forks:** 46,1 k
> **Lenguaje principal:** Python
>
> ## Descripción
>
> > «AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the tools, so that you can focus on what matters.»
>
> ## Licencia
>
> - `autogpt_platform/`: Polyform Shield 1.0.0 (gratis para uso personal e interno de negocio; no puede venderse como servicio hosteado competidor).
> - `classic/` y el resto: MIT.
>
> ## Qué es
>
> Plataforma open-source para construir, desplegar y correr agentes de IA que ejecutan flujos de trabajo completos. El usuario describe el resultado esperado en lenguaje natural o usa un constructor visual, y después corre los agentes bajo demanda, por schedule, o disparados por eventos.
>
> ## Posicionamiento
>
> Dos caminos:
>
> 1. **AutoGPT Platform** (gestionado, pago): servicio hosteado con acceso a modelos incluido, infraestructura administrada y más de 45 integraciones.
> 2. **Self-hosted** (gratis): el usuario pone la infraestructura y las API keys; soporte de la comunidad.
>
> ## Superficies principales
>
> - **AutoPilot** — se describe el trabajo en lenguaje natural y la conversación se convierte en un agente funcionando.
> - **Agents** — tablero con corridas, estados, costos y acciones requeridas.
> - **Marketplace** — agentes de la comunidad listos para personalizar.
> - **Build** — lienzo visual para control preciso del flujo, con bloques drag-and-drop.
>
> ## Integraciones
>
> Gmail, Google Calendar, Google Docs, Google Sheets, GitHub, Slack, Discord, Notion, HubSpot, Linear, Airtable, Jira, Salesforce, Stripe, Webflow y más de 30 otras.
>
> ## Componente heredado
>
> **AutoGPT Classic**, el agente autónomo original de marzo de 2023, sigue disponible bajo MIT en el directorio `classic/`.
>
> ## Relevancia para la clase
>
> Este repo es el rastro vivo del *cerrojo 1* del bloque de Historia: el intento ruidoso de autonomía total de marzo de 2023 que se volvió viral y fracasó (loops, gasto, nada terminado). Lo que el repositorio muestra hoy es la corrección de rumbo — la autonomía total quedó archivada en `classic/` y el producto actual se apoya en flujos de trabajo definidos, disparadores explícitos y un tablero de supervisión. Es la lección de management de la lámina, documentada por el propio proyecto: la autonomía sin verificación no es un producto.

Capture note carried in `page.md`, verbatim:

> "Captura vía la herramienta de fetch de la sesión. El fetcher directo recibió HTTP 403, así que no hay `original.html`. El texto de abajo es la transcripción del README y los metadatos del repo."
