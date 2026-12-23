---
name: climb
description: Run an iterative, scored hill climb when the user asks for a climb, hill climb, or repeated scored optimization loop toward a target.
---

## Define the win

Measure the real outcome where possible. State what a proxy can miss.
Get approval for the goal, measure, minimum gain, budget and stopping rule.
For any subjective component, include the researched audience, panels,
exact judge prompt and calibration pass rule (`council` + `choosing-models`).

## Prove the measure first

**Objective.** Fix the workload and correctness checks. Test a known change,
reject shortcuts that skip required work and measure noise on repeat runs.

**Subjective.** Before testing judges, have the user review the gold standard.
Show each close pair exactly as judges will see it, in context. Include a
plausible failure. Record the user's choice (A, B, tie or neither) and why.
Prompt approval never counts. Never infer a passage verdict from the whole
or vice versa. Reuse decisions only for unchanged examples and context.

Keep examples and answers from writers. Hide answers, reasons and provenance
from judges. Test each panel with its actual prompt and decision rule on
comparable pairs held out from tuning. Require the agreed result and reasoning
in both orders with fresh readers. Defect checks alone never qualify a panel.

Only a panel that passes may steer selection. If evidence is missing,
calibration fails or the measure drifts, stop scoring. Continue with verified
checks and editorial judgment. Explain the limit. Revalidate changed measures,
prompts or panels before comparing again.

## Climb unattended

Keep the original. Explore distinct approaches before polishing. Test related
changes together. Revisit cuts when missing evidence arrives.

Protect the measure. Compare against the best under identical conditions.
Require meaningful gains beyond noise without losing required qualities.
For subjective work, compare anonymously in both orders. Ask what each gains
and loses. Allow ties and neither. Require a majority citing a material net
gain both ways. Use diverse providers for fast screening. Reserve heavy models
for genuine splits and final verification.

Log each hypothesis, change, result and decision. Have a fresh, inexpensive
watcher periodically check for drift. Stop at the goal, plateau or budget.

## Verify and report

After all edits, verify the exact result against the original and strongest
distinct rival where available. Use held-out workloads or fresh calibrated
readers. Substantive edits require verification again. Allow one heavy recheck
for a real fix.

Report on the project's existing surface when available. Show calibration,
attempts, best so far, tradeoffs, stopping reason and next steps. Plot
comparable measurements. Separate preferences from observed outcomes and
label inconclusive results.
