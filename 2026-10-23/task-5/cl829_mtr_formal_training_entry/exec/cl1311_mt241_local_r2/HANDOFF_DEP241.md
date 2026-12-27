# CL1311 | MT-CL1308-a02 prediction dependencies on 241
Tier 3 - Preserve both origin attempts and hold the affected stage on failure.
Action: none

**PC handoff only.** Under CL635 research-core and research-analysis v6, the independent PASS covers the two static repairs in the 30-member manifest and its six-file delta [C01][C02][C03][C04][C09][C10][C11]. No new host access, input access, candidate execution, issue, monitoring or scientific result in this revision [C05][C06][C07][N01].

## Original model and interpreter

- The 06 startup record at line 101 binds unitraj/models/mtr/cluster_64_center_dict_6s.pkl as source material. The sole additional pickle exception requires its exact path and digest. The effective anchor stays cluster_v1/intention_A.pkl with its own digest. The predictor still checks exact equality against the per-seed file map at model241.py line 50 and checks the effective intention file [C12][C13][C16][C17][C20]. 
- Line 266 and the adopted 241 inference launcher select cl870_mtr_5090_short/venv/bin/python. The CPU roles retain the direct unitraj_cu128/bin/python path. Prediction requires the original resolved Python binary, venv configuration and three-path runtime_read_only.pth. The route construction and precision settings remain unchanged [C10][C13][C14][C15][C16][C17][C20][C21][C22][C23][C24][C25][C26].

## Import boundary and remaining holds

- The 165 source pins are the exact common path and digest pairs from historical 241 import records 6840 and 6861 for MetaDrive and ScenarioNet. Both package entry hashes agree with the 06 startup record. These records cannot establish current availability or completeness for MTR [C11][C13][C19][C21][C27][C28][C29].
- Before START the planned prediction sandbox checks the entry modules, MTR dataset class, model, attention and KNN extensions and actual dependency origins without mounting datasets, checkpoints, pickles or GPU devices. A failed import blocks reservation. Deployment and the probe itself remain pending [C11][C13][C14][C17][C18][C29][C30][C31][N01].
- HOLD pending a verified model.pyvenv_sha256, actual import and library evidence, current mapping, per-seed source and tensor receipts, isolation, capacity, heading evidence, stage authorization and GPU priority. The full file-map comparison still occurs after reservation. Preserve any failure or unknown exit without retry. No grant, prediction closure or broader approval is asserted [C05][C06][C07][C08][C11][C13][C14][C16][C18][N01].

```claims
C01 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C03 | sha | T5\cl_mainline_next_20261216\NEXT_KEYAN10_20261216.md | 0d4b4e8a6b60f4edae265effae0c823439cde2800847507a70ceeb2d07e52cb8
C04 | sha | T5\cl_mainline_next_20261216\CLAIMS_NEXT_KEYAN10_20261216.txt | 831891092143a9b53dc7b5d6b8d013a1792503deda8e5c4f226d751790ce38cb
C05 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C06 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C07 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local\HANDOFF_MT241_CL1311_r2.md | 9d597e388a64fb875dc9dc9eb4411a540fe4f8974b3f6db70cffd8e56e54a783
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\FILES.tsv | 738866f14dc92e93fce3d9b74a67082f1f2706f16ea6076b1a602c80d458e66b
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\DEPENDENCIES.diff | d28fd889959fd96d4ab3fdf0ad125f282575798ae12ca751972113083f7d03a9
C11 | sha | T5\cl1311_keyan10\work\mt_delta_review.txt | fd50aa6ddb91f2d0c511a61ab36c42f0d8b1d5c37f1b76db005691f820a74d79
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\contract.py | e6336eb66a793f7f9ecd3766a6c2ee208fe25465fe9361c0073c675a7ccbfa8c
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\site241.py | ffa37c4571db526afaa6da2f0fa744ab35014c60a740c590fc45c11467b971a6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\worker241.py | bc6532846e2ee0bf29852586f4a1a6b8701a5f91ae57cbaa552ea3ba838324eb
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\model241.py | bd91c108859defbb716818ef7ee70eae2b91f7168656ce690351d4f0ac5590cb
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\native_build.py | 5ee03cc0b478efbb607546691356ba93f1c88e39156be65363e5e4fc49e63958
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\controller.py | 649b14cdefd904321987ea7c589e571ba6782435fb5534104c323c7bbfc35195
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\EDITABLE241.tsv | ef9d27aabcbd682ccb7a6f4a5defe36f88fbf61b406501a091ef029422d494b7
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\startup_s20261006\MTR_WOMD_S20261006_FINAL.json | b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\startup_s20261006\run_record.json | e0cd56c93b347994a6a6bfeb5de3d726c0790d9a491a2f5596b5a529b3c799da
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\runtime.sha256 | ceb40b0c084a102b1882fda74e38b7226ef9a863d5597e8910901fcf0746a8fe
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\launch_full_ledger_s06_gpu0_20261209.sh | ed021b0a5e2b3545d85023e85bd849a3b67a70bd4a2c09c0a285f1ea8f38b3c2
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C26 | sha | T5\cl870_mtr_241_5090_short_test\exec\build_241.py | d011fe8068468d29dd9793029e500bde23f9f6d3eae576b7110918692adeb108
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6840_10.4.42.241\stdout.txt | 2fb4b142ae194d3b29bde95cf91ee91506d8de514e1278befee48cab00239a20
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6861_10.4.42.241\stdout.txt | 2b73d8620c421f03b16f5f41633e074e7cc1301b23e545b79026c471404b5caf
C29 | sha | T5\cl208_womd_train_full_data\source_readback\base_dataset.py | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_runtime.py | 4f45baec64f2a9c6baa86333d3fa4eb8f8b31f712740b4213f8b7d0b65141aba
N01 | nocode | Scope, operator responsibility and unresolved conditions
```
