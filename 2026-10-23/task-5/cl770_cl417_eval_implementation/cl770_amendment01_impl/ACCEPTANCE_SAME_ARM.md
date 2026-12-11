# P7/P8 synthetic acceptance

The governing dispatch is DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md at SHA-256 31b4abe69ab54d1eb5d395c2b1776f182d53ee3fe08f3d0f8126452dca5aaee2. This plan covers its P7 and P8 with only generated local fixtures.

| Property | Producer and consumer | Required passing case | Single-field or stage challenge |
| --- | --- | --- | --- |
| P7 native arm identity | same_arm.build_new_arm_slice parameterizes only the original converter's private SYSTEMS value using an explicit M_X/M_Y, seed, native run and checkpoint token. All numerical bytecode is the original CL173 build_slice. A new native-arm header records this identity and the input/output digests. | Both native-arm fixtures convert and reconcile all five windows. Original SYSTEMS remains the three historical seeds. | Wrong arm identity fails the persisted score/store identity check. |
| P7 B3 | verify_historical_reference consumes an independently generated legacy-format synthetic slice and original scoring output with metrics.same_arm_extract and compare_reference. | J/H/Hdel have all equal counts and max absolute differences at or below 1e-9 mm. | One J reference value shifts by 1e-6 mm or one key disappears. Both fail the strict consumer. |
| P7 B4 | Original scoring score_ledger, CL169 collect and CL173 build_slice execute on the same generated actions and targets. Slice row mapping reconstructs J/H/Hdel with original structural-zero rules and candidate/slot order. | N=0,3,14,15,16 windows cover no occupancy, partial occupancy, full structural zero and one/two outside candidates. | A structural-zero Hdel is 1e-12 instead of exactly zero. This fails the original structural-zero guard. |
| P8 durable order | Scoring outputs persist before CL169 store, and the store persists before conversion. BufferedTruth serves the store from the already scored source reads. | Truth factory runs once and five source windows are read once each. Persisted score/store file digests match across offline conversion retry. | Missing feature directory blocks conversion, then a new output root resumes only the offline work using original score/store. |
| P8 consumed access | AccessLedger keys the claim on native arm identity and purpose in a separate persistent registry. An ambiguous claim is never reissued. | Scoring and F3 claims use distinct purpose keys. | Reclaiming with another authorization digest, reusing the same claim in another output root, or using F3 claim for scoring fails. |
| P8 store failure | score_and_store writes score.persisted.json before calling CL169.collect. | Original collection finishes and reconciliation can follow. | An injected collector failure preserves the score files and spent claim and blocks a second scoring claim. |

The scoring provider in these fixtures is an explicitly generated deterministic metric object. The original score_ledger bytecode is executed with an isolated loader override only for the synthetic split. The original CL100 loader and real native execution path remain future production prerequisites. CL169 collection and CL173 numerical conversion use their admitted original code. The original three-seed converter CLI source stays byte-identical.

First-run bindings are recorded before running tests/test_same_arm.py. Every fixture and output remains under records/same_arm_01. The fixed source digests at this plan's creation are

- amendment01/same_arm.py at 0d7b24c7803ebca8d92a22c6dcbbc93e3e600521435950416c81efc49074ee5b.
- tests/test_same_arm.py at dce12ab416d7b4c6af3553991b2e8ac73bda56de0e2d06673cdecf07e909f1e5.
- Original CL169 store at cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959.
- Original CL173 converter at 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233.
