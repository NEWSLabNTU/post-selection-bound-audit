# Changes to the blind final-fit specification, v0.1 to v0.2

Line numbers refer to the two specification files. The revision follows the verified v0.1 specification (`56e8065cb28fcb949061f2da35f32fb7777d32f0e84372105d05748d1943a289`), independent review (`5153b951def9ef3765f1c5d9cdb80504b600174507481876653d38b3ae2b6f80`) and revision dispatch (`53c7b371c42940d5f2c066940a9c28533a5e353ef4714f9553568b8b4275c6bc`).

| Dispatch item | Change | v0.1 line(s) | v0.2 line(s) |
|---|---|---|---|
| Version | Identify the revised draft as v0.2. | 3 | 3 |
| 1 · MUST 1 | Use the computed float64 ridge SD to determine the keep-mask and safe divisor. | 30 | 30 |
| 2 · MUST 2 | Fix the recording/day fsum reductions, day-index order and exact SE operation. Add the shared arithmetic source and SHA-256. | 34, 174–239 (register) | 34, 246 |
| 3 · MUST 3 | Read back the serialized handoff against the actual selected rows and fit values. Cover both data and interpretation metadata with the digest. Carry the check into the existing stand-in fixture and implementation list. | 56, 128, 156 | 56, 128, 156 |
| 4 · MUST 4 | Account for every actual truth access, including interruptions. Limit readable journal fields and digest publication, and bind field sources and visibility before launch. | 114, 116, 118, 136 | 114, 116, 118, 136 |
| 5 · MUST 5 | Include file size, existence, publication timing, supervisor status/timing and receipt timing in the output boundary and observability fixture. | 62, 130 | 62, 130 |
| 6 · SHOULD 6 and O2 | State the seal requirements without prescribing account topology or an OS-denial demonstration. Refer the single-account host procedure and runtime binding to the lead. | 54, 130, 165 | 54, 130, 164 |
| 7 · SHOULD 7 and O1 | Count each required table-key/window P10 miss once per system. Stop on a required double-empty lookup before assignment, exclude extra probes, and remove O1 from Open. | 29, 60, 164 | 29, 60 (rule), 164–167 (remaining Open items) |
| 8 · Review check 6 | Place numerical verification inside deployment. Give 7b the checked code identity, overall status and digest of the checked bytes. | 56 | 56 |
| 9 · Review check 5, loader | Include the import-path change and every returned loader object. | 68 | 68 |
| 9 · Review check 5, CLI | Identify legacy exit codes 0 and 4 and close the regression-specific meaning of 4. | 69 | 69 |
| 9 · Review check 5, exception | Identify the observable creation of the failure directory and file. | 70 | 70 |
| 9 · Review check 5, RUN_CHECKS | Add truth-digest equality, retained-memory volume, scores per window and hook-specific action/total equality. | 71 | 71 |
| 9 · Review check 5, per-window CSV | Add permutation partner, sampled-subset size, outside-subset flag and the meaning of blank float cells. | 73 | 73 |
| 9 · Review check 5, training/scoring | Include returned model, standardizer, snapshots, indices, predictions, forced actions, score vector, selected U and separate exports/hashes. | 76 | 76 |
| 9 · Review check 4 | Identify the legacy batch-wide non-finite stop and specify the per-window matching-only branch. | 101 | 101 |
| O4 · Interruption | Include the four-case table. Cases (a) and (d) are decided by the texts. Cases (b) and (c) await the lead's ruling. | 136, 167 | 136, 166, 169–174 |

O3 and O5 retain their v0.1 wording. Their rows moved from lines 166 and 168 to lines 165 and 167, respectively.
