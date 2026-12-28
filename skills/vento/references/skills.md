# Skills

Keep reusable instructions for one real project task per skill. Useful scenarios
include deployment, integration and troubleshooting when the task recurs, carries
risk, requires unusual commands or causes repeated investigation.

## Create or revise

1. Check existing skills for an owner. Skip generic engineering advice and
   speculative categories. An audit or proposal alone leaves files unchanged.
2. Verify the entry points, reusable components, pitfalls and focused checks
   against current code and configuration. Link the relevant Decision when its
   rationale helps explain a high-risk step.
3. Adapt `assets/project-skill.template.md` to the actual workflow. Use a
   concrete trigger in the frontmatter description. Remove template comments
   and any section that adds no project-specific information.
4. Keep `<name>/SKILL.md` under the authoritative host's `.agents/skills/` for
   Codex or `.claude/skills/` for Claude Code. When both hosts are enabled,
   follow the one-way symlink rules in `references/bootstrap.md`, including
   when creating the first skill.
5. Verify the name, trigger, referenced paths and commands for this task.

Update stale guidance in place and preserve useful local edits. Split unrelated
workflows and merge duplicates when needed. When retiring a skill, mark it
deprecated and point to a replacement if one exists. Delete only on request.
