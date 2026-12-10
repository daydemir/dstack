---
name: fleet-hosts
description: Resolve fleet machine nicknames, SSH to a computer, or run a command or agent on another machine, including on Rolly, Mooney/mua, Sunny, Jelly or MBP.
---

To reach another fleet machine or resolve a machine nickname, run `darma hosts` (or `darma hosts <name>`). Prefer its T3 linked environment to run an agent there and SSH to run a command. Use the printed SSH login; never guess one. If a T3 linked environment is missing, expired, read-only, or rejecting connections, use the `t3-environments` skill to fix it over SSH instead of sending a link card.

Never print process command lines on any machine (`pgrep -f`/`-l`, `ps` with args, `/proc/*/cmdline`): services carry database URLs and tokens in their arguments. Match by name with `pgrep -x <name>` or check a pid with `ps -o pid=,comm= -p <pid>`.
