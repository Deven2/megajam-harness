import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from harness.quality import grade, pick_changed, skill_delegates  # noqa: E402


def outcome(skills=(), agents=()):
    return {"error": "", "skills": list(skills), "agents": list(agents)}


class GradeTests(unittest.TestCase):
    delegates = {"ship": {"git-shipper"}, "devlog": set()}

    def test_skill_passes(self):
        self.assertEqual(grade({"expect_skill": "ship"}, outcome(skills=["ship"]), self.delegates), [])

    def test_skill_subagent_counts(self):
        self.assertEqual(grade({"expect_skill": "ship"}, outcome(agents=["git-shipper"]), self.delegates), [])

    def test_other_subagent_fails(self):
        self.assertTrue(grade({"expect_skill": "ship"}, outcome(agents=["trello-scribe"]), self.delegates))

    def test_forbidden_skill_fails(self):
        case = {"expect_skill": "devlog", "forbid_skills": ["ship"]}
        self.assertTrue(grade(case, outcome(skills=["devlog", "ship"]), self.delegates))

    def test_core_skills_name_their_subagent(self):
        self.assertEqual(skill_delegates()["ship"], {"git-shipper"})


class SelectionTests(unittest.TestCase):
    cases = [("ship-a", {"expect_skill": "ship"}), ("devlog-a", {"expect_skill": "devlog"})]
    delegates = {"ship": {"git-shipper"}, "devlog": set()}

    def names(self, changed):
        return [name for name, _ in pick_changed(self.cases, set(changed), self.delegates)]

    def test_skill_change_runs_its_cases(self):
        self.assertEqual(self.names(["core/skills/ship/SKILL.md"]), ["ship-a"])

    def test_subagent_change_runs_cases_of_skills_that_delegate(self):
        self.assertEqual(self.names(["core/agents/git-shipper.md"]), ["ship-a"])

    def test_case_change_runs_that_case(self):
        self.assertEqual(self.names(["evals/cases/devlog-a.toml"]), ["devlog-a"])

    def test_instructions_change_runs_all(self):
        self.assertEqual(self.names(["core/instructions/30-delegation.md"]), ["ship-a", "devlog-a"])

    def test_docs_change_runs_none(self):
        self.assertEqual(self.names(["docs/evals.md"]), [])


if __name__ == "__main__":
    unittest.main()
