# CL1237 | MTR WOMD 原批复原和同行对照 · 接续未交回的对照和余窗 [N01]
Tier 2 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1237_mtr_zero_mechanism_241\stage37_v3.sh

科研（9） · 2026-12-15 01:25 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py Use the original inventory wrapper. The CL447 variant adds irrelevant deletion permissions [C37][N01].

首次脚本已传，核验器收到短字符串 08，实际签发为整数 20261008。错误发生在模型构建与第一次前向之前，退出 1，现场保留。依 order_ledger.py 第 116 行传入 b.SEED，并加身份断言。核验器不改。改用独立的新根，照原样核对依赖。原门禁、样本、机制和判定不变 [C06][C30][C31][C32][C40][C41][C42][C43][C44][N01]。

第二入口已保留 5660 满批与尾批共 186 个逐位一致结果。第一组同行对照在输出记录时因事件参数重名退出 1，无已存对照值。新版更名日志形参，对已有 186 行直接 continue [C48][C49][N01]。续办两组对照和余下原样本，第一组须再计算一次以补缺失记录。上次现场不动，重新核对全量依赖后新根接续，不重做任何已有读数。下文为累计范围，执行以新版为准 [C45][C46][C47][C48][C49][C50][C51][N01]。

## 负责人已授权的诊断 · 不变更判据 [N01]

已核。按更正后的实际原批长，目标为 08 的 5660、4615、5304 和从其余 116 窗按序号排序后用 Python 3.9.13 的 Random(20261215).sample 等概率无放回抽取的 10 窗，另加 06 的 1162。抽到 5286 和指定的 4615 原批各 125 行，其余 128 行。锁定抽样，失败不换窗。以上不重写登记检查和任一正式结果。[C15][C16][C19][C20][C21][C23][C24][C38][C39][N01]

- 08 用原卡 241 GPU1，06 也用已过相同准入的 GPU1，顺序执行。依赖核验按 CL1220，登记两个运行根、证书、模型、配置、依赖、输入、逐段 V 表及引用分片。已在 241 核 326 个引用。当前脚本三件上机先逐件比对，启动再做一次全清单核回；项不符停止。沿用显存要求、原模型加载和设备核对。独立 tmux 及新建目录，单卡短作业，无租用。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C17][C18][C22][C25][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][N01]
- 逐窗从已通过 V 的零幅 N2 原样重构并核正式分片摘要、动作顺序和首批每行输入摘要。只用历史和地图及既有预测。每个尾批 q 以真实 N1 构造器零幅组行，核与原 S0 各字段逐位一致，逐个放回该批第 0 行做前向，其余行顺序不动。5660 另覆盖其满批。错一行、原批或窗口不符即停。每窗报告 S0 保留六模态前 30 帧最大坐标差、首选和四类输出逐位比较。按负责人要求，以逐位相同或低于 0.1 mm 判恢复，首选另报，不外推或更改 R。[C07][C09][C10][C11][C12][C13][C14][C15][C16][C23][C24][C26][C30][N01]
- 5660 的同行对照用已选 5304 的同行及其地图，第一组保持逐行有效车辆数，第二组将其中 31 个删除动作换成同一供体的替换动作。目标位置、行数和地图不变。核总数和模型运行设置。只比较授权的两组，不优化选择，不把有效数和具体同行数值当成已单独分离。[C10][C11][C18][C28][C30][N01]
- 写入范围限诊断文本和程序记录，不能当生产程序复跑 [C30][C31][N01]。禁止任何评分、原结果并入、读取真值或标签、删除或干预其他进程。任一步不符或运行错误即停下保留现场，不重做已完成前向。科学问题交负责人。[C23][C24][C29][C30][C31][C32][N01]

