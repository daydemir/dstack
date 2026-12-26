---
name: babysit-pr
description: Use when the user asks to monitor, watch or babysit a PR through review and CI.
---

# Babysit PR

## Waiting

Never write your own watcher, polling loop, or `sleep` loop. Use one watcher
per PR: `watch_pull_request` in T3 Code, `pr-wait` everywhere else. Never run
both on the same PR. Every watcher on a GitHub account shares one rate limit.

When an event needs no action, end your turn without a message. Never post or
say "still waiting".

### In T3 Code: `watch_pull_request`

Handle the existing checks and comments first, then call it and end your turn.
T3 Code wakes you when a check fails, the required checks pass, someone comments
or reviews, or the branch conflicts.

- **Only the thread that owns the PR watches it.** A `delegate_task` child never
  does; its parent owns the PR.
- **A wake is news, not a merge decision.** Check the merge gate yourself.
- **Unwatch when you hand off** (ready, blocked, or asking a question): a watched
  thread stays in Working and out of the user's inbox. A merge or close ends the
  watch on its own.
- **"Stopped watching, could not read it"** usually means GitHub's rate limit is
  used up. Run `gh api rate_limit --jq .resources.graphql`; if `remaining` is
  near 0, wait for `reset` with one background command, then watch again. Never do so in a
  tight loop.

### Everywhere else: `pr-wait`

Run `scripts/pr-wait` from this skill's directory by absolute path; its
header lists the events it reports.

```bash
pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]
```

`ready` (default) also needs a Greptile or Macroscope review; use `green` when the
repo has neither. Exit 0 means the condition is met or the PR merged; 1 means it
needs you (a required check failed, conflicts, unresolved threads, PR closed).

In Claude Code, run it with the Monitor tool (`timeout_ms: 3600000`), so each
line wakes you. Without a monitor, run it as one long command.

Start it again after you push, after you handle an exit 1, and after a resume; it
remembers what it already reported. If another pid already watches the PR, kill
that one only if its events do not reach you.

## GitHub rate limits

`gh pr create`, `gh pr view` and `gh pr checks` use GraphQL. When that is used
up, the separate REST limit usually still has room:
`gh api repos/<owner>/<repo>/pulls/<n>` reads a PR and
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs` its checks.

## Reviews

Act only on checks and comments newer than the latest push. Verify every bot
finding against the source before changing code. Fix real findings and CI
failures, and tell repository failures from infrastructure flakes. For a finding
that is wrong or not worth addressing, reply with a written reason and resolve
it. Use `leaving-pr-comments` for every comment.

Read `.macroscope/check-run-agents/*.md`, if the repo has it, before replying to a
Macroscope finding; its findings cite those rules. CodeRabbit is advisory: never
wait for it or hold a merge for it.

Keep the PR at the size the user's goal needs. Review loops tend to grow a
PR one cheap-looking fix at a time. Fix real bugs in the intended case and
prefer the fix that deletes or narrows code. Decline the rest with a written
reason and list them as follow-ups: unneeded tests, guards for edge cases that
do not matter, extra integration or compatibility, and small performance costs.

## Base branch and merging

Rebase when the base branch moves under this PR. `watch_pull_request` reports
conflicts only, so check for BEHIND yourself before you call the PR ready. If an
overlapping PR makes this one obsolete, stop monitoring, tell the user, and ask
before closing the PR unless closure was explicitly authorized.

Stop when `pr-wait` exits 0, or in T3 Code when the merge gate passes on the
latest head. Merge when completion through merge is authorized; otherwise report
that the PR is ready. This skill adds no permission to bypass a gate. Right
before a merge, run `git fetch` and check the PR again. Never merge when it is
BEHIND or DIRTY, or when base commits that landed after the last green run touch
this PR's files. Rebase, push, and wait for green again.
