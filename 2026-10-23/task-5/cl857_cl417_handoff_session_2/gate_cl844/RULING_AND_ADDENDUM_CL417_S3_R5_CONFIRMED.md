# CL417：负责人确认 S3、修订 r5 与裁定 r5；解释和版本附记

级别 3 — 误记决定会影响一次性的 dev 读法；本件记录已作决定与限定解释，不执行访问、训练或发布。
Action: none
写于 2026-12-01 17:40。本时间是记录生成时间，不冒充聊天消息的精确发送时间。使用 research-core 当前副本 [C01]、CL635 纪律 v4、提交检查 v5。输入为负责人本轮原话、既有两个 r5、来源附记和 Fable 意见独立处置；写入本新件；下游为本项目实施及既有放行走查，无新增花费。[N01]

## 1 负责人本轮确认

> 好的，我同意**纳入 S3；保留修订 r5；保留裁定 r5，配明确的解释和版本附记。** [C02]

原话抄录及其来源说明见 C03。本记录据该原话确认已提交的下列两个版本；不再把 S3 和版本选择列为待定。原文件的“草稿/待签”、空白签栏及先前附记的“待填”保留为历史字节，当前负责人确认状态由本记录提供，不覆盖原件、不另出 r6。[C02][C04][C05][C06][N01]

修订 01 的确认对象：[C04]
```text
D:\Codex\2026-10-23\task-5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md
2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d [C04]
```

裁定的确认对象：[C05]
```text
D:\Codex\2026-10-23\task-5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md
61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea [C05]
```

确认范围：S3 纳入；修订 r5 的 M1 单对不写方向及 M2–M4 保留；裁定 r5 照记 FAIL、按审计无缺陷支进入放行走查，不重做第二对正对照、不测 m，并明示原有两处让步。保留 r5 包含 M1，不再另开同一问题的确认轮次。[C02][C04][C05][N01]

## 2 版本关系和精确定位

本附记接替旧来源附记第 4 节中的版本/确认状态说明，并保留其数字来源与读取范围更正。旧附记的建议、未签状态和 Fable 审查记录的待决定状态均是历史记录，不覆盖；本件明确更正处优先，其余按两个 r5。[C06][C07][N01]

| 原件位置 | 当前适用解释 |
|---|---|
| 裁定 r5 第 5 行的当前依据、第 14 行的规范修订版本及第 35 行经 C05 引用的修订 | 当前适用修订为本件 C04 的修订 01 r5；历史上对 r4 的审查叙述仍是历史，不伪称当时已审 r5。[C08][C09][C10] |
| 裁定原 claims 的 C05（第 50 行） | 原件 C05 继续证明其历史 r4 身份；当前规范引用通过本附记 C04 指向 r5，不修改原 claims 或假称其原 SHA 是 r5。[C11][C04] |
| 裁定第 9、18、28 行中的“r5 第 5 节/失败行” | 指正对照设计 r5，继续按原 C06 指向，不能替换为修订 01 r5。[C12][C13][C14][C15] |
| 修订第 18、49、82 行及裁定第 14–16 行中的 S3 待确认 | 本轮已确认纳入；J 科学无带不让辅助指标代为触发，可用带与缺带仍区别处理。[C02][C04][C09][N01] |
| 裁定第 26 行的“不采纳 S3”分支 | 本次不适用；保留英文三指标表达。署名日期引用本次确认记录的日期，不虚构更早批准或消息精确时刻。[C02][C16][N01] |

本记录对当前确认状态和引用作解释，不把未完成的正式实现、训练或评价写成已经执行。旧实现派发的待确认描述应连同本件的更新状态阅读，科学性质和真实放行要求仍按原派发与本轮把关。[C17][C18][N01]

## 3 论文解释附记

在裁定英文披露段的句子“A near-zero development contrast would leave sensitivity unresolved and could not establish the absence of an exposure effect.”之后，加入以下已提交审阅的解释，其他披露及原条件性正例保留：[C07][C19][N01]

> Conversely, a non-zero development contrast would not by itself identify an exposure mechanism: a block-dependent arm difference could also produce it. The contrast remains a descriptive comparison of the two fixed joint-deletion fits on the registered support; interpreting it through the additive exposure decomposition requires the stated assumptions, including the absence of an additional model-by-block interaction.

这同时保留两点：近零不证明没有暴露效应；非零也不单独识别暴露机制。固定联合删表拟合在登记共同支持上的描述性比较仍有意义。模型×块交互的可能性来自原分解，不能把它写成已测得的真实机制或据此要求新增正对照。[C20][C07][N01]

修订 §0 历史处置表第 17 行“偏差只针对触发排零的那个 Q”按下句收窄解释，不改估计、阈值、触发或终局规则：[C21][N01]

> 触发排零的 Q 存在所述选择风险；相关 Q 亦可能受选择影响，不保证其偏差方向或大小。