```access
READ | pc | T5\cl1237_mtr_zero_mechanism_241
WRITE | pc | T5\cl1237_mtr_zero_mechanism_241\*
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/rt06
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/rt08
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/pkg
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/pkg
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_order
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_zero
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/out/s08_check
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/out/s08_zero
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/cl1237_diag02
WRITE | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/cl1237_diag03
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\tools08\zero_n2_s08.py | ea92c9486c0ae8ea4c74069764cb067f815d61559d9ad825c05bfd721220fcc2
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\tools06\zero_n2_s06.py | a98fcf5d3d3d5d35d4869dfb53c3284b8574bc458c13fbe15006ad1ecedcea43
C03 | sha | T5\cl722_mtr_trial_dispatch\trial_eval.py | db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298
C04 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C05 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\host_check.py | e27598899d7e9e31d42b7c690485fed6c9087336f12ea15bd321e5823c2b691e
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\entry_determinism.py | 54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C10 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C11 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C12 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\tools08\noise_curve.py | 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\tools08\noise_reg.py | 4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\formal_LEDGER_s08.jsonl | 0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\formal_LEDGER_s06.jsonl | 808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9087_10.4.42.241\stdout.txt | ff5cd27f252384f4f7c73dfa0fc59209cfb5f059e387248582f16229c2cde5db
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9088_10.4.42.241\stdout.txt | 56fba8d8ea012e79cea92ce9f14ad76a6c2894abe91aff749c6dca78ca0cc16a
C19 | sha | T5\cl1237_mtr_zero_mechanism_241\SAMPLE_CL1237.json | 6b116d231f6ee79238272dbd7af2e306a9e5e78872ebc1e57146169347e9881e
C20 | sha | T5\cl1237_mtr_zero_mechanism_241\select37.py | f6c8988a7274baf94b28e4e9ba03dab6b8af0b751b3cdbe52b168f5a480c0c29
C21 | sha | T5\cl1234_mtr08_r_diagnostics\R_SEGMENT_TOTALS_CL1234.json | fcd36c88f443c91f696efa8070facae584bee0b0b83911e97eb732f6c00ab24f
C22 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C23 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C24 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9089_10.4.42.241\stdout.txt | 0c683edb843ae1b126e6d01aa11420a1efbbc2365927c6be237cbcea72415024
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9090_10.4.42.241\stdout.txt | 78c0782d42f4a786cf9c33a14f9978d9cecd38e39215b95b1dd081eb75577664
C29 | exec | T5\cl1237_mtr_zero_mechanism_241\deps37.py | bc5c014a2679b4f66299cac71adfc02597d500e49677a9d8192c8e17949cdad6
C30 | sha | T5\cl1237_mtr_zero_mechanism_241\mechanism37_v2.py | 00db0aeeed4f3cd3dd95d5797aa1c37a4b0e58dcc53844787e48d10b806739ad
C31 | sha | T5\cl1237_mtr_zero_mechanism_241\run37_v2.sh | adaf7aaff7eb054c742a2a1eeada6b18db2c3a0d4b0480b11380b2d7ca72d6ff
C32 | sha | T5\cl1237_mtr_zero_mechanism_241\stage37_v2.sh | 3cca0562e01230043fcba48a3f02b1e5a412e754f09015d00ecc2d35f6756d6f
C33 | sha | T5\cl1237_mtr_zero_mechanism_241\inventory241.sh | 00b030a0666aa5eb1a380e89079cfbbcf34730cce8b6b560c6e50600872ac2ae
C34 | sha | T5\cl1237_mtr_zero_mechanism_241\probe37.sh | 875db2041d49b5b531813c5c3c243f7e8f5ea6267d1c00a6637e96c88fc28123
C35 | sha | T5\cl1237_mtr_zero_mechanism_241\shapes37.sh | 0b6d2c280a1cd1dd05069f794e7db23b4cd971202215c4567a297d0c00d9f620
C36 | sha | T5\cl1237_mtr_zero_mechanism_241\check37.sh | 302c150385b8964d214d14d7ef80d473d087b1e738dd97d4ecb82d1f557e20f8
C37 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C38 | sha | T5\cl1234_mtr08_r_diagnostics\R_FAILED_s08_4500_5250.jsonl | a42fd0ea280502ae9776f3e36ad906c39f1216078261cc94a5e8ad40dcd6ebd7
C39 | sha | T5\cl1234_mtr08_r_diagnostics\R_FAILED_s08_5250_5858.jsonl | f6766e21335663c543aa8abc05fd0176018a50f09f9563028521aa6bcad82c2b
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9091_10.4.42.241\stdout.txt | 1f25ac535ad8314a3648111cb9df3d791a18792b7ca43d5b04995276dbfca962
C41 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9092_10.4.42.241\stdout.txt | bd9e25630501b780e6c9e28e2a400fbcf935eedad4f7859806b25b84f4cc21f4
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\order_ledger.py | 35fe8a7653b62f790efef125ec9b31f05aeb1edb4f04a1c54c0c6f0154deb2e5
C43 | sha | T5\cl1237_mtr_zero_mechanism_241\PLAN_CL1237_ZERO_r3.md | 1a61864b84ef3a16b9d991703ce94f68a4276b8597f689bc6059821b2120bf48
C44 | sha | T5\cl1237_mtr_zero_mechanism_241\CLAIMS_PLAN_CL1237_ZERO_r3.txt | 4a63e6364adc0ab927279b46d9b3d1a4e692214ed2c5e3b6f27f00b4f59d8eab
C45 | sha | T5\cl1237_mtr_zero_mechanism_241\PLAN_CL1237_ZERO_r4.md | 20005ff3b802f6fa0ccddbbf25b616134c9f38fe2fbcf9d807fd9f53aba3ebcf
C46 | sha | T5\cl1237_mtr_zero_mechanism_241\CLAIMS_PLAN_CL1237_ZERO_r4.txt | eb23ffdd24140465a68b48d267af3caab0a9086370a0f6fa38453f6dde8a0214
C47 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9094_10.4.42.241\stdout.txt | 968887f404f499cefe5f9d7fede6defe788c6c83be1e52864afb11ba8fcdc502
C48 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9099_10.4.42.241\stdout.txt | c854dd4833d1ef8807506c35cbc14326bf841c6b54404e0a8f4b9ddfed0e55b5
C49 | exec | T5\cl1237_mtr_zero_mechanism_241\mechanism37_v3.py | 2ac2de09297a3db212fb4a461672ab7c3f34b21438985a086ab9074293dbac76
C50 | exec | T5\cl1237_mtr_zero_mechanism_241\run37_v3.sh | 565807ccef3f2fe40f43a31f9b856a80b2f0281beccb7e1e20416bbb7fc2cf93
C51 | exec | T5\cl1237_mtr_zero_mechanism_241\stage37_v3.sh | eb9a945a5791c80e02f7f6ef23cd0781d01960797611d3691aaa59b32a980b33
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
