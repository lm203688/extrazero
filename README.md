# Compile Errors: The Extra Zero

Book 11 of Compile Errors: Volume II. A calm ledger-balancing puzzle for iPhone and iPad, built with Godot 4.8.

## What it is

Each ledger page lists positive whole-pound amounts and a printed total. Tap a line to append one zero to its amount, making it ten times larger; tap again to remove it. The page balances when the live column of current line values equals the printed total exactly.

- 90 campaign pages across six chapters of 15, from 3 lines to 8 lines.
- 366 seeded daily ledgers, one per calendar date of the leap-year cycle including 29 February.
- 8 Clerk's Notes, all reachable through campaign progress.
- Par is the number of extra zeros in the unique answer subset; budget is par plus eight.
- Every row tap appends or removes one zero and costs one change. UNDO lifts the last change; RESTART clears the page.
- Balance at par for CLEAN ENTRY, within four extra changes for STEADY ENTRY, otherwise LATE ENTRY.
- HINT highlights the first line differing from the unique answer without placing a zero.
- Offline, English only, no ads, no accounts, no in-app purchases.

## Project layout

- `scripts/engine.gd` - pure rules, gap, answer and rating helpers.
- `scripts/main.gd` - custom-drawn Godot UI, save file, audio synthesis and navigation.
- `scripts/capture_shots.gd` - deterministic pointer-driven screenshot capture.
- `data/levels.json` - 90 campaign pages, 366 daily pages, 8 notes, 6 chapters.
- `tools/gen_levels.py` - deterministic generator with exhaustive subset uniqueness gate.
- `tools/verify_levels.py` - independent brute-force checker that does not import the generator.
- `tools/make_icon.py` - 1024x1024 opaque icon renderer.
- `tools/make_store_shots.py` - 8 iPhone and 6 iPad App Store frames.
- `tools/make_web_shots.py` - 12 JPEG gallery images for GitHub Pages.
- `tools/make_contact_sheet.py` - contact sheet of the 14 standard captures.
- `tools/check_pages.py` - pages, assets, ASCII guard, uniqueness and export-preset validation.

## Reproduce

```powershell
$PY='C:\Users\xing\AppData\Local\Doubao\User Data\sandbox_runtime\bases\443d029cf52a32ab98529bf54f395ce1\python\python.exe'
& $PY tools/gen_levels.py
& $PY tools/verify_levels.py
& $PY tools/make_icon.py
& $PY tools/make_store_shots.py
& $PY tools/make_web_shots.py
& $PY tools/make_contact_sheet.py
& $PY tools/check_pages.py
```

Godot checks:

```powershell
godot --headless --path . --script tests/test_rules.gd
godot --headless --path . --quit-after 20000 --script tests/smoke_ui.gd
```

Screenshot capture uses `XZ_SHOT_DIR` and `XZ_SHOT_TAG`, at 360x640, 360x780 and 480x640.

## Shipping identity

- App Store name: Compile Errors: The Extra Zero
- Bundle ID: com.lixing.compileerrorstheextrazero
- SKU: extrazero-ios-001
- Price: USD 2.99
- Pages: https://lm203688.github.io/extrazero/
- Privacy: https://lm203688.github.io/extrazero/privacy.html
- Support: https://lm203688.github.io/extrazero/support.html
- Save file: user://the_extra_zero_save.json
- Supply: all territories except China mainland

App Apple ID and submission state are recorded in RELEASE_STATUS.md once assigned.