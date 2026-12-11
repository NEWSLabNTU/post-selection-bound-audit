# Wayformer seed 20261006 scoring reconciliation
Tier 3 - A development opening spends the scoring purpose.
Action: none

Unsigned working copy for coordination. The real F3 transaction provides the formal bindings. The paired rehearsal provides the certificate, packing and disposition references. [C01][C02][C03][C04][C05][C06] The local adapter and unchanged CLI are reconciled below. Apply WALK and EVIDENCE at release. [C07][C08]

| Field | Host 241 locator | Exact digest in bound request [C01] |
|---|---|---|
| Formal | /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal | formal.sha256 |
| Certificate | /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/ledger | certificate.sha256 |
| Production A1 | /home/thsxw/cl812_s06_production_01/A1.primary/A1.json | a1.sha256 |
| Groups | /home/thsxw/cl812_s06_production_01/groups.json | groups.sha256 |
| Sources | /home/thsxw/cl812_s06_rehearsal_01/candidate_01/S03_INPUTS.json | f3_inputs.sha256 |
| Packing comparison | /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/compare/RECEIPT.json | packing.sha256 |
| RANK | /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/production_RANK.json | receipts.RANK.sha256 |
| B10 | /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/production_B10.json | receipts.B10.sha256 |
| F3 | /home/thsxw/cl812_s06_production_01/real_f3_06_01/primary/F3.json | receipts.F3.sha256 |
| disposition | /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/access_check.json | receipts.disposition.sha256 |

Local source comparison: a single hunk in Labels.read checks membership of the raw scoring prefix before Boolean conversion. Binary zero keeps the ordinary unscorable route. Other values use the existing per-role invalid-window record and owner disposition. Both ledgers share the projection. The earlier paired fixture supports the unchanged scoring and output paths. The local cases support the added predicate. [C09][C10][C11][C12]

Host binding confirmed on 241. The probe traced scoring_entries.Labels to registered_scores.Labels and verified module identity, resolved paths and file bytes. Under /home/thsxw/cl812_s06_rehearsal_01/score_mask_01 the CLI is scoring_entries.py [C13] and its adapter is registered_scores.py [C12]. The search order begins with that directory, candidate_01, the CL149 gate root and the formal CL131 code root. Wrapper 5943 returned successfully. [C14][C15]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/scoring_preparation/SCORING_REQUEST_DRAFT.json | e55e0f7d2d2b00919f291c5fe827f3cf41318d631d2ff66ed72c2e395e53c224
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_f3_06_01/primary/F3.json | b1fd19d7cb3b78fa71ba906531b2ac806f2802d315b7d39243b8065c7a591a4b
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_f3_06_01/backup/F3.json | b1fd19d7cb3b78fa71ba906531b2ac806f2802d315b7d39243b8065c7a591a4b
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_f3_06_01/RECONCILED.json | a68e18226d87ce66c4123700943acf2d5bd9a5fd7f3ba0fa1eb832c767ffac9a
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | 98a822e9c3edfe8688a8f7532b2a001aa29227d0ff6e05088ecd209f64373332
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_f3_06_01/request.json | c17c4e39ce72f3961a46b780f3f5e343bfc983889a771d719d2e07e8318ec155
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/WALK_CL812_S06_DEV_r3.md | 7c3d1ec6ed9b1d28ffbed32d683ab3b4399fa1655eae17d239389650ff373a69
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/EVIDENCE_CL812_S06_DEV_r3.md | 51bba4da131282048228bf97eac01b4cfae96847f4d3086372add43f882d7f16
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/REPORT_CL812_SCORE_MASK_r2.md | b9733bff56dc219c80e8c16898249128002111eced00dbdb7608871bea29383b
C10 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/SCORE_MASK.diff | c662c90772cf120549d576b8e1faa8906fa773731a68f89d6d7dbc3f6e70a4cf
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/LOCAL_MASK_CHECK.txt | 85ecfbc2eac94f532db49042ff22e5c0dbf4d724606f24a7dfc506a7c8396075
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/registered_scores.py | bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec
C13 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5943_10.4.42.241/stdout.txt | b8bba54b3b112af09a8396a3afee6fc26e4e0fe45be7b2142c8006e6d774bd5e
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5943_10.4.42.241/meta.json | ea3a679b64b5af11a67447a3f4378fe7e71532f0a0f57401b2bc0743634a9748
```
