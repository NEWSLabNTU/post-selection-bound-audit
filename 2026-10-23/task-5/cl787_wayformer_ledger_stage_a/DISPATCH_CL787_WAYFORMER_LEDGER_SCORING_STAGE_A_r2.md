# CL787（r2；无 r2 的一份被提交检查拒绝，作废）Wayformer 31 槽账本与双账本打分：A 阶段（代码、替身测试与验收计划；不碰标签，不在真实检查点上建账本）

Tier 1 - 写错的代价是 B 阶段（真实账本前向与登记访问）建在不合登记的代码上；恢复途径是 B 阶段放行前的逐行审读与走查，A 阶段不产生任何不可重做的东西。
Action: read-only
写于 2026-11-30 02:54，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md` 的会话 [C01]。核对纪律 v4 照附 [C02]。

## 0 为什么做、做到哪一步

你的走查 [C01] 已经过关。登记文本已对外推送：修订 03 r10（装批）[C03]、修订 02 r8（读法）[C04]、计划 v1.0 [C05]。这份派发只做 A 阶段：写出 Wayformer 31 槽的缓存、动作、账本与双账本打分代码，在替身输入上测通，并交回一份验收计划。B 阶段（在三颗末轮检查点上建真实缓存与账本、登记访问里打分）要另行放行，那时还要交 WALK 与 EVIDENCE。

“读取范围”照 CL784 派发第 1 节 [C06]，并按补充 01 写清：`/tmp3/thsxw_wf/train/` 下的文本记录可以读，检查点文件本身不读。

## 1 科学约束（不许碰的）

1. 不读任何标签：开发集 H5、留出集、确认集、WOMD 评估标签都不打开。A 阶段的测试只用替身输入（合成张量、或你自己造的小型假 H5），不得用真实开发 H5 的内容。
2. 不在 20261006、20261007、20261008 的检查点上做任何前向。替身测试用随机初始化或你自造的小模型。
3. 不影响 142 上 20261008 的训练：任何在 142 上的测试，若训练的中位步时比之前的窗口升高超过 10%，就停下或降负载（同 CL722 补充 06 的护栏 [C07]）。服务器上只写你自己的任务目录。
4. 不改登记文本里的任何数值、阈值或判据；不改已冻结的 CL131 等原件——新代码另起目录，原件只读、只按摘要引用。
5. 有不懂、或做下去会碰到上面任一条，停下问，不猜。

## 2 要实现的性质（我写性质，检查与测试由你设计）

对每一条，验收计划里写：检查脚本（路径、SHA-256）、期望值及其出处、一个必须通过的例子、一个只改一处就必须失败的例子；计划的摘要在第一次运行之前记下。

1. **模型适配。** 按摘要严格加载 Wayformer 末轮检查点（state_dict 严格匹配），评估态；前向不走读标签或算 loss 的分支（走查第 2 节第 2 步）。输出每动作 6 模态 × 60 帧 × 5 参数的轨迹，模态概率为原生 logits 经一次 softmax，Top-1 为首个最高、保留原序 [C09]。必须失败的例：把 logits 当概率；二次 softmax。
2. **未来字段无关。** 送进模型的未来字段一律为清零后的输入；在替身批次上把五个标签键换成两种合成内容，评估态输出逐位不变。
3. **槽数与动作。** 32 总槽、31 个非目标槽 [C05]；每窗动作：1 条原生、每个占用槽 1 条删除、31L 条替换，次序照登记 [C10]；动作身份与次序可由缓存逐位重建。必须失败的例：K 仍为 14；替换数为 14L。
4. **装批。** 正式账本：窗内按账本顺序连续满 128 个一组，末组为余数，不跨窗，不加陪同行 [C03 第 1 节第 1 条]；证书账本：每动作单独前向（批大小 1）。两份账本同一检查点、缓存、精度、动作序列，分开存放，各自的头部绑定批大小。
5. **账本内容。** 两份账本都存完整输出（6×60×5 轨迹、6 个概率、Top-1、动作类型与槽／候选索引、输入身份摘要），不用 `xy30`。
6. **装批比较的无标签量。** 能从两份账本算出修订 03 第 2 节的逐动作差 e(a)、六模态差 e6(a)、Top-1 翻转计数与可及条件、坐标线（走查第 3 节已说明现有代码没有这些）。
7. **双账本打分入口（只实现、只在替身标签上测）。** 同一次运行里依次：正式账本打分，输出与摘要落盘并写正式回执；再写逐动作误差半径及其回执；再给证书账本打分并写它自己的回执或失败状态。证书或半径失败不改动、不推迟正式输出，也不触发第二次读取 [C03 第 5A 节第 1、2 条]。逐动作损失与收益用 float64，与现行评分函数同口径（走查第 4 节第 2 项）。
8. **误差半径。** 每个损失的半径由评分代码的运算链与精度推出，推导写成随代码存档的文字（哪些量是 float32、哪些转 float64、几次求和与相减）；半径与损失一同按动作身份存。
9. **逐窗最佳动作。** 每份账本逐窗记下最佳动作：最大收益严格大于 0 才取替换，正并列取账本次序最前者，否则记弃权（同 `cl168_cross.py` 的规则，走查第 4 节第 4 项）。现行 `scoring.py` 第 128 行在最大收益不大于 0 时仍填候选索引 [C08]，不能沿用。
10. **计划第 327 行的标签前验收工具** [C05]（H5 身份、同锚点、无标签 S0 与动作身份、压紧与置换、K=31 逐窗计数与数据依赖常数、测速名单摘要）：给出工具与替身测试；真实数据上的运行留到 B 阶段。

可以另加至多三条“未列的性质”，每条写它防的损失。计划第 136 行 [C05] 其余分析程序（描述、迁移、可加性、策略、噪声对照等）的 31 槽绑定不在本派发里，另派。

## 3 交付

在你的任务目录下：代码目录（新目录，含每个文件的 SHA-256 清单）、`ACCEPTANCE_PLAN_CL787.md`（摘要在首次运行前记下）、替身测试的原始输出、`REPORT_CL787_STAGE_A_<日期>.md`（每条性质的结果、前提一节、预期但缺失、孤儿），都过提交检查 [C02]。测试在哪台机器上跑由你定（服务器上跑的代码就在服务器上测），守住第 1 节第 3 条。

```claims
C01 | sha | T5\cl471_wayformer_training\REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 9230fb81c1aef5608ea21b2dd02c9053399bd07f7b45b8474649326cff6b4e90
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C04 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C05 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C06 | sha | T5\cl784_wayformer_ledger_walk\DISPATCH_CL784_WAYFORMER_LEDGER_READONLY_WALK_r2.md | 968bd994bd83f4690783ed7b8625d0dc9c9ba5898daafe7539da4798c026490f
C07 | line | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_06_MTR_INPUT_BUILDS.md | 20 | contains "rises by more than 10% over the preceding window"
C08 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 128 | contains "'best_swap': int(np.flatnonzero(k == A_REP)[np.argmax(swaps)]) if len(swaps) else -1"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 308 | contains "取首个最高，保留原序"
C10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 305 | contains "每窗账本 1 条原生、n_occ 条实际删除、31L 条替换"
```
