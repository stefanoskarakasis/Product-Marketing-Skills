"""Every skill carries the evidence rule the README promises."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULE = "**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it unverified or ask."


class TestNeverInvent(unittest.TestCase):
    def test_every_skill_states_the_rule_before_its_first_section(self):
        skills = [p for p in ROOT.rglob("SKILL.md") if ".git" not in p.parts]
        self.assertTrue(skills)
        bad = [str(p.relative_to(ROOT)) for p in skills
               if RULE not in p.read_text(encoding="utf-8").split("\n## ", 1)[0]]
        self.assertEqual(bad, [], "add the 'Never invent' line above the first section")


if __name__ == "__main__":
    unittest.main()
