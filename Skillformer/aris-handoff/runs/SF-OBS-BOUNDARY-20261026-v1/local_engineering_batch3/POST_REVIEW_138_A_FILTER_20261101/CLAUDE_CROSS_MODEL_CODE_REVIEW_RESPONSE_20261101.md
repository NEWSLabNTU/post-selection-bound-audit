唯一总判定：BLOCK

被审文件：`aris-handoff/tools/formal_a_lidar_filter_v2.py`（SHA `3883a958…0344`）及其测试（`f2dcc72c…253d`）。请求 SHA `2f0555f8…c99d`。请求里固定的 SHA 都已核对，相符。

这个判定只针对 v2 代码。它不授权，也不禁止 A 批次、K 冻结或 Y_A。A 提取不经过这个过滤器。按用户的执行澄清，这个结果要回报用户，不能自动挡住 A 批次。

## 1. BLOCKING

### B1：过滤器算出的 record_id 与真实记录不同，每一条真实候选都会被拒绝

- 过滤器：`formal_a_lidar_filter_v2.py:63-64` 的 `canonical` 没有结尾换行；`:71-72` 的 `identity_record_id` 用它；`:269` 要求 `record_id == identity_record_id(parent, anchor)`。
- 真实记录：`formal_data_boundary_v3.py:37-39` 的 `canonical` 结尾有 `"\n"`。`formal_data_extract_v5.py:50` 用它生成 record_id（经 `formal_data_boundary_v5.py:19,30` 再导出），`formal_data_load_v3.py:44-45` 用它校验。

最小反例（合成身份，只用 `sha256sum` 算）：

| 字节 | SHA-256 |
|---|---|
| `{"anchor_timestamp_us":1700000002000000,"parent_log":"2021.05.24.16.02.47_veh-35"}` | `3776719b…0c47`（过滤器的算法） |
| 同上加 `\n` | `54898d35…91d1`（提取器和加载器的算法） |

后果：`filter_rows` 和 `filter_parent_stream` 都经过 `classify_candidate`，所以第一条真实行就抛 `candidate record_id does not bind its identity`。这是失败关闭，不会错误分类。但过滤器在真实数据上完全不能用，docstring 里的 “K-compatible parent chunks” 现在不成立。

测试抓不到它：`test_formal_a_lidar_filter_v2.py:155` 用被测函数 `subject.identity_record_id` 生成候选的 record_id。这正是必查问题 7 问的情况：期望值来自被测函数。复审 140 和 141 都没有发现。

修复建议：

- `identity_record_id` 使用与提取器相同的字节。优先直接复用 `formal_data_boundary_v3.canonical`，避免两份定义再次分叉；报告和候选索引用的 `canonical` 可以不变。
- 加一个独立测试向量：字面字节加 `\n` 的 SHA，例如上表的 `54898d35…`。
- 加一个测试，用真实的 `validate_input_record` 或其身份规则生成的 ID 走过滤器。

## 2. NON-BLOCKING

### N1：一个重要的匹配假设没有测试（建议随 B1 一起补）

过滤器假设提取器的 anchor 落在探针网格的 150 ms 内，但两边原点定义不同：

- 探针：第一个长度 ≥ 2 秒的段，起点加 2 秒（理想值）。
- 提取器（`formal_data_extract_v3.py:34-47`）：第一个不早于 `frames[0]+2s` 且历史检查通过的**实际帧**。

静态推演：

- 常见情况下偏差约 0–50 ms，匹配成立。
- 如果开头几帧因位姿层面的历史检查失败，整条父日志的 anchor 会有恒定偏移。偏移 ≥ 150 ms 时，这条父日志的全部候选都不匹配，`_nearest_grid` 抛错，**整次过滤中止**。偏移接近 5 秒整数倍时按时间仍能正确匹配。
- 第一段不足 2 秒时，提取器可能比探针早约 75 ms，这时靠近段尾的候选偏差可能超过 150 ms，也会中止。

这些都是失败关闭，不会静默误判，所以不阻塞。但测试只用名义原点（`:153`），没有一个测试调用真实的 `anchors()`。真实频率未知，第一次真实运行可能因为一条父日志中止全部。建议用真实 `anchors()` 和 `sample_grid` 在合成帧上测：规则帧、开头历史失败、第一段短。

### N2：lidar 过滤与完整规则在边界有带宽，尾点解释比已记录的更弱

完整规则允许每个采样点差 < 150 ms（`formal_time_grid_v3.py:23`、`:56`），过滤器要求理想窗口严格在段内（`:130`、`:132`）。所以两种差异都存在：

- 过滤器排除、完整规则可能通过：未来差 0–150 ms 的点，以及历史差约 0–75 ms 的点。
- 过滤器包含、完整规则可能拒绝：位姿层面的问题，以及 `actual_pose_window_overlap`。

这符合用户决定的“lidar 代理”，不是代码缺陷，但决定第 4 条的比较必须分别报告这两个方向。

**这也影响 calib02 的记录。** veh-16 的尾部点离最后一帧 2.9497 秒（`GRID_RECHECK.txt`）。按 `sample_grid` 和 `validate_times`，+3.0 秒这个点选最后一帧，偏差约 50 ms 加上实际 anchor 的偏移，在规则帧的情况下小于 150 ms。也就是说，**这个尾部点很可能通过时间检查**。那么 1 条排除可能是别的点（例如 `actual_pose_window_overlap`），44 条记录也可能不是探针的那 44 个点。这是静态推理，没有读排除文件。

