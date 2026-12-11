# Gate S 预算语义勘误 v0.1（已批准，仅限本 pilot）

批准日期：2026-10-22。批准范围：固定 15-recording ScenarioNet pilot。

执行采用 120,000,000,000 字节逻辑写入硬限；126,000,000,000 字节 writer 实际占用
观测停止阈值；4,294,967,296 字节 nonwriter runtime 观测停止阈值；4 TB 空闲检查点低水位。
后两项是保守工程止损，不是 ext4 最坏情况证明或物理写前 fail-closed。

名单、顺序、stride、`H_full=H_pilot`、split×city 十层预算和其他科学规则不变。任一
recording 失败即停止整个 run，保留现场；不得跳过、替换或自动删除。此批准不覆盖全量转换、
HDF5、confirmation、sealed20、GPU 或训练，也不把旧 strict Gate F 标为 PASS。
