# Roadmap

Track work that needs prioritization, coordination or follow-up across sessions.
Handle routine requests directly. A Decision can exist without an item and an
item can ship without a Decision.

## Track work

- Use `docs/roadmap/active-roadmap.md` for new projects. Keep an existing active
  roadmap such as `docs/productization/active-roadmap.md` in place. Resolve any
  ambiguity about which roadmap is active before writing.
- For a status request, summarize the current roadmap without editing it.
  Initialize only when needed using `assets/roadmap.template.md`.
- Give an item a clear outcome and status. Add scope, acceptance, evidence or
  open questions only where helpful. Link relevant records using
  `Decision: [Topic](../decisions/YYYY-MM-DD-topic.md)`. Several items may
  reference one Decision. See `references/decision.md` for design choices.
- Update a tracked item when its state changes. Close it with the relevant
  verification evidence. Keep unimplemented work out of current-state docs.
- Keep execution plans in the session unless an explicit handoff needs a
  durable plan. Preserve existing plan and design links. Never move older
  documents just to change terminology.

## Replace or rotate

After an update, a roadmap over 2,000 lines warrants a rotation suggestion.
Length alone never blocks validation or triggers a rewrite.

When the user asks for replacement, keep the old roadmap as a dated, deprecated
file and preserve its links. Copy every unfinished item to the new active
roadmap with its original identifier. Resolve links from the new location.
Move ambiguous items to `Needs Triage`. Leave completed, cancelled, rejected,
deprecated and superseded items in the old file only. Compare the outstanding
items before and after. Report migration counts and any ambiguity. Resolve
missing items before claiming completion.
