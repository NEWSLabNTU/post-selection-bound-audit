# CL1237 | MTR WOMD 零幅 N1 · 恢复实际原批和两组同行对照 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:35 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py Use the original CL131 inventory wrapper. The CL447 variant adds unrelated deletion permissions [C37][N01].

## 已核结果与边界 [N01]

241 GPU1 的 14 个诊断窗共 764 个被复原的零幅行全部逐位相同，首选变化 0，六模态前 30 帧最大逐坐标差均为 0 mm。08 为 13 窗 726 行，06 为 1 窗 38 行。同行对照另列。达到负责人事先指定的逐位相同或低于 0.1 mm 的诊断标准。旧 R 结论不变，08 两段全部 1,358 窗仍待负责人裁定，不计入结果。本次无评分、无正式重跑、无判据和登记更改。[C07][C21][C23][C24][C45][C52][C57][C59][C61][N01]

**推断。** 在这些样本中，恢复实际 S0 批及目标位置足以消除差异。原 R 对整个批的每个 N1 行取最大，复原时每个探针都放回第 0 行。同一输入的计算结果对批处理方式敏感这一解释得到支持。它不能定位到特定算子、精度、行号、有效数或同行内容，也不能证明所有失败窗都会恢复或主比较没有偏差。[C07][C30][C49][C57][C61][C62][N01]

## 抽样与逐窗对照 [N01]

已核。08 两段 119 个失败窗中，除 5660 外满批最大差均为 0。扣除 5660、4615、5304 后的全部 116 个末批失败窗按序号升序排列，未按原批长度筛选。select37.py 第 12–20 行用 Python 3.9.13 的 random.Random(20261215).sample 无放回等概率抽 10 窗，下表 5037 至 4729 为抽中顺序。另列 06 的 1162。4615 和 5286 原批各 125 行。[C15][C16][C19][C20][C38][C39][C61]

已核。窗号按原记录 ordinal。原列为历史整窗最大差。复原列只覆盖尾批，5660 加查满批。两列单位均为 mm，显示到小数后六位。末列逐位核 traj、probs、kept_ids 和 top1。下表的首选变化是复原后相对同窗 S0 的次数。[C07][C30][C49][C57][C59][C61]

| 种子 | 窗号 | S0 原批长 | 核验行数 | 原最大 | 复原最大 | 首选变化 | 逐位相同 [C61] |
|---|---:|---:|---:|---:|---:|---:|---:|
| 08 | 5660 | 128 | 128 + 58 | 1.252651 | 0 | 0 | 186/186 [C57][C61] |
| 08 | 4615 | 125 | 93 | 7.303238 | 0 | 0 | 93/93 [C57][C61] |
| 08 | 5304 | 128 | 65 | 7.745743 | 0 | 0 | 65/65 [C57][C61] |
| 08 | 5037 | 128 | 7 | 1.600266 | 0 | 0 | 7/7 [C57][C61] |
| 08 | 4693 | 128 | 43 | 1.652718 | 0 | 0 | 43/43 [C57][C61] |
| 08 | 5228 | 128 | 6 | 2.029419 | 0 | 0 | 6/6 [C57][C61] |
| 08 | 4949 | 128 | 89 | 1.085281 | 0 | 0 | 89/89 [C57][C61] |
| 08 | 5263 | 128 | 7 | 2.258301 | 0 | 0 | 7/7 [C57][C61] |
| 08 | 5268 | 128 | 7 | 1.852036 | 0 | 0 | 7/7 [C57][C61] |
| 08 | 5454 | 128 | 19 | 1.965523 | 0 | 0 | 19/19 [C57][C61] |
| 08 | 5010 | 128 | 58 | 1.208067 | 0 | 0 | 58/58 [C57][C61] |
| 08 | 5286 | 125 | 93 | 1.171827 | 0 | 0 | 93/93 [C57][C61] |
| 08 | 4729 | 128 | 53 | 1.583099 | 0 | 0 | 53/53 [C57][C61] |
| 06 | 1162 | 128 | 38 | 23.436561 | 0 | 0 | 38/38 [C57][C61] |

## 如何复原 [N01]

