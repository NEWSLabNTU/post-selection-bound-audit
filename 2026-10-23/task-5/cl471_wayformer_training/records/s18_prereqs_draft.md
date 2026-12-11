# CL528 R2 的三条前提：证据与结论（整包中一节的草稿）

动笔前查钟 2026-11-23 10:24（UTC+08:00）。只读本机文件：没有连 142，没有运行任何远端脚本，没有改任何已有文件。

- 引文核对：`checks\s18_verify_prereqs_v1.py`，运行前的 SHA-256 在 `records\s18_verify_prereqs_v1.sha256`，只运行一次，原始输出 `records\s18_verify_prereqs_1.txt`。所引每个文件的 SHA-256 印在该输出的 SOURCE_SHA 行；起动 r3 钉住的守护、make_config 与四个入口文件的 SHA 也由它对照本机副本（PIN 行）。
- 范围（第 13 条）：只按路径逐个打开派发点名的 29 个文件；Grep 只对其中单个文件做；没有目录列举，没有递归检索。
- 标记：**已证**＝所引行直接写着；**推断**＝由所引行加上范围外的知识（标准库、内核、第三方库的行为）推出，点名文件里没有可引的源码行；**未知**＝没有证据。

## 0 一览

| 前提 | 结论 | 未知或未覆盖 |
|---|---|---|
| P1 | 成立，限于第 1 节列出的已判范围 | s15 只列出、未逐行判定的点名旧路径的行（E1.7）；旧路径正则与迁移位置表的一一对应未核（E1.8）；摘要只按一个标签找（E1.9）；s15 之后的交付件只补查了点名范围内的几份 |
| P2 | 部分成立 | 训练阶段 HOME 下的写：**未知**；临时目录跟随 TMPDIR 与回退顺序：**推断**；检查点写失败时入口怎样处理：**未知** |
| P3 | 带来什么、能做、做不到，已分列 | 观察脚本的目录身份告警：不在点名范围，**未核**；thsxw_wf 下除新根与 formal_tmp 之外各目录的权限：**未知** |

## 0.1 前提原文

| 编号 | 说法 | 来源 | 原文片段 |
|---|---|---|---|
| E0.1 | 前提 1 | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:46` | «没有任何已冻结或已交付的文件把这些路径或由它们得出的摘要写成了定值» |
| E0.2 | 前提 2 | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:47` | «第三方库缓存、临时文件、日志» «并说明盘满时它会怎样失败» |
| E0.3 | 前提 3 | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:48` | «是 777 且无 sticky 位：写明这带来什么» |
| E0.4 | 任何一条不成立就停 | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:45` | «任何一条不成立就停下报告» |

## 1 P1：没有已冻结或已交付的文件把迁移的路径或由其得出的摘要写成定值

**结论：成立，限于下面已判的范围。** 据此不能说"任何文件都没有"，见 1.2。

查过的文件：s15 的清单（`records\s15_prereq1.txt:97-848`，读入与跳过的个数及清单的 SHA 见 E1.7）；登记计划一份（E1.11）；本次补查、s15 之后才有且在点名范围内的 8 份（核对输出的 EXPECT 行：PACKAGE_DEFECTS 报告、起动 r3、r3 理由、s17 两份记录、s18 两份记录，以及 s15 记录自身）。

### 1.1 证据

