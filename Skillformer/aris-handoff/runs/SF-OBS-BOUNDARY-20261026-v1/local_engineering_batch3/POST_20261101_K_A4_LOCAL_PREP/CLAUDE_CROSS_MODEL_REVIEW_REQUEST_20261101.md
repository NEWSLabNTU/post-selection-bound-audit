# Claude 跨模型代码复审请求：K/A-filter 集成准备 + A4 门禁设计

请做一次只读、跨模型代码复审，给出 `PASS` 或 `BLOCK`，并按三个组件分别
列 blocking / non-blocking。审查会话身份及是否 fresh 请如实记录。

## 范围和禁止事项

只读本地代码、设计和合成日志；不要改文件、连接服务器、访问网络、读取
真实/mini 数据或数组、运行 K/A4/GPU，也不要改 policy/tracker/MANIFEST/
events/AMENDMENT。复审 PASS 不授权任何真实动作、K 冻结或训练。

科学合同仍是 `SF-OBS-BOUNDARY-20261026-v1`。K 规则仍是用户已决定的父
cell 内 5 seeds/10 对 ARI 等权平均、1000 轮、记录数和不同特征行数均须
严格大于 K、A occupancy n_min=30；本包不改这些规则，也不运行 K。

## 审查文件（完整 SHA-256）

1. `aris-handoff/tools/formal_a_lidar_filter_v4.py`  
   `995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3`
2. `aris-handoff/tools/test_formal_a_lidar_filter_v4.py`  
   `dc7c9b3b6875382d0904ef0305844ff9f7c9fc89d22ef02cd7881fa19b2245d2`
3. `aris-handoff/tools/formal_k_a_filter_integration_v1.py`  
   `980e529cd8a828391ca8075ef63656e50ab8d82f04bf14f51423d61b30fe4425`
4. `aris-handoff/tools/test_formal_k_a_filter_integration_v1.py`  
   `4c8ee6822d571e8ea6b6aa881b1fee8ebf5e5244538e9e664052d48082530010`
5. `aris-handoff/tools/formal_a4_calibration_plan_gate_v1.py`  
   `63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692`
6. `aris-handoff/tools/test_formal_a4_calibration_plan_gate_v1.py`  
   `68086aaf8720f4ddc0d28bfc6cec14ae3165bd7491023a6e39b10143f1f6d753`
7. `A_LIDAR_FILTER_MATCHING_RULE_V3.md`  
   `507b27a5256a0436c0a4313717377edbb91ce79186a889aba9dce6d10944b4c3`
8. `K_A_FILTER_INTEGRATION_DESIGN_V1.md`  
   `1b86b686ea5799353553a82a5d3d80b2217a2b4b15c0e7a0414e5de9f5abca96`
9. `A4_CALIBRATION_GATE_DESIGN_V1.md`  
   `b6644214969158a56805c4d48dc449311a15b1cd01802697ebee9c0f97183d04`

依赖必须核对：

- `formal_a_lidar_filter_v3.py`
  `60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1`；
- `formal_data_boundary_v3.py`
  `4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b`；
- Claude 上次限定范围 PASS / R1--R3 来源：
  `POST_REVIEW_138_A_FILTER_20261101/CLAUDE_CROSS_MODEL_CODE_REREVIEW_RESPONSE_20261101.md`
  SHA
  `1deddb6a064384ce057ad66b10cd0f011425e472d703943b2f6de53c069d6cce`。

## 必查问题

### A. R1--R3

1. v4 在 `-I` 下是否确实不依赖脚本目录进入 `sys.path`，固定 SHA 加载和
   module restoration 是否 fail-closed、无模块混淆？
2. v4 只改变加载方式和 report schema，是否意外改变 v3 科学逻辑？
3. 合成测试是否真正让同一帧经过真实 `anchors()`、`sample_grid()` 和过滤
   函数；规则帧、origin 偏移、短首段、`lidar_anchor_in_gap` 是否覆盖正确？
4. record_id 文档和固定向量是否明确且正确表达“末尾恰好一个 LF”，并与
   report canonical 区分？

### B. K adapter

1. 是否确实绑定冻结 A 全集、source manifest、filter/rule/timeline SHA，
   并拒绝 B/表外、timeline 集合不等、重复/漏父日志？
2. adapter 和过滤流是否只触碰三项身份 metadata，poison 测试是否足以支持
   这一限定结论？
3. 请特别检查是否存在“尚未接 formal_k_run_v4 却被文档误写成可运行”的
   越权。预期结论只能是接口准备完成；真实逐条比较、审计产物和新版 K
   boundary/run 仍阻断。

### C. A4 计划门禁

1. 是否与 prereg `execution_plan.A4_calibration_pilot`、training updates 规则、
   现有 `formal_calibration_run_v3.py` 和实验室资源规则一致？
2. 是否正确限制 D0/V0、要求 actual K 用户冻结、固定 codec-1→raw→
   output_only、seed/lr/q/head、共享 provisional updates 和 20 次验证？
3. 是否明确不能借 engineering/formal 权限，不能自动冻结 U，不能预批准
   stage，且每任务时限/用户批准、无重试/队列、并发 1、GPU 1,024 MiB
   门槛都 fail-closed？
4. 这个纯计划 validator 是否可能被误当成生产执行门禁；若会，指出最小
   修复。

## 测试证据

最终：`LOCAL_SYNTHETIC_TEST_ATTEMPT3/summary.json`，SHA
`6bfe9843783027c93fe2b2baf8906ec547289ff8168afb0901867b6044dd6f0e`。
Windows 38/38、WSL 38/38，均 exit 0。逐测试 stdout/stderr/exit code 均在
同目录。ATTEMPT1 的 WSL 启动层 E_ACCESSDENIED 与 ATTEMPT2 的中间通过
证据均原样保留，不冒充最终证据。

请不要把合成 PASS 扩写成真实过滤器已可用、正式 K 已可运行、actual K
已冻结、A4 已获批或科学结论。
