---
name: council
description: Get independent model reviews and ideas when the user requests a council.
---

# Council

A council is either a code review or feedback on a plan, design or idea. Before a code review, fix known issues and outstanding PR findings, and run relevant checks (skip fixes to code being replaced).

## Brief

Give every reviewer the same material and the same blind, bounded brief:

- **User request verbatim** (including later corrections), replacing any council score target or approval bar with `[score target withheld]`. Keep product, performance and safety targets.
- **Context:** your reading of the request, checks, exclusions, open findings, and exact `<base>...<head>` for code reviews. On rechecks, state factually what changed and how earlier findings were handled.
- **Blindness:** no scores, verdicts or attributions from any reviewer or round (their own included); link artifacts/evidence, not prior review threads.
- **Role:** read-only, no child agents, never watch the PR. Invite reviewers to challenge the premise/approach, propose deleting or replacing the work, and flag missing brief context as a finding.
- **Output:** findings marked `material` or `preference`. Code review: also score out of 10 and approve/request-changes against the same criteria each round. Feedback: make the case for recommendations.

## Panel

Read `choosing-models` first (including named presets like **FAN**). Honor a user-named panel; otherwise pick from enabled live providers (`canRunChildTask: true` in T3) with **at least two independent model providers** (two accounts/harnesses for one provider do not count). Report public model names, efforts and provider instances. If a requested member or second provider is unavailable or hits auth/usage errors, report the exact failure — never silently substitute, copy credentials, or label a one-provider review a completed council.

## Run and resolve

- **T3 sessions:** use T3's delegation rules (native subagent vs `delegate_task`; never fall back to CLI after a T3 auth failure).
- **Standalone Codex, Claude CLI, Hermes:** follow [`standalone.md`](standalone.md).
- Check findings against actual code as results arrive, but do not edit files while a reviewer still reads the same checkout. Do not wait on reviewers marked non-blocking; treat late replies as feedback without recording a score.
- Apply material fixes yourself, prove them, and run a fresh blind recheck on the changed head (focused on changed behavior and open findings). Settle preferences on merits; decline unsupported scope expansion with evidence.
- Stop only when all required reviewers approve the current head and meet any user score target (missing replies, timeouts, auth errors or budget exhaustion are not approval).

## Record

- **Feedback:** summarize findings, disagreements and next steps in your reply, naming each model.
- **Code review:** put a compact summary in the PR description before model/harness attribution (or final reply if no PR): rounds, reviewed head, public model names, provider instances, scores (one column per round; `no score` if absent), and remaining findings. Never post a duplicate review-summary comment. Follow `babysit-pr` for the requested delivery endpoint and re-verify head and checks before merging.
