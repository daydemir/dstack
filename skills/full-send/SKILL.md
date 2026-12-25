---
name: full-send
description: Run Full Send when the user explicitly requests finishing, proving and merging a change autonomously.
---

# Full Send

The user is not watching this thread: your updates and final message go unread
until long after you stop. Own the work from its current state to a merged PR
and a retired task worktree. If the user did not clearly request full send, do
not assume full autonomy.

## Authority

Full Send authorizes this task's verified merge. It does not grant access to
other accounts or machines, credential transfers, protected data, production
changes, destructive actions or human-only consent steps. Keep the repository's
commands, fixtures, review gates and approval requirements, and use the test
methods already authorized for the task. You may rebase this task's own PR
branch and push it with `--force-with-lease` tied to its observed remote head;
other branches keep their own authorization requirements.

## Steps

1. **Finish the change** with the smallest change that meets the user's goal.
   Fix the case that happened, not every case that could. Branch first if you
   are on the default branch. If the change needs the fleet's plan review, get
   it before writing code.
2. **Prove it.** See "Proof". Decide whether an independent review would catch
   gaps in your checks.
3. **Rebase onto the latest default branch and file the PR** with `file-pr`,
   adding one line on how you proved the change.
4. **Babysit the PR** with `babysit-pr`. Prove each fix before you push it.
5. **Merge** when the merge gate passes.
6. **Retire the task worktree** through T3 or plain Git after verifying the
   default branch, then **report** the PR link, the merge commit, your proof and
   each decision you made for the user.

Nobody will prompt you again, so ending a turn with checks or bots pending stops
the work unless the watcher from `babysit-pr` will wake you. If you stop before
the merge, call `unwatch_pull_request` first.

## Proof

Proof is evidence you observed yourself in this session. Use the most direct
proof the change allows:

- Reproduce the original failure, apply the fix, then watch the same
  reproduction pass.
- Run the checks that the repo's CI runs.
- Add one focused test that fails without the fix, when the behavior has none
  and the repo has a test setup.
- For UI and runtime behavior, run the app and look at the change. Green mocked
  tests do not prove that the user experience works. Attach screenshots to the
  PR when they help and you can upload them.

If you cannot find a way to prove a change, ask the user.

## Merge gate

All of these are true on the latest commit:

- Your proof covers every change in the diff.
- Required checks are green.
- Review bots have finished, and each finding is fixed or dismissed with a
  written reason.
- No human review still requests changes.
- The branch is up to date with the default branch, and GitHub reports it as
  mergeable.

Merge with the method recent merged PRs use. With a merge queue or auto-merge,
stay until GitHub reports the PR as merged. Never use `--admin` or another
bypass. A required human review remains a gate; confidence or an automated
review does not replace it.

## Asking the user

A question in a normal message goes unseen, and the thread looks done. Use the
harness's question tool (`AskUserQuestion` in Claude Code,
`request_user_input_async` in Codex when available), with all the context in the
question: the PR link, what blocks you, and the options with your
recommendation first. Keep independent work going meanwhile.

Ask only when you cannot continue alone:

- You cannot prove the change.
- The merge gate cannot pass, and you cannot fix that yourself.
- The next step needs authority you lack: deleting data, touching production,
  changing things outside the repo, closing a PR, or force-pushing any other
  branch.
- The goal is ambiguous in a way that changes the result.
- Another PR makes this one obsolete.

Decide everything else yourself and list those decisions in the report.

If no question tool is available, or it returns no answer, leave the PR open and
unmerged, and start your final message with the question.
