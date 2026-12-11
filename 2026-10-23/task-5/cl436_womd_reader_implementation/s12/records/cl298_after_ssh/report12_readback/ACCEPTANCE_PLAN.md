# CL298 report 12 readback acceptance

Tier 1. Bound readback of six synthetic-run summaries under the accepted DONE instance.

The checker is `check_readback.py` in this directory, SHA-256 `19352d6a09e963110701d68791b93c72ce82392ef755b8640c5da61b9189e53c`. The manifest and request are pinned with it before rehearsal or transfer.

| Property | Expected source and check | Pass | Single-field failure |
|---|---|---|---|
| Request scope and receipt | Contract literal sources and exclusive destinations, C06 wrapper options, C01 original run. Check exact ordered manifest, stable non-symlink file descriptors, resolved paths, byte counts, SHA and complete frame. | All six with independent matching local digests. | One missing row, one changed digest or one truncated frame. |
| Source uniqueness | One source inode per contract row. | Six distinct source identities. | One duplicate inode. |
| RUN identity, return codes and phases | C03 and pinned m_run, expect11 and lib11. Compare four rc values, phase fields, producer notes and the process and available stage marks in #3015. | Every step returns zero and the marks and notes agree. | Change one rc to 1. |
| Formal result | C03 and #3015. Verify S1 producer assertions, return codes, package manifest recomputation outcome, 20 checks and reported run bytes. | Formal check matches RUN, #3015 and size doc. | Change formal byte count. |
| Two size aggregates | C04, #2711 and dev33 formal check. Verify schema, per-cell counts, both byte subtotals and file byte sums. Distinguish the broader #2711 directory counts from the run-product file sum. | Both totals reconcile and each S1 cell holds one file. | Change one cell's S1 count. |
| Budget JSON | C03 and pinned lib11 budget. Recreate from RUN peaks and the two stored ancillary inputs. | Recreated object matches stored object. | Change one stored peak. |
| Budget output | C03 and #3015. Match disclosed JSON and the single formal-scale input check. | Text JSON equals budget file and total matches r20. | Change budget value in the note. |

Prior receipts #3015 and #2711 establish the DONE instance and prior dev32 evidence. No conflicting evidence surfaced during the pre-read scope check. Transfer uses one foreground call, wrapper limit 100 s and local limit 200 s. The request has no remote writes. Local output is exclusive-create.
