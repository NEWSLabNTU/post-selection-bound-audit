# CL1252 | Accounting A, offline candidate and restart evidence [C04][C07]

Tier 1 - Confusing event counts with evaluation quota could cause a second access. Keep all simulated state and withhold operational release [N01].
Action: none

The signed decision covers accounting semantics alone. It grants neither operation. One additional evaluation spans three systems in one reader lifecycle. Directory creation and exclusive file creation each require a distinct prior authorization and a separately counted pending event. Never add these counts to the evaluation quota or infer evaluation status from them [C07][C08].

## WALK delta

- Step 1. Keep the CL1230B caller identity and stand-in restriction. The simulated issuer binds an invented evaluation ID to a unique run, plan and leaf. The two tickets cover distinct operations and targets. Preflight does not issue a count. The previous provider, scene code, grouping, retention format, Q10 and real-mode block are unchanged [C01][C02][C03][C06][C09][C10][C11].
- Step 5. The synthetic counter commits a unique pending sequence before replying. Verify the reply, create the directory and obtain its exterior acknowledgment before issuing the file step. An unissued step contributes zero. An interrupted committed event remains pending even if its response never reached the caller. A fresh process has no continuation capability. Replay of an existing evaluation fails [C01][C02][C03][C04].
- Step 5 receipt. The digest is of the serialized bytes supplied in memory. Record supplied length, returned write length, complete write, successful file synchronization and successful close separately. The successful exterior record is acknowledged by digest. A false completion flag supplies no evidence of success. No automatic readback, no directory durability assertion and no retry after uncertainty [C01][C02][C03][C04].
- Exit. Keep the earlier of acceptance plus 30 days and 2027-06-30. Use the fixed date pending acceptance. At expiry isolate and notify. Disposal requires the owner's spoken naming of the host and exact path then. No automatic deletion. Every later opening, including digest verification, requires a separate prior decision, count and log [C01][C07][C08].

## EVIDENCE delta

Replace the provisional count language in the authority and protected-creation rows. Keep prior unaffected checks. The command python -B -X utf8 fixture.py completed with exit 0 in this folder. Each row below represents an independent invented evaluation. Repeated trace lines are snapshots after fresh interpreter restarts. The database and its scratch sidecar remain in place. The fixture refuses to initialize over existing state [C02][C03][C04][C06][C12].

| Scenario | Evaluations | Q6 issued | Sequence | Exterior state after restart [C04] |
|---|---:|---:|---|---|
| No operation | 1 | 0 | none | No creation acknowledgment |
| Directory only | 1 | 1 | 1 | Directory closure persisted, file unissued [C04] |
| Interrupted file reservation | 1 | 2 | 2, 3 | Directory closed, file pending, no automatic continuation |
| Uncertain close | 1 | 2 | 4, 5 | Write and sync succeeded, close unconfirmed, unknown-stop |
| Success | 1 | 2 | 6, 7 | Both closures acknowledged |

On the successful fixture 5554 bytes were supplied and written. File sync and close both returned successfully. On the close fault the same lengths and sync succeeded while close remained unconfirmed. Both show readback=false. The counter verified the exterior receipt and acknowledgment separately. The monotone sequence across fixtures does not represent seven study accesses [C01][C02][C03][C04].

## Evidence limits and remaining requirements

The local service uses SQLite transactions and toy HMAC proofs. Deliberate process exits after directory acknowledgment and after the file count commit model interruptions. Storage syscalls are mocked. No retained output was created or opened. The test checks process restart, not machine power loss, host permissions, hostile rollback or distributed service durability. No real key, service, access journal, study input, host or Drive action was used [C02][C03][C04][N01].

Still required are independent issuer and counter provisioning, real ticket scope and identity, trusted clock, exclusive prior evaluation closure, durable non-replay accounting, external recovery review, namespace and backup isolation, per-host binding and capacity, final WALK and EVIDENCE review and separately signed release. CL1232 disclosure remains untouched. No scientific or access authority follows from this report [C06][C07][C08][C11][C12][N01].
The first draft lacked a row-level reference for the directory case. Its refusal is preserved. This revision adds the reference without changing tests or outcomes [C04][N01].

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\q6.py | c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\counter.py | 5479500a601673cc995a423126d031b123b2197cafcecf8e0911c7e7c431c063
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\fixture.py | 2d70a72bed233ab952fe33b1ef11423f0e43373b25bfd2ab3d0f1c1896fa97d6
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\TRACE_01.txt | cecd2a8630118e31a04dedb5595cce8c4d853ba80cc6c0a8573d28c79a0bfa99
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\CL1252.diff | dce3273a0450c54b06d845447c245bc39bb77d490b73c9128bdab4182c4ae0c5
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\SHA256_CL1252.txt | a24e4331d958028d02a858e522bb8c29ed11bf0e0e9f5dc6b290f0291b6098ae
C07 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C08 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\provider.py | 6ef4195b91071eb1c3906f5daf0567df3833932c68d7ea72a06c6096eda2942e
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\ho_label.py | 766bb442331611c39fc315f3e087997139e4980243515542ffd94ada26b2f13a
C11 | sha | T5\cl1230_cl253_q6_interfaces\WALK_CL1230B_HO_MULTI_20261215_r2.md | 96aaefdfec25ca706fc768d0a7a260071540c2cee00343f4ebfb59d88c294475
C12 | sha | T5\cl1230_cl253_q6_interfaces\EVIDENCE_CL1230B_HO_MULTI_20261215.md | 184f162637c7e8c47a2938489d337db92ad9b15cb91b3a2509d44502f35030c8
N01 | nocode | Scope, interpretation, limitations and pending authorizations
```
