"""Rank observations or summarize a human review. Reads JSON from stdin only."""
import argparse
import json
import sys

DIMENSIONS = ("visual", "responsive", "accessibility", "architecture", "interaction", "consistency")
HEURISTICS = tuple(str(i) for i in range(1, 11))
ACTIONS = {"MAGIC", "DASHBOARD", "FILTERS", "INIT", "DOCUMENT", "LAYOUT", "TYPESET", "ADAPT", "TABLE", "AUDIT",
           "DISTILL", "DESIGN SYSTEM", "HARDEN", "POLISH", "OPTIMIZE", "VISUAL QA"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def observation(row):
    check(isinstance(row, dict) and isinstance(row.get("evidence"), str)
          and row["evidence"].strip(), "Every entry needs an evidence statement")


def suggest(rows):
    check(isinstance(rows, list), "Expected an array of interventions")
    seen = set()
    for row in rows:
        observation(row)
        command = row.get("command")
        check(isinstance(command, str) and command in ACTIONS, "Unknown intervention")
        check(command not in seen, "Consolidate duplicate interventions")
        seen.add(command)
        for field, maximum in (("impact", 4), ("reach", 3), ("complexity", 3), ("count", None)):
            value = row.get(field)
            check(type(value) is int and value >= 1 and (not maximum or value <= maximum),
                  f"Invalid {field} for {command}")
    ranked = sorted(rows, key=lambda r: (-r["impact"], -r["reach"], r["complexity"],
                                         -r["count"], r["command"]))
    return {"measured": ranked[:3], "open_slots": max(0, 3 - len(rows))}


def score(review):
    check(isinstance(review, dict) and set(review) <= {"dimensions", "heuristics"},
          "Expected dimensions and heuristics")
    results = {}
    unknown = []
    for group, keys in (("dimensions", DIMENSIONS), ("heuristics", HEURISTICS)):
        entries = review.get(group, {})
        check(isinstance(entries, dict) and set(entries) <= set(keys), f"Invalid keys in {group}")
        results[group] = {}
        for key in keys:
            entry = entries.get(key)
            rating = None
            if key in entries:
                observation(entry)
                rating = entry.get("rating")
            if rating is None:
                unknown.append(f"{group}.{key}")
            elif rating == "N/A" and group == "heuristics":
                pass
            else:
                check(type(rating) is int and 0 <= rating <= 4, f"Invalid rating for {key}")
                if group == "dimensions":
                    rating *= 25
            results[group][key] = rating
    results["unknown"] = unknown
    results["overall"] = None
    if not unknown and any(type(v) is int for v in results["heuristics"].values()):
        results["overall"] = round(sum(results["dimensions"].values()) / len(DIMENSIONS))
    results["basis"] = review
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("score", "suggest"))
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read(1_048_577)
        check(len(raw) <= 1_048_576, "Input exceeds 1 MiB")
        data = json.loads(raw)
        print(json.dumps((score if args.operation == "score" else suggest)(data),
                         indent=2, allow_nan=False))
    except (ValueError, RecursionError, OSError) as exc:
        parser.error(f"Cannot produce a result: {exc}")
