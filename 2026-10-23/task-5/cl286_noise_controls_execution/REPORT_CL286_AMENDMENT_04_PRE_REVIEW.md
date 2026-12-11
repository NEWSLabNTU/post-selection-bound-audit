# CL286 修订 04：复审前回报

写入时间：2026-11-20T01:38:36.572381+08:00。
本机实现与选定最终测试完成：**1540 条断言通过，修订 03 的 1270/1270 条断言逐条映射复跑，17/17 个继承场景通过**。
**停在独立复审关口。修订 04 未冻结、未部署、未连接 241、未运行正式预检或真值阶段。** v3 绑定与正式部署包须在复审通过后生成，部署还须等待正在运行的修订 03 重试结束。此报告不授予真值执行许可。

开发集 H5 打开/get/哈希读取为 0；新模型前向为 0；正式访问日志追加为 0。所有新执行测试只使用本机合成数据和桩 SSH。Windows 电源设置仅查询。
正式日志末条仍为第 46 条，前后 SHA-256 相同：`f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`。

## 交付与身份

路径以本机绝对路径为准；下列源码清单是未冻结的复审快照，不是部署 manifest。amendment04/manifest.json 仍为继承占位，不能认证已修改的源码。

- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\SOURCE_DIFF.patch` — SHA-256 `864e73b112963763551cc83e17ed07c8ab9edad8f1184ac3c03febc031c49991`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\SOURCE_CHANGES.json` — SHA-256 `a24e652e18fd17bf261e80c63145329cda336937eb190a4abf2f64ba5ede6c74`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\PRE_REVIEW_SOURCE_SHA256.json` — SHA-256 `e2143db3b1dc03380ba102bff3dd616105223102d9f1ac242946d7be008d9f22`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\ACCEPTANCE.json` — SHA-256 `30a600a0f4a600c5d4a6eded8d629e7e4d7b30a4373425403ca1b0646795a109`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\INHERITED_1270.json` — SHA-256 `90bb047fd83e5eb30469ae181839dbaf37e41d7c741f5fa60f08c69394ef5b8d`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\FUNCTION_SCOPE04.json` — SHA-256 `4a2927ce3dac81760544dfeb275ba8c86fc29ce7497e8ac35666324707c20d5d`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\ASSERTION_SOURCE_DIFF.json` — SHA-256 `c039da14ac9e68f7145e3fb17aa07d9eceacd4bef6ce9c0a132033fca8538f5c`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\USER_ASSERTION_RULING.json` — SHA-256 `f5d665e397da62e06466246d03545a21ad0a50bf0df3a56ea74ef9568c896652`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\CORRUPTION_TARGET_COMPARISON.json` — SHA-256 `212b44997217b8d9fc285dc55bf951d9cd3adc6c9e1ae6cc38873baf11d4b60e`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\PRE_REVIEW_INPUTS.json` — SHA-256 `0c3d9b7fa1b5da918dfcdc19c212298d0d41889f83a7304766e31fdd84f368da`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\PRE_REVIEW_GATE.json` — SHA-256 `9bfb1301fdee54af6f9fd1477597b689b13addb0db34a2dda6b628a83a88a09e`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\COVERAGE.md` — SHA-256 `2fb11fb9c33d7ffe9988da7a32f838ce0ce759f4f9576d78fd90522457851a9b`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_checks\LINE_AND_BRANCH_EVIDENCE.json` — SHA-256 `a622f4c26c5e095e70f210e85c859dfce7c44275c693cf8bf36fc43f69ecb421`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\verified\EXECUTIONS.json` — SHA-256 `502c619c471da8a141190eb33198adfdf2c8dc62ca8cda573b7c30791d3fb725`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\verified\completion.json` — SHA-256 `aeab00402baeb42ade70f6746b80731f0b5e010b2d7d1145c41cc14b3f974007`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\verified\VERIFIED_LOCAL_EVIDENCE.tar.gz` — SHA-256 `943c595aec84b040677764f2e4c33345ad2c4837aa590f25f742b76d9e0f8e2c`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\final\fullscale_ext4_verified\FULLSCALE_SUMMARY.json` — SHA-256 `ddd6396429d7a2a9fa8102f97f1ce79aad5f386349ed44ad7139927bd0b0bcb0`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\final\fullscale_ext4_verified\FULLSCALE_LOCAL_EVIDENCE.tar.gz` — SHA-256 `990d6073387af7a7e98949ea5b43a03519728b4dfd44a8b77be2da08836e7eef`
- `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\verified\extras\EXTRAS_LOCAL_EVIDENCE.tar.gz` — SHA-256 `ddc8db4756594f09b66a6ae7e8669cf0c707ca9371bbc4077d4acdd1854de9f9`

六个指定输入逐一核对 SHA，全部相符。修订 03 原 manifest 与其 32 个成员逐项保持原字节；其已有运行未被本次开发停止或重启。

## 改动及派发对应

