# CL722 Supplement 07 readback plan

The user-bound Supplement 07 digest and adjoining v5 PASS receipt agree. The two wrapper digests, current discipline, CL824 r2, standing engineering classes, prior delivery, and historical eight-event count were reread at step 0. No source observed at this step contradicts the scope or the actor assignments. The new readback tests whether the old progress snapshot is stale.

| Readback | Bound check | Evidence condition | Single-field refusal example |
| --- | --- | --- | --- |
| 243 batches and 241 shards | `build_readback.sh` `6c5945e5cee03e0c2519ab2fd25151be1cf351f78e21e2935cf27ae6138ab1c5` | Bound populations have 19 new nuPlan products plus the existing batch 0001, and 100 WOMD shards. A present certificate binds the scope, count and actual sizes. A pending product has an explicit status. | A changed `scope_sha256` in one `complete.json` fails. |
| 142 receipts and Wayformer | `receiver_readback_142.sh` `859d0695e317fc8de7b222e1c5f23e2122b2f5bbcf82373d0d9057a12be5464e` | All 20 labels have an explicit state. A complete receipt agrees with the same batch's binding and on-disk sizes. A partial receipt binds a legal offset and length. The formal state read is scoped to the third seed. | A one-byte change to a partial receipt's declared length fails. |
| PC activity and exit | `pc_readback.ps1` `66e296b2e57c4e5b249423fee6b53206fc8c0fc4be71a14b14570525bf38ba81` | A present relay has matching owned command/PID evidence. For exit the latest launch, exact event and stderr are separately dated. An unavailable process inventory is reported. | A changed event-log digest after observation breaks the capture check. |
| Collection integrity | `capture_readback.py` `2666c4c9ed40f5e054fb68f3e28c9423ec09b839ef4f7fde122e835d58ef4be7` | Exact pinned request and wrapper, expected remote rc 0, same request digest before and after, and raw output matching the wrapper's metadata. | A changed stderr SHA-256 makes the capture fail before disposition. |

The commands read statuses, certificates, sizes, task-linked process metadata and relay timing records. They do not recompute large payload digests. Host clocks are retained raw and PC wrapper times are the observation times used in the report. The ETA uses already logged measured throughput and exact outstanding bytes, with the observed slower batch as a separate case.
