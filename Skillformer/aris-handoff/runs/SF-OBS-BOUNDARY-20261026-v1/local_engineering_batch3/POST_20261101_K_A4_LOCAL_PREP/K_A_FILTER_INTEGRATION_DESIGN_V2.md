# K 与 A lidar 过滤集成设计 v2

状态：`LOCAL_SYNTHETIC_PASS / PENDING_CLAUDE_REREVIEW / K_LOCKED`。v1 原样保留。

## 1. 完整时间线文件的选择顺序

真实固定 SHA 的四份 timeline probe 文件合计含 489 个父日志，不是只含 A。v1
要求 payload 集合恰好等于冻结 A，因而会拒绝真实文件；且在集合比较前会验证其他
角色记录。v2 改为以下固定顺序：

1. 调用方先核对每份**完整原文件**的 SHA；spec 绑定观察到的 SHA 列表；
2. adapter 只查看每条原始记录的 `recording_id`；
3. 只有 `recording_id` 属于冻结 A 父日志全集的记录才进入 selected payload；
4. B、D0/V0、排除角色、未知或不可识别记录均跳过，不验证 body，也不保留；
5. 选择完成后才把 selected A payload 交给真实 `timeline_index()`；
6. 缺任一冻结 A、或同一冻结 A 在完整文件中重复，均失败关闭。

adapter 的 provenance 必须报告 selected A 数、逐源选择数、跳过数，并固定
`non_a_records_retained=0`。原文件 SHA 仍绑定完整文件，不以选择后的 payload SHA
替代。

## 2. 合成测试

`test_formal_k_a_filter_integration_v2.py` 的完整文件夹具同时包含：

- 一条合法冻结 A；
- 带 poison body 的 B；
- 带 poison body 的 D0；
- 一条不可识别记录。

任何对非 A body 的读取都会立即抛错。正向测试确认只保留 A；负例覆盖跨文件重复
A、缺 A、选中 A 结构异常和原文件 SHA 不符。Windows 与 WSL 均为 6/6 PASS。

整个 K/A4 捕获包的最终 `LOCAL_SYNTHETIC_TEST_ATTEMPT5` 为 8 个测试/平台组合全部
退出 0。`ATTEMPT4` 因证据捕获器根路径计算错误在 SHA 阶段失败，原目录和 v4
捕获器保留，没有被写成测试 PASS。

## 3. 仍锁定的生产边界

本轮没有运行或冻结 K。正式 K 入口仍须：

- 用固定 SHA 加载 adapter/filter/rule/full timeline/source manifest；
- 另批完成服务器 A anchor/排除记录的逐条比较；
- K 冻结前另批统计真实缺 `ego_pose` 行数，非 0 时逐项列出并询问用户；
- 只消费过滤后的冻结 A 行，再按已决定的 parent-cell ARI 口径选择 K；
- 处理普通 import 在 `-I` 入口下的装载边界，并做独立跨模型集成复审。

A4 计划门禁与过滤器 v4 在复审 153 中没有 blocking，本轮未改其科学逻辑。重审
PASS 也不等于 actual K 可运行、K 已冻结或 A4 获批。
