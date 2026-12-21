---
name: choosing-models
description: Use before choosing a model or effort for any subagent, delegate, council, review or consult in T3 or any harness, and when moving a thread to another model.
---

# Choosing models

Pick the cheapest model whose intelligence and taste fit the task, then the first listed effort that suffices — except production-sensitive code (iOS, Android, backend): use Opus 5.6 first, then Gemini 4 Neon, then Opus/Neon with `deepseek-delegator`. Scores are 0–10 judgments informed by Slopalytics. Cost reflects share of the weekly plan limit per task. T3's catalog shows where each model runs.

| Model | Intelligence | Taste | Cost (0 = cheap) | Notes |
|---|---:|---:|---:|---|
| Opus 5.6 | 10 | 10 | 8 | Preferred daily driver for strategic thinking, production-sensitive code (iOS, Android, backend), 3D/spatial modeling, and high-taste work. Ask explicitly to push visual polish on UI/3D. Needs nudging and check-ins on long runs—can pause over minor warnings, drop constraints, or hallucinate details; verify claims and bound research reads. Efforts: medium, high, xhigh. |
| Fable 5.2 | 10 | 9.5 | 10 | Only needed above Opus 5.6 when higher effort still falls short on strategic thinking, creativity, intuition, gut calls, or landing changes that have been spinning a while. Efforts: high, medium, low. |
| Astra 6.3 | 10 | 9 | 7 | High-level thinker and sharp reviewer; strong on frontend, migrations, 3D, games and motion. Persistent, can overshoot scope. Efforts: medium, high, xhigh (max/persistent only for hard, verifiable work). |
| Sonnet 5.6 | 8.5 | 7.5 | 7.5 | Strong coder with better taste than Neon, at half Opus's API rate. Thinking is always on, so skip for trivial single-shot work; can pause to ask questions too often or make unrequested edits. Efforts: medium, high, xhigh. |
| Gemini 4 Neon | 8.5 | 7 | 7 | Prefer for deep dives into speed and cost. Second choice for production-sensitive code (iOS, Android, backend) and default for multi-file coding, debugging, analysis and review. Use low for bounded work, medium for most work, high only for exceptionally hard problems. Rolly's `cursor` provider rejects it. Confirm the run started. |
| Gemini Helium | 8 | 6.5 | 5 | Fast research, issue triage and verification. Use high for reasoning and medium for bounded reads. Efforts: high, medium, low, xhigh. |
| Sol 6.2 | 6.5 | 5.5 | 4 | Solid code writer, code reviewer and overall workhorse (ops, research, measurement, non-production work). Use for all new Sol work. Can hand back a plan instead of the change, so ask for the full implementation; weak at answering questions about a codebase. Efforts: xhigh, high, medium. |
| DeepSeek V4.1 Flash 1214 | 6.5 | 4.5 | 0.5 | Third tier for code: use via `deepseek-delegator` under Opus or Neon for simple, tightly scoped code work (API-billed, sole exception to subscription-only; OpenCode deploy API, effort: high). |
| Muse Wonder Full | 6 | 4.5 | 7.5 | Diversifies thinking; a strong extra reviewer and council member. Effort: default. |
| Gemini 4 Hydrogen | 5.5 | 6 | 5 | Fast Gemini for codebase reads, scoped edits and verification. Start at low for simple work and use high when the task needs more reasoning. |
| Terra 6.1 | 4 | 4 | 3 | Dumber, cheaper Sol workhorse for bounded reads and small edits. Often stops at inspection on implement-and-land tasks, so don't hand it those. Efforts: high, medium, low. |
| Haiku 5.5 | 4 | 5 | 2 | Grunt work that needs some taste. Efforts: low, medium, high. |
| Grok 4.7 | 4 | 5 | 7.5 | Rounds out thinking and diversifies opinions. Useful for challenging taste and design and injecting creativity. Efforts: high, low. |
| Luna 6 | 3 | 3 | 1.5 | Cheapest tasks. Efforts: max, xhigh, high, medium, low. |

Neon, Helium and Hydrogen have provisional intelligence scores informed by [Artificial Analysis](https://artificialanalysis.ai/providers/google), Neon's raised on Deniz's word. Helium's taste and subscription cost, and Opus 5.6 / Sonnet 5.6 scores, are provisional. Use Carbon for a second opinion on web design or when prior runs show it suits the workload. Use Argon when prior runs favor it on that workload.

## Council & consult panels

- **Standard council (2+ independent providers):** pick models from the table above to fit what needs judging (e.g. Opus 5.6 + Astra 6.3 or Sol 6.2 / Gemini 4 Neon; add Muse Wonder Full or Grok 4.7 to diversify).
- **FAN panel (`FAN council` / `FAN consult`):** Fable 5.2 (Anthropic), Astra 6.3 (OpenAI), and Gemini 4 Neon (Google) in three independent contexts. Report which member is unavailable and why if any cannot run.
- **Default consult:** fresh Opus 5.6 (`high`) or Gemini 4 Neon (`medium`).
