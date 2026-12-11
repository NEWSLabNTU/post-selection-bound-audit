# CL802 发送前审查：PACKET_CL802_r4.md

审查对象：`T5\cl802_permutation_control_consultation\PACKET_CL802_r4.md`，SHA-256 `de0a21f1a8e62af2e1db9b339b14c0cf83156a81c12da7f100d883053ee4e0ae`（与派发 C01、发送脚本第 11 行钉住值相同）。
依据：派发 `DISPATCH_CL802_PRESEND_REVIEW_AND_FABLE_CALL.md`（`17787229…a2f`）第 1 节，只查倾向与事实缺漏。本文不谈两个问题该怎么判。
审查者：新开的 Claude Code 会话；审查自 2026-11-30 13:54 起，本文于 14:05 写成（UTC+08:00）。只打开了派发、问询包、发送脚本、两份 CLAIMS 回执、核对纪律 v4，以及问询包 claims 块列出的源文件（逐个点名打开；在方案文件内做过一次限于该文件的检索）。禁读清单里的材料一份都没打开。

摘录核对：`records\compare_excerpts_cl802.py` → `records\compare_excerpts_cl802_run1.txt`，66 项中 63 项相同。另外 3 项只差格式：F4/F5/F6 每段引文最后一行在标签后多一个“。”，原行在那里没有句号；去掉空白和“。”之后三段都与方案原行逐字相同。F1、F2 代码摘录，F1 的“换行归一后与服务器绑定文件同摘要”，F8 表，F10a 全部 20 行（含 PCG64 种子 20261111 复算出的三个顺序），以及 F10b 的 16/16、3.820e-06、Top-1 16/16，都与源文件一致。下文引的问询包行号和源文件行号由 `records\check_review_quotes_cl802.py` 逐条核对。

## 1 倾向或引导

以下各条都不是决定性的；每条写明推向哪边。

**B1 两个方案写法不对称（轻微，偏向方案 2）。**
- packet:125 "As proposed, option 1 does not yet fix how many reorderings are drawn per window or how they are drawn."
- packet:127 "and its sample count does not match the action count."
方案 1 只附一条理由，后面还跟着一句撰写方加的缺口说明。方案 2 附三条理由，其中第二、三条直接针对方案 1 的零对照。包里没有与之对应的、方案 2 尚未确定的事项（例如秩一致性检查的通过线、在哪些 checkpoint 上做），也没有方案 1 提出者对这些反对意见的回应。packet:125 本身是事实，回答者评估 packet:127 时用得上；但只给方案 1 写缺口，读起来会把方案 1 显得更不成熟。

**B2 秩序检查结果出现两次（轻微，偏向方案 2）。**
- packet:121 "As in F8: zero violations among all inputs examined [C12]."
F10c 原样重复 F8，没有新内容。秩一致性检查正是方案 2 新增的那一项，在“结果”节再列一次，会加重它的分量。

**B3 问题 2 的措辞带前提（轻微，偏向“否”）。**
- packet:131 "Does the \"reorder-only\" null control still carry interpretive value for this study?"
“still”预设这项对照原本有解释价值，而前面的某件事（查明了原因，或换成同步置换）可能已经让它失去价值。去掉“still”，问法才是中性的。

**B4 方案 2 的第一条理由以事实口吻写出（提示，不必改）。**
- packet:127 "in training the slots are always distance-sorted, so a reordered input is outside the training distribution"
这一句标明是提出者的理由，可以保留。不过它依赖的训练端事实，包里并没有直接给出（见 C1）。

## 2 事实缺漏（回答者照包答不了、而 claims 块文件里本可读到的）

**A1 Wayformer 里有没有别的顺序相关项（问题 1）。** 包里只给了按槽号的位置参数。同一文件还写明：
- 地图位置嵌入整段注释掉了：src:cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py:74 "# self.map_positional_embedding = nn.parameter.Parameter(" 和 :133 "# + self.map_positional_embedding"；
- 时间位置嵌入对所有 agent 共用：:70 "torch.zeros((1, self.past_T, 1, self.d_k))"；
- 编码器把 agent 与地图 token 拼接后交给 Perceiver：:134 "mixed_input_features = torch.concat([agents_emb, road_pts_feats], dim=1)" 和 :139 "context = self.perceiver_encoder(mixed_input_features, mixed_input_masks)"。
判断同步置换对照“够不够”替换原对照，需要知道它在结构上能查出什么、查不出什么。F10b 只给了经验结果；上面这些结构事实包里没有。

