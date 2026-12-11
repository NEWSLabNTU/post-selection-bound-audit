# 第一个真实 A 批次：现有链路测试覆盖门槛

## 1. 状态与边界

- 目标父日志：A `2021.05.24.16.02.47_veh-35`。
- 结论：`BLOCKED_SEVERE_A_FUTURE_POSE_TIMESTAMP_READ_AND_COVERAGE_GAP`。
- 第一项原因（严重）：静态代码确认，A 进入真实 extractor 时会先由 `NuPlanInputs.timeline()` 对父日志全部帧执行 `lidar_pc JOIN ego_pose`，并读取每帧的 `ep.timestamp`。对任一非末尾 anchor，这包含其未来帧的**位姿时间戳元数据**。虽然 A 不构造 `NuPlanTargets`、不读取未来位姿坐标/朝向或 xy target，但这仍直接违背已采纳决定“`A_future_read=false` 不变，不提前读 A 的未来或未来位姿时间戳”的字面要求。按用户要求，此证据按严重问题立即停止。
- 第二项原因（覆盖）：现有证据覆盖了 A 通路的若干真实组件，但没有覆盖一次由真实 driver 发起、经真实 worker 调用真实 extractor、再由真实 receipt 验收的完整 A 合成链；现有 driver 的 A 测试也只到计划校验和 argv 构造，没有进入 `driver.run` 的 A 账本状态转换和子进程路径。
- 因此不继续创建真实 A 账本、批次目录、资源估算、请求文档或服务器控制文件。
- 本次仅静态读取本地代码和既有落盘测试证据；没有运行测试、连接服务器、读取真实数据或 mini、打开数组、修改 policy、安装或使用 GPU。

## 2. 严重实现事实：A 会预读未来帧的 pose timestamp

1. `formal_data_extract_v5.extract_parent()` 对所有角色先执行 `frames = inputs.timeline(parent)`，然后才按 anchor 取历史；A 仅跳过的是后续 `future = sample_grid(...)` 和 `targets.read_targets(...)`。
2. 生产 `formal_nuplan_source_v3.NuPlanInputs.timeline()` 对父日志的每个 DB 分片执行：
   `SELECT lp.timestamp, ep.timestamp, hex(lp.token) FROM lidar_pc lp JOIN ego_pose ep ON lp.ego_pose_token=ep.token ORDER BY ...`。
3. 返回的每一帧都包含 `pose_timestamp_us`。因为查询一次读取整条父日志，某个 anchor 之后帧的 `ep.timestamp` 已经被读入内存；这就是该 anchor 的未来位姿时间戳元数据。
4. 代码同时确认范围没有被夸大：A 不可构造 `NuPlanTargets`；未来位姿坐标/朝向只在 `NuPlanTargets.read_targets()` 中通过 `get_ego_state_for_lidarpc_token_from_db` 读取，A 不走该函数；xy target 也不生成。
5. 但已采纳决定在 `AMENDMENT_REQUEST.md:276` 明确同时禁止“未来”和“未来位姿时间戳”。所以仅仅没有坐标/target 并不足以通过现有决定。
6. 截至本报告，没有真实 A 批次被创建或执行，因此这是**运行前发现的实现违约风险**，不是已经发生的真实 A 数据读取事件。

## 3. 覆盖矩阵

