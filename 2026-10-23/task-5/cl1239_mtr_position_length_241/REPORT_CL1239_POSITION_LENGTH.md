# CL1239 | MTR WOMD 行号与批长 · 逐格诊断 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:46 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py Use the original CL131 inventory wrapper. The CL447 variant adds unrelated deletion permissions [C19][N01].

## 已核结论 [N01]

08 的 5660 窗，在原批 128 行、有效对象总数 4,065 不变时，将同一 S0 输入放在第 127 行，六模态最大偏差为 1.2526512145996094 mm，与旧 R 满批最大偏差数值相同。第 0、1、31、63 行均逐位相同。另外两窗的 P 组各 5 格全部逐位相同。L 组固定第 0 行时，三个窗都出现了差异。最大为 06 的 1162 窗截至 7 行时的 23.733988 mm。全部 39 格首选序号不变。[C07][C23][C26][C35][C37][C38][C39]

推断。行号相关差异和批前缀长度相关差异都有直接例子。P 组只改目标槽位，保留第 0 行与其他行，在新位置覆盖原动作。第 1、31 行是删除动作，覆盖后有效对象总数为 4,066；第 63、127 行是替换动作，覆盖后为 4,065。P 的非零结果排除了只看批长和有效数总量的解释。未保持整批输入多重集不变，不能证明某个内核只由行号决定。旧 R 为跨行最大，不能据数值相同断定原极值一定只在第 127 行。[C07][C10][C11][C23][C26][C35][C38][C39][N01]

推断。L 组截取前缀时，批长、同行集合及有效对象总数一起变化。三个窗的差异均不随长度单调变化，不能由一个统一的长度阈值替代登记规则，也不能把坐标变化直接解释成主比较偏移。CL1237 的 764 行仅证同卡原样重算可复现。[C07][C23][C26][C38][N01]

## 逐格读数 [N01]

六模态前 30 帧的最大绝对坐标差，单位 mm。沿用 S0 的六个保留查询。同行是整个原批剩余各行，L 取原序前缀。j 为零基目标位置，n 为行数。每格首选均相同。同表示全部四个数组逐位一致，概表示只有概率不同，异表示轨迹数值不同，＊另有六个保留编号或顺序变化。逐数组标志、全查询最大差和时刻另见 CELLS_CL1239.txt。[C07][C10][C26][C35][C37][C38]

| 组 | 取值 | 08 · 5660 | 08 · 5304 | 06 · 1162 [C38] |
|---|---|---:|---:|---:|
| P | j = 0 | 0 同 | 0 同 | 0 同 [C35][C38] |
| P | j = 1 | 0 同 | 0 同 | 0 同 [C35][C38] |
| P | j = 31 | 0 同 | 0 同 | 0 同 [C35][C38] |
| P | j = 63 | 0 同 | 0 同 | 0 同 [C35][C38] |
| P | j = 127 | 1.252651 异 | 0 同 | 0 同 [C35][C38] |
| L | n = 1 | 0.549316 异 | 11.933327 异 | 23.538664 异＊ [C35][C38] |
| L | n = 6 | 0.615597 异 | 16.062737 异 | 23.079082 异＊ [C35][C38] |
| L | n = 7 | 0.658035 异 | 17.041206 异＊ | 23.733988 异＊ [C35][C38] |
| L | n = 19 | 0 概 | 9.231567 异 | 0 概 [C35][C38] |
| L | n = 43 | 0 概 | 9.231567 异 | 0 概 [C35][C38] |
| L | n = 58 | 0 概 | 9.231567 异 | 0 概 [C35][C38] |
| L | n = 93 | 0 同 | 9.231567 异 | 0 同 [C35][C38] |
| L | n = 125 | 0 同 | 0 同 | 0 同 [C35][C38] |

## 运行和证据 [N01]

已核。原零幅 V 重构的正式摘要、种子和原批 128 行顺序与输入摘要逐窗核对。position39.py 第 26–29、32–51、53–75 行逐格核输入、取对应输出、回读运行设置。比较器 verify_zero_seg.py 第 122–133 行。未执行评分、未更改原判据或正式输出。08 两段 1,358 窗继续排除，主比较暂不作论文或台账结论。[C01][C02][C07][C09][C10][C15][C16][C18][C23][C26][C32][C33][C35][N01]

已核。Torch 2.11.0+cu128、CUDA 12.8、matmul precision medium。矩阵和 cuDNN 均允许 TF32，benchmark 关闭，cuDNN deterministic 和确定性算法开启，warn_only 关闭，CUBLAS_WORKSPACE_CONFIG 为 :4096:8。两颗入口、逐格和终态一致。见 zero_n2_s08.py 与 zero_n2_s06.py 第 42–74 行、womd_throughput_gpu0.py 第 237–257 行、entry_determinism.py 第 48–76 行。配置未定位具体运算路径。[C01][C02][C08][C09][C26][C27][C35][C38][N01]

