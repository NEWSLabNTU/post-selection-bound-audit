# MT-CL1308-a01 | Independent training-side source review
Tier 3 - A wrong identity, excess access or repeated use invalidates the affected stage. Preserve failures and hold that stage [C030][C031].
Action: none

Local static review under owner lines 1–5 and request lines 10–22, using the CL635 research-core and research-analysis release and v6 [C030][C031][C032][C002][C003]. The scope is the original training libraries and their two source receipts [C006][C007][C033][C034]. No host connection, actual records, model files, execution, issuance, deployment or modification of original work [N01].

## CPU origin and membership — PASS on source

- The approved three digests match. Both original report receipts and the request receipt record PASS [C030][C031][C032][C006][C007][C033][C034]. The 100 rows in shard order agree on the expected identity digests and counts, with 48379 converted scenarios and 486484 reference rows [C014][C015][C016][C017]. The original membership specification agrees root by root on the training H5 path, artifact, completion, file list and reference count [C035][C015].
- In origin241 lines 54–154 and projection lines 4–18, one stream per root supplies both the byte digest and the private scenario and SDC pair [C040][C019]. The original writer emits the same record, reference and physical keys for membership and each order [C023][C036][C037]. The verifier checks exact member equality for each seed, independently derives the expected ego set and compares it against the physical address traversal [C040][C021][C022]. Of 486991 historical physical entries, 507 are identity exclusions [C036][C040]. Missing keys, duplicate physical identities, digest drift or an extra ego fail reconciliation [C040]. The closed index supplies subsequent stages without reopening the raw identity sources [C040][C041].
- The three model receipts agree with BINDINGS on run, seed, epoch 40, checkpoint, configuration, anchors, prediction entry and model and NMS digests [C020][C042][C048][C049]. The shared membership and all three distinct order digests match the production receipt [C037][C020]. Full local configurations for 06 a0016 and 08 a0004 match the source predicates including all 100 roots per fit [C038][C039][C040]. The 07 a0008 receipt binds configuration digest, run and order [C024][C020]. Full 07 predicates remain a site check before projection [C040]. The absent external reference digest for 08 and historical row consumption remain separate evidence limits [C037][C031][N01].

## Prediction and pairing

Prediction arithmetic and field interface PASS [C004][C005][C021][C047][C050]. The history broker exposes the registered agent, map and metadata fields in roster order [C021][C022][C041]. The bound writer sets the target index to zero and defines the mask, velocity columns and local coordinates [C051]. The adapter constructs dummy futures and verifies the actual NMS call against the raw decoder and the returned six in order [C047][C050]. History lines 158–180 take the first maximum and the unrenormalized all-query coordinate sum in double precision, consistent with Annex W lines 263 and 293 [C021][C004]. Training precision metadata and the required highest prediction precision are distinct [C038][C039][C021].

Eligibility and table arithmetic PASS [C025][C022][C026][C004]. The closed prediction and independent roster are compared in lockstep, including length, physical keys and link order [C025][C041]. The first 30 target xy pairs are conditional on valid history frames 19 and 20, valid future masks and available CV [C025][C043][C044][C045][C046]. On one residual stream, the checker rejects duplicate keys, independently sorts speeds, interpolates nine cuts, counts right-sided assignments and compares the ten support counts and coordinate-by-time medians [C026][C022]. The primary fit uses equal record weight at or above half a metre per second and rejects bins below five [C004][C022]. Low speeds remain uncorrected and both comparison tolerances are zero [C022][C041]. This checks table construction from the shared eligible stream [C026].

## Original version — two known holds

1. Pair access remains on hold at calibration lines 36–37 because the helper materializes every agent before indexing [C025][C021]. Select the ego row directly on each H5 dataset [C030].
2. The original parent lines 109–112 reserve history and prediction before the GPU and priority check [C041]. Confirm availability and priority before that reservation [C030][C031].

No additional blocking change identified in the original logic [N01]. The actual admission and runtime entry and both revised call sites are outside this source verdict [N01]. The site still has to establish exclusive use, the original 241 bindings despite different historical locations, immutable snapshots, tensor and device identity, process isolation, protected closure and verified exits [C009][C031][C041]. No live roster count or exit is inferred [N01].

```claims
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C005 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\REPORT_CL1308_MTR_r3.md | 7ac0f685a581341a853ffab2e9667c160bd4b185e3fde89a1a8c528399487cb2
C007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\CLAIMS_REPORT_CL1308_MTR_r3.txt | 2016501f3b17af4ca1b30e70a13e98dcb3a033177022cba3e35f2dcc12123232
C009 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\SITE.md | a555e85bc169b27eceff8bee4eab41aba96dd0eb60f2bcfb0edb68f242fb4134
C014 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C015 | sha | T5\cl1307_keyan10\mtr\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C016 | sha | T5\cl1306_keyan10\wayformer\ROOTS.tsv | f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9
C017 | sha | T5\cl1308_keyan10\mtr\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C020 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C022 | sha | T5\cl1307_keyan10\mtr\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C023 | sha | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665
C024 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9510_10.4.42.241\stdout.txt | 1e5e64d50227ff93b896b8f9321fb25f9f58cae73d191843fd7c7732485d6690
C025 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\calibration.py | f3cc4618d8fcaafb90a3fed9eb58af5986d4bc8be9292b754d4817be8f3fccf6
C026 | sha | T5\cl1307_keyan10\mtr\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C030 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C031 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C032 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C033 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\DELTA_CL1308_ID241.md | 7aa1f02b5e4278739a02ea29b8a4b499d502836aebee8ed829463082042e591a
C034 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\CLAIMS_DELTA_CL1308_ID241.txt | 2c9e6ebf7d4b95e2f5b180a109c77dc961b707f9c3ab2e1aa480b5d5e9b5fe4a
C035 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_job_241_womd_membership_prepare_v1\womd_membership_spec.json | e9a83c20b12890c41e975c0da978ff328a5e725c40fa647fb1e78248a8daa163
C036 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C037 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C038 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\observed\6252\MTR_WOMD_S20261006_NAS.json | efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548
C039 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\config_s08_a0004.json | b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b
C040 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\origin241.py | 59eb0722467c1efb0df352ffaa4c20c1e793a6fc9e9fb0e7882af827535e1da7
C041 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\parent241.py | 81cc205bdac1e977d07c3799f9d7e869e773e7a77391cd595ff779766542f29e
C042 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C043 | sha | T5\cl268_womd_training_ego_bias\code\cl268_train_womd.py | 4056a9fd642b21e859f50723cd73364068d36a92720f36e451c4dd2116ada6b7
C044 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
C045 | sha | T5\cl247_bias_audit_native_rerank\code\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C046 | sha | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C047 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C048 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s07_formal__RUN_IDENTITY.json | d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790
C049 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__RUN_IDENTITY.json | 4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce
C050 | sha | T5\cl722_mtr_trial_dispatch\trial_eval.py | db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298
C051 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\real_window\mtr_source_readback\bound_source\unitraj\datasets\base_dataset.py | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
N01 | nocode | Independent static judgment and limits of the review
```
