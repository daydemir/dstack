---
name: climb
description: "Run an iterative hill climb: repeated optimization toward an outcome, against measurements or human judgments."
---

# Climb toward an outcome

When "good" is too fuzzy to measure, use `quantify` first.

## Agree on the experiment

Identify the outcome, who or what determines it, the real alternative (including doing nothing) and the conditions of use. Preserve the original. Choose the **whole unit that succeeds or fails**. Coupled parts can change together. Use component checks to diagnose failures. Select and restore whole versions.

For human decisions map the path from exposure to action. At each consequential step, record who sees what, the decision, evidence for that account and what would block progress. Separate observed constraints from hypotheses. If the route is uncertain, test plausible alternatives. Don't invent audience weights. Decide which failures disqualify a version, which tradeoffs are acceptable and which outcome breaks a split **before** seeing results. Never average away a failed requirement.

Use the closest observable outcome. Name the proxy, how it might improve while the outcome gets worse and a check for that failure. For human decisions, use [audience tests](references/audience.md) to design the comparisons. Before climbing prose in a person's voice, read [writing](references/writing.md). For mixed tasks keep correctness, behavior and preference separate.

Get approval for the goal, test conditions, measure, minimum meaningful gain, guardrails, budget and stopping rule. For subjective decisions include the researched audience, panels, exact judge prompt, calibration examples and pass rule (use council and choosing-models). Keep setup proportional. A deterministic speed test needs no audience panel. For human preferences specify whose judgment counts. The creator’s taste, a proxy panel’s preference and actual audience behavior can diverge.

## Prove the measure first

**Objective.** Freeze representative inputs, environment and correctness checks. Detect a known change and a shortcut that skips work. Repeat baselines to estimate noise. Pair or interleave runs under comparable conditions. Check consequential subgroups and tails when averages could hide harm. Reserve unseen cases for confirmation.

**Subjective.** Before testing judges, have the user review the gold standard. Show close alternatives and a plausible failure exactly as the judges will see them in context. Record the user's A, B, tie or neither, why, and whether a preference matters enough to switch. Prompt approval never counts. Use whole examples for whole decisions. Reuse labels only for unchanged examples and context. An outside benchmark can diagnose weaknesses but cannot establish the user's taste or the audience's behavior.

Withhold cases and keys from writers. Hide keys, reasons and provenance from judges. Test each panel with its actual prompt, delivery format and decision rule on comparable pairs held out from tuning. Require the agreed choice, materiality and supporting reason in both orders with fresh readers. Recognizing defects alone is insufficient. A new panel, prompt, unit or changed measure needs new validation.

Only a passing panel may steer selection. With missing evidence, failed calibration or drift, stop scoring that measure. Continue verified checks, explore alternatives and make an explicitly editorial recommendation. Do not turn uncalibrated suggestions into votes or call a proxy win an observed outcome.

## Search unattended after approval

- Form competing explanations for the bottleneck. Predict which observable behavior should change and what would disprove each. Preserve what is unusually valuable about the original. Try a genuinely different strategy before polishing the incumbent. Seek a reason to choose it as well as fewer reasons to reject it. Include removal, redistribution or a simpler baseline where useful.
- Test one hypothesis at a time. Change dependent parts together, then remove or swap a part if needed to understand the gain. A hybrid is a fresh candidate. Compare each complete challenger with the best eligible version under the same conditions. In judged or noisy climbs, every third round also compare the leader with the original. If an eligible original wins under the same rule, return to it.
- Reject guardrail failures. Require a meaningful net gain beyond noise. For calibrated preferences use independent, anonymous comparisons in both orders. Require a majority of the full agreed panel for the same material winner in each order after translating labels back. Allow slight preference, tie and neither. Missing votes leave a round incomplete. Never pool orders or audiences to manufacture agreement. Keep the eligible incumbent on a tie or slight preference. A reversal across orders is inconclusive. If neither qualifies, reopen the strategy.
- Log version, hypothesis, exact changes, conditions, gains, losses, evidence, decision and remaining budget. Use diverse providers for fast screening and heavy models for genuine splits and final verification. Have a fresh inexpensive watcher periodically check for drift, leaked cues and gaming.
- If local edits stall, challenge the explanation with an independent approach or a neglected audience. Revisit cuts when new evidence arrives. Stop at the agreed goal, plateau or budget. Carry limits and failed attempts across handoffs.

## Confirm and learn

Verify the exact final version against the original and strongest distinct rival available, using held-out workloads or fresh calibrated readers. Recheck all affected constraints. Edits invalidate affected results. Allow one heavy recheck for a real fix. Once feedback shapes the next attempt, that case is development evidence. Use fresh evidence for confirmation or report the limit.

On the existing project surface, show calibration, comparable results (plot when useful), best so far, tradeoffs, inconclusive findings, stopping reason and next test. Distinguish measured outcomes, proxy results, preferences and editorial calls. When real outcomes arrive, compare them with predictions under similar conditions. Reopen a contradicted assumption before optimizing the proxy further.
