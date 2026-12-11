# CL286 修订 04 修订派发 02 回报

完成时间：2026-11-20T13:12:47.511752+08:00。第 12–17 条本机修正与验证完成；原有 4,495 条逐一重跑且全过，新增 330 条，共 4825 条全过。源码仍为待复审候选，未正式冻结或部署。

## 派发与约束

本次派发 `cl401_gate_v0_5_drafts_and_cl286_resolution/PROMPT_CL286_AMENDMENT_04_REVISION_02.md` SHA-256：`2902a0d5a53221b152ac141a37547820012aaf76e6d0f0a40b1e1febb5e50c68`。
三个指定输入均核对相符：解决核对 `241d6bf7fd87a9293d3cba06b8c5473cf2429620b434c2ff2e725f343ec688f2`；修订派发 01 `5e62261afb45e9017787e37c0d9709579cd7265a1fa736fd659e78569a3a8910`；把关记录 `edca0330aa87971e632663b9acf03f3abf58a37d3fbb8924e3c7a8fdf729a528`（内容只读第 2 节）。

开工时将原 `amendment04` 的 54 个文件原样留在 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_baseline`，逐文件摘要清单在 BASELINE.json。本次 diff 直接以该目录为基准，无额外 amendment04 层。未使用 skill、子代理或多代理；未连接 241，未读取真值或开发集 H5，未追加正式访问日志。全部动态测试使用本机合成数据、测试 SSH 替身和自建目录。

## 第 12–17 条逐项结果

| 条目 | 函数与行为 | 对应实际路径测试及结果 |
|---|---|---|
| 12 待补记录归属 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:85`；append_receipt、recover_pending_append、durable_local_record。规范路径为 `os.path.normcase(str(Path(path).resolve()))`，UTF-8 SHA-256 前 16 位；Windows 依原生规则规范大小写/分隔符，Linux 合成测试用其原生规范路径。目录固定为本任务 access_log_pending，文件名和 JSON 字段不变，仍在日志写锁内提交与恢复。 | revision02 pending_paths；Windows simultaneous recovery：日志在合成任务外，待补记录及新建文件在合成任务内；日志旁无新文件，原前缀只追加。原有 1,841 条逐字节断裂检查及 693 条 Windows 边界/并发检查全过。 |
| 13 预检只读 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:331`、`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:350`、main。默认检查只读；真值入口显式 recover=True。预检桌面检查前即读原始日志摘要，失败与 finally 使用同一摘要。 | revision02 readonly 8 条：真实 controller --preflight 入口带有效待补事务及不完整 UTF-8 尾巴，退出 1，明确报“有未完成的日志追加，须先做真值阶段的对账”；起止摘要和每个字节相同，无恢复、无远端调用。继承 revision03 容量失败路径也保留 entry SHA，容量门槛不变。 |
| 14 进程归属筛选 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:122`、same_process、group_present、starter_present、process_paths、process_metadata。UID/stat 先于可选元数据；不同会话/较早出生/不同 UID 按派发跳过；空请求不枚举；可疑进程读权限失败点名 PID；枚举失败显式拒绝。 | revision02 process 经原 transport_operation 的 launch/reconcile 与原 acknowledge_snapshot：死运行加无关受限进程只记一次孤儿访问；匹配子进程环境/同 UID 命令行不可读均点名 PID；枚举失败明确停止，signal/killpg 计数均 0。first_launch 经真实 CLI/派生进程完成 15 个合成角色，空启动请求未枚举 /proc；原 28 条进程检查全过。 |
| 15 冻结签署时间 | 两个发布脚本，生产 freeze_time 与 receipt_text 原文未改。JSON signed_at 在生成冻结记录时取当前带时区时间，source_approved_at 单独记录源码批准时间。核对器强制独立钉住 approval SHA，并逐项比对批准人、审批 SHA、源码快照 SHA、两脚本 SHA、构建/核对身份和审批引用。 | 一次性合成元数据脚本原样复制后实际构建、提取及独立核对，22 条全过。生产 freeze_time 读到 `2026-11-20T04:54:43.259675+00:00`，在实际构建起止区间内；生产回执包含该时间，无 synthetic fallback。9 类身份/摘要篡改与错误审批 SHA 全部被拒绝。仅在 amendment04_work/revision02_release_metadata1/disposable 产生虚构材料，无正式冻结。 |
| 16 应答到期专用类型 | `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:454` 唯一抛出 AcknowledgementTimeout；RunSession.__exit__ 和 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_preflight.py:383` 的 i 分类仅认该类型。 | revision02 expiry/preflight_expiry：原 FileJournal deadline 导致 ack_timeout / 应答超时；包装原文件写入注入无关 I/O TimeoutError 导致 failed / 失败，不能自动接续；真实预检 a–h 正常通过且开发集 opens/gets 为 0。 |
| 17 原实现中途故障 | 生产数值、角色、wrapper 和 cross_transaction 未改；只在测试夹具包住写入、sendfile、rename、/proc 读操作注入。 | payload_unlogged：控制端先断开；A1 完成、载荷损坏时仍确认日志为第 4 条且无应答。随后直接 --continue 首次补为第 5 条并确认回执，再拒绝载荷且 A1 不重开、A2 未开始。另保留完成后控制端已经补日志再损坏的 payload 用例。marker：原 opened.json stream.write 半途 fsync 后退出，保留残缺 JSON、登记“可能已打开，次数不明”，拒绝重开。Windows：原 append_receipt 的原生写锁内写出半个 UTF-8 后进程退出，八个原生写入者同时恢复/追加 A1 与 A2，各只一条。r02_staging / r02_copy / r02_promote：原 wrapper 写入、原 shutil.copyfile 的 os.sendfile、原 Roles.cross 的正向 os.rename 后分别终止；前两项归档原残片后重做 wrapper，完整升级项直接采纳；B/C 回执/产物摘要保留，15 次单开单关计数保持。 |

第 17 条没有以预摆残目录或将 out 反向改名冒充新覆盖；原有近似故障用例仍作为 4,495 条的一部分保留重跑，新增用例另列。故障后的检查与接续均走原控制/真值函数。

## 四文件函数级范围

仅下列生产函数改变或新增；每个未获准函数均单独按原始函数字节计算 SHA 并相等。整个 cl286_runtime.py 逐字节相等。AcknowledgementTimeout 是新增的专用异常声明，唯一生产抛出位置位于 FileJournal.exchange。same_process 的改动属于第 14 条所需：读取记录 PID 的基本身份时不先读取 cmdline，无法确定基本身份时明确报 PID；没有改角色、分析或训练判据。

| file:line / 函数 | 状态 | 派发依据 |
|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:96` / `append_receipt` | changed | 12 task-owned pending path |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:125` / `durable_local_record` | changed | 12 task containment |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:331` / `inspect_journal` | changed | 13 readonly or explicit truth recovery |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:491` / `main` | changed | 13 preflight entry digest/readonly/finally |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:85` / `pending_directory` | new | 12 canonical path/task-owned namespace |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:350` / `preflight_log_guard` | new | 13 raw entry SHA and finally readonly comparison |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_controller.py:162` / `recover_pending_append` | changed | 12 matching recovery path |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:454` / `FileJournal.exchange` | changed | 16 raise dedicated deadline exception |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:422` / `RunSession.__exit__` | changed | 16 dedicated timeout type |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:171` / `group_present` | changed | 14 session/birth filter and explicit refusal |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:122` / `process_identity` | changed | 14 basic identity before restricted metadata |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:150` / `process_metadata` | new | 14 optional reads with named PID refusal |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:143` / `process_paths` | new | 14 enumeration failure explicit |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:161` / `same_process` | changed | 14 avoid command reads for basic recorded PID identity |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_truth.py:277` / `starter_present` | changed | 14 empty requests/UID before command |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\cl286_preflight.py:383` / `run_preflight` | changed | 16 dedicated timeout type import and i classification |

本次 FOUR_FILE_FUNCTION_SCOPE 共 144 条检查。继承修订 01 的 112 条、原 90 条函数范围与 88 条保护范围检查也全部重跑。原 run_role、run_truth_stage（含内部 run）、freeze_time 均整个函数原样；生产 receipt_text 未改。

## 指定保护段与文件 SHA

| 项目 | 改动前 | 改动后 |
|---|---|---|
| cl286_runtime.py | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` |
| cl286_analysis.py | `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e` | `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e` |
| cl286_roles.py | `98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d` | `98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d` |
| cl286_constructed.py | `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba` | `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba` |
| config.json | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` |
| vendor/cl168_cross.py | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| vendor/wrap_cl168.py | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| authority/CODE_FREEZE_CL286.md | `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f` | `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f` |
| authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` |
| authority/RULINGS_2026-11-19_1658_addendum03_freeze.md | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` |
| authority/SPEC_CL286_AMENDMENT_01_v1_0.md | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` |
| run_role numerical/access/close | `4dd473d788be3dd926e1313f476ad88e19483631c472e8d2ebd2f88801e165b4` | `4dd473d788be3dd926e1313f476ad88e19483631c472e8d2ebd2f88801e165b4` |
| authenticated reporting | `50f7c82565ee0112902c15ad1d33c273a9a9daa6a7ab7603947e875c1ae3047f` | `50f7c82565ee0112902c15ad1d33c273a9a9daa6a7ab7603947e875c1ae3047f` |

