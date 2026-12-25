---
name: fleet-hosts
description: Use to resolve a fleet machine nickname (Rolly, Mooney/mua, Sunny, Jelly, MBP), SSH to it, or run a command or agent there.
---

Run `darma hosts [NAME]`. Prefer the machine's T3 linked environment to run an agent there and SSH to run a command. Use the printed SSH login; never guess one. If a T3 link is missing, expired, read-only or rejecting connections, fix it over SSH with `t3-environments` instead of sending a link card.

Never print process command lines on any machine (`pgrep -f`/`-l`, `ps` with args, `/proc/*/cmdline`): services carry database URLs and tokens in their arguments. Match by name with `pgrep -x <name>` or check a pid with `ps -o pid=,comm= -p <pid>`.
