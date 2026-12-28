from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = ROOT / "skills" / "vento" / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

import validate_vento_project as validator


class DecisionTest(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.directory = self.root / "docs/decisions"

    def write(self, name: str, content: str) -> Path:
        self.directory.mkdir(parents=True, exist_ok=True)
        path = self.directory / name
        path.write_text(content, encoding="utf-8")
        return path

    def validate(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-B", ROOT / "scripts/validate_vento_project.py", self.root, *args],
            text=True, capture_output=True,
        )

    def test_two_file_project_has_no_optional_dependencies(self) -> None:
        (self.root / "docs").mkdir()
        (self.root / "AGENTS.md").write_text("See `docs/codebase-current-state.md`.\n")
        (self.root / "docs/codebase-current-state.md").write_text("# Project\n")
        result = self.validate()
        self.assertEqual(0, result.returncode, result)
        self.assertFalse(self.directory.exists())

    def test_standalone_records_and_no_compulsory_roadmap(self) -> None:
        self.write("a.md", "Status: Proposed\n## Proposal\nUse a cursor.")
        self.write("b.md", "Status: Accepted\n## 方案\n按游标恢复。")
        self.write("c.md", "Status: Implemented\n## 决策\n保留上次事件编号。")
        self.write("d.md", "Status: Rejected\n## 方案\n自动重试。\n## 否决原因\n请求不幂等。")
        self.write("e.md", "Status: Superseded\nSuperseded by: [Cursor](./c.md#why)\n## Decision\nReplay all.")
        self.assertEqual([], validator.check_decisions(self.root))

    def test_status_is_unique_and_known(self) -> None:
        for header in ("", "Status: Draft", "Status: Accepted\nStatus: Implemented", "Status:"):
            with self.subTest(header=header):
                self.write("a.md", f"{header}\n## Decision\nUse a cursor.")
                self.assertIn("Status", validator.check_decisions(self.root)[0])

    def test_empty_sections_and_template_comments_dont_count(self) -> None:
        template = SCRIPT_DIR.parent / "assets/decision.template.md"
        for text in (
            template.read_text(),
            "Status: Accepted\n## Decision\n- \n## Reason\nA reason alone.",
            "Status: Accepted\n## Decision\n### Scope\n",
            "Status: Proposed\n```md\n## Proposal\nOnly an example.\n```",
            "Status: Implemented\n## 决策\n<!-- content -->\n## 影响\n延迟增加。",
        ):
            with self.subTest(text=text):
                self.write("a.md", text)
                self.assertTrue(validator.check_decisions(self.root))

    def test_rejection_requires_a_reason(self) -> None:
        base = "Status: Rejected\n## Proposal\nRetry.\n## Rejection reason\n"
        self.write("a.md", base + "\n## Consequences\nLost progress.")
        self.assertIn("Rejection reason", validator.check_decisions(self.root)[0])
        self.write("a.md", base + "The operation is not idempotent.")
        self.assertEqual([], validator.check_decisions(self.root))

    def test_replacement_must_be_an_existing_decision(self) -> None:
        (self.root / "README.md").write_text("# Docs")
        self.write("valid.md", "Status: Implemented\n## Decision\nUse a cursor.")
        for link in ("", "[missing](missing.md)", "[external](../../README.md)", "[A](valid.md) [B](b.md)"):
            with self.subTest(link=link):
                self.write("a.md", f"Status: Superseded\nSuperseded by: {link}\n## Decision\nRetry.")
                self.assertTrue(validator.check_decisions(self.root))
        self.write("a.md", "Status: Superseded\n## Decision\nSuperseded by: [A](valid.md)")
        self.assertIn("empty Decision", validator.check_decisions(self.root)[0])

    def test_scoped_check_follows_replacements_without_scanning_other_records(self) -> None:
        self.write("bad.md", "Status: Invalid")
        for name, target in (("a", "b"), ("b", "c"), ("c", "b")):
            self.write(f"{name}.md", f"Status: Superseded\nSuperseded by: [New](./{target}.md)\n## Decision\nOld.")
        result = self.validate("--decision", "docs/decisions/a.md")
        self.assertEqual(1, result.returncode)
        self.assertIn("cycle", result.stdout)
        self.assertNotIn("bad.md", result.stdout)
        self.write("c.md", "Status: Implemented\n## Decision\nNew.")
        result = self.validate("--decision", "docs/decisions/a.md", "--decision", "docs/decisions/c.md")
        self.assertEqual(0, result.returncode, result)
        self.assertEqual(1, self.validate().returncode)
        self.assertEqual(1, self.validate("--decision", "docs/decisions/missing.md").returncode)


if __name__ == "__main__":
    unittest.main()
