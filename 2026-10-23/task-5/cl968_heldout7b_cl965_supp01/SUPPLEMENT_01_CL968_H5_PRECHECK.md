# 补充 01（CL968 只读前提）：对停止报告 01 的决定——录制名列出的处置，原始数据根改从转换入口配置读，241 脚本照发

Tier 1 - 只读，可重做；写错的代价是执行方再停一轮，或留出线 7b 前的“未列留出输入”声明写得不实。本件不放行任何构建、传输或留出输入的读取。
Action: run
写于 2026-12-05 16:55，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md` 的会话「留出H5前提」[C01]。本件补充派发 [C02]，派发其余各节不变。负责人 16:51 已同意主机安排：场景转换在 243、H5 在 241 写 [C03]。[N01]

## 1 对停止的处置

1. 停下是对的：派发写了“不按录制逐个列名” [C04]，第 2 轮的目录遍历在 `data/cache/gate_s_pilot_v0_1/published` 下打印了 20 个录制名 [C05]。[N01]
2. 不判断这 20 个名字属于哪个集合：判断它要拿名字去对切分清单，而 7b 批准前不打开、不列任何留出输入 [C06]。原始输出原样保留，任何会话都不再打开该文件第 317 至 361 行。[N01]
3. 这件事由「留出线7b」记入 7b 凭据第 12 项的声明：一次只读目录遍历打印了一个 10-22 试跑缓存下的 20 个录制目录名，没有打开其中任何文件，归属未查。7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字。你不需要再做什么。[N01]
4. 起因有我的一份：派发要你找原始数据根，却没有告诉你从转换记录读路径，留给了目录遍历。[N01]

## 2 继续要做的（只读）

1. 第 2 项：照你的提议，从 dev 转换入口的配置与启动记录读出原始数据根目录的路径（按文件名读 `code/task_D_dev_runner_v1_0`、`code/task_D_continuation_v0_27` 与 `runtime/task_D_dev_conversion_2026-10-23_v1` 下的配置，不做目录遍历）。dev 锚点清单里来源写作 `data/cache/<分片>/<日志>.db` [C07]，路径的前缀从配置里读。读到根目录后只计数：`data/cache` 下各一级分片目录的 `.db` 文件个数与总个数；分片目录名形如 `train_*`、`val_*`、`test_*` 的照打，其余名字（形如日期时间的、含受保护词的）只计数不打印；`gate_s_pilot_v0_1` 不进入、不计数。读不到路径就停下报告，不回到目录遍历。[N02]
2. 第 3 项：转换入口的路径、SHA-256 与当时的 Python、numpy 版本随第 1 条一起从入口配置读出。[N02]
3. 第 4 项：`scripts\r1_241_env.sh` [C08] 照原样发送一次。它运行的 CL133 解释器在 `/mnt/evo/thsxw/unitraj_av2_v1/env` 下，本件把该目录加入只读范围；只打印版本，不运行写入器。[N02]

## 3 科学约束（不变）

派发第 2 节全部照旧 [C02]。再加一条：任何命令的输出若出现形如录制名的条目，按名字过滤挡下、只报个数；过滤规则在发送前写进脚本并记摘要。[N03]

SSH 经包装器 [C09]，只读，先执行 `nvidia-smi` 与 `free -g`。交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL966 派发
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl82_dev_v1_evidence\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 243 | /mnt/disk1/thsxw
READ   | 241 | /home/thsxw/cl133
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 0f70dda437aa06ca0e54fb1e0ae4284c2fd82543f1c5728878484c518dbf0bf4
C02 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C03 | ruling | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_1651.txt | 5 | contains "同意"
C04 | line | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 20 | contains "不按录制逐个列名"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 316 | contains "data/cache/gate_s_pilot_v0_1/published"
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
C07 | line | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 16 | contains "data/cache/train_vegas_1/"
C08 | exec | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r1_241_env.sh | 83556e278af9b8edd49343bdb93507262f821bc11b4d070562bd29ed5944edce
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的处置、记账安排与收件方；不是对代码行为的断言
N02 | nocode | 要做的只读项目，由执行方写脚本
N03 | nocode | 科学约束：对执行方的要求
```
