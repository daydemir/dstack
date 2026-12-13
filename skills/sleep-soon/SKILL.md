---
name: sleep-soon
description: When the user says “I'm sleeping soon” or asks for overnight coverage, clear priority blockers before bed and keep the work you own moving while they sleep.
---

Expect the user back in 9–10 hours unless they say otherwise. Set handback
to their stated return time or 9½ hours from the original request.

1. **Check everything you own.** Inspect current tasks, subagents, managed
   threads, pull requests, running jobs and data analyses. Check live progress,
   results and failures. For each unfinished item, identify who acts next and
   what could stall it before morning. Clear what you can now.
2. **Keep independent work moving.** Start ready steps and verify what will
   wake each owner. Reuse existing watches. Use delegate completion notices,
   thread callbacks, `darma run --wake` for new long jobs and timeout alerts
   where jobs can stall silently. Flag any coverage gaps before bed.

   If work remains in T3, schedule one handback in this thread now with
   `schedule_task` (`bindToCurrentThread: true`, `schedule.type: "once"`).
   Include the open items in the prompt and verify the run time. Reuse that
   check on subsequent wakes.

3. **Use `$ask-through-questions` before bed.** Ask only for decisions, facts
   or actions the user alone can supply to unblock priority work tonight.
   Lead with the biggest delay an answer would prevent. Skip the questions if
   nothing needs them. Use `request_user_input_async` in Codex or a nonblocking
   or time-limited question tool where available. Only use an indefinite wait
   if another owner can handle overnight events and handback without this
   turn. Otherwise save that question for handback. Act on answers immediately.
   Silence grants no permission. Leave only the dependent step waiting.
4. **Watch overnight.** Use `babysit-pr` for your PRs and wait in the foreground
   where no wakeup is available. Use event alerts overnight, never a recurring
   thread. Until handback, inspect each result, fix blockers within the original
   mandate, start the next ready step and verify its wakeup.

At the return time or when everything finishes, end overnight coverage.
Cancel any redundant handback you scheduled. Briefly report what finished,
what's still running and anything that needs the user.
