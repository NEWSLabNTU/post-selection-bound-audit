# CL181（v4）：种子 1 最终 checkpoint 的正式运行（不含标签的部分）与最低可用性门

v4（2026-11-15 21:30）：按 Codex 复审（REPORT_CL219.md（318ae025973079c2d568eb99122b2f716af6c6f62b875be7c8004ba708bde18a））乙-1 写准部署目录内的文件位置：job payload 在部署目录根层（`job_payload.json`），训练 stderr 另有 `logs/formal-s20261006-v3.stderr`。v3 为 5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075。读取范围的两个根目录不变。

v3（2026-11-15 21:10）：按 CL217 复查（REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc））甲-1 改正 243 的读取范围。v2 只允许读部署目录 `code/task_CL107_formal_v3/`，但 lineage、运行记录与 epoch 100 checkpoint 在运行写域 `runtime/task_CL107_formal_v3/formal-s20261006-v3/` 下；v2 为 e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c。其余不变。

执行方：做过 CL165–CL167 的 Claude Code 会话。审查方预写 2026-11-14，2026-11-15 第 8 次状态读取后改写为 v2（并入 CL185 的乙类项 B11、B12 与 243 上的文件范围；v1 为 436ebd72fd6fb2024b312443d58190b4b238bb02fff6d5180169bc187a08144f；CL185 报告为 35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156）；**种子 1 训练结束之后**才派发。按第 8 次读取（报告 5db97860ab31de2ee91c2236c975d1c85a4b96ab49de8c9910e45d46f31ac79a）的机械外推，结束约在 11-16 02:44–04:14。

`T5` = `D:\Codex\2026-10-23\task-5\`。本机只写 `T5\cl181_seed1_labelfree_and_gate\`。241 上只写 `/home/thsxw/cl131/formal_s20261006/`（新建）。

本任务是种子 3 的 CL165 加 CL166 对种子 1 的原样重做。先读：
- `T5\cl165_seed3_formal_labelfree\PROMPT_CL165_seed3_formal_labelfree.md` 与 `REPORT_CL165.md`（0969b912…40cc）；
- `T5\cl166_seed3_usability_gate\PROMPT_CL166_seed3_usability_gate.md` 与 `REPORT_CL166.md`（509871de…03e9）。
步骤、判据、工具、约束全部照这两份，只做下面写明的替换。

## 0. 种子 1 与种子 2、3 不同的地方

- 种子 1（20261006）在 **243** 上训练：训练目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`（运行配置 `configs/formal-s20261006-v3.json`）。
- 用户 2026-11-14 00:30 裁定：种子 1 在 243 上训练完，之后的全部评估在 241 上做，**只复制最终 checkpoint**。
- 243 上只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 与读取文件内容；`ionice -c2 -n7`、`nice -n 19`。**允许读取的文件只限以下两个目录之内的以下几类**（CL185 B12 的更正；CL217 甲-1 再更正）：部署目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`（`configs/formal-s20261006-v3.json`；部署目录根层的 `job_payload.json`，用于核对训练源码绑定，不是 `job/job.json`；`job/terminal.json`；`job/stderr.txt` 与 `logs/formal-s20261006-v3.stderr` 的所需尾部）与运行写域 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/`（`RUN_LINEAGE.jsonl`；lineage 指明的 `runs/<run_id>/` 下的 `run_end_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`；lineage 最后一行 `checkpoint_path` 指向的 epoch 100 checkpoint）：
  1. 运行配置 `configs/formal-s20261006-v3.json`；
  2. 该运行的 job payload（含训练源码绑定表；CL166 第 0 步核对源码绑定时读的就是它，lineage 首行没有源码表）；
  3. 上述两个目录里的 `terminal.json`、`RUN_LINEAGE.jsonl`、`run_events`、`step_log_rank0.jsonl`（只读最后一个 epoch 的部分，用于末 epoch 的 loss 与学习率，同 CL165 §1.4）、stderr 尾部；
  4. epoch 100 的 checkpoint 一个文件。
  具体文件名仅在上述两个允许目录内 `ls` 定位，并在报告里列出实际读取的每个路径；名单以外的文件不读。不读训练数据，不碰 job、训练进程、账本守护进程或任何其他账号的进程。
- checkpoint 的搬运经本机中转：243 → 本机 `T5\cl181_seed1_labelfree_and_gate\ckpt\` → 241 `/home/thsxw/cl131/formal_s20261006/ckpt/`。每一跳都算 SHA，必须等于 `RUN_LINEAGE.jsonl` 最后一行的 `checkpoint_sha256`。不允许 243 与 241 之间直接传。

## 1. 第一部分：CL165 的步骤（种子 1）

照 CL165 第 1–8 节，替换：种子号 20261006；训练记录在 243（上面第 0 节）；241 写域 `/home/thsxw/cl131/formal_s20261006/`；冻结的 checkpoint 是 epoch 100。
- 确认训练正常结束：进程已退出、有运行结束记录、lineage 为 1 行 run_start 加 100 行 checkpoint_complete 且 prev 链连续、epoch 001–100 齐全、stderr 无 error 或 Traceback。**训练没结束就停下报告，不等待、不轮询。**
- 不变量、403 条并列顺序记录、全量账本、动作身份与种子 2 账本逐窗相同、T3 补充测试：判据与 CL165 相同。

## 2. 第二部分：CL166 的步骤（种子 1）

第一部分全部通过才做。照 CL166，替换：账本换成种子 1 的账本；第 0 步的源码绑定核对用种子 1 在 243 上的训练记录（只读）；真值访问记录写明是种子 1、用途 `minimum_usability_gate`。门的判据与种子 2、3 相同；结果出来后不重跑、不换子集。

## 3. 可以无人值守

- 两部分可以连续运行，中间不需要审查方确认；第二部分只看门，不产生任何动作收益。
- 若按用户 11-14 的做法定时启动：VPN 只用 `rasdial NEWSLAB442`（Windows 已保存的凭据），只试一次；要求输入密码或验证码就停；不用别的连接方式，不改系统或网络设置。
- 选卡按共卡规则（用户 11-14 00:35）：两张卡空闲时可以分开跑互不依赖的步骤；不为挤进去改参数。241 上届时可能有 WOMD 训练在跑：若两张卡都不满足剩余 ≥ 8 GiB，每 30 分钟复查一次，最多等 12 小时，仍不满足再停下报告；不终止或挤占任何训练。显存不足（OOM）即停。

## 4. 停下报告

CL165 与 CL166 各自的停止条件全部适用；另外：checkpoint 任何一跳的 SHA 与 lineage 不符；需要在 243 上做超出第 0 节的任何操作。门的结论（通过 / 未通过 / 不可计算）出来后**停下等审查方**，不进入打分。

## 5. 交付

`REPORT_CL181.md`（第一部分在前、第二部分在后，格式同 CL165、CL166）、`SHA256SUMS_CL181.txt`。回复里给出报告的 SHA、checkpoint SHA、每一项判据的结果、门的结论。
