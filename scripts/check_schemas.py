"""Optional developer check. The reference runner itself uses no dependencies."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def validator(name):
    schema = load(f"schemas/{name}.schema.json")
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


if __name__ == "__main__":
    task, report, skill = map(validator, ("task", "report", "skill"))
    cases = load("examples/expected.json")
    for case in cases:
        task.validate(load(case["input"]))
        report.validate(case["expected"])
        if case["skill"]:
            skill.validate(load(case["skill"]))
    print(f"{len(cases)} reference cases conform to Draft 2020-12.")
