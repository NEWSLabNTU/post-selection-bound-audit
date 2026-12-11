# 排序关联审计：最小合成证据追加 v0.1

状态：`DRAFT_NOT_APPROVED`。这是独立候选追加，不修改或覆盖既有候选正文、冻结协议或统计登记；未读取任何 confirmation 收益、oracle、预测、DB，也未访问服务器。

## 范围

固定 seed `20261022`，单进程运行自包含脚本 `run_minimal_checks.py`。检查仅覆盖：midrank/Spearman 与 constant→NA；窗口→recording→vehicle-day 的等权聚合；结构 no-op 与合法 swap 人口；三项预写代数反例；一个正关系和一个纯共同 baseline/机会数关系。未实现或选择复杂跨车辆/日期推断方法。

## 运行后结论填写规则

- 通过语义检查只证明候选代码遵守当前定义，不证明研究主张。
- 三个反例必须保持所有 policy/legal gain `≤H`；有合法动作时，gain 为0的合法 swap 仍进入 uniform PMF，结构 no-op 不进入；`R_swap` 必须是完整 legal set 的精确均值。
- 原始 `rho(H,U)` 若在正关系和共同 baseline/机会数关系中都较高，应如实解释为：raw rank 能检出 held-out association，但不能独自证明 H 有超越基础难度/机会数的独立信息。
- `rho(H,R_swap)`、`rho(H,U−R_swap)` 和固定机会数层内结果只作解释诊断；它们不能自动消除共同损失、极值、难度或机会集耦合。
- 全总体与合法-swap人口必须并列，人口改变不是“稳健性通过”的同一 estimand。

本次探索若只支持 association 而不支持独立信息，不视为整个课题被证伪；它只限制当前可写主张，并为后续依赖方法比较提供可复算起点。

## 固定运行结果

语义与代数断言全部通过。midrank 示例为 `[1,2.5,2.5,4]`；单调增/减 Spearman 分别为 `1/-1`；H 或 U 常量均为 NA。聚合示例按 recording 等权得到日值 `5.0`，而错误的窗口直接平均为 `3.6667`。

三个反例按预写公式复现：第一例 `rho(H,U)=1` 而 D 常量为 NA；第二例 U 常量为 NA 而 `rho(H,D)=1`；第三例两个成员分别为 `rho(H,U)=1` 与 `-1`，证明族平均会掩盖伤害。所有 legal/policy gain 均未超过 H；legal zero 保留在四动作 uniform PMF，结构 no-op 单独返回0。

固定 seed 的正关系中，raw `rho(H,U)=0.9882`，各机会数层内仍为正；纯共同 baseline/机会数关系中 raw `rho(H,U)=0.9569`，但五个固定机会数层内相关在 `-0.3706` 至 `0.1748` 间波动，`rho(H,R_swap)=0.9662`。这支持预定解释：raw rank 可识别 held-out association，却不能单独区分直接可学关系与共同难度/机会数结构；诊断揭示替代解释但不构成独立信息证明。

