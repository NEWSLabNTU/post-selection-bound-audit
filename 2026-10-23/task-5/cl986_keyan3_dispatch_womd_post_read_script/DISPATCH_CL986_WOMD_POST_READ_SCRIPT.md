# 派发 CL986：WOMD 登记补充说明 05 的读取后脚本（编写、在演练 A 产物上跑通、定稿记摘要）

Tier 1 - 写错的代价是补充说明 05 的描述量算错，或脚本在正式产物上运行之前没有定稿；恢复途径是脚本只在合成真值的演练 A 产物上跑，正式产物本轮不打开内容，脚本可改可重跑。本件不放行任何真值访问，不在正式产物上运行任何东西。
Action: run
写于 2026-12-06 11:46，统筹会话「科研（3）」，skills 发布 `T5\cl635_skills_release_active` [C01]。收件：交付了 `T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md` 的会话 [C02]；该会话可交执行会话 CL298 去做，交付回到该会话把关后交统筹。

**发送条件：** 负责人转发本件，即同意按本件编写与演练。本件不批准在正式产物上运行脚本；那一步等脚本定稿、摘要推送打时间戳、负责人另行决定打开读数之后才做。

**子代理：** 可以用。代理的结论由你保存的脚本重新得出后才能进入交付；交付附代理工具调用的范围记录。

## 0 审查方的错与本件的位置

冻结的补充说明 05 第 4 节写明：计算由读取后的脚本在 241 上完成，脚本在读取器放行之前定稿并记下摘要，先在演练产物上跑通四项核对 [C03]。这一步没有在放行之前做，错在统筹一方，统筹把关记录 CL978 已写明 [C04]。补救是：在任何人看到任何正式读数之前定稿，并在披露里写明定稿晚于放行、早于查看。所以本轮的硬约束是：正式运行根下 joint 与 seed 的读数与产物，本轮只许看文件名与字节数，不许打开内容、不许计算摘要、不许取回。

## 1 这项工作支撑的论文句子

补充说明 05 第 1 节：选择的净收益贡献在它移动得远的场景里，是否高于按位移份额分配的参照；相对最好的同信息修正的那部分是否也如此 [C05]。

## 2 管辖文本与绑定（第 0 步用脚本核对摘要，不符就停）

