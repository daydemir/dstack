---
name: usage-limits
description: Check remaining subscription quotas, model limits and reset times for Codex, Claude, Gemini, Muse and Grok. Use to pace work or choose an account before delegating.
---

# Usage limits

Run the bundled reader from the installed skill.

```sh
python3 ~/.darma/sources/dstack/skills/usage-limits/scripts/usage.py
```

Add `--json` for a subagent or script. In a checkout, run `scripts/usage.py` with Python 3 from this skill directory. It reads T3's cached provider bars (`T3CODE_HOME`, normally `~/.t3`) for the fleet's named Personal and Suelio instances, Antigravity, Muse and Grok. No model turn or login required.

Report **percent left**, reset time in UTC and observation time. A missing, failed, expired or stale reading means unknown. The reader withholds percentages after 15 minutes. Rise's default profile reads Codex Suelio from `codex` and keeps the `codex-suelio` report key. Never add the same subscription across computers or count a default provider alias again.

- Claude's overall weekly limit and any model limit both apply. Check Fable separately. Antigravity's partner pool is independent of direct Claude. Neon and Helium share Gemini's pool.
- For a current check in T3, use `orchestrator_capabilities` with `refresh: true` once if that server supports it, then read again. Verify timestamps and check provider availability separately before delegating.
- For a direct Muse or Grok check, use `MUSE_NO_AUTO_UPDATE=1 muse usage --json` or `grok usage --json`. Muse can return `server_sent_no_usage`. On Grok's shell route, open its terminal UI and run `/usage` in a fresh session, then exit. The weekly gauge shows **used**. Convert the host’s local reset time to UTC. Don't send a model prompt to obtain a reading. Report an unavailable meter explicitly.
- For pacing, subtract the requested reserve in percentage points from the remaining weekly percentage, floor at zero and divide by days until reset. With under a day left, use the remaining amount above reserve as the total until reset. Share that pace across all workers. Respect shorter windows and model limits too. Recheck after a batch. API-billed work like DeepSeek has a separate dollar budget.

## Shared fleet accounts

For the shared Personal and Suelio plans from a machine with an idle or missing local profile, read the same accounts on an active host. Rolly’s named accounts live in the `deniz` T3 profile. Use this command with existing SSH access.

```sh
ssh -o BatchMode=yes -o ConnectTimeout=5 rolly@rollys-mac-mini 'T3CODE_HOME="$HOME/.t3-deniz" /usr/bin/python3 ~/.darma/sources/dstack/skills/usage-limits/scripts/usage.py'
```

Identify the host and profile when reporting. On Rolly itself run the quoted command locally. Never move credentials or substitute another account’s quota.
