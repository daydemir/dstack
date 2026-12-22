---
name: d
description: Show suggested prose edits as commentable word-level Markdown diffs in T3. Use when proposing wording changes for Deniz to review.
---

Compare against the current wording. Give each change a stable number and short label. Show the sentence once in chat, keeping shared words plain. Use ~~strikethrough~~ only for removed words and **bold** only for additions. Put each replacement immediately after its deletion.

> Mentored two ~~product managers~~ **PMs** and three designers.

Mark the smallest readable spans. Mark a whole sentence only if entirely added or removed. For a substantial rewrite, use separate before and after lines if clearer, still marking only changed words. Use ordinary Markdown that Deniz can quote and comment on in T3. Avoid code fences, color markers, HTML and rendered previews.

Check that skipping additions recovers the original and skipping deletions gives the proposal. Keep notes outside the edit. Preserve approvals and numbering across rounds. Distinguish pending proposals from applied changes and show only open edits unless asked.
