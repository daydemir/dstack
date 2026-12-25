---
name: writing-for-agents
description: Use when creating or editing skills, AGENTS.md, CLAUDE.md or other documents for agents.
---

Reference for any document an agent consumes: a skill, an `AGENTS.md` / `CLAUDE.md`, a doc reached by a pointer. The aim is predictability: the agent takes the same _process_ every run, not the same output.

For a skill, also read [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md): frontmatter, invocation choice, router skills.

## Context pointers

A **context pointer** names out-of-context material and the condition for reaching it: a skill's description, or a line in `AGENTS.md` naming a doc. Its _wording_, not its target, decides when and how reliably the agent reaches the material. When a must-have target is missed, sharpen the wording first; inline the material only if that fails.

A pointer states what the material is and lists the **branches** (distinct cases) that should trigger it. It costs on every turn, so prune it harder than the body:

- **Front-load the leading word.**
- **One trigger per branch.** Collapse synonyms that rename one branch.
- **Cut identity the body already carries.**

## The two loads

- **Context load**: always-loaded material (an `AGENTS.md` line, a skill description) spends tokens and attention every turn, whether or not it fires.
- **Cognitive load**: the human must know which documents exist and when to reach for each. It is the price of human agency: spend it where human judgement matters, remove it where it does not.

Material behind a pointer costs only the pointer's line; material with no pointer rides entirely on cognitive load.

## Information hierarchy

Documents mix **steps** (ordered actions) and **reference** (rules and facts consulted on demand). Place each piece by how immediately the agent needs it:

1. **In-file step**: what the agent does, in order.
2. **In-file reference**: consulted on demand. A flat set of peer rules is fine.
3. **Disclosed reference**: a separate file behind a context pointer, loaded only when the pointer fires.

Inline what every branch needs; disclose what only some branches reach. Push too little down and the top bloats, burying the steps; push too much and you hide material the agent needs.

**Co-locate**: keep a concept's definition, rules and caveats under one heading, so reading one part brings its neighbours.

**Sprawl** is a document too long even when every line is live and unique: attention thins. Disclose reference, or split by branch or sequence so each path carries only what it needs.

## Steps and completion criteria

End every step on a **completion criterion** that is both:

- **Clear**: the agent can tell done from not-done. A vague bound ("understanding reached") invites **premature completion**, pulled on by the visible steps ahead. Sharpen the bound first. Only if it stays fuzzy _and_ you observe the rush, hide the later steps across a real context boundary (a hand-off or subagent; an inline call hides nothing).
- **Demanding**: "every modified model accounted for" forces legwork that "produce a change list" does not. "Every rule applied" does the same for flat reference.

## When to split

Each split spends one of the two loads, so it must earn it:

- **By sequence**, when later steps tempt the agent to rush the current one. Merging sequences does the reverse.
- **By invocation**: see [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md).

## Leading words

A **leading word** is a compact concept the model already knows (_lesson_, _fog of war_, _tracer bullets_) that it thinks with while running the document. Repeated as a token, never as a sentence, it anchors behaviour in the fewest tokens, and in a pointer it triggers the skill when the same word appears in your prompts, docs and code. Reach for an existing word first; a coined one costs a definition.

Look for restatements one word can retire:

- "fast, deterministic, low-overhead" → _tight_ (a _tight_ loop).
- "a loop you believe in" → _red_: the loop goes _red_ on the bug, or it doesn't.

**Negation** backfires: naming the banned behaviour makes it more available. State the target behaviour ("write one-line comments"). Keep a prohibition only as a hard guardrail you cannot phrase positively, paired with the positive target.

## Pruning

- **One source of truth** per meaning, so changing a behaviour is a one-place edit. **Duplication** costs maintenance and tokens and inflates a meaning's rank.
- The **environment** is a source of truth too: `package.json` scripts, config files, layout, `--help`. Cache only what the agent cannot find by looking: the unwritten convention, the reason behind a choice, the gotcha no config confesses.
- Check every line for **relevance**: it bears on the task and is not stale. Otherwise **sediment** builds up, because adding feels safe and removing feels risky.
- Hunt **no-ops** sentence by sentence: does it change behaviour versus the model's default? Settle doubt by running the document, not by debate. Delete a failing sentence whole rather than trimming it; replace a too-weak word (_be thorough_) with a stronger one (_relentless_).
