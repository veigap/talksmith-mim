---
source_file: gartner-agentic-ai-cancelaciones (web capture folder)
source_type: web-capture
ingested_at: 2026-08-11
---

# Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027

## Provenance
- Original location: `research/web/gartner-agentic-ai-cancelaciones/`
- Format: html → markdown transcription only (**partial capture**: `metadata.yaml` + `page.md`; **no `original.html`, no `assets/`**)
- URL: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- Author / source (if known): Gartner, Inc. — press release. Named analyst: **Anushree Verma, Senior Director Analyst**. Media contact: Emma Keen.
- Date of original (if known): **June 25, 2025** (dateline: "SYDNEY, Australia, June 25, 2025")
- Fetched at: 2026-08-11T21:20:00Z · `capture_method: "session web-fetch (el fetcher directo fue rechazado: HTTP 403 Forbidden)"` · `byte_size: 0` · `original_html: absent`

## Key claims

- **Headline prediction, verbatim:** "Over 40% of agentic AI projects will be canceled by the end of 2027, due to escalating costs, unclear business value or inadequate risk controls, according to Gartner, Inc."
- The three causes are exactly as the deck states them: **escalating costs · unclear business value · inadequate risk controls**.
- Diagnosis: "Most agentic AI projects right now are early stage experiments or proof of concepts that are mostly driven by hype and are often misapplied" (Verma).
- **Agent washing:** "Many vendors are contributing to the hype by engaging in 'agent washing' — the rebranding of existing products, such as AI assistants, robotic process automation (RPA) and chatbots, without substantial agentic capabilities."
- **The ~130 figure, verbatim:** "Gartner estimates only about 130 of the thousands of agentic AI vendors are real."
- Capability limit: "Most agentic AI propositions lack significant value or return on investment (ROI), as current models don't have the maturity and agency to autonomously achieve complex business goals or follow nuanced instructions over time. Many use cases positioned as agentic today don't require agentic implementations."
- Forward predictions: "at least **15% of day-to-day work decisions** will be made autonomously through agentic AI **by 2028**, up from 0% in 2024"; "**33% of enterprise software applications** will include agentic AI **by 2028**, up from less than 1% in 2024."
- Guidance: pursue agentic AI "only … where it delivers clear value or ROI"; "Integrating agents into legacy systems can be technically complex, often disrupting workflows and requiring costly modifications. In many cases, rethinking workflows with agentic AI from the ground up is the ideal path to successful implementation."
- Closing management prescription (verbatim): "To get real value from agentic AI, organizations must focus on enterprise productivity, rather than just individual task augmentation. They can start by using AI agents when decisions are needed, automation for routine workflows and assistants for simple retrieval. It's about driving business value through cost, quality, speed and scale."

## Definitions and terminology

- **Agent washing** — "the rebranding of existing products, such as AI assistants, robotic process automation (RPA) and chatbots, without substantial agentic capabilities."
- **The three-way tool taxonomy Gartner recommends** (usable verbatim as a decision rule for the class): **AI agents** when decisions are needed · **automation** for routine workflows · **assistants** for simple retrieval.
- **"Real" agentic vendors** — the ~130; the term is Gartner's, defined only implicitly against agent washing.
- Underlying report for Gartner clients: *Emerging Tech: Avoid Agentic AI Failure: Build Success Using Right Use Cases*.

## Evidence and examples

**The one piece of survey data in the release, verbatim:**

> "According to a **January 2025 Gartner poll of 3,412 webinar attendees**, 19% said their organization had made significant investments in agentic AI, 42% had made conservative investments, 8% no investments, with the remaining 31% taking a wait-and-see approach or unsure."

| Investment posture (Jan 2025 poll, n = 3,412 webinar attendees) | Share |
|---|---|
| Significant investments in agentic AI | 19 % |
| Conservative investments | 42 % |
| No investments | 8 % |
| Wait-and-see or unsure | 31 % |

Other quantified claims: >40 % of agentic AI projects canceled by end-2027 · ~130 real vendors out of thousands · ≥15 % of day-to-day work decisions autonomous by 2028 (from 0 % in 2024) · 33 % of enterprise software applications include agentic AI by 2028 (from <1 % in 2024).

## Inconsistencies / open questions

### Against the deck (`clase-4-agent-fundamentals-v3.pptx.md`)

