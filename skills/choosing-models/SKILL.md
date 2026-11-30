---
name: choosing-models
description: Use before choosing a model or effort for any subagent, delegate, council, review or consult in T3 or any harness, and when moving a thread to another model.
---

# Choosing models

Pick the cheapest model whose intelligence and taste fit the task, then the first listed effort that suffices. Scores are 0–10 judgments informed by Slopalytics. Cost reflects share of the weekly plan limit per task. T3's catalog shows where each model runs.

| Model | Intelligence | Taste | Cost (0 = cheap) | Notes |
|---|---:|---:|---:|---|
| Fable 5.2 | 10 | 9.5 | 10 | Only needed above Opus 5.5 for more taste or a strategic thinker. For work that needs taste and doesn't have a clear right answer; when we need creativity, intuition, or gut calls; to help land changes that have been spinning a while. Efforts: high, medium, low. |
| Opus 5.5 | 9 | 9 | 8 | Preferred daily driver for strategic thinking and coding. Thorough and diligent, great for work that's measurable and concrete; not the most adversarial, should be told to push back and express if it has a better idea. Efforts: high, xhigh, medium. |
| Astra 6.2 | 8.5 | 7.5 | 9 | High-level thinker and sharp code reviewer that catches bugs others miss; strong on 3D, games and motion. Stops early and turns literal on long autonomous runs, and writes worse than Astra 6, so give it bounded tasks. Bring in for a council or hard review that pits the best strategic thinkers against each other. Efforts: high, xhigh, medium. |
| Gemini 4 Neon | 8.5 | 7 | 8 | Default for multi-file coding, debugging, analysis and review; helps with code work too hard for DeepSeek. Start at medium, high for harder work, xhigh only when high falls short. Rolly's `cursor` provider rejects it (“not included in your weekly usage”, checked 2026-11-20): confirm the run started. |
| Sol 6.2 | 7.5 | 5.5 | 4 | Solid code writer, code reviewer and overall workhorse; faster and cheaper per task than Sol 6.1. Can hand back a plan instead of the change, so ask for the full implementation; weak at answering questions about a codebase. Efforts: xhigh, high, medium. |
| Muse Wonder Full | 7 | 4.5 | 7.5 | Diversifies thinking; a strong extra reviewer and council member. Effort: default. |
| Gemini 4 Hydrogen | 6.5 | 6 | 5 | Fast Gemini for codebase reads, scoped edits and verification. Start at low for simple work and use high when the task needs more reasoning. |
| DeepSeek V4.1 | 5 | 2 | 0.5 | Use through OpenCode on the deploy API. It's API-billed and the one allowed exception to subscription-only, because it's very cheap for us; use it liberally for simple code work while Opus plans, orchestrates and reviews, to save Claude Code tokens. Does well on tightly briefed, bounded research and implementation; give it an exact scope and checks. Effort: high, the top the deploy model offers. |
| Terra 6.1 | 4.5 | 4 | 3 | Dumber, cheaper Sol workhorse for bounded reads and small edits. Often stops at inspection on implement-and-land tasks, so don't hand it those. Efforts: high, medium, low. |
| Haiku 5.5 | 4.5 | 5 | 2 | Grunt work that needs some taste. Efforts: low, medium, high. |
| Grok 4.7 | 4.5 | 5 | 7.5 | Rounds out thinking and diversifies opinions. Useful for challenging taste and design and injecting creativity. Efforts: high, low. |
| Luna 6 | 3.5 | 3 | 1.5 | Cheapest tasks. Efforts: max, xhigh, high, medium, low. |

**Claude pause (Deniz, 2026-11-29): "after the code writing is done for the 1.32 ios build (and any connected backend work).. lets pause using claude for the next 3 days and focus on neon / sol / astra, with deepseek builders, as our main distribution".**
- **Started early (Deniz, 2026-11-30 05:38Z): "no more claude code agents ... this is for the next 3 days".** The pause runs now through 2026-12-03 05:40Z and covers the unfinished 1.32 code too.
- **Until then:** start no Claude model (Opus, Fable, Sonnet, Haiku) for any delegate, council, judge, consult, overseer or builder.
  - Gemini 4 Neon does analysis, review and multi-file work.
  - **Neon unavailable until about 2026-12-03 07:00Z** (Antigravity "Individual quota reached", seen 2026-11-30 08:06Z and 18:45Z). Until then, give its work to Astra 6.2 (review, analysis, writing) or Sol 6.2 (multi-file code); a Neon delegate fails at once.
  - Sol 6.2 writes code.
  - Astra 6.2 does hard review and the overseer's role.
  - DeepSeek V4.1 builds bounded code through OpenCode.
  - Grok 4.7 and Muse round out councils.
  - Every unsettled thread on Claude moves to one of these now (`t3_thread_configure`), except the chief-of-staff thread. That includes idle, completed and snoozed threads, because a wake, child result or message restarts them on Claude. To find them, list with `includeSubagents` and `settled: false`, and don't filter by status.
  - **Exception:** a design council or climb may keep one Opus 5.5 judge beside its other members (Deniz: "can keep a design judge on opus (and keep the wider council").
- During the pause, Codex models (Sol, Astra) are open to everything, not only Robin.

Codex models are reserved for Robin for now; use Opus 5.5, Neon or DeepSeek for everything else.

Neon and Hydrogen have provisional intelligence scores informed by [Artificial Analysis](https://artificialanalysis.ai/providers/google), Neon's raised on Deniz's word. Their taste and subscription cost scores are Deniz's ratings. Use Carbon for a second opinion on web design or when prior runs show it suits the workload. Use Argon when prior runs favor it on that workload.
