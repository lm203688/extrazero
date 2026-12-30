# Compile Errors: The Extra Zero - Game Design Document

## 1. Position

Book 11 of Compile Errors: Volume II. A calm, deterministic ledger-balancing puzzle for iPhone and iPad. Premium at USD 2.99, English only, fully offline, no ads, no in-app purchases, no accounts. Supply excludes China mainland. Bundle `com.lixing.compileerrorstheextrazero`, SKU `extrazero-ios-001`, minimum iOS 16.0.

The player is a clerk facing a ruled ledger page under a green banker's lamp. Every line is a positive whole-pound amount. Tapping a line appends one zero to the end of its amount, making it ten times larger; tapping it again removes that zero. The page balances when the sum of the currently enlarged lines plus the plain lines equals the printed total at the top. Every page has exactly one subset of lines that balances it.

## 2. Core rules

- A page lists n positive whole-pound amounts, n in {3, 4, 5, 6, 7, 8}, and a printed total T.
- Each line is either plain (contributes its base amount b) or carries one extra zero (contributes 10b, an increase of 9b).
- Tapping a row toggles its extra zero. At most one extra zero per line.
- The live column is the sum of current line values. The page is balanced when the live column equals T exactly.
- Each row tap costs one change, whether it appends or removes a zero.
- `par` is the number of extra zeros in the unique solution subset. `budget = par + 8`.
- CLEAN ENTRY: balanced with changes <= par.
- STEADY ENTRY: balanced with changes <= par + 4.
- LATE ENTRY: balanced within the budget otherwise.
- If changes reach the budget before the page balances, the page enters AUDIT LIMIT REACHED and accepts UNDO or RESTART.
- UNDO lifts the most recent toggle and lowers the change count by one. RESTART removes every extra zero and resets changes to zero.
- HINT highlights the first line whose current state differs from the unique answer and names it; it never toggles a line and costs no change.
- The solved overlay blocks the board and offers NEXT, AGAIN and INDEX. Replaying a balanced page can improve its stored rating.

## 3. Why the core verb is new

The series already uses Tents, Skyscraper, Mirror, Shikaku (The Paper Mill), word, path, bridges, Sokoban, Nonogram and Slitherlink families. The Extra Zero does not partition a grid, place a number in a cell, or trace a line. Its single verb is magnitude editing: append one decimal zero to a listed amount so that a subset sum reaches a printed total. That is a new manipulation family for the series and a new mental model for players: each line contributes a fixed delta of 9 times its base, and the solver compares those deltas with the gap between the plain sum and the printed total.

## 4. Content structure

Six chapters, 15 pages each, 90 campaign pages total.

| Chapter | Name | Lines | Par | Pages |
| --- | --- | --- | --- | --- |
| I | The Counting House | 3-4 | 1-2 | 1-15 |
| II | The Clerk's Desk | 4-5 | 1-2 | 16-30 |
| III | The Cheque Book | 5-6 | 2 | 31-45 |
| IV | The Exchange Floor | 6 | 2-3 | 46-60 |
| V | The Night Audit | 6-7 | 2-3 | 61-75 |
| VI | The Extra Zero | 7-8 | 3-4 | 76-90 |

Every chapter has a tagline: First Entries, Routine Posting, Drafts and Stubs, Rates and Transfers, After Closing, The Final Ledger.

Eight Clerk's Notes are original short fiction about the ledger and are unlocked by play:

| Note | Title | Unlock |
| --- | --- | --- |
| I | The Margin Line | balance page 1 |
| II | The Ruled Column | balance page 16 |
| III | The Cheque Stub | balance page 31 |
| IV | The Telephone Rate | balance page 46 |
| V | The Night Audit | balance page 61 |
| VI | The Extra Zero | balance page 76 |
| VII | The Spare Zero | balance page 8 |
| VIII | The Wax Seal | balance page 15 |

All eight are reachable inside the campaign. Pages without a note id are empty in the note field.

## 5. Data and generation

Data file `data/levels.json`, pure ASCII, indent 2. Top-level keys: `meta`, `chapters`, `notes`, `levels`, `daily`.

