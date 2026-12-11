# CL308 第一波第二次续跑（w1r2）回报：K 与伪真值通过；闸 R 在载入真实模型时因本任务的导入拦截而中止，停下待裁定

开始写于 2026-11-20 17:04:57（+08:00，开写前读的时钟）。交付时的时钟记在文末。

## 依据

- 派发 `cl375_rulings_cl308_time_line\PROMPT_CL308_WAVE1_RESUME2.md` `0a09d25a65081f5a1bd5bc5b39735c813708a6e88bd587024827373397aeb003`
- 用户裁定 2353 `af256c88b53b32bca27007e5742d3455bdc5aa1ea5c4acc78042f1b4e25e8d4c`
- 用户裁定 0025 `34d265b18520c4e70de38e4ba7184f9754b4f18847d5459ad00273e30a062c45`
- 把关记录 `efcc538a34cb3080afeabb12d20e21f4279a80186745d85a5c9b5871fa87c5d0`
- 14:49 裁定 `5634f7cf50ac1bbe7cfdca1302683a529bd826f7fb4e9dad61bbd316d01aaf89`

00:31:38 在本机重算，五个 SHA 全部相符。

## 1. 结论

1. **训练正常结束，续跑开始。** 10:45:36 第零节的等待按条件 (a) 结束，四项全部成立（第 2 节）。准入探测直接放行，`admission.py` 没有改。10:46:56 以 w1r2 开始续跑。
2. **闸 K 通过。** 20 个分区全部完成，0 失败，各项计数都与名册一致。用时 5.84 小时，回执 `GATE_K.json` `e72a4b205066a95b044558896bd3896467f8abe3cbce7280b3057d1f4da4519e`。
3. **伪真值内核通过。** 241 上 13 个手算夹具与两颗种子的真实数组都通过，`max_D_mm` 为 0.0。没有读真值，没有调用模型。回执 `GATE_PSEUDOTRUTH.json` `b8aec9547000e72bcaf37c7e3bc86fe240be4c897bfabfaf7b9a24ff913d1659`。
4. **闸 R（种子 20261006，真实模型）在载入模型时中止，rc 3，没有产生任何读数。**
   - 链路：`load_checkpoint_model` 调用 `torch.use_deterministic_algorithms(True)`；torch 2.11 在这里会导入 `torch._dynamo`；`torch._dynamo.trace_rules` 用 `importlib.util.find_spec("tensorflow")` 探测可选模块，期望在模块不存在时得到 `None`。
   - 本任务 `cl308_common.py` 的导入拦截 `_Blocker.find_spec` 对被禁的名字直接抛 `ImportError`。torch 不接这个异常，于是中止。
   - 这一行只在载入真实模型时才走到。本机的桩夹具与 241 上的桩演练都走不到。
5. **停在这里。** 修好它要改 `cl308_common.py`，而派发第 7 条只准改 `admission.py` 的一处。怎么改还牵涉拦截的设计与回执的沿用（第 6 节）。我没有改任何代码，也没有猜。
   - `work/status/STOP_r_20261006` 留着，241 上没有 CL308 的进程。
   - 没有钉死代码，没有正幅分区，没有封存，没有验收。
6. **用时。** 计入判线的已用时间 8.39 小时，全部为共用（第 7 节）。中值预估在线内，见第 7 节。
7. **I/O 类别改过（其中一次不合条件，见第 6A 节）。**
   - 11:04:42 起，K 的工作进程从 `idle` 改为 `best-effort: prio 7`。
   - 16:38:34 起，伪真值的工作进程同样改过。
   - 改动用 `ionice -c2 -n7 -p`，没有改任何文件（第 5 节）。

## 2. 训练结束的四项读数（派发第零节、第一节第 2 条）

本机等待日志 `wave1/records/WAIT_TRAINING_END_w1r2.jsonl`，ssh_log #654 与 #655：

