---
name: choosing-models
description: Use before choosing a model or effort for any subagent, delegate, council, review or consult, and when moving a thread to another model.
---

# Choosing models

Pick the cheapest model and effort that fit the task. Use `deepseek-delegator` for coding, including iOS, Android and backend production code. A strong model plans and briefs. DeepSeek V4.1 Flash 1214 writes. Astra, Claude or Neon reviews deeply and rechecks until every High and Medium finding is resolved. Payments, sign-in, privacy, permissions and saved user data require a second independent reviewer.

**Antigravity runs Gemini 4 Neon and nothing else** — never Claude (`Opus 5.5` / `Sonnet 5.5`), GPT, or other Gemini models (`Helium`, `Carbon`, `Hydrogen`, `Orchestrator`) on Antigravity unless Deniz explicitly asks. Scores are 0–10 judgments. Cost is share of the weekly plan limit per task. T3's catalog shows where each model runs.

For MIX, use **Claude Suelio** whenever a Claude model is selected. If that plan is unavailable or on hold, use Codex Suelio, then DeepSeek for work eligible under `deepseek-delegator`, or wait. Let running work finish.

Send our own and Deniz's test recordings to Astra in T3 (`codex`, `gpt-6.3-astra`). Give it the absolute path for `mcp__codex_apps__video_understanding_get_metadata({path})`, then use `mcp__codex_apps__video_understanding_video_view({source_ref, start, end, fps, resolution, modalities: ["frames", "audio"]})`. Watch the full video at 2 fps, then inspect transitions at 10–30 fps. The tool uploads files to OpenAI with no stated retention period. Never upload listener recordings.

| Model | Intelligence | Taste | Cost (0 = cheap) | Notes |
|---|---:|---:|---:|---|
| Opus 5.6 | 10 | 10 | 8 | Daily driver for strategy, production-sensitive code, 3D/spatial modeling and high-taste work. Ask explicitly for visual polish on UI/3D. On long runs it needs check-ins: can pause over minor warnings, drop constraints or hallucinate details. Verify claims and bound research reads. Efforts: medium, high, xhigh. |
| Astra 6.3 | 10 | 9 | 7 | High-level thinker and sharp reviewer; strong on frontend, migrations, 3D, games and motion. Can overshoot scope. Efforts: medium, high, xhigh (max/persistent only for hard, verifiable work). |
| Sonnet 5.6 | 8.5 | 7.5 | 7.5 | Strong coder. Thinking is always on, so skip for trivial single-shot work; can ask too many questions or make unrequested edits. Efforts: medium, high, xhigh. |
| Gemini 4 Neon | 8.5 | 7 | 7 | Sole model allowed on Antigravity; preserve weekly quota. Prefer for deep dives into speed and cost; default for multi-file coding, debugging and analysis. Low for bounded work, medium for most, high only for exceptionally hard problems. Rolly's `cursor` provider rejects it. Confirm the run started. |
| Gemini Helium | 8 | 6.5 | 5 | Fast research, issue triage and verification (not on Antigravity — Antigravity is Neon-only). Efforts: high (reasoning), medium (bounded reads), low, xhigh. |
| Sol 6.2 | 6.5 | 5.5 | 4 | Workhorse for non-production code, review, ops, research and measurement. Can hand back a plan instead of the change, so ask for the full implementation; weak at answering questions about a codebase. Efforts: xhigh, high, medium. |
| DeepSeek V4.1 Flash 1214 | 6.5 | 4.5 | 0.5 | Default writer via `deepseek-delegator`. Use this version for API-billed work. Effort: high. |
| Muse Wonder Full | 6 | 4.5 | 7.5 | Strong extra reviewer and council member that diversifies thinking. Can't hear audio; never use it as a listener (28 Dec: it made up 13 of 42 quotes from a podcast). Effort: default. |
| Gemini 4 Hydrogen | 5.5 | 6 | 5 | Codebase reads, scoped edits and verification (not on Antigravity — Antigravity is Neon-only). Start at low; high when the task needs more reasoning. |
| Terra 6.1 | 4 | 4 | 3 | Bounded reads and small edits. Often stops at inspection on implement-and-land tasks, so don't hand it those. Efforts: high, medium, low. |
| Haiku 5.5 | 4 | 5 | 2 | Grunt work that needs some taste. Efforts: low, medium, high. |
| Grok 4.7 | 4 | 5 | 7.5 | Diversifies opinions; challenges taste and design, injects creativity. Efforts: high, low. |
| Luna 6 | 3 | 3 | 1.5 | Cheapest tasks. Efforts: max, xhigh, high, medium, low. |

Provisional scores: intelligence for Neon (raised on Deniz's word), Helium and Hydrogen; Helium's taste and cost; Opus 5.6 and Sonnet 5.6. Use Carbon for a second opinion on web design, and Carbon or Argon when prior runs favor it on that workload — never on Antigravity (Neon-only).

## Council & consult panels

- **Standard council (2+ independent providers):** pick from the table to fit what needs judging (e.g. Opus 5.6 + Astra 6.3 or Sol 6.2 / Gemini 4 Neon; add Muse Wonder Full or Grok 4.7 to diversify).
- **FAN panel (`FAN council` / `FAN consult`):** Opus 5.6 (Anthropic), Astra 6.3 (OpenAI), and Gemini 4 Neon (Google) in three independent contexts. Report which member is unavailable and why if any cannot run.
- **Default consult:** fresh Opus 5.6 (`high`) or Gemini 4 Neon (`medium`).
