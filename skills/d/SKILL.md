---
name: d
description: Show proposed wording changes as commentable red and green Markdown diffs in chat. Use when suggesting edits for Deniz to review or when he asks for a diff of prose.
---

Compare against the current source. Give each change a stable number and a short label. Put each pair in its own fenced Markdown `diff` block directly in the reply so Deniz can quote and comment on it in T3. Avoid HTML and rendered previews.

```diff
- Exact current wording.
+ Proposed wording.
```

Show the complete sentence or bullet on each line. For additions use only `+`, for deletions only `-`. Keep explanations and unresolved facts outside the block. On later passes preserve approvals and numbering, and show only the changes still up for review. Distinguish proposals from changes already applied.