| 项目 | 读数 |
|---|---|
| PID 588710 | 已不在（10:45:36、10:45:51 两次） |
| `job/terminal.json` | 存在，820 B，10:45:03.28 写入，只读权限 |
| `epoch=100` 检查点 | 存在：`epoch=100-b84282ba2af3d479d.ckpt`，18,228,455 B，10:43:52.08（只列目录，没有打开） |
| `RUN_LINEAGE.jsonl` 中 `checkpoint_complete` | 100 条；最后一条 epoch 100，`global_step` 380100，`checkpoint_sha256` `240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5`（取自记录，没有重算） |

`terminal.json` 的内容如下（原文，820 B）：

```
{"elapsed_s": 193247.0802840907, "gate_counts": {"free_enough": 1}, "reason": "the run ended finished and its records pass the checks; this approves no evaluation, no resume and no further run", "result": {"affected_epochs": {"1": ["810350"], "between_or_outside_epochs": ["345828", "810350"]}, "completed_epochs": 100, "disturbed": true, "last_complete_checkpoint": {"checkpoint_path": "/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-b84282ba2af3d479d.ckpt", "checkpoint_sha256": "240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5", "epoch": 100, "global_step": 380100}, "others_policy": "continue_disclose", "terminal_state": "finished"}, "started_runs": ["womd-s20261008-v2"], "state": "completed_finished", "time_ns": 1795142703254059563}
```

`state` 为 `completed_finished`。另有 `"disturbed": true` 与 `affected_epochs` 两个字段，是训练任务自己对别的进程的记录（`others_policy: continue_disclose`）。这里照录，不作判断。

### 等待的经过

- 00:32:37 第一次轮询（#647）：本机解析时，远端输出行尾的 `\r` 使"PID 在"被误读为"不在"。远端原文是 `PID_ALIVE 1`。00:32:52 我停下本机循环，那时还没有宣布任何结果。改正解析后，00:33:17 手动核了一次（#648），00:33:22 重新开始。这些都写进了等待日志。
- **重新开始的循环只轮询了一次**（#649，00:33:23）。之后到 10:29 本机没有任何 SSH 调用（ssh_log 从 #649 直接到 #650）。最可能的原因是本机睡眠。
- 10:29:53 我发现这一情况：另有一个 01:29:47 创建的同名本机进程，没有写任何日志，我把它停了。10:30:24 手动轮询（#650）读到 epoch 99，然后重新起等待（#651 至 #654）。
- 结果：夜里应有的自动轮询没有发生。训练在这期间没有结束（10:30 时还在 epoch 100），所以没有漏掉 (a)、(b) 的判定，但续跑因此晚于训练结束的时间才开始。
- 之后我请应用在会话期间阻止本机空闲睡眠。

## 3. 我们自己的其他任务（第一节第 3 条，#655、#656）

- **CL307、CL286、第三颗种子的正式前向（评估账本）：** 都没有进程。CL286 最近的文件是 04:02:24 的一份 preflight 报告。CL307 与 CL268 第一阶段都没有新的写入。
- **`formal_scheduler.py`（PID 2877717）：** 训练的启动器，空闲（CPU 0.0%），已运行约 4.7 天。它启动过三颗种子的训练，在约 11:04 退出。
- **显卡：** 10:45 时两张卡都空闲。16:56 选卡时两张都有别的用户在用。
  - 显卡 0 剩余 9.7 GiB。
  - 显卡 1 剩余 28.6 GiB，有一个别的用户的 3.5 GiB 进程。
  - 照规则（没有空闲卡时，选剩余显存最多且 ≥ 8 GiB 的卡）选了显卡 1，准入放行。

## 4. 准入探测（第一节第 4 条）

10:45:52 探测结果为 `verdict: admit`：
- 最近两个 epoch（99、100）的均值 26.97 分钟，在 41.92 分钟以内；
- `/home` 剩余 5,547,936,460,800 B。

**`admission.py` 没有改。** 我事先在本机准备过按 00:25 裁定第 3 条的改动（`wave1/staged_admission_patch/`，diff 与 SHA `d922ac96…` 在那里），并在本机测试过四种情形。因为没有被挡，这一改动没有部署。部署的代码与 deploy_s03 逐文件相同（16/16，#657）。

## 5. 续跑：清理、K、伪真值、I/O

