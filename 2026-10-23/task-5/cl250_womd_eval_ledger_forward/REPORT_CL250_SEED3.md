# CL250 补充 04 报告：第三颗种子（20261008）的评估账本前向

第三颗的账本前向已完成：5,858 个超集窗口，2,505,514 个动作，格式 `xy30`，每窗另存完整 S0。B0、B1、B3 全部通过，20261008 的动作身份表与 20261006 逐字节相同。运行标识 `phase_b_s3`，241 输出目录 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/`。部署于 2026-11-20 10:48:04，`DONE_ledger_20261008` 写于 11:27:09，`DONE_phase_b_s3` 写于 11:27:09（UTC+08:00，下同）。到此结束，未启动任何后续步骤。

## 0. 绑定核对

开工前（约 00:36）逐个核对 SHA-256，全部与派发所列一致。

| 文件 | SHA-256 |
|---|---|
| `cl381_overnight_womd_seed3\PROMPT_CL250_SUPPLEMENT_04_SEED3.md` | `69cb93373aa925f2da46b57b955e608afbfcfa5ecd81215d2e37c18370458f5c`（00:36 核对时；现为 `b2ca0bb6…`，见下） |
| `PROMPT_CL250_womd_eval_ledger_forward.md` | `9a334a1ac8be0ac766997f0891e0039857aa104d464538530574515e85be5b81` |
| `PROMPT_CL250_SUPPLEMENT_03.md` | `bea5fee8863dd286f503bc86a9102505eafe2d39db61fe34ee8aff697bcc38fa` |
| `REPORT_CL250_PHASE_B.md` | `2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958` |
| `forward_cl250_r3.py` | `c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21` |
| `run_b_cl250_r3.py` | `c7fc06d84df95f54f41a1e421b42f17221a2373da39f04d5ff74ba108ed410c9` |
| `deploy_phase_b_r3_241.sh` | `4e1c9971532ce28ab530bd0f6cbb599aecf9358658c7ec745d83d376b8e25816` |
| `cl375_rulings_cl308_time_line\PROMPT_CL308_WAVE1_RESUME2.md` | `0a09d25a65081f5a1bd5bc5b39735c813708a6e88bd587024827373397aeb003` |

**派发文件在核对之后被改过一次。** 写报告时（11:3x）发现：本补充文件修改时间为 00:42:01，现 SHA-256 为 `b2ca0bb6c3fabfc54c385375933863dfaac88660abbf30c8937324594ab10d55`，4,725 字节。

- 唯一的改动是在第零节末尾新增第 41–45 行：等待期间先做第一节的代码派生与本机测试（不部署到 241）和第二节"不重做阶段 A"的只读核对；前向必须等训练结束、B0 全部通过之后才开始。
- 删去这几行后的字节逐位等于开工时核对的 `69cb9337…`，共 4,436 字节，所以其余文字未变。
- 本次执行与新增的这一段一致：等待期间只做了代码派生、本机测试与只读核对；部署在 10:48:04，即训练结束、B0 各项通过之后。

用户给出的 SHA 是旧值，这里两者都记下。

## 1. 与派发不同的两处，均经用户在本会话内同意

1. **第五处代码差别：第三颗的配置绑定。** 照补充 04 只改四处时，`forward_cl250_r3.py` 第 220 行会因 `CONFIG_DIFF_CL250.json` 的 `binds` 只有 20261006、20261007 而 `KeyError`；主派发 B2 本身也要求取第三颗自己的训练记录。开工前提问，用户 00:5x 裁定按"从第三颗的配置绑定"执行，另加四条（原话记在 `seed3/RULING_2026-11-20_seed3_config_bind.md`）。执行结果见第 9 节。
2. **使用了 workflow。** 派发写明不使用 workflow 与子代理。用户在本会话两次明说"I permit you to use the workflow to help you do this task efficientlty"。据此只用了一次：部署前三个只读复核代理（派生合规、241 运行风险、硬性规则与等待逻辑），不碰 241，约 70.8 万子代理 token。处理记录见第 5 节。

## 2. 等待日志摘要

日志 `seed3/records/WAIT_LOG_seed3.jsonl`。本机后台等待，241 上不留进程；每次一条短 SSH，首条命令 `nvidia-smi`，只读。24 小时上限自第一次启动起算（00:43:59）。

- **第 1 版（00:43:59 起）：** 读数 #44、#45、#47，均为 epoch 078、进程在。约 01:14 本机停下，按部署前复核改为第 2 版（第 5 节第 1–6 项）。
- **第 2 版（01:29:48 起）：** epoch 095 之前每 15 分钟一次，之后每 5 分钟一次。"进程已不在"按 `/proc/588710/cmdline` 不再是本运行的 `train_entry.py` 判定，`ps -p` 的读数另记；同时读 job 包装进程（PID 588564）是否仍在。
- **连接失败：** 07:31、07:47、08:02 连续 3 次（#78–#80，`Connection timed out`），08:02:32 试 `rasdial NEWSLAB442` 一次，rc 0；08:17 起恢复。
- **被外部终止一次：** 10:30:13，等待进程（PID 36640）在两次读数之间被终止，退出码 −1，非判定结果。CL308 会话 10:30:23 的日志写明：它停掉了"a python process running wait_training_end.py created 01:29:47 (pid 36640)"，以为是自己的；实际是本任务的等待（本任务脚本名 `wait_training_end_s3.py` 被其搜索匹配）。10:31:10 重启，10:32:31 改用逐字节相同、改了名字的副本 `s3_trainend_watch.py` 再启动（SHA `e2fcf181…` 不变），24 小时窗口不变。读数间隔未因此超过 5 分钟：#105 10:30:01，#106 10:31:10，#107 10:32:32，#108 10:37:40。
- **读数：** 共 60 次（含确认读数），成功 57 次、失败 3 次，SSH #44–#110（CL250 自己的 `phase_b/ssh_log.py`）。
- **训练进度：** epoch 078 于 00:44，085 于 05:16，090 于 07:01，095 于 08:32，099 于 10:24；10:47:48（#110，远端 10:47:47）读到正常结束。
- **`/mnt/evo` 剩余：** 等待期间在 171.7 GB 与 309.3 GB 之间波动，系他人写入，未接近停止线。

## 3. B0 逐项核对（20261008）

三层读数一致：等待的结束读数（#110，10:47:47）、部署前只读预检 p03（#111，10:47:50）、控制器 B0（10:48:05，`B0_READY.json`）。

| 核对项 | 结果 |
|---|---|
| `job/terminal.json` | `completed_finished` |
| lineage 中 `checkpoint_complete` | 恰好 100 条，最后一条 epoch = 100 |
| console.log 中 out of memory / Traceback / nan / killed | 0 / 0 / 0 / 0 |
| 最后一个 checkpoint | `/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-b84282ba2af3d479d.ckpt`。检查点目录中唯一的 `epoch=100-*.ckpt`，即 lineage 最后一条所记的文件 |
| checkpoint SHA-256 | `240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5`，与 lineage 一致（p03 与控制器 B0 各算一次） |
| lineage 文件 SHA-256 | `15351907d85b6e4d44b6524a58ee2ce928fec58af863b3f6cd398d638a3d2e7a` |
| PID 588710 | 已不在：`/proc/588710` 不存在，`ps -p` 也无此进程；job 包装进程 588564 也已退出 |
| 控制器 B0 等待 | 0.673 秒，首次核对即通过 |

## 4. 三个派生文件

由 `seed3/derive_s3.py` 对 r3 三件做逐处计数的精确替换生成。每处替换都断言恰好出现一次，并检查没有残留的 r3 路径。完整 diff 见附录 A–C。

| 文件 | SHA-256 | 相对 r3 的差别 |
|---|---|---|
| `forward_cl250_s3.py` | `1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07` | 差别 2（`ROOT`）；差别 1（`SEEDS = (20261008,)`）；差别 4（身份表恒与 `phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl` 比较）；差别 5（绑定改从 `phase_b_s3/CONFIG_BIND_20261008.json` 读） |
| `run_b_cl250_s3.py` | `5832d0ae7090b09d82c0439899066b6e3f00ce8077592edaea199ab3e9ad3053` | 差别 2（`ROOT`、调用的前向脚本名、`DONE_`/`STOP_` 标记名）；差别 1（`SEEDS`）；差别 3（B0：删去"第三颗已启动"的核对，加入 PID 588710 已不在，以 `/proc` cmdline 判定）；差别 5（`bind_config()` 及其在 `main()` 中的调用） |
| `deploy_phase_b_s3_241.sh` | `009d55da7264851bd816330492de39b495a43ed62029ba90d3cc930a4bb40c28` | 差别 2：目录、`RUN_STATE` 抬头、启动的脚本名、打印文字；两行 base64 换成上面两件。第 14 行阶段 A 绑定与第 19 行磁盘线不变 |

以下与 r3 逐字节相同：选卡函数 `gpu_selection()`、终态与 checkpoint 核对 `completed()`、B1 `gate()`、账本 `ledger()` 的计算与自检、数值配置（`highest`、确定性、批大小 128、批次不跨窗口）、环境变量、70 GB 磁盘线。

diff 文件：`seed3/diff_forward_cl250_r3_to_s3.patch`（`78c8e91c…a344`）、`seed3/diff_run_b_cl250_r3_to_s3.patch`（`28ea9a5d…45ae`）、`seed3/diff_deploy_phase_b_r3_to_s3.patch`（`bfb5f916…6d56`，两行 base64 以文件名与 SHA 代替）。第一版派生（未部署）的 SHA 记在 `seed3/records/superseded_trio_v1.sha256`。

## 5. 部署前的本机测试与复核

- **本机测试（补充 04 第一节第 3 条）：** `seed3/harness/test_s3_local.py`，用 r3 与 s3 两套脚本对同一合成输入运行，使用真实的 cl131 工具（`tools_sha256` = `914a27ae…`），模型以确定性假前向代替。25 项全部通过（`records/harness_run_2.txt`）。
  - s3 的 B1 输出、账本分块、INDEX、身份表与 r3 的 20261006 逐字节相同。
  - HEADER 只差 `seed`、`checkpoint`；DONE 文件只差 `seed`、用时与 HEADER 的 SHA。
  - 绑定确实来自 `CONFIG_BIND_20261008.json`。
  - 种子参数只接受 20261008。
  - 各停止条件都会触发：身份表不符、源码 SHA 不符、终态异常、lineage 99 条、console 出错、checkpoint SHA 不符、无满足条件的卡、配置 SHA 与钉死值不符、预处理键不同（训练侧与评估侧）、跨种子键超出、训练→评估键超出、阶段 A 重放不符、`unitraj_root` 不同、进程仍在则等待、PID 被他人复用视为已不在。
- **流程模拟：** 等待逻辑模拟 11 项、总控流程模拟 6 项，全过。
- **241 只读试跑：**
  - 配置绑定 #46（第一版）、#50（第二版），均通过。
  - 显卡探测 #51。
  - 完整预检 #53：训练尚未结束，其余全部通过。
- **三视角只读复核：** 无阻断项。改了 16 处，或在报告中披露，逐项见 `seed3/REVIEW_DISPOSITION_seed3.md`。要点：
  - 等待逻辑三处：只等 120 秒、确认读数不复判、超时未防。
  - PID 复用。
  - 撤回 `run_b` 文档字符串的改动，与 r3 逐字节相同。
  - `CONFIG_BIND` 的跨种子标签改为种子号。
  - 补存部署脚本的 diff。
  - 补 4 项测试。

## 6. 阶段 A 交付物与输入缓存（补充 03 第 1 条）

- **本机：** `SHA256SUMS_CL250.txt` 所列 159 个文件中 158 个吻合。不吻合的一个是 `phase_b/ssh_log/index.jsonl`：SSH 包装器每次调用都在末尾追加一行，文件只追加不改写。记录的 SHA 等于当前文件前 30 行的 SHA（r2/r3 追加了 31–42 行，本任务追加了 43 行以后）。见 `seed3/records/local_index_prefix_check.txt`。其余阶段 A 交付物未改，`CONFIG_DIFF_CL250.json` 仍为 `65884be3…`。
- **241（p03，#111，部署前 14 秒）：**
  - 9 个阶段 A 绑定文件 SHA 全部吻合，包括 `INPUT_SUMMARY.json`、`STORAGE_POLICY.json`、`CONFIG_DIFF_CL250.json`、`cache/WINDOWS.jsonl`、`DONE_conversion`、`DONE_windows`、`DONE_inputs_shared`、`STOP_phase_b`、`INPUT_PROCESS_ACCESS.jsonl`。
  - 超集清单 5/5、共用输入 4/4 吻合。
  - 5,858 个窗口的 11,716 个缓存文件（meta 与 npz）逐个核 SHA，0 不符。
  - 存储格式 `xy30`。
  - `phase_b_r3` 已完成、无停止标记，20261006 身份表 SHA 为 `018e82f1…`。
  - `phase_b_s3` 事先不存在。

## 7. B1 与 B3

| B1 核对（20261008） | 结果 |
|---|---:|
| 工具生成的 S0 输入与数据集类原生输出逐位一致 | 5,858/5,858 |
| 重复前向：完整 S0 轨迹与模态分数逐位一致 | 5,858/5,858 |
| 重复轨迹最大差、模态分数最大差 | 0、0 |
| Top-1 槽位不一致数 | 0 |
| 删除后写回逐位复原 | 77,678/77,678 |
| 槽位与原始 Track.id 一致 | 5,858/5,858 |

动作数：原生 5,858、删除 77,678、替换 2,344,300、顺序对照 77,678，合计 2,505,514，与阶段 A 逐窗一致，与前两颗相同。

B3 自检分两层，均未涉及真值。前向进程在写每个窗口前断言；完成后 p05 另行回读，用时 14.9 秒。

- 动作数与 `INPUT_SUMMARY.json`、阶段 A 逐窗一致；账本中 S0 的轨迹与模态分数与 B1 输出逐位一致；无 NaN/Inf。
- p05 回读 5,858 个分块：逐个核对 INDEX 中的 SHA、字段集合、存储形状（`traj` 与 `order_traj` 为 6×30×2，`full_s0` 为 6×60×5）、完整 S0 与 B1 的逐位一致、有限值，全部通过。
- **补充 04 另加的一条：** 20261008 的 `ACTION_IDENTITIES.jsonl` 与 `phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl` 逐字节相同，两者 SHA-256 都是 `018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5`。前向内比较 SHA，p05 再比较全部字节。
- 241 上 `phase_b_s3/` 内全部 `.py` 经 AST 检查：主派发禁止的评分与统计调用、导入均为 0。

## 8. 前向用时、所用卡与同卡进程、账本大小

| 项 | 20261008 | r3 参考（20261006 / 20261007） |
|---|---:|---:|
| B1 阶段秒数 | 961.271 | 1,431.744 / 1,496.810 |
| 账本前向阶段秒数 | 1,367.514 | 3,041.750 / 2,710.961 |
| 部署到 `DONE_phase_b_s3` | 2,344.7 秒（10:48:04.5–11:27:09.2） | — |
| 账本逻辑字节 | 3,772,781,399 | 3,772,781,399 |
| 账本文件分配字节 | 3,784,982,528 | 3,784,982,528 |
| 续跑窗口数 | 0 | 0 |

- **所用卡：** GPU 1，UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`，B0 时剩余 24,801 MiB。
- **为什么不是空闲卡：** 训练结束时两张卡都不空闲，各有同一个他人进程 PID 3684463（`hw5_c1fchk_L4`；B0 快照中 GPU 0 上 7,480 MiB、GPU 1 上 7,320 MiB）。所以按"剩余显存 ≥ 8 GiB 且较多的一张"选了 GPU 1，用的是 r3 原样的 `gpu_selection()`。B0 时两卡都没有 WOMD 训练进程。
- **同卡进程：** GPU 1 上只有 PID 3684463（7,320 MiB）。
- **部署门控：** 部署前由 p03 用同一函数判卡（10:47:50，GPU 1，25,443 MiB），无需等待。每个阶段启动前控制器再核一次 ≥ 8 GiB。
- 未出现 OOM。

