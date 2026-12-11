# A input-only 未来时间戳与链路覆盖合成测试报告

## 1. 结论与门禁

- 现行决定文本已经 fresh Codex 重审 150 判定 `PASS`，0 blocking；该
  PASS 只解锁本地合成测试。
- 主测试 6/6 PASS；补充的完整 A 输出树逐字节比较 1/1 PASS。
- 本报告不是对真实 A 的授权，不是工具已可用、服务器可运行或科学
  结论。Claude 跨模型复审尚未进行，真实 A 仍锁定。
- 未来帧缺 `ego_pose` 行的 inner join 路径已在合成 SQLite 中复现：
  对应 lidar 帧从 timeline 消失。这只是事实观察，不是自动 PASS；需用户
  决定处置方式。

## 2. 决定文本复审

- 请求：
  `POST_REVIEW_149_A_TIMESTAMP_DECISION_CLARIFICATION_20261101/A_TIMESTAMP_DECISION_FRESH_CODEX_REREVIEW_REQUEST_20261101.md`
  。
- 请求 SHA-256：
  `d90497f8796ef1f8005707266c24a12765b9e725bf0841515ae3e130eae41afa`。
- reviewer：fresh Codex 原生子审查者，请求模型 `gpt-6-astra/xhigh`；
  served model 未返回。审查对象来自 Claude 起草后的用户决定，项目口径
  记为 cross-model decision-text review。
- 回复 SHA-256：
  `cf97f934a355e625adde1842095c03818d455f11d9485d1c0546d64a2ec1ba41`。
- verdict：`PASS`，0 blocking，3 non-blocking。

## 3. 主测试：真实 A extractor 、SQL 探针和分层链路覆盖

### 3.1 文件与环境

- 测试：`aris-handoff/tools/test_first_real_a_chain_coverage_v2.py`
  。SHA-256：
  `86925fc32a4a326d9576450875310bc67133fb35767dd5c4867fb6f2857b27ff`。
- 有效证据：`A_FIRST_REAL_BATCH_COVERAGE_V2_ATTEMPT2/`。
- WSL 解释器：
  `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python `3.9.25`。
- exit code：`0`；6/6 PASS；耗时 `4.271 s`。
- stdout SHA-256：
  `6fe6348884559c0f1d1b1be095d02dd061a577db8a065c54eb41a72d9fd7e8ff`。
- stderr SHA-256：
  `c768ee620c660eb807762e849ab38c92b740f7572dbd74d2635b930e1e314662`。
- capture metadata SHA-256：
  `52d2662b3ac2232cf5269e26ef79919ad907c8fb1d2596adfa82900b491e240a`。
- `ATTEMPT1` 只在 WSL 启动层受 `Wsl/E_ACCESSDENIED` 拦截，没有运行测试，
  原样保留为不可判定历史，不冒充证据。

### 3.2 结果

1. **正常未来 pose timestamp 的限定不变性：PASS**
   - 走真实 `formal_data_extract_v5._parent_worker` 的 A 路径。
   - 选定 anchor 为 `3,000,000 us`，下一 anchor 为 `8,000,000 us`；明确
     排除下一 anchor 从 `6,000,000 us` 开始的历史窗口。
   - 只修改两者之间、且不属于任何已接受 anchor/历史 token 的 59 个
     pose timestamp，每个 `+17,000 us`。
   - 成功状态、接受/排除记录、原因、record identity、计数及该父日志
     的所有字节一致。

2. **读取探针：PASS**
   - 探针记录真实 `formal_nuplan_sql_v3` 执行的每条 SQL、参数和返回行。
   - timeline 读取未来 `lidar_pc.timestamp` 和 `ego_pose.timestamp` 元数据；这一点
     必须在方法中披露，不写成“未来时间戳没有影响”。
   - 未来专用 token 没有被用于查询 ego pose 坐标/朝向或 `lidar_box`
     物体数据；没有 target/future-target SQL。
   - `A_future_read=false` 只表示“未读未来坐标、朝向、物体数据和目标”，
     不表示未读未来时间戳元数据。

3. **两个明示完整性例外：均按预期 fail-closed**
   - 跨分片重复帧 pose timestamp 冲突可中止整个父日志。
   - 非整数 timestamp 检查可中止整个父日志。
   - 两者均不被概括为“未来值完全不影响运行”。

4. **未来 pose 缺行：已观察，待用户决定**
   - 合成 timeline 输入 3 个 lidar 帧，中间帧没有匹配的 `ego_pose` 行。
   - inner join 输出 2 帧，该 lidar 帧从 timeline 消失。
   - 测试只固定事实与机制，状态是
     `OBSERVED_REQUIRES_USER_DECISION_NOT_AUTOMATIC_PASS`。

5. **链路覆盖边界**
   - 真实 extractor A 路径和真实 worker/supervisor/receipt A 路径均已运行。
   - worker/supervisor/receipt 测试使用显式合成 extractor stub；因此这不是
     一条真实 driver→worker→extractor→receipt 生产链。
   - 没有用部分测试冒充完整链。

## 4. 补充测试：完整 A 输出树逐字节不变性

- 测试：`aris-handoff/tools/test_first_real_a_full_output_invariance_v1.py`，
  SHA-256
  `c06c917ea92a857aedfa85576e61c7444f5aecf74536b22397dcf72358d7ee2f`。
- 证据：`A_FIRST_REAL_BATCH_FULL_OUTPUT_INVARIANCE_V1_ATTEMPT1/`。
- exit code `0`；1/1 PASS；耗时 `4.352 s`。
- stdout SHA-256：
  `3ba8c611fda1fe5fae27c295c95d5fa4a0798651b229984cca8078dac2e6bae1`。
- stderr SHA-256：
  `88b5c025c9c20992d2e5f90c9a760c0089390fda03aed4aa95fc3b1b7847965b`。
- capture metadata SHA-256：
  `ce5972dcdd16f955144570895d79263dfd690bbe89a9640f624a0f5d968695aa`。
- 在同一控制输入下修改同样隔离的 59 个 future pose timestamp，基线与变更
  后输出树均有 28 个文件，相对路径与每个文件字节全部一致；范围
  包括 `.npy`、exclusions、`inputs_manifest.json` 和 `summary.json`。
- **限定**：测试走真实 `formal_data_extract_v5.run`，但显式将 `_parent_worker`
  替换为合成测试的 `v4_worker`。所以它补强的是“完整 role-level 输出
  树比较”，不是生产 parent worker 或完整运行链的替代证据。

## 5. 方法披露和仍未关闭的事项

1. A input-only 的 timeline 会读未来 `lidar_pc.timestamp` 与
   `ego_pose.timestamp` 元数据。
2. 未来 lidar timestamp 是 timeline/anchor 的结构性输入，可以影响其他
   anchor 是否存在；本测试不要求它扰动后全局不变。
3. 跨分片冲突和非整数检查是明示的整父日志 fail-closed 例外。
4. 未来 pose 缺行会被 inner join 删去；用户尚未决定该路径是否可接受。
5. K 占用仍可使用已存 lidar timeline 过滤；K 冻结后 A 仍须按完整时间
   规则再筛一次。本测试没有完成这两个正式步骤。
6. 本地测试没有连接服务器、读真实/mini 数据、改实现、运行 GPU、
   过滤器、K 或模型。

## 6. 等待的两道门

1. Claude 对本测试和披露做一次跨模型复审，必须 `PASS` 且无
   blocking。
2. 用户对“未来 lidar 帧缺 `ego_pose` 行时从 timeline 消失”的路径作明确
   决定。

两道门均关闭前，不准备或运行真实 A 批次。
