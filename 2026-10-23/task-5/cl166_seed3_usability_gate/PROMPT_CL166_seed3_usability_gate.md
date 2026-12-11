# CL166：种子 3 的最低可用性门（只算门，不看任何动作收益）

执行方：做过 CL149 或 CL165 的 Claude Code 会话。审查方派发，2026-11-14。

做法与种子 2 的 CL149 完全相同，只把模型输出换成种子 3 的账本。先读 `T5\cl149_seed2_usability_gate\PROMPT_CL149_seed2_usability_gate.md`、`REPORT_CL149.md`（64de5d73…b639，以该目录 SHA 清单为准）和 `RULINGS_2026-11-13_1137_authority_timestamps.md`（358af7b1…）：门的定义、输入、解锁、允许输出的内容、约束，全部照 CL149 的派发与那份裁定，下面只写不同的地方。

本机只写 `T5\cl166_seed3_usability_gate\`；241 上只写 `/home/thsxw/cl131/formal_s20261008/gate/`（新建）。

## 0. 先补一项核对（不读真值，不过就停）

CL165 沿用了 `bound_seed2.json`（绑定模型源码文件的 SHA），没有与种子 3 的训练记录对过。现在补上：从种子 3 的训练记录（run_start 的 payload 或它引用的源码清单，只读）取出训练时所用的模型源码文件 SHA，与 `bound_seed2.json` 里的逐项比较。全部相同才继续；有不同就停下，列出不同的文件，不做后面的任何步骤。种子 3 的训练目录是 `task_CL129_formal_s20261008`（CL165 已确认）；对它只读。

## 1. 与 CL149 不同的输入

- 模型输出：种子 3 的账本 `/home/thsxw/cl131/formal_s20261008/ledger/`，`HEADER.json` SHA `9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42`，checkpoint `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381`。每个窗口只读 S0 这一行。
- 入口脚本：沿用 `T5\cl149_seed2_usability_gate\cl149_gate.py`，不改。若只有路径参数不同就原样用；必须改代码才能跑时停下报告。它的 4 项合成测试在本次部署上重跑一遍，须全过。
- 51 帧权威时间戳：按 11-13 11:37 的裁定（甲），与 CL149 相同。
- 其余输入（`cache_v2`、新 dev H5、matched 名单、评分与参照实现）与 CL149 相同，先核 SHA。

## 2. 解锁与记录

- `purpose` 固定为 `minimum_usability_gate`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，口令格式同 CL149。不得为其他用途生成解锁文件。
- 真值访问追加到 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`，作为下一条（写明是种子 3）。

## 3. 两个阶段

与 CL149 相同：A1 不读真值的预演（名单 40 条 recording、40 个 vehicle-day；覆盖缺口为 0；参照可用性的计数；资格判定全部通过）→ 各项核对都过才进 A2 → A2 读真值、算门。A1 的各项数字应与 CL149 的 A1 逐项相同（它们只取决于输入，与种子无关），不同就停。

## 4. 不许做的

- 不运行 `cl131.scoring`、`cl131.predictor_quality`；不计算、不打印、不保存任何动作的损失或收益；不读账本里 S0 以外的行来算损失。
- 不读、不比较种子 2 的门结果以外的任何种子 2 打分或分析输出；不读 confirmation 与 sealed；不碰种子 1（243）。
- 门的结果出来后不重跑、不换子集、不换参照、不调参数。未通过或不可计算时如实报告并停。
- 只用 CPU，`nice -n 19`；开始前先 `nvidia-smi` 并记录；不动任何其他用户的进程；不用 `sudo`；不删除非本任务创建的文件；SSH 用密钥加 `-o BatchMode=yes`；不向已存在的终端发送输入。

## 5. 交付

`REPORT_CL166.md`、门的结果 JSON、逐窗 S0 结果、`SHA256SUMS_CL166.txt`。回报：报告的 SHA；第 0 步的核对结果；A1 的核对数字；CL149 第 5 节允许输出的各项；门的结论（通过 / 未通过 / 不可计算）。然后停下，不做任何后续步骤，全量打分另有派发。
