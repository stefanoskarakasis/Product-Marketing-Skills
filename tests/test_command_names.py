"""A command must never share its name with a skill.

In a Claude Code plugin install, a command and a skill with the same name in one plugin collide:
the command file loads and SKILL.md never does. Commands are verb phrases; skills keep their names.

Commands are also hidden from the model (disable-model-invocation), so the skill listing shows each
job once. pmm-positioning is the exception: the plugin directory refuses that key there.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRECTORY_PLUGINS = {"pmm-positioning"}


def skill_names():
    names = set()
    for p in ROOT.rglob("SKILL.md"):
        if ".git" in p.parts:
            continue
        m = re.search(r"^name:\s*(\S+)", p.read_text(encoding="utf-8"), re.M)
        names.add(m.group(1) if m else p.parent.name)
        names.add(p.parent.name)
    return names


class TestCommandNames(unittest.TestCase):
    def test_no_command_shares_a_skill_name(self):
        skills = skill_names()
        bad = [str(c.relative_to(ROOT)) for c in ROOT.glob("*/commands/*.md") if c.stem in skills]
        self.assertEqual(bad, [], "rename the command: it hides the skill with the same name")

    def test_commands_are_hidden_from_the_model(self):
        bad = []
        for c in ROOT.glob("*/commands/*.md"):
            if c.parts[-3] in DIRECTORY_PLUGINS:
                continue
            head = c.read_text(encoding="utf-8").split("\n---\n", 1)[0]
            if not re.search(r"^disable-model-invocation:\s*true\s*$", head, re.M):
                bad.append(str(c.relative_to(ROOT)))
        self.assertEqual(bad, [], "add 'disable-model-invocation: true' to the command frontmatter")


if __name__ == "__main__":
    unittest.main()
