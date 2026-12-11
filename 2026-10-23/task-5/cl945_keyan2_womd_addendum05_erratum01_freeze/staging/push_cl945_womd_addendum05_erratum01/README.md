# Push CL945 (2026-12-05, UTC+08:00): erratum 01 to WOMD registration addendum 05

All times are local (UTC+08:00). This push is made before any WOMD evaluation label is read and before the WOMD reader is released.

Addendum 05 was frozen and pushed on 2026-12-04 (commit 6a6fee3b161025b028008cfd17b1e3690ae2cca1, folder `push_cl909_womd_addendum05`). Its bytes are not changed. A recheck found five inaccurate factual statements in it: one in section 0 (how the lead's rulings were confirmed), one in section 6 (an advisory reason written as a ruling), and three in disclosure item 1 of section 7 (a point value written as zero, a band end rounded inward, and an unverified statement about label access). The registered definitions, bands, readings, checks and gates of sections 2 to 5 are not affected.

- `cl945_keyan2_womd_addendum05_erratum01_freeze/WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md`: the erratum, frozen on the lead's conditional ruling of 2026-12-05 01:28. From the line after the kept heading it is byte-identical to draft r4 from line 2 on. For each of the five places it gives the original sentence, the source and the correction.
- `cl945_keyan2_womd_addendum05_erratum01_freeze/RULINGS_2026-12-05_0128_womd_addendum05_erratum01.md`: the lead's words, the condition and how it was met.
- `cl933_keyan2_heldout_v1_1_candidates_r8/ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md`: the draft that was checked.
- `cl923_autobot_independent_check/CHECK_CL923_ERRATUM_01.md`: the first cross-family check of the erratum, which found the fifth place.

The cross-family whole-document check that covered draft r4 sentence by sentence and found no wrong item in it is in the preceding push (`push_cl943_heldout_v1_1/cl936_autobot_document_review/`).
