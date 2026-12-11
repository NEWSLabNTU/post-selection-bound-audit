# Dispatch: final review of the WOMD single-read reader before code freeze (to a fresh Codex session)

Written 2026-11-21 11:39 (UTC+08:00) by the reviewer. Open a **fresh** Codex session. Do not use the workflow skill, sub-agents or multi-agent orchestration.

## What this is

Each of three WOMD seeds has its evaluation labels read exactly once, by one program; every registered number comes out of that one read, and a failure cannot be repaired and rerun. The program has been implemented and has passed a full dry run on synthetic labels (899 checks). It is not frozen. This is the one review before the freeze. After it, a wrong number or a leaked label cannot be undone.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server. Run nothing that touches a server or real data; you may unpack the package locally and read it, and you may run its unit tests only if they use synthetic inputs bundled in the package. Open no WOMD evaluation label, annotation content, training table value, development label, held-out or sealed data. Write only the output file named below. Check each SHA-256 first and stop if one differs.

## Files

- Specification (the constraint): `cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md` — `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`
- Freeze candidate: `cl436_womd_reader_implementation\exec\stage\dev15.tar` — `e2dc3987215af34f6739d974cd69e391b2021038f205a4652939312779af2d81`; per-file digests in `cl436_womd_reader_implementation\CODE_SHA256SUMS.txt`
- Reports: `cl436_womd_reader_implementation\REPORT_CL436.md` — `ddbfbd8291001539c52dcd2f68ca56a6b88e74780fe52d83cbe59d936406525a`; `REPORT_CL436_SUPPLEMENT_01.md` — `2dc28d6aefc83ca8bcabd3e277629df5b39ee0bbac1633c613747b45857410bf`; `exec\FROZEN_TOUCH_LEDGER.json`; `exec\STANDIN_EVIDENCE_15.json` — `34d3b5b3da9f431089394a7769b3b39a6511135244fc92e2234c4892d9f04e19`
- The frozen texts and frozen cores in the specification's Source register (verify the digests you rely on). Where code and a frozen text differ, the frozen text is right.

## What to look for

Report every finding of these kinds, with `file:line` in the code and in the specification or frozen text, and the exact fix:

- **A. A different number.** Any of the 271 quantity rows whose production code computes something other than what the specification's row and its calculation contract define: population, aggregation unit, order of operations, random stream and draw range, band level, quantile type, equality side, missing-input rule, tie rule, rounding.
- **B. A label could persist or leak.** Any path by which a truth coordinate, per-frame error, small-cell quantile, per-window diagnostic outside the closed list, or annotation content reaches disk, a log, an exception message, a temporary file or a crash dump; any written file not in the specification's "Files written" list.
- **C. The one read is not one read.** Any way a seed's source could be scanned twice, a failed run resumed, the cross-seed step given a label provider, or the real provider constructed without a verified release.
- **D. A check that does not check.** In `standin/`: a reference that imports or copies production code for the quantity it certifies; a comparison that passes regardless of the data; a row reported as compared value by value whose reference does not compute that row; tolerance looser than the specification.

Do in particular (state for each: confirmed, or wrong with evidence):

1. **The real provider, line by line** (`RealProvider.scan`, `RealProvider.annotations`, `select_provider`, `verify_release`). It has never run. Check every field it reads against the specification's order of operations and eligibility rules; that eligibility filtering precedes scoring; that nothing it reads is retained beyond what the specification allows; that refusal precedes construction.
2. **Twenty rows of your own choosing plus rows 016–017, 084–085, 163–177 and 191–196**: trace each from the specification row to the production function and to its independent reference. Name the rows you chose and why.
3. **The eight permitted changes to frozen cores** in `FROZEN_TOUCH_LEDGER.json`: each against the specification line that permits it; confirm by byte comparison that no frozen file in the package differs from its bound original.
4. **The noise consumer** (`womdr/noise.py`) against CL308's pinned producer code in `cl308_womd_noise_controls_presealing\wave1\code\` (`cl308_common.py`, `cl308_consumer.py`): every schema field, row-order convention (q → (o, r)), and digest binding. Is any check missing whose absence would let a mis-keyed shard be scored?
5. **Failure handling**: every stop category, what each writes, and whether any stop path writes a label-derived value.
6. **Receipts and release**: that shared gate receipts are required to cover the seed being read where the receipt carries per-seed fields; that the release binds the lead's ruling record and the timestamp commit by recomputed digest.

## Deliver

Write `D:\Codex\2026-10-23\task-5\cl452_final_reviews\REVIEW_FINAL_DIFF_CL436.md`, in English: verdict in three lines (freeze / freeze after listed fixes / do not freeze); findings numbered, each MUST (kind A–D) or SHOULD, with the fix; the six checks, one paragraph each; what you did not check. Reply with the SHA-256 and the MUST list only. No style commentary, no refactoring advice, no safeguards beyond the specification, no new tests beyond what a finding requires.
