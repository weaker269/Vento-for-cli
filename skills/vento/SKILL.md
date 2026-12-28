---
name: vento
description: Maintain project knowledge for Codex and Claude Code. Use for native project guidance, current-state maps, project skills, demand planning, recording or revisiting engineering decisions, checking stale guidance, or drawing a project diagram on request.
---

# Vento

Use the project's own guidance and source evidence. Read just the reference for
the task. The names below are natural-language requests to this skill.

| Request | Purpose | Reference |
| --- | --- | --- |
| `vento bootstrap` | Set up native guidance and a current-state map or add a second host | [Bootstrap](references/bootstrap.md) |
| `vento skills` | Capture or revise a recurring project workflow | [Skills](references/skills.md) |
| `vento roadmap` | Prioritize, track or rotate work | [Roadmap](references/roadmap.md) |
| `vento decision` | Find, record or reconsider an engineering trade-off | [Decision](references/decision.md) |
| `vento review` | Check structure or compare project guidance with current behavior | [Review](references/review.md) |
| `vento visualize` | Draw a source-backed snapshot with Archify on request | [Visualize](references/visualize.md) |

## Everyday work

- Follow host rules and the user's scope. Keep audits and discussions read-only.
  Preserve local edits and resolve facts from code, configuration and tests before
  asking about choices.
- For routine changes, implement and run focused checks. Skip planning paperwork,
  broad audits, diagrams and reports about untouched documents.
- Reuse existing code. Introduce abstractions, dependencies and configuration
  only for a present need. Keep unrelated cleanup out of the change.
- Before reversing a design, removing a surprising constraint or diagnosing a
  recurring failure, look up relevant Decisions. Keep durable rationale even
  when learned after implementation. Update only knowledge the change invalidates.

## Where knowledge belongs

Keep rules and entry points in the first host's `AGENTS.md` or `CLAUDE.md`.
Use `docs/codebase-current-state.md` as a short map of current facts. Reuse an
existing project map. For complex implemented domain behavior only, adapt
`assets/construct-doc.template.md` under `docs/construct/`.

Project skills explain how to perform a task. The optional Roadmap tracks work.
Independent Decisions explain why a choice holds. Link to the owner of a fact
instead of copying it. Keep plans transient by default.

Paths under `references/`, `assets/` and `scripts/` resolve from this skill.
For Claude Code packaging and installation, see [Claude Code](references/claude-code.md).
