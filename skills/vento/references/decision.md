# Decision

Record a choice when its rationale is hard to recover from code and tests and a
future maintainer could repeat an expensive mistake. A routine edit or a passing
idea needs no record. Keep execution steps and mutable implementation details
with their existing owners.

## Find the relevant decision

Before a consequential redesign, a recurring fix or a new record, search by
mechanism, module or constraint. For example, when the directory exists, run
`rg -il 'event replay|断线重连' docs/decisions/`. Follow relevant links,
including older project records. Read only direct matches in context. Check
whether a rejected option's assumptions still apply and follow replacements
before using a historical decision. Verify current behavior against source.

## Record the choice

Use one stable `docs/decisions/YYYY-MM-DD-topic.md` path dated when first
proposed or recorded. Write the body in the project language and use the
structural headings below. Adapt `assets/decision.template.md`, removing unused
sections and comments. Each record stands alone without a Roadmap entry,
ID, category or index.

Pick the status that describes the facts. These are independent choices.
A risky or expensive design may warrant a proposal before coding. A lesson from
a fix can start directly at Implemented. A reasoned rejection can stand alone.

| Status | Meaning |
| --- | --- |
| Proposed | Under discussion. Include risks and acceptance criteria when useful. |
| Accepted | Chosen and awaiting implementation. |
| Implemented | Verified in the code. Cite focused evidence where it matters. |
| Rejected | Keep a rejected proposal only when its reason can prevent a repeat mistake. |
| Superseded | Fully replaced. Keep the original reasoning and link its successor. |

Use one `Status: Implemented`-style line with the exact English status.
Use a nonempty `## Decision` or `## Proposal` section (`## 决策` or `## 方案`).
For Rejected, describe the discarded proposal and add a nonempty
`## Rejection reason` or `## 否决原因`. For Superseded, add one
`Superseded by: [Replacement](./YYYY-MM-DD-topic.md)` line linking to a
different Decision in the same directory.

## Keep the record useful

- If the choice and rationale hold, update the existing record in place. Correct
  broken references without copying current paths, commands or inventories.
  When a proposal ships, verify the behavior, update its status and describe
  the implemented choice in the present tense.
- For a partial change, narrow the original scope and link the exception. Leave
  still-valid decisions active.
- For a reversal or full replacement, preserve the old rationale and record the
  new choice. Mark the old record Superseded and link to its replacement.
  Leave the original file at its stable path.
- From the host project root, run the bundled `scripts/validate_vento_project.py`
  by its absolute path with `. --decision docs/decisions/YYYY-MM-DD-topic.md`.
  Substitute the actual filename. Repeat `--decision` for several changed files.

Privately check that a future reader can understand the choice outside this
conversation, the specific constraint, the strongest case for each real
alternative, the benefits and costs, and when to reconsider. Omit invented
options and duplicate facts. Report only material gaps or unresolved choices.
