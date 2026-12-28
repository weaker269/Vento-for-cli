# Project Claude Code Rules

<!-- Name the project and its purpose in one sentence. -->

See `docs/codebase-current-state.md` for current facts and source entry points.
<!-- Add only existing resources relevant to common tasks. -->

## Working Rules

- Check source, configuration and tests for facts before asking the user.
- Handle routine changes directly and run focused checks. Skip planning
  documents and project-wide reviews for ordinary work.
- Reuse existing components. Add abstractions or dependencies only for a
  concrete need. Keep unrelated cleanup out of scope.
- Update only guidance or facts the change invalidates.
- Before changing a core rule or removing a workaround, search related
  Decisions by topic. Use Vento Decision for significant design choices or
  hard-won lessons that code and tests cannot explain. Update an existing
  record where possible. Write new records under `docs/decisions/` only as
  needed, including after implementation. Explain the choice and its trade-offs
  so future readers can understand it without the original conversation.

## Project Constraints

<!-- Preserve applicable local policies, critical boundaries and exceptions. -->

## Core Commands

<!-- Include only verified, frequently used commands. -->
