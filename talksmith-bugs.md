# Talksmith bugs

> Inconsistencies and malfunctions **Talksmith itself** hit while running this working
> directory's workflow — not feedback about the talk. Written by Talksmith, append-only;
> safe to edit or prune by hand. Every entry carries context, a repro (or an explicit
> "unknown"), and — where offered — a **suggested** fix: a hypothesis from the session,
> never a verified diagnosis. Format: [`${CLAUDE_PLUGIN_ROOT}/schemas/talksmith-bugs.md`](${CLAUDE_PLUGIN_ROOT}/schemas/talksmith-bugs.md).
> Worth reporting upstream: https://github.com/veigap/talksmith/issues

## Entries

<!-- Talksmith appends entries below this line, newest at the bottom. -->

- id: BUG-20261208-01
  date: 2026-12-08
  talk: orquestacion-de-agentes
  step: 7 (Render) — md-to-deck preflight
  where: skills/md-to-deck/scripts/audits/notes_coverage.py — slide matching by title or text
  what: false `[unmatched]` advisory for a statement slide whose source body starts with a generate-image directive
  context: slide 1.1 «CoWork y Paperclip» in final.md, filled as `statement` (no title field; the claim is the slide). Its Content opens with `<!-- generate-image: … -->`. The slide's notes are present in the model, verbatim.
  expected: SKILL.md (Step 1.5) — "All three match a slide by title *or* by its text … the audits look for a distinctive run of the source slide's words", so a title-less template with its notes copied must not be reported unmatched.
  actual: `[unmatched] "CoWork y Paperclip"` on every preflight run; notes_coverage otherwise 0 drops.
  repro: preflight.py --talk talks/orquestacion-de-agentes on the 2026-12-08 model (statement slide 1.1 with a generate-image comment as first Content line)
  impact: cosmetic
  workaround: none — advisory ignored after verifying the notes by hand
  suggested_fix: SUGGESTION, unverified — likely the distinctive-run extraction takes the HTML comment as the slide's text; worth checking whether stripping `<!-- … -->` comments before picking the run fixes it.
  seen: 1
  status: open
  plugin_version: 1.6.4

- id: BUG-20261208-02
  date: 2026-12-08
  talk: orquestacion-de-agentes
  step: 7 (Render) — md-to-deck FILL
  where: schemas/slide-model.md / config/pptx-styles/slide-templates.md — divider title for the canonical `# Conclusions` heading
  what: FILL copied the canonical English heading "Conclusions" verbatim as the divider title in a Spanish deck
  context: final.md (Presentation language: es) keeps the schema's canonical `# Conclusions` H1; the divider is filled from it. An earlier FILL (plugin 0.90.x) rendered it as "Conclusiones".
  expected: orchestrator.md — chrome is translated to the presenter's language; the canonical heading is a structural key, not slide text.
  actual: divider rendered "Conclusions" until patched by hand in the model.
  repro: FILL any Spanish-language final.md with a `# Conclusions` section; inspect the `divider` slide's title.
  impact: cosmetic
  workaround: set the divider title to "Conclusiones" in slide-model.json, re-stamped and re-rendered.
  suggested_fix: SUGGESTION, unverified — the schema could state that the divider for a canonical section heading (Conclusions) takes its localized form from the deck language, or build_html could localize it like other chrome strings.
  seen: 1
  status: open
  plugin_version: 1.6.4