| 环节 | role A 的真实代码覆盖 | 替身或限制 | 现有证据与判断 |
|---|---|---|---|
| builder 与 A 账本 genesis | **有，限临时合成目录。** `formal_scaleout_batch_builder_v2.new_role_ledger`/`formal_extraction_ledger_v2` 为各角色（含 A）建立临时完整角色账本；builder 为 A 生成 `targets=false`；真实 driver 的 `validate_plan` 和 `build_worker_argv` 对 A 运行。 | 没有创建本项目的持久 A 账本；没有进入 driver 的运行循环或账本转换。 | `test_formal_scaleout_batch_builder_v2.py:128–168`；`REVIEW_V4/TEST_OUTPUT.txt:248–258,615–625` 为 PASS（Windows 的 POSIX gate 一次 skip，WSL 对应项 PASS）。 |
| driver v11 | **部分。** A 的计划验证、限额和 worker argv 构造用真实 driver 函数跑过。 | `test_formal_scaleout_driver_v11.py` 的运行夹具是 D0；没有 A 的 `driver.run`、首次 A 账本 `NOT_STARTED→RUNNING→ENGINEERING_ACCEPTED/FAILED`、Windows SSH 子进程或高负载拒绝整链测试。 | builder 测试只调用 `validate_plan`/`build_worker_argv`；当前 driver v11 专用测试中没有 role A 测试向量。 |
| worker v11 | **有，限替身提取器。** 真实 `formal_scaleout_remote_worker_v11.run`、真实包装链、真实 supervisor 和真实 receipt 以 role A 跑过。 | extractor 是生成合成数组/manifest/summary 的 stand-in；stat/map 报告为合成夹具；没有调用真实 extractor v5。 | `test_formal_scaleout_worker_v11_real_receipt.py:1–5,95–155`；`REVIEW_V4/TEST_OUTPUT.txt:506` PASS。 |
| extractor v5 | **有，限合成输入。** 真实 `formal_data_extract_v5.run` 和真实 `_parent_worker` 以 role A 跑过；合成 SQLite/nuPlan adapter；A 的 `target_factory` 是“一调用即报错”的 `bomb`，测试成功说明该夹具中没有调用未来目标读取；真实 store 结果没有 `targets` 目录。 | 不在真实 worker 子进程内；nuPlan processor/modules 和输入是合成适配；没有真实 DB/GPKG。A 的真实 extractor summary 尚未与真实 receipt 在同一测试里绑定验收。 | `test_formal_scaleup_v5.py:50–69,239–275`；当前 extractor/test SHA 与 2026-10-29 报告一致；`SCALEUP_v5_test_20261029_162129/wsl_test.log:1` PASS。 |
| receipt v3 | **有。** 真实 receipt 接受只有 inputs 的 A 产物，并拒绝带 `targets_manifest_sha256` 的 A summary；断言 receipt manifests 只有 `inputs`。 | 被验收的 A 产物由 stand-in extractor 写出，不是 extractor v5 的实际输出。 | `test_formal_scaleout_worker_v11_real_receipt.py:144–166`；`REVIEW_V4/TEST_OUTPUT.txt:506` PASS。 |
| 完整 driver→worker→extractor→receipt A 链 | **没有。** | 现有测试分别在 driver 后、worker 的 extractor 前、或 extractor 的 worker 外断开；没有一个测试把四段真实代码和首次 A 账本状态转换串起来。 | 这是本次停止门槛。 |

## 4. 用户指定验收条件的现有证据强度

- `A_future_read=false` 与 `future_validity=UNCHECKED_A_INPUT_ONLY`：真实 receipt 能验收这些字段，但字段由 stand-in extractor 写出；生产 extractor 也会写 `A_future_read=false`。在当前严格决定口径下，该布尔值不能证明“没有读未来位姿时间戳”，因为 timeline 已预读整条父日志的 `ep.timestamp`；若不修代码，字段语义会过强。
- 没有 `targets` 目录和 `targets_manifest.json`：真实 extractor v5 的 A 合成测试确认没有 `targets` 目录；真实 receipt 的独立 A 测试确认 manifest 集合只有 inputs。两项尚未在同一次完整链中同时验证。
- `records + exclusions = extractor grid`：真实 extractor 的合成 A 测试验证了记录/排除行为和报告，但现有 driver/worker/receipt A 链没有把该等式作为最终门槛验证。
- 高负载在开始前拒绝：worker 的通用资源闸有真实代码单元测试，但现有 role A 完整链没有专门覆盖；正式请求仍应按失败关闭写明，不能放宽。
- “任何 A 未来位姿或目标读取即严重停止”：extractor v5 合成 A 测试只用 `target_factory=bomb` 证明目标读取入口没有被调用；它没有阻止 `NuPlanInputs.timeline()` 预读未来帧的 `pose_timestamp_us`。严重停止条件已触发于静态代码证据。