**A2 登记对照在正式运行中覆盖哪些窗（问题 1；也关系到方案 2 第三条理由和问题 2）。**
- src:cl788_wayformer_ledger_stage_b/code/prechecks_r2.py:115 "selected = cache_rows if inputs['scope'] == 'rehearsal' else [available[r['id']] for r in speed]"
- src:cl788_wayformer_ledger_stage_b/code/prechecks_r2.py:29 "for i, (sha, wid, lval) in enumerate(keys[:25], 1))"
正式运行时，T5 与固定置换只在锁定的测速名单上做：按 L 分四层，每层最多 25 窗，不是全部开发窗。F10a 的 4 窗是演练范围。包里没说替换前的对照覆盖多少窗，回答者就无法比较两种方案的样本量，也无法评估“sample count does not match the action count”这句话。

**A3 被比较的量是什么（问题 1）。**
- src:cl471_wayformer_training/cl787_stage_a/wfledger/preflight.py:74 "delta = original[0][:, :, :30, :2].astype(np.float64) - after[0][:, :, :30, :2].astype(np.float64)"
- src:cl471_wayformer_training/cl787_stage_a/wfledger/preflight.py:75 "maximum = float(np.hypot(delta[..., 0], delta[..., 1]).max())"
- src:cl788_wayformer_ledger_stage_b/code/prechecks_r2.py:98 "xy = a[0][:, :, :, :2].astype(np.float64) - b[0][:, :, :, :2].astype(np.float64)"
置换对照取的是全部模态、前 30 个未来步上 xy 欧氏距离的最大值。同输入重复检查则取全部步，并且另查概率差（prechecks_r2.py:100）。包里只写了“maximum target-trajectory coordinate difference”。1e-3 m 线量的是什么，与回答问题 1 直接相关。

**A4 AutoBot 先例（问题 2）。**
- src:cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md:497 "The slot-order check observed no Top-1 changes under its own intervention."
同一行的 Wayformer 文本把这项“slot-order check”标为 AutoBot 的。包里只在 F6 的“不以另一模型通过替代”中间接提到 AutoBot，没说它的置换对照结果。问题 2 问的是零对照“对这项研究”的价值，研究横跨三个模型，回答者会需要这一先例。

**A5 替换动作只在 31 槽全满时合法（问题 2，次要）。**
- src:cl471_wayformer_training/cl787_stage_a/wfledger/history.py:180 "elif action.kind == 'R' and 0 <= action.candidate < len(window.candidate_ids) and n == K:"
F7 没有写这个条件。它关系到压紧造成的槽号位移在哪些窗里出现。

## 3 准确性提示（不构成缺漏）

- **C1 训练端排序。** F2 说明了读取时的排序；C06 显示服务器上的补丁副本位于训练环境路径下。但 claims 块里没有哪份文件直接写明训练输入经过同一排序。方案 2 的第一条理由依赖这一点（见 B4）。这条事实在 claims 文件之外，回答者可能会在缺漏清单里提出。
- **C2 F8 的“seed 20261007”。** C12、C18、C19 三份文件只记 checkpoint `1ed3f76a…`、epoch 150，不记种子号，所以这个种子号无法从所引文件核实。
- **C3 F6 译文省略。** 译文用“...”省略了中间三句。原文完整列在上方，回答者能读中文，不影响作答。

## 4 结论

上面的倾向各自轻微。事实缺漏都不妨碍回答者对两个问题作出判断，回答者也被要求在答复末尾列出缺失的事实和带倾向的句子。摘录与源文件逐项一致。可以按现稿发出；第 1、2 节各条供撰写方日后参考（本审查不改包）。

VERDICT: CLEAN

VERDICT: CLEAN
