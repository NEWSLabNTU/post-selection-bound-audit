# 正式网格执行链：工作日志（v1）

依据：`POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V5.md`（第 1–8 轮复审，第 8 轮 PASS）和 `DELEGATED_DECISIONS_V5.md`。
授权：用户的夜间委托，见 `POST_20261109_STEP2_PREP_V1/USER_OVERNIGHT_DELEGATION_20261110_V1.md`。

## 2026-11-10 凌晨（本地）

### 已写完的代码

所有测试都在服务器上运行，并隐藏 GPU；本机只做语法检查。

- **C2 训练器 v7**（`formal_s6_train_v7.py`）：
  - 非诊断请求要显式写明 attention，并带 gate 给出的登记学习率列表；
  - 失败报告新增失败类别：数值失败分 5 种，其他失败分 8 种，并附证据；
  - 成功结果新增训练起止的墙钟时间，供 E-det 使用；
  - 数值计算与 v6 逐位一致。
  - 说明见 `C2_TRAINER7_SPEC_V1.md`。
- **C3 产物校验 v7**（`stabilization_artifacts_v7.py`）：
  - 保留 v6 的全部检查；
  - 新增 joint 头、计时字段、v7 失败类别和证据的一致性检查；
  - 新增记录器证据判定 `recorder_evidence`，对应设计 C7 的合法缺档表，并按训练器的实际写入方式做了修正。
- **批次 E 的判定工具**：
  - `u_approval_check_v1.py`：U 的三条批准路径；
  - `eng_gates_v1.py`：D3 第 1–5 条和第 7 条；
  - `lock_q_grid_v1.py`：D3 第 6 条；
  - `edet_report_v1.py`：E-det 放行规则，决定记录里的两个例子都写成了测试。
- **C8 学习率选择**（`select_lr_v1.py`）：按 D4 实现。种子失败的学习率不可选；均值相同时取较低的学习率；还有作业缺失时不作选择，列出缺失清单；本工具不判定 C1。
- **boundary v16、run v16 和 E 专用入口**（`formal_eng_coverage_run_v1.py`）：
  - boundary v16 只改代码清单（训练闭包），正式 gate 暂时关闭，等第 2 步登记写入后由 v17 打开；
  - run v16 改用训练器 v7，强制开启记录器，并给 run 自己写的失败记录加上 OTHER 类别；
  - E 入口核对 E 计划（SHA 固定）、U 的批准来源、每条 run 与计划行是否一致，以及 Q 第二段对应的网格锁定。

### 服务器测试

- `t7a0115`（套件 trainer7）：前 3 项逐位对照通过，第 4 项进行中时 40 分钟时限到了（exit 124）。原因是 CPU 上每条训练约 4 分钟。之后把套件拆成 trainer7b 和 trainer7f，并放宽时限。
- `t7b0215` 和 `t7f0215`：拆分出来的两个文件在 `python -I` 下找不到同目录的模块，修正 sys.path 后重跑。
- `rules`（随 `t7b0215` 一起跑）：5 项全部通过。
- `se0300`：select 1 项通过；engentry 在 120 s 时限内超时，当时服务器负载很高。
- `t7b0222`、`t7f0222`、`a7a0215`：约 18:24Z 时三条 SSH 同时报"server not responding"并断开，当时服务器 1 分钟负载约 128。VPN 一直保持连接。
  - 断开后，trainer7b 和 artifacts7 的测试进程仍在服务器上运行。它们以 nice 10 运行，自带 timeout，结果写在服务器测试目录的 `tmp/` 下。
  - 没有清理，也没有重试。等它们自行结束后，只读取回结果。
- 负载升高的时间与 lraw1001 第 2 次放行后开始读数据吻合。在负载回落之前，不再派新的服务器测试。

### 授权范围内作出的决定

这些决定都按"选最适合科研实际的方案"作出，理由写在各说明文件里。

1. 梯度元素全部有限、范数却不可能出现的情形，归为 OTHER 类，停下报告，不当作学习率不稳定的证据。
2. run v16 改为与 boundary v16 同步完成；正式 gate 改由 boundary v17 在第 2 步登记写入后实现。这只是顺序调整，没有删减任何义务。
3. E 的恶化警报按 D3 原文"从第 4 次定期评估（第 U/5 步）起"实现，包含这一次评估；§3.4（诊断批次）按"第 3,840 步之后"，不受影响。
4. E 沿用 `calibration_pilot` 授权键，用途写为 `engineering_coverage_E`，与诊断批次的做法相同，策略工具不必新增授权键。
5. C7 缺档表按代码事实修正：步数行由记录器缓冲后写出，只有在 I/O 失败或 flush 失败时才会少于已完成步数，而且这时只承认 OTHER 类；设计原文中"多一行失败步"的写法与训练器的实际行为不符。

