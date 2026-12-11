# A 输入候选 lidar 过滤匹配规则 v3

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：本地集成说明；不授权真实运行、K 计算、K 冻结、A future、B、服务器或 GPU。

本文件继承
`POST_REVIEW_138_A_FILTER_20261101/A_LIDAR_FILTER_MATCHING_RULE_V2.md`
的科学口径、网格、时间线身份、fail-closed 规则和正式逐条比较待办。
v3 只补充 R1--R3 的工程解释，未改变 150 ms 严格阈值；真实匹配若
因偏差中止，必须停下询问用户，不得放宽容差。

## 1. record_id 的确切字节（R3）

`record_id` 不是对普通紧凑 JSON 直接取 SHA-256。唯一允许的身份字节为：

```python
(json.dumps(
    {"parent_log": parent_log, "anchor_timestamp_us": anchor_timestamp_us},
    ensure_ascii=True,
    sort_keys=True,
    allow_nan=False,
    separators=(",", ":"),
) + "\n").encode("utf-8")
```

也就是说：键排序、ASCII 转义、无空格、禁止 NaN，并且末尾**恰好一个
LF (`0a`)**。CRLF、没有换行或两个换行都会产生不同身份，必须拒绝。
这与 `formal_data_boundary_v3.canonical`、提取器和 loader 的身份规则一致。

固定向量：

- `parent_log = 2021.05.24.16.02.47_veh-35`
- `anchor_timestamp_us = 1700000002000000`
- 字节（转义表示）：
  `{"anchor_timestamp_us":1700000002000000,"parent_log":"2021.05.24.16.02.47_veh-35"}\n`
- SHA-256：
  `54898d356d1314b721cce65115f4542d7475451ad3613d6b953bf8f5574b91d1`

过滤报告及候选索引文件本身仍沿用过滤器的紧凑 canonical JSON（文件末尾
不加换行）。身份 canonical 与报告 canonical 是两个明确不同的边界，不能
混用。

## 2. `-I` 启动（R1）

`formal_a_lidar_filter_v4.py` 不修改 `sys.path`。它逐字节校验并加载固定
SHA 的 `formal_data_boundary_v3.py` 和已通过 Claude 限定范围复审的
`formal_a_lidar_filter_v3.py`，因此公开 CLI 可由
`python -I -B <absolute path>/formal_a_lidar_filter_v4.py ...` 启动。
任一依赖字节变化都在解析输入前失败关闭。

## 3. 同帧链路覆盖（R2）

v4 的新增合成回归在同一组合成帧上实际调用：

1. `formal_data_extract_v3.anchors()`；
2. `formal_time_grid_v3.sample_grid()`；
3. v4 继承的 `filter_rows()` / `filter_parent_stream()`。

覆盖规则帧、因历史位姿导致的 origin 偏移（严格失败关闭）、短第一段、
以及理想 anchor 落在大于 150 ms 断档内的 `lidar_anchor_in_gap`。另以
会在访问数值、future 或 target 时立即报错的行对象验证过滤阶段只碰三个
身份字段。

## 4. K 集成边界

本地适配层只允许与冻结 A 父日志集合完全相等的时间线集合，并把候选来源
manifest SHA、过滤工具 SHA、规则文档 SHA 和各 timeline SHA 一起绑定。
它不读取文件或数组，不执行 K。正式 K 入口接线、真实 A anchor/排除记录
读取及 lidar-vs-full 逐条比较仍须各自批准、复审并留存证据；当前包不能
作为 K 已可运行或已冻结的证明。
