---
source_file: anthropic-economic-index (web capture folder)
source_type: web-capture
ingested_at: 2026-08-11
---

# The Anthropic Economic Index (landing page / interactive dashboard)

## Provenance
- Original location: `research/web/anthropic-economic-index/`
- Format: html (full capture — `metadata.yaml` + `original.html` 289,581 bytes + `page.md` + `assets/`)
- URL: https://www.anthropic.com/economic-index
- Author / source (if known): Anthropic
- Date of original (if known): page states "**Last updated: Jun 26, 2026**". The embedded dataset is titled "**Dataset 4 - Release 03-24-2026**" (created 2026-03-19, launched 2026-03-24), with a download bundle named `release-2026-06-26.zip`.
- Fetched at: 2026-08-11T21:19:56Z · HTTP 200 · full capture

**Extraction warning — read before citing this record.** The captured page is a **client-rendered interactive dashboard, not an article**. The extracted `page.md` is 786 characters and its entire body is the title, the "Last updated" line and the string "Loading data" — repeated twice. There is no prose on this page. The findings below were recovered by decoding the Next.js flight payload embedded in `original.html` (`self.__next_f.push(...)`), which carries the dashboard's underlying **datasets** but no narrative text: a search of the whole payload for prose spans returns exactly one sentence, and it is the site's boilerplate footer. **The Economic Index reports themselves live on separate pages/PDFs that were not captured.**

## Key claims

The page makes only two claims in words, both in its SEO description (the same string is used for `description`, `og:description` and `twitter:description`):

> "The Anthropic Economic Index reveals the shape of AI adoption across the world. Here, you can explore the data behind our research to understand how people are using Claude across every US state and hundreds of occupations. Track the topics that are trending where you live, and see how people are using AI to augment or automate their work—that is, whether they prefer to collaborate with, or delegate to, Claude."

- The index's organising distinction is **augmentation vs automation**, glossed by Anthropic as "whether they prefer to **collaborate with**, or **delegate to**, Claude."
- The unit of analysis on this page is **geography and occupation**, measured on Claude usage — every country/state row carries an augmentation share and its automation complement.

## Definitions and terminology

- **Augmentation** — usage where the person collaborates with the model. Encoded in the dataset as the row's `value` field (a percentage).
- **Automation** — usage where the person delegates to the model. Encoded as `automation_pct`. Augmentation + automation = 100 in every row; there is **no third "unclassifiable" bucket** in this dataset.
- **Usage per-capita index** — a normalized measure of Claude use per capita by geography (`usage_per_capita_index`).
- **Usage tier** — a 1–4 cluster; tier 4 is labelled "Leading (top 25%)".
- **Use-case clusters** — every geography's traffic split three ways: `work`, `personal`, `coursework`.
- **Top industries** — per-geography share by O*NET-style occupational group ("Computer and Mathematical", "Arts, Design, Entertainment, Sports, and Media", "Educational Instruction and Library", …).

## Evidence and examples

Recovered from the embedded datasets (`globalAugmentationData`, `stateViewAugmentation`, `globalUseCaseData`, `stateViewTopIndustries`, `globalUsageData`). All figures are **augmentation % / automation %** and cover **121 countries** and **51 US states + DC**.

**Countries — augmentation share, extremes and reference points**

| Geography | Augmentation | Automation |
|---|---|---|
| Norway (highest) | 58.74 | 41.26 |
| Denmark | 57.73 | 42.27 |
| Belgium | 57.30 | 42.70 |
| South Korea | 56.24 | 43.76 |
| Switzerland | 55.85 | 44.15 |
| Australia | 54.50 | 45.50 |
| France | 54.40 | 45.60 |
| Argentina | 52.13 | 47.87 |
| Spain | 51.90 | 48.10 |
| **United States** | **50.41** | **49.59** |
| Mexico | 49.64 | 50.36 |
| Brazil | 48.82 | 51.18 |
| India | 48.13 | 51.87 |
| Zimbabwe (lowest) | 42.37 | 57.63 |

Full country range: **42.37 – 58.74 % augmentation**. Every country in the dataset sits between roughly 42 and 59 — the augmentation/automation split is remarkably flat worldwide.

**US states — augmentation share:** Washington, D.C. 54.48 · Massachusetts 53.30 · New York 53.10 (top three); South Carolina 46.50 · Arkansas 46.40 · South Dakota 46.09 (bottom three). Range 46.09 – 54.48.