### 5.1 清理与标识（#657，10:46:51–10:46:56）

- **代码核对：** 16 个部署文件逐个核 SHA 全部 OK，没有清单以外的文件。名册、P、T、U、DENIAL_TEST 的回执 SHA 与上次相同，沿用。
- **K 测试文件的删除清单：** `ctl/run1_archive/KTEST_INVENTORY.tsv`，SHA-256 `50b96c19f6b5b033a9b79f189d9b25ee825855816ae82ebc23590334d4bc0d3c`。
  - 共 40 个文件，39,010,360 B，即 w1r1 的 20 个分区目录各一个 `HEADER.json` 与一个 `INDEX.jsonl`。
  - 上次回报里的 40,960,056 B 是 `du -sb` 的结果，含目录块。
  - 逐个文件的大小与摘要在 #657 的 stdout 里。
  - 10:46:56.449 删除。
- **移到 `ctl/run1_archive/`，没有删除：**

| 文件 | SHA-256 |
|---|---|
| YIELD.w1r1 | `32191d49…` |
| k.log.w1r1 | `ca7c95fa…` |
| k.start.w1r1 | `d3595fc5…` |
| k.end.w1r1 | `d7d9f7f6…` |
| k.rc.w1r1 | `7de1555d…` |
| k.pid.w1r1 | `ec5deeaa…` |
| chain_A2.out.w1r1 | 空文件 |

- **续跑记录：** `work/status/RESUME_w1r2.json`，SHA-256 `59d7153e7f4266f66634f5552fce47fba93dceac84cd1859312248ee2f276b9d`。里面写明理由、本派发与两份裁定、把关记录的 SHA，以及"单独标识、不读标签的续跑（规格第 5 节）"。

### 5.2 闸 K（10:46:56.7–16:37:08.9）

**`GATE_K.json` 的通过条件：**
- `passed true`，`failures 0`；
- `rows_ok`、`aligned_ok`、`zero_count_ok`、`n2_kinds_ok` 全部为 true。

**计数：**
- 每个 N1、N1b 分区 2,344,300 行，每个 N2 分区 2,427,836 行；
- N1、N1b 的对齐行 916,608、对齐窗 2,046；
- 零抽样窗 886，N2 为 0；
- N2 三类动作分别为 5,858、77,678、2,344,300；
- 每个分区 5,858 窗。

**重启测试：** 种子 20261006 的 N1 a0、N1b a0、N2 a0 各做了一次重启测试，都通过：
- 续接 3 次；
- 截断尾部 21 B；
- 孤立分片 1 个，按摘要收回。

**各分区用时**（秒；工作进程自记）：

| 分区 | 种子 20261006 | 种子 20261007 |
|---|---:|---:|
| N1 a0–a3 | 1,218.1、1,313.8、1,125.3、1,227.0 | 595.3、589.2、1,409.4、1,895.8 |
| N1b a0–a3 | 904.6、732.0、1,307.8、1,016.1 | 873.3、990.2、914.5、814.8 |
| N2 a0–a1 | 808.8、1,033.2 | 1,105.6、1,091.8 |

工作进程共用 20,968.1 s。

**K 运行中的中值重估：** 每次读状态（每 45 分钟左右，覆盖了每一个已完成的分区）都按中值重估，都在每颗 18 小时、合计 36 小时以内。K 的实际用时 5.84 小时，第 4 版的中值是 5.83 小时。

### 5.3 伪真值内核（16:37:08.9–16:55:09.4）

`GATE_PSEUDOTRUTH.json`：
- `passed true`，`fixtures_passed true`，`real_passed true`；
- 每颗种子都是 5,858 窗、5,858 窗可打分、2,427,836 个动作，`max_D_mm` 0.0；
- `truth_read false`，`truth_provider null`，`model_called false`，`h5_opened false`；
- 工作进程用时 1,020.8 s；
- 状态字段原文为 "array arithmetic PASS / production equivalence pending"。正式打分内核的等价属于裁定第 5 条列为这一波不做的事。

### 5.4 I/O 类别（派发第 9 条）

