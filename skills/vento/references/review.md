# Review

Start read-only. Match the user's question to the checks below. A routine code
change does not trigger a project review.

## Structure

Run the bundled `scripts/validate_vento_project.py` by its absolute path with
Python 3. Pass the host project root as the positional argument.

This checks existing native guidance and bridges, project skill headers,
current-state placement, planning links and Decision structure. Optional
assets may be absent. Warnings allow success. Errors return exit code 1.
For a Decision edit use the scoped command in `references/decision.md`.

## Current facts

Trace just the requested workflow or changed area from its entry points.
Compare relevant guidance, commands, skills and domain explanations with
current code, configuration and tests. Check progress against evidence for
tracked work. Treat plans and historical choices as context. Leave diagrams
and unrelated records alone.

Report concrete discrepancies with paths, evidence, uncertainty and the
smallest useful correction. Distinguish structural checks from verified
behavior. When asked to refresh, update only affected sources of knowledge
within scope and verify the corrections. Preserve existing project conventions
and history.