- Campaign seed `20270111`; daily seed `20270201`.
- Each level: `id`, `chapter`, `slot`, `name`, `entries` (`label`, `base`), `target`, `solution` (array of indices), `par`, `budget`, `note`.
- Each daily entry: `key` as MM-DD, `entries`, `target`, `solution`, `par`, `budget`. All 366 leap-year dates including 02-29 are present.
- Generator `tools/gen_levels.py`: for each page, candidate amounts are sampled; every non-empty subset of lines is tested as an "enlarged subset"; a target equal to the resulting column is accepted only if exactly one subset reaches it. This exhaustive 2^n check is the uniqueness gate.
- Daily pages use the same uniqueness gate on their own deterministic seed.
- The first draft of page 1 used [12, 7, 5] with target 132 and was rejected because both [12] (120+7+5=132) and [7, 5] (12+70+50=132) balance it. The final page 1 is [12, 7, 6] with target 133 and the unique subset [COAL=12], which gives the coach example 12+7+6=25 -> 120+7+6=133.
- Independent verifier `tools/verify_levels.py` does not import the generator. It re-enumerates every non-empty subset of lines for every page and checks counts, targets, unique solution, par equal to subset size, budget equal to par plus 8, chapter shape and daily date coverage.

Verified result on the final data: 90 campaign pages plus 366 daily pages, 456 total, all with exactly one balancing subset. Line-count histogram for campaign pages: {3: 11, 4: 11, 5: 16, 6: 32, 7: 12, 8: 8}. Par histogram: {1: 17, 2: 45, 3: 22, 4: 6}.

## 6. Architecture

- `scripts/engine.gd`: pure static rules API. Entry access, base totals, current values, current total, gap, solved check, answer match, hint index (first differing flag), rating for changes and par, rating rank, first unsolved page, chapter unsolved lookup, counts and level lookup by id.
- `scripts/main.gd`: custom-drawn Godot 2D UI. Screens: coach, title, manual, ledger index, game, Clerk's Notes index, note detail, settings. Handles pointer hit testing with per-row rects, undo history, rating persistence, chapter tabs, daily ledger, settings, save and erase confirmation, and runtime synthesized tones.
- `scenes/Main.tscn`: single root scene bound to `scripts/main.gd`.
- `scripts/capture_shots.gd`: deterministic pointer-driven capture of 14 screens at three resolutions. Screenshots of daily ledger temporarily use a fixed representative date with par 2 for a stable mid-game image, then restore the live date logic. No gameplay logic depends on the capture override.
- `tests/test_rules.gd`: exhaustive rules test for all 456 pages, comparing every mask against the pure engine plus rating, hint, save-state and rating-ranking checks. Result: `RULES PASS 105745 checks, 0 fails`.
- `tests/smoke_ui.gd`: full interface test by synthetic pointer events: title, first-run coach, toggling, hint, undo, restart, audit limit exhaustion and recovery, all 90 pages solved using only pointer events, ledger index, notes, note detail, manual, daily ledger, settings, erase confirmation, and a control-size and on-screen bounds audit for every button. Result: `SMOKE PASS 1770 checks, 0 fails`.

## 7. Interface and visual language

The visual language is new for this book so it does not reuse the walnut-and-paper look of The Paper Mill.

- Desk: deep green banker's lamp background (`BG #0d1a16`, `BG2 #14251f`, panels `#1b3028`, highlights `#254136`, lines `#3d5b4b`), brass and gold accents (`GOLD #e6b85c`, `GOLD_HI #ffe1a1`, `BRASS #b98945`).
- Page: warm cream ledger paper (`PAPER #f2e6c8`, highlight `#fbf3dd`, dark `#d6c29a`, rules `#b9a983`), dark ink (`#1c2a23`, soft `#3b5145`), a red bookkeeping margin line, and a wax seal stamp at the lower right.
- An appended zero is printed in red ink (`RED_INK #8e2f25`) and paired with an `EXTRA 0` badge on the row, so state is not carried by colour alone. The active row gets a gold fill (`ROW_ON #f8e2a6`) and a strong outline.
- Header on each page shows LIVE COLUMN and PRINTED TOTAL in large mono figures. The footer shows SHORT BY or OVER BY and CHANGES used out of budget.
- Title screen shows the brass ledger emblem with a large red zero, counters `PAGES %d / 90` and `NOTES %d / 8`, and buttons BEGIN THE LEDGER, DAILY LEDGER, LEDGER INDEX, CLERK'S NOTES, HOW TO PLAY, SETTINGS.
- All drawing is custom Godot canvas code. No third-party images. Fonts are open-source Lato and ShareTechMono copied from the shared project font set.

## 8. Accessibility and touch

