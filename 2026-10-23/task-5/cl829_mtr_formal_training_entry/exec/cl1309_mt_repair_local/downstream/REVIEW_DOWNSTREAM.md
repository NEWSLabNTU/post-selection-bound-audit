# MT-CL1308-a02 | Downstream local review supplement
Tier 3 - Hold on any unbound stage, duplicate access or identity conflict.
Action: none

CL635 release, research-core and research-analysis, v6 [C04][C05][C06]. Respect the original science and separation in request lines 10–22 [C01][C02][C03]. Keep the a01 HOLD. The a02 CPU proposal and this separate supplement have no execution authority [C07][C08][C09][N01].

## Original 241 weights

The unchanged BINDINGS table ties 06 a0016, 07 a0008 and 08 a0004 to the three checkpoint digests [C10]. Record ssh241_05_final_read lines 22–23 gives the 06 original targets [C11]. Record ssh241_08_s0708_files lines 14–19 gives both other paths, sidecar locations and matching historical checkpoint digests [C10][C12]. ORIGINAL241.tsv binds the three original checkpoint and sidecar paths separately [C13][C14]. The 139 replica entries are never selected by this resolver [C10][C13][C14][C18]. These records establish neither current availability nor sidecar contents or tensor equivalence [C11][C12][N01].

## Local implementation

LOCAL.tsv indexes the supplementary source [C19]. Controller.run_one checks linked origin closure and executes a single stage for a single seed, subject to a separate site grant [C15]. No GPU reservation during queueing. Require release, HP07 and scheduled WF-O priority and a current lease before the connected stage, and observed exits and private file hashes before closure [C15]. The separate pair checks prior prediction closure for the identical seed and source [C15][C18].

The pipe transports projected history, map and metadata, with independent key order and roster digest comparison [C16][C20][C21]. The model waits for the parent byte after broker exit zero, then EOF before sealing [C15][C16][C17]. The private sink retains original first maximum, full weighted trajectory and observed NMS identities [C17][C21][C25]. A distinct pair reader verifies the prediction stream on exhaustion and retains residuals, eligibility and fit within its namespace [C17][C18][C22][C23][C24]. The training history and mask use direct ego slicing and the original eligibility function [C22][C27]. Both numeric comparison tolerances remain zero [C15][C20][C24].

## Open site contracts

These are static library components, with no CLI, issuance, server call or runtime acceptance [C15][C16][C17][C18][N01]. Before any execution, resolve the authorized origin and trusted per-root descriptor receipts. The aggregate origin digest alone cannot furnish those descriptor records [C08][C18][N01]. Bind exact role-specific namespace commands, private pipe endpoints, authorized map sizes, priority and lease provider, capacity and independent review [C15][C16][C18][C26]. Confirm original checkpoint and tensor contents, anchors, runtime build, actual device, native configuration projection, loader, heading and pairing dependencies in the authorized environment [C10][C18][C25][C26][C27]. No fallback to another host or metadata-only proof of runtime equivalence [N01].

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C05 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C06 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\REVIEW_A02.md | 4c30f1301abb354e86df1ef87a0db0b56b4303d7d4a94f5cd0165370b5e033fc
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\CHAIN.tsv | 97441f9d1cca3451a9dd8745b2f492aec61b8cd693e02eddf718df1429008079
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | c4c261d37482e3c914d240161ec8478b679b06254c20e0d02e222137c47685d5
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_08_s0708_files.txt | 939dcc9c80d1ebd78709f2752f7942422eb4ef7271d7cb755cbbe1cff87f7c32
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\ORIGINAL241.tsv | 97e8dd6e139f1a577563748c574a43c05e8e16981edfefaf6acd8d834151d585
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\original.py | a0eec973f3a23c61a405271edaccff0d049686a9d6c65122989e8a0b30dbd40c
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\controller.py | be5d0c3f9878c9c55d748281787ccade1ee3a8b0951a1a0159f85febf46e4b14
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\transfer.py | a26b39c821eef097643ef9e237609a08d37074b4ec4759031ce9e9d5ecb9e437
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\private_io.py | 64f690dd2d84497a38b03b9fc095f0b8195146c47e9d157421d6b4f076388334
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\roles.py | 1d371a5b5f71e1ff6b1496632eac6396d55a5ff07992ecfce194b7bbf48caf63
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\LOCAL.tsv | dd94ebac541d16f562610dd2392fc2443c0a7ea661a6e7e50ed8db22b3a0fcf5
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\parent241.py | c087dbe90aafb73f15057a271070c5aa2bd05797d6e5b5a23715655ca812f2d5
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C25 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\SITE.md | a555e85bc169b27eceff8bee4eab41aba96dd0eb60f2bcfb0edb68f242fb4134
C27 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
N01 | nocode | Scope, administrative limits and remaining conditions
```
