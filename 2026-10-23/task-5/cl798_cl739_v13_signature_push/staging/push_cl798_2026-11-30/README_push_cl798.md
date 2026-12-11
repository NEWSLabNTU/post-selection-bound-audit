# Push CL798 (2026-11-30): freeze of policy-stage addendum 07 and of the v1.3 planted-signal pipeline (package final2); owner's signature of 10:50

This push fixes, before the unlock for the real planted-signal run is issued and before any real gain or label table is read for it, the following:

1. `policy_addendum07/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md`: addendum 07, frozen (section-3 readings of the identity groups, their order after the addendum-05 outputs, and the "not computed" disposition). The owner signed these bytes at 10:50, covering every change since draft v0.14 (signed 2026-11-29 01:06). Its body is identical to draft v0.17 (sha256 f33459d60ecb5c21a42e2f69de074a3eec212999a19de69fbc575905bce87fed); only the title, written-on line, status line and last claims line differ.
2. `planted_signal/DESIGN_SUPP07_20261128_r12.md`: the design page for addendum 07, revision r12, covering changes since r9.
3. `planted_signal/FREEZE_RECORD_v1_3_r3.md`: the freeze record of the v1.3 pipeline. The real-run unlock key `freeze_record_v1_3_sha256` binds this file.
4. `planted_signal/ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md`: the reviewer's annex, signed together with the freeze record (superseded test instructions, driver classification by the rc inside DONE.json, the watchdog-failure limitation and the attended read-only run-monitor rule).
5. `planted_signal/V1_3_FINAL2_FILE_SHA.txt`: per-file SHA-256 of the 49 files of deployment package `V1_3_PACKAGE_CL739_final2.tar` (sha256 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a). The package copy of addendum 07, `inputs/addendum07_bound.md`, is item 1.
6. `rulings/SIGNATURE_2026-11-30_1050_CL739_V13_FREEZE.md`: the owner's signature record, with his words verbatim and the digests of items 1 to 4 and the package.

No code, data, predictions, labels or truth are included.