## 9. 第三颗的配置绑定（裁定四条的执行结果）

`phase_b_s3/CONFIG_BIND_20261008.json`，SHA-256 `eef799d5981a25eb29e5d220bf7a53a7197872d0029331fb2102a93626744a99`，10:48:04.6 由控制器写入。

1. **不改阶段 A 交付物：** `CONFIG_DIFF_CL250.json` 仍为 `65884be3…`。第三颗的绑定只写进上述文件，以 `x` 模式新建。
2. **配置 SHA 用完整值钉死并核对：** 钉死值 `2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61`，来自 CL268 于 2026-11-18 12:30 在 241 上的实测（`cl131_post_seed2_tools\phase_b\ssh_log\0454`），与 CL268 第一阶段回报第 17 行的前后缀一致。`womd-s20261008-v2.json` 实测一致；前向进程启动时再核一次。
3. **预处理键与差异键：**
   - 四个预处理键逐键比较，20261006、20261007、20261008 与评估配置完全一致：`max_num_agents` 15、`past_len` 21、`future_len` 60、`remove_outliers` false。
   - 第三颗与前两颗的差异只有 `exp_name` 与 `seed`。
   - 训练→评估的差异键为 `cache_path`、`exp_name`、`max_data_num`、`only_train_on_ego`、`seed`、`starting_frame`、`train_data_path`、`val_data_path`，与阶段 A 对 20261007 的差异键相同。
   - 其中 `seed` 一项：评估配置沿用 20261006 的 `seed`，训练值为 20261008。阶段 A 对 20261007 也是如此，按阶段 A 实现的允许集合放行，照实列出。
   - 同一函数先重放阶段 A 对前两颗的记录（binds、train_to_eval、training_cross_seed），全部与 `CONFIG_DIFF_CL250.json` 一致。
