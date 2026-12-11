# K 与 A lidar 过滤集成设计 v1

状态：本地准备；不运行 K、不冻结 K、不读取真实/mini 数据或数组，也不
授权服务器、A future 或 B。

## 1. 本包完成的接口

`formal_k_a_filter_integration_v1.py` 是纯 metadata adapter。未来 K 入口在
打开任何 A 数值数组之前，应由自身门禁完成文件 SHA 核验，再把以下已解析
信息交给 adapter：

- A inputs manifest 的实际 SHA；
- 冻结 run03 的完整 A 父日志列表；
- 已逐文件 SHA 核验的 timeline payload 与观察到的 SHA；
- `formal_a_lidar_filter_v4.py` 和匹配规则文档的实际 SHA。

adapter 要求请求中的 A 父日志与冻结 A 集合完全相等、timeline 覆盖集合
也完全相等，且 source manifest/tool/rule/timeline SHA 全部匹配。这样关闭了
Claude 初审指出的“时间线可混入 B、source_manifest 只验格式”的集成缺口。

实际 A parent stream 再经过 `filtered_a_parent_stream()`：表外父日志、重复
父日志或漏掉任一冻结 A 父日志均失败关闭；过滤器只检查
`record_id/parent_log/anchor_timestamp_us`，保留原始合格行对象给现有 K
特征路径。合成 poison 测试证明此层访问 agents、matrix、future 或 target
会立即失败，而当前实现未访问。

## 2. R1--R3

- R1：v4 用固定 SHA 加载 v3 与身份 canonicalizer，不修改 `sys.path`；完整
  CLI 已在 `python -I -B` 下用合成文件跑通。
- R2：规则帧、origin 偏移、短第一段和 `lidar_anchor_in_gap` 都从同一组
  合成帧依次走真实 `anchors()`、`sample_grid()` 和过滤器。
- R3：身份字节必须是紧凑、排序 canonical JSON 加恰好一个 LF；固定向量
  和普通报告 JSON 的无换行口径见 matching rule v3。

## 3. 未接线的生产边界

本包刻意不改已复审的 `formal_k_boundary_v4.py`、`formal_k_run_v4.py` 或
execution policy。以下事项仍是正式 K 的阻断条件，而不是本包暗含的权限：

1. 把 adapter 及 v4 工具/规则/timeline 控制项加入新的 K boundary/run
   版本，绑定全部工具 SHA，并做独立跨模型代码复审；
2. 另批读取服务器上的 A anchor 与排除记录，完成用户要求的正式逐条
   lidar-vs-full 比较；现有数量回执只能称数量初步相符；
3. 对每个被排除 record_id 和原因形成可验收审计产物，再让 K selection
   只消费过滤后的 A 行；
4. 真实运行前绑定完整 D0/A manifests、时间线、冻结父日志、任务时限和
   输出上限，并逐项获得用户批准；
5. K 选择输出仍只是 `SELECTED_PENDING_USER_FREEZE`，不得自动改预注册或
   宣称 actual K 已冻结。

因此当前结论是“集成接口和合成边界已准备送审”，不是“正式 K 已可运行”。
