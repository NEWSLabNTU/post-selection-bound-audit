# P12 WOMD common input provenance [C01][C03][C05]
Tier 1 - Local static evidence for independent holder review [C03][C05][C39][C40].
Action: none
Prepared 2026-12-29 13:20. Reuse the cache index schema evidence. Leave both remaining file-level provenance questions open [C07][C08][C09][C10][C11][C17][C20][C21][C33].

## 1. Receipt and conclusion

The initial scope and both current orders match their adjacent PASS receipts [C01][C02][C03][C04][C05][C06][C33]. I found no contradictory premise in the scoped code [C07][C08][C09][C12][C13][C14]. Each holder retains responsibility for establishing an authorized independent label-free member before any access [C01][C03][C05][C14].

All three input paths and expected whole-file digests in the NDPNet reference and original parent agree with the DenseTNT administrative program [C07][C08][C09][C32][C33]. This supports sharing the investigation by role. It leaves the current bytes and provenance of both deployments unverified [C12][C14][C48][C49].

## 2. Evidence for each role

**Cache index.** The AutoBot adapter writer pin matches the reviewed CL279 source, whose WOMD cache digest equals the common cache pin [C17][C22][C33][C50]. The CL279 specification names the CL250 writer at line 24 [C18][C52]. The data roots differ between CL279 and the CL1137 consumer. The source comparison covers expected content, without proving the copy operation [C07][C08][C17][C21][C33].

The CL250 writer in C20 lines 167 and 170 creates the index exclusively, with a separate exclusion file [C41][C42]. Lines 194 to 197 show the actual projection [C43][C44][C45][C46].

```python
r = dict(window_id=sid, scenario_id=sid, superset_index=w['superset_index'], status='cached',
         meta_file=stem+'.json', npz_file=stem+'.npz', meta_sha256=sha256_file(cache/(stem+'.json')),
         npz_sha256=sha256_file(npz), native=1, deletion=n, replacement=14*w['L'], order=n)
index.write(json.dumps(r)+'\n')
```

These twelve fields carry identifiers, status, file references, digests and action counts [C20][C33]. Occupancy and count inputs derive from historical candidates, with future track states cleared from frame 21 onward [C20][C21]. The declared row construction has no field expansion and no label payload [C20][C32][C33]. A holder can reuse this schema for the index alone once the original approved product is tied to this writer and the matching registered whole-file digest [C01][C03][C18][C20][C33]. The claim excludes referenced archives, metadata files and directory contents [C20][C33]. The CL131 utility in C27 lines 282 to 315 uses a different index schema and a separate header [C18][C27].

**Native roster.** The separate CL250 stage writes an eight-field population with the literal split “context=objects[:14],outside=objects[14:]” [C21][C33][C47]. It lacks the required roster, pose, anchor, window key and action fields of the consuming K31 interface [C10][C13][C33]. Its name cannot establish the contents of the native input. The original producer or custodian must identify the CL1137 roster producer and complete output schema, including the provenance of the pose and actor lists, and bind it to the registered member or supply an equivalent independent whole-member declaration [C01][C03][C07][C10][C12][C14].

**Feature input.** Both older analysis programs have the same feature path and pin [C15][C16][C33]. The earlier speed reader at lines 584 to 600 extracts the key, speed and fold and accepts additional fields [C15]. The model reader at lines 18 to 36 of C11 uses a nested history and additional context, with optional retention of the history object [C11][C13]. Neither operation establishes the complete output schema or the provenance of all nested fields. Request the original K31 feature generator, including the complete serialization of history, context and any other fields, with the output binding or an equivalent independent declaration [C03][C11][C12][C14]. The AB writer instead emits folds, history and seed-specific CSV files under C17 lines 293 to 302 [C17][C19][C22][C23]. The prior comparison explicitly reads the two speed sources separately [C15].

**Wayformer.** Its code consumes a history index under the cl787-history-v1 schema with explicit bindings, window rows and separately addressed arrays [C24][C25][C26][C51]. An equal slot budget or a common scenario axis would not prove byte equality with these three JSONL inputs [C10][C13][C24][C33].

## 3. Handoff boundary

Use the existing first-read binding if it already identifies the original writer and complete label-free member [C03][C12][C14]. In NDPNet the preflight explicitly requires “m['isolated_no_label'] is True and m['sha256']==h” [C48]. In DenseTNT the administrative return explicitly says “provenance_verified=False,opened_members=0” [C49]. No code comparison sets either holder's status [C12][C14][C32]. The shortest remaining request concerns the matching registered cache output link and the two missing producer declarations above [C01][C03][C14][C33]. The scan made no determination of program execution, actual stored bytes or unsupported sources outside this remit [C31][C32][C37].