| 条目 | 实现与结果 |
|---|---|
| T1 | 短 SSH 发起 setsid/nohup 后退出；标准输入为 /dev/null。运行目录保存 PID、进程组、start ticks、boot ID、冻结/绑定 SHA、运行编号和启动历史，文件锁拒绝重复启动。 |
| T2 | 原子持久化 journal/*.receipt.json 与 *.ack.json；上一回执未应答不开始下一角色。心跳独立线程写入；24 小时应答期限持久化，超时保留停止报告。 |
| T3 | 每次 SSH 有 60 秒进程超时；生产配置轮询 30 秒、失败重连 60 秒，无重试次数上限。控制端核对回执、幂等记日志、落盘应答并读取摘要确认。同键不同内容停止。 |
| T4 | --attach 读取原启动与心跳、对齐回执/日志/应答；从不发起远端新启动。启动 SSH 返回 255 后只轮询既定运行编号，不重复派发启动。 |
| T5 | --continue 要求原进程及其进程组已不在，同冻结/绑定/目录；预检复用通过的步骤。真值复用已完成角色及应答，opened 无 actual 一律拒绝。现有真失败不自动接续；训练等待可接续。真值接续仍须另行先回报审查。 |
| T6 | transport 精确为 30 / 60 / 24 / 60；除 T8 明示的追加两份依据外，全部原配置值保持不变。 |
| T7 | 只有绑定结束记录存在且 PID 588710 已不在才视为结束。结束后记录用时；仍运行时的 1800 秒规则原样保留，并测试等于 1800 和超过 1800 两侧。 |
| T8 | 新目录、包文件名、冻结名、日志键与标题使用 04；两份新增依据在本机按原字节保存。冻结、v3 绑定及 241 复制核对留在复审通过之后。 |

接续增加 A 的标量 IPC 检查点（*.result.json），只保留原有归约后的 P/mean/worst/P32/n 与窗口/日/录制/L_w/H 元数据；不保留真值坐标、轨迹、逐帧误差或逐抽样向量。检查点摘要进入实际回执，接续先核对摘要，不再次打开该角色。它是接续状态，不是新增研究结果。
run_role 的数值计算、访问与关闭部分，以及 run_truth_stage 的数值汇总块，另有整块字节摘要相等断言。未改分析、角色、构造算例、vendor、旧依据、预算、容量线或数值门槛。
新副本中移除了 prepare_release.py、release.py、release03.py 三个旧发布辅助脚本；它们固化旧绑定版本及直接发布流程，不属于继承验收断言。原文件仍保留在 amendment03 中。复审后可以从已批准源码快照在包外生成 manifest/tar/冻结/v3，不必改研究执行代码。

## 测试清单

| 场景 | 通过断言数 |
|---|---:|
| Windows full M5 | 349 |
| boundary four | 20 |
| config | 13 |
| constructed | 246 |
| controller preflight | 7 |
| controller stop | 4 |
| controller success255 | 5 |
| cross barred | 20 |
| cross unknown | 13 |
| early T1 invalid | 4 |
| early U32 mismatch | 4 |
| early authority absent | 4 |
| early pair missing column | 4 |
| early permit missing | 4 |
| early range length | 4 |
| early range reverse | 4 |
| early range type | 4 |
| four | 20 |
| function scope04 | 90 |
| guard probes | 16 |
| h5 identity | 14 |
| hard kill marker | 6 |
| import | 13 |
| lifecycle04 ack_timeout | 4 |
| lifecycle04 between_roles | 17 |
| lifecycle04 conflicting_entry | 6 |
| lifecycle04 fullscale_disconnect | 17 |
| lifecycle04 interrupted_open | 7 |
| lifecycle04 kill_attach | 17 |
| lifecycle04 network_wait | 14 |
| lifecycle04 paused_training | 11 |
| lifecycle04 preflight_continue | 10 |
| lifecycle04 proof_crash | 14 |
| m mismatch | 20 |
| manifest | 13 |
| permit boundaries | 4 |
| preflight a | 6 |
| preflight b | 6 |
| preflight c | 6 |
| preflight complete | 10 |
| preflight d | 6 |
| preflight e | 6 |
| preflight f | 6 |
| preflight g | 6 |
| preflight input a | 6 |
| preflight input b | 6 |
| preflight input c | 6 |
| preflight input d | 6 |
| preflight input e | 6 |
| preflight input f | 6 |
| preflight input g | 6 |
| reconcile | 22 |
| revision03 | 78 |
| scope preservation | 88 |
| shadow import | 13 |
| success | 89 |
| three | 20 |
| transport and environment | 11 |
| transport04 acknowledgement timeout | 5 |
| transport04 acknowledgement wait | 7 |
| transport04 authoritative idempotency | 8 |
| transport04 durable files | 4 |
| transport04 file lock and heartbeat | 5 |
| transport04 training completed guard | 7 |
| windows journal | 47 |
| wrapper rc | 20 |

| 派发测试 | 具体最终证据 |
|---|---|
| 1 继承全部断言 | INHERITED_1270.json：每个 prior_id 仅映射一次；数值断言不允许兜底归类。 |
| 2 长步骤杀控制端后接回 | lifecycle04 kill_attach：原 PID 保持、角色开关各一次、15 条日志和 15 份文件应答。 |
| 3 等应答时断网 | lifecycle04 network_wait：控制端不退出、远端等候、A2 未开，恢复后完成原运行。 |
| 4 远端应答落盘后控制端崩溃 | lifecycle04 proof_crash：本机日志已提交、确认文件尚未写，attach 不重复追加。 |
| 5 同键内容冲突 | transport04 authoritative idempotency、Windows full M5、lifecycle04 conflicting_entry：停止报告、日志字节保留、无错误应答。 |
| 6 应答超时 | transport04 acknowledgement timeout、lifecycle04 ack_timeout：实际本机模拟远端写 STOP_REPORT，下一角色没有打开。 |
| 7 两角色之间中断后接续 | lifecycle04 between_roles：复用 A1 的 payload/actual/receipt/ack 原字节，最终每角色仍只开一次。 |
| 8 打开后未完成 | lifecycle04 interrupted_open：拒绝 continue、打开次数不增加、不新增启动代次。 |
| 9 h 前接续 | lifecycle04 preflight_continue：a–g 原字节摘要保留，并把重调这些步骤的函数替换为失败探针。 |
| 10 活进程重复启动 | RunSession 锁测试及 kill_attach 中实际重复 launch 拒绝，原 PID 未变。 |
| 11 训练结束 / 运行中 | transport04 training completed guard；paused_training 检查 rc=75 后接续、旧终止记录不误判新代次。 |
| 12 全规模断开接回 | 下节：2915/2455、原 PID、单次启动、一次杀控制端后 attach、预检 a–j 通过。 |

所有测试计时缩短仅存在于合成夹具配置；生产配置保持 T6 指定值。24 小时超时用缩短夹具期限触发，未实际等待 24 小时。原有小夹具的 7/6、15 次访问、角色一次打开等期望未放宽。Linux CLI 用 flock 替代 Windows 句柄函数；原生 Windows 另测实际句柄、幂等日志、冲突与电源查询。

## 全规模合成彩排与限制

窗口 2915；可替换窗口 2455；run_id `20261120T011044-1795108244358628294`；原 PID `1371`；启动请求 1 次；最终代次 1。
人为控制端中断：[{"at": "2026-11-20T01:16:08.888987+08:00", "only_created_local_controller_killed": true, "pid": 1364, "reason": "one deliberate disconnect during full-scale synthetic rehearsal"}]。
控制端会话：[{"action": "launch", "at": "2026-11-20T01:10:44+08:00", "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073", "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89", "mode": "preflight", "run_id": "20261120T011044-1795108244358628294"}, {"action": "attach", "at": "2026-11-20T01:16:09+08:00", "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073", "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89", "mode": "preflight", "run_id": "20261120T011044-1795108244358628294"}]。

| 角色 | 状态 | 秒 | 峰值 RSS 字节 | 写出字节 | get |
|---|---|---:|---:|---:|---:|
| A1 | completed | 166.964374 | 107335680 | 6279162 | 2455 |
| B1 | completed | 42.212955 | 124170240 | 5940420 | 2915 |
| C1 | stopped | 8.960053 | 82141184 | 5261 | 0 |
| CL168 | stopped | 3.772487 | 82141184 | 0 | — |
| baseline | completed | 41.294583 | 117395456 | 5938612 | — |

**C1 和 CL168 按既有、未修改的合成彩排规则在写入前停止。** C1 的 boundary=2455、switching=0，打开/get 均为 0；CL168 沿用合成支持门槛停止。没有放宽门槛来强迫完成，不能把这两行写成完整计算通过。h 的通过语义与修订 03 的 rehearsal 函数完全一致。
完整 15 次访问时长估计：null（不可用）；合成外推下界 830.566092 秒。该下界不含开发集 H5 延迟，不作为正式运行耗时承诺。

## 函数级范围证明

允许改动的原函数只有下表标明“允许”的项目；其余每个函数逐字节摘要相等。包含嵌套函数与装饰器所在行。函数源码位置与完整结构见 FUNCTION_SCOPE04.json。

| 文件 / 原函数 | 许可 | 修订 03 SHA-256 | 修订 04 SHA-256 | 依据 |
|---|---|---|---|---|
| cl286_truth.py / mean_band | 逐字节不变 | `adfcaca155dddb19a9ef43c547fdb74f458ed4fcf7963d2246716504dd33f1f3` | `adfcaca155dddb19a9ef43c547fdb74f458ed4fcf7963d2246716504dd33f1f3` | byte-identical required |
| cl286_truth.py / search_summary | 逐字节不变 | `3e6e4c5229c0bf28db04a7073bc02ab6e4276a3bf9a26679d0fa9d5c1bb2ce0e` | `3e6e4c5229c0bf28db04a7073bc02ab6e4276a3bf9a26679d0fa9d5c1bb2ce0e` | byte-identical required |
| cl286_truth.py / run_role | 允许 | `b6195c749edf0310618a50f4ed88718c57b89b48c5829ba6b671075e8e6e9288` | `0b79b3a706d3b39631df9dae8c88fb48c24d0871d6e12df6068b66c68156ac4d` | T2/T5 durable scalar IPC and actual receipt only |
| cl286_truth.py / child_role | 逐字节不变 | `70f1b665bbfbc8de365e053eb35e5ac1b30b0d491e09a7f9581f46a001f01b53` | `70f1b665bbfbc8de365e053eb35e5ac1b30b0d491e09a7f9581f46a001f01b53` | byte-identical required |
| cl286_truth.py / freeze_time | 逐字节不变 | `4bd001de1dac41b620d644958dcbd5fefa2c3e852a0f08f7e683ec7158ac5ed6` | `4bd001de1dac41b620d644958dcbd5fefa2c3e852a0f08f7e683ec7158ac5ed6` | byte-identical required |
| cl286_truth.py / interrupted_receipt | 逐字节不变 | `f534db5993e8d77c3dac3339aaa6362bc8a7dffd9fe6057cdd4a0b608217d9ed` | `f534db5993e8d77c3dac3339aaa6362bc8a7dffd9fe6057cdd4a0b608217d9ed` | byte-identical required |
| cl286_truth.py / verify_products | 逐字节不变 | `8be62cee061be42ce8e144ef62d79c6a3e3a239dac92b180cd9733415f4d8ae4` | `8be62cee061be42ce8e144ef62d79c6a3e3a239dac92b180cd9733415f4d8ae4` | byte-identical required |
| cl286_truth.py / extra_retest | 逐字节不变 | `1b25049c6c90e5b85271fa9aa7a0a6a040d0cb86cebbe3ae185c45b56038971b` | `1b25049c6c90e5b85271fa9aa7a0a6a040d0cb86cebbe3ae185c45b56038971b` | byte-identical required |
| cl286_truth.py / point_average | 逐字节不变 | `9fc25c790921cb7a9a3ca1062c9bc39865be34b686f3fbd1a7abd2babc9b1d35` | `9fc25c790921cb7a9a3ca1062c9bc39865be34b686f3fbd1a7abd2babc9b1d35` | byte-identical required |
| cl286_truth.py / render | 逐字节不变 | `f1db8427bd77cd2e9430700931ed0af4cbf56409dff614dc8f8916d6c20f68f1` | `f1db8427bd77cd2e9430700931ed0af4cbf56409dff614dc8f8916d6c20f68f1` | byte-identical required |
| cl286_truth.py / run_truth_stage | 允许 | `9eef97c8311a62c87f499fe29e5f2e3dd1760e06553f0f50a137c49ff09afa43` | `41dbfb0a745bbe2f5bed7bcf13f00e14f0595f746693486810e9ad3d57dd6ea5` | T5 run-directory and role continuation |
| cl286_truth.py / run_truth_stage.run | 允许 | `57becee2cc250ecea3654c06f48dc2674024870eb9db0453c69cfc922ba5ab61` | `97b3446442b004310b75af04307406e4e9f39c0aafe5854999ae4b62d05eb2b7` | T2/T5 replay completion and acknowledgement without reopening |
| cl286_truth.py / remote_journal | 允许 | `b55a80a59149676082c1b70a309dcafc3f4ef4ec51f5b72731ff67334476d78a` | `421c1150912e946af59785b1f0cca3b3ba8f1d108ad4f50c975e80695729c6c1` | T2 file receipt/ack |
| cl286_truth.py / main | 允许 | `08ca9b7cfe666d050d5971744ed669882933ac6a50cf0d4a72f7952190123b65` | `384b0a527aa5e7a6704a827f3efae5d6ed5275e9ae22245758f77f03bfee07d4` | T1/T4/T5 startup and transport |

cl286_truth.py 新增函数（传输 / 接续或 T7）：`FileJournal.__call__`, `FileJournal.__init__`, `FileJournal.exchange`, `FileJournal.preflight`, `FileJournal.sequence`, `RunSession.__enter__`, `RunSession.__exit__`, `RunSession.__init__`, `RunSession.beat`, `RunSession.pulse`, `atomic_bytes`, `atomic_record`, `detached_argv`, `document_bytes`, `group_present`, `optional_record`, `persist_role_result`, `process_identity`, `recover_role_result`, `reject_incomplete_open`, `replace_report`, `run_directory`, `run_identity`, `same_process`, `transport_config`, `transport_operation`, `validate_ack`。

| cl286_preflight.py / assert_clean_environment | 逐字节不变 | `611345b28ced22533ec2811f097ad295be952c4b45b1c0cde5cfb298bca84e26` | `611345b28ced22533ec2811f097ad295be952c4b45b1c0cde5cfb298bca84e26` | byte-identical required |
| cl286_preflight.py / TruthForbidden.__init__ | 逐字节不变 | `36fd264c778b22f9c15b3d6643fbbc34a3a9d92652d235d1864e9931591e37cd` | `36fd264c778b22f9c15b3d6643fbbc34a3a9d92652d235d1864e9931591e37cd` | byte-identical required |
| cl286_preflight.py / nearest | 逐字节不变 | `3c8d18ce922bf4d131e69a8b9290f2cf14ef9407deb49925698f19dd5305763b` | `3c8d18ce922bf4d131e69a8b9290f2cf14ef9407deb49925698f19dd5305763b` | byte-identical required |
| cl286_preflight.py / capacity | 逐字节不变 | `a3460a6f4838010fc1d0fbb5b054d6d5f9f6551a2d028211cee2e01a6644a0d1` | `a3460a6f4838010fc1d0fbb5b054d6d5f9f6551a2d028211cee2e01a6644a0d1` | byte-identical required |
| cl286_preflight.py / desktop_checks | 逐字节不变 | `e849d2bf41bc687e5b19cd5972d3db5f0d876933c91d95cd592b6324c1bde8dd` | `e849d2bf41bc687e5b19cd5972d3db5f0d876933c91d95cd592b6324c1bde8dd` | byte-identical required |
| cl286_preflight.py / validate_arrays | 逐字节不变 | `49e70523c39b2b6fd8884b710dcdfc404dada64fc4393b30fda75bfe3d3d914e` | `49e70523c39b2b6fd8884b710dcdfc404dada64fc4393b30fda75bfe3d3d914e` | byte-identical required |
| cl286_preflight.py / decode_all | 逐字节不变 | `07c3f937ac9f2da36a98ff24f3629dd7eb2fa84566783e7087fe8ce711362654` | `07c3f937ac9f2da36a98ff24f3629dd7eb2fa84566783e7087fe8ce711362654` | byte-identical required |
| cl286_preflight.py / synthetic_pair | 逐字节不变 | `570c0b35012d1300e79b57d097a04adf7f7e0cf9aaa6d848b4c9bab989d5565a` | `570c0b35012d1300e79b57d097a04adf7f7e0cf9aaa6d848b4c9bab989d5565a` | byte-identical required |
| cl286_preflight.py / scoring_parity | 逐字节不变 | `0aa4be312f981dccd9e3d2d60dc368dad861476f684a9e322b0443c8169698b5` | `0aa4be312f981dccd9e3d2d60dc368dad861476f684a9e322b0443c8169698b5` | byte-identical required |
| cl286_preflight.py / hdf5_probe | 逐字节不变 | `c0678bed7c314621c1b575540cd6e073cc8745bb8cc3bca4c552e798874e6ed6` | `c0678bed7c314621c1b575540cd6e073cc8745bb8cc3bca4c552e798874e6ed6` | byte-identical required |
| cl286_preflight.py / hdf5_probe.Toy.__init__ | 逐字节不变 | `c10f9958c07c2284f432944a6fd40e07937ab9887c7e2225099fa8faea15828f` | `c10f9958c07c2284f432944a6fd40e07937ab9887c7e2225099fa8faea15828f` | byte-identical required |
| cl286_preflight.py / module_identity | 逐字节不变 | `b7bf7840ba64c43f8fb0932de2e3a8dcb7fc179b4b82cdccaf56e682bd035735` | `b7bf7840ba64c43f8fb0932de2e3a8dcb7fc179b4b82cdccaf56e682bd035735` | byte-identical required |
| cl286_preflight.py / remote_capacity | 逐字节不变 | `e78630ac4d5e46d18c33a612991cf4dee056c53cbf7aac7204b83fbecc75cc2e` | `e78630ac4d5e46d18c33a612991cf4dee056c53cbf7aac7204b83fbecc75cc2e` | byte-identical required |
| cl286_preflight.py / training_epoch_check | 允许 | `71fd0cb4461559f041b4d4d4c5acc6cdb16ae294807c01499c109a17932a49c1` | `f7abfe45b206f4b34535c6e7826944c5b26139d907756e9a374561cdbe75267e` | T7 ended-training predicate; running limit unchanged |
| cl286_preflight.py / preflight_journal | 允许 | `33dc9de2517c4a1ccf565f3509bad667f003a26bd7211a5ddf7af3c67082fbe3` | `c5a67d30df6ee0707213be223bec935dbb98ff0e099d2ac5f0fd11d739979ffa` | T2 file receipt/ack |
| cl286_preflight.py / run_preflight | 允许 | `aa0c3d8c08c4ae6d39f6f85f1375ab421eb94abf50f7e236f7808850ba15fcd2` | `63a393e9bacec4129e60a09217143a99cc7ebf41ee745ed22ae4e1a721478382` | T5 step orchestration/continuation |
| cl286_preflight.py / run_preflight.step | 允许 | `ccd8f37d7238d0293c3211f510ababdae225222f808fd82ad256d2cb11925c95` | `c5a3d7f87b7810ea3d941f1cad68fd1622a8c0981d5358ecc6658da060e5fad8` | T5 durable passed-step reuse |
| cl286_preflight.py / run_preflight.prepare | 逐字节不变 | `ad48b1d7062af679d2b1f87508dc9902643327d5b0e2f6822a9c06034509bdd0` | `ad48b1d7062af679d2b1f87508dc9902643327d5b0e2f6822a9c06034509bdd0` | byte-identical required |
| cl286_preflight.py / rehearsal_roles | 逐字节不变 | `c56cb547bbd1f05175192f23bb061ea36485a864dd2d021b24debe8db32d10e6` | `c56cb547bbd1f05175192f23bb061ea36485a864dd2d021b24debe8db32d10e6` | byte-identical required |
| cl286_preflight.py / rehearsal_roles.SyntheticTruth.__init__ | 逐字节不变 | `692cb450f73d8af6fc08ea247920e04ea2fa6311d79182e97bcfdbb7f7a96d6f` | `692cb450f73d8af6fc08ea247920e04ea2fa6311d79182e97bcfdbb7f7a96d6f` | byte-identical required |
| cl286_preflight.py / rehearsal_roles.SyntheticTruth.synthetic_identity | 逐字节不变 | `24279053823e0b6c188294400192edafe1a7b5017b19da767f428f3c06bdb68c` | `24279053823e0b6c188294400192edafe1a7b5017b19da767f428f3c06bdb68c` | byte-identical required |
| cl286_preflight.py / rehearsal_roles.SyntheticTruth.get | 逐字节不变 | `737c0e02ae4d02ca6b7a619f8a7059ac8788c09565d5e172c304c3253a1de78e` | `737c0e02ae4d02ca6b7a619f8a7059ac8788c09565d5e172c304c3253a1de78e` | byte-identical required |
| cl286_preflight.py / synthetic_originals | 逐字节不变 | `2ebc8b6dc8bfd13e8181ff18121dba3585727801da834e92afe9b1c6e8bcdf25` | `2ebc8b6dc8bfd13e8181ff18121dba3585727801da834e92afe9b1c6e8bcdf25` | byte-identical required |
| cl286_preflight.py / rehearsal_worker | 逐字节不变 | `17d0dee86c3c8389f386726ff16fe90291dded745cb069750c38eabb96bdb489` | `17d0dee86c3c8389f386726ff16fe90291dded745cb069750c38eabb96bdb489` | byte-identical required |
| cl286_preflight.py / rehearsal_worker.inventory | 逐字节不变 | `8e61ac314da0cdb0c8b5e9554cf8f7c8e211eb413364897e3ae32bc5288b0f51` | `8e61ac314da0cdb0c8b5e9554cf8f7c8e211eb413364897e3ae32bc5288b0f51` | byte-identical required |
| cl286_preflight.py / rehearsal_worker.Collect.send | 逐字节不变 | `f7c5f5181c808a47a76c47ac084ce7834dc76e766bf68ccee032d04e6b5b324c` | `f7c5f5181c808a47a76c47ac084ce7834dc76e766bf68ccee032d04e6b5b324c` | byte-identical required |
| cl286_preflight.py / rehearsal_worker.Collect.close | 逐字节不变 | `fd2940545509e1b69f0f1431efd3688f69c90f328c0d0c5e359c47a07bc88500` | `fd2940545509e1b69f0f1431efd3688f69c90f328c0d0c5e359c47a07bc88500` | byte-identical required |
| cl286_preflight.py / rehearsal | 逐字节不变 | `83c120bf69ea49429294dad3c8814967a163d2b12080e4ad14b772fa8475f13b` | `83c120bf69ea49429294dad3c8814967a163d2b12080e4ad14b772fa8475f13b` | byte-identical required |

cl286_preflight.py 新增函数（传输 / 接续或 T7）：`run_preflight.perform_rehearsal`, `run_preflight.save_check`, `training_process_present`。

## 断言调整：逐条旧 / 新 / 依据

用户在本会话明确授权只调整传输行为与范围断言；原文留在 USER_ASSERTION_RULING.json。以下列出所有有语义调整的继承断言，包括期望值仍为 True 但读取证据方式变化的项目。

| 断言名 | 旧期望 / 方式 | 新期望 / 方式 | 派发及授权 |
|---|---|---|---|
| success255 CLI exit | 启动 SSH 返回 255，控制端退出 255 | 原进程还在时重连并完成；死进程无完成报告时 rc=1 且写本机停止报告 | T3/T4；用户第 (1) 类 |
| stop stderr drained | 单个 run.stderr.txt >65536 字节 | 短连接证据中的 stderr 文件总量 >65536 字节 | T1/T3；用户第 (1) 类；阈值未变 |
| preflight stderr drained | 同上 | 同上 | T1/T3；用户第 (1) 类 |
| success255 stderr drained | 同上 | 同上 | T1/T3；用户第 (1) 类 |
| journal acknowledgement | 从标准输入读取原 ack | 从身份匹配的原子 ack 文件返回原 ack | T2；用户第 (1) 类 |
| journal wire format | stdout 的 CL286_ACCESS JSON 等于回执 | journal 文件中 payload 等于同一回执 | T2；用户第 (1) 类 |
| wrong acknowledgement rejected | 旧 stdin 应答错误文本 authoritative log acknowledgement failed | 文件应答身份不符文本 acknowledgement does not identify this receipt | T2；用户第 (1) 类 |
| protected source unchanged cl286_truth.py | 整文件与前版相等 | 仅列明函数可改；其余 9 个原函数逐字节相等；数值访问块和汇总块另外相等 | T1/T2/T4/T5；用户第 (2) 类 |
| all prior config values unchanged | 去除修订 03 已增项目后等于修订 02 | 同样比较，再剥离 T6 明示新增 transport；另与修订 03 全配置比对，除 T6/T8 外原值完全相等 | T6/T8 的范围检查；原配置数值不变 |
| exactly three authorities appended | 相对修订 02，修订 03 新增依据恰为 3 | 原修订 03 子集仍恰为 3，另单独断言修订 04 只新增指定 2 份且 SHA 相等 | T8 的依据追加与回执元数据；不是访问或分析计数变更 |
| authority copied exactly CL168 2037 许可裁定 | 从固定 amendment03_authority 取原文件核 SHA | 从该条原路径所属目录取同一文件，期待 SHA 不变 | T8；原三份依据未改 |
| authority copied exactly 桌面 2039 门槛裁定 | 从固定 amendment03_authority 取原文件核 SHA | 从该条原路径所属目录取同一文件，期待 SHA 不变 | T8；原三份依据未改 |
| authority copied exactly 修订 03 派发 | 从固定 amendment03_authority 取原文件核 SHA | 从该条原路径所属目录取同一文件，期待 SHA 不变 | T8；原三份依据未改 |

其余原断言表达式保持原样（或仅修订字样替换）。新增四条原生 Windows 幂等/冲突检查与两份依据的 24 条元数据检查是新增覆盖，没有替换原断言。原 1270 条中的运行时文件 SHA、临时路径等不是固定数学 oracle；仍使用原来的相等关系，具体旧值、新值与分类全部列在下面。

| prior_id → current_id / 断言 | 旧记录的期望 | 新记录的期望 | 依据 / 分类 |
|---|---|---|---|
| 613 → 613 / preflight complete: preflight complete production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 623 → 623 / preflight a: preflight a production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 629 → 629 / preflight b: preflight b production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 635 → 635 / preflight c: preflight c production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 641 → 641 / preflight d: preflight d production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 647 → 647 / preflight e: preflight e production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 653 → 653 / preflight f: preflight f production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 659 → 659 / preflight g: preflight g production files unchanged | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 665 → 665 / preflight input a: preflight input a no production path writes | 完整结构共 246 项；规范化 SHA-256 `193354f395c702200defbff80fc0bc277a0d464fca863eb864d84f37617b88cb`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `ebef0933df1a40535a20d3a057ef7a903073a3d4d267401612a05f5cbfe8fe70`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Same 246-file baseline and same corruption suffix on one synthetic NPZ; filesystem enumeration selected N1/20261006/0/w/0.npz previously and N1b/20261006/3/w/5.npz now. Before/after no-write equality assertion unchanged; CORRUPTION_TARGET_COMPARISON.json |
| 671 → 671 / preflight input b: preflight input b no production path writes | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 677 → 677 / preflight input c: preflight input c no production path writes | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 683 → 683 / preflight input d: preflight input d no production path writes | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 689 → 689 / preflight input e: preflight input e no production path writes | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 695 → 695 / preflight input f: preflight input f no production path writes | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 701 → 701 / preflight input g: preflight input g no production path writes | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 246 项；规范化 SHA-256 `56c9c39f1d1388c9401c41d0b2f76169e43cbd57ab1f2e38d83215e6139ff3b3`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged |
| 711 → 711 / controller preflight: preflight local/remote report hash | "'d8503730cca75b837a70e9c31652299e3017942f9cc53d22871f483854d191b7'" | "'6b4de906f941072eed7fb535119107275f61c764ef2e8aaf2556d6ecdf1f321f'" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 715 → 715 / controller success255: success255 CLI exit | "255" | "0" | T3/T4 + user ruling (1): reconnect to the still-running launched process; stop only if dead without completion |
| 718 → 718 / controller success255: success255 local/remote report hash | "'c58334820cb760d034a4783b1d041f0ca5382819e1bd58242e1ff8cade375330'" | "'87dd0a6991a7de91da61dd9707d465d3e268926bc83d301ddaf32ad481f3dbdc'" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 721 → 721 / windows journal: A1 receipt SHA chain and number | ["e62818df45aef46e4774cf6ef3f3ff6268789b8732073e29cc701203dc9db336", "abbb67c40f6f8dfa7c1a38c69ec60ff7eef5061b95621e4f73bfc51d00361dba", 9] | ["e62818df45aef46e4774cf6ef3f3ff6268789b8732073e29cc701203dc9db336", "adb663e931c73ea8f68a0bf9458966875a45b795ef06244c47a2d7705959162c", 9] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 724 → 724 / windows journal: A2 receipt SHA chain and number | ["abbb67c40f6f8dfa7c1a38c69ec60ff7eef5061b95621e4f73bfc51d00361dba", "34769bad49612f92e56f09ceab388a0e2d75ed37de61e03fa3f6d6083f7f66e9", 10] | ["adb663e931c73ea8f68a0bf9458966875a45b795ef06244c47a2d7705959162c", "3f4555a483e9aaac3efbf25734700750c00c31cf1244e18932d957748ae47a61", 10] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 727 → 727 / windows journal: A3 receipt SHA chain and number | ["34769bad49612f92e56f09ceab388a0e2d75ed37de61e03fa3f6d6083f7f66e9", "35b701a2c4f4f7b71f6beb10e5757c0f6262ddc35c7ab3417e66a923169ace17", 11] | ["3f4555a483e9aaac3efbf25734700750c00c31cf1244e18932d957748ae47a61", "593d95f6e0d4f67383aa3653f01316e8df54c88240c8f22cf93f7bf0d58422b1", 11] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 730 → 730 / windows journal: B1 receipt SHA chain and number | ["35b701a2c4f4f7b71f6beb10e5757c0f6262ddc35c7ab3417e66a923169ace17", "d1fdbc02f402883b7f89278432b6b168c849bfc7416d492d7d3decdcaaff3f88", 12] | ["593d95f6e0d4f67383aa3653f01316e8df54c88240c8f22cf93f7bf0d58422b1", "1abc53077e1a2892a93f622f4ef28d2d775ef3c3d1f6fd400a1e7598cfc2d149", 12] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 733 → 733 / windows journal: C1 receipt SHA chain and number | ["d1fdbc02f402883b7f89278432b6b168c849bfc7416d492d7d3decdcaaff3f88", "507b925f1874757f4fbff11713f0d1fd674f156ddc388b7c15445d79fe4e29a0", 13] | ["1abc53077e1a2892a93f622f4ef28d2d775ef3c3d1f6fd400a1e7598cfc2d149", "80cffe1426a91892acbed8d997d3cccd1c2f4e8126ce6d9b18245134a941ba58", 13] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 736 → 736 / windows journal: B2 receipt SHA chain and number | ["507b925f1874757f4fbff11713f0d1fd674f156ddc388b7c15445d79fe4e29a0", "734069174688cff574f09ae0e05122f9408c798fff639a6b54b2aee904b20df3", 14] | ["80cffe1426a91892acbed8d997d3cccd1c2f4e8126ce6d9b18245134a941ba58", "fc5a667ecceff2217069da5c94acbf8fe59073bc43e4e5507a5730e15f2ce39e", 14] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 739 → 739 / windows journal: C2 receipt SHA chain and number | ["734069174688cff574f09ae0e05122f9408c798fff639a6b54b2aee904b20df3", "8949fddfd6b441aede6a49997f2eaf5d82c24980c80bffaa98227380026b0352", 15] | ["fc5a667ecceff2217069da5c94acbf8fe59073bc43e4e5507a5730e15f2ce39e", "773d002d7290de7c87178fbb85864f98ae279441dc5b00fdeada348edf1e1874", 15] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 742 → 742 / windows journal: B3 receipt SHA chain and number | ["8949fddfd6b441aede6a49997f2eaf5d82c24980c80bffaa98227380026b0352", "8f3503629280e0a74f26f53beacb96a8b32f4f6e7a2188656b522d31c0484328", 16] | ["773d002d7290de7c87178fbb85864f98ae279441dc5b00fdeada348edf1e1874", "4f510e10852fec2d54c9ddc13d2b17dfb1b3a10a24370673e8a751cc63f73b1c", 16] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 745 → 745 / windows journal: C3 receipt SHA chain and number | ["8f3503629280e0a74f26f53beacb96a8b32f4f6e7a2188656b522d31c0484328", "f0e8ef189312d15b898f560097712eb0dd32cece19eb4cfb10ad5e78f792a368", 17] | ["4f510e10852fec2d54c9ddc13d2b17dfb1b3a10a24370673e8a751cc63f73b1c", "f7056967594acd023efd721b729907aed7cb9d178f67861910cdf19706fb4e00", 17] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 748 → 748 / windows journal: B4 receipt SHA chain and number | ["f0e8ef189312d15b898f560097712eb0dd32cece19eb4cfb10ad5e78f792a368", "5fd813f20457b638e495bbd50adccfeef3287f14d1fb9844fd1cca0b84695083", 18] | ["f7056967594acd023efd721b729907aed7cb9d178f67861910cdf19706fb4e00", "15b5e758174b4033fe1d2b65941ec3136ebca941fa26d9ebf579ebd200002369", 18] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 751 → 751 / windows journal: C4 receipt SHA chain and number | ["5fd813f20457b638e495bbd50adccfeef3287f14d1fb9844fd1cca0b84695083", "7185bd47a5818f23c1df121f459a0b8d1a736d21b8c2561ac96b871fe6ae674c", 19] | ["15b5e758174b4033fe1d2b65941ec3136ebca941fa26d9ebf579ebd200002369", "2b95e9f6b81a6f423fa89f1657ae462d7ea01cb8fa044cd5eb424eed1dad4d71", 19] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 754 → 754 / windows journal: B5 receipt SHA chain and number | ["7185bd47a5818f23c1df121f459a0b8d1a736d21b8c2561ac96b871fe6ae674c", "3579d61ab33122ea4de6791258bfa8cb5f4da4241bc8a67c2bbccac76b1c75c2", 20] | ["2b95e9f6b81a6f423fa89f1657ae462d7ea01cb8fa044cd5eb424eed1dad4d71", "2937be987d32cc9b9a9cf65e832665fe59a83359b56dde727e3fd1b90f9fbdca", 20] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 757 → 757 / windows journal: C5 receipt SHA chain and number | ["3579d61ab33122ea4de6791258bfa8cb5f4da4241bc8a67c2bbccac76b1c75c2", "10939ae6226c1c9a99ad7c993d7865647b421e6eb04d2e162b05b7c8522d897a", 21] | ["2937be987d32cc9b9a9cf65e832665fe59a83359b56dde727e3fd1b90f9fbdca", "93c2d7711bb65484b80e42e850cbccb5aa0ad017c64bf0646a516e57e7f2f1a8", 21] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 760 → 760 / windows journal: B6 receipt SHA chain and number | ["10939ae6226c1c9a99ad7c993d7865647b421e6eb04d2e162b05b7c8522d897a", "5e8434f4fe51dabc0034695eb549508cf25441212ac4890bb437b579fd08bc9b", 22] | ["93c2d7711bb65484b80e42e850cbccb5aa0ad017c64bf0646a516e57e7f2f1a8", "f29141a58bd5b861bbdae5e12521fdc737e35f891f79c26842ade3951536315b", 22] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 763 → 763 / windows journal: C6 receipt SHA chain and number | ["5e8434f4fe51dabc0034695eb549508cf25441212ac4890bb437b579fd08bc9b", "e85d5a8df5bddb6840acf11c69df06a3c76613571cb239d2dcafc3725802f458", 23] | ["f29141a58bd5b861bbdae5e12521fdc737e35f891f79c26842ade3951536315b", "141a18c1d0f9904467fe6c0a47e69eb8baa2ba6627238d4e99e6e8fcb610a265", 23] | T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle |
| 766 → 766 / windows journal: duplicate left journal intact | "e85d5a8df5bddb6840acf11c69df06a3c76613571cb239d2dcafc3725802f458" | "141a18c1d0f9904467fe6c0a47e69eb8baa2ba6627238d4e99e6e8fcb610a265" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 866 → 874 / Windows full M5: A1 raw receipt unchanged | 完整结构共 32 项；规范化 SHA-256 `10b613526af53db8d6494805e2b8ff67dc9a272bd0d6485d6104804deaeb580c`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 32 项；规范化 SHA-256 `a00b17290c61bbdea8d48d2b3b3fd6bd6597aa9420142a39fdc778869a027398`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | T8 + user ruling (1): receipt metadata contains two appended authorities and renamed freeze; every other receipt field unchanged |
| 869 → 877 / Windows full M5: A1 hash chain | "d8c6c020f8e4ff5ee08c32859fe5a1a2dee834c3decfc3bcaa551bb24cc2e9dc" | "1accb6c9552c967f80374f480b0cdfa4795dd14a3c31ce2dbc506b482bfbea67" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 970 → 986 / Windows full M5: B1 raw receipt unchanged | 完整结构共 32 项；规范化 SHA-256 `5c532e2e0f160ab33536009a6128f9efebb495aa31a862fd153a2dc4a042c98f`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 32 项；规范化 SHA-256 `5e4f9ac8f00217492ecd67e64aba615e14968ea8864fcd80b1360e99d9517972`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | T8 + user ruling (1): receipt metadata contains two appended authorities and renamed freeze; every other receipt field unchanged |
| 973 → 989 / Windows full M5: B1 hash chain | "915d8a136de74996223bfc72d36b5781d351d7c7c51c1b5599f13b54ceaa3b3e" | "c3e4b37b0b0a777309509feaf6d05b44b6899e8eab766bc762546881f4ac2dff" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 1075 → 1099 / Windows full M5: C1 raw receipt unchanged | 完整结构共 33 项；规范化 SHA-256 `d2a854678072647c56b8c8d1d8227e6405d15705eff3d768272fad355fa7144a`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | 完整结构共 33 项；规范化 SHA-256 `8d92f43d0f42857290b096200e21f4b926a40ad31b34a794a3456a131c1483c4`。全部原值见 INHERITED_1270.json 对应 prior_id 的 prior_expected / current_expected。 | T8 + user ruling (1): receipt metadata contains two appended authorities and renamed freeze; every other receipt field unchanged |
| 1078 → 1102 / Windows full M5: C1 hash chain | "f774828a85db7d9e405ea6f40c14f42c1af6cda00816f0f17de00d25b4364abf" | "c84120a4d7a8ad831c606b4b05751cff17b8ee2653cde9460387f8d6572a06c1" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 1082 → 1106 / Windows full M5: exclusive read leaves log bytes unchanged | "f774828a85db7d9e405ea6f40c14f42c1af6cda00816f0f17de00d25b4364abf" | "c84120a4d7a8ad831c606b4b05751cff17b8ee2653cde9460387f8d6572a06c1" | Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed |
| 1099 → 1127 / guard probes: duplicate header blocked | "invalid CSV schema at /mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment03_work/tmplbxjvfer/bad.csv" | "invalid CSV schema at /mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/tmpqkc7q7sc/bad.csv" | Fresh local fixture directory; duplicate-schema rejection and basename unchanged; assertion expression unchanged |
| 1102 → 1130 / guard probes: wrong acknowledgement rejected | "authoritative log acknowledgement failed" | "acknowledgement does not identify this receipt" | T2 + user ruling (1): mismatched file acknowledgement rejected by envelope identity |
| 1261 → 1339 / function scope04: truth.py changes limited to permitted functions | "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9" | true | T1/T2/T4/T5 + user ruling (2): permitted function list plus byte hashes of all other functions; FUNCTION_SCOPE04.json |
| 1264 → 1291 / revision03: runtime only archive-name replacement | "316ac9c857e4379921db7750b04866b41ab6011f200365d224aa02a99a4f08aa" | "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f" | T8: runtime byte comparison permits only amendment02_deploy.tar -> amendment04_deploy.tar |

## 迭代记录、复审边界

早期本地失败与结果未被删除，也未计入最终通过：心跳替换时的 exists/open 竞态改为直接可选读取；接续等待新 launch.request 以避免误读上一代 paused terminal；开发中源码变动触发过旧夹具身份拒绝，最终重跑记录了整个批次前后源码 SHA 一致。WSL 临时目录的测试路径白名单遗漏已修正，完整合成输入在尚未启动任何模拟远端前被复用，保留了原失败记录。
Windows 挂载盘与本机 Linux 临时盘的遍历顺序不同：14 份文件摘要字典只是 repr 顺序不同，各项实际相同；另一个损坏注入用例原代码以 next(rglob) 选一份合成 NPZ，目标随顺序变化。已核验两次共同的 246 份原始摘要、同一个追加损坏字节串、每次恰一份损坏目标，以及测试前后不写入的原断言；没有更改该断言或任何分析期望。
最初 Windows 挂载盘上的全规模夹具构建在任何模拟远端启动前停止并留存 BUILD_RELOCATION.json；随后在本机 /tmp/cl286_amendment04_tests 完成。所有选定最终测试的完整证据已归档回 D:，不是在 241 上运行。
覆盖率只纳入最终生产源码 SHA 匹配的跟踪；每条未观测行及证据限制列于 COVERAGE.md。强制退出可能来不及写 trace，未观测不等于确认未执行；没有声称全部分支均已覆盖。全部最终断言与其文件摘要在 ACCEPTANCE.json。

修订 03 运行编号 `20261119T235215-1795103535043575700` 的本机最新状态快照：
```json
{
  "at": "2026-11-20T01:38:01.745850+08:00",
  "exists": true,
  "stages": {
    "a": {
      "status": "通过",
      "seconds": 5498.467187228613
    },
    "b": {
      "status": "通过",
      "seconds": 48.69867014605552
    }
  },
  "final_report": false
}
```

该旧运行未由修订 04 停止或重启。新派发要求的独立复审尚未发生，所以未生成修订 04 冻结、部署包或 v3 绑定；也没有修订 04 正式 a–j 预检结果。T8 中 v3 的逐项绑定复核及两份依据的 241 复制核对须在后续已授权冻结部署阶段完成。
与原“只改版本字样”测试条款的差异仅为本会话批准的上述传输/范围调整，以及 T8 要求的依据元数据；没有修改分析、计数、门槛、15 次预算、一次打开、容量或运行中 30 分钟的原断言。
