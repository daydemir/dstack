---
name: t3-environments
description: Link, repair, upgrade, or troubleshoot T3 Code environments, peer links, T3 Connect tunnels, pairing codes, or connection-rejected errors across fleet machines. Use before calling t3_environment_link or t3_thread_handoff.
---

Manage T3 Code environments and peer links autonomously via the `t3` CLI over SSH whenever SSH is available, instead of sending Deniz manual link cards.

## 1. Inspect before acting

- Call `t3_environment_links` (or run `t3 environment list`) on the caller and `darma hosts` for SSH logins and environment IDs.
- Check `t3 status` and `t3 connect status` on a host to see its service version, LAN/Tailscale exposure, and T3 Connect tunnel state.

## 2. Link or upgrade a peer environment over SSH

When a fleet machine is missing, expired, or below `full-access` (`read-only` / `approval-required`), mint a short-lived pairing code on the target and link it from the caller inside one subshell with `set +x`. Keep pairing codes out of stdout, logs, and chat:

```sh
set +x
CODE=$(ssh -o BatchMode=yes <target-ssh> '<target-t3> pair --ttl 5m --label <caller>' | awk '/^Token: /{print $2; exit}')
<caller-t3> environment link <target-url> --pairing-code "$CODE" --access full-access
unset CODE
```

Rules verified against `pingdotgg/t3code`:
- **Always pass `--access full-access`** for fleet peers. The CLI defaults to `approval-required`, which blocks project registration and setup scripts.
- **In-place upsert**: `t3 environment link <url> --pairing-code ...` atomically replaces an existing link (`ON CONFLICT DO UPDATE`) with no server restart. Reuse the **exact URL** shown in `t3 environment list` (passing a different URL/port fails with `already linked at another address` and requires `t3 environment unlink <id>` first).
- **Skip `--from -` for upgrades**: `--from` calls `linkUnlessLinked` and leaves already-linked environments unchanged.
- **Verify** with `t3 environment list` and `t3_environment_links`. Both reflect the change immediately with no server restart.
- Reserve `t3_environment_link` cards for machines you cannot SSH to.

## 3. Fleet topology and known gotchas

- **`denizs-macbook-pro` (MBP) has no T3 server**: Deniz runs the T3 desktop app there as a client only and intentionally deregistered it from T3 Connect. Never send `t3_environment_link` or `t3_thread_handoff` cards targeting MBP; target `muas-mac-mini` or `rolly-rise` instead.
- **`rollys-mac-mini` has two profiles**:
  - Active Deniz profile: `~/.t3-deniz` (`278ef9b4-00bd-4507-aad9-68fddeac801f`, port `3774`). Use `~/.t3-deniz/runtime/versions/<ver>/t3 <subcommand> --base-dir ~/.t3-deniz` (`--base-dir` goes after the subcommand).
  - Legacy default profile: `~/.t3` (`12c0c34d-58dd-4ba2-9c25-22c7dc48cb1a`, port `3773`). Do not mutate Arman's links on it.
- **T3 Connect 3-tunnel free limit**: Free T3 Connect allows at most **3 host tunnels** (currently `jellys-mac-mini`, `rollys-mac-mini` `~/.t3-deniz`, and `rolly-rise`). `muas-mac-mini` and `durham-mac-mini` use direct Tailscale. Clicking **Add route** in the desktop app attaches the client to an already-online relay without using a new tunnel slot. Linking a paid T3 Chat account raises the limit (10 Pro / 100 Premier).
- **Client rejected (`did not accept this device` / `Rejected authenticated session credential`)**: Direct paired sessions expire after 30 days of inactivity. Reconnect via T3 Connect (**Add route**) or mint a fresh `t3 pair` link/QR for the client.
- **Headless macOS Keychain lock (e.g., Muse Code `could not read the model catalog`)**: `login.keychain-db` locks after reboot or inactivity over SSH. Check `muse usage`; unlock non-interactively from `~/.credentials/computer-password.env` (never printing the secret), or set `META_API_KEY` in the provider's environment settings.
