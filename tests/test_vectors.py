"""Independent checks for the M0 contract. M1 blind evaluation is a separate task."""
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
from random import Random
import unittest
from unittest.mock import patch

from pa_net.review import Refusal, execute, read_json

ROOT = Path(__file__).resolve().parents[1]


class Vectors(unittest.TestCase):
    def test_known_answers(self):
        for case in json.loads((ROOT / "examples/expected.json").read_text(encoding="utf-8")):
            task = read_json(ROOT / case["input"])
            skill = read_json(ROOT / case["skill"]) if case["skill"] else None
            self.assertEqual(execute(task, approved=True, skill=skill), case["expected"])

    def test_independent_decimal_oracle(self):
        rng = Random(2026)
        task = read_json(ROOT / "examples/budget.json")
        row = task["items"][0]
        task["sources"]["p1"] = row["unit"]
        for _ in range(1000):
            rate = rng.randrange(1, 100000)
            qty = f"{rng.randrange(1000)}.{rng.randrange(1000):03}"
            expected = int((Decimal(qty) * rate).quantize(Decimal(1), rounding=ROUND_HALF_UP))
            row.update(rate=rate, qty=qty, amount=expected)
            task["total"] = expected + 200
            self.assertEqual(execute(task, approved=True)["status"], "pass")
            row["amount"] += 1
            task["total"] += 1
            report = execute(task, approved=True)
            self.assertEqual(report["findings"][0]["expected"], expected)

    def test_denied_has_no_execution(self):
        task = read_json(ROOT / "examples/budget.json")
        with patch("pa_net.review._amounts") as calc, patch("pa_net.review._sources") as refs:
            for args in [{}, {"approved": True, "budget": 0}, {"approved": True, "skill": {}}]:
                with self.assertRaises(Refusal):
                    execute(task, **args)
            calc.assert_not_called()
            refs.assert_not_called()

    def test_local_only(self):
        task = read_json(ROOT / "examples/budget.json")
        with patch("socket.socket", side_effect=AssertionError("unexpected network")), \
                patch("subprocess.Popen", side_effect=AssertionError("external process")), \
                patch("builtins.open", side_effect=AssertionError("unexpected file IO")), \
                patch("pathlib.Path.open", side_effect=AssertionError("unexpected file IO")):
            execute(task, approved=True)
