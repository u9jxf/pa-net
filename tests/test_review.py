import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from pa_net.review import Refusal, execute, read_json

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/budget.json"
SKILL = ROOT / "skills/area-v1.json"


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.task = read_json(EXAMPLE)
        self.task["sources"]["p1"] = "m2"

    def review(self, **overrides):
        controls = {"approved": True, "budget": 4, **overrides}
        return execute(self.task, **controls)

    def test_exact_half_cent_and_scoped_evidence(self):
        result = self.review()
        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["checked"], {"refs": ["p1", "p2"], "sum": 453})
        self.assertEqual(result["cost"], 4)
        self.assertEqual(result["events"], ["authorized", "amounts", "sources", "merge"])
        self.assertEqual(result["findings"], [])

    def test_arithmetic_error_is_not_a_second_total_error(self):
        self.task["items"][0]["amount"] = 252
        self.task["total"] = 452
        result = self.review()
        self.assertEqual(result["status"], "reject")
        self.assertEqual(result["findings"], [
            {"code": "amount", "row": "a", "actual": 252, "expected": 253}
        ])

    def test_total(self):
        self.task["total"] = 500
        self.assertEqual(self.review()["findings"], [
            {"code": "total", "actual": 500, "expected": 453}
        ])

    def test_duplicate_includes_both_rows(self):
        self.task["items"][1].update(ref="p1", unit="m2")
        self.assertEqual(self.review()["findings"], [
            {"code": "duplicate", "rows": ["a", "b"], "ref": "p1"}
        ])

    def test_missing_precedes_reject(self):
        self.task = read_json(ROOT / "examples/missing.json")
        result = self.review()
        self.assertEqual(result["status"], "needs_evidence")
        self.assertEqual([f["code"] for f in result["findings"]], ["amount", "missing"])
        self.assertEqual(result["findings"][1], {"code": "missing", "row": "b", "ref": "p2"})
        self.assertEqual(result["checked"]["refs"], ["p1"])

    def test_skill_transfer_is_explicit_and_reversible(self):
        self.task = read_json(EXAMPLE)
        before = self.review()
        self.assertEqual(before["status"], "reject")
        self.assertEqual(before["findings"], [
            {"code": "unit", "row": "a", "actual": "m2", "expected": "sqm", "ref": "p1"}
        ])
        after = self.review(skill=read_json(SKILL))
        self.assertEqual((after["status"], after["skill"]), ("pass", "area-v1"))
        self.assertEqual(self.review(), before)

    def test_skill_cannot_hide_real_unit_error(self):
        self.task["items"][0]["unit"] = "kg"
        self.assertEqual(self.review(skill=read_json(SKILL))["status"], "reject")

    def test_untrusted_skill(self):
        for alias in [{"kg": "pc"}, {"sqm": "kg"}]:
            with self.assertRaises(Refusal):
                self.review(skill={**read_json(SKILL), "aliases": alias})
        with self.assertRaises(Refusal):
            self.review(skill={**read_json(SKILL), "script": "launch"})

    def test_invalid_inputs(self):
        for name, value in [("qty", "1.2345"), ("qty", "1e3"), ("amount", True),
                            ("qty", 1.2), ("rate", -1), ("unit", ""), ("id", "b"),
                            ("extra", 0), ("qty", "9" * 5000)]:
            with self.subTest(name=name):
                self.setUp()
                self.task["items"][0][name] = value
                with self.assertRaises(Refusal):
                    self.review()
        self.setUp()
        self.task["version"] = "2.0"
        with self.assertRaises(Refusal):
            self.review()

    def test_deny_and_budget(self):
        for options in [{"approved": False}, {"budget": 3}, {"approved": 1}]:
            with self.assertRaises(Refusal):
                self.review(**options)


class CommandTests(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, "-m", "pa_net", *args], cwd=ROOT,
                              capture_output=True, text=True, check=False)

    def test_cli_denies_before_read(self):
        result = self.invoke("nonexistent.json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("approval_required", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_cli_contract(self):
        args = (str(EXAMPLE), "--approve", "--skill", str(SKILL))
        result = self.invoke(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["status"], "pass")
        self.assertEqual(result.stdout, self.invoke(*args).stdout)

    def test_no_leak_on_parse_error(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "private.json"
            for content in ['{"id":"secret","id":"second"}', 'NaN', 'null', '[', 'x' * 300000]:
                path.write_text(content, encoding="utf-8")
                result = self.invoke(str(path), "--approve")
                self.assertEqual(result.returncode, 2)
                self.assertNotIn(directory, result.stderr)
                self.assertNotIn("secret", result.stderr)
                self.assertEqual(result.stdout, "")
