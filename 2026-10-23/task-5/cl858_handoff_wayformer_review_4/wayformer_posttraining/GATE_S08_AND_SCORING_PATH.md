# CL812 S08 production preparation and Wayformer seed routing
Tier 1 - An incorrect preparation finding could bind the wrong scoring inputs. Recover by tracing the stored identities before access.
Action: none

Decision under CL635 research-core. Accept the four S08 preparation properties for the observed 241 deployment. The same receipt identities carry forward into the full paired rehearsal. [C01][C02]

| Property | Evidence and adverse case | Decision |
|---|---|---|
| Registration | Production plan bytes match the local frozen plan. Changing one byte in a private copy caused the CL131 registration refusal. | Accept. [C02] |
| A1 support | The formal ledger and cache produced the CL149 identity digest for 795 matched windows across 40 vehicle-days. A one-byte change to the matched list failed before output creation. | Accept for seed 20261006. [C01][C02] |
| Group lineage | Build receipt and product manifest bind the H5 and provenance sidecar. The remote mapping and independent readback cover 2,915 distinct windows and groups. Removing a required provenance row failed. | Accept the map at its recorded digest. [C01][C02] |
| Log numbering | With highest heading 46 the synthetic access reserved and closed entry 47. Raising the highest heading to 47 produced 48 with the old prefix preserved. | Accept numbering for the tested log format. [C02] |

Plan and first-run order are resolved. The executor recorded both plan and remote request digests, obtained the plan gate PASS at 10:06:13 Taipei on December 1, then requested the 241 run at 10:06:18. SSH 4922 began at 10:06:24. The retained excerpt comes from CL812 executor chat 01a22d07-3f9e-7832-8859-97dd300497ea, tool ordinals 2706–2711. [C02][C03][C04]

For production log serialization, S08 establishes the numbering result on private copies. At actual access the agreed procedure snapshots the then-current shared log, verifies its old prefix and performs the digest check and append under the same local exclusion. A changed shared digest requires stopping with the remote suffix preserved. Production execution of that transaction remains part of the access WALK. [C01][N01]

## Per-seed path

The accompanying worksheet carries all three observed final checkpoint identities. Seed 20261006 has the complete formal ledger and production A1/map references. Supply the complete certificate and settled comparison, perform the real-pair rehearsal with synthetic labels, then complete the WALK, EVIDENCE, final review and release. At real access the matched F3 pass precedes the registered score entry. Preserve formal output before certificate scoring. [C05][C06][C07]

For 20261007 and 20261008, bind the corresponding final checkpoint, same-seed formal and certificate ledger indices, comparison/disposition and applicable rank and B10 evidence. Follow the respective formal-ledger A1, matched F3 and scoring path. Existing production code embeds 20261006 in the ledger/checkpoint pair, the unlock check and the receipt binding. The reusable work is the scorer and access order. The outstanding implementation is a candidate binding those three locations consistently to the selected approved seed, followed by its own release. The existing 06 request cannot represent 07 or 08. [C07][C08][C09][N01]

The registered seed-2-specific work includes the 403-record map-order comparison and CL137 writeback. Each seed has its own last-checkpoint fixed-permutation and batch checks. The ledger allocation uses GPU 0 MIG. The three day-weighted native S0 Top-1 ADE means in mm determine Delta_WF as 0.01 times their arithmetic mean, recorded before inspecting policy gains. K=31 applies to Wayformer action support. [C09][C10]

## Complete paired rehearsal preparation

FULL_PAIR_ASSEMBLY.json binds the known production inputs, identifies the remaining receipt fields and sets out the synthetic execution order. The previous full rehearsal branch exercised full A1/F3, while the pair branch supplied the small certificate. Assemble the complete pair by using the full formal input and matched support, binding the real complete certificate and disposition, and supplying the real rank/B10 references before F3. The score request takes the F3 receipt from that rehearsal. Use the existing normal score entry and inspect the ordered completion/output records including the certificate result, since a preserved formal score can coexist with a certificate failure. [C05][C06][C07][N01]

The 142-to-241 certificate transfer retains per-file SHA comparison and the registered space rule of 80 GB free on D. Log metadata rather than payload bytes above 1 MB. Live certificate identity, receipt values, current shared log and final access authorization enter at their respective gates. [C10][C11][N01]

Reading scope: S08 report, acceptance plan, dependency identities, S08 source and positive/negative raw records, independent readback and executor order. Downstream boundaries follow the frozen Wayformer plan, scoring entry and preparation documents. Live seed-07/08 ledger completion and future real-access receipts are outside this local preparation decision. [N01]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md | dab447e1a71ab1e12f693bfdd1830fa3a7739486b4a3f5f9375910f91cd05e33
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_CLOSE_RAW.txt | 74fffee5822bf7aba58e18dd5e2d3ea5f7c350e31c9afdea8e6183c60de3e6a7
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PLAN_BEFORE.txt | 9b5b1e2a037f57d7c292fcabd2096171daa0da60f0246b9cd0c03f1eaa1b8c32
C04 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/S08_ORDER_EXCERPT.json | aeb719830560d322566a02bf28b34eabae8dc74e6d492969cc3adf2835689605
C05 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/FULL_PAIR_ASSEMBLY.json | 2c6c287594d2151ca709402731a085d3dd8d90add1cd6baf4873dd60250972fc
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/GATE_CL812_DELIVERY_S06.md | 87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/access_io.py | b45668f89b03f05247ace38ce629f76d5f9a8e81f8a9a95f6195eba82d814df0
C09 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C10 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_09_CL812_RELAY_NO_PAYLOAD_LOGS.md | 058815c4801ae753fb149229f156267c71b336107ecd199426e4bb006e62269d
N01 | nocode | Scope of this preparation decision, future dependencies and worksheet interpretation.
```
