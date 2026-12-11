# K 集成与 A4 门禁本地准备报告

合同：`SF-OBS-BOUNDARY-20261026-v1`  
范围：仅本地实现、合成测试和复审包准备。

## 1. 结论

- R1 已在新入口 v4 关闭：完整过滤 CLI 在 Windows 与 WSL 的
  `python -I -B` 下通过；没有把 tools 目录加入 `sys.path`，且 v3 与身份
  canonicalizer 的字节 SHA 不匹配就先失败。
- R2 已补同帧真实函数链：规则帧、origin 偏移、短第一段和
  `lidar_anchor_in_gap` 均实际调用 `anchors()`、`sample_grid()` 和过滤器。
- R3 已写成可核对的字节规则：身份 canonical JSON 末尾恰好一个 LF；
  报告 canonical 不加 LF，二者不可混用。
- K 已准备 metadata-only adapter，绑定冻结 A 父日志全集、A manifest、
  filter/rule/timeline SHA，并拒绝 B/表外、重复或缺失父日志。它尚未接到
  `formal_k_run_v4.py`，真实逐条比较也未获批，因此正式 K 仍不能运行。
- A4 已形成非执行型计划门禁和设计：只允许 D0/V0、实际 K 冻结、固定三
  stage、共享 provisional U、逐任务批准/时限、无重试/队列、共享 GPU
  1,024 MiB 门槛。门禁结果永远是“设计已验证、未授权执行”。

## 2. 新文件与 SHA-256

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/formal_a_lidar_filter_v4.py` | `995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3` |
| `aris-handoff/tools/test_formal_a_lidar_filter_v4.py` | `dc7c9b3b6875382d0904ef0305844ff9f7c9fc89d22ef02cd7881fa19b2245d2` |
| `aris-handoff/tools/formal_k_a_filter_integration_v1.py` | `980e529cd8a828391ca8075ef63656e50ab8d82f04bf14f51423d61b30fe4425` |
| `aris-handoff/tools/test_formal_k_a_filter_integration_v1.py` | `4c8ee6822d571e8ea6b6aa881b1fee8ebf5e5244538e9e664052d48082530010` |
| `aris-handoff/tools/formal_a4_calibration_plan_gate_v1.py` | `63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692` |
| `aris-handoff/tools/test_formal_a4_calibration_plan_gate_v1.py` | `68086aaf8720f4ddc0d28bfc6cec14ae3165bd7491023a6e39b10143f1f6d753` |
| `A_LIDAR_FILTER_MATCHING_RULE_V3.md` | `507b27a5256a0436c0a4313717377edbb91ce79186a889aba9dce6d10944b4c3` |
| `K_A_FILTER_INTEGRATION_DESIGN_V1.md` | `1b86b686ea5799353553a82a5d3d80b2217a2b4b15c0e7a0414e5de9f5abca96` |
| `A4_CALIBRATION_GATE_DESIGN_V1.md` | `b6644214969158a56805c4d48dc449311a15b1cd01802697ebee9c0f97183d04` |
| `run_local_synthetic_tests_v1.ps1` | `bc91e03d360a95c0f24b40837b3c99749240b71a680d8ac7ca6a032a980cb650` |
| `run_local_synthetic_tests_v2.ps1` | `a42d226bc8567d95cad635351ec35353d9cbb4ea678fee6aa7c7b82fefb7a2fd` |
| `run_local_synthetic_tests_v3.ps1` | `24fcc606b875376d4e807568492f6a3ce326c1104a726dd048e64c08bbc25711` |

v4 固定依赖：过滤 v3
`60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1`；
boundary v3
`4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b`。

## 3. 合成测试证据

最终封套：`LOCAL_SYNTHETIC_TEST_ATTEMPT3/summary.json`  
SHA-256：`6bfe9843783027c93fe2b2baf8906ec547289ff8168afb0901867b6044dd6f0e`

- Windows：18 个继承 v3 + 7 个 R1--R3 + 6 个 K adapter + 7 个 A4，
  共 38/38 PASS，exit 0；
- WSL：同一组 38/38 PASS，exit 0；
- Windows 解释器：
  `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`；
- WSL 解释器：
  `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`；
- 无服务器连接、无网络、无真实或 mini 数据、无数组文件、无 future/target
  读取、无 GPU、无安装、未运行或冻结 K、未运行 A4。

保留的历史封套：

- ATTEMPT1：Windows 全部通过，但 WSL 启动层
  `Wsl/E_ACCESSDENIED`，正文未执行；summary SHA
  `ba463ed77c767e9708e776c9e4400373bc5dfae2928b704feaec4551cf2fd41`；
- ATTEMPT2：获准仅启动本地 WSL 后通过；随后 adapter 只把 timeline
  错误统一归一为 `IntegrationError`，故又做了最终 ATTEMPT3；summary SHA
  `c76431ba8cffd9f827ad727c693d325573fcb63fdade7ea27af7f739a66f86b6`。

## 4. 明确阻断和后续复审

本包应作为一个 cross-model 复审包交 Claude。PASS 之前不能把 v4/adapter
用于真实 K，也不能把 A4 设计转成请求。即使本包 PASS，仍有三项外部前置：

1. 新的正式 K boundary/run 版本接线及其单独复审；
2. 用户另批的 A anchor/排除记录读取和逐条 lidar-vs-full 比较；
3. actual K 用户冻结后，A4 真实请求、资源预算和逐任务批准。

本工作流没有修改 `execution_policy.json`、tracker、MANIFEST、events 或
`AMENDMENT_REQUEST.md`，也没有触碰其他并行工作流的文件。
