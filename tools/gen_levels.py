#!/usr/bin/env python3
"""Deterministic generator for Compile Errors: The Extra Zero.

Each ledger page has entries with a positive whole-pound amount. Appending a
zero multiplies an amount by ten. The printed target is reachable by exactly
one subset of zeroed entries. The generator checks every subset exhaustively
before accepting a page.
"""
import datetime as dt
import json
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "levels.json")

CHAPTERS = [
    {"id": 0, "name": "The Counting House", "roman": "I", "tag": "FIRST ENTRIES"},
    {"id": 1, "name": "The Clerk's Desk", "roman": "II", "tag": "ROUTINE POSTING"},
    {"id": 2, "name": "The Cheque Book", "roman": "III", "tag": "DRAFTS AND STUBS"},
    {"id": 3, "name": "The Exchange Floor", "roman": "IV", "tag": "RATES AND TRANSFERS"},
    {"id": 4, "name": "The Night Audit", "roman": "V", "tag": "AFTER CLOSING"},
    {"id": 5, "name": "The Extra Zero", "roman": "VI", "tag": "THE FINAL LEDGER"},
]

TITLES = [
    ["First Entry", "Coal and Ink", "The Penny Column", "Postage Row", "Tea and Sugar", "The Second Pass",
     "Rent Arrears", "The Spare Zero", "Window Ledger", "Post Room", "Brass Tacks", "The Short Column",
     "Evening Totals", "Closing Bell", "The Counting House"],
    ["Copying Ink", "The Petty Cash", "Loose Leaves", "The Ribbon Box", "File Fourteen", "Duplicate Slip",
     "The Red Margin", "Carriage Forward", "Clerk's Error", "The Day Book", "Rubber Stamp", "Paper Clips",
     "Late Posting", "The Ruled Line", "The Clerk's Desk"],
    ["First Cheque", "Counterfoil", "The Clearing Runs", "Two Signatures", "The Stub Book", "Draft Number Nine",
     "Bearer Order", "The Teller's Copy", "Crossed Draft", "The Ledger Folio", "Branch Slip", "The Post-Dated",
     "Cancelled Leaf", "The Cheque Book", "Last Stub"],
    ["Morning Fixing", "Cable Rate", "The Broker's Slip", "Sterling Book", "Small Change", "The Telephone Desk",
     "Telegraph Form", "The Guide Price", "Banker's Draft", "Settlement Day", "The Keeper's Hat", "Open Position",
     "After the Bell", "The Closing Rate", "Exchange Floor"],
    ["Nine O'Clock Ledger", "The Late Van", "Under the Lamp", "The Watchman's Round", "Night Petty Cash", "The Quiet Desk",
     "Midnight Batch", "The Green Eye", "Unclaimed Column", "Second Check", "The Caretaker", "The Last Train",
     "Audit Trail", "Before Dawn", "The Night Audit"],
    ["One Zero Too Many", "The Seventh Column", "The Long Balance", "All Eyes on the Total", "The Brass Lamp", "A Perfect Cast",
     "The Head Clerk", "The Final Check", "Every Penny Counts", "The Extra Zero", "The Green Ledger", "The Wax Seal",
     "The Whole Account", "Last Light", "The Last Extra Zero"],
]

NOTE_TITLES = ["The Margin Line", "The Ruled Column", "The Cheque Stub", "The Telephone Rate",
               "The Night Audit", "The Extra Zero", "The Spare Zero", "The Wax Seal"]
