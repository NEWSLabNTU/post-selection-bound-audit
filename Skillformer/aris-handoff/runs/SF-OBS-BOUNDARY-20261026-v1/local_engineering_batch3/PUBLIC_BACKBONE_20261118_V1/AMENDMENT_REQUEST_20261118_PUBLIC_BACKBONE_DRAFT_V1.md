# AMENDMENT_REQUEST — nuPlan 公开骨干复核（2026-11-18 草案）

**状态：待用户决定。** 当前合同为 `SF-OBS-BOUNDARY-20261026-v1` 文件版本 r2。本草案提出独立的跨骨干复核。仍以 r2 和已确认的主线修订为主线判定依据。

## 研究范围与证据边界

2026 年 11 月 14 日，你在 Claude Code 分叉会话决定「先走autobot-ego和MTR，效果好的话再争取planTF」。先验证 AutoBot-Ego，MTR 编码器在工具链可用后再工程验证。两者均在同一 nuPlan 总体上测试。核心问题是固定 codec 下 `Δ_q = ADE(output_only_frozen_D) − ADE(raw_waypoint)` 是否随观测减少发生预先指定的符号反转。结论分别限定到实际实现的骨干、输入字段和训练预算。MTR 路线保留编码器的 `center_objects_feature`，接统一单轨迹 head，报告称为 MTR 编码器。 [原路线](../POST_20261113_STEP2_V1/PUBLIC_PLATFORM_ROUTE_AUTOBOT_MTR_V1.md) · [UniTraj 源码](https://github.com/vita-epfl/UniTraj)

沿用冻结的 nuPlan 父日志角色及排除账本、主线 R03 锚点及记录、30×2 自车局部坐标 Y、同一 D0 codec 和三种观测。主两臂共享骨干定义和更新预算，以相同 mean SmoothL1 学习，按 V0 记录加权 ADE 选择。按父日志聚类、以记录加权汇总 3 个 q 的配对差与区间。若骨干适配造成缺失，在 B 开启前登记公共覆盖和失败处置。报告每个骨干、seed、codec 与失败行，保留反向和不确定结果。同一组 B 带来的相关性须进入统计声明。

本地 AutoBot-Ego 适配直接将 R03 场景映射到 UniTraj 模型张量，沿用其单模态时间及社会注意力、点地图和时间查询。AutoBot 的有效输入采用轨迹 XY 和车道中心线 XY；R03 原有 heading、类型、交通灯等完整字段仅保留于参考记录。全观测含义需在新骨干登记为其可用字段集合，并在结果中披露与主线特征的差异。因此本方案检验在另一套骨干及其输入投影中的复现，骨干与输入表示变化无法单独归因。若要区分两者，应另行登记匹配字段的额外实验。标准 ScenarioNet 切窗、中心化和重采样会另行改变输入，因此本工程版本直接读取既有 R03 记录并保留坐标。 [转换器](scene_converter.py)

## 方案与预算

| 方案 | 每个骨干的拟定作业 | 主张范围 |
| --- | --- | --- |
| 最小 | 3 q × 2 主 head × 3 seed，共 18 条，加预先固定计数的 V0 调参 | 对单 codec 的 C1 跨骨干复核 |
| 完整 | 参照主线 63 条加 codec-2 的 9 条，共 72 条。含三个 head、登记搜索和 codec 复核 | C1 与联合损失参照。若要复核 C2 的 native 证据，还需预先登记 raw 投影及 solver 预算 |

先报 AutoBot-Ego。MTR 若加入，分别登记所用实现、资源和排期。两骨干都做时，上表训练行数分别为 36 或 144，另加所选的工程、校准和评估工作。完整方案的 codec-2 需有合格的独立训练、冻结和来源证据，可复用满足条件的主线资产。joint 沿用 `latent MSE + 2 × SmoothL1`，用冻结 μ 且 `use_z_norm=False`。三臂各自训练，joint 学习率和比较用途需明确登记。

按 11 月 14 日路线中主线 19,200 步约 1 小时 50 分钟作为计算示例，若增量 GPU 吞吐相同且采用主线已登记的 U=38,400，单条约 3 小时 40 分钟，每骨干 18 条约 66 GPU 小时，72 条约 264 GPU 小时。此为条件换算。它未计读取、验证、调参、数值失败、codec、投影、等待以及正式审批。主线的 10 小时上限只在其既定范围内有效；AutoBot 与 MTR 的实际吞吐、显存及预算均须测量后确定。 [U 确认记录](../POST_20261113_STEP2_V1/CAL_B2/U_RUN_20261116/U_CONFIRMATION_PACKAGE.md) · [工程执行草案](241_AND_MINI_REQUESTS_DRAFT_V1.md)

## 证据地位待选

- **预先登记的确证性复核。** 在正式 B 首次结果读取之前核验并记录接触状态，冻结骨干和输入映射、总体、seed、codec、预算、checkpoint 规则、目标 q 对比、跨骨干及 q 的多重比较、失败规则和判定口径。由用户确认修订，并经该版正式开锁才可评分。最小方案可事前定义为 C1 复核，仍需明确与主线检验的关系。
- **稳健性复核。** 可在 B 前预登记为次要证据。若依据已经看到的同一 B 结果选择骨干、范围或规则，则对该 B 的比较标为探索性。若要重新作确证性检验，另留独立、无接触的测试集。

已知信息为 11 月 14 日路线、B/L/Q 主线工程诊断和已登记的 V0 选择信息，以及本地合成数据检查。当前 `formal_test_unlock=false`，正式 B 的接触状态仍须在任何新版修订冻结时依据主线账本核验。

## 跨数据集另案

候选为 Argoverse 2 和 Waymo Open Motion。先验证能否从源记录识别 ego 并满足 2 秒历史、3 秒未来、坐标锚点、地图和可追溯的录制级身份。Waymo Motion schema 提供 `sdc_track_index`；AV2 Motion Forecasting 的挑战重点是场景中的 scored actors，必须先核对 ego 的定义与连续性。各数据集分别建立 D0/V0/A/B、暴露账本、去重和无重叠窗口、独立冻结 codec、V0 选择与 B 锁，然后再做相同的配对检验。这样得到的是在各自数据集重新拟合 codec 后的跨数据集复现。每新增一个数据集，都需增加一次数据工程和冻结/评估流程，并按每个选定骨干再承担一组训练；实际算量取决于可核验的记录、模型和吞吐。 [AV2 Motion Forecasting 指南](https://argoverse.github.io/user-guide/datasets/motion_forecasting.html) · [Waymo Motion 数据定义](https://github.com/waymo-research/waymo-open-dataset/blob/master/src/waymo_open_dataset/protos/scenario.proto)

Claude 会话提到 IEEE IV 2027。IEEE ITSS 分会和投稿系统公开列出的常规论文截止是 2026 年 11 月 15 日。按 11 月 18 日可核对的日期，排期不能按常规论文窗口仍开放计算。若以其他赛道或会期为目标，需先确认适用的截止日期，再用实际短跑和资源排程倒推范围。 [IEEE ITSS 分会日期](https://ieee-itss-korea.github.io/web/en/events/2027-06-iv-2027/) · [IEEE ITSS 投稿系统](https://its.papercept.net/conferences/scripts/start.pl/)

待用户分别决定最小或完整方案、证据地位，以及是否在 AutoBot-Ego 工程验收后正式纳入 MTR。跨数据集与 PlanTF 许可申请均保留为独立决定。