4. **UniTraj 副本与 `autobot.py` 的 SHA 对照第三颗自己的训练记录：**
   - 第三颗配置的 `unitraj_root` 与前向所用副本路径相同。
   - 控制器经训练入口的 `check_route_sources`，按第三颗配置的 `bound_source_sha256` 核对 AutoBot 运行链文件（含 `autobot.py`）与旁路初始化文件。
   - 前向进程启动时，按第三颗配置的 `bound_source_sha256` 逐个核对 16 个源文件。
   - 载入模型时，`install_unitraj` 再按绑定表核对 `autobot.py`、`base_model.py`、`common_utils.py` 与两个 YAML，并要求 `autobot.py` 的绑定等于 cl131 工具内钉死的 `ab3e1f1e…`。
   - 全部通过。第三颗的 `bound_source_sha256` 与 `bound_import_sha256` 两组记录与前两颗完全相同。

**补充 03 第 8 条对第三颗的重述：** 共用评估配置的 `seed` 仍为 20261006。前向与输入构建路径的代码在 s3 中与 r3 相同（第 4 节），读取 `seed` 的位置与 r3 报告所列相同：只用于配置复制与记录，不进入输入张量或模型前向。前向命令行的种子只用于选 checkpoint 与命名输出。B1 重复前向 5,858/5,858 逐位一致。

