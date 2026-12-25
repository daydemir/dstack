---
name: t3-environments
description: Link, repair, upgrade or troubleshoot T3 Code environments, T3 Connect tunnels, pairing codes or rejected connections. Use before t3_environment_link or t3_thread_handoff.
---

Manage T3 Code environments and peer links yourself with the `t3` CLI over SSH. Reserve `t3_environment_link` cards for machines you cannot SSH to.

## 1. Inspect before acting

- Call `t3_environment_links` (or run `t3 environment list`) on the caller, and `darma hosts` for SSH logins and environment IDs.
- On a host, `t3 status` and `t3 connect status` show its version, LAN/Tailscale exposure and T3 Connect tunnel state.

## 2. Link or upgrade a peer over SSH

When a fleet machine is missing, expired, or below `full-access` (`read-only` / `approval-required`), mint a short-lived pairing code on the target and link it from the caller inside one subshell. Keep pairing codes out of stdout, logs and chat:

```sh
set +x
CODE=$(ssh -o BatchMode=yes <target-ssh> '<target-t3> pair --ttl 5m --label <caller>' | awk '/^Token: /{print $2; exit}')
<caller-t3> environment link <target-url> --pairing-code "$CODE" --access full-access
unset CODE
```

- **Always pass `--access full-access`** for fleet peers. The default, `approval-required`, blocks project registration and setup scripts.
- **This replaces an existing link in place.** Reuse the **exact URL** from `t3 environment list`; another URL or port fails with `already linked at another address` until you run `t3 environment unlink <id>`.
- **Skip `--from -` for upgrades**: it leaves already-linked environments unchanged.
- **Verify** with `t3 environment list` and `t3_environment_links`; both change at once, with no server restart.

## 3. Fleet topology and known gotchas

- **`denizs-macbook-pro` (MBP) has no T3 server**: Deniz runs the desktop app there as a client only, on purpose. Never send link or handoff cards targeting it; use `muas-mac-mini` or `rolly-rise`.
- **`rollys-mac-mini` has two profiles**:
  - Active Deniz profile: `~/.t3-deniz` (`278ef9b4-00bd-4507-aad9-68fddeac801f`, port `3774`). Use `~/.t3-deniz/runtime/versions/<ver>/t3 <subcommand> --base-dir ~/.t3-deniz` (`--base-dir` goes after the subcommand).
  - Legacy default profile: `~/.t3` (`12c0c34d-58dd-4ba2-9c25-22c7dc48cb1a`, port `3773`). Do not mutate Arman's links on it.
- **Free T3 Connect allows 3 host tunnels**: `jellys-mac-mini`, `rollys-mac-mini` `~/.t3-deniz` and `rolly-rise`. `muas-mac-mini` and `durham-mac-mini` use direct Tailscale. **Add route** in the desktop app attaches a client to an online relay without using a slot. A paid T3 Chat account raises the limit (10 Pro / 100 Premier).
- **Client rejected (`did not accept this device` / `Rejected authenticated session credential`)**: direct paired sessions expire after 30 days of inactivity. Reconnect via T3 Connect (**Add route**) or mint a fresh `t3 pair` link/QR for the client.
- **Locked keychain on a headless Mac (e.g. Muse Code `could not read the model catalog`)**: `login.keychain-db` locks after reboot or inactivity over SSH. Check `muse usage`; unlock non-interactively from `~/.credentials/computer-password.env` (never printing the secret), or set `META_API_KEY` in the provider's environment settings.
