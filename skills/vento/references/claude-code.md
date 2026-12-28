# Claude Code compatibility

The Vento plugin exposes `skills/vento/SKILL.md` as `/vento:vento`. Keep one
shared skill at the plugin root under `skills/`. Keep the version in
`.claude-plugin/plugin.json` aligned with `.claude-plugin/marketplace.json`.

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
Verify the installed plugin separately, then invoke `/vento:vento` in a new
Claude Code session to confirm the loaded version.

```bash
claude plugin list --json
claude plugin details vento@vento
```
