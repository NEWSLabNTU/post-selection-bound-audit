# Claude 有限重审请求：时钟 runner v2 修复

只做本地只读核对；不要连接服务器、运行真正 SSH、修改真实 policy、初始化条目、打开
数组/真实数据或生成批准文本。请记录模型身份和会话是否 fresh。本轮是用户允许的唯一一次
修复后重审；如仍有 blocking，返回 BLOCK，不要代改文件。

## 1. 上轮结论与核对对象

上轮回复 SHA
`112211d71b55285d1851d35444db5f53c1b6a99463f0ef6eef5f6132dbb48ecd`，判 BLOCK，唯一
blocking 是 runner v1 把 `driver_formula` 写进七字段时钟记录。已归档 trace 163；旧文件和
旧证据保留。

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_clock_runner_v2.py` | `7f6c1fbeb373bc91de52844f81e6c707495ead5dae55bd6005d6253664bea932` |
| `aris-handoff/tools/update_scaleout_clock_gate_v1.py`（未改） | `a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902` |
| `SERVER_CLOCK_REMEASURE_REQUEST_V3.md` | `e043dd4addd665ebc6032a311d04b8a6a7ad3580ac56ddb17dea6e84283b2ec1` |
| `CLOCK_POLICY_INIT_V2.json` | `b877800b08250142c993ac33dae3c4a17d0c5ab9be4d938241476052e6d88833` |
| `test_scaleout_clock_policy_to_ssh_boundary_v2.py` | `f5e0adbb3e3926836a7dced80629a00a27a38134e6d9bf6ebf5a1215dbabc3b5` |
| `CLOCK_LOCAL_REPAIR_AND_FORMAL_TEST_REPORT_V2.md` | `3652b3b3a35848d5fe30d009c944ce3b5322f6a8a4772fe19552978f010a74d4` |
| `FIRST_8_D0_PRELAUNCH_MISSING_AND_CLOCK_DEPENDENCY_REPORT_V2.md` | `d638f0614e76b5bd18e0d70d25dfaf21859f28cf733f7b85d826dbf5f8a37304` |

固定依赖：clock tool `c671beef…5286`、transport `2b38c1ed…b87`、driver v11
`49ea0bb4…32d`、旧 light runner `fdc29f93…eaf`。真实 policy 应保持
`c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`，且不含新时钟
条目。

正式测试证据目录 `CLOCK_POLICY_TO_SSH_BOUNDARY_TEST_V3/`：9/9 PASS、exit 0；stdout、
stderr、exit-code SHA 分别为
`edef20830beb6a9fd0e55bc91c7ff5efe5f2b580a1eaba91feee02c79d11df9e`、
`3ebc437f84388c7cf7a3c73928c542dd46278686c95661780d18058b41f5bb34`、
`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

## 2. 请给唯一结论 PASS 或 BLOCK

重点核对：

1. runner v2 是否完全不修改 `clock.measure` 的七字段返回对象，
   `clock_measurement.json` 是否恰好七字段，`driver_formula` 是否只在 SUMMARY；
2. 测试是否把 runner 原样产物交给真实
   `formal_scaleout_driver_v11.validate_clock_measurement`，并覆盖 offset 约 -240 的正例；
3. 公式失败是否仍 fail-closed、只启动一次、不生成时钟记录；
4. 占用已释放、未担保、空窗口编号，以及原有错误 SHA、19 分钟窗口和额外 true 开关负例
   是否都在 SSH 前拒绝；
5. init v2 是否精确绑定 runner v2、请求 v3、固定 gate/clock/driver SHA，且测试只在 policy
   副本 init，没有触碰真实 policy；
6. 请求 v3 是否明确整批 24 小时门禁，并合理给出首批启动前 17 小时内测量的建议；
7. 首批缺项 v2 是否新增了：真实 runtime bundle + 真实 full-batch gate +
   `scaleout_batch_runner_v2.py` + 真实 `formal_scaleout_driver_v12.run_batch`，仅替换 worker
   SSH `Popen`，走到 SSH 启动前；
8. runner v1、请求/init v1、旧测试和旧证据是否原样保留，是否没有服务器、真实数据、GPU
   或 policy mutation。

PASS 只表示可以由用户决定是否初始化完全上锁的新条目；不授权时钟重测、首批 bundle、
批次、服务器、GPU、训练或任何其他实验动作。