1. **"3.400 organisations" is a misdescription of the sample — and the sample is attached to the wrong claim.** The deck's figures table reads *"+40 % … | Gartner, jun 2025 · 3.400 organizaciones"*. The release says **3,412 webinar attendees**, not 3,400 organisations — attendees are individuals, self-selected into a Gartner webinar, and several may come from one organisation. Worse, **that poll is not the basis of the 40 % prediction at all**: it measures how much organisations have *invested* in agentic AI (19/42/8/31), while the >40 % cancellation figure is a Gartner *forecast* with no stated sample in the release. Citing "3,400 organisations" as the evidentiary base for the 40 % is a double error — wrong unit and wrong claim.
2. **The 40 % figure itself, the end-2027 horizon and the three causes are confirmed verbatim.** No change needed to the substance of that slide, only to its source line.
3. **The ~130 figure is confirmed verbatim** — "only about 130 of the thousands of agentic AI vendors are real" — and the deck's gloss ("el resto renombró chatbots, asistentes y RPA que ya tenía") is a faithful paraphrase of the agent-washing sentence. Cleanest citation in the deck.
4. **Date confirmed:** June 25, 2025 (deck says "jun 2025").
5. **Available and unused by the deck:** the 15 %-of-decisions-by-2028 and 33 %-of-enterprise-apps-by-2028 predictions, and the agents/automation/assistants decision rule — all directly on-theme for a management class and all citable to the same press release.

### Other

6. **Provenance limitation — no `original.html`.** The direct fetcher was rejected with **HTTP 403 Forbidden** (Gartner anti-bot protection), so the page was captured through the session's web-fetch tool and only a Markdown transcription exists. `metadata.yaml` records `byte_size: 0` and `original_html: absent`. The transcription states it is a transcription and not a summary, but **it cannot be re-verified against a stored raw HTML copy from within this repo** — anyone re-checking a quote must re-fetch the URL. Treat quotes here as high-confidence but not byte-verified.
7. No images or assets were captured (`assets: []`); the companion folder is empty. Whether the live page carries a chart is unknown.
8. The release gives no methodology for the >40 % forecast — no sample, no model, no confidence interval. It is an analyst prediction, and the class should present it as such rather than as a measurement.
9. The "~130 real vendors" estimate is likewise unmethodologised; "thousands" is not quantified, so the implied ratio (~130 / several thousand) is directional only.

## Images / diagrams

No images. The capture contains no `assets/` folder (`assets: []` in `metadata.yaml`) because the partial fetch path retrieved text only. The companion folder `gartner-agentic-ai-cancelaciones.web/images/` exists and is empty.

## Raw / preserved excerpts

Complete transcription as captured (`page.md`), verbatim:

> **SYDNEY, Australia, June 25, 2025**
>
> Over 40% of agentic AI projects will be canceled by the end of 2027, due to escalating costs, unclear business value or inadequate risk controls, according to Gartner, Inc.
>
> > "Most agentic AI projects right now are early stage experiments or proof of concepts that are mostly driven by hype and are often misapplied," said **Anushree Verma, Senior Director Analyst, Gartner**. "This can blind organizations to the real cost and complexity of deploying AI agents at scale, stalling projects from moving into production. They need to cut through the hype to make careful, strategic decisions about where and how they apply this emerging technology."
>
> According to a **January 2025 Gartner poll of 3,412 webinar attendees**, 19% said their organization had made significant investments in agentic AI, 42% had made conservative investments, 8% no investments, with the remaining 31% taking a wait-and-see approach or unsure.
>
> Many vendors are contributing to the hype by engaging in **"agent washing"** — the rebranding of existing products, such as AI assistants, robotic process automation (RPA) and chatbots, without substantial agentic capabilities. **Gartner estimates only about 130 of the thousands of agentic AI vendors are real.**
>
> > "Most agentic AI propositions lack significant value or return on investment (ROI), as current models don't have the maturity and agency to autonomously achieve complex business goals or follow nuanced instructions over time," said Verma. "Many use cases positioned as agentic today don't require agentic implementations."
>
> ## Realizing Business Value
>
> Despite these initial challenges, the trend toward agentic AI represents a leap forward in AI capabilities and market opportunity. Agentic AI will provide new means to enhance resource efficiency, automate complex tasks and introduce new business innovations, beyond the capabilities of scripted automation bots and virtual assistants.
>
> Gartner predicts **at least 15% of day-to-day work decisions will be made autonomously through agentic AI by 2028**, up from 0% in 2024. In addition, **33% of enterprise software applications will include agentic AI by 2028**, up from less than 1% in 2024.
>
> In this early stage, Gartner recommends agentic AI only be pursued where it delivers clear value or ROI. Integrating agents into legacy systems can be technically complex, often disrupting workflows and requiring costly modifications. **In many cases, rethinking workflows with agentic AI from the ground up is the ideal path to successful implementation.**
>
> > "To get real value from agentic AI, organizations must focus on enterprise productivity, rather than just individual task augmentation," said Verma. "They can start by using AI agents when decisions are needed, automation for routine workflows and assistants for simple retrieval. It's about driving business value through cost, quality, speed and scale."
>
> Gartner clients can read more in the report *Emerging Tech: Avoid Agentic AI Failure: Build Success Using Right Use Cases*.
>
> ## Media contact
>
> Emma Keen, Gartner — emma.keen@gartner.com

Capture note carried in `page.md`, verbatim:

> "Captura vía la herramienta de fetch de la sesión. El fetcher directo recibió HTTP 403 (protección anti-bot), así que no hay `original.html`. El texto de abajo es la transcripción del comunicado, no un resumen."
