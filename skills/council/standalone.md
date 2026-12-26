# Standalone Council (Codex, Claude CLI, Hermes)

Outside T3, use a fresh native peer when it can run the selected same-provider model. Run the other provider (or both, if the native interface cannot select the requested model) via `darma t3 run` on a signed-in subscription account shown by `darma accounts` (e.g. `codex-personal`, `claude-suelio`). Keep two real providers and two independent contexts.

A tool-free reviewer sees only its prompt, so write one prompt file outside the repo with the full bounded brief, `git diff <base>...<head>`, and any needed file contents, then run:

```sh
darma t3 run --instance <account> --model <slug> --effort <effort> \
  --prompt <brief-and-diff-file> --workdir <repo> --timeout 1800
```

Read the printed `{"result": PATH}` and `PATH.meta.json` (provider, model, session) immediately; both are temporary. `darma t3 run --help` explains its exit codes. Use a fresh run for each review or recheck.

If `darma t3 run`, the second provider's T3 instance, or its subscription login is unavailable, say **“council blocked: second provider unavailable here”** with the concrete reason and stop the council. Leave T3, darma and logins untouched; the author's own assessment is not a panel member. Record only harness-reported model/provider identities and label unverified identity or missing scores rather than guessing.
