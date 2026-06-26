#!/usr/bin/env python3
"""
Spaced-repetition tracker for LEARNING (the 1-3-7-30 rule).

For courses/books, "revision" = RE-EXPLAIN the concept from memory (close your
notes and say/write it out loud). Each concept gets recalled +1, +3, +7, +30
days after you first learned it. This kills the "watch Udemy -> forget in 10
days" problem.

USAGE:
  python3 revision.py                                  # what concepts are due to re-explain today
  python3 revision.py add "Spark Catalyst optimizer" 03-spark   # log a NEW concept (today)
  python3 revision.py done "Spark Catalyst optimizer"  # mark one recall pass complete

Run the plain command at the start of each study session.

This file is REUSABLE: copy it into any future learning repo (ai-mastery, etc.)
together with a concept_log.csv that has the header:
  concept,folder,date_learned,reviews_done
"""
import csv, sys, os
from datetime import date, datetime, timedelta

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "concept_log.csv")
OFFSETS = [1, 3, 7, 30]                       # days after learning for recall 1..4
FIELDS = ["concept", "folder", "date_learned", "reviews_done"]


def load():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("concept")]


def save(rows):
    with open(LOG, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def parse(d):
    return datetime.strptime(d.strip(), "%Y-%m-%d").date()


def due_items(rows, today):
    out = []
    for r in rows:
        rd = int(r["reviews_done"])
        if rd >= len(OFFSETS):
            continue
        next_due = parse(r["date_learned"]) + timedelta(days=OFFSETS[rd])
        if next_due <= today:
            out.append((r, next_due, rd))
    return out


def main():
    rows = load()
    today = date.today()
    args = sys.argv[1:]

    if args and args[0] == "add" and len(args) >= 3:
        rows.append({"concept": args[1], "folder": args[2],
                     "date_learned": str(today), "reviews_done": "0"})
        save(rows)
        print(f"\n  Logged: {args[1]}  -> recall scheduled at +1/+3/+7/+30 days\n")
        return

    if args and args[0] == "done" and len(args) >= 2:
        target = args[1].lower()
        found = False
        for r in rows:
            if r["concept"].lower() == target:
                r["reviews_done"] = str(int(r["reviews_done"]) + 1)
                found = True
                n = int(r["reviews_done"])
                tag = "LOCKED IN (retired)" if n >= 4 else f"recall {n}/4 complete"
                print(f"\n  {tag}: {r['concept']}\n")
        save(rows) if found else print(f"\n  Not found: {args[1]}\n")
        return

    due = due_items(rows, today)
    mastered = sum(1 for r in rows if int(r["reviews_done"]) >= 4)
    print(f"\n  {today}  |  {len(rows)} concepts tracked  ·  {mastered} locked in\n")
    if not due:
        print("  Nothing due. Learn something new and log it:\n"
              "    python3 revision.py add \"<concept>\" <folder>\n")
        return
    print(f"  RE-EXPLAIN TODAY ({len(due)}) -- close your notes, say it out loud / write it from memory:\n")
    for r, nd, rd in sorted(due, key=lambda x: x[1]):
        print(f"    - [{r['folder']}] {r['concept']}   (recall #{rd + 1}/4)")
    print("\n  After each one:  python3 revision.py done \"<concept>\"\n")


if __name__ == "__main__":
    main()