## 10. 未来真值、评分与其他硬性规则

- 未来真值取用 0 次，评分 0 次。
- 本轮未启动原始场景输入进程，`INPUT_PROCESS_ACCESS.jsonl` 仍为 `598be7b7…`。
- 前向只读已清零未来段的输入缓存：`row_data` 断言 `future_zero` 且张量名不含 `future`/`gt`。
- 账本只含模型输出、Top-1 与动作身份。
- 旧停止标记 `STOP_phase_b` 仍为 `f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a`。
- 241 上只在新建的 `phase_b_s3/` 内写入。配置绑定读取训练目录内的配置与入口代码时，使用 `-B` 与 `PYTHONDONTWRITEBYTECODE=1`，不在训练目录生成字节码。
- 未动其他进程，未用 `sudo`，未删除任何文件。
- 控制器已正常退出，241 上不留本任务进程。
- 交付物只含计数、SHA、用时、磁盘数字与核对结果；逐窗、逐动作产物留在 241。

## 11. INDEX 与 `/mnt/evo`

| 产物 | SHA-256 |
|---|---|
| 20261008 INDEX | `377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616` |
| 20261008 HEADER | `f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c` |
| 20261008 ACTION_IDENTITIES | `018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5` |
| `phase_b_s3/ARTIFACT_INVENTORY.jsonl` | `c1b915e1e37f055578c98eb81892ff0bca03477951629fa7ccad88ea79dd44be`（11,735 个文件） |
| `phase_b_s3/VERIFICATION_PHASE_B_S3.json` | `d02b5c9117eedd83e8cc0e16fc849938f47050066768641ad19140c51c30a3a9` |
| `phase_b_s3/CONFIG_BIND_20261008.json` | `eef799d5981a25eb29e5d220bf7a53a7197872d0029331fb2102a93626744a99` |

