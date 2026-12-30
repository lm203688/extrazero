# Release Status - Compile Errors: The Extra Zero

## Current state

- Book 11 of Compile Errors: Volume II
- Version: 1.0
- Bundle: com.lixing.compileerrorstheextrazero
- SKU: extrazero-ios-001
- App Apple ID: not yet assigned
- GitHub repo: not yet created (planned lm203688/extrazero)
- Pages: local bundle ready at index.html, privacy.html, support.html; not yet pushed
- Public App Store page (after release): pending

## Completed

- Rules engine and deterministic data: 90 campaign pages + 366 daily ledgers, all with exactly one balancing subset by exhaustive subset enumeration.
- Independent verifier without generator import passes all 456 pages; line sizes {3:11,4:11,5:16,6:32,7:12,8:8}, pars {1:17,2:45,3:22,4:6}.
- Custom Godot UI: title, first-run coach, manual, ledger index, game, Clerk's Notes, note detail, settings and daily ledger; synthesized runtime tones.
- Rules test: 105,745 checks, 0 fails.
- UI smoke test: 1,770 checks, 0 fails, including pointer-only solution of all 90 pages, all controls >=44 logical px and inside the viewport.
- 14 captures at each of 360x640, 360x780 and 480x640 (42 total) with pointer sanity pass; 8 iPhone and 6 iPad App Store frames; 1024x1024 icon; 12 web gallery images; docs contact sheet.
- Static Pages index, privacy and support pages written with ASCII guard; local check pending final run.
- godot_quality_gate.py: zero FAIL after frame generation; Q9 manually confirmed with live gameplay first frame on both device classes.

## Next gates

1. Push to GitHub, enable Pages, verify CI and all three page URLs return HTTP 200.
2. Render review demonstration recording and attach it as COMPLETE.
3. Create ASC app record, metadata, price, supply (all territories except China mainland), age rating, App Privacy and screenshots.
4. Archive with Xcode 27 / iOS 27 SDK on macOS runner, upload build 1, bind to version 1.0, write reviewDetail notes under 4,000 characters covering the seven Guideline 2.1 answers, submit and read back state.
5. Monitor App Store Connect review status read-only; on READY_FOR_SALE share https://apps.apple.com/app/id<assigned>, create the Windows local backup under the standard iOS game backup directory on the Desktop (TheExtraZero subfolder; zip plus extracted project excluding .git, .godot, build caches and all secrets, update backup manifest and checksums), and calibrate the postmortem with real ASC data only.

## Constraints

- English only across UI, comments, metadata and pages.
- Zero cost, offline, no ads, no in-app purchases, no accounts.
- Xcode 27 / iOS 27 SDK for new builds; Godot 4.8; iOS 16.0 deployment target.
- Never edit an in-review binary or metadata while WAITING_FOR_REVIEW.