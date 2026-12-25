# Skill mechanics

What changes when the document is a skill. Everything else is in [`SKILL.md`](SKILL.md).

## Invocation

- **Model-invoked** (omit `disable-model-invocation`): the `description` stays loaded, so the agent and other skills can fire it, and the human can still type its name. Write it model-facing, carrying the trigger branches. It can also be one home for reference several skills need.
- **User-invoked** (`disable-model-invocation: true`): only the human typing its name can fire it, and no other skill can. No context load, but the human must remember it exists. The `description` becomes a one-line human-facing summary without triggers.

Pick model-invocation only when the agent or another skill must reach it on its own.

Reference that two user-invoked skills both need goes in a plain file outside the skill system, since neither can fire the other.

## Splitting by invocation

Split off a model-invoked skill when a distinct leading word you actually use in prompts should trigger it, or another skill must reach it. That reach has to be worth another always-loaded description.

## Router skills

When user-invoked skills multiply past what you can remember, add one user-invoked **router skill** that names the others and when to reach for each. It can only hint; only the human can fire them.
