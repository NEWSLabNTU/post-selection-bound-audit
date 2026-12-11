# CL770 派发：CL417 暴露对（v3, M_Y）dev 评估的无标签实现——两臂台账与自检、M_Y 数据顺序核对、评估流程的实现与合成真值演练、正对照的可行性

级别 2 - 写错的代价是 241 卡 1 上数十小时的台账前向与自检白跑，或造出一条在真实解锁时才暴露缺陷的评估流程；恢复途径是本派发全程不读任何 dev 标签，台账可在同机断点续建、可重做，任何解锁都要等审查方按真实代码重写走查、GPT 一侧终审与负责人签字。
Action: launch
写于 2026-11-29 10:20，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]（从文件中 `---` 一行到末尾，全文适用）。收件：交付了 `T5\cl765_cl417_my_terminal_and_handoff\REPORT_CL417_MY_TERMINAL_ORIGINALS_3131.md` 的会话。负责人发出本文件即为批准第 2 节 A 部分在 241 上的台账与自检运行；本文件不批准任何 dev 标签的读取、任何解锁、任何打分。负责人的裁定见 [C02]。

输入：冻结设计 v1.0 [C03]；11-23 裁定与补充 [C04][C05]；审查方的设计页、走查、证据清单第一版 [C06][C07][C08]；绑定工具（第 1 节）；两臂终态（M_X v3 见 [C09]，M_Y 见 [C10]）；P2 记录 [C11]。写入目标：241 上本任务目录下你新建的子目录；本机 `T5\cl770_cl417_eval_implementation\` 下你新建的子目录。下游：审查方重写走查与证据清单、GPT 一侧终审、负责人签字后的两臂评估。可能的花费：241 卡 1 的台账前向与自检卡时（由你在第 0 步按正式种子的历史记录估出，标为估算）；/home 上两份台账的盘量。

允许使用子代理与工作流（负责人 11-23 01:24 的裁定）。代理的结论不直接用：每一条进入交付的结论由保存下来的脚本重算，打印观察值与预期值；交付附代理工具调用的范围记录（次数、工具、点名路径之外的调用）；代理同样受核对纪律 D 节与服务器安全约束 [C01]。

## 0 这项工作支持论文的哪句话

设计第 0 节前一问 [C12]：从训练池联合删去一组车辆编号及其 dev 日期后，同一批 dev 窗口上的原生 Top-1 ADE 与事后可改善空间如何变化。本派发只做无标签的部分，把评估流程造好、演练好，使两臂唯一的一次 F3 与全量打分解锁读在一条已经走通的流程上。

## 1 绑定文件（第 0 步由你的脚本逐件核摘要，任何不符即停）

- CL131 工具包：`T5\cl131_post_seed2_tools\tools\cl131\` 全部 .py，包摘要按 `common.tools_sha256` 的规则算，应等于设计 P4 所列 914a27ae… [C13]；其中 `ledger.py` [C14]、`scoring.py` [C15]、`model_adapter.py` [C16]、`common.py` [C17]、`invariants.py` [C18]。241 上部署的副本按同一规则算出同一摘要，否则停。
- `T5\cl135_seed2_formal_labelfree\cl135_steps.py` [C19]；`T5\cl143_t3_supplement\cl143_t3.py` [C20]；`T5\cl149_seed2_usability_gate\cl149_gate.py` [C21]；`T5\cl100_f3_scorer\ego_scorer.py` [C22]、`reference_predictors.py` [C23]。
- CL173：`T5\cl173_label_converter\code\cl173\convert.py` [C24]、`assemble.py` [C25]（只读参照；`assemble.py` 只接三颗正式种子 [C26]，不改它）。
- 设计 P4 列出的其余输入（A3 新 dev H5、full 名单与 matched 门名单、窗口表、场景映射、cache_v2 头、CL133 写入器）：按设计第 252 行 [C27] 的摘要逐件核，你从各自的出处脚本读取全长摘要，不凭前缀。

## 2 要做的事

### A　241 上，无标签（本文件发出即批准）

A0　P6：在建任何新输出之前，按设计 §5.8 与 P6 [C28] 核正式件清单（CL237 原表）；记下一份清单与摘要，供 B6 在最后一个写入者关闭后再核。

A1　走一遍正式种子当时的台账与自检是怎样调用的：从这条线在本机的记录里找出当时的命令行、cache 路径、绑定的 UniTraj 源清单、批大小、精度与环境，写成一张表，每项注出处文件与行。两臂的调用只在模型身份上与之不同；任何别的不同列出来，属于科学参数的（批大小、精度、确定性、cache、窗口集）不得改，交审查方。

A2　两臂各建一份台账（`cl131.ledger`），模型取各自 lineage 第 100 轮检查点与其记录的摘要（v3 见 cl645 取回的原件，M_Y 见 [C10]）。批大小、精度、确定性与 CUBLAS_WORKSPACE_CONFIG 按设计第 252 行；进程环境由你的运行包装记下，因为台账头不记 CUBLAS 环境变量 [C08]。运行须可断点续建（台账本身按窗分片续写 [C14]），掉线后从同一目录续，不从头重来。先在卡 1 上确认无本账户以外的冲突；不动别人的进程。

A3　两臂各跑设计第 252 行列出的管线自检：T1–T5、置换与批次翻转（`invariants.py`）、T3 补充（`cl143_t3.py`），容差与判法照第 252 行，重复对照不一致即“无法归因，停下报告”[C27]。

A4　M_Y 数据顺序核对（设计第 116 行“另核……数据顺序”[C29]）：一次只读，在 241 上用你保存并记下摘要的脚本比较 M_Y 的暴露记录与它的冻结清单（27d145bb…，[C11]）在正式配置下应有的顺序（`train_shuffle` 为假、`data_order_seed`、批大小 128、`drop_last` 为假，见 [C10] 的 `values`）。预期顺序由你读训练入口与采样代码推出，不从暴露记录本身推。只输出计数与摘要。同一脚本对 M_X v3 也跑一次，作为它对自己清单的核对。

### B　实现与演练（本机写，241 上演练；全程不读 dev 标签）

按设计 §5.4 的顺序 [C30] 实现这条流程。每一步在独立子进程里运行（两个评分入口都把评分器目录插到 `sys.path` 最前 [C31]，同一进程里先后运行会把前一步的导入路径带给后一步）。

B1　解锁与访问日志：为每臂的两个用途（F3 用 `minimum_usability_gate`，全量打分用 `scoring`）准备解锁的生成方式与访问日志条目的写法（`check_split` 的规则 [C17]；日志 [C32]）。**不生成任何真实的 dev 解锁文件，不往访问日志写任何条目。**

B2　盲态封存：F3 与全量打分的全部输出文件、标准输出与标准错误、日志、失败诊断都写进受限封存目录，对外只露通过／不通过与完整性计数（设计第 175 行 [C33]）。`cl149_gate.py` 会把完整分数写进 `--out` 并把门对象打到标准输出 [C21]，`cl131.scoring` 写 SUMMARY 并打到标准输出 [C15]；这些都由外层捕获，不改两个工具。

B3　Hdel 与 J、H 的抽取：设计的定义见第 50 行 [C34]。`scoring.py` 的 `max_G_del_mm` 是全部删除动作的最大值，可以为负 [C35]，不能直接当 Hdel。先在本线与策略线的冻结代码里找出“策略合法删除”的登记定义并注出处；找不到就停下报告，不自己定义。抽取规则在三颗正式种子已存的打分输出上与 CL173 一侧的已存表逐值比较（设计 P5 的 1e−9 容差 [C36]），**只输出相等的计数与最大差，不输出任何值**。

B4　同臂对账：设计 P5 列的 checkpoint、lineage、cache、台账、打分与新标签切片的头与来源摘要 [C36]。

B5　D5 与 T3 触发：专用脚本，写一次触发记录并封存，不输出 e、L、U；全部照设计第 126–188 行（D5 的配对与等块平均、学生化带、PCG64(20261120) 的每带重置与调用次序、`numpy.var(..., ddof=1)`、SE 精确为 0 的判法、B = 9,999、退化重抽 1% 规则、T3 的未舍入比较与 Δ）[C37]。实际 NumPy 版本在看到任何数值之前写进绑定记录（第 175 行）。安慰剂一行（第 158 行）用同一代码路径实现，但本派发不在真实数据上计算它。

B6　P6 复核：最后一个写入者关闭后按 A0 的清单再核一次（第 212 行 [C28]）。

B7　演练：在两臂真实的无标签台账上，用合成真值（`DictTruth` 的 `synthetic` 分区，common.py 第 33 行 [C17]），按 §5.4 的真实顺序、真实的进程排布，从 B1 到 B6 完整跑一遍，放在一次性的根目录下。合成真值要有真实数据会有的形态：有的窗口 30 帧不全有效、有的日没有共同窗、两块日数为 16 与 10。负例至少包括：一臂门不过、封存目录写失败、D5 的观察 SE 为 0、退化重抽超 1%；每个负例的预期分支（设计第 183–188 行的表 [C38]）在运行前写进测试。

### C　正对照的可行性（只读代码，不建任何东西）

负责人 10:16 同意在看任何分数之前加一个正对照 [C02]：在两块各自的训练窗口上做同样的交叉比较（X 块训练窗口 M_Y 见过、M_X 没见过，Y 块反之），按 e 的同一构造算“见过减没见过”的 J 差。请读代码回答：训练 H5 的样本能否按 dev 的 ego 窗口口径取出（ego 为预测对象、21 帧历史、30 帧可评、能建同样的 cache 与台账）；每块能取到多少车日与窗口；要新建或改动哪些工具；卡时与盘量估算。只报告，不建 cache、不读训练标签以外的任何东西，也不读训练标签。

## 3 科学约束（不可改动）

- 不打开任何 dev、确认集、封存或留出的标签；不生成真实解锁文件；不写访问日志；不在任何 dev 真值上运行 F3、打分或 T3。
- 台账与自检的批大小、精度、确定性、窗口集、容差与判法照设计第 252 行 [C27]，不改。
- 不改 CL131 工具包、`cl149_gate.py`、`ego_scorer.py`、`reference_predictors.py`、CL173 的任何字节；新代码只包在外面。
- D5、T3 的公式、随机流、阈值与 Δ 照设计原文，不改；你若认为原文有歧义，停下问。
- 不读三颗正式种子的安慰剂数值，也不在真实数据上算 D5 或 T3。B3 的核对只输出相等计数与最大差。
- 训练标签不受保护，但本派发不需要读它（C 只读代码）。

## 4 验收的性质（你写验收计划：每条一行，检查脚本的路径与摘要、预期值及其来源、一个必须通过的用例与一个只改一个字段就必须失败的用例；计划摘要在第一次运行前记下）[C01]

| 性质 | 它保护什么 | 检查必须失败的情形 |
|---|---|---|
| 两臂台账的模型身份等于各自 lineage 第 100 轮的检查点摘要，cache 头、工具包摘要、批大小与正式种子的台账相同 | 评估绑定的是正确的模型与正确的输入 | 摘要改一位；批大小改成 64 |
| 自检 T1–T5、置换、批次翻转、T3 补充的观测值都在第 252 行 [C27] 的容差内，或按该行的规定停下 | 数值契约 | 把一臂的一个容差观测值改到线外 |
| M_Y（及 M_X v3）暴露记录与由代码推出的预期顺序逐批相同，样本全在冻结清单内 | 设计第 116 行 [C29] 的数据顺序核对；干预本身（清单见 [C11]） | 交换两批；插入一个清单外样本 |
| 封存后，封存目录之外只有通过／不通过与完整性计数 | 设计第 175 行 [C33] 的盲态 | 在外部输出里漏出一个均值 |
| Hdel 抽取在三颗正式种子上与 CL173 一侧逐值相等（1e−9） | 新身份的 Hdel 与正式种子同一定义 | 把一个窗口的 N_w 改到 K 以下 |
| D5、T3 在合成真值上的输出等于一份独立实现在同一合成数据上的值（独立实现由另一位代理或另一种写法写出，比较结果只在合成数据上） | 公式与随机流照原文 | 把一块的日序反过来 |
| 演练的每一步都在独立子进程里，按 §5.4 的顺序；负例都走到预写的分支 | 真实顺序与失败处置 | 让两步共用一个进程 |

你认为还缺的性质可加至多三条，各写它防的损失。

## 5 交付（交付后停下）

`T5\cl770_cl417_eval_implementation\` 下：第 0 步结果；A1 的调用表；A2–A4 的运行记录、原始输出与摘要清单（不断增长的日志按“前 N 行的摘要”列）；B 的全部代码与其摘要；B7 演练的原始输出；C 的可行性报告；验收计划；前提清单（共用扫描脚本生成）；破坏性命令扫描；你没有核的东西。

## 6 授权与停止

- 工程问题（环境、编码、超时、断线续跑、本机脚本的毛病）你在第 3 节约束内自行解决，交付里记一笔，不必停下来问。
- 服务器上首条命令是 `nvidia-smi`；不用 sudo；不碰别人的进程。
- 触及第 3 节任何一条、或核对纪律 A 节的停止类别，保存首次输出，停下报告。拿不准是否触及，停下问。
- 已知要防的几种失败：改一个失败的检查直到它通过；在同一进程里先后运行两个评分入口；用分片或录制数代替样本数；从暴露记录本身推出“预期顺序”；把 `max_G_del_mm` 直接当 Hdel；在外部输出里留下科学数值 [C01]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl770_cl417_eval_implementation\RULING_CL417_EVAL_PREP_20261129_1016.md | 43af451df40aeea5a41764327ca75d77883b23a3f3f479fcb1ab5c1668c44aea
C03 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C04 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C05 | sha | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C06 | sha | T5\cl768_cl417_eval_prelaunch\DESIGN_CL417_EVAL_20261129.md | 83726c381c297b2f6189c1a978d409536b1774369db5560ff5fe23c9171331e2
C07 | sha | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129.md | db9e53f61acbd52b5ff8f6152e756f3fb1fb129ef9b61fd2bc330b08402472b8
C08 | sha | T5\cl768_cl417_eval_prelaunch\EVIDENCE_CL417_EVAL_20261129.md | 5cd4db06feab8bb1d58f046510955643054cc1624f651a7c5aa3d6640748ec1e
C09 | sha | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 529c0609dd054aaab39eebbaab63853f0f586d46f97f4ceb32103f282f2e06ff
C10 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\run_record.json | 13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b
C11 | sha | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 9 | contains "从训练池中联合删去某组车辆编号及其 dev 日期后"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "核 CL131 工具包（914a27ae…）"
C14 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C15 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C16 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C17 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C18 | exec | T5\cl131_post_seed2_tools\tools\cl131\invariants.py | d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0
C19 | exec | T5\cl135_seed2_formal_labelfree\cl135_steps.py | cbba03e2d04d1de7e47c5aefbc9be33464fe66026282764088a8016c63c5b1c3
C20 | exec | T5\cl143_t3_supplement\cl143_t3.py | ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85
C21 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 269 | contains "print(json.dumps(result['minimum_usability_gate']"
C22 | sha | T5\cl100_f3_scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C23 | sha | T5\cl100_f3_scorer\reference_predictors.py | c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
C24 | sha | T5\cl173_label_converter\code\cl173\convert.py | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233
C25 | sha | T5\cl173_label_converter\code\cl173\assemble.py | abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1
C26 | line | T5\cl173_label_converter\code\cl173\assemble.py | 92 | contains "need exactly three slices (20261006, 20261007, 20261008)"
C27 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "重复对照不一致即“无法归因，停下报告”"
C28 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 212 | contains "最后一个写入者关闭后，再按同一清单逐项复核"
C29 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 116 | contains "另核实际初始化、软硬件及数据顺序"
C30 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 120 | contains "首对两臂的合格回执齐备后才在盲态下算 T3"
C31 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 37 | contains "sys.path.insert(0, directory)"
C32 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 14 | contains "Development truth access log"
C33 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 175 | contains "对外只露通过／不通过等运行状态和完整性计数"
C34 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 50 | contains "Hdel 只在 N_w > K 的窗口对 S0 的 14 个槽位取合法删除最大收益与 0 的较大者"
C35 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 129 | contains "'max_G_del_mm': float(D[k == A_DEL].max()) if (k == A_DEL).any() else 0.0"
C36 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "按 1e−9 容差分别核"
C37 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 139 | contains "integers(0, n, size=(9999, n))"
C38 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 184 | contains "已到 F3，首对任一臂不可用或任一比较未过门"
```