### 约 02:30–02:45（本地）

- `t7f0230`：engentry 共 5 项，全部通过。随后 trainer7f 开始运行；18:38Z 时 SSH 再次报"server not responding"并断开。
- 之后两次只读 SSH 都超时：一次在 banner 交换阶段超时，一次在连接阶段超时。本机 VPN 显示已连接，ping 服务器 4–6 ms，所以网络正常，是服务器本身没有响应（负载过高）。
- 自查：同时跑三组 CPU 测试之前，我没有先看内存余量。三组测试各自的内存占用预计在 1–2 GB 级别，lraw1001 的 worker 约 23 GB。服务器无响应是否与内存有关，要等能连上后用 `free -m` 核实。
- 改正：在核实内存余量、负载回落之前，不再派新的服务器测试；以后跑并行测试前先读 `free -m`，并留出 OOM 余量（底线：不能让另一主线因为 OOM 被系统结束）。
- 10 分钟后在后台做一次只读检查（读内存、负载，以及我们自己进程的 RSS），不连续重试。
- 约 02:55（本地）：10 分钟后的只读检查仍然失败，报 `connect to host ... port 22: Connection timed out`；ping 仍然正常。已给用户发通知。再过 20 分钟做一次只读检查；在此期间不对服务器做任何操作。
- 约 03:20（本地）：20 分钟后的只读检查仍然报 `port 22: Connection timed out`。从 18:38Z 起，服务器已约 45 分钟无法 SSH。
- 原因还不能确定，先按时间线如实记录：18:13–18:14Z 我同时启动了三组 CPU 测试；约 18:16Z lraw1001 读完数据，开始放行后的检查和第 0 步评估；18:22Z 服务器 1 分钟负载约 128；18:27Z 我又启动了一组测试（engentry、trainer7f）；18:38Z 起连不上。不排除我的测试加重了负载或内存压力。
- 等能连上时，只读核查以下几项：`free -m` 和 swap、`uptime`（是否重启过）、我们自己的进程（批次、预热、测试）是否还在，以及 lraw1001 的状态。在此之前不派任何测试。

### 约 03:58（本地）恢复

- 整点监控发现 VPN 状态不是 Connected，用 `rasdial NEWSLAB442` 重连一次后，SSH 立即恢复。之前"ping 正常、SSH 超时"更可能是 VPN 半断；先前把原因归为"服务器负载过高"并不准确，在此更正。18:22Z 那次负载约 128 是实测值。
- 服务器没有重启：我们的 supervisor 已运行 84,292 s。负载 10.3；内存总量 61.9 GB，可用 42 GB；swap 2 GB 已全部用满，说明期间某个时候有过内存压力，具体时间无法确定。
- 留在服务器上的测试结果（只读取回）：
  - trainer7b（`t7b0222`）：6 项全部通过，用时 3,682 s；
  - artifacts7（`a7a0215`）：5 项全部通过，用时 2,377 s；
  - trainer7f（`t7f0230`）：通过 2 项后在断连时中止，需要重跑。
- lraw1001 在 19:34Z 训练到第 2,300 步，第 1,920 步的 V0 为 1.609。

### 约 04:00–04:45（本地）

- `t7s0400`：stage18c 1/1 通过；trainer7f 6/6 通过；stage18 有 8 项报错，原因是测试的 sys.path 缺少 tools 目录。
- `st0425`：stage18 修正路径后重跑，8 项通过、1 项失败。失败的是批次截止测试的写法：只有两条 run 时，第二条拿不到无穷时限，最后被判为超时。改回 v17 原来的三条 run、并行 3 的写法。
- `st0432`：stage18 9/9 通过。
- 核对：各套件运行时，被测代码的 SHA 与当前文件一致；有差异的只是测试辅助文件（套件清单、换行统一、stage18 测试的修正）。
- `fin0440`：在最终文件上把全部套件逐个统一重跑一次（后台，约 2 小时）。
- 复审派发文本草稿：`CODEX_REVIEW_DISPATCH_P1_V1.md`。等 `fin0440` 的证据 SHA 填入后，早上交给用户转给 Codex。
- `fin0440`（统一重跑，在最终文件上）：rules、select、engentry、stage18c、trainer7f、artifacts7、trainer7b 全部通过；stage18 为 8/9，失败的一项是测试本身的时序竞争。放行之后写状态文件要 fsync，在繁忙的磁盘上这一步慢，失败先于第二次放行发生；调度器据此正确地暂停了。已改为按调度器自己的放行证据（r1 的目录）排定先后。
- `st0540`：stage18 连续 5 次，每次 9 项全部通过。清单与最终文件完全一致。
- 派发文本已经填入证据 SHA，可以交给用户。

