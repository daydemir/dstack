# Vendored skills

These skills moved here from Muavin's `setup/skills` on November 10, 2026
(muavin@84d9131). `darma sync` links every folder in `skills/` onto each fleet
computer, so this table replaces Muavin's `skills-manifest.toml`.

Changes made in the move:

- `unslop` sets `disable-model-invocation: true` in its own frontmatter. Muavin
  used to enforce that through Claude settings sync.

Local edits in the notes column are deliberate: diff against upstream before
refreshing a skill from its source.

| Skill | Origin | Upstream | Vendored | Notes |
|---|---|---|---|---|
| `resolving-merge-conflicts` | claude-plugins-official mattpocock-skills v1.2.3 plugin cache (skills/engineering/resolving-merge-conflicts) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/0ab1b63a410a03d3627979a109c8695de27af954) | 2026-08-20 |  |
| `research` | claude-plugins-official mattpocock-skills v1.2.3 plugin cache (skills/engineering/research) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/0ab1b63a410a03d3627979a109c8695de27af954) | 2026-08-20 |  |
| `writing-for-agents` | claude-plugins-official mattpocock-skills v1.2.3 plugin cache (skills/productivity/writing-for-agents) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/0ab1b63a410a03d3627979a109c8695de27af954) | 2026-08-20 |  |
| `unslop` | Mooney's local ~/.claude/skills/unslop (canonical — Deniz-tuned fork of pstack-claude's unslop) | [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude/tree/8bf501c1a9f6777f63f8d9a705c2b3f54a5b2eac) | 2026-08-20 | local edit: explicit-only writing skill; upstream watch is advisory only — never overwrite the tuned copy from upstream |
| `human-readable` | fleet-local (already versioned in setup/skills before this manifest existed) |  | 2026-08-11 | local edit: explicit-only document style workflow; preserve invocation policy on upstream refresh |
| `html-plan` | Mooney's local ~/.agents/skills/html-plan |  | 2026-08-20 | local edit: description now fires standalone on plan-for-Deniz requests (the old wording referenced a nonexistent 'html' router) |

## TStack fleet adaptations

Adapted from t3dotgg/tstack@11e37a74d0a6868c121cd0910ab2b3bd9873b92a, the
provenance reference (darma offers upstream itself as the `tstack` source). Its
MIT notice, kept at `licenses/tstack-LICENSE`, also applies to these adapted
copies. Runtime
entry points live only under `skills/`; Darma installs those names once.

| Skill | Fleet adaptation |
|---|---|
| `babysit-pr` | Upstream watcher and executable `scripts/pr-wait`; fleet/task delivery endpoint governs merging. |
| `council` | Enabled-provider discovery; panel of at least two providers picked through `choosing-models`; blind briefs (score target withheld, no scores or attributions across reviewers or rounds) carrying the user's request verbatim; material-vs-preference findings; exact-head rechecks and reported identities. |
| `file-pr` | Upstream concise PR workflow. |
| `full-send` | Fleet/task authority stays intact; no permission/review bypass; plan review first when the fleet map requires it; verify merge and retire its task worktree. |
| `full-stop` | Explicit-only metadata and workflow request; emphasis never activates it; preserves fleet boundaries and the unmerged endpoint. |
| `leaving-pr-comments` | Upstream attribution and comment scope. |
| `sol-loop` | Enabled Sol selection, capability discovery once per thread, fresh independent rechecks; briefs carry the user's request verbatim and treat missing context as a finding. |
| `takeover` | Upstream ownership and contributor-credit preservation. |

