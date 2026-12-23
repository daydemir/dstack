---
name: d
description: Show prose diffs and proposed wording edits with an interactive tabbed HTML diff and numbered Markdown titles Deniz can quote in T3. Use when comparing drafts or proposing prose edits.
---

# Prose Diffs

Show proposed prose edits as one pure-CSS tabbed HTML diff paired with a citable Markdown review index.

1. **Set the baseline and sections.** Compare against the latest reviewed wording; state explicitly if comparing against another version. Group the document into logical numbered sections (`01`, `02`, …). Across rounds, preserve section numbers and prior approvals, distinguish applied edits from open proposals, and omit settled edits unless asked.
2. **Build the HTML diff from [`template.html`](template.html).** Read [`template.html`](template.html) and populate its pure-CSS skeleton verbatim — it owns the tabs, CSS variables, typography, responsive stacking, and print rules:
   - **Tabs & filter:** `Compare` (default 2-column side-by-side with center divider), `Inline` (single-column word diff with strikethrough deletions), clean baseline reading view (label to match the baseline, e.g. `Your draft` or `Original`), clean revised reading view (e.g. `Revision`), and `Changes only` (checked by default; hides `.pair.same` and empty unchanged sections, and hides itself on clean reading tabs).
   - **Header & keys:** Put exact word counts and delta in `.stats` (`<b>old → new</b> words &nbsp;·&nbsp; delta`), and match `.keys` (`−` / `+`) labels to the clean reading tab names.
   - **Diff blocks:** Key each `<section>` with `<h2><span>01</span>Title</h2>`. Inside every `.pair`, populate `.old` (`<del>` for removals), `.new` (`<ins>` for additions), and `.both` (inline word diff). Mark unchanged paragraphs `.pair.same` so `Changes only` hides them while full view keeps context. Use `.move` above a relocated `.pair` (do not mark relocated blocks `.same`) and `.note` inside `.new` (and optionally `.both`) for removed or reworked blocks. Mark only changed words unless an entire sentence or paragraph changed.
   - **Clean views:** Populate `#doc0` and `#doc1` with the complete baseline and revised prose.
3. **Verify before showing.** Confirm all four checks:
   - Ignoring `<ins>` recovers the exact baseline and ignoring `<del>` recovers the exact revision, including spacing and punctuation.
   - `.stats` word counts and delta match `#doc0` and `#doc1`.
   - Every section number and title in HTML matches the Markdown reply.
   - Render respects T3 `html_render` rules (fluid width, no outer card or background). Check with `html_preview`, then display with `html_render` at the measured height. For longer documents where full-width browser viewing helps, also save and link a standalone `.html` file.
4. **Write the Markdown review index in chat.** T3 cannot cite text inside rendered HTML: put every numbered section or edit title (for example, `**02 · Examples & scope**`) and its open questions, rationale, or decisions in ordinary Markdown in the chat reply so Deniz can quote and comment on them.
