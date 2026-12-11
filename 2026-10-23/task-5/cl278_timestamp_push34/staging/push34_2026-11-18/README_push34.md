# Push 34 (2026-11-18, UTC+08:00): noise-controls registration, drafts v0.2 and v0.3 (not frozen)

All times are local (UTC+08:00) on 2026-11-18.

- Draft v0.1 (2026-11-17; hash in `HASHES_OF_FILES_NOT_INCLUDED.txt`, recorded in an earlier push) was reviewed against the scripts it binds (`cl273_codex_review_noise_controls/REVIEW_CODEX_NOISE_CONTROLS_v0_1.md`, 12 items). Draft v0.2, written at about 12:40, applies them; `AMENDMENT_01_NOISE_CONTROLS.md` lists each item and what was checked.
- Two outside models were then asked for predictions and reading rules with a packet that contained neither the authors' predictions nor their thresholds (hashes of the packet and both answers are listed, the files are not included because the packet quotes development-set results). Both answers named the same weakness of the single-object control.
- Draft v0.3, written at about 13:35, adds a control in which every draw shifts all surrounding objects (N1b), records the three sets of predictions side by side, and rewrites the reading rules with the thresholds the two answers gave. The user's rulings of 12:42 and 13:22 are in `RULINGS_2026-11-18_1242_1322_noise_controls.md`.
- At the time of this push neither experiment has been run on the main models, no code for them exists, and v0.3 has not yet had its second review. It is not a frozen registration.
