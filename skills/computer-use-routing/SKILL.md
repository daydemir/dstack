---
name: computer-use-routing
description: "Use first for computer use, browser, login and desktop tasks, and when a web page refuses a fetch (403, empty, “Just a moment”): picks the Mac, then the Ardia CLI for websites and apps, with other computer use only when Ardia can't do the step."
---

# Computer use

Route by what the user wants to operate, even when they just say “try computer use”.

- **Website, sign-in, forms or browser tabs:** `ardia browse` on the target Mac (§2), including authenticated work and checking an existing login.
- **Native app or desktop:** `ardia computer` on the target Mac; another computer-use tool only when Ardia can't do the step (§4).
- **Public page:** search or fetch. If it's refused, empty or needs JavaScript, open it with §2's command before calling it unreadable. Prefer a dedicated connector or CLI when it performs the exact operation and the user didn't request a browser.

Honor a named browser, a required harness route or a task that needs an isolated preview. A preview cannot verify a user's signed-in session.

## 1. Where

Resolve a named machine with `darma hosts <nickname>`. Otherwise use the current Mac (`darma whoami`). From headless Rise, use the project's authorized Mac, such as Rolly's mini for MIX. Use Deniz's MacBook Pro only when he names it, never to look for a login.

Run Ardia and 1Password on the target, through its T3 linked environment or the printed SSH login. Keep each account on its authorized machine; never transfer profiles, cookies or credentials.

## 2. Websites

`~/.local/bin/ardia skills get` on the target prints the CLI's commands. The app must be running there (`open -g -a Ardia`); if it can't, report that. Respect disabled control and leave consent to the user.

Use a unique session per task. Sessions share profile logins but separate tabs. Read several pages in one call. This waits out automatic browser checks, which `browse read` doesn't, and closes its tabs. Over SSH, pipe it to `ssh LOGIN bash -s`.

```sh
~/.local/bin/ardia browse --session "read-$$" script --close --timeout 1m <<'JS'
return await withTabs(['https://example.com'], pages => Promise.all(pages.map(async p => {
  await p.waitForFunction(() => document.readyState === 'complete' && document.title && !/just a moment/i.test(document.title), null, { timeout: 20000 }).catch(() => {});
  return { url: p.url(), text: await p.read() };
})));
JS
```

If the text is still a security check, or there's a puzzle or paywall, report the page as blocked and use another source. Give `--timeout` a unit: `60` means 60 ms.

For an authorized sign-in:

1. Open the site and check the signed-in identity first. If needed, use §3 with the matching local 1Password item. Serialize sign-ins. Show the task tab with `tab ID --show`, wait for `document.hasFocus()` and verify the HTTPS origin and focused field before each `clipboard paste`. Suppress output during entry.
2. Inspect `snapshot -i --full` for a visible verification checkbox. If reCAPTCHA is inside a frame, select it with `frame 'iframe[title="reCAPTCHA"]'` and snapshot again. Click an unchecked box once by its current ref, then check for `checked=true` or successful navigation. Return with `frame main` if needed. If a puzzle appears or the check fails, leave the tab for the user.
3. Verify the intended account in a fresh tab. Close only your task's tabs with `ardia browse --session NAME close`. Preserve tabs needed for handoff.

## 3. Run unattended

- **Sign in yourself** from 1Password (service-account token per darma-fleet's
  README; match items by URL or title), one-time code included. Move each secret
  through the clipboard so it never reaches your context or logs: `op item get ID
  --vault VAULT --fields password --reveal | pbcopy` (or `--otp`), paste it into
  the field, then `pbcopy < /dev/null`. Never print a secret or type it out.
- **Missing login or code:** check the fleet credential inventory by name
  per darma-fleet's README. When only Deniz can supply it, open a private
  T3 `request_secret` card on the Mac running Ardia with `delivery: "file"`.
  Name the site and Mac, request only missing fields, and ask for an OTP
  only when the page is ready. Use `url` for a sign-in link. Feed the file
  to `pbcopy` via stdin, paste, then clear the clipboard and remove the file, even on
  failure. Never retain a code or put secrets in chat, Slack or argv.
  If the tool isn't available, return `NEEDS_HUMAN` with the site and
  missing field names to the target's T3 agent. Never forward a secret
  between machines without Deniz's explicit approval.
- **Restart what you automate** when it stops responding; session restore keeps
  its windows.
- **Raise no dialogs.** A command that can prompt for a password or consent on
  the screen (for example `security` on a locked keychain without `-p`) blocks
  every agent behind it; pass the stored secret non-interactively or skip it.
- **A pause names its own test.** Record what clears it; the next run re-tests
  that and resumes on its own instead of waiting for a person.
- **Retry by state, not blindly.** Check what the last run already did and do only
  what's unfinished, so a purchase or submit never happens twice.
- **Other actions that need Deniz** (a macOS permission grant, a passkey or device
  the fleet doesn't hold, a check you couldn't pass after trying, or what his
  boundaries reserve to him): message him at once with `darma msg`, saying exactly
  what to do and where.

## 4. Native apps

Use `~/.local/bin/ardia computer` on the target Mac when `ardia computer permissions status`
shows both permissions on; the `cua-driver` skill covers its commands. When an operation moves
to a website, switch to §2. Preserve existing windows; close only your own.

One agent drives a screen at a time: while `pgrep -fl '[d]arma cu '` shows a job on that Mac, wait
for it to finish. Never run `ardia computer permissions grant` or `setup` without `--no-grant`
unattended: they raise permission dialogs. Deniz grants those at the screen.

If Ardia isn't set up there or can't do the step, use the harness's native computer-use tool
(Codex's plugin; for Claude, `ToolSearch`) and follow its first-use instructions. Without one,
over SSH, or on a screen other agents drive through `darma cu` (its queue covers only its own
callers), run this on the **target Mac**:

```sh
~/.local/bin/darma cu --timeout-secs 90 '<bounded GUI task>'
```

`darma cu --help` lists options and exit codes; darma gives the worker section 3 itself. Quote the task
safely for a remote shell and verify the result from the worker's report. A pipe, window or AppleEvent
failure alone is not a permission diagnosis.
