#!/usr/bin/env python3
"""Independent verifier for Compile Errors: The Extra Zero.

Does not import the generator. Re-derives every possible zero subset by brute
force and requires exactly one subset to reach each printed target.
"""
import datetime as dt
import itertools
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "levels.json")


def check_page(page, label, errors):
    entries = page.get("entries", [])
    n = len(entries)
    if n < 3 or n > 8:
        errors.append(label + ": entry count outside 3..8")
    bases = [int(e.get("base", 0)) for e in entries]
    labels = [str(e.get("label", "")) for e in entries]
    if any(b <= 0 or b % 10 == 0 for b in bases):
        errors.append(label + ": base amount must be positive and not end in zero")
    if len(set(labels)) != len(labels) or any(not x.strip() for x in labels):
        errors.append(label + ": labels must be nonempty and unique")
    target = int(page.get("target", -1))
    if target <= sum(bases):
        errors.append(label + ": target must exceed the unzeroed column")
    wins = []
    for bits in itertools.product((1, 0), repeat=n):
        total = sum(b * (10 if bit else 1) for b, bit in zip(bases, bits))
        if total == target:
            wins.append([i for i, bit in enumerate(bits) if bit])
    if len(wins) != 1:
        errors.append(label + ": expected exactly one subset, found %d" % len(wins))
        return None
    sol = sorted(int(x) for x in page.get("solution", []))
    if sol != wins[0]:
        errors.append(label + ": stored solution differs from brute-force winner")
    if int(page.get("par", -1)) != len(wins[0]) or len(wins[0]) < 1:
        errors.append(label + ": par must equal number of zeroed entries")
    if int(page.get("budget", -1)) != int(page.get("par", -2)) + 8:
        errors.append(label + ": budget must be par + 8")
    return wins[0]


def main():
    errors = []
    if not os.path.isfile(DATA):
        print("VERIFY FAIL: missing data")
        sys.exit(1)
    raw = open(DATA, "rb").read()
    if any(b > 127 for b in raw):
        errors.append("levels.json is not pure ASCII")
    data = json.loads(raw.decode("ascii"))
    chapters = data.get("chapters", [])
    notes = data.get("notes", [])
    levels = data.get("levels", [])
    daily = data.get("daily", [])
    if len(chapters) != 6:
        errors.append("expected 6 chapters")
    if len(notes) != 8 or len({n.get("id") for n in notes}) != 8:
        errors.append("expected 8 unique notes")
    if len(levels) != 90:
        errors.append("expected 90 campaign pages")
    for ch in range(6):
        if sum(1 for lv in levels if int(lv.get("chapter", -1)) == ch) != 15:
            errors.append("chapter %d does not have 15 pages" % ch)
    seen_notes = set()
    for i, lv in enumerate(levels):
        if int(lv.get("id", -1)) != i:
            errors.append("level id mismatch at %d" % i)
        if lv.get("note"):
            seen_notes.add(str(lv["note"]))
        check_page(lv, "campaign %d" % i, errors)
        if not str(lv.get("name", "")).strip():
            errors.append("campaign %d has no name" % i)
    if seen_notes != {str(n["id"]) for n in notes}:
        errors.append("not all notes are reachable: %s" % sorted(seen_notes))
    if len(daily) != 366:
        errors.append("expected 366 daily pages")
    keys = [d.get("key") for d in daily]
    if len(set(keys)) != 366:
        errors.append("daily keys are not unique")
    expected = []
    cur = dt.date(2028, 1, 1)
    while cur.year == 2028:
        expected.append(cur.strftime("%m-%d"))
        cur += dt.timedelta(days=1)
    if keys != expected:
        errors.append("daily keys do not cover the leap-year calendar in order")
    for i, dd in enumerate(daily):
        check_page(dd, "daily %s" % dd.get("key"), errors)
    if errors:
        print("VERIFY FAIL %d" % len(errors))
        for e in errors[:40]:
            print(" -", e)
        sys.exit(1)
    sizes = {}
    pars = {}
    for lv in levels:
        sizes[len(lv["entries"])] = sizes.get(len(lv["entries"]), 0) + 1
        pars[int(lv["par"])] = pars.get(int(lv["par"]), 0) + 1
    print("VERIFY PASS 90 levels + 366 daily; independent brute force matched all 456; sizes=%s pars=%s" %
          (dict(sorted(sizes.items())), dict(sorted(pars.items()))))


if __name__ == "__main__":
    main()