- 补充说明 05 冻结件 [C06] 与其勘误 01 [C07]；勘误只改事实叙述，第 2 至 5 节的定义、带、读法、核对不受影响 [C08]。
- 读取器规格 v0.3 [C09]；补充说明 04 冻结件（重抽矩阵、带水平、小格规则）[C10]；读取器修订 02 r5（两个无标签指标、`S_F0_action_row`）[C11]。
- 读取器代码，与正式读取所用代码清单一致：`arms.py` [C12]、`readings.py` [C13]、`draws.py` [C14]、`endpoints.py` [C15]，在 `T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\`。
- 演练 A：结案审查 [C16] 与终态报告 [C17]。演练 A 用合成真值，三颗种子都过闸，合并支持数与正式配置相同。
- 正式配置（只用来找账本、缓存与折分的路径）[C18]；正式终态回执（只用来确认正式运行根的位置）[C19]。

## 3 要做的事

**第 0 步：** 核上列摘要；核本件旁边的 CLAIMS 文件末行为 `RESULT: PASS` 且记录的摘要等于你收到的字节；不符就停。

**第 1 步（241，只读，一次报齐）：**
1. 演练 A 运行根下三颗种子的 `seed/<种子>/ARM_GAINS.csv` 与 `joint/READINGS.json` 存在，记字节数与摘要。
2. 三颗种子的原预测账本（正式配置的 ledgers 一节）存在，记 HEADER 与 INDEX 摘要，与正式配置所记相同。
3. 正式运行根下三颗种子的 `seed/<种子>/ARM_GAINS.csv` 与 `joint/READINGS.json`：只用 stat 记文件是否存在与字节数，不打开、不算摘要 [C19]。正式产物里没有 `ARM_GAINS.csv`，就停下报告：第 4 节在正式产物上做不成，要负责人另定 [C34]。
4. 读取器的 20,000 行重抽矩阵由哪段冻结代码、用什么输入生成或读出，写明文件:行。

**第 2 步：写脚本。** 一个文件，照补充说明 05 第 2、3、5 节逐项实现，第 6 节不登记的量不算。要守的性质：
- x′ 与 x 照第 2 节第 1 项从 `ARM_GAINS.csv` 取列相减 [C20]；出手集合照第 2 项由 `S_F0_action_row` 定 [C21]；D′ 照第 3 项由行号与原预测账本算，不用任何真值坐标 [C22]。
- 带用读取器自己的重抽矩阵与归约函数（导入冻结的 `draws.py`，不另写一份），重抽里不重拟合 [C23]。
- 小格规则优先于其他打印要求 [C24]；逐场景的派生收益、分组与假组成员、逐抽样结果只在内存中计算，不写盘 [C25]。
- 边界情形照第 2 节第 9 项 [C26]。

**第 3 步：在演练 A 产物上跑第 4 节四项核对，并做应失败的情形 [C33]。**
- 四项：锚点重现联合步骤的 W1 与 W2 点值与带，容差 1e-9 mm [C27]；约束违反数为零 [C28]；分组方向三条 [C29]；安慰剂 200 次，随机流照第 4 节第 4 项 [C30]。演练 A 的 W1、W2 由脚本从演练 A 的 `joint/READINGS.json` 读出，不手抄。
- 应失败的情形（每条只改一处，结果必须是对应核对不过）[C33]：(a) x′ 的符号取反，锚点不过；(b) `ARM_GAINS.csv` 与账本的场景对位错开一位，约束或锚点不过；(c) 把 G 换成同样大小的最小位移组，分组方向不过；(d) 换一个种子生成的重抽矩阵，锚点的带不过 [C33]。
- 在第一次运行之前把验收计划的摘要记在交付里。核对失败时不改核对去迁就结果，停下报告。

**第 4 步：定稿。** 记脚本的 SHA-256；交付后停下。不要在正式产物上运行。

## 4 科学约束（不可改）

- 不读任何 WOMD 评估真值，不打开评估访问日志，不连 142、243、118。
- 不改读取器、冻结核与任何已签或已推送文件的字节。
- 定义、分点、权重、带的水平、读法与核对照补充说明 05 冻结件原文；读不懂或觉得原文有误就停下问，不自行改定义。

## 5 交付（写在 `T5\cl986_keyan3_dispatch_womd_post_read_script\exec\`）

脚本与其 SHA-256；验收计划与其在首次运行前记下的摘要；第 1 步只读结果；演练 A 上四项核对与四条应失败情形的原始输出 [C33]；一份中文报告，写明用了哪些冻结代码（文件与摘要），并逐条列出与补充说明 05 原文写法的不同之处，没有就写没有 [C34]。交付后停下。

## 6 授权与停止

SSH 经包装器 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C32]，只连 241。工程问题在上述约束内自己解决，事后记录；先 `nvidia-smi`（本任务不需要 GPU）；不碰别人的进程；不用 sudo。提交检查对你自己未交付草稿只因标注（缺标签、未标注的期望词、手写时间）而拒收时属工程，补标注或改措辞后重跑，保留被拒回执；摘要不符仍要停。核对纪律照 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C31] 中 `---` 以下全文。

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py 是 CL447 第 15 步的专用变体，241 的通用包装仍是 ssh_log.py，CL965 与 CL977 都用它

```access
READ   | pc  | T5\cl909_keyan2_womd_addendum05_freeze
READ   | pc  | T5\cl945_keyan2_womd_addendum05_erratum01_freeze
READ   | pc  | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc  | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc  | T5\cl436_womd_reader_implementation\s12\records
READ   | pc  | T5\cl893_autobot_rehearsal_result_review\GATE_CL893_A_RESULT.md
READ   | pc  | T5\cl978_keyan3_gate_cl436_formal_terminal
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\*
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FOLDS_WOMD.csv
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy
WRITE  | 241 | /home/thsxw/cl436_womd_reader/post_read_a05_cl986
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C03 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 63 | contains "脚本在读取器放行之前定稿并记下摘要"
C04 | sha | T5\cl978_keyan3_gate_cl436_formal_terminal\GATE_CL978_CL436_FORMAL_TERMINAL.md | ff60744e43d2838fe1ee7031e36f0ab78f5069465fbefb20f0a45866b8e9a69f
C05 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 19 | contains "选择的净收益贡献在它移动得远的场景里"
C06 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C07 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C08 | line | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 13 | contains "第 2 至 5 节登记的定义、带、读法、核对与门槛没有一处受影响"
C09 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C10 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C13 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\endpoints.py | bcff38ef2089b4e9dfc3f381d7ff0116231f9d81c9b2dd6c49ebb736c50073b8
C16 | sha | T5\cl893_autobot_rehearsal_result_review\GATE_CL893_A_RESULT.md | fcf442c83da4385fcd3a21d3f1f2ccc865c8bbbc2b5b2af9a8389d6e2fe43a31
C17 | sha | T5\cl436_womd_reader_implementation\s12\records\REPORT_CL893_A_ON_241_FINAL_R2.md | 563e94a6d47d5ec8dcf21a466ab16a3dfbc95fb804af429840af1360889feed6
C18 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C19 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json | 200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43
C20 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 25 | contains "两个逐场景增量，取自该种子的 `ARM_GAINS.csv`"
C21 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 26 | contains "出手集合 A：`S_F0_action_row` 不小于零的场景"
C22 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 27 | contains "D′ 由行号与预测账本算出，不用真值坐标"
C23 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 54 | contains "No refits within bootstrap draws"
C24 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 43 | contains "优先于其他打印要求"
C25 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 43 | contains "只在内存中计算，不落盘"
C26 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 33 | contains "边界情形。零颗通过时不报估计"
C27 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 65 | contains "容差 1e-9 mm"
C28 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 66 | contains "约束的违反数为零"
C29 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 67 | contains "且 σ 不小于 π"
C30 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 68 | contains "Generator(PCG64(SeedSequence([20261204, 905, 种子号])))"
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C32 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C33 | plan | CL986.P3-four-checks-and-four-must-fail-cases
C34 | plan | CL986.P1-formal-stat-only-and-P5-text-differences
```