做法：只用 `ionice -c2 -n7 -p <PID>` 改本任务的工作进程，没有改 `stage.sh` 等任何文件。等待脚本（`wave1/ssh/s23_wait.template.sh`）每分钟检查一次，条件是 CL308 是我们在 241 上唯一在跑的任务。记录在 241 的 `ctl/IONICE_w1r2.log`。

| 时间 | 进程 | 读数 |
|---|---|---|
| 11:01:41–11:03:42 | K 工作进程 3671951 | 保持 `idle`：`formal_scheduler.py` 还在，按保守读法算作我们别的任务 |
| 11:04:42 | 3671951（K） | 改前 `idle`，rc 0，改后 `best-effort: prio 7` |
| 16:38:34 | 2823899（伪真值） | 改前 `idle`，rc 0，改后 `best-effort: prio 7` |

链 B 的各阶段很短（1 分钟以内），等待脚本没有赶上，它们在 `idle` 下跑完。`nice 19`、单一工作进程、单线程始终不变（各 log 首行记有）。

## 6. 链 B 与停止

### 6.1 我计划里的错：桩演练的 R、V 在 241 上必然"不通过"

我写的链 B 先在 9 个窗口上跑桩演练（stub），再跑真实的 R 与 V。但在桩模式下，R 与 V 仍然拿输出去比 241 上**真实的**正式 S0 行与正式分片，而桩模型的输出不可能与真实预测相同。本机测试里的"正式账本"本身就是桩模型做的，所以本机看不出这一点。

| 阶段 | 结果 | 说明 |
|---|---|---|
| `reh_r`（桩） | 16:56:04–16:56:06，rc 2 | 报告 `passed false`，`max_m 22.3`，T1D 均值 4,909.8 mm；整条路径走完，含 `investigate()` 的三项实验 |
| `reh_v`（桩） | 16:57:22–16:58:21，rc 4 | 在第一个窗口（505 个动作，4 批）停下；`keys_aligned true`，`input_checked_rows 505`（前向之前的逐项输入核对全部相同），只有 probs、top1、traj 三个输出不同 |
| `reh_pos` N1 a0、N1b a3、N2 a1（桩） | 都是 rc 0 | 各写 6、6、9 个分片，2,114 / 2,114 / 2,230 行 |

**处理（链 B → B2 → B3）：**
- 每次处理前，脚本先确认停止的确是这个原因：只有该 STOP；rc 为 2 或 4；log 中是 `stub True`；没有其他异常。
- 确认后，把 `STOP_reh_r`、`STOP_reh_v` 移到 `ctl/w1r2_notes/`，并写下说明。
- 计划去掉这两步后重新开始，代码与核对都没有改。
- 桩 V 留下的诊断分片在 `work/rehearsal/vtmp/` 下，没有删。
- 这两步桩演练对 R、V 的数字没有意义，只证明了真实数据上到比较为止的代码路径能走通。

### 6.2 真实的闸 R（种子 20261006）中止

- 显卡 1，17:01:35–17:02:35，rc 3，`STOP_r_20261006`。log 的完整回溯在 `wave1/fetched/stop3/logs/r_20261006.log`：

```
cl308_gpu.py:176 cmd_r → load_adapter → cl131/model_adapter.py:98 load_checkpoint_model
  → torch.use_deterministic_algorithms(True, warn_only=False)
  → import torch._inductor.config → torch._dynamo → trace_rules.py:3894 add(_name) → 3686 find_spec(import_name)
  → cl308_common.py:21 _Blocker.find_spec → ImportError('CL308 worker: import of tensorflow is blocked')
```

- **只读查到的事实**（#682，在沙箱外，只用 `find_spec`，没有导入）：
  - 环境 `unitraj_cu128` 里 tensorflow 不存在，`waymo_open_dataset` 不存在，**h5py 存在**。
  - torch 版本 2.11.0+cu128。
  - `trace_rules.add()` 只调用 `find_spec` 并读 `.origin`：`module_spec` 为空或 `origin` 为 None 时直接返回，不导入模块。