NOTE_KICKERS = ["NOTE I", "NOTE II", "NOTE III", "NOTE IV", "NOTE V", "NOTE VI", "NOTE VII", "NOTE VIII"]
NOTE_BODIES = [
    "The counting house kept its rules in the left margin, where every clerk could see them before the first figure went in.\n\nRule one: never change the ink that is already down. Rule two: no amount is wrong by itself. The mistake is only that one zero was left out, or put in too early.\n\nThe margin was narrow because honest rules should be short. A clerk who understood the margin could read a whole page of figures and know where the trouble sat before touching a pencil.",
    "A ruled column is a promise: every figure in it belongs to the same sum. But a figure can change its size without changing its digits.\n\nSet down 42 and it means 42. Add one zero behind it and it means 420. The ink is nearly the same; the whole account has shifted. The clerks learned to look at the gap between the plain column and the printed total, because that gap tells them what the extra zeros must supply.\n\nWhen the last figure lands and the total agrees, the page is balanced. Not beautiful, only true.",
    "Each cheque had two lives: the leaf given away and the stub kept behind. The stub was never the important-looking one, but it was the one that had to agree by nightfall.\n\nA missing zero on a stub could turn a modest payment into a year's rent. The head clerk used to say that the stub was the conscience of the cheque. Anyone could tear out a leaf; only a careful clerk could make both halves tell the same story.\n\nCheck the stub first. The leaf will follow.",
    "The telephone desk kept a printed card of rates beside the instrument, and the rates were always being redrawn. A figure copied in a hurry might lose a zero as it passed from mouth to ear to paper.\n\nThe exchange floor taught the counting house a hard lesson: a number is not finished until its place is known. In a ledger, every extra zero is a claim about size. Add one only when the total can prove you right.",
    "After the doors were locked, the night audit began with silence. One clerk, one lamp, six columns, and the whole day's mistakes waiting to be found.\n\nThe first check was always the total. If the page was short, the clerk looked for amounts that had never been enlarged. If the page was over, some over-eager zero had to come out again. Nothing was guessed. The printed total was the only judge, and it never hurried.\n\nBy dawn every line had either stood its ground or given way.",
    "The extra zero is a small thing: one loop of ink, easy to miss. Yet it moves a number by nine times its own value. A single mark can turn a quiet column into a crisis.\n\nThe old clerks did not fear the zero. They treated it as a question: what have I made ten times larger, and does the total still agree? Ask that question at every line and the page will soon be still.",
    "The spare zero lived on a slip behind the cover of the ledger, saved for the day a total refused to close. It was never used twice on the same figure, and never spent without checking the gap.\n\nOn the seventh page a young clerk nearly added two zeros in the same column. The head clerk stopped the pencil and pointed to the margin. One extra zero changes the value ninefold; two would change it a hundredfold. The total does not forgive a hurried hand.",
    "When the account was closed, the head clerk heated a small brass seal and pressed it into dark green wax. No one sealed a page until the last column agreed.\n\nThe seal carried no crest and no name, only a single circle with a dot at its centre: a ledger, rolled small. The clerks said it was the one zero that everyone was allowed to keep.\n\nThe book went into the safe. The next morning another page would open, clean and ruled, waiting for its first honest total."
]
NOTE_IDS = ["margin", "ledger", "cheque", "rate", "audit", "zero", "return", "seal"]
NOTE_UNLOCK_PAGES = [0, 15, 30, 45, 60, 75, 7, 14]
NOTE_LABELS = ["COAL", "INK", "POSTAGE", "RENT", "CARRIAGE", "TEA", "SUGAR", "CANDLES", "SOAP", "PAPER",
               "TWINE", "STAMPS", "WHARF", "PORTER", "CLERK", "LAMP OIL", "GLASS", "SIGN PAINT", "RATES", "WAGES",
               "DRAYS", "FREIGHT", "PACKING", "COURIER", "STORAGE", "INSURANCE", "COMMISSION", "STATIONERY",
               "TELEGRAM", "CLEANING", "BRASS", "WAX", "LEDGER", "STRIBS", "FITTINGS", "DEPOSIT"]


def find_unique(bases, target):
    winners = []
    n = len(bases)
    for mask in range(1 << n):
        total = 0
        for i in range(n):
            total += bases[i] * (10 if (mask >> i) & 1 else 1)
        if total == target:
            winners.append(mask)
            if len(winners) > 1:
                return None
    if len(winners) != 1:
        return None
    mask = winners[0]
    return [i for i in range(n) if (mask >> i) & 1]