## 4. Acceptance, premises and tools

The frozen plan, checker, first output, error stream and exit are C31 through C35 [C31][C32][C33][C34][C35]. The initial run finished with exit zero and empty stderr [C34][C35]. It parsed fourteen ordinary code buffers as text, compared declared pins in memory, verified the closed row and checked the explicit and expanded fixture cases [C32][C33]. No original acceptance suite was rerun [C31][C32][C37].

Premises for section 1 are the scope, orders, declarations and local comparison [C01][C02][C03][C04][C05][C06][C07][C08][C09][C33]. Section 2 relies on writer versions, readers and handoffs [C10][C11][C13][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C25][C26][C27]. Section 3 relies on the original owner contracts and narrow check [C03][C08][C12][C14][C33]. Background includes the original AB wiring, wrapper, prior analysis and the scoped ordinary files named in the command transcript [C28][C29][C30][C37].

Local tools are the source checker and own-session command scanner [C32][C36]. The transcript starts at this subtask path setup and covers thirty calls with zero matched destructive command heads [C36][C37][C38]. Patch payloads are recorded separately as the plan and local tools [C31][C32][C36]. Closing steps cover transcript inspection, local line and digest collection, report creation and the v6 document check [C39][C40]. This check ran no site command and opened no research member, server log or identity document [C31][C32][C37].

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_WOMD_29A_EVIDENCE.txt | df9adb94178c96ca24080acb6abd5222da74cea67f4459ddbc0a5b560d37f791
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt | d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\reference_n.py | a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\REQUEST_DENSE_29N_01.sh | 20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6
C09 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\parent30.py | 25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4
C10 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C11 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\preflight_n.py | 7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\reader_n.py | 79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\PORT_N.md | 485124311137838ae4d0f51598b3d75302382efd4279b8210f9aa65296ca7960
C15 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C16 | sha | T5\cl1329_keyan11\four_tables_28g\job_g.py | 05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625
C17 | sha | T5\cl279_womd_analysis_port\port\adapters.py | 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
C18 | sha | T5\cl279_womd_analysis_port\SPEC_CL279_v1_1.md | cc7bb5639572b36140b1dd0602b940d95e26069f270a3d2dbe8988b9457556b7
C19 | sha | T5\cl279_womd_analysis_port\port\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C20 | sha | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4
C21 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C22 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\autobot_p12.py | 491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365
C23 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\HANDOFF_AB_P12_29H.md | 2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b
C24 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C25 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C26 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C27 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C28 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r5\foreground.sh | c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b
C30 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\PLAN.md | 7795866d6bc791dba5164ae4e5b985c30c75ee67ccb56e22b261d99c41917811
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\source_review.py | 13d19b3171a19c8950a7943e9ba685b2ce2af04e8bf106558d63c2415bf62263
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\records\first.txt | f9a080a075365a0c15ecb9ad2fd1cbdab666cfd4e3d36f2b26a26cd7561a5ff9
C34 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\records\first.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C35 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\records\first.rc | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C36 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\scan_static.py | 70bd51ee4fb932742ffbec86bfaed3744e1ba8fc470a26459da0e40f2a710e42
C37 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\records\scan.txt | 4fd990b776006c41f545ef5c00a693b03067ea7b392bdc30f4d9db969f70f97d
C38 | sha | T5\cl_mainline_coord_resume_20261226\takeover\shared_nd_dt_29n\records\scan.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C39 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C40 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C41 | line | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 167 | contains "index_path = cache/'WINDOWS.jsonl'"
C42 | line | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 170 | contains "index_path.open('x'"
C43 | line | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 194 | contains "r = dict(window_id=sid, scenario_id=sid"
C44 | line | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 195 | contains "meta_file=stem+'.json', npz_file=stem+'.npz'"
C45 | line | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 196 | contains "native=1, deletion=n, replacement=14*w['L'], order=n"
C46 | line | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 197 | contains "index.write(json.dumps(r)"
C47 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 180 | contains "context=objects[:14],outside=objects[14:]"
C48 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\preflight_n.py | 43 | contains "m['isolated_no_label'] is True and m['sha256']==h"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\REQUEST_DENSE_29N_01.sh | 144 | contains "provenance_verified=False,opened_members=0"
C50 | line | T5\cl279_womd_analysis_port\port\adapters.py | 201 | contains "check_sha(index, WOMD_CACHE_SHA)"
C51 | line | T5\cl1328_wf_origin\p12_29h\wire29h.py | 186 | contains "cl787-history-v1"
C52 | line | T5\cl279_womd_analysis_port\SPEC_CL279_v1_1.md | 24 | contains "prepare_inputs_cl250.py"
```