| 编号 | 说法 | 来源 | 原文片段 |
|---|---|---|---|
| E1.1 | "这些路径"是 HOME_RULING 报告第 2 节表里的全部位置；接受变化的摘要有三类 | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:41` | «把你第 2 节表里的全部位置整体改到一个新的» «冻结记录、申请与配置的 SHA» |
| E1.2 | s15 第 A 项：链上代码（守护 v3.2、make_frozen、make_config v2、前置检查脚本、13 个入口文件）的字符串字面量不点名旧写入位置；文件头说明按设计不看 | `records\s15_prereq1.txt:1` | «A the chain fixes no old write location» «files=17 hits=[]» |
| E1.3 | 第 B 项：gate 配置里写旧路径的三个字段，正式运行时都由前置检查脚本替换 | `records\s15_prereq1.txt:2` | «naming=['frozen_h_manifest', 'frozen_root_record', 'segment'] not_replaced=[]» |
| E1.4 | 第 C 项：清单中唯一的 binding_config_sha256 值在替身路径追踪里 | `records\s15_prereq1.txt:3-4` | «BINDING_VALUE cl471_wayformer_training/records/s09_path_trace_1.txt:56» «values=1; all of them in the stand-in path trace=True» |
| E1.5 | s15 合计 | `records\s15_prereq1.txt:849` | «PREREQ1 items=3 differences=0 []» |
| E1.6 | 其余点名旧路径的行只列出、不判定 | `checks\s15_prereq1_v1.py:12` | «Listed, not judged» |
| E1.7 | 读入、跳过、点名旧路径的文件数与行数；清单 SHA | `records\s15_prereq1.txt:95-96` | «LISTED_FILES read=750 skipped=0 lists=11 naming_files=90 naming_lines=654» «LIST_SHA256 3c96cf2512f9f077ed3cec100971b7e3f6335bf08fb226fbd05063f1cc22403c» |
| E1.8 | "旧路径"的正则只认 frozen、configs、control、logs、daemon_state 这几类名字 | `checks\s15_prereq1_v1.py:23` | «OLD = re.compile(r'/home/thsxw/wf_train/(frozen» «daemon_state)» |
| E1.9 | 摘要只按 binding_config_sha256 这个标签找 | `checks\s15_prereq1_v1.py:103` | «r'binding_config_sha256\W{1,12}([0-9a-f]{64})'» |
| E1.10 | s15 没有比清单之外的文件，包括登记计划 | `checks\s15_prereq1_v1.py:13` | «Not compared: files outside the list» |
| E1.11 | 登记计划由 s17 补查：只开了引用行点名的那一份 | `records\s17_prereq1_plan.txt:3` | «WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md sha256=405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e» |
| E1.12 | 计划不点名旧路径、不写 binding 摘要；3 项 0 不同 | `records\s17_prereq1_plan.txt:4-6` | «the plan names no old write location» «the plan fixes no binding_config_sha256» «PREREQ1_PLAN items=3 differences=0» |
| E1.13 | 正式运行的冻结文件取自新根 | `remote\make_config_v2.py:12` | «FROZEN = '/tmp3/thsxw_wf/formal_v3_2/frozen'» |
| E1.14 | 正式配置的两个冻结字段由新根的文件现算 SHA | `remote\make_config_v2.py:94-95` | «f['frozen_h_manifest'] = {'path': m, 'sha256': sha(m)}» «f['frozen_root_record'] = {'path': r, 'sha256': sha(r)}» |
| E1.15 | 正式配置不带 gate 的 segment（只有 gate 才填） | `remote\make_config_v2.py:77` | «'segment': PENDING» |
| E1.16 | gate 配置写着旧路径的值（只用于 gate） | `records\s11_fixtures\home\thsxw\wf_train\configs\gate2b_s1_pin.json:182` | «"path": "/home/thsxw/wf_train/frozen/frozen_h_manifest_g0001.jsonl"» |
| E1.17 | gate 的冻结文件不搬：新根的 frozen 必须是空的 | `remote\start_v3_2_r3.sh:227-228` | «for d in control frozen logs; do» «not empty: $1/$d» |
| E1.18 | 旧位置的 0001 验收文件必须字节不变 | `remote\start_v3_2_r3.sh:140` | «same "$W/frozen/$ACC_NAME" "$ACC_SHA"» |
| E1.19 | 起动 r3 里写旧路径的行只用来核对旧位置未动 | `remote\start_v3_2_r3.sh:136` | «nothing of a freeze or launch exists at the old place» |
| E1.20 | 正式运行的摘要现在还算不出：冻结要等汇总文件 | `remote\formal_daemon_v3_2.py:319-324` | «a = os.path.exists(LZF + '/SHA256SUMS_LZF.txt')» «prepare(s)» |
| E1.21 | 汇总文件与 train 此刻都不存在（142 只读查看） | `records\s18_hold_look_142_1.txt:8-10` | «absent /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt» «absent /tmp3/thsxw_wf/train» |
| E1.22 | s15 清单里最新的报告是 REHEARSAL_STOP；PACKAGE_DEFECTS 报告与起动 r3 不在清单内（EXPECT 行） | `records\s15_prereq1.txt:106` | «FILE cl471_wayformer_training/REPORT_CL471_REHEARSAL_STOP_20261123.md» |
| E1.23 | PACKAGE_DEFECTS 报告对计划的结论（它自己无 binding 摘要、无旧路径：EXPECT 行） | `REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md:100` | «它没有把要搬的路径或身份摘要写成定值。前提 1 成立。» |
| E1.24 | s15 之后新增的记录里有一个 binding 摘要：DDP 测试 rank 1 的 follower_start，不是正式运行 | `records\s18_measure_142_1.txt:279` | «"binding_config_sha256": "cb8feeb5796568b6e28ac811e53539922806188e3d7e8a8fc1393839b07b9c84"» «"kind": "follower_start"» |
| E1.25 | 那次 DDP 测试的配置副本写着旧路径（s15 已列出） | `records\s15_prereq1.txt:59` | «wf_train/configs/ddpt_ddp3_s20261006_rank0.json» |
| E1.26 | 点名旧路径、只列出未判定的交付件：停训方法 v3 | `records\s15_prereq1.txt:9` | «cl471_wayformer_training/STOP_TRAINING_METHOD_v3.md» |
| E1.27 | 同上：旧监视脚本 | `records\s15_prereq1.txt:93` | «cl471_wayformer_training/remote/watch_launch_v4.sh» |
| E1.28 | 同上：gate 的冻结记录 | `records\s15_prereq1.txt:70` | «wf_train/frozen/frozen_roots_g0001.json» |
| E1.29 | 裁定本就要停训方法与比较脚本出新版 | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:53` | «比较脚本与停训方法的新版» |
| E1.30 | 守护 v3.2 的文件头仍写旧状态位置（s15 列出的那 1 行） | `remote\formal_daemon_v3_2.py:13` | «State: /home/thsxw/wf_train/daemon_state.json.» |
| E1.31 | 文件头另一处旧位置，不在 E1.8 的正则里 | `remote\formal_daemon_v3_2.py:5` | «/home/thsxw/wf_train/GATES_PASSED.json says gate 1» |
| E1.32 | 代码常量用新位置 | `remote\formal_daemon_v3_2.py:24` | «W = '/tmp3/thsxw_wf/formal_v3_2'» |
| E1.33 | 同上 | `remote\formal_daemon_v3_2.py:30` | «STATE = W + '/daemon_state.json'» |
| E1.34 | s15 列出守护 v3.2 点名旧路径 | `records\s15_prereq1.txt:81` | «cl471_wayformer_training/remote/formal_daemon_v3_2.py» |
| E1.35 | 新根的条目：GATES_PASSED、refs、tools 不在 E1.8 的正则里 | `remote\start_v3_2_r3.sh:223` | «GATES_PASSED.json configs control daemon_state.json frozen logs refs tools» |
| E1.36 | 守护与 make_config 自上次交付后一个字节未改（理由文件的说法） | `checks\s18_package_r3.reason.txt:3-4` | «formal_daemon_v3_2.py, make_config_v2.py» «not one byte changed» |
| E1.37 | 起动 r3 钉住两者的 SHA（核对输出的 PIN 行对照本机副本） | `remote\start_v3_2_r3.sh:212-213` | «07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053» «94cedeed9367797690e9d2229a6557b01ef206c84c6d36580781066b73ed977c» |

