# S8 local premise and preservation check

Run the local interpreter once on `step0.py`, SHA-256 `6d84337abd1848acbb16e59e84ac0d99eb789b54d722fc8a8323546b8b87ab6c`, from this new S8 bundle. Persist stdout, stderr and Python's own return code. The script creates `records/STEP0.json` exclusively. A return of zero and the recorded true aggregate are both required.

| Property | Governing evidence and expected result | Discriminating failure |
|---|---|---|
| Dispatch and claims | User digest, adjacent claim receipt, all C01–C15 and explicit N01. Check exact source line text for C06 and C10. | A changed byte, missing claim, wrong line or receipt digest rejects. |
| S7 historical disposition | Parse the entire bound AUDIT_S7. Every match predicate is true. The sole null is contract_rows. Read the four dual-consumer dispositions from AUDIT_S7_DETAILS to distinguish that absent summary field from the three expected negative controls. Keep both failed historical launch returns. | A false binding or a newly accepted mutated contract rejects. |
| Preservation | Snapshot every directory and regular file, including byte counts and SHA-256, in the two named prior roots. Compare the exact old F4a file set and bytes with the S7 retry closeout, and all old execution pins with the snapshot. Explicitly reject reparse entries. The entire S7 tree lacks a historic all-file digest. Its snapshot provides the before-state for closeout. | A missing, altered or additional F4a file, changed pinned S7 file, or unsupported reparse entry rejects. |
| Exact candidates and fresh destination | Read only the 41 bound revision 11/12 candidate paths and compare every SHA. Check the new local F4aS8 and six remaining original local case paths for absence. | A changed candidate digest, duplicate member or occupied destination rejects. |

This phase performs local reads and evidence recording. The archived precheck, running process observations and approval window are historical here. Their current remote status belongs to the later fresh readback.
