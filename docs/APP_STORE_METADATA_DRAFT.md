# App Store Metadata Draft - Compile Errors: The Extra Zero

## Identity

- Book 11 of Compile Errors: Volume II
- App name (30 chars): Compile Errors: The Extra Zero
- Subtitle: Ledger-Balancing Logic Puzzle
- App Apple ID: not yet assigned
- Bundle ID: com.lixing.compileerrorstheextrazero
- SKU: extrazero-ios-001
- Version: 1.0
- Primary category: Games / Puzzle
- Secondary category: Games / Board
- Age rating: 9+
- Price: USD 2.99
- Supply: all territories except China mainland
- Copyright: 2026 Xing Li

## Promotional text (170 chars)

Append one zero to a pound amount and make it ten times larger. Balance 90 ruled ledger pages and a daily page. Offline, no ads, no in-app purchases.

## Description

Append a zero. Read the gap. Balance the column.

The Extra Zero is a calm, premium ledger puzzle about a cream ruled page, dark green ink and one small mark that changes everything. Each page lists positive whole-pound amounts under a printed total. Tap a line to append one zero to its amount, turning 42 into 420; tap it again to take the zero away. The live column adds every line at its current value, and the page is balanced when that column equals the printed total exactly.

An extra zero makes a line ten times its base value, so it adds nine times that amount to the column. Compare the live column with the printed total: the gap tells you what the extra zeros still have to supply. Find the unique subset of lines that closes the gap to the last pound.

- 90 ledger pages across six chapters, from three-line first entries to eight-line final audits.
- 366 daily ledgers, one seeded page for every calendar date of the leap-year cycle, including 29 February. No streaks and no timer.
- Eight Clerk's Notes filed by chapter openers and two early extra pages.
- Balance at par for CLEAN ENTRY, within four extra changes for STEADY ENTRY, or inside the budget for LATE ENTRY.
- Unlimited UNDO, RESTART and a HINT that points to the first line differing from the answer without placing it for you.
- One local save file. No account, no analytics, no network, no ads and no in-app purchases.

Every page is independently checked by brute force for exactly one balancing subset. Deep green desk, warm cream paper, red ink zeros and synthesized ledger tones: a quiet puzzle for a coffee break or a long evening.

## Keywords (100 chars)

puzzle,logic,ledger,numbers,zero,amounts,offline,daily,calendar,brain,calm,premium,arithmetic

## URLs

- Support URL: https://lm203688.github.io/extrazero/support.html
- Privacy Policy URL: https://lm203688.github.io/extrazero/privacy.html
- Marketing URL: https://lm203688.github.io/extrazero/

## What's New in 1.0

Initial release.

## App Privacy

Data Not Collected. No tracking, no third-party SDKs, no account. Local save only.

## Review notes (Guideline 2.1 hardening)

PURPOSE AND PLAY: The Extra Zero is a solo, fully offline ledger puzzle for general audiences. Each page lists positive whole-pound amounts and a printed total. Tap a line to append one zero to its amount, making it ten times larger; tap again to remove it. The live column sums every line at its current value. A page is balanced when the live column equals the printed total.

FIRST THREE ACTIONS: On first launch an automatic coach card explains the rule. Tap OPEN THE FIRST LEDGER to open page 1 (amounts 12, 7, 6 and printed total 133). Tap the COAL line once: 12 becomes 120 and 120 + 7 + 6 = 133, so the page balances and the CLEAN ENTRY overlay appears. Tap NEXT to open page 2. On later launches the title screen appears; tap BEGIN THE LEDGER to open the first unsolved page.

COMPLETION CONDITION: A page completes when the live column equals the printed total to the pound. The overlay shows CLEAN ENTRY (at par), STEADY ENTRY (within four extra changes) or LATE ENTRY (inside the budget), then offers NEXT, AGAIN and INDEX. Every tap is one change. Par equals the number of extra zeros in the unique answer subset; budget is par plus eight. If changes exhaust the budget the page reads AUDIT LIMIT REACHED and UNDO or RESTART remains available. LEDGER INDEX lists six chapters and 90 pages; CLERK'S NOTES lists eight notes; HOW TO PLAY explains all five rules; SETTINGS toggles sound and offers two-tap erase; DAILY LEDGER opens today's seeded page. All content is included and no purchases are required.

NO ACCOUNT: There is no login, sign-up, email, purchase, subscription or age gate. Every page, daily ledger, note and tone is included on the device.

OFFLINE AND PRIVATE: The app makes no network requests, shows no ads, uses no analytics or third-party SDK and collects no data. Progress is one local JSON file and erasing it in SETTINGS needs a second confirming tap.

SUPPLY: The app is available in all App Store territories except China mainland.

RESET: SETTINGS has an ERASE PROGRESS button. The first tap arms confirmation, the second tap clears the local save and returns to the title screen. Deleting and reinstalling the app also resets progress.

ACCESSIBILITY: All controls are at least 44 logical pixels high, text contrast meets 4.5:1, and state is shown by text and shape as well as colour (EXTRA 0 badge, red zero, row outline, SHORT BY or OVER BY text).

Review recording: pending; attach a COMPLETE demonstration recording to this version in App Store Connect and reference it here before submission. It should show the coach card, page 1 solved in one tap on COAL, page 8 with UNDO, HINT, RESTART and AUDIT LIMIT recovery, a CLEAN ENTRY overlay, LEDGER INDEX, CLERK'S NOTES, HOW TO PLAY, DAILY LEDGER and SETTINGS.

## Screenshots

- iPhone 6.9": store/iphone-01.png through store/iphone-08.png (1320x2868). Frame 1 is page 8 midway with live column and HUD.
- iPad 13": store/ipad-01.png through store/ipad-06.png (2064x2752). Frame 1 is page 16 midway with live column and HUD.

## Build

- Godot 4.8, Xcode 27 / iOS 27 SDK archive, iOS 16.0 minimum, portrait only.
- Build 1: pending archive and upload.
- Review submission: pending.
- Guideline 2.1 review recording: pending.
- Guideline 2.1 review notes: this draft is the source for the ASC reviewDetail notes and must remain under 4,000 characters.