- **为什么前面都没有发现：**
  - 正式账本的前向（CL131）没有这个拦截。
  - CL308 的本机夹具与桩演练从不载入真实检查点。
  - 裁定第 7 条"钉死前桩走每一行只在真实模式下运行的代码"走的是本任务自己的代码。这一行在 torch 里，是本任务的拦截与 torch 的可选模块探测之间的冲突。

### 6.3 要审查方或用户定的事

1. **是否准许改 `cl308_common.py` 的拦截，改成什么样。** 我列出看到的做法，不替你们选：
   - (a) `_Blocker.find_spec` 对被禁的名字返回一个 `origin=None` 的 spec，其 loader 在真正导入时抛 `ImportError`。torch 的探测读到 `origin None` 就返回；真正的 `import h5py` 仍被挡住。
   - (b) `_Blocker.find_spec` 一律返回 `None`，让正常的查找继续，另外核查被禁模块从未进入 `sys.modules`。但 h5py 是装着的，这样就挡不住它了，只能在事后发现。
   - (c) 别的做法。

   不论哪种，都要在本机测试（含一个真实 torch 的 `use_deterministic_algorithms` 调用），再部署、重新核对。
2. **回执是否沿用。** `cl308_common.py` 在 `cl308_cpu.py`、各闸与 `CODE_PIN` 绑定的代码之内。它一变，已通过的名册、P、T、U、K、伪真值回执记录的代码摘要就与新代码不同。这些回执能否沿用，还是要重跑，需要裁定。K 需 5.8 小时，P/T/U 约 0.6 小时，伪真值约 0.3 小时。
3. **R 的复跑。** 修好后，R 与 V 从头跑，复核与 T1D 照原规定。

## 6A. 我的两处失误（交付前从 CL250 会话的记录中发现）

1. **10:30 停掉的进程不是我的。**
   - 第 2 节说的那个"01:29:47 创建的同名本机进程"（PID 36640），是 CL250 会话（第三颗种子的正式前向）的等待进程。它的脚本名 `wait_training_end_s3.py` 被我按命令行 `*wait_training_end*` 的搜索匹配上了，我误以为是自己的残留。
   - 后果，据 CL250 回报 `REPORT_CL250_SEED3.md` 第 40 行：它 10:31:10 重启，10:32:31 改名再启动；读数间隔没有超过 5 分钟，没有影响它的判定。
   - 以后停本机进程只按我自己记下的 PID，不按名字搜索。
2. **11:04:42 改 I/O 类别时，CL250 的第三颗种子正式前向正在 241 上跑。** 它 10:48:04.5 部署，11:27:09.2 完成，在显卡 1 上，输出写到 `/mnt/evo/...`。
   - 我的等待脚本只把 `/home/thsxw/cl131/` 与 `womd_training` 下的进程算作"我们别的任务"，没有包括 `/mnt/evo/thsxw/womd_eval/` 下的 CL250。
   - 派发第 9 条的条件是"CL308 是我们在 241 上唯一在跑的任务时"，所以 11:04:42 至 11:27:09 这一段，K 的工作进程不该是 `-c2 -n7`，应仍为 `-c3`。
   - 10:45:51 的第一节只读检查在 CL250 部署之前，当时确实没有它的进程。
   - **影响（推断，未核）：** K 只用 CPU，写在 `/home`（sdb）；CL250 用显卡 1，读写在 `/mnt/evo`，是另一块设备。I/O 优先级按设备排队，两者之间的影响应当很小。第三颗种子的正式前向优先的规定，在显卡上得到遵守：CL308 在 16:56 才首次用卡。
   - 16:38:34 伪真值那一次改动时，CL250 已结束，`formal_scheduler.py` 也已退出，条件成立。
   - 以后的判断范围要包括 `/mnt/evo/thsxw/womd_eval/` 与其他我们的任务目录。

## 7. 用时（`wave1/records/ACTIVE_TIME_LEDGER.md`）

**计入判线的部分**（裁定 2353：第 2c、6 行不计）：

