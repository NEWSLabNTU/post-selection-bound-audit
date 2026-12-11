# §2.5 最小范围勘误

本文件是独立决定记录，不直接修改冻结的 V1.2 父协议。

§2.5 中约 0.779 TB 的 ScenarioNet 先验只适用于旧的 recording 级 train+development 转换对象，不作为新的 81 帧锚点场景层占用估计。

对于新场景层，对**每个候选步长的最终名单**按既定规则排序：eligible target count、`recording_id` 的 UTF-8 字节序、`actual_anchor_timestamp_us`；然后以 `lo=q*n//4`、`hi=(q+1)*n//4` 划分 Q1–Q4。场景文件字节按登记 pilot 的 Q1–Q4 平均 allocated bytes 估计，另加随锚点增长的索引/manifest 字节，以及一次性的文件 allocation floor、目录和 runtime font cache；完整 development 场景树实测只计一次。所得结果是规划点估计，不是硬上界。

0.90 TB 场景上限和 4 TB 动态空闲空间底线不变。保留的 120-recording 旧标签场景树、工程 trial、smoke 和 Task E pilot 各按已有实测账单独计费，除非未来生命周期决定明确批准复用或删除。

## s* 决定及运行约束

按登记的首个可行值规则，已选择并固定 `s*=2 秒`。依据是 A 的精确目标数和最终名单分层组成、E 配置和原生 writer pilot 核算的 H5 字节，以及共享场景层的分层点估计。无压缩连续布局中，padding 形状和 dtype 决定的数值 tensor 字节是固定项；目标 ID/字符串、HDF5 元数据、文件分配与附属文件开销仍可变化，不能把 H5 总字节称为数学常数。

实际写入以预占、追加申请和空间闸控制。若实测外推表明某层将超预算，暂停新增派发/写入，按既有安全事务机制处理在途任务，保留已发布产物并报告用户决定；不得在运行中改变步长、删除样本或擅自提高限额。

约 1.50 TB 顺序峰值只在 Wayformer 完整 H5 建造前 AutoBot 训练 H5 已另获明确删除批准并完成删除、仅保留 dev H5 时成立。本勘误不授权该删除；若保留 AutoBot 训练 H5，须重算共存峰值并通过启动时 4 TB 动态闸。

本次批准仅为 2 秒步长的选择和记录，不授权正式转换。

