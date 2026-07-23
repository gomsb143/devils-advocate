#!/usr/bin/env python3
"""
devils-advocate-stats

Reads ~/.devils-advocate/log.jsonl and prints a summary:
- total times invoked
- breakdown by level
- how many objections were dealbreakers vs survivable vs "held up"
- how many led to a revised plan vs a successful defense vs unresolved
"""
import json
import os
from collections import Counter

LOG_PATH = os.path.expanduser("~/.devils-advocate/log.jsonl")


def load_entries():
    if not os.path.exists(LOG_PATH):
        return []
    entries = []
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return entries


def main():
    entries = load_entries()
    if not entries:
        print("No devil's advocate runs logged yet.")
        print(f"(expected log at {LOG_PATH})")
        return

    total = len(entries)
    by_level = Counter(e.get("level", "unknown") for e in entries)
    by_severity = Counter(e.get("severity", "unknown") for e in entries)
    by_outcome = Counter(e.get("outcome", "unresolved") for e in entries)

    print(f"Devil's Advocate — {total} run{'s' if total != 1 else ''} logged\n")

    print("By level:")
    for level in ("mild", "standard", "brutal"):
        if by_level.get(level):
            print(f"  {level:10s} {by_level[level]}")

    print("\nBy severity:")
    for sev in ("dealbreaker", "survivable", "holds_up", "n/a"):
        if by_severity.get(sev):
            label = "n/a (abstract topic)" if sev == "n/a" else sev
            print(f"  {label:20s} {by_severity[sev]}")

    print("\nBy outcome:")
    for outcome in ("revised", "defended", "unresolved"):
        if by_outcome.get(outcome):
            print(f"  {outcome:12s} {by_outcome[outcome]}")

    revised = by_outcome.get("revised", 0)
    if total:
        pct = round(100 * revised / total)
        print(f"\n{pct}% of stress-tested decisions were revised after pushback.")


if __name__ == "__main__":
    main()