- Every interactive `_button` call site in `scripts/main.gd` has a literal Rect2 height of 46-142 logical px on the 360-wide base canvas, all at or above 44 px for touch. The quality gate scans 24 button call sites and reports 0 below 44, range 46.0-50.0 for standard buttons.
- Semantic text contrast is precomputed: INK/PAPER 12.05:1, INK_SOFT/PAPER 6.91:1, RED_INK/PAPER 6.55:1, TEXT/BG 14.9:1, MUTED/BG 9.06:1, DIM/BG 7.48:1, GOLD/BG 9.67:1, GREEN_OK/BG 10.86:1. All exceed 4.5:1.
- State is encoded by text, shape, and position as well as colour: `ADD 0` vs `EXTRA 0`, red zero glyph, badge, outline, wax seal, explicit SHORT BY/OVER BY text.
- Layout reflows at 360x640, 360x780 and 480x640 with no control outside the viewport in the UI smoke test. Bottom navigation uses a centered three-button row with no overlaps after screenshot review.
- Sound is optional and synthesized at runtime; settings can turn it off.
- First-run coach appears automatically on first launch. It shows the rule in one short sentence (`ONE ZERO CHANGES THE COLUMN. TAP A LINE TO ADD A ZERO AT ITS END AND MAKE IT TEN TIMES LARGER.`) and an equation example, with one button OPEN THE FIRST LEDGER that opens page 1. On page 1 the COAL line is the unique answer, so the first meaningful move takes two taps in total: OPEN THE FIRST LEDGER, then tap COAL.

## 9. Save data and privacy

Single local JSON at `user://the_extra_zero_save.json`. Top-level `progress` with `solved`, `ratings`, `daily`, `seen`, `settings.sound`, `current`, and `coach_seen`. Erase requires a second confirming tap within a short window. No network, no analytics, no third-party SDK, no account, no ads, no in-app purchase. App Store privacy label: Data Not Collected.

## 10. Fictional framing

All chapters, ledger pages, amounts, company labels, Clerk's Notes and rules are original puzzle fiction. The counting-house setting is a fictional backdrop. Nothing is accounting, tax, financial or legal advice and no real institution, person, event or document is represented.

## 11. Quality gates (Y8-derived) and verification

`godot_quality_gate.py` was run on the project after all captures and frames were produced. Final results are recorded in the delivery log and repeated here:

| Gate | Result | Evidence |
| --- | --- | --- |
| Q1 first frame | PASS | standard 360x640 luma non-black, wide 480x640 luma non-black, black ratio 0.000 |
| Q2 tap targets | PASS | 24 button call sites, 0 below 44, range 46.0-50.0 on base canvas |
| Q3 contrast screen | PASS | no semantic text/background pair below 4.5:1 |
| Q4 asset uniqueness | PASS | 14/14 store frames, 14/14 captures in each of three sizes, 12/12 web shots hash-unique |
| Q5 guidance | PASS | auto first-run coach plus manual; first meaningful move in 2 taps |
| Q6 rescue tools | PASS | unlimited UNDO and HINT; RESTART also present |
| Q8 hooks | PASS | PAGES x / 90 and NOTES x / 8 counters, Daily Ledger, Clerk's Notes |
| Q9 store frames | PASS after manual review | 8 iPhone and 6 iPad frames; iphone-01 and ipad-01 are live gameplay/HUD captures, not title posters |
| Q10 cleanliness | PASS | zero TODO/placeholder and zero non-ASCII in runtime, pages and docs |

Screenshot and frame production: 14 captures at each of 360x640, 360x780 and 480x640 (42 captures). Every capture run ends `CAPTURE DONE <tag> pointer_ok=true`. The 14 App Store frames are composed at 1320x2868 for iPhone 6.9-inch and 2064x2752 for iPad 13-inch. Web gallery has 12 JPEG images at 360x640. Icon is 1024x1024 RGB opaque.

Visual review caught and fixed three issues before finalization: bottom buttons overlapped in the ledger index and notes index (changed to a centered three-button row); a stale game message leaked into the notes screen (cleared on entering notes); and the daily capture could land on a par-1 date and finish after one tap (capture uses a fixed representative date with par 2 while gameplay keeps live system date).

## 12. Postmortem and Book 12 gates

### Verified strengths