## 5. 锁定的证据 SHA-256

- `formal_data_extract_v5.py`: `32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44`
- `formal_scaleout_driver_v11.py`: `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d`
- `formal_scaleout_remote_worker_v11.py`: `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4`
- `formal_parent_receipt_v3.py`: `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab`
- `formal_scaleout_batch_builder_v2.py`: `054f6a94ef69d7754bddef1e9757e226fb83f421705a4fa072603e331cbe6305`
- `formal_extraction_ledger_v2.py`: `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`
- `test_formal_scaleup_v5.py`: `dff1d295a95867cc5e40cb0a4c79a2e7714f862e0708a4efc9788696129b8646`
- `test_formal_scaleout_batch_builder_v2.py`: `9f53060bbc2e8d5f916cc7e61e1a696f6241042f84a866377453b904ebe06b7b`
- `test_formal_scaleout_driver_v11.py`: `354c19da304a747f61a9e9359f29d6582fddaff8493c8c2053b1a8e20746900f`
- `test_formal_scaleout_remote_worker_v11.py`: `6ce401d46c091c99f489235b5976571f8c2e2c4ddcbd682c80bf33fc808f293d`
- `test_formal_scaleout_worker_v11_real_chain.py`: `9a1ef0366dcdd1e26923f3c3534eb77a3867ffbd3db88a1b08ebad164670bdfb`
- `test_formal_scaleout_worker_v11_real_receipt.py`: `6d00b417b2a21d711c065b5e1b6de0ed10b840755cfae4ed541af934e777b17f`
- extractor A 测试日志：`f2873897dcf074d1d7ecb061326d6b9b477902a8f77adc902c5c9e8cb65d64fe`
- extractor A 测试报告：`a568a77edef53fa80dea94fcaf6c4d5e9b0619e5f9712753d92ea2bef25bd093`
- REVIEW_V4 组合测试输出：`75c73b51372b543cd7d4abc846a6ba3782ea900d6feb97228fa7ad23c65b22ba`

## 6. 需要用户决定的最小下一步

在现有决定不变的前提下，建议用户授权一个**仅本地的版本化修复与合成验证**，先消除未来位姿时间戳预读，再补覆盖：

1. 新建 source/extractor 版本，A 的初始 timeline 只取得 lidar 身份/时间和关联 token；只为选中的 anchor 与 20 个历史点读取所需 pose timestamp/输入状态，绝不为未来帧取 pose timestamp。D0/V0 现有路径保持不变。具体身份去重规则须在实现前写清，不能静默改变跨分片冲突判断。
2. 加独立报错探针：A 通路若对 anchor 之后的 `ego_pose.timestamp`、未来 ego state 或 targets 发起查询，测试立刻失败；同时断言 `A_future_read=false`、`future_validity=UNCHECKED_A_INPUT_ONLY`、无 targets 目录/manifest、记录数加排除数等于 extractor 网格。
3. 用真实 driver v11 跑 role A 的运行循环和首次 A 临时账本转换；覆盖高负载在 worker 启动前失败关闭。
4. 在 WSL `sf_server_cu128` 环境尽可能把真实 worker v11、修复后的真实 extractor A 路径和真实 receipt v3 串到同一合成测试。测试输出和退出码先落盘，随后 fresh 复审与 Claude 跨模型复审；做不到的替身边界必须原样报告。

另一选项是由用户明确修改已采纳决定，允许 A 预读整条父日志的 pose timestamp 元数据、但禁止未来坐标/target。该选项会改变当前决定的明确文字，不能由执行者自行采用。

在用户决定前不创建 A 批次、A 持久账本、两份服务器请求或资源估算报告。

