# Push 29 (2026-11-18, UTC+08:00): CL259 specification v1.2 after cross-family review

All times are local (UTC+08:00) on 2026-11-18.

- Push 28 (commit 9eb205ed1adb7ea1c22ca698a072700ad2585660, 11:00:36) recorded specification v1.1 of CL259.
- `cl260_codex_review_cl259/REVIEW_CODEX_CL259_v1_1.md` is the cross-family review of v1.1 against the scripts it binds: 23 items. Two concern ground truth: the donor-menu control matched donors on a quantity computed from the window's own ground truth, and the residuals used for inner tuning and for one comparator's fit were not tied to their exclusion sets in the text. The others concern bindings, tie rules, counts, tests and the wording and completeness of the pre-written readings.
- Specification v1.2 and the revised brief, written at about 11:20, apply all 23 items; `AMENDMENT_02_CL259.md` lists them one by one. Comparators, grids, endpoints and reading thresholds are unchanged. One definition that changes numbers was altered: donors for the donor-menu control are now matched on speed, not on error size.
- At the time of this push CL259 has not been sent to an executor, no code for it exists, and none of its quantities has been computed.