- Deterministic generator and independent brute-force verifier agree on all 456 pages. The only ambiguous first draft was caught and removed by the uniqueness gate before any UI or store asset was produced.
- The rule is explainable in one sentence with one concrete example. The coach card turns that sentence into a two-tap first success on page 1.
- The verb is mechanically distinct from every earlier book: magnitude editing of listed amounts is not grid partitioning, placement, or path tracing.
- All touch targets, semantic contrast pairs, counters, rescue tools and first-run coaching pass the ported Y8 gates without waivers.
- Visual identity deliberately departs from Book 10: deep green desk, cream ledger paper, red ink zero and brass accents instead of walnut workshop.
- Tests are quantitative and repeatable: 105,745 rules assertions and 1,770 UI checks, including a pointer-only playthrough of all 90 pages.

### Gaps and risks found during development

- Screenshot-only defects (overlapping bottom buttons, stale message text, date-dependent daily capture) are not caught by logic tests. The UI smoke test checks bounds of buttons but did not detect visual overlap between adjacent button rects or stale text from another screen until images were inspected. Book 12 gate: add automated pairwise overlap assertions for all button rects on every screen and assert screen-entry clears transient game message; keep manual visual review of all 14 captures at all three sizes.
- The daily capture needed a date override to produce a representative mid-game frame. The override is capture-only, but this coupling is fragile. Book 12 gate: capture scripts must explicitly pin any date or random input they depend on and restore it afterward; a capture script must never depend on the day it runs.
- Uniqueness of subset sum depends on target choice; small boards with three lines can easily have two solutions, as page 1 showed. Book 12 gate: any solver-derived uniqueness claim must be cross-checked by a second independent brute force before data is accepted, and the generator must reject ambiguous candidates rather than tune them by hand.
- Premium puzzle conversion depends heavily on first three store frames and icons. Current frames are strong on clarity but conversion is unverified until App Store data exists. Treat all ASO claims as hypotheses until calibrated.
- No real user data exists yet because version 1.0 has not been released at the time of writing. Nothing in this document fabricates retention, conversion or rating numbers.

### Book 12 iteration checklist and acceptance gates

1. Choose a puzzle family and core verb not used in Books 01-11 and not a reskin of subset-sum zero toggling; document the distinct verb in GDD section 3.
2. Build deterministic data with a stored solution; write an independent verifier that does not import the generator; require 100 percent unique-solution agreement and print histograms for every chapter.
3. Rules test must exceed 30,000 assertions and include the failure path, recovery path and boundary ratings for the new cost model.
4. UI smoke test must solve every campaign page by pointer events, verify every button is at least 44 logical px and inside the viewport, and assert pairwise non-overlap for sibling button rows.
5. Capture at 360x640, 360x780 and 480x640 after pinning every date or random dependency; inspect all 42 captures visually; compose 8 iPhone and 6 iPad frames with real gameplay as the first frame on both device classes.
6. Run `godot_quality_gate.py` with zero FAIL before any archive; record all gate results in GDD and release notes.
7. Review notes must stay under 4,000 characters and answer all seven Guideline 2.1 topics; attach a COMPLETE demonstration recording before submission.
8. After release, calibrate the postmortem with real App Store Connect data only: impressions, product page views, conversion rate, downloads, active devices and retention, sessions per device, crashes, ratings and reviews, refunds. Mark each conclusion as verified fact or remaining hypothesis. Do not edit an in-review binary or metadata while WAITING_FOR_REVIEW.

### Real-data calibration ledger (pending release)

| Source | Metric | Status | How it will be used |
| --- | --- | --- | --- |
| App Store Connect Analytics | Impressions, product page views, conversion rate | Pending; app not released | Judge whether first frames and icon attract taps |
| App Store Connect Analytics | First-time downloads, redownloads | Pending | Baseline demand for premium price point |
| App Store Connect Analytics | Active devices, sessions, crashes | Pending | Verify offline stability and session length |
| App Store Connect | Ratings and reviews | Pending | Identify rule clarity complaints and difficulty spikes |
| App Store Connect | Refunds / sales reports | Pending | Check price sensitivity |
| Local test logs | Rules 105,745 checks, UI 1,770 checks, 456/456 unique pages | Verified local fact | Regression baseline for Book 12 |

## 13. Cross-platform quality audit

The Y8-derived quality gates were applied to this project from the start rather than after submission. Final audit: zero FAIL. Q9 was manually confirmed with iphone-01 (page 8 midway with live column, printed total, enlarged DRAYS line, ADD 0 controls and footer) and ipad-01 (page 16 Copying Ink with six-line HUD). Title, coach, manual, notes and settings frames appear later in the sequences. No waiver is required.