def make_page(rng, n_lo, n_hi, k_lo, k_hi, base_lo, base_hi, fixed=None):
    if fixed is not None:
        labels, bases, zeros = fixed
        return labels, bases, find_unique(bases, sum(bases) + 9 * sum(bases[i] for i in zeros))
    for attempt in range(200000):
        n = rng.randint(n_lo, n_hi)
        k = rng.randint(k_lo, min(k_hi, n - 1))
        labels = rng.sample(NOTE_LABELS, n)
        bases = []
        while len(bases) < n:
            v = rng.randint(base_lo, base_hi)
            if v % 10 == 0 or v in bases:
                continue
            bases.append(v)
        zeros = rng.sample(range(n), k)
        target = sum(bases) + 9 * sum(bases[i] for i in zeros)
        win = find_unique(bases, target)
        if win is not None and win == sorted(zeros):
            return labels, bases, zeros
    raise RuntimeError("could not generate unique page")


def make_note_for(idx):
    if idx in NOTE_UNLOCK_PAGES:
        return NOTE_IDS[NOTE_UNLOCK_PAGES.index(idx)]
    return ""


def build():
    rng = random.Random(20270111)
    levels = []
    bands = [
        (3, 4, 1, 2, 12, 99),
        (4, 5, 1, 2, 12, 299),
        (5, 6, 2, 2, 15, 499),
        (6, 6, 2, 3, 21, 699),
        (6, 7, 2, 3, 18, 899),
        (7, 8, 3, 4, 12, 989),
    ]
    for ch in range(6):
        n_lo, n_hi, k_lo, k_hi, b_lo, b_hi = bands[ch]
        for slot in range(15):
            idx = ch * 15 + slot
            fixed = None
            if idx == 0:
                fixed = (["COAL", "INK", "POSTAGE"], [12, 7, 6], [0])
            labels, bases, zeros = make_page(rng, n_lo, n_hi, k_lo, k_hi, b_lo, b_hi, fixed)
            target = sum(bases) + 9 * sum(bases[i] for i in zeros)
            entries = [{"label": labels[i], "base": bases[i]} for i in range(len(bases))]
            lv = {
                "id": idx, "chapter": ch, "slot": slot, "name": TITLES[ch][slot],
                "entries": entries, "target": target, "solution": sorted(zeros),
                "par": len(zeros), "budget": len(zeros) + 8,
                "note": make_note_for(idx),
            }
            levels.append(lv)

    rng_d = random.Random(20270201)
    daily = []
    d = dt.date(2028, 1, 1)
    while d.year == 2028:
        labels, bases, zeros = make_page(rng_d, 4, 7, 1, 3, 13, 799)
        target = sum(bases) + 9 * sum(bases[i] for i in zeros)
        entries = [{"label": labels[i], "base": bases[i]} for i in range(len(bases))]
        daily.append({
            "key": d.strftime("%m-%d"), "entries": entries, "target": target,
            "solution": sorted(zeros), "par": len(zeros), "budget": len(zeros) + 8,
        })
        d += dt.timedelta(days=1)

    data = {
        "meta": {"title": "Compile Errors: The Extra Zero", "book": 11,
                 "seed_campaign": 20270111, "seed_daily": 20270201},
        "chapters": CHAPTERS,
        "notes": [{"id": NOTE_IDS[i], "kicker": NOTE_KICKERS[i], "title": NOTE_TITLES[i],
                   "body": NOTE_BODIES[i], "unlock_page": NOTE_UNLOCK_PAGES[i]} for i in range(8)],
        "levels": levels,
        "daily": daily,
    }
    return data


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    data = build()
    raw = json.dumps(data, ensure_ascii=True, indent=2)
    with open(OUT, "w", encoding="ascii", newline="\n") as f:
        f.write(raw + "\n")
    sizes = {}
    pars = {}
    for lv in data["levels"]:
        sizes[len(lv["entries"])] = sizes.get(len(lv["entries"]), 0) + 1
        pars[lv["par"]] = pars.get(lv["par"], 0) + 1
    print("GEN PASS levels=%d daily=%d bytes=%d sizes=%s pars=%s" %
          (len(data["levels"]), len(data["daily"]), len(raw) + 1, dict(sorted(sizes.items())), dict(sorted(pars.items()))))


if __name__ == "__main__":
    main()