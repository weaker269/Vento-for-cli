#!/usr/bin/env python3
"""Run lightweight structural checks for Vento project assets."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\n(?P<body>.*?)\n---\n", re.DOTALL)
CURRENT_STATE_NAME_RE = re.compile(r"(?:^|[-_])(?:codebase-)?current-state(?:[-_]|$)", re.IGNORECASE)

ACTIVE_ROADMAPS = ("docs/roadmap/active-roadmap.md", "docs/productization/active-roadmap.md")
DECISION_STATUSES = {"Proposed", "Accepted", "Implemented", "Rejected", "Superseded"}
# Older roadmaps used Spec and Plan fields. Keep checking those references in place.
PLANNING_FIELD_RE = re.compile(
    r"^\s*(?:-\s*)?(?:(?:Parent|Related)\s+)?(?:Decisions?|Spec|Plan|(?:相关)?决策)\b[^:：\n]*[:：]", re.I
)
BACKTICK_MD_RE = re.compile(r"`([^`\s]+\.md)`")
MARKDOWN_LINK_MD_RE = re.compile(r"\[[^\]\n]*\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")
EXAMPLE_RE = re.compile(r"<!--.*?-->|^ {0,3}(```|~~~)[^\n]*\n.*?^ {0,3}\1[ \t]*$", re.M | re.S)


def check_guidance(path: Path) -> tuple[list[str], list[str]]:
    issues: list[str] = []
    warnings: list[str] = []
    text = path.read_text()
    lines = text.splitlines()

    if "[TODO" in text:
        issues.append(f"{path}: contains TODO placeholder")
    if "## Project Snapshot" in text:
        warnings.append(f"{path}: prefer 'Project Identity' over inventory-style 'Project Snapshot'")
    if "## Key Paths" in text:
        warnings.append(f"{path}: prefer pointer-level 'Context Entry Points' over detailed 'Key Paths'")
    if "## Commands" in text:
        warnings.append(f"{path}: prefer minimal 'Core Commands' over broad command inventories")
    if len(lines) > 180:
        warnings.append(f"{path}: {len(lines)} lines; project guidance may be carrying current-state detail")

    path_refs = len(re.findall(r"`[^`]*(?:apps/|src/|packages/|docs/)[^`]*`", text))
    docs_refs = text.count("docs/")
    command_lines = sum(
        1 for line in lines if re.match(r"^\s*(pnpm|npm|yarn|pytest|uvicorn|python3|cd )\b", line)
    )

    if path_refs > 25:
        warnings.append(f"{path}: {path_refs} inline path references; move detailed module maps to current-state or project skills")
    if docs_refs > 10:
        warnings.append(f"{path}: {docs_refs} docs/ references; move docs inventories to current-state or project-navigation skills")
    if command_lines > 10:
        warnings.append(f"{path}: {command_lines} command lines; move task-specific validation matrices to project skills")

    return issues, warnings


def check_skill(path: Path) -> list[str]:
    issues: list[str] = []
    text = path.read_text()
    match = FRONTMATTER_RE.match(text)
    if not match:
        return [f"{path}: missing YAML frontmatter"]

    body = match.group("body")
    if not re.search(r"^name:\s*\S+", body, re.MULTILINE):
        issues.append(f"{path}: missing name in frontmatter")
    if not re.search(r"^description:\s*\S+", body, re.MULTILINE):
        issues.append(f"{path}: missing description in frontmatter")
    if "[TODO" in text or "TODO:" in text:
        issues.append(f"{path}: contains TODO placeholder")
    return issues


def check_construct_boundaries(root: Path) -> list[str]:
    warnings: list[str] = []
    construct_root = root / "docs" / "construct"
    if not construct_root.exists():
        return warnings

    for doc in sorted(construct_root.rglob("*.md")):
        if CURRENT_STATE_NAME_RE.search(doc.stem):
            warnings.append(
                f"{doc}: current-state entrypoint appears to be under docs/construct; "
                "prefer docs/codebase-current-state.md"
            )

    return warnings


def check_planning_assets(root: Path) -> tuple[list[str], list[str]]:
    issues: list[str] = []
    warnings: list[str] = []
    for relative in ACTIVE_ROADMAPS:
        roadmap = root / relative
        if not roadmap.is_file():
            continue
        text = roadmap.read_text(encoding="utf-8")
        count = len(text.splitlines())
        if count > 2000:
            warnings.append(f"{roadmap}: {count} lines, consider rotating the roadmap")

        # Keep line numbers stable when skipping commented examples and code fences.
        text = EXAMPLE_RE.sub(lambda m: "\n" * m[0].count("\n"), text)
        for number, line in enumerate(text.splitlines(), start=1):
            field = PLANNING_FIELD_RE.match(line)
            refs = [(ref, root / ref) for ref in BACKTICK_MD_RE.findall(line)]
            refs += [(ref, roadmap.parent / ref) for ref in MARKDOWN_LINK_MD_RE.findall(line)]
            for ref, target in refs:
                if not field and "decisions" not in Path(ref).parts:
                    continue
                if "://" in ref or "<" in ref:
                    continue
                if not target.is_file():
                    issues.append(f"{roadmap}:{number}: linked planning artifact does not exist: {ref}")

    # Existing designs keep their original status vocabulary until explicitly migrated.
    for folder in ("docs/productization/specs", "docs/roadmap/specs"):
        for legacy in sorted((root / folder).glob("*.md")):
            if legacy.name == "README.md":
                continue
            match = re.search(r"^Status:[ \t]*(.+)$", legacy.read_text(encoding="utf-8"), re.M)
            if not match or match[1].strip(" `*") not in {"Draft", "Accepted", "Implemented", "Superseded"}:
                warnings.append(f"{legacy}: missing or unrecognized legacy Status")

    if (root / "docs/superpowers").is_dir():
        warnings.append("docs/superpowers: legacy tool-specific planning path, preserve existing links")
    return issues, warnings


def check_decision(path: Path, issues: list[str]) -> Path | None:
    text = EXAMPLE_RE.sub("", path.read_text(encoding="utf-8"))
    statuses = re.findall(r"^Status:[ \t]*(.*)$", text, re.M)
    if len(statuses) != 1 or statuses[0].strip() not in DECISION_STATUSES:
        issues.append(f"{path}: expected one Status line with {', '.join(sorted(DECISION_STATUSES))}")
        return None

    status = statuses[0].strip()
    populated: set[str] = set()
    heading = ""
    for line in text.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip().casefold()
        elif line.startswith(("#", "Status:", "Superseded by:")):
            continue
        elif heading and re.search(r"\w", line):
            populated.add(heading)
    if not populated.intersection({"decision", "proposal", "决策", "方案"}):
        issues.append(f"{path}: missing or empty Decision or Proposal section")
    if status == "Rejected" and not populated.intersection({"rejection reason", "否决原因"}):
        issues.append(f"{path}: missing or empty Rejection reason section")

    if status == "Superseded":
        links = re.findall(r"^Superseded by:(.*)$", text, re.M)
        match = MARKDOWN_LINK_MD_RE.fullmatch(links[0].strip()) if len(links) == 1 else None
        if not match:
            issues.append(f"{path}: expected a Superseded by link to the replacement Decision")
            return None
        return (path.parent / match[1]).resolve()
    return None


def check_decisions(root: Path, paths: list[Path] | None = None) -> list[str]:
    directory = (root / "docs/decisions").resolve()
    if paths is None:
        paths = sorted(p for p in directory.glob("*.md") if p.name != "README.md")
    issues: list[str] = []
    checked: set[Path] = set()
    for entry in paths:
        path: Path | None = (root / entry).resolve()
        chain: set[Path] = set()
        while path is not None and path not in checked:
            if path in chain:
                issues.append(f"{path}: replacement cycle in Superseded by links")
                break
            if (path.parent != directory or path.suffix != ".md"
                    or path.name == "README.md" or not path.is_file()):
                issues.append(f"{entry}: expected an existing Decision under docs/decisions/, got {path}")
                break
            chain.add(path)
            path = check_decision(path, issues)
        checked.update(chain)
    return issues


def discover_authoritative_guidance(root: Path) -> tuple[str | None, str | None]:
    agents_md = root / "AGENTS.md"
    claude_md = root / "CLAUDE.md"
    agents_exists = agents_md.exists()
    claude_exists = claude_md.exists()
    agents_text = agents_md.read_text(encoding="utf-8", errors="replace") if agents_exists else ""
    claude_text = claude_md.read_text(encoding="utf-8", errors="replace") if claude_exists else ""
    agents_to_claude = "vento-bridge: authoritative=CLAUDE.md" in agents_text
    claude_to_agents = "@AGENTS.md" in claude_text

    if claude_to_agents and not agents_exists:
        return None, "CLAUDE.md imports missing AGENTS.md"
    if agents_to_claude and not claude_exists:
        return None, "AGENTS.md points to missing CLAUDE.md"

    if agents_exists and not claude_exists:
        return "AGENTS.md", None
    if claude_exists and not agents_exists:
        return "CLAUDE.md", None
    if not agents_exists and not claude_exists:
        return None, None

    if agents_to_claude and claude_to_agents:
        return None, "AGENTS.md and CLAUDE.md form a circular authority bridge"
    if agents_to_claude:
        return "CLAUDE.md", None
    if claude_to_agents:
        return "AGENTS.md", None
    return None, "AGENTS.md and CLAUDE.md contain independent guidance; choose one authoritative file"


def check_cross_agent_bridge(root: Path) -> list[str]:
    """Validate native-only guidance or a one-way bridge to the first host."""
    warnings: list[str] = []
    agents_skills = root / ".agents" / "skills"
    claude_skills = root / ".claude" / "skills"

    _, guidance_error = discover_authoritative_guidance(root)
    if guidance_error:
        warnings.append(f"{root}: {guidance_error}")

    agents_present = agents_skills.exists() or agents_skills.is_symlink()
    claude_present = claude_skills.exists() or claude_skills.is_symlink()
    if agents_present and claude_present:
        if agents_skills.is_symlink() and claude_skills.is_symlink():
            warnings.append(
                f"{root}: both project skill directories are symlinks; circular or missing authority is likely"
            )
        elif agents_skills.is_symlink():
            if agents_skills.resolve() != claude_skills.resolve():
                warnings.append(f"{agents_skills}: does not point to Claude Code's authoritative skills")
        elif claude_skills.is_symlink():
            if claude_skills.resolve() != agents_skills.resolve():
                warnings.append(f"{claude_skills}: does not point to Codex's authoritative skills")
        else:
            warnings.append(
                f"{root}: .agents/skills and .claude/skills are independent directories; "
                "reconcile split-brain explicitly"
            )
    elif agents_skills.is_symlink() and not agents_skills.exists():
        warnings.append(f"{agents_skills}: broken skill bridge")
    elif claude_skills.is_symlink() and not claude_skills.exists():
        warnings.append(f"{claude_skills}: broken skill bridge")

    return warnings


def project_skill_files(root: Path) -> list[Path]:
    """Return unique project skills from either host's authoritative directory."""
    files: dict[Path, Path] = {}
    for skills_root in (root / ".agents" / "skills", root / ".claude" / "skills"):
        if not skills_root.exists():
            continue
        for skill_md in sorted(skills_root.glob("*/SKILL.md")):
            files.setdefault(skill_md.resolve(), skill_md)
    return list(files.values())


