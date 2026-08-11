---
source_file: mit-nanda-genai-divide-2025.pdf
source_type: article
ingested_at: 2026-08-11
---

# The GenAI Divide — State of AI in Business 2025 (MIT NANDA)

## Provenance
- Original location: `research/articles/mit-nanda-genai-divide-2025.pdf`
- Format: pdf (26 pages, 923,623 bytes, PDF 1.7, produced with Microsoft Word for Microsoft 365)
- Author / source (if known): MIT NANDA (Project NANDA) — Aditya Challapally, Chris Pease, Ramesh Raskar, Pradyumna Chari. Reviewer: Pradyumna Chari, Project NANDA. PDF metadata author: Aditya Challapally.
- Date of original (if known): **July 2025** (cover date). PDF CreationDate/ModDate: 2025-07-14 04:18:19 UTC. Research period: January–June 2025.
- Extraction: `pdftotext -layout` for body text; exhibit pages rendered at 120 dpi with `pdftoppm` (see *Images / diagrams* — the report's charts are vector objects drawn in Word, not embedded raster figures).

## Key claims

**The headline (verbatim, Executive Summary, pg. 3):**
> "Despite $30–40 billion in enterprise investment into GenAI, this report uncovers a surprising result in that 95% of organizations are getting zero return. The outcomes are so starkly divided across both buyers (enterprises, mid-market, SMBs) and builders (startups, vendors, consultancies) that we call it the GenAI Divide. Just 5% of integrated AI pilots are extracting millions in value, while the vast majority remain stuck with no measurable P&L impact. This divide does not seem to be driven by model quality or regulation, but seems to be determined by approach."

- The 95 % is stated as **"95% of organizations are getting zero return"** and, in §3.2, as **"only 5% of custom enterprise AI tools reach production"** / "The 95% failure rate for enterprise AI solutions". The unit of the 95 % moves between *organizations*, *integrated pilots*, and *custom/task-specific enterprise tools* across the document.
- Adoption is high, transformation is rare: "Over 80 percent of organizations have explored or piloted [ChatGPT and Copilot], and nearly 40 percent report deployment. But these tools primarily enhance individual productivity, not P&L performance."
- Enterprise-grade systems are "being quietly rejected": "Sixty percent of organizations evaluated such tools, but only 20 percent reached pilot stage and just 5 percent reached production."
- The core barrier is **learning**, not infrastructure, regulation, budget or talent: "Most GenAI systems do not retain feedback, adapt to context, or improve over time."
- Four patterns defining the divide (Exec Summary): limited disruption ("Only 2 of 8 major sectors show meaningful structural change"); enterprise paradox (big firms lead in pilot volume, lag in scale-up); investment bias (budgets favour visible top-line functions over high-ROI back office); implementation advantage ("External partnerships see twice the success rate of internal builds").
- Sector disruption: "only two industries (Tech and Media) show clear signs of structural disruption, while seven others remain on the wrong side"; "Seven out of nine major sectors showed significant pilot activity but little to no structural change."
- **Shadow AI economy:** "While only 40% of companies say they purchased an official LLM subscription, workers from over 90% of the companies we surveyed reported regular use of personal AI tools for work tasks. In fact, almost every single person used an LLM in some form for their work."
- Investment concentration: takeaway and research note say **~50 %** of GenAI budgets go to sales & marketing; the body text of the same section says **"approximately 70 percent"** (see *Inconsistencies*).
- Buy beats build: "external partnerships with learning-capable, customized tools reached deployment ~67% of the time, compared to ~33% for internally built tools"; "pilots built via strategic partnerships were 2x as likely to reach full deployment as those built internally."
- Speed: "Top performers reported average timelines of 90 days from pilot to full implementation. Enterprises, by comparison, took nine months or longer." "Enterprises" are defined as firms with over $100 million in annual revenue.
- Workforce: "While most implementations don't drive headcount reduction…"; layoffs attributable to GenAI were "between 5-20% of customer support operations and administrative processing work in these companies"; in Technology and Media, ">80% of executives anticipate reduced hiring volumes within 24 months".
- Agentic AI is positioned as the answer to the learning gap: "Agentic AI, the class of systems that embeds persistent memory and iterative learning by design, directly addresses the learning gap that defines the GenAI Divide."
- The report explicitly promotes **MCP, A2A and NANDA** as the infrastructure of an emerging "Agentic Web" (the authors are the NANDA project — see *Inconsistencies*).

## Definitions and terminology

- **The GenAI Divide** — the gap between the ~5 % of organizations extracting real value from integrated GenAI and the ~95 % getting zero return; framed as determined by *approach*, not model quality or regulation.
- **Successfully implemented** (research note, §3.2) — "for task-specific GenAI tools as ones users or executives have remarked as causing a marked and sustained productivity and/or P&L impact."
- **Success** (methodology, §8.2) — "deployment beyond pilot phase with measurable KPIs. ROI impact measured 6 months post-pilot, adjusted for department size."
- **Enterprise** — "firms with over $100 million in annual revenue."
- **Shadow AI economy** — employees using personal ChatGPT/Claude subscriptions to automate parts of their jobs "often without IT knowledge or approval."
- **Learning gap** — tools that "don't learn, integrate poorly, or match workflows"; no persistent memory, no adaptation from feedback.
- **Prosumers** — power users who experimented with ChatGPT/Claude personally and become champions of sanctioned internal tools.
- **Agentic Web** — "a mesh of interoperable agents and protocols that replaces monolithic applications with dynamic coordination layers," built on MCP, A2A and NANDA.
- **AI Market Disruption Index** — composite 0–5 score per industry over five indicators: market-share volatility among top incumbents (2022–2025); revenue growth of AI-native firms founded after 2020; emergence of new AI-driven business models; changes in user behaviour attributable to GenAI; frequency of executive org changes attributed to AI tooling.
- **NANDA** — "Networked Agents And Decentralized Architecture," an MIT project that "builds on Anthropic's Model Context Protocol (MCP) and the Google/Linux Foundation A2A to create infrastructure for distributed agent intelligence at scale."

## Evidence and examples

### Methodology — exact wording (two places, and they agree)

Front-matter NOTES (pg. 2), verbatim:
> "Methodology: This report is based on a multi-method research design that includes a systematic review of over 300 publicly disclosed AI initiatives, structured interviews with representatives from 52 organizations, and survey responses from 153 senior leaders collected across four major industry conferences."

Appendix §8.2 (pg. 24), verbatim:
> "Methodology: 52 structured interviews across enterprise stakeholders, systematic analysis of 300+ public AI initiatives and announcements, and surveys with 153 leaders. Success defined as deployment beyond pilot phase with measurable KPIs. ROI impact measured 6 months post-pilot, adjusted for department size. Confidence intervals calculated using bootstrap resampling methods where applicable."

So the primary source's three numbers are: **300+ public AI initiatives · 52 organizations interviewed · 153 senior leaders surveyed.**

### Figures cited in the deck, as the source actually states them

| Figure | Source wording | Location |
|---|---|---|
| 95 % | "95% of organizations are getting zero return"; also "The 95% failure rate for enterprise AI solutions"; also "only 5% of custom enterprise AI tools reach production" | Exec Summary pg. 3; §3.2 pg. 6 |
| USD 30–40 bn | "Despite $30–40 billion in enterprise investment into GenAI" | Exec Summary pg. 3 |
| No measurable P&L impact | "Just 5% of integrated AI pilots are extracting millions in value, while the vast majority remain stuck with no measurable P&L impact." | Exec Summary pg. 3 |
| Methodology | 300+ public initiatives · **52** organizations interviewed · **153** senior leaders surveyed | pg. 2 and pg. 24 |
| Date | **July 2025** on the cover | pg. 1 |

### Funnel: investigation → pilot → production (Exhibit, pg. 6)

| Stage | General-Purpose LLMs | Embedded / Task-Specific GenAI |
|---|---|---|
| Investigated | 80 % | 60 % |
| Piloted | 50 % | 20 % |
| Successfully Implemented | 40 % | 5 % |

Research Limitations note attached to this exhibit: "These figures are directionally accurate based on individual interviews rather than official company reporting. Sample sizes vary by category, and success definitions may differ across organizations."

Text adds: "Generic LLM chatbots appear to show high pilot-to-implementation rates (~83%)." (40/50 = 80 %, not 83 % — see *Inconsistencies*.)

### AI Market Disruption Index (Exhibit, pg. 5)

Media & Telecom 2 · Professional Services 1.5 · Healthcare & Pharma 0.5 · Consumer & Retail 0.5 · Financial Services 0.5 · Advanced Industries 0.5 · Energy & Materials 0. **Technology is named in the accompanying table and in the prose as one of the two disrupted sectors but has no bar in the chart.**

Sensitivity analysis: "Technology and Media & Telecom maintained top rankings across all reasonable weighting schemes, while Healthcare and Energy remained consistently low. Professional Services showed the most sensitivity to weighting changes, ranging from 1.2 to 2.1."

### Five Myths About GenAI in the Enterprise (box, pg. 7–8)

1. *AI Will Replace Most Jobs in the Next Few Years* → "Research found limited layoffs from GenAI, and only in industries that are already affected significantly by AI. There is no consensus among executives as to hiring levels over the next 3-5 years."
2. *Generative AI is Transforming Business* → "Adoption is high, but transformation is rare. Only 5% of enterprises have AI tools integrated in workflows at scale and 7 of 9 sectors show no real structural change."
3. *Enterprises are slow in adopting new tech* → "Enterprises are extremely eager to adopt AI and 90% have seriously explored buying an AI solution."
4. *The biggest thing holding back AI is model quality, legal, data, risk* → "What's really holding it back is that most AI tools don't learn and don't integrate well into workflows."
5. *The best enterprises are building their own tools* → "Internal builds fail twice as often."

### Barriers and preferences (exhibit values read off the rendered charts; bars are unlabelled)

- **Top barriers to scaling** (1–10 frequency scale, pg. 11), highest first: Unwillingness to adopt new tools ≈ 9 · Model output quality concerns ≈ 7.5 · Poor user experience ≈ 7 · Lack of executive sponsorship ≈ 6.5 · Challenging change management ≈ 6.5.
- **Why users prefer a generic LLM interface** (pg. 12): "The answers are better" ≈ 85 % · "Already familiar with the interface" ≈ 72 % · "Trust it more" ≈ 64 %.
- **Barriers to core workflow integration** (pg. 13): "It doesn't learn from our feedback" ≈ 66 % · "Too much manual context required each time" ≈ 63 % · "Can't customize it to our specific workflows" ≈ 58 % · "Breaks in edge cases and doesn't adapt" ≈ 52 %. The prose confirms the top two: "Winning startups build systems that learn from feedback (66% of executives want this), retain context (63% demand this)."
- **Perceived fitness for high-stakes work** (pg. 13): complex projects (multi-week, client management) — AI preferred 10 % / human preferred 90 %; quick tasks (emails, summaries, basic analysis) — AI preferred 70 % / human 30 %. Prose: "70% prefer AI for drafting emails, 65% for basic analysis."
- **How executives select GenAI vendors** (pg. 15): A vendor we trust ≈ 90 % · Deep understanding of our workflow ≈ 75 % · Minimal disruption to current tools ≈ 70 % · Clear data boundaries ≈ 65 % · The ability to improve over time ≈ 60 % · Flexibility when things change ≈ 50 %.
- **How leaders discover GenAI solutions** (treemap, pg. 17): existing vendor partnerships 20 % · new integrations / partner referrals 15 % · informal peer recommendations 13 % · board member or advisor referral 10 % · conference demos or panels 9 % · industry publications or webinars 6 % · cold inbound (unlabelled) · other (unlabelled). Labelled shares total 73 %.
- **Deployment share by team structure** (pg. 19): Strategic Partnerships (Buy) 66 % · Internal Development (Build) 33 % · Hybrid (Build-Buy) "Insufficient data to quantify."

### Concrete ROI figures (§6.3, pg. 20)

Front-office wins: lead qualification speed 40 % faster; customer retention 10 % improvement through AI-powered follow-ups and messaging.
Back-office wins: BPO elimination "$2-10M annually in customer service and document processing"; agency spend reduction "30% decrease in external creative and content costs"; risk checks for financial services "$1M saved annually on outsourced risk management".
"Notably, these gains came without material workforce reduction."

### Other quantitative points

- "over 40% of knowledge workers using AI tools personally" (pg. 11).
- "Top-quartile GenAI startups are reaching $1.2M in annualized revenue within 6–12 months of launch" (pg. 16).
- 18-month vendor lock-in horizon: "This 18-month horizon reflects consensus from seventeen procurement and IT sourcing leaders we interviewed, supported by analysis of public procurement disclosures showing enterprise RFP-to-implementation cycles ranging from two to eighteen months" (pg. 18).
- MIT Project Iceberg (cited as reference [1]): "Current automation potential: 2.27% of U.S. labor value. Latent automation exposure: $2.3 trillion in labor value affecting 39 million positions" (pg. 21).
- Successful startup categories: voice AI for call summarization and routing; document automation for contracts and forms; code generation for repetitive engineering tasks. Struggling: "complex internal logic, opaque decision support, or optimization based on proprietary heuristics."

### Named interview quotes (anonymized roles)

- Mid-market manufacturing COO: "The hype on LinkedIn says everything has changed, but in our operations, nothing fundamental has shifted. We're processing some contracts faster, but that's all that has changed."
- CIO: "We've seen dozens of demos this year. Maybe one or two are genuinely useful. The rest are wrappers or science projects."
- Corporate lawyer, mid-sized firm (organization had spent $50,000 on a specialized contract-analysis tool): "Our purchased AI tool provided rigid summaries with limited customization options. With ChatGPT, I can guide the conversation and iterate until I get exactly what I need."
- Same lawyer on sensitive contracts: "It's excellent for brainstorming and first drafts, but it doesn't retain knowledge of client preferences or learn from previous edits. It repeats the same mistakes and requires extensive context input for each session. For high-stakes work, I need a system that accumulates knowledge and improves over time."
- VP of Procurement, Fortune 1000 pharmaceutical: "If I buy a tool to help my team work faster, how do I quantify that impact? How do I justify it to my CEO when it won't directly move revenue or decrease measurable costs?"
- Head of Procurement, global CPG: "We receive dozens of pitches daily about AI-powered procurement tools. However, our established BPO partner already understands our policies and processes. We're more likely to wait for their AI-enhanced version than switch to an unknown vendor."
- CIO, $5B financial services firm: "We're currently evaluating five different GenAI solutions, but whichever system best learns and adapts to our specific processes will ultimately win our business. Once we've invested time in training a system to understand our workflows, the switching costs become prohibitive."
- VP of Operations, mid-market manufacturing: "Our hiring strategy prioritizes candidates who demonstrate AI tool proficiency. Recent graduates often exceed experienced professionals in this capability."

## Inconsistencies / open questions

### Against the deck (`clase-4-agent-fundamentals-v3.pptx.md`)

1. **Methodology numbers do not match — two of three are wrong in the deck.** The deck's source line (row in the figures table, and slide 4) says *"150 entrevistas a ejecutivos, 350 empleados encuestados, 300 despliegues públicos analizados."* The report says **52 structured interviews (organizations), 153 senior leaders surveyed, 300+ public initiatives**. Only the "300 public deployments" survives. The deck's 150/350 look like a garbled memory of 153 (surveyed leaders) and 52 (interviews). *This is the most citable error: the deck inflates the interview base roughly 3× and the survey base roughly 2.3×, and swaps which number is which.*
2. **Attribution: "MIT Media Lab" is wrong.** The deck credits *"MIT Media Lab · Project NANDA"*. The report says "Produced in collaboration with Project NANDA out of MIT" and the cover reads "MIT NANDA". No Media Lab attribution appears anywhere in the PDF. (Project NANDA is led by Ramesh Raskar, who is a Media Lab professor, but the report does not claim Media Lab authorship.)
3. **Date: July 2025, not August 2025.** The deck says *"agosto 2025"* twice. The cover says July 2025 and the PDF was created 14 July 2025. (August 2025 is when the report went viral in the press.)
4. **The unit of the 95 % is not "pilots".** The deck says *"95 % de los pilotos empresariales de IA generativa no produjo impacto medible en el P&L."* The report's headline sentence is "95% of organizations are getting zero return". Elsewhere the same 95 % is applied to *custom/task-specific enterprise tools reaching production* and the complementary "5% of integrated AI pilots are extracting millions in value." The report itself is loose about this; the deck picks one reading and states it as the source's. Defensible, but not verbatim — worth a hedge on the slide ("de las organizaciones" is the safer wording).
5. **USD 30–40 bn: confirmed verbatim** ("Despite $30–40 billion in enterprise investment into GenAI"). No change needed.
6. **The deck's framing "no measurable P&L impact" is supported verbatim** ("remain stuck with no measurable P&L impact"). No change needed.

### Internal to the source

7. **50 % vs 70 % of budgets to sales & marketing.** §3.4 takeaway says "50% of GenAI budgets go to sales and marketing"; the body of the same section says "Sales and marketing functions captured approximately 70 percent of AI budget allocation across organizations in our survey"; the research note under the exhibit reverts to "~50% to Sales & Marketing"; §6.3 says "Despite 50% of AI budgets flowing to sales and marketing". Three 50s and one 70 — the 70 is almost certainly a typo, but the source is self-contradictory.
8. **"2 of 8 major sectors" vs "7 of 9 sectors".** The Executive Summary says "Only 2 of 8 major sectors show meaningful structural change"; §3.1, §3.2 and Myth 2 say seven of nine. The disruption chart plots only seven industries and **omits Technology entirely**, despite Technology being named as one of the two disrupted sectors.
9. **~83 % pilot-to-implementation for generic LLMs** doesn't match its own exhibit (40 % implemented / 50 % piloted = 80 %).
10. **Conflict of interest, stated openly enough to be checkable:** the report's forward-looking sections and conclusion promote MCP, A2A and **NANDA** as the infrastructure of the "Agentic Web," and the acknowledgments confirm the report was produced by Project NANDA, which builds that infrastructure. The 95 % finding and the recommendation ("agentic systems with persistent memory") therefore point at the authors' own project. Flag if the class cites the report as a neutral audit.
11. **The report's own limitations are extensive and should be quoted if the 95 % is used as a hard number:** "These figures are directionally accurate based on individual interviews rather than official company reporting"; "Our sample may not fully represent all enterprise segments or geographic regions"; "Selection bias possible"; "Six-month observation period may be insufficient to fully assess 'successful deployment' for complex enterprise systems, potentially understating success rates"; "Build vs. buy percentages based on interview responses rather than comprehensive market data"; "The correlation between external partnerships and success does not necessarily prove causation."
12. Survey respondents were "collected across four major industry conferences" — a convenience sample, not a panel. Not a probability sample of enterprises.
13. Several exhibits (barriers, user preference drivers, workflow barriers, vendor selection) carry **no data labels**; the values in *Evidence and examples* above are measured off the rendered bars and are approximate (±2 pts), except where the prose independently confirms them (66 %, 63 %).
14. The "Cold Inbound" and "Other" tiles in the discovery treemap have no percentages; labelled shares sum to 73 %.
15. Reference [1] is a bare title — "Project Iceberg - Are you living under the Agentic API?" — with no URL or citation.

## Images / diagrams

The report's exhibits are **vector objects drawn in Word, not embedded raster figures**; `pdfimages` finds only a repeating decorative page badge and two cover-art rasters. The pages carrying exhibits were therefore rendered at 120 dpi with `pdftoppm` and stored as full-page PNGs. Each file below is a full page, not a cropped figure.

### `mit-nanda-genai-divide-2025.pdf/images/page-01-cover.png`
- **Depiction:** Report cover. Pale-blue gradient field, MIT wordmark top-left, title "The GenAI Divide / STATE OF AI IN BUSINESS 2025", byline "MIT NANDA — Aditya Challapally, Chris Pease, Ramesh Raskar, Pradyumna Chari, July 2025".
- **Why it matters:** The single cleanest citation artefact for the class: it shows "MIT NANDA" (not MIT Media Lab) and "July 2025" (not August 2025), both of which the deck states differently.
- **Transcribed text:** "The GenAI Divide / STATE OF AI IN BUSINESS 2025 / MIT NANDA / Aditya Challapally / Chris Pease / Ramesh Raskar / Pradyumna Chari / July 2025"

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p05-disruption-by-industry.png`
- **Depiction:** Horizontal bar chart "GenAI disruption varies sharply by industry" (0–4 scale) plus the "Description of GenAI disruption" table.
- **Why it matters:** The evidence base for "only two sectors were actually disrupted" — and the visible proof that Technology is missing from the chart.
- **Transcribed text:** Bars — Energy & Materials 0; Advanced Industries 0.5; Financial Services 0.5; Consumer & Retail 0.5; Healthcare & Pharma 0.5; Professional Services 1.5; Media & Telecom 2. Table — Technology: "New challengers gaining ground (e.g., Cursor vs Copilot); shifts in workflows"; Media & Telecom: "Rise of AI-native content; shifting ad dynamics; incumbents still growing"; Professional Services: "Efficiency gains; client delivery remains largely unchanged"; Healthcare & Pharma: "Documentation/transcription pilots; clinical models unchanged"; Consumer & Retail: "Support automation; limited impact on loyalty or leaders"; Financial Services: "Backend automation; customer relationships stable"; Advanced Industries: "Maintenance pilots; no major supply chain shifts"; Energy & Materials: "Near-zero adoption; minimal experimentation".

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p06-pilot-to-production-chasm.png`
- **Depiction:** Grouped column chart, "The steep drop from pilots to production for task-specific GenAI tools reveals the GenAI divide," two series (General-Purpose LLMs, Embedded or Task-Specific GenAI) across three stages.
- **Why it matters:** This is where the 95 % actually lives as a chart — 5 % of task-specific tools reach "Successfully Implemented". It is the strongest single visual for the class's opening poll reveal.
- **Transcribed text:** Investigated: 80 % / 60 %. Piloted: 50 % / 20 %. Successfully Implemented: 40 % / 5 %. Research Limitations note: "These figures are directionally accurate based on individual interviews rather than official company reporting."

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p08-shadow-ai-economy.png`
- **Depiction:** Two stacked horizontal bars, "the shadow AI economy, employee usage far outpaces official adoption."
- **Why it matters:** The counterpoint to the 95 %: individual adoption works where institutional adoption fails. Directly usable for the class's management argument.
- **Transcribed text:** "Companies who have purchased LLM subscription, 40%" / "Employees who use LLMs regularly, 90%".

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p09-investment-distribution.png`
- **Depiction:** Treemap "GenAI Investment Distribution by Function" — four blocks (Sales & Marketing, Operations, Customer Service, Finance & Procurement) subdivided into use cases. **No percentages are printed anywhere on the treemap.**
- **Why it matters:** The chart cannot arbitrate the 50 %-vs-70 % contradiction in the surrounding text; visually Sales & Marketing occupies roughly half the area, siding with 50 %.
- **Transcribed text:** Sales & Marketing — AI-generated outbound emails, Smart lead scoring, Personalized content for campaigns, Follow-up automation, AI-based competitor analysis, Social sentiment analysis. Operations — Internal workflow orchestration, Document summarization, Dynamic resource allocation, Process compliance monitoring. Customer Service — Call summarization and routing, AI-powered chatbots, Smart ticket routing. Finance & Procurement — Contract classification and tagging, Supplier risk alerts, AP/AR automation.

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p11-barriers-to-scaling.png`
- **Depiction:** Horizontal bar chart "Why GenAI pilots fail: top barriers to scaling AI in the enterprise," 1–10 frequency scale, five unlabelled bars.
- **Why it matters:** Ranks *adoption resistance* above *model quality* — the class's "the bottleneck is management, not the model" beat.
- **Transcribed text:** "Unwillingness to adopt new tools" ≈ 9; "Model output quality concerns" ≈ 7.5; "Poor user experience" ≈ 7; "Lack of executive sponsorship" ≈ 6.5; "Challenging change management" ≈ 6.5. (Bar values read off the render; no data labels in the source.) Research Note: "These scores reflect reported frequency rather than objective measurement of barrier impact."

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p12-user-preference-drivers.png`
- **Depiction:** Horizontal bar chart "User Preference Drivers: Generic LLM Interface vs. Integrated Tool," three unlabelled bars on a 0–90 % axis. Page also carries the corporate-lawyer quote.
- **Why it matters:** Explains why the $50,000 tool loses to the $20/month one.
- **Transcribed text:** "The answers are better" ≈ 85 %; "Already familiar with the interface" ≈ 72 %; "Trust it more" ≈ 64 %. (Read off the render.)

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p13-workflow-barriers-and-high-stakes-fitness.png`
- **Depiction:** Two exhibits on one page — "Barriers to core workflow integration" (four unlabelled bars, 0–70 % axis) and "Perceived Fitness for High-Stakes Work" (two 100 %-stacked bars, labelled).
- **Why it matters:** The 90/10 split for complex work is the report's cleanest statement of where agents currently fail, and pairs directly with the class's compounding-reliability slide.
- **Transcribed text:** Barriers — "It doesn't learn from our feedback" ≈ 66 %; "Too much manual context required each time" ≈ 63 %; "Can't customize it to our specific workflows" ≈ 58 %; "Breaks in edge cases and doesn't adapt" ≈ 52 %. Fitness ("Would you assign this task to AI or a junior colleague?") — Complex projects (multi-week work, client management): AI Preferred 10 %, Human Preferred 90 %. Quick tasks (emails, summaries, basic analysis): AI Preferred 70 %, Human Preferred 30 %.

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p15-how-executives-select-vendors.png`
- **Depiction:** Horizontal bar chart "How executives select GenAI vendors" (six unlabelled bars, 0–100 % axis) plus the "Direct quotes" table.
- **Why it matters:** Trust and workflow fit beat capability — the buy-side checklist the class hands students.
- **Transcribed text:** "A vendor we trust" ≈ 90 %; "Deep understanding of our workflow" ≈ 75 %; "Minimal disruption to current tools" ≈ 70 %; "Clear data boundaries" ≈ 65 %; "The ability to improve over time" ≈ 60 %; "Flexibility when things change" ≈ 50 %. Quotes table as reproduced in *Raw / preserved excerpts*.

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p17-how-leaders-discover-solutions.png`
- **Depiction:** Treemap "How leaders discover GenAI solutions," grouped into Vendor Relationships, Peer Networks, Events & Media, Internal Processes.
- **Why it matters:** Quantifies that referral beats product — supports the "agent washing" / procurement-hygiene thread shared with the Gartner record.
- **Transcribed text:** Existing vendor partnerships 20 %; New integrations / partner referrals 15 %; Informal peer recommendations 13 %; Board member or advisor referral 10 %; Conference demos or panels 9 %; Industry publications or webinars 6 %; Cold Inbound (no %); Other (no %).

### `mit-nanda-genai-divide-2025.pdf/images/exhibit-p19-team-structures.png`
- **Depiction:** Text table with in-line bar glyphs, "% of Deployments" by team structure, plus the two limitation notes.
- **Why it matters:** The buy-vs-build number (66 % vs 33 %) and, immediately under it, the source's own warning that this is correlation, not causation — a good honesty beat for a business-school audience.
- **Transcribed text:** "Strategic Partnerships (Buy) 66% — Procure external tools, co-develop with vendors"; "Internal Development (Build) 33% — Build and maintain GenAI tools fully in-house"; "Hybrid (Build-Buy) — Insufficient data to quantify — Internal team co-develops with an external vendor". Notes: "These percentages reflect our interview sample of 52 organizations and may not represent broader market patterns."; "These success rate differences may reflect organizational capabilities rather than implementation approach alone… The correlation between external partnerships and success does not necessarily prove causation."

### `mit-nanda-genai-divide-2025.pdf/images/page-badge-glow.png`
- Decorative page chrome — the 185×185 cyan radial glow behind the "pg. N" badge, repeated on all 26 pages. Extracted once, no content. Not a figure.

## Raw / preserved excerpts

### Front matter (pg. 2), verbatim

> NOTES
> Preliminary Findings from AI Implementation Research from Project NANDA
> Reviewers: Pradyumna Chari, Project NANDA
> Research Period: January – June 2025
> Methodology: This report is based on a multi-method research design that includes a systematic review of over 300 publicly disclosed AI initiatives, structured interviews with representatives from 52 organizations, and survey responses from 153 senior leaders collected across four major industry conferences.
> Disclaimer: The views expressed in this report are solely those of the authors and reviewers and do not reflect the positions of any affiliated employers.
> Confidentiality Note: All company-specific data and quotes have been anonymized to maintain compliance with corporate disclosure policies and confidentiality agreements, ensure neutrality, and prevent any perception of commercial advancement or opinion.

### Executive Summary (pg. 3), verbatim and complete

> Despite $30–40 billion in enterprise investment into GenAI, this report uncovers a surprising result in that 95% of organizations are getting zero return. The outcomes are so starkly divided across both buyers (enterprises, mid-market, SMBs) and builders (startups, vendors, consultancies) that we call it the GenAI Divide. Just 5% of integrated AI pilots are extracting millions in value, while the vast majority remain stuck with no measurable P&L impact. This divide does not seem to be driven by model quality or regulation, but seems to be determined by approach.
>
> Tools like ChatGPT and Copilot are widely adopted. Over 80 percent of organizations have explored or piloted them, and nearly 40 percent report deployment. But these tools primarily enhance individual productivity, not P&L performance. Meanwhile, enterprise-grade systems, custom or vendor-sold, are being quietly rejected. Sixty percent of organizations evaluated such tools, but only 20 percent reached pilot stage and just 5 percent reached production. Most fail due to brittle workflows, lack of contextual learning, and misalignment with day-to-day operations.
>
> From our interviews, surveys, and analysis of 300 public implementations, four patterns emerged that define the GenAI Divide:
> • Limited disruption: Only 2 of 8 major sectors show meaningful structural change
> • Enterprise paradox: Big firms lead in pilot volume but lag in scale-up
> • Investment bias: Budgets favor visible, top-line functions over high-ROI back office
> • Implementation advantage: External partnerships see twice the success rate of internal builds
>
> The core barrier to scaling is not infrastructure, regulation, or talent. It is learning. Most GenAI systems do not retain feedback, adapt to context, or improve over time.
>
> A small group of vendors and buyers are achieving faster progress by addressing these limitations directly. Buyers who succeed demand process-specific customization and evaluate tools based on business outcomes rather than software benchmarks. They expect systems that integrate with existing processes and improve over time. Vendors meeting these expectations are securing multi-million-dollar deployments within months.
>
> While most implementations don't drive headcount reduction, organizations that have crossed the GenAI Divide are beginning to see selective workforce impacts in customer support, software engineering, and administrative functions. In addition, the highest-performing organizations report measurable savings from reduced BPO spending and external agency use, particularly in back-office operations. Others cite improved customer retention and sales conversion through automated outreach and intelligent follow-up systems. These early results suggest that learning-capable systems, when targeted at specific processes, can deliver real value, even without major organizational restructuring.

### §3.2, the 95 % restated (pg. 6), verbatim

> The 95% failure rate for enterprise AI solutions represents the clearest manifestation of the GenAI Divide. Organizations stuck on the wrong side continue investing in static tools that can't adapt to their workflows, while those crossing the divide focus on learning-capable systems.
>
> Generic LLM chatbots appear to show high pilot-to-implementation rates (~83%). However, this masks a deeper split in perceived value and reveals why most organizations remain trapped on the wrong side of the divide.

> Enterprises, defined here as firms with over $100 million in annual revenue, lead in pilot count and allocate more staff to AI-related initiatives. Yet this intensity has not translated into success. These organizations report the lowest rates of pilot-to-scale conversion.
> By contrast, mid-market companies moved faster and more decisively. Top performers reported average timelines of 90 days from pilot to full implementation. Enterprises, by comparison, took nine months or longer.

### §3.3 Shadow AI economy (pg. 8), verbatim

> The scale is remarkable. While only 40% of companies say they purchased an official LLM subscription, workers from over 90% of the companies we surveyed reported regular use of personal AI tools for work tasks. In fact, almost every single person used an LLM in some form for their work.
>
> In many cases, shadow AI users reported using LLMs multiples times a day every day of their weekly workload through personal tools, while their companies' official AI initiatives remained stalled in pilot phase.

### §3.4 the 70 % sentence (pg. 9), verbatim — note the contradiction with the takeaway

> Takeaway: Investment allocation reveals the GenAI Divide in action, 50% of GenAI budgets go to sales and marketing, but back-office automation often yields better ROI.

> In terms of functional focus, investment in GenAI tools is heavily concentrated. As GenAI spend is not yet formally quantified across organizations, we asked executives to allocate a hypothetical $100 to different functions. Sales and marketing functions captured approximately 70 percent of AI budget allocation across organizations in our survey.

> Research Notes: While the general functional allocation of GenAI investment (e.g., ~50% to Sales & Marketing) was relatively consistent across executive interviews, the sub-category and use-case breakdowns should be treated as directional at best.

### §4.3 agentic AI as the answer (pg. 13), verbatim

> Agentic AI, the class of systems that embeds persistent memory and iterative learning by design, directly addresses the learning gap that defines the GenAI Divide. Unlike current systems that require full context each time, agentic systems maintain persistent memory, learn from interactions, and can autonomously orchestrate complex workflows. Early enterprise experiments with customer service agents that handle complete inquiries end-to-end, financial processing agents that monitor and approve routine transactions, and sales pipeline agents that track engagement across channels demonstrate how autonomy and memory address the core gaps enterprises identify.

Positioning table (pg. 13):

| | Low Memory / Learning | High Memory / Learning |
|---|---|---|
| **Low Customization** | Copilot, GPT wrappers | ChatGPT w/ memory (beta) |
| **High Customization** | Internal builds (fragile) | Agentic workflows, vertical SaaS |

### §5.3 the narrowing window, incl. the MCP/A2A/NANDA passage (pg. 18), verbatim

> The infrastructure to support this transition is emerging through frameworks like Model Context Protocol (MCP), Agent-to-Agent (A2A), and NANDA, which enable agent interoperability and coordination. These protocols create market competition and cost efficiencies by allowing specialized agents to work together rather than requiring monolithic systems. And these frameworks form the foundation of the emerging Agentic Web, a mesh of interoperable agents and protocols that replaces monolithic applications with dynamic coordination layers.
>
> In the next few quarters, several enterprises will lock in vendor relationships that will be nearly impossible to unwind. This 18-month horizon reflects consensus from seventeen procurement and IT sourcing leaders we interviewed, supported by analysis of public procurement disclosures showing enterprise RFP-to-implementation cycles ranging from two to eighteen months.

### §6 buy vs build (pg. 18–19), verbatim

> In our sample, external partnerships with learning-capable, customized tools reached deployment ~67% of the time, compared to ~33% for internally built tools. While these figures reflect self-reported outcomes and may not account for all confounding variables, the magnitude of difference was consistent across interviewees.

> Important Limitation: These success rate differences may reflect organizational capabilities rather than implementation approach alone. Organizations choosing external partnerships may have different risk tolerance, procurement sophistication, or internal technical capacity than those building internally. The correlation between external partnerships and success does not necessarily prove causation.

### §6.2 buyer practices (pg. 18), verbatim list

> • Demanded deep customization aligned to internal processes and data
> • Benchmarked tools on operational outcomes, not model benchmarks
> • Partnered through early-stage failures, treating deployment as co-evolution
> • Sourced AI initiatives from frontline managers, not central labs

> Many of the strongest enterprise deployments began with power users, employees who had already experimented with tools like ChatGPT or Claude for personal productivity. These "prosumers" intuitively understood GenAI's capabilities and limits, and became early champions of internally sanctioned solutions.

### §6.4 workforce (pg. 21), verbatim

> Our analysis reveals that GenAI-driven workforce reductions concentrate in functions historically treated as non-core business activities: customer support operations, administrative processing, and standardized development tasks. These roles exhibited vulnerability prior to AI implementation due to their outsourced status and process standardization. Executives were hesitant to reveal the scope of layoffs due to AI but it was between 5-20% of customer support operations and administrative processing work in these companies.

> Conversely, in Technology and Media sectors where GenAI has demonstrated measurable impact, >80% of executives anticipate reduced hiring volumes within 24 months.
> Critical finding: This dynamic remains concentrated among advanced AI adopters, and only in industries that are currently experiencing significant disruption with GenAI (tech, media).

> MIT's Project Iceberg analysis provides quantitative context for potential automation exposure:
> Current automation potential: 2.27% of U.S. labor value
> Latent automation exposure: $2.3 trillion in labor value affecting 39 million positions

### §6.5 Beyond agents: the Agentic Web (pg. 22), verbatim

> The infrastructure foundations for this transformation are already emerging through protocols like Model Context Protocol (MCP), Agent-to-Agent (A2A), and NANDA, which enable not just agent interoperability but autonomous web navigation. In an agentic web, systems will autonomously discover optimal vendors and evaluate solutions without human research, establish dynamic API integrations in real-time without pre-built connectors, execute trustless transactions through blockchain-enabled smart contracts, and develop emergent workflows that self-optimize across multiple platforms and organizational boundaries.

### §7 Conclusion (pg. 23), verbatim extract

> Organizations that successfully cross the GenAI Divide do three things differently: they buy rather than build, empower line managers rather than central labs, and select tools that integrate deeply while adapting over time.

> For organizations currently trapped on the wrong side, the path forward is clear: stop investing in static tools that require constant prompting, start partnering with vendors who offer custom systems, and focus on workflow integration over flashy demos. The GenAI Divide is not permanent, but crossing it requires fundamentally different choices about technology, partnerships, and organizational design.

### §8.1 Acknowledgments (pg. 23), verbatim

> Produced in collaboration with Project NANDA out of MIT: NANDA (Networked Agents And Decentralized Architecture) builds on Anthropic's Model Context Protocol (MCP) and the Google/Linux Foundation A2A to create infrastructure for distributed agent intelligence at scale. Our research focuses on translating AI capabilities into measurable business outcomes across enterprise and mid-market organizations.

### §8.2 Methodology and limitations (pg. 24), verbatim and complete

> Methodology: 52 structured interviews across enterprise stakeholders, systematic analysis of 300+ public AI initiatives and announcements, and surveys with 153 leaders. Success defined as deployment beyond pilot phase with measurable KPIs. ROI impact measured 6 months post-pilot, adjusted for department size. Confidence intervals calculated using bootstrap resampling methods where applicable.
>
> Sample Limitations:
> • Our sample may not fully represent all enterprise segments or geographic regions
> • Organizations willing to discuss AI implementation challenges may systematically differ from those declining participation, potentially creating bias toward either more experimental or more cautious adopters
> • Selection bias possible in organizations willing to participate in AI research
> • Success metrics vary significantly across organizations and industries, limiting direct comparisons
>
> Methodological Constraints:
> • Industry disruption scores reflect publicly observable patterns and may not capture private or emerging developments
> • Build vs. buy percentages based on interview responses rather than comprehensive market data
> • ROI measurements complicated by concurrent operational improvements and external economic factors
> • Six-month observation period may be insufficient to fully assess "successful deployment" for complex enterprise systems, potentially understating success rates for longer-term implementations
>
> External Factors Not Fully Addressed:
> • Regulatory constraints affecting adoption

### §8.3 Research instruments (pg. 24–26), verbatim

> This study used two semi-structured protocols:
> • Executive interviews focused on investment decisions, organizational design, and vendor selection
> • Functional leader interviews explored user preferences, workflow fit, and friction in daily usage
> A lightweight survey supplemented these interviews with quantifiable input on tool adoption, satisfaction, and barriers.

Executive Interview Questionnaire — Focus: Strategy, investment, procurement, outcomes:
1. Has your organization allocated a dedicated budget for GenAI initiatives? 2. Which business functions are currently prioritized? 3. Are there specific use cases identified for GenAI in your org? 4. Do you primarily build internally, partner externally, or take a hybrid approach? 5. What drives that decision, cost, risk, timeline, control, etc.? 6. How many GenAI pilots have been launched since Jan 2024? 7. Of those, how many are now deployed at scale? 8. What were the major barriers that stalled scale-up? 9. How do you evaluate potential GenAI vendors or partners? 10. What are the most important selection criteria (e.g., trust, integration, data control)? 11. How do referrals or ecosystem partners factor into decisions? 12. Have you observed measurable ROI from any GenAI deployment? 13. Which metrics (cost savings, productivity, customer retention) were used? 14. Were there specific back-office or front-office gains? 15. Have you reduced headcount due to GenAI? 16. Who leads implementation efforts (e.g., IT, line managers, AI CoE)? 17. How are responsibilities distributed across teams?

Functional Leader / User Interview Questionnaire — Focus: Tool usability, friction, and performance in day-to-day workflows:
1. Do you personally use GenAI tools like ChatGPT or Claude? For what tasks? 2. Do you use internal GenAI tools at work? How do they compare? 3. What GenAI tools have been introduced by your organization? 4. How frequently do you use them? 5. What's working well? What's frustrating? 6. Do these tools integrate with your core systems (e.g., CRM, internal portals)? 7. Do they adapt to your workflow over time or feel static? 8. Have you seen them improve from user feedback? 9. For [X use case: email, doc drafting, research, etc.], would you prefer AI or a human colleague? 10. What kinds of tasks do you trust AI with? What kinds do you avoid? 11. What stops you or your colleagues from using these tools more often? 12. Are training, UX, or trust in outputs major issues?

> [1] Project Iceberg - Are you living under the Agentic API?

### Vendor-selection quote table (pg. 15), verbatim

| What They Want | Direct Quotes |
|---|---|
| A vendor we (they) trust | "We're more likely to wait for our existing partner to add AI than gamble on a startup." |
| Deep understanding of our workflow | "Most vendors don't get how our approvals or data flows work" |
| Minimal disruption to current tools | "If it doesn't plug into Salesforce or our internal systems, no one's going to use it." |
| Clear data boundaries | "I can't risk client data mixing with someone else's model, even if the vendor says it's fine." |
| The ability to improve over time | "It's useful the first week, but then it just repeats the same mistakes. Why would I use that?" |
| Flexibility when things change | "Our process evolves every quarter. If the AI can't adapt, we're back to spreadsheets." |

### Startup scope/execution matrix (pg. 16), verbatim

| | Narrow Scope | Broad Scope |
|---|---|---|
| **Simple Execution** | Fast wins (Spend Categorization, Contract Review) | Partial pilots (Supplier Risk Monitoring) |
| **Complex Execution** | Early pilots (Negotiation Bots) | Fails (Full Procurement Orchestration) |