已核。mechanism37_v3.py 第 32–56、92–119 行及此前同逻辑的 v2。用零幅 N2 的 V 记录重构正式分片并核正式摘要，逐行核对 S0 原批动作顺序与输入摘要。按实际首批长逐个把零幅 N1 行置回 S0 所在的第 0 行，其他行、顺序、地图不变。输入逐字段先与 S0 比，再做前向。verify_zero_seg.py 第 122–143 行用 S0 固定保留的六个查询，取前 30 帧 x、y 的最大绝对差；原满批汇总不提供最大值的行号。这里的逐位核还比较全部 64 个查询输出。[C07][C09][C10][C11][C13][C14][C15][C16][C30][C49][C57][C61]

## 5660 的两个对照 [N01]

已核。保持 08 的 5660 目标及地图在第 0 行，同批另外 127 行改用 5304 的动作和对应地图。每行按 obj_trajs_mask 在历史维任一帧有效计入各对象槽，再跨行相加。第一组保持逐行计数，合计 4,065。第二组把供体的 31 个删除动作换成替换动作，合计 4,096。批长均为 128，目标输出两次都逐位一致，最大差 0 mm，首选均不变。[C10][C11][C28][C49][C57][C61]

推断。有效对象总数变到 4,096 仍未复现原满批 1.252651 mm。上述两种同行变化在固定第 0 行时都不足以重现原差值。第二组同时变了动作，原值又是跨行最大，不能排除目标位置、重复输入排列和计算形状的共同作用。没有另加对照。[C07][C49][C57][C61][N01]

## 实际设置与出处 [N01]

- 已核。零幅入口 zero_n2_s08.py 与 zero_n2_s06.py 第 42–74 行读各自配置、验证身份并调用同一加载路径。womd_throughput_gpu0.py 第 237–257 行应用确定性、设置矩阵乘法精度并核 32-true。entry_determinism.py 第 48–76 行启用并复核严格确定性。mechanism37_v3.py 第 26–29、118–119 行记录入口和结束标志；v2 在第 26–29 行有入口值。[C01][C02][C08][C09][C30][C49][C57]
- 已核。Torch 2.11.0+cu128，CUDA 12.8。矩阵乘法精度 medium，CUDA matmul.allow_tf32 与 cudnn.allow_tf32 均为真，cudnn.benchmark 为假，cudnn.deterministic 与确定性算法均为真，warn_only 为假，CUBLAS_WORKSPACE_CONFIG 为 :4096:8。两颗接续进程退出前均核得与其入口一致。允许 TF32 不说明某个核实际用了 TF32。这是本次现场读数，不能倒推出原作业的逐算子路径。[C01][C02][C08][C09][C49][C50][C57][C61][N01]

## 工程记录 · 台北时间 [N01]

已核。部署前逐件核 326 项，其后复查。DEPLOYMENT_CL1237.txt 记录实际路径、预期和观测摘要，两个诊断根的启动清单与部署前一致。全部可用结果由两次运行拼合，保留不同退出码，未把异常退出记作成功。[C22][C27][C29][C31][C32][C47][C50][C51][C54][C55][C56][C57][C58][C59][C60]

