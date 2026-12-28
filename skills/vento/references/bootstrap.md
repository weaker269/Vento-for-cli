# Bootstrap

A fresh project needs just the active host's guidance and
`docs/codebase-current-state.md`. Reuse an existing current-state entry such as
`docs/productization/codebase-current-state.md` in place.

## Establish the baseline

1. Read existing guidance and check both native skill locations before choosing
   the authoritative host. Preserve local rules, conventions and user edits.
2. Verify the project purpose, main modules, entry points and core commands
   against the README, source, build configuration and tests. If useful, run
   the bundled `scripts/inventory_project.py` from the host project root.
   Resolve facts locally. Flag material unknowns instead of guessing.
3. Use `assets/current-state.template.md` for a short map of current behavior
   and source paths. Keep future work in the Roadmap and design rationale in
   Decisions. A separate Construct document is useful only for complex domain
   behavior that needs a sustained explanation.
4. Use `assets/AGENTS.template.md` for Codex or `assets/CLAUDE.template.md` for
   Claude Code. Point to the actual map. Keep host guidance short, with rules,
   high-risk constraints and common commands. When updating an older template,
   replace its Vento maintenance checklist with the template's Working Rules.
5. Fill template comments with verified content. Drop unused sections and
   comments. Link only existing resources. Leave optional skills, roadmaps,
   decisions, plans, topic documents and empty directories out of initialization.

Check that guidance resolves to the map and its paths exist. Report the
authoritative host, changes and any material gaps.

## Adding a second host

Keep the first host authoritative. A single host needs no bridge. Add the other
host only when requested. Create the skill symlink only once project skills exist.

| First host | Second host guidance | Skill symlink |
| --- | --- | --- |
| Codex | `CLAUDE.md` from `assets/CLAUDE.agents-bridge.template.md` imports `@AGENTS.md` | `.claude/skills -> ../.agents/skills` |
| Claude Code | `AGENTS.md` from `assets/AGENTS.claude-bridge.template.md` instructs Codex to read `CLAUDE.md` | `.agents/skills -> ../.claude/skills` |

Preserve the marker in the Codex pointer. If the hosts already have independent
rules or skill trees, report the conflict and resolve ownership with the user
before changing either side. Never create circular imports or reciprocal symlinks.