### 2026-11-10 上午

- 第 1 包复审第 1 轮（Codex gpt-6.1-sol xhigh）为 BLOCK，共 7 项。原文存于 `CODEX_REVIEW_P1_ATTEMPT1`。6 个委托决定全部被接受；调度器 v18 的暂停逻辑也确认符合 C4。待修。
- 约 10:15 用户批准时限修订，并要求此类判断由我自己作出（原话记入 `AMENDMENT_REQUEST.md`）。决定：原批次跑到窗口结束，不提前停止；立即准备 16 h 的重跑链。
- 重跑链设计见 `RERUN_CHAIN_DESIGN_V1.md`。要点：用按 SHA 固定的"批次清单"把整条执行链参数化，同一套参数化也服务正式链的 C4b/C5；run 名单由截断认定工具生成。
- 重跑链设计复审第 1 轮为 BLOCK（5 项，另有 3 项继承要求），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT1`。
- 设计 v2（`RERUN_CHAIN_DESIGN_V2.md`）的决定：每个动作只重跑一条 run；入口名 `a4_dr_<run_id>` 用作“最多一次”的台账；复用原 bundle，v17r 作为任务控制文件发送；写明证据契约；每次重跑需要用户新批准（原话记录）；放行门槛 T + 660 s，GPU 等待余量默认 24 h。不再把同一条参数化链用于批次 E 和正式批次。
- 修订条目末尾追加补充 v5.1（第九节），写明 v17r 与 v17 的差别；v5 正文不改。自查见 `SELF_CHECK_RERUN_DESIGN_V2.md`（38 个对抗用例），第 2 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V2.md`。
- 重跑链设计复审第 2 轮为 BLOCK（6 项），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT2`。第 1 轮的 profile 和“每个动作一条 run”已确认关闭。
- 设计 v3（`RERUN_CHAIN_DESIGN_V3.md`）：改为上传新 bundle（只换 supervisor v15 和调度器 v17r）；放行时刻先记录、后启动，子进程迟到 60 s 就拒绝；认定工具自己做进度、一致性和第 0 步检查；已认证的终态按 v5 归入 (四)；台账按状态入账，可证明未接触服务器的预留不算尝试；gate 强制 readback 顺序，每次调用重新测量时钟；共存改为按作业认定（P1、P2）；预算估算保留端到端和固定开销。补充 v5.1 在原位改写（第 2 轮送审版本存为 `ADDENDUM_V51_AS_REVIEWED_ROUND2.md`）。第 3 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V3.md`。
- 重跑链设计复审第 3 轮为 BLOCK（6 项，另有补充 v5.1 的两句措辞），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT3`。新 bundle 的执行路径和预算估算已确认关闭。
- 设计 v4（`RERUN_CHAIN_DESIGN_V4.md`）：子进程检查改用单调时钟，复核按 T + 660 s；退出码 5 计入放行次数，最后一次为 5 时状态 NOT_STARTED_SPAWN_LATE，按现行条文归入 (四)；状态核对分开两个字段；预留在 init、open、执行前按整条 run 检查，LAUNCH_TERMINAL 保留占用；readback 区分 init 和 open，只有经证明的传输失败才能再读；等待者不由显存判断，每个另一主线作业需要回复或用户逐项确认。补充 v5.1 第三次改写（第 3 轮送审版本存为 `ADDENDUM_V51_AS_REVIEWED_ROUND3.md`）。第 4 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V4.md`。
- 重跑链设计复审第 4 轮为 BLOCK（7 项），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT4`。单调时钟检查、两种未启动证明、RELEASED_NOT_RUN、LAUNCH_TERMINAL 和补充 v5.1 的措辞已确认关闭。
- 设计 v5（`RERUN_CHAIN_DESIGN_V5.md`）：launch 只绑定台账视图的 SHA（上传和时钟登记不在其中）；退出码 5 记录失败的检查和四个实测值，入口规则明确要求墙钟余量；原批次对照表允许“已提交 completion 后被结束”，无放行只用认证类别和空证据，(二) 接受 0 字节文件；预留分 init、open、执行三阶段；readback 执行器检查开放后的状态；传输失败只认连接失败固定文本或本地超时；共存改用 coexistence_evidence_v2（显存作业要回复，不占显存的进程由用户“无等待者”的窗口确认覆盖）。补充 v5.1 未改。第 5 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V5.md`。
- 重跑链设计复审第 5 轮为 BLOCK（3 项），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT5`；第 4 轮第 1、3、4、5 项和台账视图边界已确认。设计 v6（`RERUN_CHAIN_DESIGN_V6.md`）：退出码 5 验收由记录量重算、不要求跨时钟先后，gpu_checks 目录由 supervisor 正面记载；传输失败需指向 10.4.42.243:22 的正面诊断，超时不得有 stderr；窗口确认改为“除已列出、已有回复的作业外没有作业使用 GPU”，v24 完整替换 v23 共存分支。第 6 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V6.md`。
- 重跑链设计复审第 6 轮为 BLOCK（2 项），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT6`；传输失败等已确认关闭。用户问“怎么一直在block，能不能赶快修好？”。设计 v7：放行前核对两种时钟（不一致即不启动、报告用户、额外尝试按已用计），重跑的结束区间按单调时钟时长计算；等待者迹象对所有另一主线进程检查，使用 GPU 的迹象须属已列出、有回复的作业。补充 v5.1 第 3 项加两句（旧版存为 `ADDENDUM_V51_AS_REVIEWED_ROUND6.md`）。第 7 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V7.md`。
- 重跑链设计复审第 7 轮为 BLOCK（2 项，均为时钟停止的传递与优先级），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT7`；等待者检查已确认关闭。设计 v8：重跑终态验收的时长检查改用单调时钟（UTC 只作报告和授权到期检查）；门槛与时钟核对同一取样，时钟不一致优先，CLOCK_INCONSISTENT_NOT_SPAWNED 在四分支认定之前单独处理（报告用户，额外尝试按已用计）。补充 v5.1 改写一句（旧版存为 `ADDENDUM_V51_AS_REVIEWED_ROUND7.md`）。第 8 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V8.md`。
- 重跑链设计复审第 8 轮为 BLOCK（2 项），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT8`；时钟优先级和 §9 句子已确认。用户：“依旧是block，你看看要不要改吧，现在老是反复block，你自己决定”。决定：继续修改。理由是每轮只剩 1–2 项具体问题，而且实现之前需要设计 PASS。设计 v9：补回终态收尾的单调时限；新增总规则，验证用到的每个时间量都绑定到已认证来源（§4.0）。派发中请复审一次列出全部剩余阻断项。第 9 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V9.md`。
- 重跑链设计复审第 9 轮为 BLOCK，按要求一次列出全部剩余阻断项（5 项），原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT9`。设计 v10 全部修改：D_utc 由 launch 收据中成对的 UTC/单调取样推出并传给调度器；T 绑定已认证请求（原尝试 21,600 s，额外尝试 57,600 s）；launch 回执丢失时从 readback 返回的收据认证并绑定 SHA；统一 attempt_id 为 a4_dr_k<k>_<run_id>；只读监控的命令、范围和频率写入用户批准。第 10 轮派发见 `CODEX_REVIEW_DISPATCH_RERUN_DESIGN_V10.md`。
- 重跑链设计复审第 10 轮：**PASS**（gpt-6.1-sol xhigh，原文存于 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT10`），通过的设计为 v10（SHA `5a1d1de3…9436`），补充 v5.1 为 AMENDMENT_REQUEST.md SHA `1369983c…253e` 中的第九节。按复审的非阻断意见，只改 §4.2 中重跑余量的一句，得到实现依据 `RERUN_CHAIN_DESIGN_V10_1.md`（`09664388…bce`）。下一步：按 v10.1 实现重跑链（common/gate/runner v24、v17r、supervisor v15、remote v16、accept v15、执行器 v14、classify_attempt_v1、amended_state_v1、compute_u_v3、estimate_budget_v3），并修第 1 包复审的 7 项。
- 重跑链实现（按 v10.1），文件在 `RERUN_V1/`，服务器测试运行器 `run_server_tests_v3.py`：
  - `a4_remote_stage_v17r.py`：服务器套件 stage17r 13/13 通过（记录 `SERVER_TESTS/s17r1250`）。测试曾抓到一个真 bug：放行后没有清掉“待放行”标志，已修。
  - `a4_detached_supervisor_v15.py`、`a4_detached_remote_v16.py`：由上一版按断言替换派生（`RERUN_BUILD_PARTS/derive_*.py`）；服务器套件 sup15 5/5 通过（`SERVER_TESTS/sup1350`），包括真实 launch → watchdog → supervisor → 调度器的启动路径、旧 bundle 和改一字节 bundle 在写任务目录前被拒。
  - 下一步：accept v15、common/gate/runner v24、coexistence_evidence_v2、执行器 v14、preparer，然后是 classify_attempt_v1、amended_state_v1。
  - accept v15、common/gate/runner v24（由 v23 派生，派生脚本在 `RERUN_BUILD_PARTS/`）、`coexistence_evidence_v2.py`：服务器套件 chain24 7/7 通过（`SERVER_TESTS/c24b1450`），覆盖身份推导、传输失败阶段、台账状态、预留三阶段、readback 顺序、台账视图、共存覆盖。
  - `classify_attempt_v1.py`、`amended_state_v1.py`：服务器套件 classify 15/15 通过（`SERVER_TESTS/cls1520`），覆盖 (一)/(二)/(三)/(四)、D1–D4、G、余量无法证明与不足、H 已达到、时钟停止、5 次迟到、替换截止时间、单调结束区间，以及选择表各分支。
  - 还剩：执行器 v14、preparer/绑定生成、本地真实入口演练（到 SSH 边界），然后整体送 Codex 代码复审；compute_u_v3 与 estimate_budget_v3 放在第二包。
  - 执行器 v14（v13 + 新 prepare，派生脚本 `RERUN_BUILD_PARTS/derive_executor_v14.py`）、`prepare_rerun_v1.py`：本地干跑准备通过（`RERUN_V1/test-evidence/dry_bindings_lraw1001/`，launch `150db426…a991`，upload `ff62ccec…e43b`，manifest `81ecbb38…2612`）；用真实原批次计划生成的 launch/readback/upload 计划通过 v24 validate_plan（含逐字段差异）。
  - 代码复审第 1 轮派发：`CODEX_REVIEW_DISPATCH_RERUN_CODE_V1.md`。本地真实入口演练进行中。
  - 本地真实入口演练（`RERUN_V1/walk_rerun_v1.py`，记录 `RERUN_V1/test-evidence/walk_w1/`）：在 policy 副本上，真实执行器 v14、gate v24、runner v24 完成上传、启动、readback r1，SSH 一侧注入连接失败（不接触服务器）。结果：上传 FAILED_NO_RETRY；启动通过 amended_state 重算、批准预检、gate init/open（预留规则和台账视图）、runner 前检查，生成的远端载荷包含 remote v16、supervisor v15、diag_rerun，状态 LAUNCH_UNKNOWN，占用保留；r1 为 READBACK_FAILED，r2 的资格由原始记录重新推出为可以进行。演练抓到执行器 2 个问题并已修复：探针摘要键名 gpu_apps；一条记录的字段名与 outcome 冲突。VPN 检查用的是真实记录（TESTWALK_W1_UP/LA/RB）。

## 2026-11-10 14:10 code review round-1 fixes done
- All 10 items fixed (common v24 c1cf1aa9, accept v15 01bf2fe3, runner v24 5bb31ef2, coexistence v2 bb667c32, classify 152bdc1c, amended 8c62fe18, executor 243d2e6d, preparer edf2d147, new monitor_rerun_v1 57bcdf3e).
- Server units: chain24 7, chain24r1 9, classify 22 (after fixture fix), stage17r 14, sup15 5 (r1u1343, r1c1356).
- Integrated walk walk2_i1: r1 UNRESOLVED, r2 RUNNING_BY_READBACK, r3 COMPLETE (wp1a/wp2a/wp3a); launch SHA recovered 4bb7b389; classify (三); amended STOPPED_EXHAUSTED; tampers refused; server test roots removed. Fixture gap (3 ALL_AUTH switches) found at r2, corrected and disclosed.
- Round-2 dispatch: CODEX_REVIEW_DISPATCH_RERUN_CODE_V2.md; self-check SELF_CHECK_RERUN_CODE_V2.md d342b647.
