# CL221：种子 1 结束后无人值守连续执行 CL181 v4 → CL182 v5 → CL183 v5

执行方：Claude Code（一个会话做完全部）。审查方派发，2026-11-15；用户同日 21:55 裁定（`RULINGS_2026-11-15_2155_seed1_unattended_chain.md`，与本文同目录）。不使用多代理工作流。

`T5` = `D:\Codex\2026-10-23\task-5\`。本任务自己的记录只写 `T5\cl221_seed1_unattended_chain\`；三步各自的产物照各自派发写到各自目录。

## 0. 先核对（任何一项不符就停下，在会话里回复用户，不开始等待）

| 文件 | SHA-256 |
|---|---|
| `T5\cl181_seed1_labelfree_and_gate\PROMPT_CL181_seed1_labelfree_and_gate_v4.md` | `564e7c57d7d886c53505f73b2c88e2ceca4739ef43602a064c7c9d479e39d9a2` |
| `T5\cl182_seed1_scoring_store_b6\PROMPT_CL182_seed1_scoring_store_b6_v5.md` | `a17b9dead171c0bd361904a94c0a9678df30167f0be6a1e44b1be6838dd2856d` |
| `T5\cl183_seed1_cross_seed_and_slices\PROMPT_CL183_seed1_cross_seed_and_slices_v5.md` | `8f4a4e0fc77c17f4cab0c41f8ef598e6c1489e2801de6c8e3f72074095054363` |
| 本目录 `RULINGS_2026-11-15_2155_seed1_unattended_chain.md` | `9172ed7c55b348526947342d20a425da1f05761658d44d0d3f53425533595cde` |

三份派发的旧版（CL181 v1–v3、CL182 v1–v4、CL183 v1–v4）一律不用。

**唤醒自检**（今晚就做，用户还在时）：用 Bash 工具的 `run_in_background` 启动一个约 60 秒后自然退出的命令，确认它退出后本会话会被自动唤醒、能继续工作。唤醒不了就停下告诉用户，不进入等待。同时确认 `ssh`、`scp`、`rasdial`、`python` 以及三步要用的命令不会弹出需要人工批准的权限提示；会弹的话列出来告诉用户，等用户处理后再进入等待。

## 1. 等待与轮询（后台任务，不是定时任务）

- 用 `run_in_background` 启动轮询脚本。脚本退出时会唤醒你；单个后台命令的时长不要超过本机 Claude Code 允许的上限（不确定就按 2 小时切段：一段到时没检测到结束，就正常退出并写明"未结束"，你被唤醒后再起下一段）。
- **01:30（+08:00）之前不连接 243**，脚本只等待。01:30 起每 10 分钟检查一次，直到 12:00；12:00 仍未结束就停下，写报告，不再等。
- 每次检查只做下面的只读操作（范围在 CL181 v4 第 0 节之内）：基于密钥的 SSH，`-o BatchMode=yes -o ConnectTimeout=20`；`ionice -c2 -n7 nice -n 19`；
  - `stat` 部署目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/job/terminal.json`（存在才读内容）；
  - `tail -n 1` 运行写域 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl`。
  - 不读其他文件，不碰 job、训练进程、账本守护进程或任何其他账号的进程，不向已存在的终端发送输入。
- 判定：
  - **已结束**：`terminal.json` 存在，且显示正常结束；lineage 最后一行是 epoch 100 的 checkpoint 记录。→ 结束轮询，进入第 3 节 CL181。
  - **异常结束**：`terminal.json` 显示失败或受控停止，或 lineage 停在 epoch 100 之前而训练进程已退出。→ 停下写报告，不执行 CL181。
  - 字段名或状态值看不懂、和预期不符：停下写报告，不要猜。
- 每次检查追加一行到 `POLL_LOG.jsonl`（时间、SSH 返回码、terminal.json 是否存在及其状态字段、lineage 最后一行的 epoch 与事件名）。

## 2. VPN 检测与重连（本任务内替代"只试一次"）

- 检测：对目标主机（243 是 `thsxw@10.4.42.243`，241 是 `thsxw@10.4.42.241`）执行 `ssh -o BatchMode=yes -o ConnectTimeout=20 <主机> true`。**连续两次**失败（间隔 1 分钟）才判定为断线。
- 重连：`rasdial` 查看当前连接；然后 `rasdial NEWSLAB442 /disconnect`，再 `rasdial NEWSLAB442`（只用 Windows 已保存的凭据）。重连后重做检测。
- 一次断线最多重连 3 次，每次间隔 2 分钟；同一次断线累计超过 60 分钟仍不通，停下写报告。
- `rasdial` 要求输入用户名、密码或验证码，或返回认证错误：立即停下写报告，不试别的连接方式，不改系统或网络设置。
- 每次检测失败与重连都记进 `VPN_LOG.jsonl`。
- **服务器上的长步骤必须照各派发的先例用脱离 SSH 的方式运行（nohup / setsid 加启动脚本），不依赖 SSH 会话存活**；断线只影响你的查看与下发，重连后先确认远端任务状态再继续，不重复启动已在跑或已完成的步骤。

## 3. 三步执行与交接条件

**执行**：三份派发的步骤、判据、工具、约束、停止条件全部照原文；原文的执行方一栏（"做过 CL165–CL167 的会话"等）由本会话代替，开工前读它们引用的先例派发与报告。下面的交接条件只代替原文中"审查方核对之后才派发"与 CL181 第 4 节"门的结论出来后停下等审查方"两处人工交接，不放宽其他任何条款。

### 3.1 CL181 v4 → CL182 v5（全部满足才进入 CL182）

1. `REPORT_CL181.md` 与 `SHA256SUMS_CL181.txt` 已写好。
2. 第一部分的每一项判据都通过：训练正常结束、lineage 为 1 行 run_start 加 100 行 checkpoint_complete 且 prev 链连续、epoch 001–100 齐全、stderr 无 error 或 Traceback、不变量、403 条并列顺序、全量账本、动作身份与种子 2 账本逐窗相同、T3 补充测试。
3. checkpoint 三跳（243 → 本机 → 241）的 SHA 都等于 lineage 最后一行的 `checkpoint_sha256`。
4. 门的结论是"通过"（两项判据的配对 vehicle-day bootstrap 95% 区间上端都低于 0）。
5. 没有触发任何停止条件，没有任何与派发文字不符的做法。

门"未通过"或"不可计算"，或上面任何一项不满足、不确定：停下写报告，不进入 CL182。

### 3.2 CL182 v5 → CL183 v5（全部满足才进入 CL183）

1. `REPORT_CL182.md` 与 `SHA256SUMS_CL182.txt` 已写好。
2. 打分与 CL181 的 `GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv` 全精度对账通过（容差同 `cl167_consistency.py`）。
3. store 与 `actions.csv` 逐值相等，动作身份与顺序与账本一致。
4. 第 2b 节包装测试通过，对账通过。
5. B6 两次 `run` 逐字节相同，ego 对账通过；两次真值读取各记了一条。
6. `SHA256SUMS_CL182.txt` 里五个 241 条目（`actions.csv`、`windows.csv`、`window_quantities.csv`、`store_s1.npz`、B6 `records.csv`）各出现**恰好一次**（按出现次数数，不靠包装脚本）。
7. 每一次真值读取都已写入访问记录。

任何一项不满足或不确定：停下写报告，不进入 CL183。

### 3.3 CL183 v5 之后

照 CL183 交付后**停下**。不把 Δ 写进任何登记文件，不进入策略阶段，不连接真实标签以外的任何新数据，不读 confirmation 或 sealed。

## 4. 记录与晨间汇总

- `CHAIN_STATUS.md`：每进入或完成一个阶段（核对、自检、轮询开始、检测到结束、CL181/182/183 各自开始与结束、任何停止）就追加一行，写时间与状态。会话若被自动压缩上下文，先读这份文件和各步报告再继续，不重复已完成的步骤。
- 结束时（全部完成或任一处停下）写 `MORNING_SUMMARY.md`：
  - 每一步的状态（完成 / 停在哪一步、为什么），各报告的 SHA-256，checkpoint SHA，门的结论；
  - 第 3.1、3.2 节每一条交接条件的结果；
  - VPN 断线与重连次数，轮询次数与检测到结束的时间；
  - 只写事实和数字，不解读研究结果。
- 同时在会话里回复用户同样的汇总。

## 5. 禁止

- 不使用定时任务（cron、计划任务等），只用本会话的后台命令。
- 不改动三份派发文件和任何已有文件。
- 不 kill 或修改其他用户的进程，不动 `nvidia-cuda-mps-server`，不用 `sudo`；执行任何 GPU 任务前先 `nvidia-smi`。
- 不做三份派发和本文没有列出的测试、检查或整理。
- 遇到不确定的数据路径、依赖版本或实验逻辑，停下写报告，不要猜。
