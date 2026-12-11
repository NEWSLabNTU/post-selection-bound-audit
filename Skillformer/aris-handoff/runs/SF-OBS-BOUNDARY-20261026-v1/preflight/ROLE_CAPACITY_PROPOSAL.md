# D0/V0/A/B 候选容量与分配提案

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`PROPOSAL_ONLY / NOT_FROZEN`。日期：2026-10-26。

本报告只使用登记 CSV 中的 `recording_id / vehicle_day / archive / city / split` 字段和本线历史暴露账本。没有打开 DB、没有读取轨迹或标签、没有使用 confirmation/sealed20、没有写服务器。

## 容量结论

- 原登记池：train 564 条 / 139 个 vehicle-day；development 146 条 / 40 个 vehicle-day，二者 recording 和 vehicle-day 都零交叉。
- 最低合同要求只按 recording 排除历史 100 条后，train 剩 464 条；正式 B 还需排除工程暴露 17 条，因此未观察 B 的直接候选上限为 447 条 train recording。
- 为降低同日相关和“只删暴露 recording、保留同日邻近 recording”的风险，推荐把含任一已知 117 条 B 排除项的整个 train vehicle-day 暂时移出正式四角色。
- 再暂时隔离来源命名空间 `test` 后，得到的 train-side **排除已知暴露后的候选池**为 **356 条 recording / 94 个 vehicle-day**：Boston 84、Las Vegas 88、Pittsburgh 84、Singapore 100。完整历史 provenance 仍未证明，因此不能称为“干净集”。
- development 同样隔离 `test` 后为 **133 条 / 36 个 vehicle-day**。若以后明确放行该命名空间，则可恢复为 146 条 / 40 个 vehicle-day。

## 推荐角色框架

1. `V0` 优先沿用现有 development 蓄水池，但只把它当调参/选择集，不称为独立证据；当前候选 133 条 / 36 日。
2. `D0 / A / B` 从 356 条 / 94 日的 train-side 蓄水池中按**整 vehicle-day**分配，城市分层；任何一天只能进入一个角色。
3. 排序键建议冻结为 `SHA256("SF-OBS-BOUNDARY-20261026-v1|role-split-v1|" + canonical_vehicle_day)`，再按城市内固定目标做 largest-remainder 分配。不得使用轨迹、标签、B 误差或 solver 成功率决定分配。
4. D0/A/B 的最终比例现在不冻结。它应由两项测试前证据决定：D0/V0 的可训练吞吐预算，以及只读 X/anchor/mask 预检得到的 A cell 最低占用和 B 精度下界。没有这些证据就拍一个 60/20/20 比例，会把计算与统计约束伪装成确定事实。
5. confirmation 243 条与 sealed20 20 条不进入任何训练、调参、校准或本线 B；原始归档也不新增解压。

## 为什么还不是 S1

这只是容量与确定性分配算法提案，没有 `scene/anchor/window/unit/frame` 公共记录，也没有实际 D0/V0/A/B manifest。技术上的下一门是一项受控的只读 DB schema 与 X-only 可用性预检，用于确认 anchor、窗口、mask、记录数和 cell 占用所需字段；但服务器和数据同时服务另一条主线，因此该步骤当前**未获执行许可**。必须先向用户说明具体文件、查询、I/O 上限、是否可能生成 map/cache 以及输出位置，获得明确同意后才执行。它不得读取 future/label，不得接触 confirmation/sealed20，也不是 GPU 训练。
