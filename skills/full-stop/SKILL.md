---
name: full-stop
description: Run the explicitly requested Full Stop workflow, finishing and reviewing a change while leaving its PR unmerged.
disable-model-invocation: true
---

# Full Stop

Use this only for an explicit Full Stop workflow request, such as `$full-stop`.
A closing “full stop” used as emphasis is not one.

Read [full-send](../full-send/SKILL.md) and do the same work within the same
authority, proof, review and babysitting rules, but stop with the PR ready for the
user to merge. The request activates those shared steps without a separate Full
Send request. The overrides below apply.

## No merging

You may commit, push, rebase, fix conflicts, and use `--force-with-lease` on
this task's branch. Never merge, enable auto-merge, enter a merge queue, push
to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge on this task's PR and remove it from any merge queue
before work begins; check again before each push. Report these changes. If you
cannot prevent automatic merging, report the blocker before proceeding.

## Stop at the gate

Full-send's merge gate is the readiness check, and a handoff replaces its merge and
report steps. Proof and review must cover the final diff.

Fetch the target branch and check the live PR's head, base, checks, reviews and
mergeability. Confirm it is open, not a draft, and not set to merge without the
user. If someone else merged it, report that instead.

- **Ready to merge:** the merge gate passes.
- **Waiting for required approval:** only human approval remains. Confirm
  that this is the actual blocker.
- **Blocked:** explain what prevents readiness, what you tried, and what is
  needed. Follow full-send's rules for asking the user.

In T3 Code, call `unwatch_pull_request` before the handoff or a question.
Report the PR link, final head, verdict, proof, reviewer outcome, remaining
risks, and whether the PR is still open and unmerged.
