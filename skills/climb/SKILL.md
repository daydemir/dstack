---
name: climb
description: Run an iterative, scored hill climb when the user asks for a climb, hill climb, or repeated scored optimization loop toward a target.
---

Improve what the user actually cares about through repeated, scored experiments.

## Decide what matters

Work out the value behind the user's goal and pick the measure closest to it.
Use a real outcome or other quantifiable metric wherever one exists. When quality
cannot be quantified objectively or with metrics, first research and profile the
target stakeholders, then use a blind AI council (`council` + `choosing-models`):
judges from diverse model families, one fixed scoring prompt representing those
stakeholders, and anonymized candidates in varied order.

Keep the measure out of the candidates' reach.

Present this to the user and wait for their approval before climbing:

- **Stakeholders:** if subjective, the researched profiles you are optimizing for.
- **Measure:** the number and exactly how it is calculated, or the council score
  and the exact prompt the judges receive.
- **Goal:** the score to hit.
- **Council models:** if using a council, propose a fast diverse-provider
  screening panel for routine rounds and reserve heavy models (such as Opus
  5.6 and Astra) for genuine splits and final verification (`choosing-models`).

## Climb unattended

Once approved, run until done, without check-ins. Try a change, score it under
the same conditions as the current best, keep it if it wins, and restore the best
if it does not. Log every attempt, including failures, so a fresh agent can
resume: hypothesis, change, score, and decision. A broken or changed measure
produces no score.

For AI-judged climbs, iterate on the fast screening panel and invoke heavy
models only on genuine splits or to verify the converged winner (plus at most
one recheck if they catch a real flaw).

Periodically run a cheap, smart, fresh watcher (`choosing-models`) over the goal,
stakeholders, and current best to catch drift or metric gaming—re-ground the next
hypothesis if it flags drift, or stop and report if the measure itself no longer
tracks what matters.

Stop when the goal is hit, progress levels off, or the budget runs out. Confirm
the best candidate with a fresh measurement before calling it a win.

## Report

Build a dashboard or report, using the project's existing surface when it has
one. Plot every attempt and best-so-far. Show what worked, what failed, why the
climb stopped, and what to try next. Label inconclusive results as inconclusive.
