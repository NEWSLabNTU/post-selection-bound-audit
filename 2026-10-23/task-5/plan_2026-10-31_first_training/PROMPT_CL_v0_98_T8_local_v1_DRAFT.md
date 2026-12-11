# CL v0.98 T8 本地开发提示（③ 完整版 v1，待批准派发；取代骨架 v0 fdf44313…）

- 依据（优先级从高到低）：RULINGS_2026-11-02_1022_audit_fix.md（aa8e8403…）第 4 条；RULINGS_2026-11-02_0940_v0_revision.md（3dc61337…）；T8_AND_F_ITEMS_MERGED_DRAFT_v3.md；①v1（BATCH_COUNT_AUDIT_v1.md，5ef54e92…）。
- 本提示获批后只授权本地开发与本地列示。不授权入口改动之外的任何扩展，不授权 SSH、等卡、部署、T8 执行。
- **执行前置（开发可先行）：** ②现算完成并登记；训练数据冻结签字。

## 1. 任务
在 rev9 上做最小适配（rev10），使「全量冻结清单、恰好一个 epoch 的 server_test」可配置、可验收；开发 T8 作业工具（沿用 t7 等卡/脱离/另批读取结构）。

## 2. 入口表达（用现有字段，不发明开关）
- 采用现有 segment 机制表达：`segment.max_epochs = 1`；`sample_indices_file` 绑定覆盖全量 N 个样本的索引文件（SHA 绑定）；`compare_checkpoint_epochs = [1]`。
- [已核] rev9 entry_config 第 521 行拒绝 server_test+train，第 524–533 行段流程检查（batch ∈ {1,64,128} 等）：开发时逐条核对这些检查对「batch 128＋全量索引」的实际行为，列出必须放宽/不必改动的每一处并给代码行依据；**在核对完成前不得声称“不改变流程语义”**。
- 必须核对并在报告中给出证据：索引文件与全量采纳数据集的实际映射（逐批覆盖、恰好一次）；加载后步数＝5,515；尾批＝40（以 DataLoader 实际产出为准，5,515 不是配置开关，只是预期值）。
- F-only 字段（first_seed_lineage_sha256、preregistered_recovery_reasons、formal_stage_cap_bytes）在 server_test 配置保持 pending（第 398–401 行契约），声明值与解析值分开记录。
- gpu_allocator_limit_mib＝null：取值依据为 RULINGS_2026-11-02_0940（3dc61337…）F10 条（给出取值的裁定）；模板旧「4,096」来源说明随本轮更新。
- 继续拒绝 formal；不改训练计算路径；CPU 行为不变；rev9→rev10 附 diff、逐行说明、测试与变异检查。

## 3. 配置（固定值）
batch 128；float32_matmul_precision medium；precision 32-true；load_num_workers 0；lr 0.00075 不缩放；accumulate 1；单 GPU；seed 20261006；logger/profiler none；shuffle false；drop_last false；A1 无验证集。输入清单、N、采纳根：一律引用冻结记录与①v1，不另抄。

## 4. 运行与验收（单跑，无故意中断）
- 一次完整 epoch；验收：曝光恰好一次、顺序符合绑定规则、总数＝N（机械比对）；loss 全程有限；checkpoint 保存与谱系完整、恢复状态字段回读核验；预算合规。
- 不做全量双跑；T4–T7 证据保留但不外推为全量确定性证明。

## 5. 测量
启动段/epoch 段/收尾段分段墙钟；每步计时（批次间＝取数和钩子等开销）；nvidia-smi 采样观测峰值＋分配器峰值；VmHWM；checkpoint 大小（含恢复状态）；各日志终字节。

## 6. 预算与上限（执行申请给数）
日志类＝每行字节（T7 实测）× 5,515 ＋ 预留；checkpoint 按含恢复状态实列；单次运行上限按 T7 短窗口观测值（非上界）附安全系数提出；等待 1,800 s 间隔、总时长 86,400 s、SSH 900 s 为候选值；到限语义＝停止等待，不杀进程。

## 7. 卡与边界
只认空闲路径 A；受干扰标记沿用（运行前后查卡＋采样见他人即标；前后空闲不证明中间无人）；不新增常驻监控、不处置他人进程；「启动时空闲」不等于获准连续独占；T8 不做 D2、dev 评分、confirmation 或策略收益分析。

## 8. 交付
rev10 diff 与逐行说明、作业工具、执行申请草稿、读写清单、测试与变异结果、完整 SHA；交付后停。