### 1.2 没有覆盖的

1. **只列出、未逐行判定的行**（E1.6、E1.7）。其中有交付件：停训方法 v3（E1.26）、旧监视脚本（E1.27）、gate 的冻结记录（E1.28）、gate 与 DDP 测试的配置副本（E1.25），以及 START、SUPPLEMENT_05/06、ENTRY_DIFFERENCES 等报告。它们不在点名范围，我没有打开。已知的处置：停训方法按裁定本就出新版（E1.29）；gate 的冻结文件留在旧位置不搬（E1.17、E1.18），它们写的旧路径仍然真实；gate 配置的旧路径字段在正式运行时被替换（E1.3、E1.13–E1.15）。
2. **旧路径正则与迁移位置表是否一一对应，未核。** 表在 REPORT_CL471_HOME_RULING_20261122.md 第 2 节（E1.1），不在点名范围。新根里的 GATES_PASSED.json、refs、tools（E1.35）不在正则里（E1.8）；守护文件头里的旧 GATES_PASSED 位置（E1.31）因此也没被 s15 列出。
3. **摘要只按 binding_config_sha256 这个标签找**（E1.9）；换了标签或裸写的 64 位十六进制不会被找到。正式运行的配置、申请、冻结记录的 SHA 现实中还不存在：冻结要等汇总文件（E1.20），汇总文件此刻不存在（E1.21）。这是由守护代码推出的，属推断。
4. **s15 之后的文件只补查了点名范围内的 8 份**（EXPECT 行）。其余新增的记录与 SHA 清单没有查。补查中唯一的 binding 摘要是 DDP 测试的（E1.24），由旧的测试配置得出（E1.25），不是正式运行的身份。
5. **观察（不改结论）：** 守护 v3.2 的文件头仍写旧位置（E1.30、E1.31），代码常量是新位置（E1.32、E1.33）。文件头不是定值，但读者会被误导；守护按裁定一个字节不改（E1.36），只能在包里注明。

## 2 P2：训练过程中写 /home 的其他位置

**结论：部分成立。**

- **已证（代码与记录）：** 守护的状态、冻结、配置、控制与前置检查输出都在 /tmp3 的新根；训练产物与检查点在 /tmp3/thsxw_wf/train；守护日志与训练的 .out/.err 在 /tmp3/thsxw_wf/formal_logs；Lightning 不建 logger；守护的工作目录在新根。TMPDIR 从起动脚本经守护、启动器到入口，每一段都由代码证实（E2.1–E2.12）；入口只记录它，不比较它。
- **推断（点名文件里没有源码行）：** 标准库 tempfile 优先取 TMPDIR；写不进时的回退顺序；每个进程只在第一次用临时目录时定下，fork 出的数据进程继承这个值。交付报告说 142 的标准库已核过（E2.13），所引记录不在点名范围，我没有打开。
- **未知：** 训练阶段（trainer.fit，150 轮）HOME 下有没有写，没有任何全程记录。导入与建模阶段只见到 matplotlib 对两个已存在目录的 mkdir 尝试，没有在 /home 下开文件写（E2.16、E2.43–E2.45）；CUDA 的 HOME 缓存目录存在，是 C 层写入，探针看不到（E2.21、E2.46）。
- **盘满时有两种失败形态，不是一种。** 主线程里未被处理的写错误：入口退出，守护记中断、换身份重起，同一种子 6 小时内第二次就写 ALERT、不再重起（E2.49–E2.51）。数据进程后台线程里的写错误：批次丢失、worker 活着、只打印一行 traceback，主进程一直等；守护只看进程是否存活，不会发现（E2.34、E2.38、E2.39；"一直等"对 torch 一侧是推断）。
- **搬迁带来的新耦合：** 守护的状态与日志同在 /tmp3。/tmp3 满时，第一次 log 就失败进入异常处理，异常处理里的 log 写同一块满盘再失败，异常逃出主循环，守护退出且留不下那一行（由 E2.58、E2.59 推断，未演练）。v3.1 状态在 /home、日志在 /tmp3，所以 /home 满时还能每 2 分钟记一行（E2.60–E2.62）。交付报告已指出单一故障域（E2.63）；此刻 /tmp3 的余量见 E2.48。

### 2.1 每类写入：r3 之后去哪、盘满时怎样失败

