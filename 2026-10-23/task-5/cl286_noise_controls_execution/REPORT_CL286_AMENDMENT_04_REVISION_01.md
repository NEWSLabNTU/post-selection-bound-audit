# CL286 修订 04 Revision 01 回报

结果：九项 MUST 已修正；本机最终验收通过。原有 1,540 条断言全部重跑并逐一映射，合并后共 4495 条通过。只完成源码、本机合成测试与回报，等待原复审会话做消解核对；本回报不构成发行或 truth 授权。

完成时间：2026-11-20T11:49:13.436343+08:00。本次未连接 241，未读取开发集 H5、未向正式访问日志追加；未冻结、部署或生成正式 v3。修订 03 运行未查询、未触碰，其当前状态不作推断。

## 派发与保留基线

| 输入 | SHA-256 |
|---|---|
| `cl391_cl286_amendment04_revision01/PROMPT_CL286_AMENDMENT_04_REVISION_01.md` | `5e62261afb45e9017787e37c0d9709579cd7265a1fa736fd659e78569a3a8910` |
| `cl388_review_cl286_amendment04/REVIEW_CODEX_CL286_AMENDMENT_04.md` | `7ff6021a2effa54ee38f47cedbd645ce7972ce0d4aebadaafbd9e19f0efb10ad` |
| `cl377_cl286_amendment04/PROMPT_CL286_AMENDMENT_04_DISPATCH.md` | `25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798` |
| `cl377_cl286_amendment04/SUPPLEMENT_01_AMENDMENT_04_TEST_CONFLICTS.md` | `fc66c0637307050b4793a1a61c93670fdac3f0287d8c08adf684550cb312dc35` |

修订前源码、原验收及旧回报完整保留于 `amendment04_revision01_baseline/`；清单 `amendment04_revision01_checks/BASELINE.json` SHA-256 `3a3d2b3988ce642e33024b66a671d6d18c938a464841a13e30776bc174ac0b0a`。原 1540 项 ACCEPTANCE SHA-256 `30a600a0f4a600c5d4a6eded8d629e7e4d7b30a4373425403ca1b0646795a109`。

## 九项消解

### 1 先对账后接续

`amendment04/cl286_controller.py:442` `main`；`amendment04/cl286_truth.py:299` `reconcile_accesses`；`amendment04/cl286_truth.py:275` `continuation_eligible`。

attach/continue 先处理已发布回执、孤立 actual、draft/open 无 actual 三种证据，停止或不确定访问也记账。对账只读访问元数据，不读结果载荷；完成记账与 ACK 后才单独判断是否能重启。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 mid_open | 7 |
| revision01 parent_after_marker | 7 |
| revision01 parent_after_actual | 14 |
| revision01 worker_after_actual | 7 |
| revision01 parent_before_journal | 14 |
| revision01 timeout | 14 |

### 2 构造函数空档

`amendment04/cl286_truth.py:679` `interrupted_receipt`。

草稿存在而完整打开标记缺失时 opens=None，明确“可能已打开，次数不明”，保留草稿/标记的长度与摘要，不自动再开。cl286_runtime.py 的 Access 打开、get、关闭与计数代码全字节未改。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 constructor_exit | 9 |

### 3 日志残写恢复

`amendment04/cl286_controller.py:85` `append_receipt`；`amendment04/cl286_controller.py:114` `durable_local_record`；`amendment04/cl286_controller.py:148` `recover_pending_append`。

写入前持有原生日志锁并发布待写记录（原长度/SHA、编号、时间、完整条目字节与 SHA）。恢复仅补与该记录完全一致的缺失后缀；前缀或尾部冲突即停，不截断旧文本。Windows 用 MoveFileExW WRITE_THROUGH，Linux 发布后同步目录。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 torn | 1841 |
| revision01 Windows recovery | 693 |

### 4 DATA 接续文件

`amendment04/cl286_truth.py:79` `persist_role_result`；`amendment04/cl286_truth.py:104` `recover_role_result`；`amendment04/cl286_controller.py:175` `receipt_text`。