因此：

- calib02 报告和它的 addendum 里“尾点解释合理”都偏强，建议改成“原因未知，尾点解释没有得到代码支持”。Claude 最早写下这个解释，也是 Claude 的错。
- 记录数 + 排除数 = 提取器网格这条关系不受影响。
- 那个 208 字节的排除文件是最便宜的判定证据。是否读取、何时读取，由用户单独决定。

### N3：过滤器没有绑定 A 角色

`build_report` 只检查候选索引自称 `role == "A"`；`timeline_index` 收录全部 489 个父日志，包括 B；`filter_parent_stream` 不看角色。K 入口集成时要绑定冻结的 A 父日志清单。`source_manifest_sha256` 也只检查格式，没有和实际 manifest 比较。目前没有真实调用方，所以不阻塞。

### N4：正式入口未接入

没有候选索引生成器，也没有 K 集成。报告如实写明了这一点。集成要有自己的复审，否则 `formal_k_select_v3.select_k` 的 A 输入依然未过滤。

### N5：请求列出的已知候选，核对后同意是非阻塞

- Windows 无权限时测试直接 `return`（`:373-374`）。日志核对：`symbolic link` 字样 WSL 出现 2 次，Windows 1 次（来自另一个排他输出测试的相同错误文字），与报告一致。建议改成 `skipTest`。
- 写入失败没有故障注入。失败时可能留下不完整的输出文件；退出码非零，没有成功输出，再次运行会被排他创建拒绝，属于失败关闭。

### N6：效率

`classify_candidate`（`:271`）对每条候选都重算整个时间线，量级约 1.7 万条 × 每条父日志数百个网格点 × 段数。估计几十秒，可以接受，按父日志缓存结果更简单。这是估算，没有运行。

## 3. 必查问题的结论

| 问题 | 结论 |
|---|---|
| 1. 复审 140 的三个阻断 | 关闭。原点按探针规则重算（`:137-139`、`:153-155`）；重复身份和重复网格在列表和跨 chunk 都拒绝（`:304-313`、`:319`、`:335`）；metadata 逐项重算，与 `lab_timeline_probe_v2.py:591-628` 一致 |
| 2. nearest、取较早、严格 < 150 ms | 正确（`:244-253`）；整除取两个邻点，排序键先距离后时间 |
| 3. 完整未来网格与提取器尾部网格分开 | 正确。`_lidar_reason` 与探针 `anchor_grid` 等价，尾点、断档、历史不足都给出原因，不会静默收入 |
| 4. 结构上读不到未来 | 成立。只用标准库；文件读取只有 `read_verified`；候选字段被限定为 3 个；stream 只读 3 个身份字段，其余数值原样传递。`iter_input_parents` 的行也没有 target 字段 |
| 5. stream adapter | 空块安全（`features` 跳过，全空时 `require(ids)` 拒绝）；排序由 `features` 决定；重复拒绝；one-shot 先物化，内存与 `iter_input_parents` 已有的同量级。**但 B1 使它在真实行上立刻抛错** |
| 6. CLI | SHA、canonical、路径、排他输出都失败关闭。`main` 捕获了相关异常类型；只检查最后一级路径是否符号链接，在协作操作者假设下足够 |
| 7. 测试独立性 | 网格和 metadata 的参考实现是独立的；**record_id 不独立，就是 B1**。13/13 的日志、退出码和 stdout 哈希都核对过，但它只支持合成结论 |
| 8. 报告诚实性 | 全部保留：数量初步相符、未做逐条比较、K 未接入、只是代理占用、不决定 A 批次。v1 的失败和旧 PASS 证据也保留了。“K-compatible” 的说法要等 B1 修复 |

真实结构核对（只读源码）：`schema`、`contract_id`、`recordings`、`shards`、`metadata_check`、`rule` 字段与 `lab_timeline_probe_v2.py:694-707` 和 `validate_timeline_probe_v2.py` 相符。

## 4. 审查范围与未验证内容

- 只读。按请求没有运行被审代码或测试，没有连接服务器，没有读取真实或 mini 数据或数组，没有改 policy（SHA 仍是 `b3651a45…a76c`），没有发送 API 包。
- 用过 `sha256sum` 算合成字节和核对文件，也用 `grep` 看了保存的测试日志。
- 除这份回复外没有写文件。trace、tracker 和复审记录没有动，由执行者归档。
- 所有结论是静态推理。B1 的依据是源码和上面的合成字节，没有用真实记录验证。N1、N2 的真实频率未知。
- 没有看完整的 `formal_data_store_v5.py`、supervisor 或 worker。

## 5. 审查者身份

- 模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。代码作者是 Codex，这次是 cross-family。
- **会话不是 fresh。** 这个会话写过交接文档和 calib02 报告，并提出了本次过滤方案，所以可能对方案本身有偏向。N2 里的尾点问题就是这个会话早先的错误。
- 按用户规定，阻塞判定由复审者作出，代码作者不改分级。按 ARIS 修复后可重审一次，仍有阻塞就停下来交用户决定。
