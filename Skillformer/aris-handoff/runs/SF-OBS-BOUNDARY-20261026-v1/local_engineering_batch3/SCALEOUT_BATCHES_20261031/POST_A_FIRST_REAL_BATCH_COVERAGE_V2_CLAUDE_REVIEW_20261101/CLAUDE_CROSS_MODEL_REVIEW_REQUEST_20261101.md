# Claude 跨模型复审请求：A input-only 未来时间戳与链路合成测试 v2

请做一次只读跨模型复审，给出 `PASS` 或 `BLOCK`，并分列 blocking /
non-blocking。请如实记录审查者身份、模型家族和会话是否 fresh。

## 1. 禁止事项

只读本地文件和合成测试证据；不改文件，不连接服务器，不读真实/
mini 数据或数组，不改 policy/tracker/AMENDMENT，不运行真实 A、K、过滤器、
GPU 或模型。复审 PASS 也不授权这些动作。

## 2. 现行用户决定

请读 `aris-handoff/AMENDMENT_REQUEST.md` 末尾两节，特别是
“用户决定补充（2026-11-01）：A input-only 未来时间戳许可的精确定义”。
该决定的 fresh Codex 复审 150 已 `PASS`，回复 SHA-256：
`cf97f934a355e625adde1842095c03818d455f11d9485d1c0546d64a2ec1ba41`。

核心口径：

- 许可只限 A input-only 提取。
- 未来 lidar timestamp 是结构性输入，不要求扰动后全局不变。
- 正常、跨分片一致且不进入被比较 anchor/下一 anchor 历史窗口的 future
  pose timestamp，不得改变成功状态、接受/排除记录、原因或任何产物。
- 跨分片 timestamp 冲突和非整数 timestamp 是两个可整父日志 fail-closed
  的明示例外。
- 未来帧缺 `ego_pose` 行时会因 inner join 从 timeline 消失；必须测试、
  报告并由用户决定，不可自动 PASS。
- 未来坐标、朝向、物体数据和目标仍禁止。

## 3. 必审文件

1. `aris-handoff/tools/test_first_real_a_chain_coverage_v2.py`  
   SHA-256 `86925fc32a4a326d9576450875310bc67133fb35767dd5c4867fb6f2857b27ff`
2. `aris-handoff/tools/test_first_real_a_full_output_invariance_v1.py`  
   SHA-256 `c06c917ea92a857aedfa85576e61c7444f5aecf74536b22397dcf72358d7ee2f`
3. `A_FIRST_REAL_BATCH_COVERAGE_V2_TEST_REPORT_20261101.md`  
   SHA-256 `b8e2845bacf55160dd29bf62b1fe63fba9621faea49c74554fbf8dd625e331bf`

必要的生产依赖：

- `formal_data_extract_v5.py`
  `32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44`
- `formal_nuplan_source_v3.py`
  `8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c`
- `formal_nuplan_sql_v3.py`
  `bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03`
- `formal_time_grid_v3.py`
  `78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538`
- `formal_scaleout_remote_worker_v11.py`
  `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4`
- `proc_io_supervisor_v9.py`
  `16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe`
- `formal_parent_receipt_v3.py`
  `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab`

## 4. 证据

### 4.1 主测试

`A_FIRST_REAL_BATCH_COVERAGE_V2_ATTEMPT2/`：

- exit code `0`，6/6 PASS；
- `stdout.bin`
  `6fe6348884559c0f1d1b1be095d02dd061a577db8a065c54eb41a72d9fd7e8ff`；
- `stderr.bin`
  `c768ee620c660eb807762e849ab38c92b740f7572dbd74d2635b930e1e314662`；
- `capture_metadata.json`
  `52d2662b3ac2232cf5269e26ef79919ad907c8fb1d2596adfa82900b491e240a`。

`ATTEMPT1` 是 WSL 启动层 `E_ACCESSDENIED`，未运行测试，只作历史证据。

### 4.2 完整输出树补测

`A_FIRST_REAL_BATCH_FULL_OUTPUT_INVARIANCE_V1_ATTEMPT1/`：

- exit code `0`，1/1 PASS；
- `stdout.bin`
  `3ba8c611fda1fe5fae27c295c95d5fa4a0798651b229984cca8078dac2e6bae1`；
- `stderr.bin`
  `88b5c025c9c20992d2e5f90c9a760c0089390fda03aed4aa95fc3b1b7847965b`；
- `capture_metadata.json`
  `ce5972dcdd16f955144570895d79263dfd690bbe89a9640f624a0f5d968695aa`。

## 5. 必查问题

1. 不变性测试是否真正把变更限定在选定 anchor 之后、下一 anchor 历史
   窗口之前，且变更 token 不属于其他已接受 anchor/历史窗口？
2. 主测试是否足以支持“正常 future pose timestamp 未改变成功状态、接受/
   排除、原因与产物”，同时没有过度外推到 future lidar timestamp？
3. SQL/行探针是否真正覆盖 `read_inputs` 与 `formal_nuplan_sql_v3`，能否
   证明未来专用 token 没有读取 ego 坐标/朝向、物或目标？
4. 两个 fail-closed 例外是否真正走了生产时间线校验，并被报告正确披露？
5. missing-pose inner join 测试是否真实复现了帧消失？报告是否严格保留为
   待用户决定，没有写成 PASS？
6. `A_future_read=false` 的窄含义、future timestamp 元数据读取和 N2 运行结果
   影响是否均披露完整？
7. 主测试和补测的替身边界是否如实？请特别检查是否有部分测试
   被误写成完整 driver→worker→extractor→receipt 生产链。
8. 如果测试和披露都无 blocking，请仅判定“本地合成覆盖门 PASS”。
   不要将其扩写成真实 A 已授权或 missing-pose 已有决定。

请在结论中单独写明：真实 A 仍受 Claude 复审 verdict 和 missing-pose
用户决定两道门约束。