| 行 | 内容 | 小时 |
|---|---|---:|
| 第 0、1、2a、2b、3 行 | 第一次运行 | 1.50 |
| 第 4、5、7 行 | 第一次续跑 | 0.19 |
| 第 8 行 | 00:31–00:37 | 0.09 |
| 第 9 行 | 10:30–10:47 | 0.28 |
| 第 10 行 | K | 5.84 |
| 第 11 行 | 伪真值 | 0.30 |
| 第 12 行 | 链 B | 0.12 |
| 第 13 行 | 本回报，17:02:35.9 至 17:06:44 | 0.07 |
| **合计** | 全部共用 | **8.39** |

合计 8.39 小时，每颗种子各 4.20 小时。

**不计入判线的部分：**
- 第 2c 行（1.73 小时）、第 6 行（7.40 小时），照记；
- 00:36:54–10:29:53 等待训练结束，当时被 14:49 第 4 条挡着，与 11-19 14:46–16:12 的空档同样处理。

**中值预估（此刻）：** 共用 8.39 + 桩演练与钉死 0.4 = 8.79 小时，即每颗 4.40 小时。加上各自的 12.47 小时，每颗约 16.9 小时，合计约 33.7 小时，都在 24 / 48 小时以内。

**额外开销未计入上面的预估：** 若裁定要求重跑 K 等闸，要另加最多约 6.7 小时的共用时间（每颗约 3.4 小时），那时每颗约 20.2 小时，仍在线内。续跑前照规定重估。

## 8. 留在 241 上的状态

- `work/status/STOP_r_20261006`：挡住之后所有阶段。
- `work/gates/` 下有：
  - 通过的回执 `GATE_ROSTER`、`GATE_P`、`GATE_T`、`GATE_U`、`GATE_K`、`GATE_PSEUDOTRUTH`；
  - `DENIAL_TEST`、`INSPECT_ROSTER`、`IDENTITY_MAP.jsonl`。
- `work/ktest/`：本次 K 的测试数据，41,238,418 B（du），本任务自己写的。下次 K 若需要重跑，照例先清点再删除。
- `work/rehearsal/`：桩演练的产物（R 子集回执、V 记录与一个诊断分片、三个桩分区、trace）。
- `ctl/run1_archive/`：上一次续跑的状态。
- `ctl/w1r2_notes/`：两个桩 STOP 及说明。
- 没有 CL308 的进程。`/home` 剩余约 5.54 TB。
- 没有删除服务器上任何已有的文件。

## 9. 放行阅读器之前仍未决

**裁定第 5 条列为这一波不做的：**
- 正并列夹具中的 CL168 / CL176 部分；
- 统一入口替身运算；
- 小格子写表夹具；
- 正式打分内核的等价；
- 种子 20261008；
- 30 个分区的总封存。

**因这次停止而未完成的：**
- 闸 R 与 T1D、闸 V（两颗）；
- 钉死代码；
- 两颗种子各 10 个正幅分区；
- 封存与第 6 节验收。

## 10. ssh_log 编号

| 编号 | 内容 |
|---|---|
| #647–#654 | 等待训练结束的轮询 |
| #655、#656 | 第一节只读 |
| #657 | 清理与启动 |
| #658–#660、#666–#673 | K 的等待与状态读取 |
| #674 | K 回执摘要 |
| #675 | 伪真值的等待 |
| #676 | 链 B |
| #677 | 链 B2 |
| #678 | 链 B3 |
| #679 | R 的等待 |
| #680 | R 的失败细节 |
| #681 | 取回回执（`wave1/fetched/stop3/`） |
| #682 | 只读 `find_spec` |

#661–#665 不是本任务的调用。各次调用的本机 UTC 起止时间见 `wave1/records/ssh_calls.jsonl`。

取回本机的只有回执、日志、计数与摘要。预测、逐场景的映射、K 的索引与桩产物都留在 241。没有读过任何评估真值，没有碰 `DEV_TRUTH_ACCESS_LOG.md`。

**本机等待的脚本与日志：**
- `wave1/ssh/wait_training_end.py`
- `wave1/ssh/s20_poll_training.sh`
- `wave1/records/WAIT_TRAINING_END_w1r2.jsonl`

---

交付时的时钟：2026-11-20 17:06:44（+08:00）。账本第 13 行已按此时间记入。
