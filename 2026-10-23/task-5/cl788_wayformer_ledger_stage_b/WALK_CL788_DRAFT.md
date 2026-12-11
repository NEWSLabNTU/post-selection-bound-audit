# WALK_CL788_DRAFT · Wayformer 真实演练与账本运行

Tier 2 - 错误执行会占卡、消耗磁盘和前向时间，依据分窗回执和绑定输入可恢复。
Action: none

本文件是后续真实执行顺序草稿。开卡、构建 H5 历史缓存和读标签各按后续放行行事。本轮交付的 code r3、生产绑定与四窗名单先固定 [C01][C02][C03][C04][C05]。

## 1. 执行入口和真实输入

后续在 241 和 142 的各自 CL788 任务目录保留清单中的相对层级。每步调用 `cl788_wayformer_ledger_stage_b/code/run_stage_b_r3.py`，传 `--request`、`--request-sha`、`--release`、`--release-sha`、`--code-root`、`--code-manifest`、`--code-sha`。命令使用各自主机绑定的 Python 加 `-B`，`PYTHONPATH` 指向包内 Stage A 和 CL131 `tools` 所在目录，路径及命令行在每个实际执行记录中写全。外部放行文件为 `cl788-step-release-v1`，绑定 `approved_by, request_sha256, step, host, code_sha256`。请求含下面所列步骤键、生产绑定文件与 SHA、目标新目录。挂卡前明确 `CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8`，`CUDA_DEVICE_ORDER=PCI_BUS_ID`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`，`PYTHONBREAKPOINT=0`。CUDA 进程内设备为 `cuda:0` [C01][C03][C04][C09]。

241 的输入、历史缓存来源和 142 上三颗开训配置见生产绑定。20261006 和 20261007 的 epoch 150 摘要来自 RUN_LINEAGE 和终态记录。真实演练先拟用 20261007。真实演练名单只从已存覆盖表选择，各组取 recording ID UTF-8 字节、锚点、中心 ID 排序前两条。全量使用冻结 dev 窗口清单原序，另对账覆盖表的分组。真实输入顺序为缓存 → 接收 → 无标签输入验收 → 前向控制 → 正式 → 证书 → 装批比较 [C01][C03][C04][C05][C08]。

## 2. 父子进程、先后与瞬时证据

| 步 | 父 / 子和请求关键字段 | 放行时证据、落盘与退出处理 |
| --- | --- | --- |
| 0 构建登记 | 审查员和负责人登记 `Wayformer development cache build, no label read`，主机 241，写目的、H5 身份、全量或演练范围、依据、时间与记录 SHA。账本前向另签。 | 复制外部签定记录给 `build_log`。以 CL447 的构建登记作为文本体例。每次真正打开 H5 前核归档与构建记录，失败即停。留存登记前后及读回回执。 |
| 1 缓存 `cache` [C03][C04][C05] | 241 的调度父进程等待任务 Python 退出。输入请求是生产绑定、覆盖表、演练子集路径或全量标记、构建登记和输出目录。该进程以内嵌 h5py 和原生 ScenarioNet 投影工作，零个模型子进程。 | 记录实际命令、PID、文件设备及 inode、H5 在本次获准构建内的字节身份、投影代码、白名单、开关时间，写每窗 NPZ、INDEX 与 cache receipt。出现来源、锚点或原生 S0 不一致即停，保留首份原始行与未完成目录。 |
| 2 发送与验收 `transfer` / `receive` [C03] | 241 的 Python 从完成的缓存回执生成 tar，管理员使用后续批准的传输命令推到 142 的新目录，142 的 Python 以 tar SHA 接收。 | tar 与回执只包含 INDEX 和登记的 NPZ 分窗。传输过程中记录发送和接收端的字节数、速率、两端存储余量。接收进程拒绝额外成员、链接或不匹配的分片。 |
| 3 入场验收 `input_check` [C03][C08][C10] | 142 CPU 的 Python 核缓存头、白名单身份和每窗压紧，读取事先绑定的 AutoBot 正 L 无标签计数以重现已登记切点及三档计数，然后在全量 Wayformer 上重算 7a。 | `WINDOW_COUNTS.json`、`INPUT_PREFLIGHT.json`、`SPEED_WINDOWS.json`，在任何账本或测速启动前把名单 SHA 与输入回执一起锁定。演练用子集计数，不能充当全量。 |
| 4 构造与控制 `model_check` [C03][C04][C07][C08] | 142 任务父进程检查第三颗终态和卡闲置。子进程用 `production_adapter` 绑定模型、YAML、解释器、UniTraj、运行配置、已登记的末轮及其真实字节，随后执行 T5 与固定非目标置换。 | 启动前的设备状态与训练终态只在该次起动时有效。记录 PID、UUID、环境、已装入路径和 SHA，输出 `*.model.json` 与控制回执。实际模型在设计中有可训练槽位置嵌入，固定置换能否过线由真实演练数据判定。 |
| 5 正式 `formal` [C03][C07] | 同卡单个 Python。先核步骤放行、缓存、模型身份及控制回执。每窗连续顺序分成 128 或末余数。 | 每窗写 NPZ、fsync、记录分片 SHA，再写分窗完成 JSON。所有窗之后才写账本 INDEX 和 COMPLETE。捕获进程序号、设备、墙钟、首次批大小及故障原文。 |
| 6 证书 `certificate` [C03][C07] | 同卡、同 checkpoint 和精度，前缀条件加正式账本摘要和已完成 INDEX。每样本独自前向。与正式进程串行。 | 独立的证书目录、头、分窗和 COMPLETE。证书失败保留正式产物与独立证据。 |
| 7 装批比较 `compare` [C03][C07] | CPU 子进程对两份账本逐窗与缓存重建输入身份，随后计算差值和翻转。 | `DIFFERENCES.jsonl` 与 `RECEIPT.json`。完整性故障停在比较。坐标超 0.1 mm 调查，超 1 mm 时科学解读暂扣到查明原因。 |
| 8 裁定记录接口 `access_check` [C03][C07] | 后续审查方签发独立的调查文件，负责人定 include 或 exclude。入口核对二者的 SHA、两账本和比较记录。 | 入口只生成裁定读回回执。真实标签使用另一份获准的访问入口。待清楚界定完整性、坐标判定与正式输出后再安排。 |

## 3. 用时、磁盘与恢复

- 选择 142 的 GPU 0 MIG 7g.40gb，单进程，先正式后证书，三颗串行。当前脚本采用训练结束后再启动 GPU 步骤这一排期。开卡前重新读取该卡、第三颗终态和实际训练占用。原派发的 10% 中位步时护栏仍适用于可能与训练重叠的任何未来改排期 [C01][C03][C09]。
- CL722 Phase C 的 Wayformer 单工作进程、批 1 实测 36.50 动作/s。以每颗约 256 万动作作计划，证书约 19.5 小时/颗。正式批 128 暂以同一参照折算约 19.5 小时/颗，属于预算值，须用获准的固定名单实测替换。六份约 117 小时的前向预算，另计缓存、传输、比较、写盘和重试。CL722 还观测到并发 4 为 96.04/s、并发 8 为 128.58/s，这两个条件本代码尚未采用 [C01][C06]。
- 密集输出每动作 7,226 B，单份约 18.50 GB，六份约 111 GB，另加动作身份、比较文本与恢复副本。计划工作余量 160 GB，另保留已登记训练保护线所需空间。241 的缓存含窗口及地图历史，估算 4.5 GB 左右，打包时还会暂存一份 tar。实际跑前记录分片、磁盘和显存峰值 [C01][C03][C06]。
- 中断时保留旧目录。恢复请求绑定旧尝试已退出的日志、头 SHA 与完整分窗 JSON 的 SHA。新目录中先验证旧窗的身份、所有输入摘要与分片字节，再排他复制到新目录并复核。缺完成回执的窗从首动作重跑。完成的另一账本独立保留。数据、代码、配置或卡的绑定改变则输入身份须重新审查 [C03][C07]。

## 4. 放行前仍要交清楚的证据

绑定第三颗末轮终态、真实缓存构建登记、真实目标分卷、AutoBot 正 L 原始无标签计数以及后续实际执行申请。固定本轮四窗演练与全量之间的差别，锁定所有请求和目标。实机测未来 ABI 与 h5py 白名单，特别是 241 原生场景投影数值与槽布局。完整 B10 的写回预测、T3、批组成控制、地图顺序和正式评分前的折表/列绑定依原登记在相应门另行核。任何真实运行结果要回填 EVIDENCE，有失败先保留原始回执 [C01][C03][C04][C05][C07][C08]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.md | 9be74db0ff95073c317359aaeae1212648de118127b1c1e1e9b60d62af47f540
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
C03 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r3.txt | c8b33b11344d9f261b06e706af2ffa50ea2abec5594f0fe7d3674cebcecc167e
C04 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C05 | sha | cl788_wayformer_ledger_stage_b/REHEARSAL_WINDOWS_CL788.json | b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053
C06 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C07 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C08 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C09 | sha | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | bfe0922a35921ffeb0393a8997f2d27666f527184439b6aa7cc3cfaa311aa9f4
C10 | sha | cl135_seed2_formal_labelfree/REPORT_CL135.md | 0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974
```
