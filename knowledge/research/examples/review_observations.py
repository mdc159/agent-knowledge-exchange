# Research illustration only. No policy or threshold has been adopted.
"""Offline example for two observations of one PR. No GitHub or provider calls."""

from datetime import datetime, timedelta
import json
import re
import sys


def compare(first, last):
    """Compare trusted observations. This does not establish merge readiness."""
    stamps = []
    for row in (first, last):
        stamp = datetime.fromisoformat(row["observed_at"].replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            raise ValueError
        stamps.append(stamp)
        for key in ("repo", "writer", "checks_version", "primary_event", "blocker_version"):
            if not isinstance(row[key], str) or not row[key].strip():
                raise ValueError
        if type(row["pr"]) is not int or row["pr"] < 1:
            raise ValueError
        if not re.fullmatch(r"[0-9a-f]{40}", row["head"]):
            raise ValueError
        if type(row["batches"]) is not int or not 0 <= row["batches"] <= 2:
            raise ValueError
        if type(row["blocking"]) is not int or row["blocking"] < 0:
            raise ValueError

    if any(first[k] != last[k] for k in ("repo", "pr", "writer")):
        return "STOP identity changed"
    if last["blocking"]:
        return "BLOCKED human decision" if last["batches"] == 2 else "HOLD blockers"
    if stamps[1] - stamps[0] < timedelta(minutes=1):
        return "WAIT insufficient interval"
    for key in ("head", "checks_version", "primary_event", "blocker_version", "blocking", "batches"):
        if first[key] != last[key]:
            return "WAIT collect two new observations"
    for row in (first, last):
        if row["head"] != row["checks_head"] or row["head"] != row["primary_head"]:
            return "HOLD stale evidence"
        required = ("required_green", "primary_passed", "failure_matrix_passed",
                    "dispositions_complete", "required_humans_clear")
        if not all(row[k] is True for k in required):
            return "HOLD missing evidence"
    return "STABLE verify evidence with the owning coordinator"


def evaluate(pair):
    try:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError
        return compare(*pair)
    except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
        return "HOLD invalid observations"


if __name__ == "__main__":
    try:
        result = evaluate(json.load(sys.stdin))
    except ValueError:
        result = "HOLD invalid JSON"
    print(result)
    sys.exit(0 if result.startswith("STABLE") else 1)
