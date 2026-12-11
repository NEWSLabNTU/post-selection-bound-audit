# CL436 补充 12：CL604 甲的本机部分做完，交审；w02 已起

写前读钟：@@CLOCK@@（UTC+08:00）。收件：审查方。依据：CL604 `D:\Codex\2026-10-23\task-5\cl604_cl436_t33s_wait_stop\RULING_CL436_T33S_WAIT_STOP.md`（`@@SHA:../cl604_cl436_t33s_wait_stop/RULING_CL436_T33S_WAIT_STOP.md@@`）。相对路径以 `cl436_womd_reader_implementation\` 为根。本文件由 `s12\check\s61_assemble_cl604_delivery.py`（`@@SHA:s12/check/s61_assemble_cl604_delivery.py@@`）从 `s12\src\DELIVERY_CL604_BODY.md` 组装，摘要与钉住记录都由它从文件读出。

## 结论

- **第 2 条，`w02`：已起。** 自检比了 10 项、失败 0 项，钉在 T18 之后于 19:49 起；每 900 秒一次只读读取（`r14` 不变），共 96 次。**现在生效的时间上限只有这一个：w02 的窗口，约在 11 月 24 日 20:00 前后用完（96 × 900 秒加每次读取的几秒）**；用完会作为事件报出来，我可以照 CL604 第 3 节自己重起。241 上没有任何等待。
- **第 3 条，dev32 写下 DONE 之后的取回与核对：两个脚本已在 DONE 之前钉住（T19），都只读。** 取回 `s12\remote\r19_fetch_dev32_formal_r2.sh`，核对 `s12\check\s59_dev32_formal_check_r2.py`。在本机的替身树上演练过：核对 @@TAIL:s12/records/S59r2_on_x06_r6.txt@@；核对自己的自检 @@TAIL:s12/records/S59r2_selftest_on_x06_r6.txt@@。`w02` 报 DONE 后我就各跑一次；核对不符就保存原始输出、停下报告。
- **第 1 条，甲的第 1–5 步：做完了，交你审（第 1–4 节）。** 第 3 部分的总控与启动脚本、`tests_s12b` 的摘要表、部署与启动用的一次性脚本、起跑后用的只读读取与轮询，都在本机用替身工具完整跑通：
  - 总控与启动脚本 @@TAIL:s12/records/X07_part3_rehearsal.txt@@；
  - 部署加启动连起来 @@TAIL:s12/records/X09_deploy_launch_rehearsal.txt@@；
  - 起跑后的轮询自检 @@TAIL:s12/records/W03_poll_selftest.txt@@。
- **第 4 条，请你按 SHA 放行：** `s12\remote\r21_deploy_part3.sh`（在 241 上新建 `tests_s12b`，写入三个文件并核摘要，不启动任何东西）与 `s12\remote\r22_launch_part3.sh`（运行启动脚本一次）。条件照你写的：`t11/DONE` 在、s59 r2 核对通过、启动脚本的前置检查全过。放行之前不部署、不启动。还请一并定：第 3 部分起跑后起 `w03`（只读，与 `w02` 同一类）是否不必再问。
- **与我上次所写不同的一处：** 总控与启动脚本的 `R` 与 `PY` 改为参数（`master33.sh` 第 10–11 行是写死的），这样本机演练跑的就是要部署的同一个文件；真实的路径写在 `r22` 里，由它传入。
- **失误与自行处理**见第 5 节：演练用的建树脚本前后出了三处错，加上一次没生效的编辑；`s59` 的自检有一项没打到要打的地方；演练查出 `r19` 的一个真错（文件末尾没有换行时，结束记号会粘在最后一行上）。都已另存新文件改正，原样留着旧的与它们的输出。

## 1 第 3 部分的总控与启动脚本

钉住的清单（T20）：

~~~~~~
@@FILE:s12/records/T20_part3_package.txt@@
~~~~~~

- **`s12\remote\part3\master33_part3.sh`**（`master33.sh` 之外的全部不同都写在它的开头注释里）：
  - 与 `master33.sh` 相同：环境（第 12–19 行）；`scripts/step/tool`；`dev32_scripts()`；`cd "$S10_D"`、开头的时间行与 `nvidia-smi`；第 100–110 行的 10 步，工具、参数、顺序不变（含第 103 行的 `nvidia-smi`）；第 111 行的结束行。
  - 不同：`R` 与 `PY` 来自参数；不建 `t33`、`t33s`；没有等待；开头检查一次 `t11/DONE` 在、`t11/STOP` 不在、`master11.sh` 不在运行，任一不符就以 3 退出、什么也不写；`O=$S11_T/out_part3`，`mkdir` 不带 `-p`；`halt` 写 `t33s/STOP_PART3`；做完写 `t33s/DONE_PART3`；`scripts()` 另核 `tests_s12b/TESTS_PART3.sha256`。
  - 时间值：没有。
- **`s12\remote\part3\launch33_part3.sh`**：先 `nvidia-smi`；任何一项不符就打印 NOT STARTED 并以 3 退出，不重试：
  - dev32 做完（`t11/DONE` 在、`t11/STOP` 不在、`master11.sh` 不在运行）；
  - `t33s/PART2_DONE` 在，`t33s/STOP` 的内容正是 “dev32_done: rc 1”，没有 dev33 的总控在运行；
  - `t33_part3.log`、`out_part3`、`STOP_PART3`、`DONE_PART3`、`t33s/DONE` 与五个第 3 部分输出都不存在；
  - `tests_s12` 与 `tests_s12b` 的摘要都核过；
  - 记下 `df` 与 `MemAvailable`（判定交给第 3 部分的 `capacity` 一步，它按自己的常数判）。

  然后用 `nohup setsid nice -n 19 ionice -c2 -n7` 起总控一次；`sleep 12` 只是让开头几行日志进记录，不是上限。
- **`r21_deploy_part3.sh`** 由 `s12\build\build_part3_deploy.py` 生成（输出 `s12\records\B20_build_part3_deploy.txt`）：`tests_s12b` 已存在就不做；用带引号的 heredoc 写入三个文件，写完核摘要。**`r22_launch_part3.sh`**：用真实的 `R` 与 `PY` 运行启动脚本一次。
- `r19 r2`、`r20`、`r21`、`r22` 里的 `R_OVERRIDE`、`PY_OVERRIDE` 只给本机演练用；`ssh_log.py` 在 241 上起的是 `bash --noprofile --norc -s`，不会带着它们。

## 2 演练（本机，替身工具；不碰 241）

- `s12\check\x07_rehearse_part3.py`：每个情形各建一棵新的假目录树，替身工具只打印参数、按需返回 1，替身的 `nvidia-smi`、`nice`、`ionice`、`setsid`、`nohup`、`ps` 放在 PATH 最前，用 Git bash 跑要部署的同一个文件。输出 `s12\records\X07_part3_rehearsal.txt`：

~~~~~~
@@OUT:s12/records/X07_part3_rehearsal.txt@@
~~~~~~

- `s12\check\x09_rehearse_deploy_launch.py`：先用 `r21` 部署到假树，再部署一次（应拒绝），用 `r22` 启动一次，再启动一次（应拒绝）。输出 `s12\records\X09_deploy_launch_rehearsal.txt`，结果行：

~~~~~~
@@OUT:s12/records/X09_deploy_launch_rehearsal.txt@@
~~~~~~

- **演练盖不住的：** 真实的 9 个工具（它们没改，早先在第 1、2 部分与 dev32 上跑过）；241 上真实的 `ps`、`nvidia-smi`、`nice`、`ionice`、`setsid`、`nohup`；本机没有 `/mnt/evo`，`df` 那一行报错只进记录；Git bash 与 241 的 bash 不完全相同。

## 3 dev32 输出的取回与核对（第 3 条）

钉住的清单（T19，在 DONE 之前）：

~~~~~~
@@FILE:s12/records/T19_dev32_fetch_check_before_done.txt@@
~~~~~~

- `r19 r2` 只读取：两个标记、完整的 `t11.log`、`formal_run`、`formal_check`、`budget`、`packages_after`、`capacity_before_run` 的完整输出与其余步骤的合计行、非空的错误流尾部、`RUN.json`、`BUDGET.json`、四个 marks、四个 stdout、stderr 尾部、运行目录的文件数与字节数及前三层列表、运行根里的状态文件、进程表、`tests_s11` 的摘要核对。
- `s59 r2` 判：包装器 rc 0；DONE 在、STOP 不在；日志里每一步都结束、都是 rc 0、没有 STOP 行，`formal_run`、`formal_check`、`budget`、`packages_after` 各 rc 0；三个核对输出各有合计行，所有合计都是 failed 0；`RUN.json` 四步都在、都是 rc 0；四个 marks 都有进程的开始与结束；没有 `master11.sh` 进程；`tests_s11` 摘要不变。其余只打印、不判。
- 替身树上的演练与自检：

~~~~~~
@@OUT:s12/records/S59r2_on_x06_r6.txt@@
~~~~~~

~~~~~~
@@OUT:s12/records/S59r2_selftest_on_x06_r6.txt@@
~~~~~~

## 4 两个轮询

- `w02`（`s12\check\w02_poll_dev32.py`）只看 `t11/DONE`、`t11/STOP` 与 `master11.sh`；`master11.sh` 不在、又没有 DONE 时，隔 60 秒再读一次仍如此才报（`r14` 先读标记、后读进程表，两次之间写下 DONE 会被误看成“不在”）。看不出 dev32 卡住不动：`r14` 的进程表没有累计 CPU 时间，照 CL604 第 3 节不为此多取东西。各个时间值的依据写在它的开头注释里。钉住的清单（T18）与自检：

~~~~~~
@@FILE:s12/records/T18_w02_before_start.txt@@
~~~~~~

~~~~~~
@@OUT:s12/records/W02_poll_selftest.txt@@
~~~~~~

- `w03`（`s12\check\w03_poll_part3.py`，读 `s12\remote\r20_state_part3_oneshot.sh`）：事件是 `STOP_PART3` 或 `DONE_PART3` 出现、总控不在又没有 `DONE_PART3`（同样隔 60 秒再读）、连续三次读不到、窗口用完。窗口 160 次 × 900 秒，即 40 小时，依据：dev32 第 1 颗种子用了 34313 秒，三颗约 28.6 小时，之后 joint 与四步核对没有实测用时。它的自检用的是 `r20` 在 x07 留下的三棵假树上的输出（`s12\check\x08_rehearse_r20.py`；D 树补了一行进程表，代表正在跑）：

~~~~~~
@@OUT:s12/records/W03_poll_selftest.txt@@
~~~~~~

## 5 我的失误与自行处理（说明 02 r2 B 节）

都是我自己的演练或核对工具出错，原因由打印出来的输出直接看到；每次都另存新文件、旧文件与它的输出原样留着：

1. 建树脚本 `x06` 第一次把假的 `formal_run.txt` 写了两次，以 FileExistsError 停下（`s12\records\X06_r19_rehearsal_run.txt`）→ `x06 r2`。随后两次 `s59` 只因记录不存在而报错（`S59_selftest_on_x06.txt`、`S59_on_x06.txt`）。
2. `x06 r2` 把脚本路径带着反斜杠传给 bash，被吞掉 → `x06 r3`；`x06 r3` 起的是 Windows PATH 上第一个 bash，即 WSL 的 bash，看不到 `D:` → `x06 r4` 指名 Git bash。这两次的记录与 `s59` 在它们上面的输出都留着（`X06_r2_*`、`X06_r3_*`、`S59_on_x06_r2/r3`、`S59_selftest_on_x06_r2/r3`）。前后五次重跑，各为一个不同的错；按说明 02 r2 B 节“一次重跑”的字面，这超出了，请你裁定是否要登记。
3. **`x06 r4` 查出 `r19` 的一个真错：** 没有末尾换行的文件（`RUN.json` 就是这样写的）会让结束记号 `<<` 粘在最后一行，`RUN.json` 读不出来；正式运行时也会这样 → `r19 r2`，每个 `<<` 前加一个空行。
4. `x06 r4` 加的假包装器行写成 `#rehearsal`，包装器的格式要数字；我对 `x06 r5` 的改正编辑没有生效（编辑前没有先读文件），`x06 r5` 照旧 → `x06 r6`。
5. `s59` 自检里 “RUN.json rc 1” 这一项改的是记录里第一个 `"rc": 0`，它在 `formal_run.txt` 里而不在 `RUN.json` 里；先前只因整体已失败才显得通过 → `s59 r2` 只改 `RUN.json` 那一段。
6. 第一次运行之前改过：`x07` 删去一段重复的定义；`s60` 补表。另外，我用 `sed -i` 原地改了我自己记忆笔记的索引一行（19:35）。

