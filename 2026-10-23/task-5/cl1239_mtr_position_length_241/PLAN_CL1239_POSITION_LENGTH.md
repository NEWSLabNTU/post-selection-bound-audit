# CL1239 | MTR WOMD 行号与批长 · 授权诊断 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1239_mtr_position_length_241\stage39.sh

科研（9） · 2026-12-15 01:44 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py Keep the original CL131 inventory wrapper. The CL447 variant adds unrelated deletion permissions [C19][N01].

## 问题与对照 [N01]

已核。上次逐位相同证明同卡重算可复现。依负责人指令，这次只查 S0 在原首批中改变目标所在行或截取前缀的影响。08 取 5660 和 5304，06 取 1162。比较基准为逐窗重构正式摘要已核相符的 V 中 S0，原批各行输入摘要逐一复核。仅使用历史、地图和已核预测。原 R 不动，不打分、不合并，不用于主结果。[C01][C02][C07][C09][C10][C11][C15][C16][C18][C20][C23][C24][C26][N01]

- P 固定 128 行，零基 j 为 0、1、31、63、127。每格重新从原批复制，仅用 S0 覆盖 j，核其余行不动，取输出 j。覆盖删除行可能改变有效对象计数，因此同时记录覆盖前后计数。第 0 行为原样对照。[C07][C10][C11][C26][N01]
- L 取未经重排的原批前 1、6、7、19、43、58、93、125 行，目标固定第 0 行。同行数量和内容、总有效数随长度一起变化。仅能识别这些前缀的变化，不能单独定位某一内核。[C07][C10][C11][C26][N01]
- 每窗 13 格，共 39 批。逐格用原比较器查 S0 保留的六模态前 30 帧最大逐坐标差，核轨迹、概率、保留序号和首选逐位，另报首选。模型加载后、每格及结束核原设置。无额外实验或新门槛。[C01][C02][C03][C06][C07][C08][C09][C10][C23][C26][N01]

## 工程边界 [N01]

已核。按逐机清单在 241 核对 300 个依赖项。01:43:38 GPU1 可用 28,725 MiB。照原规则两次核显存，独占新建作业目录并校验三件落地脚本。独立 tmux 单卡串行，预计分钟量级。限制为短诊断，不改既有进程、登记或正式文件。身份、摘要、资源、范围或行校验不符即停报并保留现场。两颗原路径和配置保持不变。[C01][C02][C04][C05][C06][C12][C13][C14][C17][C19][C21][C22][C25][C26][C27][C28][C29][C30][C31][N01]

```access
READ | pc | T5\cl1239_mtr_position_length_241
WRITE | pc | T5\cl1239_mtr_position_length_241\*
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/rt06
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/rt08
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/pkg
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/pkg
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_order
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_zero
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/out/s08_check
READ | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/out/s08_zero
WRITE | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/cl1239_position01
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
C17 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C18 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C19 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C20 | sha | T5\cl1237_mtr_zero_mechanism_241\mechanism37_v3.py | 2ac2de09297a3db212fb4a461672ab7c3f34b21438985a086ab9074293dbac76
C21 | sha | T5\cl1237_mtr_zero_mechanism_241\run37_v3.sh | 565807ccef3f2fe40f43a31f9b856a80b2f0281beccb7e1e20416bbb7fc2cf93
C22 | sha | T5\cl1237_mtr_zero_mechanism_241\deps37.py | bc5c014a2679b4f66299cac71adfc02597d500e49677a9d8192c8e17949cdad6
C23 | sha | T5\cl1237_mtr_zero_mechanism_241\REPORT_CL1237_ZERO_r2.md | 21874d90ac5b79f66b968b1e8cb15a5bc06b8605007a153cc89c96eb5485e82b
C24 | sha | T5\cl1237_mtr_zero_mechanism_241\CLAIMS_REPORT_CL1237_ZERO_r2.txt | b76882d1d2ff1fd0be7fe4f3d6640218594f80533edee450b8dd3420e2af7046
C25 | exec | T5\cl1239_mtr_position_length_241\deps39.py | 54ec62985a1be84a5509728531ef4145a7fd78d4d67ab3dc75334bf0e77dce00
C26 | exec | T5\cl1239_mtr_position_length_241\position39.py | 674aa740f951f47a0c95f952d099418d863bd74a352154b3f49d9f56d5923937
C27 | exec | T5\cl1239_mtr_position_length_241\run39.sh | 03adbd7c3260ea6ef785db5b2f357413329c46f51705628f196c6313b10b87d3
C28 | exec | T5\cl1239_mtr_position_length_241\stage39.sh | 4f4567ffaa790e2b0a14041edaa4ea9ab627b12ec8b47b796a7aeca0fe25054d
C29 | exec | T5\cl1239_mtr_position_length_241\inventory39.sh | f7b5e597f40c97ff11b409135c92ea498a2a62e68a17ab4822ce7257253f0475
C30 | exec | T5\cl1239_mtr_position_length_241\collect39.sh | 0ddafbdf58329f0e631079cd9c983fca291cf701087242ce455c9365bb4cc4f2
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9115_10.4.42.241\stdout.txt | 6afb735bef644683fa4296e06086f56d2f9963a9a0cf9516eef80520bf1f073e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
