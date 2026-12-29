---
name: deepseek-delegator
description: Use DeepSeek through T3 to write production and internal code while Astra, Claude or Neon plans and reviews.
---

# DeepSeek delegator

A strong model plans and briefs. DeepSeek writes and tests the code, including iOS, Android and backend production code. Astra, Claude or Neon reviews. Payments, sign-in, privacy, permissions and saved user data require a second independent reviewer.

DeepSeek target: `{providerInstanceId: "opencode", model: "deploy/deepseek-ai/deepseek-v4.1-flash-1214", options: {variant: "high"}}`, `mode: "wait"`, `timeoutMs: 45000`. Each call starts with no memory, so every brief carries the repo path, everything it needs, and the rule to read and write only inside that repo.

Session and budget rules:
- **Fresh session per task:** start a new DeepSeek delegate for each task or distinct revision pass. Never reuse one DeepSeek thread across dozens of runs (reused threads balloon context and burn cache-miss dollars).
- **Hard stop at 350k context:** if a DeepSeek session approaches 350k tokens, stop and hand off remaining work to a fresh delegate with a compact brief.
- **Monthly credits limit:** $2,000 per UTC calendar month across everything using T3 Deploy credits (coding, listener stories, Robin, tests; alert-only at $50/day or ahead of monthly pace, no automatic stop).

1. Research: one call with the task verbatim. It reads the code and replies in at most 80 lines: relevant files and symbols, how the current code works, how to run the tests, constraints, open questions. No edits.
2. Plan: decide the design yourself: what changes where, interfaces, edge cases, tests. Short and concrete.
3. Implement: one call with the task verbatim, your plan and the research map. It implements, runs the tests, and replies in at most 15 lines: files changed, test result, deviations from the plan.
4. Review: read the whole diff and the surrounding code, verify the requirements and existing behaviour, and run the tests yourself. Give DeepSeek exact fixes and review each revision until every High and Medium finding is resolved.
5. End with a short summary.
