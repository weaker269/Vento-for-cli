# Vento

Vento 0.5.1 is one plugin for Codex and Claude Code with a general entry point
and six shortcuts.
A new project starts with two files. Routine changes go straight to
implementation and focused verification. Only update knowledge the work
invalidates or a future maintainer will need.

## Using Vento

In Codex, type `$vento` and choose a skill by its English name and Chinese
description. In Claude Code, type `/vento:` to choose a command. Add your
request in natural language. Use **Vento** when you want it to pick a mode.

| Codex menu | Claude Code | Example request |
| --- | --- | --- |
| [Vento](skills/vento/SKILL.md) | `/vento:vento` | 我刚接手项目，帮我梳理现状和接下来的工作。 |
| [Vento Bootstrap](skills/vento/references/bootstrap.md) | `/vento:bootstrap` | 初始化项目规范，保留已有约束。 |
| [Vento Skills](skills/vento/references/skills.md) | `/vento:skills` | 把刚才的部署流程整理成项目 Skill。 |
| [Vento Roadmap](skills/vento/references/roadmap.md) | `/vento:roadmap` | 看看还有哪些需求没完成。 |
| [Vento Decision](skills/vento/references/decision.md) | `/vento:decision` | 查一下之前为什么放弃自动重试。 |
| [Vento Review](skills/vento/references/review.md) | `/vento:review` | 对照代码检查启动说明有没有过时。 |
| [Vento Visualize](skills/vento/references/visualize.md) | `/vento:visualize` | 画出一次请求的调用链和失败分支。 |

Each shortcut selects one mode. All seven skills use the same rules,
references, templates and scripts under `skills/vento/`.

## Project layout

A fresh Codex project starts here. Claude Code uses `CLAUDE.md` in place of
`AGENTS.md`.

```text
AGENTS.md                        project rules and essential commands
docs/codebase-current-state.md   current facts and source entry points
```

Add the following only as needed. Bootstrap leaves out empty directories,
example records, diagrams and execution plans.

| Optional location | Purpose |
| --- | --- |
| `.agents/skills/<scenario>/SKILL.md` or `.claude/skills/<scenario>/SKILL.md` | How to perform a recurring or risky task |
| `docs/roadmap/active-roadmap.md` | Goals, priorities and progress |
| `docs/decisions/YYYY-MM-DD-topic.md` | Why a choice holds or was rejected |
| `docs/construct/<topic>.md` | Complex implemented domain behavior |

### When to record a Decision

For a small fix, run the relevant checks and finish. If the fix uncovers a
constraint that code and tests cannot explain, search related records first.
Update the existing owner or write a short [Decision](skills/vento/assets/decision.template.md).
A high-risk design can start with a proposal. A lesson from a completed fix can
start directly at `Implemented`. A costly dead end can start at `Rejected`.

```markdown
# Check the previous request before retrying

Status: Implemented

## Decision

Look up the original request before resubmitting a timed-out operation.

## Reason

The upstream may have completed the write when the client lost the response.

## Consequences

The extra lookup prevents duplicate writes. Revisit when the upstream supports
idempotency keys.
```

The five statuses are `Proposed`, `Accepted`, `Implemented`, `Rejected` and
`Superseded`. Use the one that applies. Keep paths stable when status changes.
Preserve the original rationale when replacing a decision. A roadmap can link
a record with `Decision: [Retry policy](../decisions/2026-12-01-retry.md)`.

### Diagrams on request

Visualize traces current code, configuration and tests to answer one question.
Archify produces local HTML under `.archify/` or an SVG for a README. Keep
session evidence local. Inspect the result at reading size before claiming
visual quality. Ordinary work, Bootstrap and Review require no drawing tools.

### Upgrading from 0.4

- Keep existing maps and roadmaps in `docs/productization/`. Existing Spec and
  Plan links still resolve in place. New Decisions use `docs/decisions/`.
  Vento does not migrate or delete project files automatically.
- When refreshing an older host, replace the Vento maintenance checklist with
  scoped guidance. Keep the project's own rules and custom constraints.
- Review combines structural validation and factual refresh. Visualize replaces
  Architecture and Flows. The old drawing scripts have been retired. Existing
  diagrams and manifests remain usable as historical references and carry no
  ongoing registration, synchronization or validation requirement.

## Native-First Cross-Agent Support

Use the first host's rules and skills as the authority. Add the other host
only when requested. Create a skill symlink only when project skills exist.

| First host | Second host guidance | Skill link |
| --- | --- | --- |
| Codex | `CLAUDE.md` imports `@AGENTS.md` | `.claude/skills -> ../.agents/skills` |
| Claude Code | `AGENTS.md` points Codex to `CLAUDE.md` | `.agents/skills -> ../.claude/skills` |

Vento reports independent guidance or duplicate skill trees so their owners
can resolve conflicts without overwriting existing project rules.

## Install In Codex

Clone the repository into the directory used by the local marketplace entry.

```bash
mkdir -p ~/plugins
git clone <repo-url> ~/plugins/vento
```

For a new personal marketplace, save this example as
`~/.agents/plugins/marketplace.json`. If the file exists, merge just the
Vento entry into its `plugins` array and keep the other entries.

```json
{
  "name": "personal",
  "interface": {
    "displayName": "Personal"
  },
  "plugins": [
    {
      "name": "vento",
      "source": {
        "source": "local",
        "path": "./plugins/vento"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Productivity"
    }
  ]
}
```

Install Vento from the personal marketplace.

```bash
codex plugin add vento@personal
```

Start a new Codex thread after installing or updating the plugin.

## Install In Claude Code

From the Vento checkout, register the local marketplace and install the plugin.

```bash
claude plugin marketplace add "$PWD"
claude plugin install vento@vento --scope user --yes
claude plugin details vento@vento
```

For an existing installation, update it after refreshing the checkout.

```bash
claude plugin marketplace update vento
claude plugin update vento@vento --scope user --yes
claude plugin enable vento@vento --scope user
```

Start a new Claude Code session and try `/vento:vento` or a shortcut such as
`/vento:review`. See
[Claude Code compatibility](skills/vento/references/claude-code.md) for
verification and bridge details.

## Local checks

From the Vento checkout, replace the example host path and filename. The
read-only Python scripts are also bundled under `skills/vento/scripts/`.

```bash
python3 scripts/validate_vento_project.py /path/to/project
python3 scripts/validate_vento_project.py /path/to/project --decision docs/decisions/2026-12-01-retry.md
```

Use `--decision` for a changed record and its replacement chain. Repeat the
option for several records. A full structural check also covers existing
guidance, skills, bridges and planning links. Warnings are advisory. Errors
return exit code 1. Code behavior and trade-offs still need human or agent review.

For contributors, run the plugin checks and regression suite from this checkout.

```bash
python3 scripts/validate_claude_plugin.py .
claude plugin validate .
python3 -B -m unittest discover -s tests -v
```