`/mnt/evo` 剩余（字节）：

| 时刻 | 剩余 |
|---|---:|
| 开始（10:48:04） | 260,093,161,472 |
| 完成（11:27:09） | 131,437,232,128 |
| 回读后（11:28） | 130,549,915,648 |

本任务新增约 3.8 GB（账本 3.78 GB 加 B1 输出），其余约 125 GB 的下降来自他人写入。剩余始终高于 70 GB 停止线，前向每次写入前都核对过这条线。

## 12. 停在哪里

没有停下。`DONE_ledger_20261008`（11:27:09）与 `DONE_phase_b_s3` 已写入，控制器已退出，回读与 B3 已完成。按补充 04 到此结束：未启动 CL268、CL308 或任何后续步骤。CL268 第二阶段所等的标记已存在。

## 13. 241 上的调用（CL250 `phase_b/ssh_log.py`，本任务 #43–#115）

| 编号 | 用途 |
|---|---|
| #43 | 手动验证读数 |
| #44、#45、#47 | 等待第 1 版 |
| #46 | 绑定试跑（第一版 run_b） |
| #48 | 进程身份探测 |
| #49、#52 | 等待第 2 版的读数脚本验证 |
| #50 | 绑定试跑（第二版 run_b） |
| #51 | 显卡探测 |
| #53 | 完整预检（训练未结束） |
| #54–#110 | 等待第 2 版 |
| #111 | 预检 |
| #112 | 部署 |
| #113、#114 | 进度查看，相隔 20 分钟 |
| #115 | 回读与验证 |

除 #112 外均为只读。

## 14. 本机文件

脚本、日志与记录都在 `seed3\` 下：

- 等待与总控：`wait_training_end_s3.py` 及其副本 `s3_trainend_watch.py`、`night_driver_s3.py`、`observe_loop_s3.py`。
- 241 上运行的只读脚本：`ssh\p00`–`p06`，其生成脚本为 `make_p02.py`、`make_ops_scripts.py`。
- 测试：`harness\` 下三套测试。
- 日志与记录：`records\` 下的等待、总控、观察日志与各步原始输出，从输出中取出的验证结果为 `records\VERIFICATION_PHASE_B_S3_fetched.json`。

全部 SHA 见 `SHA256SUMS_CL250_SEED3.txt`。

## 附录 A：`forward_cl250_r3.py` → `forward_cl250_s3.py`
```diff
--- forward_cl250_r3.py	2026-11-18 10:25:27.969290400 +0800
+++ forward_cl250_s3.py	2026-11-20 01:23:56.444841700 +0800
@@ -11,7 +11,7 @@
 import numpy as np
 
 DATA = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
-ROOT = DATA/'phase_b_r3'
+ROOT = DATA/'phase_b_s3'
 TOOLS = '/home/thsxw/cl131/formal_s20261008/code'
 URI = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
 sys.path.insert(0, TOOLS)
@@ -19,7 +19,7 @@
 from cl131.common import AGENT_FIELDS, canonical_json, sha256_file, tools_sha256
 from cl131.model_adapter import load_checkpoint_model, top1
 
-SEEDS = (20261006, 20261007)
+SEEDS = (20261008,)
 BATCH = 128
 FLOOR = 70_000_000_000
 
@@ -193,8 +193,7 @@
 
     assert sum(r['actions'] for r in records) == load(DATA/'INPUT_SUMMARY.json')['actions_per_seed']
     contents = b''.join(identities)