| 写入的种类 | r3 之前 | r3 之后去哪 | 盘满或写不进时 | 依据 | 状态 |
|---|---|---|---|---|---|
| 导入期临时文件：filelock、wandb 两个目录、torch inductor 缓存目录 | 探针所见在 /tmp（根分区）；但 /tmp 是探针预设的（E2.20），交付报告当时的结论见 E2.79 | formal_tmp（/tmp3 下，700）；formal_tmp 写不进时依次 /tmp、/var/tmp、/usr/tmp，最后工作目录 | wandb 的目录建不出时导入失败、load_runtime 失败，入口在训练前退出，守护记中断、重起，6 小时内第二次写 ALERT；filelock 被拒时自己处理 | E2.1–E2.15、E2.16–E2.25、E2.49–E2.51 | 去向与回退顺序：推断；inductor 目录跟随 tempfile：推断（E2.19 与 E2.20 一致，但区分不了写死 /tmp）；wandb 一条由 v1 与 v2 的对比得出（E2.22–E2.25），探针的拒绝是权限错误而盘满是 ENOSPC，所以对盘满仍是推断 |
| 每个 epoch 数据进程的临时目录 pymp-（8 个 worker，每次迭代重新起） | /tmp（根分区），余量会波动（E2.41、E2.42） | formal_tmp | 共享张量交不出：批次不到、worker 活着、.err 里只多一行 traceback；主进程一直等；守护只看存活，不重起、不报警 | E2.26–E2.42 | 本机注入复现：已证（E2.34，与 142 同为 3.10.12）；torch 一侧"一直等"：推断（只见摘录 E2.36、E2.37，构造处不设超时 E2.27）；去向：推断；进程起点定下、之后 formal_tmp 出问题不再回退：推断 |
| HOME 缓存：~/.config、~/.cache、~/.nv 等 | /home | 不变：r3 不改 HOME，必需变量里也没有 XDG_*、MPLCONFIGDIR、CUDA_CACHE_PATH（E2.10） | **未知**。已存在目录上的 mkdir 不占空间（推断）；某库若在主线程写缓存失败且不处理，走第一种失败形态；若在数据进程的后台线程，走第二种 | E2.43–E2.48、E2.21、E2.49–E2.51 | 导入与建模阶段：已证只有两次 mkdir、没有写文件；训练阶段：**未知**；CUDA 缓存：**未知** |
| 日志：守护日志、训练 .out/.err、前置检查输出 | 守护日志与 .out/.err 已在 /tmp3（补充 06）；守护状态在 /home（E2.78） | /tmp3/thsxw_wf/formal_logs 与新根的 logs | /tmp3 满：守护退出且留不下那一行（推断，未演练）；训练写 .out/.err 失败时入口怎样：**未知** | E2.52–E2.63、E2.78 | 去向：已证；失败形态：推断或未知 |
| 检查点与训练产物 | /tmp3/thsxw_wf/train | 不变 | 入口的预算与写失败处理在 entry_budget.py，不在点名范围：**未知**；守护一侧：进程退出即走第一种失败形态 | E2.64–E2.70、E2.49–E2.51 | 去向：已证（含 gate 运行的实例 E2.68）；失败形态：未知 |
| 守护状态、冻结、配置、控制 | /home/thsxw/wf_train（E2.78） | /tmp3 的新根；守护的工作目录也在这里 | /tmp3 满：见日志一行；/home 满：不再影响它们 | E1.32、E1.33、E2.71–E2.74 | 已证 |
| 工作目录回退 | /tmp、/var/tmp 写不进时落到 /home/thsxw/wf_train/entry（E2.14） | 只有 formal_tmp、/tmp、/var/tmp、/usr/tmp 都写不进时才落到这里 | 回退若发生且 /home 也满：找不到可用的临时目录，导入失败，入口退出（推断）。不写字节码缓存（E2.76）；v3.1 守护的 core 上限为 0（E2.77） | E2.6、E2.7、E2.14、E2.15、E2.75–E2.77 | 回退顺序：推断；"除回退外工作目录没有已知写入"：在已读文件内成立，训练阶段别的库按相对路径写：**未知**；r3 起的 v3.2 守护 core 上限是否同为 0：推断（继承起动它的会话） |

### 2.2 证据