- 首次短字符串种子与正式整数不符，01:20:24 退出 1，在模型加载前。按 order_ledger.py 第 116 行改实参，原主机核验器未改。[C06][C40][C41][C42][C45][C46]
- 第二次 5660 的 186 条已完整记录。第一组同行对照前向后，我写的日志函数参数重名，数值未写出，01:23:28 退出 1。保留该现场。修正日志形参后，续办时只补算这项缺失对照和未完成项，不重做 186 行。[C30][C47][C48][C49][C52][C53][C57][N01]
- 接续时两组对照和其余 13 窗均收齐。08 于 01:30:59 退出 0，06 和总进程于 01:31:36 退出 0。对照值只计成功写出的两项。没有新建常驻任务或改动既有队列。[C49][C50][C51][C57][C60][C61][N01]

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
C29 | sha | T5\cl1237_mtr_zero_mechanism_241\deps37.py | bc5c014a2679b4f66299cac71adfc02597d500e49677a9d8192c8e17949cdad6
C30 | sha | T5\cl1237_mtr_zero_mechanism_241\mechanism37_v2.py | 00db0aeeed4f3cd3dd95d5797aa1c37a4b0e58dcc53844787e48d10b806739ad
C31 | sha | T5\cl1237_mtr_zero_mechanism_241\run37_v2.sh | adaf7aaff7eb054c742a2a1eeada6b18db2c3a0d4b0480b11380b2d7ca72d6ff
C32 | sha | T5\cl1237_mtr_zero_mechanism_241\stage37_v2.sh | 3cca0562e01230043fcba48a3f02b1e5a412e754f09015d00ecc2d35f6756d6f
C33 | sha | T5\cl1237_mtr_zero_mechanism_241\inventory241.sh | 00b030a0666aa5eb1a380e89079cfbbcf34730cce8b6b560c6e50600872ac2ae
C34 | sha | T5\cl1237_mtr_zero_mechanism_241\probe37.sh | 875db2041d49b5b531813c5c3c243f7e8f5ea6267d1c00a6637e96c88fc28123
C35 | sha | T5\cl1237_mtr_zero_mechanism_241\shapes37.sh | 0b6d2c280a1cd1dd05069f794e7db23b4cd971202215c4567a297d0c00d9f620
C36 | sha | T5\cl1237_mtr_zero_mechanism_241\check37.sh | 302c150385b8964d214d14d7ef80d473d087b1e738dd97d4ecb82d1f557e20f8
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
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
C49 | sha | T5\cl1237_mtr_zero_mechanism_241\mechanism37_v3.py | 2ac2de09297a3db212fb4a461672ab7c3f34b21438985a086ab9074293dbac76
C50 | sha | T5\cl1237_mtr_zero_mechanism_241\run37_v3.sh | 565807ccef3f2fe40f43a31f9b856a80b2f0281beccb7e1e20416bbb7fc2cf93
C51 | sha | T5\cl1237_mtr_zero_mechanism_241\stage37_v3.sh | eb9a945a5791c80e02f7f6ef23cd0781d01960797611d3691aaa59b32a980b33
C52 | sha | T5\cl1237_mtr_zero_mechanism_241\PLAN_CL1237_ZERO_r7.md | 49e78d4d4598cb91518a379cc0ebfbaf1cdc29472e8b0a97c4864309ff96bf67
C53 | sha | T5\cl1237_mtr_zero_mechanism_241\CLAIMS_PLAN_CL1237_ZERO_r7.txt | d511c809593f95c97f90c6512b8d0b34a606b463bd0f83964031684a32f8324e
C54 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9101_10.4.42.241\stdout.txt | 8eb581b7f324f8dbb73630c800d4d9a867a8308a7862221d56da29df772743d2
C55 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9102_10.4.42.241\stdout.txt | be62eb2f9a05d7b5a39c5f9ebebb4deaa9107eb6a76b6908f4c1924769dd9a02
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9103_10.4.42.241\stdout.txt | d73f39d4521eb3ac0f4a571066f9cf5d889a76ab0a2459fe68fa2c36576e99d0
C57 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9111_10.4.42.241\stdout.txt | 149c9e4bc077eead68bc344ffc496623dc90f5ddd8135f06843363502700c57c
C58 | sha | T5\cl1237_mtr_zero_mechanism_241\collect37.sh | 1c686dafbba50c67fadb6054e697323353bf1afb93f06150b01ed646fc612143
C59 | sha | T5\cl1237_mtr_zero_mechanism_241\summarize37.py | b15b61245f02301e935906e4c24aa6bae5b67540e8b61b6842585ffca218a775
C60 | sha | T5\cl1237_mtr_zero_mechanism_241\DEPLOYMENT_CL1237.txt | 3a111d7a7c956768517eb28d43cc7c66c97c06731a0dd71a8631810afa28315c
C61 | sha | T5\cl1237_mtr_zero_mechanism_241\RESULTS_CL1237.txt | 18d38c7422795242d29053976eb5cf7d19fc018fa09694e917612ac0e339fc38
C62 | sha | T5\cl1238_mtr_womd_batch_provenance\REPORT_CL1238_MTR_S_N6_BATCH.md | 3ee2c1a60823cb168a03b349ae65ca6220f011de7727e182427301c3acc43071
C63 | sha | T5\cl1238_mtr_womd_batch_provenance\CLAIMS_REPORT_CL1238_MTR_S_N6_BATCH.txt | aa473d08c911d94137baa9b57b672158462b38e138527bf9e63af9100d94ac9f
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
