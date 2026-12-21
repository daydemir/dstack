---
name: computer-use-routing
description: Use first for computer use, web use, browser logins and desktop tasks. Choose the target machine, then Ardia CLI for websites or native tools for apps.
---

# Computer use

Route by what the user wants to operate, even when they just say “try computer use”.

- **Website, sign-in, forms or browser tabs:** use `ardia browse` on the target Mac. This includes authenticated work and checking an existing login.
- **Native app or desktop:** use the Mac's native computer-use tool (§4).
- **Public lookup:** use search or fetch. Prefer a dedicated connector or CLI when it performs the exact operation and the user didn't request a browser.

Honor a named browser, a required harness route or a task that needs an isolated preview. A preview cannot verify a user's signed-in session.

## 1. Where

Resolve a named machine with `darma hosts <nickname>`. Otherwise use the current Mac (`darma whoami`). From headless Rise, use the project's authorized Mac, such as Rolly's mini for MIX. Keep each account on its authorized machine. Use Deniz's MacBook Pro only when he names it, never to look for a login.

For a remote agent prefer the allowed T3 linked environment. For commands use the SSH login printed by `darma hosts`. Run Ardia and 1Password there. Never transfer profiles, cookies or credentials. Respect access scopes.

## 2. Websites

Check `~/.local/bin/ardia --version` on the target. Use `ardia skills get` for the installed CLI's commands, even if the vendor skill isn't listed. The app must be running in the target user's desktop (`open -g -a Ardia`). If unavailable, report the missing prerequisite. Respect disabled control and leave consent to the user.

Use a unique session per task. Sessions share profile logins but separate tabs. To test setup, expect Example Domain from this temporary tab.

```sh
~/.local/bin/ardia browse --session "check-$$" script --close -e "return await withTab('https://example.com', p => p.title())"
```

For an authorized sign-in, follow these steps.

1. Open the requested site and check the signed-in identity first. If needed, use §3 with the matching local 1Password item. Serialize sign-ins. Show the task tab with `tab ID --show`, wait for `document.hasFocus()` and verify the HTTPS origin and focused field before each `clipboard paste`. Suppress output during entry.
2. Inspect `snapshot -i --full` for a visible verification checkbox. If reCAPTCHA is inside a frame, select it with `frame 'iframe[title="reCAPTCHA"]'` and snapshot again. Click an unchecked box once by its current ref. Check for `checked=true` or successful navigation. Return with `frame main` if needed. If a puzzle appears or the check fails, leave the tab for the user.
3. Verify the intended account in a fresh tab. Close only your task's tabs with `ardia browse --session NAME close`. Preserve tabs needed for handoff.

## 3. Run unattended

Finish without a person at the screen:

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
  directly to `pbcopy` via stdin. Clear the clipboard and remove the file
  even on failure. Never retain a code or put secrets in chat, Slack or argv.
  If the tool isn't available, return `NEEDS_HUMAN` with the site and
  missing field names to the target's T3 agent. Never forward a secret
  between machines without Deniz's explicit approval.
- **Restart what you automate** (the browser or app) when it stops responding;
  session restore keeps its windows.
- **Raise no dialogs.** A command that can prompt for a password or consent on
  the screen (for example `security` on a locked keychain without `-p`) blocks
  every agent behind it; pass the stored secret non-interactively or skip it.
- **A pause names its own test.** Record what clears it; the next run re-tests
  that and resumes on its own instead of waiting for a person.
- **Retry by state, not blindly.** Before rerunning screen work, check what the
  last run already did and do only what's unfinished, so a purchase or submit
  never happens twice.
- **For other actions that need Deniz** (what no agent can do, such as a macOS
  permission grant, a passkey or device the fleet doesn't hold, or a check you
  couldn't pass after trying; or what his boundaries reserve to him), message
  him at once with `darma msg`, saying exactly what to do and where, rather than
  leaving it for a check-in.

## 4. Native apps

Check the actual tools on the target Mac. Codex can use its native
computer-use plugin and Claude can discover its desktop tool with
`ToolSearch`. Follow the tool's first-use instructions. When an operation
moves to a website, switch to §2.

## 5. Native apps without a direct desktop tool

Use darma's bounded fallback on the **target Mac**:

```sh
darma cu --timeout-secs 90 '<bounded GUI task>'
```

It runs Codex's computer-use plugin in that Mac's logged-in GUI session and works
from Claude, Hermes, SSH or reduced-tool agents. Tasks run one at a time per
Mac, and darma appends a standing brief carrying section 3 to the worker, so
don't repeat it. The queue covers `darma cu` callers only; on a screen other
agents drive through `darma cu`, use it too rather than your native tool. Over SSH, use the
target's `~/.local/bin/darma cu` with a safely quoted remote command; do not
depend on its interactive PATH. `muavin cu` is retired; do not use it.

Use `darma cu --help`; if `cu` is an unknown command, that Mac's darma predates
it, so run `darma update` there. If the default `~/.local/bin/codex` is missing
or is a Node launcher that fails under launchd's PATH, pass `--codex-bin
<existing native Codex executable>` from that installed package. Do not install
a workaround or change the runtime. A run's logs are in the
`$TMPDIR/darma-cu-<id>` it prints.

Branch on its exit code: 0 done; 2 failed; 3 runtime fault (the helper's
AppleEvent `-1712`, or a busy screen), so retry once later by state as in
section 3; 4 needs a human, with the reason after `cu: needs a human:` on stderr, so message Deniz as
in section 3. A pipe, window or AppleEvent failure alone is not a permission
diagnosis. Verify the actual window/result from the worker's report. Preserve
existing windows; close only your disposable tabs.