数值/访问/关闭保护段在基线第 613–640 行，认证回报保护段在基线第 913–946 行；新源码中的位置及逐字节唯一匹配结果见范围 JSON。15 次预算、每角色仅一次、容量线、数值门槛与运行中训练 30 分钟规则都未改。

## T7 / 第 18 条

T7 三条身份判据不动，training_process_present 与 training_epoch_check 的函数摘要逐字节相等。派发记录用户告知训练于 2026-11-20 10:45:36 结束，另一任务 11:48 的只读轮询记录 PID 588710 已不在且 terminal.json 为 completed_finished。按解决核对情形表，“训练已结束、原 PID 不在”在两种假设下都判已结束。这是派发提供的证据，本次未向 241 再验证；未来预检按届时派发如实记录结束记录与原进程状态。

## 全量结果与断言差异

ACCEPTANCE.json SHA-256：`e8b85861fca9222f8eaaadea777da59a62e332c1cacb3d6785f6ec3740b6368a`。4,495 条旧断言一对一映射，未删除或跳过旧断言；新增 330 条。所有最终部分 passed=True、exceptions=[]。49 条运行记录的期望字段不同，包含新进程 PID、合成路径/时间/摘要重新取值，逐条旧值、新值、依据见 ASSERTION_CHANGES.md 与 INHERITED_4495.json。行为断言改动仅为第 13 条 entry SHA、14 条显式属主错误与获准函数范围；未修改科学/计数/门槛断言。