修订 §2 中“H 的方向比 J 更重要”不作为测量事实或必要前提。纳入 S3 的理由是：H/Hdel 对论文的改善空间问题有用途，使其自身排零在既定 J 门成立时取得有限的重复机会；并未消除 J 可用性门，也未获得总体或选择后覆盖保证。名义日带仍未校正车辆聚类、重训及选择，约 85% 的示意不进入论文结果。[C07][C22][C23][N01]

## 4 数字来源与旧记录更正保留

刀切 SE 绑定既有计算脚本 C24、输入 C25、历史输出 C26；既有独立复算 C27 为 2.0911245653870982 mm，三位小数 2.091、两位小数 2.09。这是舍入一致，不声称完整值恰等于十进制 2.091。交接“未存脚本、需另存”的说法错误，该重复补存要求作废。[C24][C25][C26][C27][C18][N01]

CL826 原把关第 46 行继续适用已提交的收窄补记：输入身份核验与独立数值重算不可互相替代；原 FAIL 和原件保留。[C28][C18][N01]

## 5 运行边界及后续

本轮同意落实的是上述科学选择和解释附记，不是训练、远端部署、dev 解锁或推送命令。实现缺口仍交 CL770，科学约束沿既有派发；正式实现证据、资源计划、真实入口及既有终审/走查依原要求完成后，才处理相应运行放行。[C17][C18][C04][C05][N01]

Fable 处置中的资源停止等待办法属于另列的管理建议，不因本轮“配明确的解释和版本附记”自动扩大为新的任意取消权限。本件不设置数值期限，不新增主动结束等待规则；目前仍按修订 r5 的等待/已确定不可用边界。若放行计划需要资源或期限终止条件，在本轮首个 dev 访问前按已提出的盲态、事前条件、不可撤回及完整披露原则书面绑定；不影响本轮 S3 与两个 r5 的确认。[C07][C04][N01]

阅读闭合：本会话已全文读完两个 r5、来源附记、审查记录与相关实现；本轮复核其确切摘要、定位和负责人的原话。数字沿同摘要的既有独立复算，无重复访问。未读服务器或受保护路径，当前资源与真实运行状态不在本件判断范围。[C04][C05][C06][C07][C18][C27][N01]

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | ruling | T5\cl857_cl417_handoff_session_2\gate_cl844\OWNER_DECISION_S3_R5_SOURCE.txt | 1 | contains "好的，我同意**纳入 S3；保留修订 r5；保留裁定 r5，配明确的解释和版本附记。**"
C03 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\OWNER_DECISION_S3_R5_SOURCE.txt | 492cf5615623fe98a9f24578e8e81f343c3fdc4c12b03fa2e90cee19d8dbde79
C04 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C05 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C06 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\DECISIONS_AND_RULING_R5_SOURCE_ADDENDUM.md | 9be7d03e22f09739652b01f25d7f8e5ff88fe624dfe214b8e296137c783b4f48
C07 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\REVIEW_FABLE_THREE_RECOMMENDATIONS.md | a684d706e6733eb286dadc0820376428cc1975e6f46620e1c3ce535ce9153860
C08 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 5 | contains "冻结设计修订 01 草稿 r4"
C09 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 14 | contains "待负责人确认"
C10 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 35 | contains "本裁定不批准任何 dev 解锁"
C11 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 50 | contains "AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md"
C12 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 9 | contains "按 r5 第 5 节"
C13 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 18 | contains "对 r5 失败行"
C14 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 28 | contains "按 r5 第 5 节"
C15 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 51 | contains "DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md"
C16 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 26 | contains "若负责人不采纳 S3"
C17 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\DISPATCH_CL770_IMPLEMENTATION_DRAFT.md | 531e9b64b9c0d1438428e67be927f6281cc3246724561aac70762b976f0df684
C18 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\GATE_CL844_CODE_REVIEW.md | 1ed661a2e08ddf9f1031e072331206790f81e788978824e8746f3c652947e0e5
C19 | line | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 24 | contains "A near-zero development contrast would leave sensitivity unresolved and could not establish the absence of an exposure effect."
C20 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "(h_X − h_Y)/2"
C21 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 17 | contains "偏差只针对"
C22 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 82 | contains "它的方向对论文比 J 更重要"
C23 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 52 | contains "只有另知三条带都可用"
C24 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verify_review.py | b2ecaa9e9b1f467ffea8d1a56fa8b7a6048ac3d6b479679e88bdcf3ce4aa687e
C25 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C26 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verification.txt | ea237a4b610121817dde725809678810a1623503ecc21e66f44d39deafb39a05
C27 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\verify_gate_inputs.stdout.txt | 3b74c30301f77169a918371a5f8d06f3d8491146e2c3e198d8ff10fae60c36e5
C28 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\ADDENDUM_CL826_GATE_READING_SCOPE_01.md | 624c8e3361a71f40551204171bef1142ef9d3c755874aa6ea9f7ded23bdd6af1
N01 | nocode | Record of the owner's adopted decisions, version/reference interpretation and disclosure wording; not an assertion of implementation or execution authorisation.
```