约简标量放到绑定 DATA/continuation/确定性身份目录，先验容量和目录归属；WORK 只存路径、SHA 与角色/冻结/绑定身份。恢复校验精确目标路径。A 的两处“无文件”说明已更正，控制端固定取回名单不含 result 载荷。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 data | 7 |
| Windows full M5 | 349 |

### 5 原训练进程身份

`amendment04/cl286_preflight.py:312` `training_process_present`；`amendment04/cl286_preflight.py:326` `training_epoch_check`。

PID 588710 必须非僵尸、命令行含绑定 run ID，且有结束记录时启动时间早于该记录 mtime。没有结束记录时仍不宣告训练结束；若原进程也不在则明确报无法证明已结束，状态不是训练暂停。活跃训练 >1800 秒停止、恰好 1800 秒通过的规则保持。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 process | 28 |
| transport04 training completed guard | 7 |
| transport and environment | 11 |

### 6 进程组身份

`amendment04/cl286_truth.py:122` `process_identity`；`amendment04/cl286_truth.py:139` `same_process`；`amendment04/cl286_truth.py:147` `group_present`。

只读 /proc 的 boot ID、出生 ticks 与 session；真实子进程仍在时阻止接续，重启或号码复用不当作原进程组。分离启动还传递本次 request 的 owner token，核对同会话后代继承的该字段，覆盖旧 leader 已消失后的组号复用。权限不足保守拒绝，不向训练或进程组发信号。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 process | 28 |

### 7 启动和准备事务

`amendment04/cl286_truth.py:212` `startup_lock`；`amendment04/cl286_truth.py:222` `reconcile_launch`；`amendment04/cl286_truth.py:342` `RunSession.__enter__`；`amendment04/cl286_truth.py:267` `no_role_attempt`。

先留同身份启动意向；启动锁串行化请求、历史和当前记录，恢复当前记录的写操作另持运行锁。已提交请求只返回原代次，历史不改。无任何角色尝试且 launch 身份一致时可补完不读真值的准备；证明不了则拒绝，不删目录。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 committed | 4 |
| revision01 startup_directory | 13 |
| revision01 startup_intent | 13 |
| revision01 startup_request_intent | 13 |
| revision01 startup_request | 13 |
| revision01 startup_history | 13 |
| revision01 startup_current | 13 |
| revision01 startup_heartbeat | 13 |
| revision01 startup_before_prepared | 13 |
| revision01 startup_prepared | 13 |
| revision01 preflight_identity | 10 |

### 8 预检 e 独立尝试

`amendment04/cl286_preflight.py:464` `run_preflight.perform_probe`。

每次未完成 e 用 e_attempts 下的新目录，保留旧探针；已通过的 a–d 不重做。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 probe | 11 |
| lifecycle04 preflight_continue | 10 |

### 9 CL168 输出事务

`amendment04/cl286_truth.py:776` `cross_transaction`；`amendment04/cl286_truth.py:740` `cross_output_verified`。

先落带输入 SHA 的尝试身份；完整 out 通过包装器文件集合、staging 字节、原程序/种子/输入身份、m 一致性和 RECON/RUN_CHECKS 验证后采纳。未完成的任务自产目录归档保留，再创建新目录重跑包装器；B/C 不重开、不改输出，角色/vendor 数值代码未改。

| 测试情形 | 通过断言数 |
|---|---:|
| revision01 cross_staging | 15 |
| revision01 cross_authorized | 15 |
| revision01 cross_promoted | 15 |
| revision01 cross_checkpoint | 15 |

## 应答超时

`amendment04/cl286_truth.py:386` `RunSession.__exit__` 写独立 `ack_timeout`；预检 i 的超时也与真正失败区分。直接 `--continue` 先补记账和应答，再核查所有已尝试角色都完成；不得用这种状态绕过未完成访问。测试确认原 envelope/期限、STOP 报告、旧代次 timeout 终止记录保留，最终总预算仍为 15 且每角色只开一次。生产默认等待 24 小时未改；为了实际覆盖到期路径，合成夹具缩短等待时间。

## 范围、断言与证据

四文件逐函数证明同时列出旧/新摘要、行号、改动依据、新增与删除清单；删除函数为零。runtime、analysis、roles、constructed、config、vendor 与既有依据均逐文件不变。未许可函数逐字节不变；run_role 仅有 DATA 持久化区块与 A 说明两处传输层替换。原分析、计数、容量、每角色一次、15 次总预算和活跃训练 30 分钟断言未放宽。