def check_project(root: Path) -> tuple[list[str], list[str]]:
    issues: list[str] = []
    warnings: list[str] = []

    for guidance in (root / "AGENTS.md", root / "CLAUDE.md"):
        if guidance.exists():
            guidance_issues, guidance_warnings = check_guidance(guidance)
            issues.extend(guidance_issues)
            warnings.extend(guidance_warnings)

    for skill_md in project_skill_files(root):
        issues.extend(check_skill(skill_md))

    warnings.extend(check_construct_boundaries(root))
    warnings.extend(check_cross_agent_bridge(root))
    planning_issues, planning_warnings = check_planning_assets(root)
    issues.extend(planning_issues)
    warnings.extend(planning_warnings)

    issues.extend(check_decisions(root))
    return issues, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", type=Path)
    parser.add_argument(
        "--decision", action="append", type=Path, metavar="PATH",
        help="check only this project-relative Decision and its replacement chain (repeatable)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"project root is not a directory: {root}")
    if args.decision:
        issues, warnings = check_decisions(root, args.decision), []
    else:
        issues, warnings = check_project(root)

    if issues:
        print("Vento validation issues:")
        for issue in issues:
            print(f"- {issue}")
    if warnings:
        print("Vento validation warnings:")
        for warning in warnings:
            print(f"- {warning}")
    if issues:
        return 1
    print("Vento validation passed" + (" with warnings" if warnings else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