| 编号 | 说法 | 来源 | 原文片段 |
|---|---|---|---|
| E2.1 | r3 只在守护的环境里加 TMPDIR | `remote\start_v3_2_r3.sh:283` | «TMPDIR="$TMPD" nohup setsid "$PY" -B tools/formal_daemon_v3_2.py» |
| E2.2 | 那个目录 | `remote\start_v3_2_r3.sh:265` | «TMPD=$T/formal_tmp» |
| E2.3 | $T | `remote\start_v3_2_r3.sh:15` | «T=/tmp3/thsxw_wf» |
| E2.4 | 事先不得存在 | `remote\start_v3_2_r3.sh:275` | «absent "$TMPD"» |
| E2.5 | 起动后核：守护环境里恰一个 TMPDIR，且是它 | `remote\start_v3_2_r3.sh:286-287` | «not one TMPDIR in the environment of $PID» «TMPDIR of $PID is not $TMPD» |
| E2.6 | 守护用不带 env 参数的 Popen 起入口启动器，工作目录在 /home | `remote\formal_daemon_v3_2.py:211-212` | «'/usr/bin/python3', '-B', '-I', '-S', 'entry_launcher.py'» «cwd=CODE + '/entry'» |
| E2.7 | CODE | `remote\formal_daemon_v3_2.py:25` | «CODE = '/home/thsxw/wf_train'» |
| E2.8 | 启动器复制全部环境 | `entry\entry_launcher.py:77` | «child = dict(environ)» |
| E2.9 | 再以它 execve | `entry\entry_launcher.py:133` | «os.execve(child[0], child, child_env)» |
| E2.10 | 必需变量只有五个，没有 TMPDIR、HOME、XDG_* | `remote\make_config_v2.py:72-73` | «'required_process_env': {'CUBLAS_WORKSPACE_CONFIG': ':4096:8', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID'» «'PYTHONHASHSEED': str(seed), 'PYTHONPATH'» |
| E2.11 | 入口只比较必需变量 | `entry\entry_determinism.py:43` | «for name, value in required.items() if environ.get(name) != value» |
| E2.12 | TMPDIR 在记录白名单里，值进 run record，不被比较 | `entry\entry_determinism.py:17` | «'TMPDIR', 'TZ'» |
| E2.12b | 记录的位置 | `entry\train_entry.py:444` | «'env_whitelist': entry_determinism.snapshot_env()» |
| E2.12c | r3 理由文件的同一判断 | `checks\s18_package_r3.reason.txt:16` | «no check compares it» |
| E2.13 | "142 的标准库先取 TMPDIR"：交付报告的说法，所引记录不在点名范围 | `REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md:39` | «142 的标准库先取这个变量» |
| E2.14 | 回退到工作目录：同一报告的说法 | `REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md:105` | «写不进时会落到工作目录» |
| E2.15 | 起动 r3 自述的目的 | `remote\start_v3_2_r3.sh:4-5` | «so that neither it nor the training it starts» «falls back to the working directory under /home» |
| E2.16 | 导入并建模时探针记下 9 次写尝试 | `records\s15_import_writes_142_2.txt:8` | «WRITE_ATTEMPTS 9» |
| E2.17 | filelock 在临时目录里建目录 | `records\s15_import_writes_142_2.txt:13` | «ATTEMPT os.mkdir /tmp/tmpu2m03__p» «filelock/_strict.py:70» |
| E2.18 | wandb 导入时要两个临时目录 | `records\s15_import_writes_142_2.txt:14-15` | «tempfile.mkdtemp /tmp/tmpcl539-not-created-5wandb-media» «tempfile.mkdtemp /tmp/tmpcl539-not-created-6wandb-artifacts» |
| E2.19 | torch 导入时建 inductor 缓存目录 | `records\s15_import_writes_142_2.txt:11` | «ATTEMPT os.mkdir /tmp/torchinductor_thsxw» |
| E2.20 | 探针预设了 tempfile.tempdir，所以上面的 /tmp 是探针定的，看不到回退 | `checks\s15_import_writes_142_v2.sh:51` | «tempfile.tempdir = '/tmp'» |
| E2.21 | 探针看不到的 | `checks\s15_import_writes_142_v2.sh:4` | «Not seen: writes made in C without a Python audit event, CUDA start-up, the data loader's workers, the trainer.» |
| E2.21b | 探针跑的真实函数 | `checks\s15_import_writes_142_v2.sh:3` | «Real functions: load_runtime, resolve_model_config, build_model.» |
| E2.22 | v1 拒绝所有建目录时导入失败 | `records\s13_import_writes_142_1.txt:4` | «STAGE failed PermissionError(13, 'read-only probe')» |
| E2.23 | v1 失败前最后一次尝试是 wandb 的临时目录 | `records\s13_import_writes_142_1.txt:11` | «ATTEMPT os.mkdir /tmp/tmp_xs4uncewandb-media» |
| E2.24 | v2 只让 filelock 照旧被拒，其余 mkdtemp 改为记下不建 | `records\s15_import_writes_v1_v2.diff:9` | «the hook refuses it and filelock copes» |
| E2.25 | v2 导入与建模都通过 | `records\s15_import_writes_142_2.txt:4-6` | «STAGE load_runtime ok» «STAGE build_model ok parameters=15184685» |
| E2.26 | 数据进程不常驻 | `entry\train_entry.py:346` | «persistent_workers stays off» |
| E2.27 | 构造 DataLoader 的那一处，不传超时（EXPECT 行：整份文件没有 timeout 一词） | `entry\train_entry.py:347-349` | «num_workers=values['load_num_workers']» «generator=generator, persistent_workers=False» |
| E2.28 | gate 运行记录：8 个、不常驻 | `records\s18_measure_142_1.txt:195` | «"num_workers":8,"persistent_workers":false» |
| E2.29 | 142 的标准库：交出 fd 用的监听地址建在 util.get_temp_dir() 下 | `records\s17_worker_tmp_142_1.txt:11` | «return tempfile.mktemp(prefix='listener-', dir=util.get_temp_dir())» |
| E2.29b | 这份记录是 142 上源码的原样行 | `checks\s17_worker_tmp_142_v1.sh:2` | «prints source lines of the standard library and of the bound venv's torch» |
| E2.30 | 默认地址族 | `records\s17_worker_tmp_142_1.txt:130` | «DEFAULT_FAMILY AF_UNIX» |
| E2.31 | torch 交出共享张量走 DupFd | `records\s17_worker_tmp_142_1.txt:134-135` | «fd, size = storage._share_fd_cpu_()» «df = multiprocessing.reduction.DupFd(fd)» |
| E2.32 | 标准库的 DupFd 走 resource_sharer | `records\s17_worker_tmp_142_1.txt:57` | «return resource_sharer.DupFd(fd)» |
| E2.33 | 送数的后台线程出错只调 onerror，后者打印 traceback | `records\s17_worker_tmp_142_1.txt:121-129` | «onerror(e, obj)» «traceback.print_exc()» |
| E2.34 | 本机注入（与 142 同版本）：pymp- 建不出时批次不到、worker 活着，只留一行 ENOSPC | `records\s17_tmp_full_local_1.txt:1-4` | «observed 3.10.12» «with the fault nothing arrives and the worker lives» «No space left on device (injected): '/tmp/pymp-wz4v_y3o'» |
| E2.35 | 注入方式 | `checks\s17_tmp_full_local_v1.py:3` | «ENOSPC is injected at os.mkdir for 'pymp-' only» |
| E2.36 | torch 主进程在 worker 死掉时才报错（摘录） | `records\s17_worker_tmp_142_1.txt:146-147` | «failed_workers.append(w)» «if len(failed_workers) > 0:» |
| E2.37 | 设了超时才走另一支（摘录） | `records\s17_worker_tmp_142_1.txt:151` | «if self._timeout > 0:» |
| E2.38 | 守护只看进程是否存活 | `remote\formal_daemon_v3_2.py:334` | «if info['state'] != 'running' or alive(rid, info):» |
| E2.39 | 存活的判据 | `remote\formal_daemon_v3_2.py:223` | «return p.poll() is None» |
| E2.40 | 交付报告当时对 /tmp 的结论 | `REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md:22` | «不报错退出、不重来、不报警» |
| E2.41 | r3 之前根分区的一次余量读数 | `records\s17_worker_tmp_142_1.txt:152` | «AVAIL / 49108840448 iavail=93228830» |
| E2.42 | 它会波动 | `REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md:104` | «它在波动，不是一路下降» |
| E2.43 | 导入时 matplotlib 在 HOME 下建两个目录 | `records\s15_import_writes_142_2.txt:9-10` | «ATTEMPT os.mkdir /home/thsxw/.config/matplotlib» «ATTEMPT os.mkdir /home/thsxw/.cache/matplotlib» |
| E2.44 | 两个目录 11-22 已存在 | `records\s11_fetch_142_1.txt:11-12` | «755 thsxw 2049:192689453 /home/thsxw/.cache/matplotlib» «755 thsxw 2049:192689443 /home/thsxw/.config/matplotlib» |
| E2.45 | matplotlib 确已加载 | `records\s15_import_writes_142_2.txt:7` | «modules loaded matplotlib=True» |
| E2.46 | CUDA 的 HOME 缓存目录存在 | `records\s11_fetch_142_1.txt:13` | «700 thsxw 2049:192577553 /home/thsxw/.nv/ComputeCache» |
| E2.47 | /home 所在设备 | `records\s11_fetch_142_1.txt:9` | «2049:192577537 /home/thsxw» |
| E2.47b | /tmp 与 /tmp3 是另外两个设备 | `records\s11_fetch_142_1.txt:15-16` | «64768:52166657 /tmp» «2080:2 /tmp3» |
| E2.48 | 此刻的余量（09:43） | `records\s18_hold_look_142_1.txt:23-24` | «AVAIL /home 388602777600» «AVAIL /tmp3 3576666783744» |
| E2.49 | 进程结束而结果不是 finished：记 interrupted_unused | `remote\formal_daemon_v3_2.py:343` | «info['state'] = 'interrupted_unused'» |
| E2.50 | 6 小时内第二次：ALERT，不再重起 | `remote\formal_daemon_v3_2.py:351-358` | «if len(recent) >= 2:» «two interruptions within 6 h; no restart» |
| E2.51 | 否则换身份重起 | `remote\formal_daemon_v3_2.py:360` | «info['restart_pending'] = True» |
| E2.52 | 守护日志在 /tmp3 | `remote\start_v3_2_r3.sh:20-25` | «LOGS=$T/formal_logs» «NEWLOG=$LOGS/formal_daemon_v3_2.log» |
| E2.53 | 守护的标准输出与错误接到它（打开一次，之后按描述符写） | `remote\start_v3_2_r3.sh:283` | «>> "$NEWLOG" 2>&1» |
| E2.54 | 训练的 .out/.err | `remote\formal_daemon_v3_2.py:209-210` | «out = open(LOGS + '/%s.out' % rid, 'ab')» «err = open(LOGS + '/%s.err' % rid, 'ab')» |
| E2.55 | LOGS 常量 | `remote\formal_daemon_v3_2.py:31` | «LOGS = '/tmp3/thsxw_wf/formal_logs'» |
| E2.56 | 前置检查的输出写在新根 | `remote\formal_daemon_v3_2.py:184` | «open(W + '/logs/%s.preconditions.txt' % rid, 'x'» |
| E2.57 | Lightning 不建 logger | `entry\train_entry.py:354` | «'logger': False» |
| E2.58 | 守护的 log 是带 flush 的 print | `remote\formal_daemon_v3_2.py:51` | «print(now(), *a, flush=True)» |
| E2.59 | 主循环的异常处理里也调 log | `remote\formal_daemon_v3_2.py:389-391` | «log('loop error', repr(exc))» «time.sleep(120)» |
| E2.60 | v3.1 在 /home 满时每 2 分钟记一行 | `records\s18_measure_142_1.txt:21-22` | «2026-11-22T23:11:39+0800 loop error OSError(28, 'No space left on device')» «2026-11-22T23:13:39+0800 conditions» |
| E2.61 | /home 有空间后回到每 10 分钟一轮 | `records\s18_measure_142_1.txt:107-109` | «2026-11-23T00:37:46+0800 loop error» «2026-11-23T00:49:46+0800 conditions» |
| E2.62 | 那是 v3.1 的日志 | `records\s18_measure_142_1.txt:5` | «### v3.1 log, every line» |
| E2.63 | 交付报告已指出单一故障域 | `REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md:41` | «单一故障域更集中» |
| E2.64 | 训练产物的根 | `remote\formal_daemon_v3_2.py:28` | «OUT = '/tmp3/thsxw_wf/train'» |
| E2.64b | 每次运行的 output_dir | `remote\formal_daemon_v3_2.py:135` | «'output_dir': OUT + '/' + rid» |
| E2.65 | Lightning 的根目录在入口的预留根里 | `entry\train_entry.py:353-358` | «default_root_dir stays inside the reserved root» «'default_root_dir': run_dir}» |
| E2.66 | output_dir 必须在 write_domain 之内 | `entry\entry_config.py:536` | «is outside write_domain» |
| E2.67 | 两者都由 out_root 定 | `remote\make_config_v2.py:65-66` | «'output_dir': os.path.join(kv.get('out_root', '/tmp3/thsxw_wf/train')» «'write_domain': kv.get('out_root', '/tmp3/thsxw_wf/train')» |
| E2.68 | gate 运行的检查点确实写在 /tmp3 | `records\s18_measure_142_1.txt:199` | «/tmp3/thsxw_wf/gates/gate1_s1_nopin/runs/22b0c9a9ce6947ddb54d02759a12c32f/pilot_last.ckpt» |
| E2.69 | 入口预算 | `remote\make_config_v2.py:80` | «'local_budget': {'quota_bytes': 40 * GIB, 'free_floor_bytes': 150000000000}» |
| E2.70 | 起动前的 /tmp3 余量线 | `remote\start_v3_2_r3.sh:31-32` | «TMP3_BASE=278849018880» «TMP3_PER_BATCH=73000000000» |
| E2.70b | 线的算法 | `remote\start_v3_2_r3.sh:104` | «need=$(( TMP3_BASE + left * TMP3_PER_BATCH ))» |
| E2.71 | 控制与申请写在新根 | `remote\formal_daemon_v3_2.py:133-134` | «ctl = W + '/control/%s.stop_request.json' % rid» «app = W + '/configs/application_%s.json' % rid» |
| E2.71b | 冻结写在新根 | `remote\formal_daemon_v3_2.py:116` | «CODE + '/tools/make_frozen.py', CODE + '/entry', W + '/frozen', 'f20'» |
| E2.72 | 守护的工作目录是新根 | `remote\start_v3_2_r3.sh:277` | «cd "$R"» |
| E2.73 | R | `remote\start_v3_2_r3.sh:16` | «R=$T/formal_v3_2» |
| E2.74 | make_config v2 不用临时文件 | `remote\make_config_v2.py:6` | «import hashlib, json, os, sys» |
| E2.75 | 入口工作目录（11-22 读数） | `records\s11_fetch_142_1.txt:14` | «755 thsxw 2049:192656490 /home/thsxw/wf_train/entry» |
| E2.76 | 不写字节码缓存：启动器给入口的解释器参数 | `entry\entry_launcher.py:22` | «INTERPRETER_ARGS = ('-B',)» |
| E2.77 | v3.1 守护的 core 上限 | `records\s11_fetch_142_1.txt:5` | «daemon 1176095 Max core file size        0» |
| E2.78 | v3.1 的状态文件在 /home（起动 r3 核它未变） | `remote\start_v3_2_r3.sh:139` | «same "$W/daemon_state.json" "$STATE_SHA"» |
| E2.78b | 起动 r3 里的 $W | `remote\start_v3_2_r3.sh:14` | «W=/home/thsxw/wf_train» |
| E2.79 | r3 之前交付报告的说法 | `REPORT_CL471_REHEARSAL_STOP_20261123.md:67` | «并不免除对根分区的依赖» |

### 2.3 没有覆盖的

1. 142 上训练全程（150 轮）的写入记录：没有。导入探针看不到 C 层写入、CUDA 起动、数据进程与 trainer（E2.21）。
2. 标准库 tempfile 的取值与回退、multiprocessing 的 get_temp_dir：142 上的源码行不在点名文件里（E2.13 所引记录未打开）。
3. make_frozen.py、launch_preconditions_v1.py、entry_budget.py 不在点名范围：它们的临时文件与盘满处理没有读。s15 的 A 项只说明它们的字面量不点名旧写入位置（E1.2）。
4. 新观察与告警（"训练无进展"等）能不能发现第二种失败形态：不在点名范围，未核。
5. HOME=/home/thsxw 是派发给出的；点名文件里没有守护 environ 的读数。E2.43 只说明探针所在的会话里 matplotlib 取了 /home/thsxw。
6. 可选，未做，不在包里：守护环境再加 XDG_CACHE_HOME、XDG_CONFIG_HOME、MPLCONFIGDIR、CUDA_CACHE_PATH，指向 /tmp3 下 700 的目录，可把 HOME 缓存也移出 /home。这些名字不在入口的记录白名单里（EXPECT 行），run record 不会记下它们。是否值得，由审查方定。

## 3 P3：/tmp3 是 777 且没有 sticky 位

这条前提要求写清后果与能做、做不到的，不是判成立与否。

**带来什么：**

1. 任何能登录 142 的账号都能在 /tmp3 里给我们的顶层目录 thsxw_wf 改名（E3.1）。父目录没有 sticky 位，改名就不要求是属主（推断：Linux 的权限规则，点名文件里无可引）。
2. 他们删不掉 thsxw_wf 里的东西，也删不掉非空的 thsxw_wf：删除要对所在目录有写权限，thsxw_wf 是 755（E3.2），新根与 formal_tmp 是 700（E3.5、E3.6）。他们能读 755 目录里的东西，包括守护按 umask 0022 新建的 train 目录及其中的检查点（E3.4、E3.15）。以上权限语义都是推断。
3. 改名之后，同名路径可被别人重建，内容由他定。守护每轮按路径读新根的 GATES_PASSED.json（E3.10），每起一次运行就按路径执行新根里的 make_config_v2.py（E3.11），执行前不核它的 SHA；守护唯一核 SHA 的是 /home 下的前置检查脚本（E3.12）；make_config_v2.py 的 SHA 只在起动 r3 那一刻核（E3.13）。所以两次脚本运行之间，换进来的目录会被守护当真读、并以我们的账号当真执行（11-22 已报过，E3.14）。有意替换要有人刻意为之；更现实的是意外的改名或整体搬移。
4. 只改名、不重建：守护与训练按绝对路径的下一次打开失败（路径都是绝对常量，E1.32、E2.55、E2.64），守护记 loop error（E2.59）。已打开的描述符（守护日志 E2.53，训练的 .out/.err E2.54）仍写进被改了名的文件，所以那一行 loop error 不在观察脚本按路径读的地方（推断）。训练进程按路径写检查点失败时怎样：**未知**。
5. 空间：任何账号都能把 /tmp3 写满（与 sticky 无关）。r3 之后临时目录也在 /tmp3，后果见第 2 节的日志与每个 epoch 两行。

**能做的：**

- 包里已有：新根及其六个子目录必须是 thsxw 700（E3.5）；formal_tmp 事先不得存在、新建为 700 并核对（E2.4、E3.6）；停、起与核对脚本的条件组里，top_ok 核 thsxw_wf 是目录、不是链接、属主 thsxw、与 /tmp3 同设备（E3.7）——只在这些脚本运行的那一刻核（E3.8）；起动成功行记下 thsxw_wf 的设备与 inode（E3.9），供之后对照。
- 可做、点名文件里没看到：把 thsxw_wf 自身从 755 改为 700（只挡读，不挡改名）；让观察脚本每轮对照 E3.9 记下的身份。观察脚本是否已有这项告警，不在点名范围，**未核**。

**做不到的：**

- 给 /tmp3 加 sticky 位、改它的属主或权限：属主是 root（E3.1），裁定不许 sudo（E3.16）。
- 防止 thsxw_wf 被改名或替换；防止别人写满 /tmp3。
- 守护一个字节不改（E1.36）的前提下，让守护在运行中发现目录被换、或在执行前核 make_config_v2.py：守护里没有这一步（E3.11、E3.12）。

### 3.1 证据

| 编号 | 说法 | 来源 | 原文片段 |
|---|---|---|---|
| E3.1 | /tmp3 是 777、属主 root、没有 sticky；/tmp 是 1777 | `records\s11_fetch_142_1.txt:15-16` | «STAT 1795360071 1777 root 64768:52166657 /tmp» «STAT 1795251568 777 root 2080:2 /tmp3» |
| E3.2 | 我们的顶层目录是 755 | `records\s11_fetch_142_1.txt:17` | «755 thsxw 2080:137297921 /tmp3/thsxw_wf» |
| E3.3 | 这些权限的读数时刻 | `records\s11_fetch_142_1.txt:3` | «NOW 2026-11-22T23:34:34+08:00» |
| E3.4 | 守护的 umask | `records\s11_fetch_142_1.txt:6` | «daemon umask Umask:» «0022» |
| E3.5 | 新根与六个子目录必须 thsxw 700 | `remote\start_v3_2_r3.sh:230-231` | «for d in "$1" "$1/configs" "$1/control" "$1/frozen" "$1/logs" "$1/refs" "$1/tools"; do» «"thsxw 700"» |
| E3.6 | formal_tmp 建为 700 并核对 | `remote\start_v3_2_r3.sh:281-282` | «mkdir -m 700 -- "$TMPD"» «owner or mode of $TMPD» |
| E3.7 | top_ok：目录、非链接、属主、同设备 | `remote\start_v3_2_r3.sh:93-96` | «our directory on /tmp3 is still ours and is not a link» «not on the /tmp3 device: $T» |
| E3.8 | top_ok 在条件组里调 | `remote\start_v3_2_r3.sh:237-238` | «group1() {» «top_ok» |
| E3.9 | 起动成功行打印身份 | `remote\start_v3_2_r3.sh:294` | «identity=$(stat -c '%d:%i' "$T")» |
| E3.10 | 守护每轮按路径读新根的 GATES_PASSED | `remote\formal_daemon_v3_2.py:320` | «b = os.path.exists(W + '/GATES_PASSED.json')» |
| E3.11 | 每起一次运行就按路径执行新根里的 make_config_v2.py | `remote\formal_daemon_v3_2.py:150` | «[PY, '-B', W + '/tools/make_config_v2.py', 'formal', cfg» |
| E3.12 | 守护只核前置检查脚本的 SHA，它在 /home | `remote\formal_daemon_v3_2.py:176-177` | «checker = CODE + '/tools/launch_preconditions_v1.py'» «if sha(checker) != CHECKER_SHA256:» |
| E3.13 | make_config_v2.py 的 SHA 由起动 r3 核 | `remote\start_v3_2_r3.sh:213` | «tools/make_config_v2.py» |
| E3.14 | 11-22 已报的推断 | `REPORT_CL471_HOLD_AND_MOVE_STOP_20261122.md:86` | «整个改名换掉，届时守护会以我们的账号执行换进来的» |
| E3.15 | 守护以默认权限建 train 目录 | `remote\formal_daemon_v3_2.py:105` | «os.makedirs(OUT, exist_ok=True)» |
| E3.16 | 不许 sudo | `..\cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md:71` | «不用 sudo» |
| E3.17 | 拦截文件是 644 的普通文件（说的是文件，不是它所在的目录） | `records\s18_hold_look_142_1.txt:5` | «hold present regular thsxw 644 73 bytes» |

### 3.2 没有覆盖的

- thsxw_wf 下 repack、markers、xfer、formal_logs 等目录的权限：点名文件里没有 stat 读数，**未知**。拦截文件的读数（E3.17）说的是文件本身。
- /tmp3 与 thsxw_wf 的权限读数是 11-22 23:34 的（E3.3），之后没有重读。
- 观察脚本对目录身份变化的告警：不在点名范围，**未核**。

## 4 本节未能取证的说法（汇总）

1. 标准库 tempfile 优先取 TMPDIR、写不进时的回退顺序（formal_tmp、/tmp、/var/tmp、/usr/tmp、工作目录）、每个进程只定一次且 fork 出的 worker 继承：推断。
2. torch 的 inductor 缓存目录跟随 tempfile：推断。
3. 训练阶段 HOME 下的写、CUDA 的 HOME 缓存：未知。
4. 数据进程交不出批次时主进程"一直等"：torch 一侧推断。
5. /tmp3 满时 v3.2 守护退出且不留记录：推断，未演练。
6. 权限语义（改名不要求属主、非空目录删不掉、755 目录里别人删不了）：推断。
7. 观察脚本的目录身份告警：未核。
8. 入口预算与检查点写失败的处理：未知。
9. 守护进程的 HOME：派发给出，未见读数。
