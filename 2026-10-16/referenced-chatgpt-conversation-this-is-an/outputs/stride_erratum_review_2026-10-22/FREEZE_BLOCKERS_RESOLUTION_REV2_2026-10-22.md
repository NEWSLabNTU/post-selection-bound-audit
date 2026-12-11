# 第二轮冻结前审阅意见落实记录

日期：2026-10-22（Asia/Shanghai）  
状态：两项均已落实；协议仍是冻结候选，未授权真实writer审计、转换或pilot。

## 1. Shard上界 blocker

接受。写前门禁中的`frozen_upper_bound(next_shard)`不再允许来自pilot最大值或任何经验统计，只接受：

1. `SCHEMA_PROOF`：由冻结schema、最大元素数、dtype、padding、容器/索引上界和压缩最坏情况形成的数学上界；
2. `WRITER_HARD_LIMIT`：在文件extent增长或低层写入发生前拒绝越界请求，并覆盖buffer flush、close-time元数据和文件系统分配粒度，同时约束文件长度与实际分配口径的硬限额。

两类证据都必须有代码/配置SHA256。硬限额的完整额度在开写前纳入预算和staging峰值，并须通过越界对抗测试；只在shard关闭后检查大小不构成防穿透机制。没有合格证明或强制机制即`UNESTIMABLE_STOP`。

## 2. Pilot分层覆盖预检

接受并提前到任何转换之前：

- 从冻结full登记表生成`H_full`；
- 从固定15-recording manifest生成`H_pilot`；
- 机械断言`H_full = H_pilot`；
- 保存逐层recording数、差集、输入文件哈希和检查状态；
- 缺层立即`PILOT_LAYER_COVERAGE_STOP`，不启动ScenarioNet pilot。

Gate F如预先改变某组件的合法分层，则对应writer在pilot前按组件重跑覆盖检查。H5还须在Gate C精确计数后确认每个正计费层/组件都有正计费pilot候选，避免空目标导致的迟发失败。

## 3. 实现验收

参考实现新增：

- pilot/full层集合覆盖验证；
- shard上界类型白名单；
- 上界证据SHA256校验；
- 显式拒绝`PILOT_OBSERVED_MAX`；
- 写前门禁强制接收并验证上界证据。

合成预算规则测试35项、步长/Cap500规则测试16项均通过。测试证明规则实现一致，不替代真实writer的Gate F证据。