环境：Windows 原生 Python 3.9.13；本机 WSL Ubuntu-22.04 Python 3.10，BLAS 单线程，完整数值/预检套件 nice 19（短进程元数据及发行元数据检查使用默认优先级）；真实 SSH 由固定本机 fixture 替身替代。进程故障只针对本次启动的合成进程。执行记录与 stdout/stderr/合成运行目录归档在 revision02_verified 各目录；汇总不纳入失败调试批次。调试中修正了测试包装器对 Path.open/关键字参数的覆盖及 JSONDecodeError 断言，并按第 13 条更新旧预检无 access_start 期望；无生产数值修改。

| 结果文件（相对任务目录） | 断言数 | SHA-256 |
|---|---:|---|
| `amendment04_revision02_checks\FOUR_FILE_FUNCTION_SCOPE.json` | 144 | `5c35524ed129be864a47933b9319189696c93f5356c8280e4dd23ad2bad5f12d` |
| `amendment04_revision02_checks\INHERITED_FUNCTION_SCOPE04.json` | 90 | `ec4f64d3101d68598fa84e5ed7ecaa9db06b9161b91367580ece5bb7a210f5c4` |
| `amendment04_revision02_checks\INHERITED_SCOPE_LEGACY.json` | 88 | `97a75df1e7f944830723cc9993a0144b5ef0a1bfa9082697e053fd3250750322` |
| `amendment04_revision02_checks\INHERITED_SCOPE_REVISION01.json` | 112 | `e0d2aae294990d8cb333a1ff2bfec9e4380711372c2f45d15dae953e77bdf897` |
| `amendment04_work\revision02_release_metadata1\results.json` | 22 | `a9f940aff7cca0802abd4a947bd6edcd1a4c9aa301cc647bb703ac907aeec8a0` |
| `amendment04_work\revision02_verified\debug2\r02unit\r02unit\results.json` | 36 | `e9847735dfff4870ffd8b83e5b6b3aef1a04c7cdf04a7d0cf6279f589fb246fc` |
| `amendment04_work\revision02_verified\final1\access\access\results.json` | 83 | `c89b6716207a018d16cd17fb8ec16359b60361d3b2372112b143afdd4defed82` |
| `amendment04_work\revision02_verified\final1\cross\cross\results.json` | 60 | `0021e2619a79b373d54d9d10508ff6d469187f4ffa8405ad206128a01e853200` |
| `amendment04_work\revision02_verified\final1\extra\extra\results.json` | 17 | `4a1ecedca728f3e9e3ac0570ce62630876289ebd6533cbe6fafcedf089506e01` |
| `amendment04_work\revision02_verified\final1\fullscale\fullscale\results.json` | 17 | `d7c689e5581d102f6561254ffda25fbb552488d697b0f285f72333fff4da3059` |
| `amendment04_work\revision02_verified\final1\legacy\controller\results.json` | 16 | `9584df3cc7e0af016868b963375cc41e17e47464c1dfa76bf362c94a641c88d5` |
| `amendment04_work\revision02_verified\final1\legacy\legacy\results.json` | 382 | `b4e4f32799dca9d0b319828e3e9664037feb21c140be2c522e85542ff0ab2a75` |
| `amendment04_work\revision02_verified\final1\legacy\new\results.json` | 53 | `0326539c23f2e894d2a39e8d0128374dd9da9032e15731ff71b67af83f53614f` |
| `amendment04_work\revision02_verified\final1\legacy\preflight\results.json` | 52 | `df4a8a0142594e3eca3916f07dc709a2b8325fac4765ff8857feb39698737ab6` |
| `amendment04_work\revision02_verified\final1\legacy\preflight_inputs\results.json` | 42 | `c80cefbb456b7c525b5c52b692c59ddfcaf2d5a8aa200e2780ce865e175525b1` |
| `amendment04_work\revision02_verified\final1\legacy\stop\results.json` | 174 | `a317965665a9bfcf5787bd96c6865a2d0fe112a77dd3d54672a0d9ad3818a820` |
| `amendment04_work\revision02_verified\final1\lifecycle\lifecycle\results.json` | 100 | `7b596809378da4a4e9106963617bee18b854a0dac0d5b5ab0ae6edf8029f8bee` |
| `amendment04_work\revision02_verified\final1\lifecycle\unit\results.json` | 36 | `c086a18aea7156c06559b201f7022f4b7724081414f626f8298783847b7dea4c` |
| `amendment04_work\revision02_verified\final1\native\windows_journal\results.json` | 47 | `0cd669fe0a68cdca4f1771c33bff63f3047c37f7b0d3729e64aa937d5f26e2bb` |
| `amendment04_work\revision02_verified\final1\native\windows_m5\results.json` | 349 | `8d06f19958995458e939dc78eb075bdd566aaf31c948e10dffa41285a0684686` |
| `amendment04_work\revision02_verified\final1\newunit\newunit\results.json` | 1876 | `af631d557fd06547a2280597f320aaf0f7109303dd2d8055e9bdedcbe949da00` |
| `amendment04_work\revision02_verified\final1\preflight_start\preflight_start\results.json` | 10 | `6997ab8a4cecd26f234a3e4384ec58a6cfc2ece22c087af443d9cef2ef5d17fe` |
| `amendment04_work\revision02_verified\final1\r02payload\r02payload\results.json` | 11 | `e216b5d45596376f0cc15cf1cb1f8fa68ef8027d58640f0725148b23cb5c2c63` |
| `amendment04_work\revision02_verified\final1\r02preflight\r02preflight\results.json` | 18 | `863760053fb7ebdbfc1c62d0a279d9cf6c3d4b2721a01ddb70c8b2c95a7cce3a` |
| `amendment04_work\revision02_verified\final1\startup\startup\results.json` | 104 | `803f2cbd9fedef0ad0bd88d302d368092423e59bf838ac7dd96ee1566429d0e1` |
| `amendment04_work\revision02_verified\final2\r02cross\r02cross\results.json` | 57 | `bb8ac243ea3ce370ead3031dd4038cb8a88ca7eab17e83075058d292909d63b7` |
| `amendment04_work\revision02_verified\final2\scope\guards\results.json` | 16 | `ef1c702044d7357b2923f3b97accb3991411d0b727108117e8a1baa9b80e7285` |
| `amendment04_work\revision02_verified\final2\scope\revision03\results.json` | 78 | `a41505035bb92340e31b3762dfcdc40569e5eeeb63d1e94ffc4bbbd00a706973` |
| `amendment04_work\revision02_verified\final3\r02access\r02access\results.json` | 28 | `aef1263000990e1baa4ca9d79791fc37198d2a82e3aa0d64a3011a7051c2b567` |
| `amendment04_work\revision02_windows_concurrent1\results.json` | 14 | `64651153735c8ed72d14145dc26fd4514a880ddaaf443c91a223d20450b0f682` |
| `amendment04_work\revision02_windows_recovery1\results.json` | 693 | `337f298ab02ec696217c110d7c60031dc023bee755a322b2c2f44e8c38ca8752` |

