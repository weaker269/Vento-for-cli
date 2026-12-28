import re
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1] / "skills"
SHARED = SKILLS / "vento"


class PluginEntriesTest(unittest.TestCase):
    def test_shortcuts_resolve_the_same_modes_as_the_router(self):
        router = (SHARED / "SKILL.md").read_text(encoding="utf-8")
        modes = re.findall(r"\| `vento (\w+)` .*?\]\((references/[^)]+)\)", router)
        self.assertEqual(6, len(modes))
        for name, reference in modes:
            with self.subTest(mode=name):
                folder = SKILLS / name
                shortcut = (folder / "SKILL.md").read_text(encoding="utf-8")
                targets = {(folder / link).resolve(strict=True) for link in re.findall(r"\]\(([^)]+)\)", shortcut)}
                self.assertEqual({SHARED / "SKILL.md", SHARED / reference}, targets)

    def test_menu_names_descriptions_and_prompt_targets(self):
        for entry in SKILLS.glob("*/SKILL.md"):
            name = entry.parent.name
            with self.subTest(skill=name):
                frontmatter = entry.read_text(encoding="utf-8").split("---", 2)[1]
                fields = dict(re.findall(r"^(name|description): (.+)$", frontmatter, re.M))
                metadata = (entry.parent / "agents/openai.yaml").read_text(encoding="utf-8")
                ui = dict(re.findall(r'^  (\w+): "(.+)"$', metadata, re.M))
                self.assertEqual(name, fields["name"])
                self.assertEqual("Vento" if name == "vento" else f"Vento {name.title()}", ui["display_name"])
                self.assertEqual(fields["description"], ui["short_description"])
                self.assertRegex(ui["short_description"], r"[\u4e00-\u9fff]")
                self.assertTrue(ui["default_prompt"].startswith(f"$vento:{name} "))
                self.assertRegex(ui["default_prompt"], r"[\u4e00-\u9fff]")
