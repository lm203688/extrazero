# Release Status - Compile Errors: The Extra Zero

## Current state

- Book 11 of Compile Errors: Volume II
- Version: 1.0
- Bundle: com.lixing.compileerrorstheextrazero (ASC bundle resource TL9TUANMZ3, registered 2026-12-30)
- SKU: extrazero-ios-001
- App Apple ID: pending App Store Connect web record (API create returns 403; ASC web login expired)
- GitHub repo: https://github.com/lm203688/extrazero (main commit 1822d81a4a438a9704a0d000e62effbf059845ce)
- Pages: https://lm203688.github.io/extrazero/ , /privacy.html and /support.html all HTTP 200
- CI: extrazero-ci run 52712294200 success; Pages run 52712292344 success (earlier 52701102454 / 52701095949 also success)
- Public App Store page (after release): pending

## Completed

- Rules engine and deterministic data: 90 campaign pages + 366 daily ledgers, all with exactly one balancing subset by exhaustive subset enumeration.
- Independent verifier without generator import passes all 456 pages; line sizes {3:11,4:11,5:16,6:32,7:12,8:8}, pars {1:17,2:45,3:22,4:6}.
- Custom Godot UI: title, first-run coach, manual, ledger index, game, Clerk's Notes, note detail, settings and daily ledger; synthesized runtime tones.
- Rules test: 105,745 checks, 0 fails.
- UI smoke test: 1,770 checks, 0 fails, including pointer-only solution of all 90 pages, all controls >=44 logical px and inside the viewport.
- 14 captures at each of 360x640, 360x780 and 480x640 (42 total) with pointer sanity pass; 8 iPhone and 6 iPad App Store frames; 1024x1024 icon; 12 web gallery images; docs contact sheet.
- Static Pages index, privacy and support pages written with ASCII guard and deployed; all three URLs return HTTP 200.
- godot_quality_gate.py: zero FAIL and zero WARN after frame generation; Q9 confirmed with live gameplay first frame on both device classes.
- Review demo recording rendered and trimmed: review/extrazero-1.0-review-recording.mp4, 720x1280, 20 fps, 91.6 s, H.264 yuv420p, 1,048,693 bytes, md5 17b8b8f39e556a2663dbfe9868964217; no black frames; contact sheet inspected. Workflow run 52706861931 success, artifact 18221653366.
- ASC metadata writer and archive scripts prepared locally (setup.py, get_ids.py, attach_recording.py, submit.py, asc_bind.py); bundle id registered via API (TL9TUANMZ3).
- Xcode 27 / iOS 27 archive preflight on lm203688/followdeck-ios workflow extrazero-ios-archive.yml run 52712339613 success (upload skipped by design): Godot 4.8 export, signing profile, archive, App Store Connect export and IPA verification all passed. Ready to re-dispatch with upload=true as soon as the ASC App record exists.

## Next gates

1. Sign in to App Store Connect in the built-in browser, refresh /apps, and create the App record: name Compile Errors: The Extra Zero, primary locale en-US, bundle com.lixing.compileerrorstheextrazero, SKU extrazero-ios-001, full access.
2. Run get_ids.py, setup.py all (metadata, categories, age rating, review notes, 14 screenshots, USD 2.99), and read back.
3. Complete web-only App Privacy (Data Not Collected, publish) and Availability (all territories then uncheck China mainland, confirm 174 countries or regions).
4. Dispatch extrazero-ios-archive.yml build 1 upload true on lm203688/followdeck-ios; wait for build 1 VALID; bind build to version 1.0 and create Internal beta group.
5. Attach the COMPLETE review recording and update reviewDetail notes; submit via reviewSubmissions and read back WAITING_FOR_REVIEW with submittedDate.
6. Monitor App Store Connect review status read-only; on READY_FOR_SALE share https://apps.apple.com/app/id<assigned>, create the Windows local backup under the standard iOS game backup directory on the Desktop (LanternDepths style subfolder; zip plus extracted project excluding .git, .godot, build caches and all secrets, update backup manifest and checksums), and calibrate the postmortem with real ASC data only.

## Constraints

- English only across UI, comments, metadata and pages.
- Zero cost, offline, no ads, no in-app purchases, no accounts.
- Xcode 27 / iOS 27 SDK for new builds; Godot 4.8; iOS 16.0 deployment target.
- Never edit an in-review binary or metadata while WAITING_FOR_REVIEW.