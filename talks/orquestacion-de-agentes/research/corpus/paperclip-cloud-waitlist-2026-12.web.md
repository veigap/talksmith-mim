---
source_file: paperclip-cloud-waitlist-2026-12
source_type: web-capture
ingested_at: 2026-12-10
---

# Paperclip — Cloud waitlist page ("Join the Paperclip waitlist"), December 2026

## Provenance
- Original location: `research/web/paperclip-cloud-waitlist-2026-12/`
- Format: web capture. **`page.md` is 229 characters (below the 400-character threshold), so this record fell back to `original.html`** (41.773 bytes): visible text, `<meta>` description, Open Graph tags and the Next.js payload were read. No assets.
- URL: https://paperclip.ing/waitlist/
- Page title: "Join the Paperclip AI waitlist"
- Author / source: Paperclip (vendor's own site, paperclip.ing).
- Date of original: fetched 2026-12-10T13:22:50Z (HTTP 200).
- Linked from: the December product page (`paperclip-open-source-2026-12.web.md`, three links) and the top of the GitHub README (`github-paperclip-readme-2026-12.web.md`, "Sign up for the Paperclip Cloud waitlist →").

## Key claims

- **The waitlist is for hosted Paperclip.** Meta description (also `og:description` and `twitter:description`): "Join the Paperclip waitlist and get an invite when hosted Paperclip is ready for you."
- **Access is by invitation.** Form prompt: "Where should we send your beta invite and occasional Paperclip updates?"
- **It is a multi-step sign-up**: "Step 1 of 4". Step 1 asks only for an email address (placeholder `you@company.com`, button "Continue"). Steps 2–4 render client-side and are not in the capture.
- The page itself states **no price, no launch date, no feature list and no hosting region**. The terms that exist ("invitation-only hosted beta, free during the beta") come from `paperclip-open-source-2026-12.web.md`, not from this page.

## Definitions and terminology

- **Paperclip Cloud / "hosted Paperclip"** — the vendor's own managed hosting of Paperclip. Not to be confused with **PaperclipCloud** (paperclipcloud.com), a separate paid host — see `paperclipcloud-home-2026-12.web.md`.
- **Beta invite** — access is granted by invitation from the waitlist, not by self-serve sign-up.

## Evidence and examples

Full visible text of the page body (from `original.html`, navigation excluded):

```
We're hiring!
Step 1 of 4
Join the Paperclip waitlist
Where should we send your beta invite and occasional Paperclip updates?
Email address
[email input, placeholder "you@company.com"]
Continue
```

Navigation bar: Product · Solutions · Resources · Company · Sign up. Footer links: About us, Careers, Newsroom, Contact, Terms of Service, Privacy.

## Inconsistencies / open questions

**Contradictions with older corpus records:**

- [verified] **"Self-hosted only, no managed cloud" (`aienterprise-run-company-agents.web.md`, April 2026) is outdated.** This page exists, is served by paperclip.ing (HTTP 200), and promises "an invite when hosted Paperclip is ready." `rywalker-paperclip-research.web.md` ("self-hosted only") is outdated on the same point. Checked against this page's meta description and form text. Precise wording for a slide: the vendor's own hosting is in **invite-only beta / waitlist** as of 2026-12-10; self-hosting is the only generally-available path.
- [verified] **"No sales call, no waitlist" (`paperclip-open-source.web.md`, August 2026) is contradicted** by this waitlist, which the same product URL now links to (`paperclip-open-source-2026-12.web.md`).
- [verified] **Answers an older open question.** `paperclip-home.web.md` and `paperclip-open-source.web.md` both flagged a "Join the waitlist" button with "nothing in the corpus describes it." This page, with the December product page and README, identifies it: the waitlist is for Paperclip Cloud (hosted Paperclip).

**Within this page:**

- [open question] **"ready for you" (meta description) vs. "beta invite" (form).** The first reads as not yet available; the second as a beta that is running. `paperclip-open-source-2026-12.web.md` says the beta exists ("currently an invitation-only hosted beta, free during the beta"), and the README roadmap marks "Cloud deployments" as 🟡 in progress. Consistent with a closed beta admitting people in batches; the page does not say how many users have access or when general availability is planned.
- [open question] Steps 2–4 of the form (which probably ask about team size or use case) were not captured. A logged-in or JS-rendered capture would show them.

## Images / diagrams

No images. The companion folder `paperclip-cloud-waitlist-2026-12.web/images/` exists and is empty. The `og:image` (`https://paperclip.ing/og-v4.jpg`) is referenced in the HTML head but was not downloaded.

## Raw / preserved excerpts

> `<title>Join the Paperclip AI waitlist</title>`
>
> `<meta name="description" content="Join the Paperclip waitlist and get an invite when hosted Paperclip is ready for you."/>`

> Step 1 of 4
>
> # Join the Paperclip waitlist
>
> Where should we send your beta invite and occasional Paperclip updates?
