# Claude Code compatibility

Use `/vento:vento` for automatic routing or choose `/vento:bootstrap`,
`/vento:skills`, `/vento:roadmap`, `/vento:decision`, `/vento:review` or
`/vento:visualize`. Each shortcut lives in `skills/<mode>/` and reads the
shared rules and its own reference from `skills/vento/`. Keep both Claude
plugin manifests on the same version.

A Claude Code project starts with `CLAUDE.md` and the current-state map.
Create `.claude/skills/` only for a real project skill. When adding another
host, preserve the original source of guidance and skills. Follow the
bridge instructions in `references/bootstrap.md`.

## Installation

From a local Vento checkout, use Claude Code's CLI to install the plugin.

```bash
claude plugin marketplace add "$PWD"
claude plugin install vento@vento --scope user --yes
claude plugin enable vento@vento --scope user
```

Update existing installations through the CLI. Leave the cache untouched.

```bash
claude plugin marketplace update vento
claude plugin update vento@vento --scope user --yes
```

## Verification

`scripts/validate_claude_plugin.py` checks the repository package and metadata.
Check the installed version and seven skills, then start a new session.

```bash
claude plugin list --json
claude plugin details vento@vento
```