-    if seed == SEEDS[1]:
-        assert hashlib.sha256(contents).hexdigest() == sha256_file(ROOT/f'ledger_{SEEDS[0]}/ACTION_IDENTITIES.jsonl')
+    assert hashlib.sha256(contents).hexdigest() == sha256_file(DATA/'phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl')
     commit(directory/'ACTION_IDENTITIES.jsonl', contents)
     save_json(directory/'INDEX.json', records)
     save_json(ROOT/f'DONE_ledger_{seed}', dict(seed=seed, gpu=identity['gpu'], store=store, windows=len(rows),
@@ -217,7 +216,7 @@
     assert len(rows) == load(DATA/'INPUT_SUMMARY.json')['windows_after']
     identity = load(ROOT/'B0_READY.json')
     checkpoint = identity['checkpoints'][str(args.seed)]
-    cfg = load(DATA/'CONFIG_DIFF_CL250.json')['binds'][str(args.seed)]
+    cfg = load(ROOT/'CONFIG_BIND_20261008.json')['binds'][str(args.seed)]
     assert sha256_file(Path(cfg['path'])) == cfg['sha256']
     for relative, digest in cfg['bound_source_sha256'].items():
         assert sha256_file(Path(URI)/relative) == digest, 'training UniTraj source SHA mismatch'
```

## 附录 B：`run_b_cl250_r3.py` → `run_b_cl250_s3.py`
```diff
--- run_b_cl250_r3.py	2026-11-18 10:25:27.969290400 +0800
+++ run_b_cl250_s3.py	2026-11-20 01:23:56.446852300 +0800
@@ -11,15 +11,23 @@
 from pathlib import Path
 
 DATA = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
-ROOT = DATA/'phase_b_r3'
+ROOT = DATA/'phase_b_s3'
 TRAIN = Path('/home/thsxw/womd_training/cl213/restart_v2')
 NATIVE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
 YAML_SHA = {
     'unitraj/configs/config.yaml': 'd26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b',
     'unitraj/configs/method/autobot.yaml': 'df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82',
 }
-SEEDS = (20261006, 20261007)
+SEEDS = (20261008,)
 FLOOR = 70_000_000_000
+ENTRY_PID = 588710
+PROC = Path('/proc')
+CONFIG_SHA = '2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61'
+UNITRAJ = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
+INPUT_KEYS = {'max_num_agents': 15, 'past_len': 21, 'future_len': 60, 'remove_outliers': False}
+CROSS_SEED_KEYS = {'seed', 'exp_name', 'devices', 'train_data_path', 'max_data_num', 'starting_frame', 'cache_path'}
+TRAIN_TO_EVAL_KEYS = {'seed', 'exp_name', 'devices', 'train_data_path', 'max_data_num', 'val_data_path',
+                      'starting_frame', 'only_train_on_ego', 'cache_path'}
 
 
 def time_text():
@@ -98,6 +106,76 @@
                 checkpoint_complete=len(events), epoch=events[-1]['epoch'], lineage_sha256=sha(lineage))
 
 
+def entry_running():
+    # PID 588710 counts as alive only while it is still this run's train_entry.py (241 reuses PIDs quickly)
+    try:
+        args = (PROC/str(ENTRY_PID)/'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
+    except (PermissionError, FileNotFoundError, ProcessLookupError):
+        return False
+    return 'train_entry.py' in args and 'womd-s20261008-v2' in args
+
+
+def differences(left, right):
+    return {k: dict(training=left.get(k), evaluation=right.get(k))
+            for k in sorted(left.keys() | right.keys()) if left.get(k) != right.get(k)}
+
+
+def plain(item):
+    return json.loads(json.dumps(item, sort_keys=True))
+
+
+def bind_config():
+    """User ruling 2026-11-20: bind 20261008 from its own training config, with stage A's checks (prepare_inputs_cl250.py)."""
+    from types import SimpleNamespace
+    from omegaconf import OmegaConf
+    stage_a = json.loads((DATA/'CONFIG_DIFF_CL250.json').read_text(encoding='utf-8'))
+    eval_cfg = json.loads((DATA/'eval_config.json').read_text(encoding='utf-8'))
+    pinned = {int(seed): bind['sha256'] for seed, bind in stage_a['binds'].items()}
+    assert sorted(pinned) == [20261006, 20261007]
+    pinned[SEEDS[0]] = CONFIG_SHA
+    documents, resolved = {}, {}
+    for seed in sorted(pinned):
+        run = f'womd-s{seed}-v2'
+        path = TRAIN/run/'configs'/(run+'.json')
+        assert sha(path) == pinned[seed], f'actual training config SHA mismatch {seed}'
+        fields = {k: field['value'] for k, field in json.loads(path.read_text(encoding='utf-8'))['fields'].items()}
+        assert Path(fields['unitraj_root']) == UNITRAJ, f'unitraj_root differs {seed}'
+        for name, digest in fields['entry_code_sha256'].items():
+            assert sha(TRAIN/'code'/name) == digest, f'training entry SHA mismatch {name}'
+        if str(TRAIN/'code') not in sys.path:
+            sys.path.insert(0, str(TRAIN/'code'))
+        from train_entry import check_route_sources, resolve_model_config
+        check_route_sources(fields)
+        cfg = OmegaConf.to_container(resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf), fields), resolve=True)
+        assert all(cfg[k] == v for k, v in INPUT_KEYS.items()), f'CL197 preprocessing mismatch {seed}'
+        documents[seed] = dict(path=str(path), sha256=pinned[seed],
+                               bound_source_sha256=fields['bound_source_sha256'],
+                               bound_import_sha256=fields['bound_import_sha256'])
+        resolved[seed] = plain(cfg)
+    first, second, third = sorted(pinned)
+    for seed in (first, second):
+        assert plain(documents[seed]) == plain(stage_a['binds'][str(seed)]), f'stage A bind replay differs {seed}'
+        assert plain(differences(resolved[seed], eval_cfg)) == plain(stage_a['train_to_eval'][str(seed)]), \
+            f'stage A train_to_eval replay differs {seed}'
+    assert plain(differences(resolved[first], resolved[second])) == plain(stage_a['training_cross_seed']), \
+        'stage A cross-seed replay differs'
+    keys = {k: dict(evaluation=eval_cfg.get(k), **{str(s): resolved[s].get(k) for s in sorted(resolved)}) for k in INPUT_KEYS}
+    for k, row in keys.items():
+        assert all(value == INPUT_KEYS[k] for value in row.values()), f'preprocessing key {k} differs: {row}'
+    cross = {str(s): {k: {str(s): v['training'], str(third): v['evaluation']}
+                      for k, v in differences(resolved[s], resolved[third]).items()} for s in (first, second)}
+    for s, delta in cross.items():
+        assert set(delta) <= CROSS_SEED_KEYS, f'cross-seed difference {s} vs {third}: {sorted(delta)}'
+    to_eval = differences(resolved[third], eval_cfg)
+    assert set(to_eval) <= TRAIN_TO_EVAL_KEYS, f'train to eval difference {third}: {sorted(to_eval)}'
+    same = {str(s): {kind: documents[s][kind] == documents[third][kind]
+                     for kind in ('bound_source_sha256', 'bound_import_sha256')} for s in (first, second)}
+    return dict(binds={str(third): documents[third]}, train_to_eval={str(third): to_eval},
+                training_cross_seed=cross, preprocessing_keys=keys, bound_equal_to_seed=same,
+                stage_a_replay=dict(binds=True, train_to_eval=True, training_cross_seed=True),
+                config_diff_sha256=sha(DATA/'CONFIG_DIFF_CL250.json'), eval_config_sha256=sha(DATA/'eval_config.json'))
+
+
 def gpu_selection():
     snapshot = subprocess.check_output(['nvidia-smi'], text=True)
     query = subprocess.check_output(['nvidia-smi', '--query-gpu=index,uuid,memory.free',
@@ -140,16 +218,15 @@
                 ready = completed(seed)
                 if ready is not None:
                     proofs[seed] = ready
-        third, _ = dirs(20261008)
-        third_pid = active_entry(third)
-        assert not (third/'job/terminal.json').exists(), 'third seed is no longer training'
-        if len(proofs) == 2 and third_pid is not None and gpu is not None:
-            return dict(gpu, checkpoints=proofs, third_seed_entry_pid=third_pid,
-                        third_seed_launch_path=str(third/'launch.json'), yaml_shas=YAML_SHA,
+        entry_alive = entry_running()
+        if len(proofs) == 1 and not entry_alive and gpu is not None:
+            return dict(gpu, checkpoints=proofs, entry_pid=ENTRY_PID, entry_pid_alive=entry_alive,
+                        pid_588710_exists=(PROC/str(ENTRY_PID)).exists(), yaml_shas=YAML_SHA,
+                        config_bind_sha256=sha(ROOT/'CONFIG_BIND_20261008.json'),
                         waiting_seconds=time.monotonic()-started)
         waited = time.monotonic()-started
         append_state(f'B0 waiting; terminal and checkpoint checks complete for {sorted(proofs)}; '
-                     f'third entry active={third_pid is not None}; GPU threshold met={gpu is not None}; '
+                     f'entry PID {ENTRY_PID} alive={entry_alive}; GPU threshold met={gpu is not None}; '
                      f'projected remaining={projected} B')
         if waited >= 6*3600:
             raise TimeoutError('B0 wait exceeded six hours')
@@ -167,6 +244,8 @@
     policy = load(DATA/'STORAGE_POLICY.json')
     assert data['store'] == policy['store'] == 'xy30'
     reserved = policy['reserved_seeds']*policy['ledger_bytes_per_seed'][policy['store']]+policy['margin_bytes']
+    save('CONFIG_BIND_20261008.json', bind_config())
+    append_state('CONFIG_BIND_20261008 written')
     ready = wait_for_training(reserved)
     save('B0_READY.json', ready)
     append_state(f'B0 ready on GPU {ready["gpu"]}')
@@ -186,18 +265,18 @@
             assert free-pending_bytes >= FLOOR
             out = ROOT/f'{stage}_{seed}_console.log'
             with out.open('x') as f:
-                result = subprocess.run([NATIVE, '-B', str(ROOT/'forward_cl250_r3.py'), stage, str(seed)],
+                result = subprocess.run([NATIVE, '-B', str(ROOT/'forward_cl250_s3.py'), stage, str(seed)],
                                         stdout=f, stderr=subprocess.STDOUT, env=env, check=False)
             assert result.returncode == 0, f'{stage} {seed} returned {result.returncode}'
             assert (ROOT/f'DONE_{stage}_{seed}').is_file()
             append_state(f'DONE {stage} {seed}')
-    save('DONE_phase_b_r3', dict(time=time_text(), available_bytes=shutil.disk_usage('/mnt/evo').free))
+    save('DONE_phase_b_s3', dict(time=time_text(), available_bytes=shutil.disk_usage('/mnt/evo').free))
 
 
 if __name__ == '__main__':
     try:
         main()
     except BaseException as exc:
-        save('STOP_phase_b_r3', dict(reason=str(exc), type=type(exc).__name__, time=time_text()))
+        save('STOP_phase_b_s3', dict(reason=str(exc), type=type(exc).__name__, time=time_text()))
         append_state(f'STOP B {type(exc).__name__}')
         sys.exit(1)
```

## 附录 C：`deploy_phase_b_r3_241.sh` → `deploy_phase_b_s3_241.sh`（两行 base64 以文件名与 SHA 代替）
```diff
--- deploy_phase_b_r3_241.sh
+++ deploy_phase_b_s3_241.sh
@@ -10,7 +10,7 @@
 import ast, json, shutil
 
 base=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
-root=base/'phase_b_r3'
+root=base/'phase_b_s3'
 expected={'INPUT_SUMMARY.json': 'd8d296a4f9be277f2e770b1f6d69db1a2cf19258087444eb2a5cb78c9fc43471', 'STORAGE_POLICY.json': '54ff7fc1bb237aba0fefdcc0e4eee415b8b116a83c7323831c4dfb75739be4c3', 'CONFIG_DIFF_CL250.json': '65884be38ac87af1aeb0666e8cb00b1fe4e6380deadd918fba6f5babeca4746e', 'cache/WINDOWS.jsonl': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 'DONE_windows': 'cb0f3fdda9748fe544624e43f13aa6de7a3388118f62008592b02ffe5ff04a83', 'STOP_phase_b': 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a'}
 for name,want in expected.items():
     assert sha256((base/name).read_bytes()).hexdigest()==want, 'stage A binding differs '+name
@@ -18,8 +18,8 @@
 assert json.loads((base/'STORAGE_POLICY.json').read_text())['store']=='xy30'
 assert shutil.disk_usage('/mnt/evo').free-3*4154494014-10_000_000_000>=70_000_000_000
 entries=(
-    ('forward_cl250_r3.py','c293f2506615cf7721044a24b84f4712...[15034 chars; base64 of forward_cl250_r3.py, sha256 c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21]
-    ('run_b_cl250_r3.py','c7fc06d84df95f54f41a1e421b42f17221...[12768 chars; base64 of run_b_cl250_r3.py, sha256 c7fc06d84df95f54f41a1e421b42f17221a2373da39f04d5ff74ba108ed410c9]
+    ('forward_cl250_s3.py','1ba435b13441ab0a93792f1731942d68...[14998 chars; base64 of forward_cl250_s3.py, sha256 1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07]
+    ('run_b_cl250_s3.py','5832d0ae7090b09d82c0439899066b6e3f...[19500 chars; base64 of run_b_cl250_s3.py, sha256 5832d0ae7090b09d82c0439899066b6e3f00ce8077592edaea199ab3e9ad3053]
  )
 root.mkdir(mode=0o700)
 for name,want,encoded in entries:
@@ -32,16 +32,16 @@
 with (root/'SCRIPTS.sha256').open('x') as stream:
     stream.writelines(f'{want}  {name}\n' for name,want,_ in entries)
 with (root/'RUN_STATE.md').open('x') as stream:
-    stream.write('# CL250 phase_b_r3\n')
+    stream.write('# CL250 phase_b_s3\n')
 PY
-cd /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
+cd /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
 sha256sum --check --strict SCRIPTS.sha256
 export CUDA_VISIBLE_DEVICES='' PYTHONHASHSEED=0
 export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
 export MPLCONFIGDIR="$PWD/mplconfig" XDG_CACHE_HOME="$PWD/xdg_cache" TMPDIR="$PWD/tmp" TORCH_HOME="$PWD/torch_cache"
 set -o noclobber
-setsid nohup /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B run_b_cl250_r3.py > controller_console.log 2>&1 < /dev/null &
+setsid nohup /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B run_b_cl250_s3.py > controller_console.log 2>&1 < /dev/null &
 pid=$!
 printf '%s\n' "$pid" > controller_pid.txt
-printf 'CL250 phase_b_r3 pid=%s time=%s\n' "$pid" "$(date -Is)"
+printf 'CL250 phase_b_s3 pid=%s time=%s\n' "$pid" "$(date -Is)"
 
```