## 审查材料

| 文件 | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\ACCEPTANCE.json` | `e8b85861fca9222f8eaaadea777da59a62e332c1cacb3d6785f6ec3740b6368a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\INHERITED_4495.json` | `56cb8271dba0962b211ede347b09c7aa9da6261b2eb88a1e3a58b92eb088fac2` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\ASSERTION_CHANGES.md` | `615a7c0b326be19cc02c840ded14643354d4eeef15ac04aba166e858a3c377fa` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\ASSERTION_SOURCE_DIFF.json` | `a30f1f2542354bfc25582825a96f9e2224762cc0a5605f1f4e1b5ae5c4e33be5` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\FOUR_FILE_FUNCTION_SCOPE.json` | `5c35524ed129be864a47933b9319189696c93f5356c8280e4dd23ad2bad5f12d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\INHERITED_SCOPE_REVISION01.json` | `e0d2aae294990d8cb333a1ff2bfec9e4380711372c2f45d15dae953e77bdf897` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\INHERITED_SCOPE_LEGACY.json` | `97a75df1e7f944830723cc9993a0144b5ef0a1bfa9082697e053fd3250750322` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\INHERITED_FUNCTION_SCOPE04.json` | `ec4f64d3101d68598fa84e5ed7ecaa9db06b9161b91367580ece5bb7a210f5c4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE.diff` | `ae8ceeb8cc94cbe5e27b64b159db32ed696e8e791ae70bc41c76cf2312a5241f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\CHANGED_FILES.json` | `f0dd6240a69e1da91c8eb3695e8d335bdb7b4fb6eaab1cc29b0d9981248f278e` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\SOURCE_REVIEW_CANDIDATE.json` | `cc0cb9633e64b0e194f696147b09eef24aad61f53d34b64988eaf4db4ba6411a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\BASELINE.json` | `72b0d287849c16c81b5def5991f2d055112d99cf1ee9358d74532c1de058ef29` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\LINE_AND_BRANCH_EVIDENCE.json` | `3316f3de8f5a4999af0ad89ddacc0df6b05ee1859cd016855e33df6b4228cbc9` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision02_checks\COVERAGE.md` | `48454fec8d0909d4aba17587f83d38d579935d7f1c6443b241dd8e8974e9aa79` |

发行程序：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04.md`，SHA-256 `a027155a74e6594ee4ce9eb2c1bf153d8e8a6940add5258fcd4e612cec0c48c4`。
构建脚本：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\release_revision01.py`，SHA-256 `133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4`。
独立核对脚本：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\verify_release_revision01.py`，SHA-256 `a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4`。
附加行覆盖证据只接受匹配最终生产 SHA 的本机 trace；强制退出可能丢失 atexit trace，未命中不等于未执行，不宣称 100% 分支覆盖。详见 COVERAGE.md。

两个脚本均排除于部署包，正式 release 仍须原复审会话核对这 6 条、审查方把关和后续冻结派发。程序给出审批字段、两端独立钉住审批的命令及不变 v2 字段核对方式。

## 未执行与不符之处

与本派发不符之处：无。正式访问日志保持第 46 条，SHA-256 `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`；本次没有可写句柄或追加。旧 manifest 保留原字节，任务根没有生成 amendment04_deploy.tar、CODE_FREEZE_CL286_AMENDMENT_04.md 或 BINDINGS_CL286_TRUTH_v3.json。一次性测试材料不构成审批或正式冻结。实际 241 的 SSH、UID/权限、训练/容量及正式 a–j 预检，留待后续获准派发；本机合成测试不声称已经验证这些真实环境条件。
