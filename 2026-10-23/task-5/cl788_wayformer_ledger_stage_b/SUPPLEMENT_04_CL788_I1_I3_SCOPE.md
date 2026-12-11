# CL788 补充 04：收窄 I1，扩充 I3（与补充 03 同时送达）

Tier 1 - 写错的代价是调查多一轮；不读标签，不改任何判据。
Action: none
写于 2026-11-30 11:34，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL788_REHEARSAL_R4_STOP_20261130.md` 的会话 [C01]。补充 03 的其余内容不变 [C02]。

## 1 I1 收窄

- 本机三模型调研拉下的 UniTraj 副本，提交号与绑定目录名同为 dea7c744。其中 `wayformer.py` 去掉行尾回车后的 SHA-256 等于开训配置绑定值 [C03][C04]。该文件按智能体序号定义了可训练位置嵌入，并加到每个智能体的编码上 [C05][C06]。I1 对 `wayformer.py` 只需在 142 上复算绑定文件的摘要并报告。
- `base_dataset.py` 本机副本与绑定值不同（绑定的是 worker patch 版）[C04]。本机副本按锚帧到中心的距离排序取前 K，锚帧无效的对象记为 1e10 [C07][C09]。I1 在 142 上读绑定版的这一段，报告它是否同此规则，给出 `文件:行`。

## 2 I3 扩充（只用历史与锚帧位置，无标签）

在四窗缓存上逐窗报告：
1. 原生输入 S0 的非目标槽按锚帧距离是否不减（锚帧无效的对象排在最后）；
2. 每个候选的锚帧距离是否不小于第 31 槽的距离；
3. 由 `build_action` 生成的全部删除与替换输入，是否同样按锚帧距离不减（替换把候选写在末槽，删除在末槽留空）[C08]。

逐项列出违反的窗口、动作与槽对；全部满足时写“0 处违反”。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R4_STOP_20261130.md | a58ba6ec479fcd8d2abfd449882fc864848d5312b6bc3cfd3a5284c496da5e19
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C03 | line | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | 6 | contains "98c0ea8b7ce3e047"
C04 | line | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | 6 | contains "c190bd89a2dfbe9f"
C05 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py | 64 | contains "self.agents_positional_embedding = nn.parameter.Parameter("
C06 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py | 130 | contains "agents_emb = (agents_emb + self.agents_positional_embedding"
C07 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py | 621 | contains "= 1e10"
C08 | line | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 194 | contains "dst[-1] = window.candidates[name][action.candidate] if swapped else 0"
C09 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py | 622 | contains "np.argsort(object_dist_to_center"
```
