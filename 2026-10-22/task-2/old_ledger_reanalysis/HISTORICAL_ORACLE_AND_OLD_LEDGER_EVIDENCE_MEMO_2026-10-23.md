# 历史三组 oracle 与旧账本可复算性备忘（2026-10-23）

**状态：EVIDENCE MEMO / NOT A REGISTRATION / NO NEW MODEL FORWARD**

## 结论

“固定 K 下，换入截断外 agent 相比仅删除同一 outgoing agent 增加多少收益”仍是最值得优先核查的问题；但本机留存账本目前**不能**精确复算用户指定的 oracle 分解。`mode_check_v1` 给出每窗 oracle swap 的 `(o*, i*)` 和 `H_swap`，Q2 给出三 seed 学习策略实际选择的 swap/delete 及其损失；缺的是每个 oracle outgoing `o*` 的 `J_delete(o*)`，以及固定 `o*` 下全部合法 incoming 的 swap 损失。因此不得以两份报告均值相减，也不得用偶然动作重合子集估计 oracle 的 `F=G_swap(o*,i*)-G_del(o*)`。

## 已恢复的设计与旧结果

- 2026-10-17 历史设计确有三对：`G_swap(full) ↔ P_swap-S0`、搜索次数匹配的 `G_swap-G_delete ↔ P_swap-P_delete`、`G_delete(full) ↔ P_delete-S0`；要求统一预登记搜索预算 `M*`。本机材料只恢复了原则，未恢复 `M*` 的精确抽样顺序、随机种子与动作采样算法，故不能称搜索匹配已可执行。后来的 A/B 登记将其降级/替换，若恢复为确认性问题仍需正式修订。
- 旧 Q2 人口仅为 dev80 mini：SF `474/994`、WF `459/994` 个 `N>K` 窗口；不是新 AutoBot/Wayformer 或 full-nuPlan 的机会率。删除动作是移除 `o` 后直接传 `K-1` 个原始 rank（不补零、不移入候选）；Q2 真实接口已做 tuple identity 校验，但新模型链对 `K-1` 的兼容性未验证。完整离线 delete oracle 标签需要 `S0 + K` 次前向；已选部署动作才是每窗一次预测器前向。
- 旧 Q2 recording-equal Top-1 ADE 的 `P_swap/oracle_swap` 比例：SF `-0.0032`（约 `-0.3%`，oracle `112.931 mm`），WF `0.0897`（约 `9.0%`，oracle `143.209 mm`）。这些是旧 SF/WF、旧 mini、旧策略训练的结果，不可外推新模型成功概率。
- 旧三组设计的实现状态不对称：`P_swap/P_del` 的 OOF 动作、三 seed 真实损失和 `K-1` 删除执行可定位；full swap oracle 身份可定位；但 full delete oracle 的逐动作账本、搜索匹配 `M*` 实现和同-outgoing 配对账本未随本机结果保存。

## 本机账本覆盖审计（实际运行）

审计脚本只读连接 `mode_check_v1/tables/oracle_{SF,WF}.csv`、Q2 `actions.json` 与 `formal.csv`。全部 oracle SID 均能与 Q2 人口连接：SF 474、WF 459；Q2 策略损失行也完整（SF 2,844，WF 2,754）。但动作重合只是偶然：三 seed 中，P_del outgoing 恰等于 oracle `o*` 的行仅 SF `139/1422`、WF `112/1377`；P_swap 完整动作恰等于 oracle `(o*,i*)` 仅 SF `20/1422`、WF `27/1377`。该子集由学习策略选择机制决定，不能代表 oracle 窗口，故未计算其均值/分布。

请求的三项输出因此为：oracle `H/G_del/F` **不可识别**；固定 `o*` 的均匀 incoming `F` **不可识别**（random 表只有动作身份、没有对应 delete 与完整 swap 损失）；可部署历史策略的同门控 `F` 也**不可识别**（P_swap 与 P_del 是独立策略门和动作，不能强配对）。状态记录为 `BLOCKED_MISSING_PAIRED_ACTION_LEDGER`，不是统计不显著，也不是方向被证伪。

## Q1 与时间迁移的边界

限定本机目录未找到 `composition_run_v3` 的原始 Q1 逐动作账本/正式报告；`Q2_core_lock.md` 只证明 Q1 在写入时尚未被接受。因而“严格匹配覆盖约 37%”“matched donor 接近场景内候选”“Gate F 停止原因”等旧摘要，本轮均不能升级为已复核全量结论；需原报告和清单 hash 才能引用。

若以后评估 `t` 的动作在 `t+0.5/1.0s` 的回放，当前 `[-2,+6]`、10 Hz、81 帧只够移动 anchor 后的历史与截短未来；保持完整 `+6s` future 分别还需源侧追加 `5/10` 帧（总 86/91 帧）。动作必须以稳定 agent token 保存，并在新时点重新判定 presence、inside/outside membership 与合法性；不能沿用旧 rank 静默重映射。该候选本轮未执行。

## 可核查证据

- `Q2_core_lock.md` SHA256 `6fba36332c3dcc08807c0745d686f108320c820901650e5d1f2c3d489d6e200b`。
- `Q2_RESULTS_REPORT.md` SHA256 `49a559fa510a984986f41928f2bf3c86c3c8f38498338fe58c3519019bcfd485`，表 5.3 给出上述 realization/headroom。
- `mode_check_v1_report.md` SHA256 `cce9cb4834174d5a1668f0572ad90fa8353f85e080a2ca91bb1fc48520c7fc11`。
- `actions.json` SHA256 `10ae25cc80760d54aeb4e65cf0bee5dedfb1cc0d463faccfb89a461209321126`；`formal.csv` SHA256 `6df3d6d693df064e06406da2692eea89b32b53bda24931088e435d736df03d37`。
- 本轮机器可读审计：`OLD_LEDGER_PAIRABILITY_AUDIT.json`；脚本：`audit_old_ledger_pairability.py`。
