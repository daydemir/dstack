---
name: file-pr
description: Use when the user asks to file, open or create a PR.
---

# File PR

Check whether this branch already has a PR. Review the diff against the base
branch (usually `origin/main`) to make sure its contents match the goal.

Titles usually become commit messages: follow the conventions of recently merged
PRs, and say why the change matters in plain words.

> ❌ perf(server): negotiate permessage-deflate on the websocket
>
> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Open the description with the problem, based on the user's original prompt, then
briefly explain the solution. Do not lead with an implementation inventory.

> ❌ Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). Deleted buildContextualThreadOptions and the v1 sidebar's seed-context machinery.
>
> ✅ My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

End it with `Created with <model> in <harness>.`, using the public model name the
harness reports and naming subagent models that wrote part of the change. If the
model is unknown, name only the harness.

Before submission, check the title, description, quotes and attachments for
secrets and private details.

Open a real PR rather than a draft so review bots run. If `gh pr create` fails
because the GraphQL rate limit is used up, use REST:
`gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`.
If the user also asked to babysit it, continue with `babysit-pr`.

Post a follow-up comment only when it serves the user's request, with
`leaving-pr-comments`.
