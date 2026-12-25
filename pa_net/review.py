"""M0: a closed, deterministic review of synthetic line items only."""

import json
from pathlib import Path
import re

LIMIT = 262_144
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,47}")
QTY = re.compile(r"(?:0|[1-9][0-9]{0,8})(?:[.][0-9]{1,3})?")
APPROVED_SKILL = {"id": "area-v1", "kind": "unit-alias", "aliases": {"sqm": "m2"}}


class Refusal(ValueError):
    """A stable, non-sensitive reason code, suitable for stderr."""


def _object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise Refusal("duplicate_key")
    return result


def _reject_constant(_):
    raise Refusal("invalid_json")


def read_json(path: Path):
    try:
        with path.open("rb") as stream:
            raw = stream.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise Refusal("input_too_large")
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_object,
                          parse_constant=_reject_constant)
    except Refusal:
        raise
    except (RecursionError, ValueError, OSError) as exc:
        raise Refusal("unreadable_json") from exc


def _name(value):
    return isinstance(value, str) and ID.fullmatch(value) is not None


def _cents(value):
    return type(value) is int and 0 <= value <= 10**12


def _validate(task):
    if (type(task) is not dict or set(task) != {"task_id", "version", "items", "sources", "total"}
            or task["version"] != "0.1" or not _name(task["task_id"]) or not _cents(task["total"])):
        raise Refusal("invalid_task")
    items, sources = task["items"], task["sources"]
    if (type(sources) is not dict or len(sources) > 500
            or not all(_name(k) and _name(v) for k, v in sources.items())):
        raise Refusal("invalid_sources")
    if type(items) is not list or not 1 <= len(items) <= 500:
        raise Refusal("invalid_items")
    seen = set()
    for row in items:
        if (type(row) is not dict or set(row) != {"id", "ref", "qty", "unit", "rate", "amount"}
                or not all(_name(row[k]) for k in ("id", "ref", "unit"))
                or not isinstance(row["qty"], str) or not QTY.fullmatch(row["qty"])
                or not _cents(row["amount"]) or not _cents(row["rate"]) or row["id"] in seen):
            raise Refusal("invalid_row")
        seen.add(row["id"])


def _amounts(items, total):
    findings = []
    submitted = 0
    for row in items:
        whole, _, fraction = row["qty"].partition(".")
        milli = int(whole) * 1000 + int(fraction.ljust(3, "0"))
        rounded = (milli * row["rate"] + 500) // 1000
        submitted += row["amount"]
        if rounded != row["amount"]:
            findings.append({"code": "amount", "row": row["id"],
                             "actual": row["amount"], "expected": rounded})
    if submitted != total:
        findings.append({"code": "total", "actual": total, "expected": submitted})
    return findings, submitted


def _sources(items, sources, aliases):
    findings, checked, first = [], [], {}
    for row in items:
        ref, rid, unit = row["ref"], row["id"], row["unit"]
        if ref in first:
            findings.append({"code": "duplicate", "rows": [first[ref], rid], "ref": ref})
        else:
            first[ref] = rid
            if ref in sources:
                checked.append(ref)
        if ref not in sources:
            findings.append({"code": "missing", "row": rid, "ref": ref})
            continue
        expected = sources[ref]
        if aliases.get(unit, unit) != aliases.get(expected, expected):
            findings.append({"code": "unit", "row": rid, "ref": ref,
                             "actual": unit, "expected": expected})
    return findings, checked


def execute(task, *, approved=False, budget=1000, skill=None):
    """Run once. One synthetic credit per row per check; no persistent state."""
    if approved is not True:
        raise Refusal("approval_required")
    _validate(task)
    if skill is not None and skill != APPROVED_SKILL:
        raise Refusal("untrusted_skill")
    rows = task["items"]
    cost = 2 * len(rows)
    if type(budget) is not int or budget < cost:
        raise Refusal("budget_exceeded")
    events = ["authorized"]
    findings, submitted = _amounts(rows, task["total"])
    events.append("amounts")
    extra, checked = _sources(rows, task["sources"], skill["aliases"] if skill else {})
    events.append("sources")
    findings.extend(extra)
    status = "reject" if findings else "pass"
    if any(f["code"] == "missing" for f in findings):
        status = "needs_evidence"
    events.append("merge")
    return {"version": "0.1", "task_id": task["task_id"], "cost": cost,
            "skill": skill["id"] if skill else None, "events": events,
            "status": status, "checked": {"sum": submitted, "refs": checked},
            "findings": findings}
