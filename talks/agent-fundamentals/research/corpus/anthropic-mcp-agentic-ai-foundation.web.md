---
source_file: anthropic-mcp-agentic-ai-foundation (web capture folder)
source_type: web-capture
ingested_at: 2026-08-11
---

# Donating the Model Context Protocol and establishing the Agentic AI Foundation

## Provenance
- Original location: `research/web/anthropic-mcp-agentic-ai-foundation/`
- Format: html (full capture — `metadata.yaml` + `original.html` 120,233 bytes + `page.md` + `assets/`)
- URL: https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation
- Author / source (if known): Anthropic — Announcements
- Date of original (if known): **Dec 9, 2025** (dateline on the post)
- Fetched at: 2026-08-11T21:19:56Z · HTTP 200 · full capture, no fallback needed

## Key claims

- Anthropic donates MCP to the **Agentic AI Foundation (AAIF)**, "a directed fund under the Linux Foundation, co-founded by Anthropic, Block and OpenAI, with support from Google, Microsoft, Amazon Web Services (AWS), Cloudflare, and Bloomberg."
- MCP was introduced **one year earlier** as "a universal, open standard for connecting AI applications to external systems." (Post is dated Dec 9, 2025; MCP's first spec release is dated Nov 2024 in the accompanying timeline graphic.)
- Adoption after one year, verbatim bullets:
  - "Across the ecosystem: There are now **more than 10,000 active public MCP servers**, covering everything from developer tools to Fortune 500 deployments;"
  - "Across platforms: MCP has been adopted by **ChatGPT, Cursor, Gemini, Microsoft Copilot, Visual Studio Code**, and other popular AI products;"
  - "Across infrastructure: Enterprise-grade infrastructure now exists with deployment support for MCP from providers including **AWS, Cloudflare, Google Cloud, and Microsoft Azure**."
- "There are also official SDKs (Software Development Kits) for MCP in all major programming languages with **97M+ monthly SDK downloads across Python and TypeScript**."
- Claude "now has a directory with over **75 connectors** (powered by MCP)."
- Anthropic "recently launched Tool Search and Programmatic Tool Calling capabilities in our API to help optimize production-scale MCP deployments, handling thousands of tools efficiently and reducing latency in complex agent workflows."
- MCP has "an official, community-driven Registry for discovering available MCP servers," and the **November 25th** spec release "introduced many new features, including asynchronous operations, statelessness, server identity, and official extensions."
- At AAIF, MCP joins **goose** (Block) and **AGENTS.md** (OpenAI) as founding projects.
- "The Model Context Protocol's governance model will remain unchanged: the project's maintainers will continue to prioritize community input and transparent decision-making."
- Framing for a business audience: the donation is explicitly about **vendor neutrality** — "Since its inception, we've been committed to ensuring MCP remains open-source, community-driven and vendor-neutral."

## Definitions and terminology

- **MCP (Model Context Protocol)** — "a universal, open standard for connecting AI applications to external systems."
- **Agentic AI Foundation (AAIF)** — "a directed fund under the Linux Foundation co-founded by Anthropic, Block and OpenAI, with support from Google, Microsoft, AWS, Cloudflare and Bloomberg. The AAIF aims to ensure agentic AI evolves transparently, collaboratively, and in the public interest through strategic investment, community building, and shared development of open standards."
- **Linux Foundation** — "a non-profit organization dedicated to fostering the growth of sustainable, open-source ecosystems through neutral stewardship, community building, and shared infrastructure," with prior stewardship of "The Linux Kernel, Kubernetes, Node.js, and PyTorch."
- **Directed fund** — the legal shape of AAIF within the Linux Foundation (the post uses the term without further definition).

## Evidence and examples

The "One year of MCP" timeline graphic (see *Images / diagrams*) is the source's own chronology and is the single most useful artefact here, because it dates every milestone the class cites:

| Period | Milestone (verbatim from the graphic) |
|---|---|
| **Nov 2024** | 1st spec release — "Launches with support in Claude" |
| Dec 2024 – Feb 2025 | "Early adoption from Cursor and other AI coding tools"; "MCP presented at the AI Engineer Summit"; **2,000+ active public MCP servers** |
| **Mar–May 2025** | 2nd spec release (enterprise auth, HTTP streaming, multimodal content); "**ChatGPT, Gemini, and Microsoft Copilot integrate MCP support**"; "Google, Microsoft, AWS, and OpenAI commit to MCP collaboration"; "1,000+ people register for *MCP Night* in San Francisco"; **4,000+ active public MCP servers** |
| Jun–Jul 2025 | 3rd spec release (structured outputs, interactive prompts, hardened security); "Claude launches MCP directory"; "2,000+ people take part in the *MCP-Agents Hackathon*" |
| Aug–Oct 2025 | "Enterprise MCP hosting available from Google Cloud, Azure, and Cloudflare"; "Official MCP Registry launches"; "*MCP Dev Summit* sells out in London"; **10,000+ active public MCP servers** |
| **Nov–Dec 2025** | 4th spec release (async tasks, agentic sampling, enterprise discovery); **97 million+ monthly SDK downloads (Python and TypeScript)**; "**MCP joins the Linux Foundation**" |

## Inconsistencies / open questions

### Against the deck (`clase-4-agent-fundamentals-v3.pptx.md`, slide 26 / MCP timeline)

The deck's MCP chronology reads: *"2023 tool use → nov 2024 nace MCP → 2025 lo adopta la industria (OpenAI mar, Google DeepMind abr, Microsoft) → dic 2025 Anthropic lo dona a la Agentic AI Foundation (Linux Foundation) → mar 2026 ~97 M de descargas mensuales contra ~100 mil en nov 2024, más de 5.800 servidores publicados."*

1. **"~97 M monthly downloads, Mar 2026" — wrong date.** The source places 97 million+ monthly SDK downloads in the **Nov–Dec 2025** band of its own timeline, and states it in a post dated **Dec 9, 2025**. There is no March 2026 figure anywhere in this capture. The deck moves a Dec-2025 number forward by a quarter.
2. **"more than 5,800 published servers" — contradicted, and low.** The source says "**more than 10,000 active public MCP servers**" as of Dec 2025, and its timeline shows 10,000+ already reached in the Aug–Oct 2025 band. 5,800 corresponds to no milestone in the source (the timeline's checkpoints are 2,000+ / 4,000+ / 10,000+). The deck's own corpus record already flags this pair of figures as **unattributed**; the primary source now shows the server count is also understated by roughly half.
3. **"~100 k downloads in Nov 2024" — unsupported.** No download figure for Nov 2024 appears in this capture. The timeline's Nov 2024 entry is the 1st spec release only. The 97 M-vs-100 k contrast the deck draws cannot be sourced here.
4. **"OpenAI mar 2025, Google DeepMind abr 2025, Microsoft" — the months are not in the source, and one attribution is off.** The timeline groups "ChatGPT, Gemini, and Microsoft Copilot integrate MCP support" into a single **Mar–May 2025** band with no per-vendor months, and separately notes "Google, Microsoft, AWS, and OpenAI commit to MCP collaboration" in the same band. The source credits **Gemini / Google**, not "Google DeepMind". The deck's per-vendor months (mar / abr) are not attributable to this source.
5. **"nov 2024 nace MCP" — confirmed** by the timeline ("NOV 2024 · 1st spec release · Launches with support in Claude").
6. **"dic 2025 donado a la Agentic AI Foundation (Linux Foundation)" — confirmed**, and the post is dated Dec 9, 2025. The deck's phrasing is precise here; the AAIF is a *directed fund under* the Linux Foundation, not a synonym for it, which is worth one clause on the slide.
7. **Un-cited but useful for the class:** the AAIF was **co-founded by Anthropic, Block and OpenAI**. That a competitor co-founds the foundation is the strongest single fact for the deck's "when the protocol is neutral, switching costs fall" argument — stronger than the download count, and it is directly citable.

### Other

8. Vendor-published source. Anthropic is describing the adoption of its own protocol; the numbers are self-reported and there is no methodology note for "active public MCP servers" or the SDK download count (e.g. whether CI/mirror traffic is excluded).
9. "Active public MCP servers" (this post) and "published servers" (the deck's wording) are not obviously the same metric; the registry counts published entries, the post counts active public servers. If the class keeps a server number, it should keep the source's wording.
10. The Nov 25 spec release is referenced by a link to `blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/` which was not captured; its contents are not in the corpus.

## Images / diagrams

### `anthropic-mcp-agentic-ai-foundation.web/images/mcp-one-year-timeline.png`
- **Provenance:** `research/web/anthropic-mcp-agentic-ai-foundation/assets/image.bin` (the fetcher saved it without an extension; the bytes are a 1920×2500 PNG). Original URL: `https://www-cdn.anthropic.com/images/4zrzovbb/website/a056db8301f67466de34a19181e7428ec6b6e17f-1920x2500.png`. `alt` text: "Significant Milestone in MCP's first year".
- **Depiction:** A vertical timeline infographic headed **"One year of MCP"**, running Nov 2024 → Nov–Dec 2025. A central spine carries date pills and the four spec releases; call-out boxes hang left (metrics and community events) and right (ecosystem adoption events). Beige boxes are ecosystem milestones, lilac boxes are community events, grey boxes are metrics, and a green box terminates the timeline with "MCP joins the Linux Foundation".
- **Why it matters:** This is the primary-source chronology behind the deck's slide-26 MCP timeline, and it is where three of the deck's four MCP numbers break (97 M dated Dec 2025 not Mar 2026; 10,000+ servers not 5,800; no Nov-2024 download baseline). Reproduce it or rebuild the deck's timeline from it.
- **Transcribed text (complete):**
  - Title: "One year of MCP"
  - **NOV 2024** — "1st spec release / Launches with support in Claude"
  - **DEC 2024 – FEB 2025** — right: "Early adoption from Cursor and other AI coding tools"; "MCP presented at the AI Engineer Summit" · left: "2,000+ active public MCP servers"
  - **MAR–MAY 2025** — "2nd spec release / Enterprise auth, HTTP streaming, multimodal content" · right: "ChatGPT, Gemini, and Microsoft Copilot integrate MCP support"; "Google, Microsoft, AWS, and OpenAI commit to MCP collaboration" · left: "1,000+ people register for *MCP Night* in San Francisco"; "4,000+ active public MCP servers"
  - **JUN–JUL 2025** — "3rd spec release / Structured outputs, interactive prompts, hardened security" · right: "Claude launches MCP directory" · left: "2,000+ people take part in the *MCP-Agents Hackathon*"
  - **AUG–OCT 2025** — right: "Enterprise MCP hosting available from Google Cloud, Azure, and Cloudflare"; "Official MCP Registry launches" · left: "*MCP Dev Summit* sells out in London"; "10,000+ active public MCP servers"
  - **NOV–DEC 2025** — "4th spec release / Async tasks, agentic sampling, enterprise discovery" · left: "97 million+ monthly SDK downloads (Python and TypeScript)" · right: "MCP joins the Linux Foundation"

### `anthropic-mcp-agentic-ai-foundation.web/images/9f6a378a1e3592cf8d27447457409ba12284faef-1000x1000.svg`
- Site chrome / decorative. The post's abstract hero illustration (1000×1000 vector, flat `#FAF9F5` shapes), `alt` = the article title. No content to transcribe.

## Raw / preserved excerpts

> Today, we're donating the Model Context Protocol (MCP) to the Agentic AI Foundation (AAIF), a directed fund under the Linux Foundation, co-founded by Anthropic, Block and OpenAI, with support from Google, Microsoft, Amazon Web Services (AWS), Cloudflare, and Bloomberg.

> **Model Context Protocol**
>
> One year ago, we introduced MCP as a universal, open standard for connecting AI applications to external systems. Since then, MCP has achieved incredible adoption:
>
> - Across the ecosystem: There are now more than 10,000 active public MCP servers, covering everything from developer tools to Fortune 500 deployments;
> - Across platforms: MCP has been adopted by ChatGPT, Cursor, Gemini, Microsoft Copilot, Visual Studio Code, and other popular AI products;
> - Across infrastructure: Enterprise-grade infrastructure now exists with deployment support for MCP from providers including AWS, Cloudflare, Google Cloud, and Microsoft Azure.

> We're continuing to invest in MCP's growth. Claude now has a directory with over 75 connectors (powered by MCP), and we recently launched Tool Search and Programmatic Tool Calling capabilities in our API to help optimize production-scale MCP deployments, handling thousands of tools efficiently and reducing latency in complex agent workflows.
>
> MCP now has an official, community-driven Registry for discovering available MCP servers, and the November 25th spec release introduced many new features, including asynchronous operations, statelessness, server identity, and official extensions. There are also official SDKs (Software Development Kits) for MCP in all major programming languages with 97M+ monthly SDK downloads across Python and TypeScript.
>
> Since its inception, we've been committed to ensuring MCP remains open-source, community-driven and vendor-neutral. Today, we further that commitment by donating MCP to the Linux Foundation.

> **The Linux Foundation and the Agentic AI Foundation**
>
> The Linux Foundation is a non-profit organization dedicated to fostering the growth of sustainable, open-source ecosystems through neutral stewardship, community building, and shared infrastructure. It has decades of experience stewarding the most critical and globally-significant open-source projects, including The Linux Kernel, Kubernetes, Node.js, and PyTorch. Importantly, the Linux Foundation has a proven track record in facilitating open collaboration and maintaining vendor neutrality.
>
> The Agentic AI Foundation (AAIF) is a directed fund under the Linux Foundation co-founded by Anthropic, Block and OpenAI, with support from Google, Microsoft, AWS, Cloudflare and Bloomberg. The AAIF aims to ensure agentic AI evolves transparently, collaboratively, and in the public interest through strategic investment, community building, and shared development of open standards.

> **Donating the Model Context Protocol**
>
> Anthropic is donating the Model Context Protocol to the Linux Foundation's new Agentic AI Foundation, where it will join goose by Block and AGENTS.md by OpenAI as founding projects. Bringing these and future projects under the AAIF will foster innovation across the agentic AI ecosystem and ensure these foundational technologies remain neutral, open, and community-driven.
>
> The Model Context Protocol's governance model will remain unchanged: the project's maintainers will continue to prioritize community input and transparent decision-making.

> **The future of MCP**
>
> Open-source software is essential for building a secure and innovative ecosystem for agentic AI. Today's donation to the Linux Foundation demonstrates our commitment to ensuring MCP remains a neutral, open standard. We're excited to continue contributing to MCP and other agentic AI projects through the AAIF.
>
> Learn more about MCP at modelcontextprotocol.io and get involved with the AAIF here.