已核。241 GPU1，台北 01:44:24 独立 tmux 新建，01:45:19 总退出 0。部署前 300 个依赖摘要逐项相符，启动清单字节一致。三件新脚本均与本机一致。清单、输出及回执保留，两个种子顺序运行。来源为 9115、9116、9118 三份记录。首次文档闸因预期句引用被拒，修订版通过后才部署。[C17][C19][C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][N01]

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
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C20 | sha | T5\cl1237_mtr_zero_mechanism_241\mechanism37_v3.py | 2ac2de09297a3db212fb4a461672ab7c3f34b21438985a086ab9074293dbac76
C21 | sha | T5\cl1237_mtr_zero_mechanism_241\run37_v3.sh | 565807ccef3f2fe40f43a31f9b856a80b2f0281beccb7e1e20416bbb7fc2cf93
C22 | sha | T5\cl1237_mtr_zero_mechanism_241\deps37.py | bc5c014a2679b4f66299cac71adfc02597d500e49677a9d8192c8e17949cdad6
C23 | sha | T5\cl1237_mtr_zero_mechanism_241\REPORT_CL1237_ZERO_r2.md | 21874d90ac5b79f66b968b1e8cb15a5bc06b8605007a153cc89c96eb5485e82b
C24 | sha | T5\cl1237_mtr_zero_mechanism_241\CLAIMS_REPORT_CL1237_ZERO_r2.txt | b76882d1d2ff1fd0be7fe4f3d6640218594f80533edee450b8dd3420e2af7046
C25 | sha | T5\cl1239_mtr_position_length_241\deps39.py | 54ec62985a1be84a5509728531ef4145a7fd78d4d67ab3dc75334bf0e77dce00
C26 | sha | T5\cl1239_mtr_position_length_241\position39.py | 674aa740f951f47a0c95f952d099418d863bd74a352154b3f49d9f56d5923937
C27 | sha | T5\cl1239_mtr_position_length_241\run39.sh | 03adbd7c3260ea6ef785db5b2f357413329c46f51705628f196c6313b10b87d3
C28 | sha | T5\cl1239_mtr_position_length_241\stage39.sh | 4f4567ffaa790e2b0a14041edaa4ea9ab627b12ec8b47b796a7aeca0fe25054d
C29 | sha | T5\cl1239_mtr_position_length_241\inventory39.sh | f7b5e597f40c97ff11b409135c92ea498a2a62e68a17ab4822ce7257253f0475
C30 | sha | T5\cl1239_mtr_position_length_241\collect39.sh | 0ddafbdf58329f0e631079cd9c983fca291cf701087242ce455c9365bb4cc4f2
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9115_10.4.42.241\stdout.txt | 6afb735bef644683fa4296e06086f56d2f9963a9a0cf9516eef80520bf1f073e
C32 | sha | T5\cl1239_mtr_position_length_241\PLAN_CL1239_POSITION_LENGTH_r2.md | a6493ad11e286153112be9ec020e24227364e111823ff874512a6c6c0e913cc6
C33 | sha | T5\cl1239_mtr_position_length_241\CLAIMS_PLAN_CL1239_POSITION_LENGTH_r2.txt | 0e4d15ae3fcf91871d4fff3273a5ceef9571fd1a6d934f15eba0756ebf9ad726
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9116_10.4.42.241\stdout.txt | c5e23595d7e23b2ddb82b27fb6471ceb30dba77c89eb60787c7b2088bb330775
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9118_10.4.42.241\stdout.txt | a2a53258d35587feb8bc7c2f75e99078294ac4da9dc647f2180c34c54d865e75
C36 | sha | T5\cl1239_mtr_position_length_241\summarize39.py | 89d5bae4f78686fc760cff7e7077c254a8b3916cab4ac9598fdee2d797bb7056
C37 | sha | T5\cl1239_mtr_position_length_241\DEPLOYMENT_CL1239.txt | 8693af5d0ea7adc85e560252a3ab67ff6a677561de0dee6ecd1d8125c355b568
C38 | sha | T5\cl1239_mtr_position_length_241\CELLS_CL1239.txt | 9fbabc4f239651a30cda33a45f9f975413d302aeee121d532ea6a1273ec42510
C39 | sha | T5\cl1237_mtr_zero_mechanism_241\RESULTS_CL1237.txt | 18d38c7422795242d29053976eb5cf7d19fc018fa09694e917612ac0e339fc38
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