**Use-case mix (work / personal / coursework), selected:** United States 41.32 / 49.74 / 8.94 · Australia 42.67 / 36.64 / 20.69 · Singapore 46.75 / 42.28 / 10.97. Washington D.C. 44.42 / 42.68 / 12.90 · California 41.52 / … (363 rows in the dataset).

**Occupational concentration, selected:** D.C. — Computer and Mathematical 18.47 %, Arts/Design/Entertainment/Sports/Media 16.38 %, Educational Instruction and Library 13.68 %. California — Computer and Mathematical 21.09 %.

**Dataset provenance:** "Dataset 4 - Release 03-24-2026", download bundle `https://economic-research.anthropic.com/releases/econ-index/release-2026-06-26.zip`. The raw release is downloadable if the class wants to check any number directly.

## Inconsistencies / open questions

### Against the deck (`clase-4-agent-fundamentals-v3.pptx.md`, slide 30)

1. **The deck's 52/45 and 24/75 split is NOT supported by this capture — and the enterprise half is not in it at all.** The deck (per the class brief) uses 52/45 for personal claude.ai use and 24/75 for enterprise API use. This page contains **no API / enterprise dataset whatsoever**: no `1P`-vs-`API` breakdown, no `directive`/`feedback-loop` fields, no figure resembling 24/75. Searching the decoded payload for "API" returns zero hits. The 24/75 pair must come from an Economic Index **report** (the API-usage paper), which was not captured. **Do not cite this record for the enterprise number.**
2. **The 52/45 pair does not reconcile either.** The closest thing on this page is the country-level augmentation/automation split, which is a complementary pair summing to 100 — e.g. US 50.41 / 49.59, Argentina 52.13 / 47.87. There is no row anywhere in the dataset reading 52/45. A pair that sums to 97 cannot come from this dataset by construction.
3. **The deck's hedge "las cifras no suman 100: el resto es uso no clasificable" is contradicted by this dataset**, where augmentation and automation are exact complements. If a non-summing pair is correct, it belongs to a different Economic Index release with a different taxonomy (earlier releases used finer-grained modes such as directive / task iteration / learning / validation / feedback loop), and the slide should say which.
4. **The directional claim the deck makes — "enterprises automate the bounded and verifiable, people augment in the ambiguous" — is not testable from this capture.** It is plausible and matches Anthropic's published API research, but this page carries only consumer-side geography data. It needs the report as a source, not the landing page.
5. **"Cerca de la mitad de los puestos ya tiene al menos un cuarto de sus tareas tocadas por el modelo"** (deck's ~50 % of occupations figure) — **not present in this capture.** No occupation-coverage statistic appears in the datasets; the occupational data here is share-of-traffic by occupational group, a different quantity.
6. **Usable and citable from this capture instead:** the augmentation/automation split is strikingly *flat* across 121 countries (42–59 %) and across US states (46–54 %). That is a genuinely interesting finding for a business audience — the automate/augment mix is far more uniform than adoption levels are — and it is directly attributable.

### Other

7. **This is the weakest capture of the six on text.** `page.md` has zero usable prose. The librarian's normal `page.md → original.html` fallback rule did not trigger (the file is 786 chars, above the 400-char floor, and has headings), but the fallback was performed anyway because the content was visibly a loading shell. Everything in *Evidence and examples* comes from the flight payload, not from rendered text.
8. **Date mismatch inside the page:** "Last updated: Jun 26, 2026" in the visible header, but the embedded dataset is labelled "Release 03-24-2026". The deck cites the index as "(2026)", which is safe; anything more precise needs to name which release.
9. The datasets carry no methodology, no sample size, no privacy-preserving-analysis note — those live in the reports. Any figure taken from here is an unlabelled Claude-traffic measurement of unknown denominator.
10. Follow-up needed if the class keeps slide 30: capture the actual Economic Index **report** page(s) (and/or the `release-2026-06-26.zip` bundle) so the 52/45 and 24/75 pairs can be sourced or corrected.

## Images / diagrams

### `anthropic-economic-index.web/images/1576ae23eaf481f33bd36ab468171cc69d12361a-1000x1000.svg`
- Site chrome / decorative. The page's hero illustration (1000×1000 vector, flat `#FAF9F5` shapes), `alt` = "Hand with connecting network nodes and lines on abstract background"; the CMS names it "Hand NodeLine", type "hero", description "…joint work, team communication, collaborative network". Referenced twice on the page (the second reference is marked `deduped` in `metadata.yaml`). No data content to transcribe.

The page's actual charts (world map, state map, occupation breakdowns) are **rendered client-side from the datasets** and therefore exist in the capture as JSON, not as image files. Nothing was lost from `assets/` — there was nothing else to save.

## Raw / preserved excerpts

### Everything the extracted `page.md` contains (complete, verbatim)

> # The Anthropic Economic Index \ Anthropic
>
> _Source: <https://www.anthropic.com/economic-index>_
>
> [Skip to main content](#main-content)[Skip to footer](#footer)</>[Try Claude](https://claude.ai/)![Hand with connecting network nodes and lines on abstract background](…)
>
> # Anthropic Economic Index Understanding AI's effects on the economy
>
> Last updated: Jun 26, 2026
>
> Loading data![Hand with connecting network nodes and lines on abstract background](…)
>
> # Anthropic Economic Index Understanding AI's effects on the economy
>
> Last updated: Jun 26, 2026
>
> Loading data

### Page metadata (from the decoded flight payload), verbatim

> "The Anthropic Economic Index reveals the shape of AI adoption across the world. Here, you can explore the data behind our research to understand how people are using Claude across every US state and hundreds of occupations. Track the topics that are trending where you live, and see how people are using AI to augment or automate their work—that is, whether they prefer to collaborate with, or delegate to, Claude."

> "seoTitle": "The Anthropic Economic Index"
> "og:image:alt": "An image of the Anthropic Economic Index dashboard"
> "lastUpdatedAt": "2026-06-26T12:00:00.000Z"

### Dataset descriptor, verbatim

> "title": "Dataset 4 - Release 03-24-2026"
> "metadata": { "createdAt": "2026-03-19T19:45:00.000Z", "datasetDownloadURL": "https://economic-research.anthropic.com/releases/econ-index/release-2026-06-26.zip", "launchDate": "2026-03-24T19:45:00.000Z" }
> "processedData": { "globalUsageData", "globalAugmentationData", "globalUseCaseData", "stateViewUsageIndex", "stateViewAugmentation", "stateRequestPctIndex", "stateViewUseCase", "stateViewTopIndustries", "countryRequestPctIndex" }

### Raw dataset rows, verbatim sample (`globalAugmentationData`)

> [{"geo_id":"AUS","geo_name":"Australia","value":54.5,"automation_pct":45.5},{"geo_id":"SGP","geo_name":"Singapore","value":53.7,"automation_pct":46.3},{"geo_id":"CHE","geo_name":"Switzerland","value":55.85,"automation_pct":44.15},{"geo_id":"LUX","geo_name":"Luxembourg","value":53.21,"automation_pct":46.79},{"geo_id":"NZL","geo_name":"New Zealand","value":53.67,"automation_pct":46.33},{"geo_id":"CAN","geo_name":"Canada","value":52.67,"automation_pct":47.33},{"geo_id":"NOR","geo_name":"Norway","value":58.74,"automation_pct":41.26},{"geo_id":"ISL","geo_name":"Iceland","value":51.62,"automation_pct":48.38},{"geo_id":"MLT","geo_name":"Malta","value":50.11,"automation_pct":49.89},{"geo_id":"FRA","geo_name":"France","value":54.4,"automation_pct":45.6},{"geo_id":"NLD","geo_name":"Netherlands","value":54.73,"automation_pct":45.27},{"geo_id":"USA","geo_name":"United States","value":50.41,"automation_pct":49.59},…]

### Raw dataset rows, verbatim sample (`globalUseCaseData`)

> [{"geo_id":"AUS","geo_name":"Australia","cluster_name":"work","value":42.67},{"geo_id":"AUS","geo_name":"Australia","cluster_name":"personal","value":36.64},{"geo_id":"AUS","geo_name":"Australia","cluster_name":"coursework","value":20.69},…,{"geo_id":"USA","geo_name":"United States","cluster_name":"work","value":41.32},{"geo_id":"USA","geo_name":"United States","cluster_name":"personal","value":49.74},{"geo_id":"USA","geo_name":"United States","cluster_name":"coursework","value":8.94}]
