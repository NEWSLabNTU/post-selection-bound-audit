# Claude 有限核对请求：时钟 v2、首批缺项与旧字段审计

只做本地只读核对；不要连接服务器、运行 SSH、修改真实 policy、打开数组/真实数据或生成
批准文本。请记录模型身份和会话是否 fresh。

## 1. 核对对象

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_clock_runner_v1.py` | `1e1b22b9bda4c8e81b703717423e15a93b46676eb96935c120fb3642461cb1ca` |
| `aris-handoff/tools/update_scaleout_clock_gate_v1.py` | `a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902` |
| `SERVER_CLOCK_REMEASURE_REQUEST_V2.md` | `3b81aabfaef16dc514ef129d87d1fd96771976b0d52fe0f17177f5adc29bad95` |
| `CLOCK_POLICY_INIT_V1.json` | `c194cb7653761d57e89914fbd76b78626ab1ce4dccb4fce56391089908fadfbe` |
| `test_scaleout_clock_policy_to_ssh_boundary_v1.py` | `c5753272b9136966510fa683b947a4c49d723480108e39be262831bbe2ac971f` |
| `CLOCK_LOCAL_PREPARATION_AND_TEST_REPORT_V1.md` | `9d357af9c335299740c0bf23c5e740a75288929ba7b0ba69a32ae7b8d0069b03` |
| `FIRST_8_D0_PRELAUNCH_MISSING_AND_CLOCK_DEPENDENCY_REPORT_V1.md` | `93cd5d544bdcdf9231fbba5ffce2f501350b2864c736c60e19fbd7320bc64119` |
| `LEGACY_FIRST_D0_TRANSPORT_FLAGS_READONLY_AUDIT_V1.md` | `b408abb9f2fd9510e56aa5c642f99e302f65034938957f350b76166329efda62` |

固定依赖：clock tool `c671beef…5286`、transport `2b38c1ed…b87`、driver v11 公式来源
`49ea0bb4…32d`、base gate v8 `febc3bd3…d9a6`。旧
`scaleout_light_runner_v4.py` 应保持 `fdc29f93…eaf`。

## 2. 请给唯一结论 PASS 或 BLOCK

重点核对：

1. 新 runner/gate 是否真正绑定新条目和新记录根，且不可能借旧 PASS action 重开；
2. approval 是否不能选择额外开关，runner 是否要求恰好 3 个 true 开关；
3. 唯一远端命令、`shell=False`、一次性/no-retry/no-cleanup、占用窗口门禁是否一致；
4. 实际公式是否精确为 `offset - ceil(round_trip) - 30 >= -300`，request 是否不再使用
   宽松的“offset >= -300”；
5. 本地测试是否确实使用真实 gate、真实 runner、真实 policy 副本，只在 SSH `Popen`
   处替换，并覆盖足够的正负路径；Attempt 1 的宿主 temp-path 失败是否诚实保留；
6. 真实 policy 和旧 light runner 是否保持不变，新 init JSON 是否只准备、未应用；
7. 首个历史 D0 被排到首批之后的决定是否与现有 8-parent plan 的 deferred 状态一致；
8. 时钟直接/传递依赖和真正启动前缺项是否遗漏关键 artifact；
9. 对旧 transport 两个残留 true 字段的结论是否由当前 runner 代码支持，尤其是否存在任何
   已保存 runner 能只凭它们建立连接。

如有 blocking，请按文件和行定位。PASS 也只表示可以由用户决定是否初始化全锁新条目；
不授权时钟重测、批次、服务器、GPU 或实验。
