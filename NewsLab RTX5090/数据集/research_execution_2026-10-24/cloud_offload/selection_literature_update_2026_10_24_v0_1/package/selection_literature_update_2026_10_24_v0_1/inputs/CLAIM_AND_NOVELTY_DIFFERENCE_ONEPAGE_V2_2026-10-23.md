# 主张与新颖性差异 V2：同 outgoing 的删除—补入效用分解

**DRAFT_NOT_APPROVED / NOT FROZEN / 2026-10-23**

## 首选研究问题

在冻结预测器、固定输入预算 `K`、限定已登记 history-only 策略及训练预算下，**检索截断外 agent 并换入，是否比只过滤当前输入值得实施？** 对每个合法 swap `(o,i)`，以同一窗口、同一 outgoing `o` 定义：

- 总部署收益 `U(o,i)=J0-Jswap(o,i)`；
- 补入增量 `F(o,i)=Jdel(o)-Jswap(o,i)`；
- 检索定向优势：`F(o,i)` 减去固定同一 `o` 时、对全部合法 incoming 均匀精确平均的 `F(o,I)`。

三量必须同时报告。`F>0` 但 `U<0` 只说明补入修复了一次本来更坏的删除，动作仍不宜部署；正的检索定向优势也不保证总收益为正。独立、同预算充分训练的 `P_del` 负责回答实际历史策略能否有效过滤，swap 策略则回答能否进一步选对 incoming；oracle 分解只是机会结构与机制背景，不是可部署表现。当前先评估既有登记策略，不自动把 `F` 改成新的训练目标。

“删后补”是固定预算下最自然且可审计的参照，不是唯一物理机制。该代数分解不能证明纯信息效应或现实因果：删除会改变输入数量、槽位与模型响应，补入也可能同时改变交互表征。相应诊断应保留这些限制，不能把 exact oracle 称为无 hindsight。

## 与最近工作的准确差异

- **Snapshot**（Uhlemann, Zhou, Mohr, Lienkamp，[原文](https://arxiv.org/html/2409.01971)）：§3.3 固定 7 个邻居，并以 nearest 对照 collision-risk（TTCA/DCA/bearing），明确可选择较远但快速接近者；§4.3 Table 3 报告风险选择优于 L2，§5.2讨论成本。因此“固定 K 下检索外部 agent 有用”本身不是首次。
- **ASPILin**（[原文 v5](https://arxiv.org/html/2405.13152v5)）：§III-B 选择至多 4 个 lane-related agents，Table III 对比 four-closest；相关性而非纯距离的邻居选择已有先例。
- **Selective Social-Interaction**（Urano et al.，[PDF](https://arxiv.org/pdf/2506.18291)）：已有逐人单删除 oracle 与 learned-policy gap，但不是固定 K 下对同一 outgoing 的“仅删除 vs 截断外补入”效用分解。
- **Super Agents and Confounders**（Jost et al.，[本次可读 PDF](https://arxiv.org/pdf/2604.03463)）：已有 post-hoc 近似 Shapley、变长子集/insertion、多 seed 与随机 attribution-agreement 对照；仍不是同动作门、同 outgoing 的部署效用比较。

因此本研究不主张“首次选择邻居”“首次发现 oracle—策略 gap”。最可辩护的差异是：把外部检索相对过滤的增量，放进同一动作支持、局部完整账本、可部署策略与独立确认的审计链，直接回答检索成本是否值得。

## 证据状态与唯一下一步

优先级固定为：**旧 paired ledger 复算第一，Q1 donor/跨场景有效性复核第二；temporal oracle transfer 不进关键路径**。后者有未来标签窗口重叠与动作合法性流失，不能证明 history-only 可学性。

本机已核实旧 dev80 mini：SF/WF 的 swap oracle headroom 为 `112.931/143.209 mm`，旧 `P_swap/oracle_swap` recording-equal 比例约 `-0.3%/9.0%`；它们不是新 AutoBot/Wayformer 结果或成功概率。现存本机文件缺少 oracle outgoing `o*` 的 `Jdel(o*)` 及固定 `o*` 的完整 incoming 损失，故 **尚未验证 `F≈0` 或任何 F 分布**。当前唯一下一步是按 `MINIMAL_LEDGER_RETRIEVAL_CHECKLIST_2026-10-23.md` 取回旧 `/root/autodl-tmp/h_run_v1` 与 `data_size_learning_curve_v1` 的完整 paired action-loss ledger，再做无新前向复算。

本页只更新研究主张候选；不修改冻结协议，不冻结 7b 统计 family，不授权训练、服务器连接或新实验。