所有最终 Linux 组均固定并核对源码 SHA，完整输入/日志/检查点/逐步状态/轨迹归档于 `amendment04_work/revision01_verified/`。Windows 原有 47+349 项采用原生 Python，新增原生日志测试另含 693 项恢复/并发断言。完整规模 2915/2455 合成预检保留原判据；C/CL168 的合成停止状态按原验收如实保留，不把它冒充完整 15 次研究结果或研究规模耗时结论。

开发调试期间的混合源码试跑、过短合成 ACK 时限试跑和旧 A 描述断言失败均保留，但不计入最终 ACCEPTANCE。最终只纳入列明的通过记录；正式组无源码漂移。完整断言期望差异（含摘要/临时路径的重取值）及表达式差异均单列，未用整类放宽掩盖数值变化。`tests/revision03.py` 的 `len(added[:3])` 历史改动及 T8 两条与总增量恰为 5 的补强证明已写入差异表。

| 交付证据 | SHA-256 |
|---|---|
| `amendment04_revision01_checks/SOURCE.diff` | `878bf99acacb01b05a3f97b3b84275f6e904391e72f6925df423382795d17ee7` |
| `amendment04_revision01_checks/CHANGED_FILES.json` | `24b5de9753305708bdb285997fe0fa985f7e6ff5707ae53381127bb41dac7f81` |
| `amendment04_revision01_checks/SOURCE_REVIEW_CANDIDATE.json` | `8d76daa521d1fa7323821ee97eb4f7d145c7af43470e738b19303c3b2b45c52d` |
| `amendment04_revision01_checks/FOUR_FILE_FUNCTION_SCOPE.json` | `a47fde5051f5726674519351dbbe06f8c72e378c71ae7001b01a874e347aecc2` |
| `amendment04_revision01_checks/ACCEPTANCE.json` | `83d8bfe8dc0a76e52c9a79a683454a6a9fb2f430d028f7036f5efd42f1a5e630` |
| `amendment04_revision01_checks/INHERITED_1540.json` | `895a0c90bc033833c0d6010fb9af1a23b4255de76ca40a9966ed409dd1e31314` |
| `amendment04_revision01_checks/ASSERTION_SOURCE_DIFF.json` | `62b29e2510fe933b0f6e5634502c095aef16bc7235855a08aaaf7736cd32c783` |
| `amendment04_revision01_checks/ASSERTION_CHANGES.md` | `9e8d809b477f45b65f605157460b3373f03526f1f6032501996f73827ebe65c6` |
| `amendment04_revision01_checks/LINE_AND_BRANCH_EVIDENCE.json` | `30a8af320016d55eb21131597b558568f2debfb859c9209efeff730eb5e015e5` |
| `amendment04_revision01_checks/COVERAGE.md` | `e98eb3b32d8bf12725f5de4c40f78721f26b845c7a42a3c2f1a2b69be06609db` |

正式访问日志之前/之后均为第 46 条，SHA-256 `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`；没有新增条目。当前 `amendment04/manifest.json` 保留原字节，不能拿它启动本次新源码；它必须在审查后按发行程序重新生成。

## 发行程序与边界

`RELEASE_PROCEDURE_AMENDMENT_04.md` SHA-256 `e862e1f1db970693c3db493f03e08c85f22d0f70e4439c44065aedbb1087cecf`。程序给出构建者/核对者、两个脚本及精确 SHA、成员表、独立审批输入、命令和“源码→manifest→tar→签署冻结→v3”的顺序，并在未经复审的源码/脚本变化时拒绝。构建/核对脚本本次仅静态解析，未运行发行；实际成员提取、两端安装核对及非真值绑定重核留给后续获准发行。

与本派发不符之处：无已知越界。证据限制：本机桩 SSH/合成数据不能证明 241 的实际挂载权限、训练状态、真实文件系统原子性、网络时序或正式预检结果；覆盖文件明确列出未获最终轨迹命中的行。后续真实环境核查、冻结部署与 truth 均等待各自授权，本次到此停止。