## 6 破坏性命令扫描（纪律第 12 条）

`s12\check\s60_scan_commands.py`（钉在 T21），由 `s56` 派生，窗口紧接 S56 的窗口；输出 `s12\records\S60_scan_part3_package.txt`（`@@SHA:s12/records/S60_scan_part3_package.txt@@`）：

~~~~~~
@@TAIL:s12/records/S60_scan_part3_package.txt@@
~~~~~~

- 命令里的覆盖写 1 处：上面第 5 节第 6 条的 `sed -i`，改的是我自己的记忆索引。删除、移动、`kill`：0 处。重定向 13 处：都是 `set -C` 之下新建的钉住记录或脚本，或向我自己的记忆笔记追加。
- 脚本正文里的命中：旧的部署脚本 `r04_deploy.sh`（11 月 22 日已在 241 上跑过）及它带进去的文件；`r21` 的三处 `cat >`（`set -C` 之下，只写新建的 `tests_s12b`）；演练脚本 `x07`、`x09` 里的 `unlink`、`write_text`、`copyfile`，只动本机临时目录里的假树。
- 发往 241 的命令：0 次。`w02` 在后台每 15 分钟一次只读读取，不在命令表里。被标为失败的调用 2 次：`x06` 第一次运行（第 5 节第 1 条），以及那次没生效的编辑（第 4 条）。
- 已交付与已钉住的文件重算 97 个，不同 0 个。对已交付文件的写入：0 处。

## 7 接下来

- `w02` 报 `t11/DONE`：跑 `r19 r2` 一次、`s59 r2` 一次。通过，并且你已按 SHA 放行，就跑 `r21`、`r22`；起跑后（若你同意）起 `w03`。`s59 r2` 不符，或 `w02` 报 `t11/STOP`、`master11.sh` 不在又没有 DONE：保存原始输出，停下报告。
- `w02` 窗口用完而 dev32 还没做完：报出来，重起 `w02`。
