# Claude 交付复审请求：读取一 D2+D4 执行链 V1

请以实际 Claude reviewer 身份做一次第2级交付复审；记录模型名、provider/family、是否fresh、是否cross-family。本次代码作者为Codex/OpenAI；不要把reader原PASS当作执行链已审。唯一结论PASS或BLOCK，blocking与non-blocking分列；如需修复，按用户三级规则只直接修一轮，再BLOCK即停交用户。

只读审查本地原件，可复跑policy副本/合成测试。不要连接服务器、读取真实DB/数组/排除文件，不能改真实policy或初始化真实条目，不能用GPU或运行K/A4/训练。没有授权外部付费模型API或服务器动作。

## 输入与原件SHA

reader B1/B2 PASS回复：`../POST_20261102_K_READ_TOOLS_V1/CLAUDE_B1_B2_REREVIEW_RESPONSE_V2.md`，SHA `c618e04ea1e7ed02a818ed43c4f63216a5b42f065b9079720f29fa275ac27329`。已在tracker登记身份与non-blocking，不延伸到本代码。

| `APPROVAL_TEMPLATE_NOT_AUTHORIZED_V1.json` | `195ad77ab1c854b2f9f93762316bde8adafeb26125995e7e37520a6f40289b51` |
| `k_read1_common_v1.py` | `dfdd9b93a66e017cb1fbe71adfe650c39c3e78310837c00b27ae3948cc0bc8d0` |
| `k_read1_gate_v1.py` | `c3c98b18e866f649d51a8fede7ff75f592fec8eea51964b04bd94ece7d4d5a28` |
| `k_read1_remote_v1.py` | `9b71505980617e87ec643d1446986d9ee00615c5be45c1743e150f2806397f03` |
| `k_read1_runner_v1.py` | `94e86130cc429e0f5072a11c5b200661a2cd945d6b8671bb03c1175fc3bf3776` |
| `prepare_read1_bundles_v1.py` | `60ee058192d12938aaae487b06ba8300181fd7fdcc649617c931c5d47bc66b52` |
| `READ1_EXECUTION_CHAIN_REPORT_V1.md` | `1179722eb1559236c9fa216bb4fe8eb9173aca219b1f6d29de227ac7f15ff0eb` |
| `READ1_FULL_EXECUTION_REQUEST_DRAFT_V1.md` | `37d72dfe5cb536df062af54ea77427c246000ca6fb368c408cc4b9abe54f1e44` |
| `READ1_SANITY_EXECUTION_REQUEST_V1.md` | `cf89b05c2997b2611aa2e823b905dcd5fab9932448f174454fcea073c7e4c031` |
| `run_tests_v1.ps1` | `3a297e774e6e47195e5908eba16f2f45c67857e122a754d2b950f452acf0413d` |
| `test_k_read1_execution_v1.py` | `b9abb94c1cdb6ad4dcb01708f199e1579c02b7e2bbc105c410ce4fe2098e8dc8` |
| `TEST_OUTPUT_FINAL_V1.txt` | `68df8ccd3293654219ad0e88caca0eca12599f838b5af9c98c545e2cf9247d04` |
| `TEST_OUTPUT_V1.txt` | `14184b73a30730822e3504328e5e13dcd28d46a519112e14eb1e19a908d5b577` |

使用BUNDLES_V3；V1/V2仅开发历史，不执行。全部bundle SHA见manifest和两份执行请求。

## 必审事项

1. gate沿用固定SHA keyed-policy writer，不改非目标policy字节。每upload/read独立init/open/close/record-result，一次attempt；read需同root/spec的upload PASS；未启动/提权拒绝close后也不可重开。close先于证据解释。无自动重试、清理、重连。
2. evidence v1的五字段在open及紧邻SSH边界两次核对；固定T8 JSON SHA `7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`，不用时钟链v2三字段替代。新用户批准、hold/VPN/awake/窗口、review/request/plan/代码SHA绑定是否充分；24小时内clock、本地/服务器expiry及RTT+30秒漂移+300秒余量是否一致。
3. 原负载阈值是否逐项保留：load1≤24、available≥8GiB、hard PSI some/full≤10/5、start≤2/1；30秒间隔、连续两次、1800秒等待，失败样本保留；是否在数据读和目录写入之前通过。
4. SSH payload只安装reader v2、8生产模块、spec共10文件，上传后和读取前逐个SHA复核。控制程序仅stdin发送。所有写入局限自己的新唯一root；DB只在extracted下按spec只读；不触及另一主线的路径、环境、data/h5、runtime，不用GPU/CUDA置空，不读B。
5. 128MiB报告、180MiB SSH stdout、1MiB SSH stderr、2MiB payload上限及流式kill是否真实生效；回传核size/SHA、落盘再核SHA。exit3必须单列MISSING_POSE_REQUIRES_USER，不能PASS或失败重试。SSH失败/timeout的服务器起止不可得必须如实披露。
6. 两份具体执行请求是否可审：6父日志13片SANITY候选；352父日志3295片full仅草案，预算null必须阻断；按实测片/帧速率外推而非拿21600编译上限当完成保证。
7. 复跑`run_tests_v1.ps1`：当前7/7 PASS，真实gate和runner走到Popen，**仅替换Popen**，没有替换门禁或验证器。路径长度与canonical/no-LF字节是否符合真实格式；clean、closed、not-started、upload prerequisite、timeout、exit3和回传超限是否覆盖。替身不执行remote controller，不应据此声称实际SSH或远端OS限额已验证。
8. 执行者是否只会对单条runner命令分别申请require_escalated并留外层方法记录；代码METHOD.json不冒充可探知外层审批。local/server各自起止、缺失时说明、证据路径长度及异常hold处理是否清楚。
9. 原reader/8模块未修改，K/过滤规则、统计方法、合同/预注册、读取二接触范围没有改变。

请在回复注明实际复跑命令、退出码、证据及禁止动作未执行。任何PASS只是本执行链交付复审；后续上传、试跑读取和全量读取仍各需用户单独批准。
