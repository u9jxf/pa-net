"""Usage: python -m pa_net examples/budget.json --approve --skill skills/area-v1.json"""
import argparse
import json
from pathlib import Path
import sys

from .review import Refusal, execute, read_json


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("task", type=Path)
    parser.add_argument("--approve", action="store_true", help="Allow one local review")
    parser.add_argument("--skill", type=Path, help="Allowlisted declarative JSON only")
    parser.add_argument("--budget", type=int, default=1000)
    args = parser.parse_args()
    try:
        if not args.approve:
            raise Refusal("approval_required")
        skill = read_json(args.skill) if args.skill else None
        if args.skill and skill is None:
            raise Refusal("untrusted_skill")
        result = execute(read_json(args.task), approved=args.approve, budget=args.budget, skill=skill)
    except Refusal as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
