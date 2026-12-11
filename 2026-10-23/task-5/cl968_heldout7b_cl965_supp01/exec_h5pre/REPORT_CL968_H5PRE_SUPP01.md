# 补充 01 交付（CL968 留出 H5 前提只读检查）：第 1、3、4 项完成，第 2 项读不到原始数据根路径，按补充停下

Tier 1 - 写错的代价是把关方按不实的主机读数排留出线 7b 的构建，或漏报一次输出申报；恢复途径是按本文所列 SSH 记录与原始输出重核，第 2 项按把关方指定的来源补读。
Action: none
写于 2026-12-05 17:32，执行会话「留出H5前提」。补充 01 [C01]，派发 [C04]，前一份交付是停止报告 01 [C05]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 补充旁的 `CLAIMS_SUPPLEMENT_01_CL968_H5_PRECHECK.txt` 最后一行是 `RESULT: PASS`，记录的填时后摘要等于我收到的补充摘要 [C02][C03][C01]。[N01]
- 补充的理由与我读到的文件对照：第 1 节对停止经过的描述与停止报告 01 一致 [C05]；第 2 节说 dev 锚点清单的来源写作 `data/cache/<分片>/<日志>.db`，本机清单与 243 上续跑输入里的写法都是这个相对形式 [C33][C20]。没有发现与理由矛盾的文件或输出。[N01]
- 补充列的是要读的项目，没有列验收性质，所以本次没有验收计划。只读脚本、本机检查脚本及其摘要在第 7 节。[N01]

## 1 新约束的执行：录制名过滤

- 补充第 3 节要求输出里形如录制名的条目被过滤、只报个数，规则在发送前写进脚本 [C07]。第 3、4 轮脚本都带同一个过滤函数 `fm` [C10][C73]：含受保护词的行整行丢弃并计数；形如“年.月.日.时.分.秒_veh-车号”的片段替换为 `<REC>`，只报替换的行数。[N01]
- 发送前在本机用 gawk 演练过 `fm`，各项 PASS [C13]。两轮脚本在服务器上先做自检，自检用一个合成的假录制名，不通过就在任何其他输出之前退出；两轮都是 SELFTEST PASS [C11][C12]。[N01]
- 事后检查：`scan_rec_tokens.py` 在第 3、4 轮和 241 一轮的本机控制台副本与三份 SSH stdout 里统计形如录制名的片段，6 个文件都是 0 [C14]。该脚本拒绝打开 `r2_243_console.txt`，以守补充第 1 节第 2 条 [C09]。[N01]
- 241 脚本 `r1_241_env.sh` 按补充第 2 节第 3 条照原样发送 [C08]，它带的是旧过滤（只挡受保护词，不遮录制名）[C75]。两条要求在这里有冲突，我选了照原样发送，因为它只列 CL133 的代码、源码与解释器；事后检查它的输出里形如录制名的片段为 0 [C14]。[N01]

## 2 第 2 项：原始数据根目录，读不到路径，停下

查过的位置与结果：[N02]

- `code/task_D_dev_runner_v1_0`：只有 `reconcile_dev.py` 与 `run_e_native_h5.py` 两个脚本和一个 `__pycache__` [C15][C16]。对其中文本文件查根目录与解释器字样，没有命中 [C17][C18]。[N02]
- `code/task_D_continuation_v0_27`：顶层有 `DEPLOYED_FILES.json` 与 C、D、D_legacy、E、config、evidence、inputs 子目录 [C19]。查到的数据路径都是相对形式 `data/cache/<分片>/<REC>_….db`，在 `inputs/*/sample.json` 的 `member_path` 字段里 [C20]；没有绝对前缀。[N02]
- `runtime/task_D_dev_conversion_2026-10-23_v1`：按第 1 轮列出的文件名逐个打印了小文件（`lists/*.cbound.json` 除外）。冒烟第 1 次的 `logs/smoke.stderr.log`（10-23 16:29:45）是一段报错：地图根 `data/raw/nuplan/maps/extracted` 下缺 `nuplan-maps-v1.0.json` [C27][C28][C29]。这段报错经过 `build_converted_anchor(row, args.dbroot, args.map_root)` [C30]，但没有打印 dbroot 的值。冒烟第 2 次提交了 16 个场景 [C31][C32]。没有一个文件写出 dbroot 的值。[N02]
- 顺着报错我按确切路径读了转换入口 `code/task_C_cross_stage_ledger_v1_0/production_entry.py`：`--dbroot` 与 `--map-root` 都是必填的命令行参数，没有默认值 [C22][C23]，入口把这两个值原样交给适配器 [C24]；适配器把数据库路径拼成 `dbroot / member_path` [C25]。入口配置 `configs/task_C_cross_stage_ledger_v1_0/production.json` [C26] 里只有账本、预算与既有产物的路径，没有 dbroot。[N02]
- 结论：根目录是启动时在命令行传入的，三处配置与启动记录里都没有写下来。按补充“读不到路径就停下报告，不回到目录遍历” [C06]，第 2 项停下，计数没有做。[N02]

候选（来自停止报告 01，未判断哪个是根）：`data/raw/nuplan`、`extracted/nuplan-v1.1/trainval`、`data/extracted` [C05]。[N02]

可能读到这个值的来源（我的提议，待定）：[N02]

1. 10-23 启动 Task D 转换的那次运行的本机记录。当天的研究执行目录在 `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`，不在本件读取范围内，我没有打开。启动命令若被记下，`--dbroot` 就在里面。[N02]
2. 243 上 `runtime/cross_stage_scheduler_v1` 下按名字读调度器的日志。账本配置把它设为账本与套接字所在目录 [C26]；账本记的是预约与产物路径，我不确定会记启动参数。[N02]
3. 停止报告 01 里的另一种做法：只报各候选目录的 `.db` 总数，不判断哪个是根。[N02]

## 3 第 3 项：转换入口、版本与耗时

- 入口：`/mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_0/production_entry.py`，9620 字节，修改时间 2026-10-23 16:24:52 [C34]，SHA-256 见 [C35]（前 8 位 550cc8e0）。同目录的 `anchor_81_adapter.py`、`anchor_backward_velocity_adapter.py`、`cross_stage_ledger.py` 的 SHA-256 见 [C36][C37][C38]。四个文件的修改时间都早于 dev 转换开始的 16:35:45 [C43]；这说明之后没有改动过文件时间，不能证明字节与运行当时相同。[N03]
- 入口由谁调用：冒烟报错栈经过 `envs/convert_nuplan/src/nuplan-devkit` [C39]，所以冒烟用的是 `convert_nuplan` 环境。正式 dev 运行用的是同一入口、同一环境，这一点是推断：两者在同一运行目录，但正式运行没有留下报错栈或解释器记录。[N03]
- `convert_nuplan` 环境现在的读数：Python 3.9.23，numpy 1.23.4，解释器路径见 [C42] [C40][C41]。这是今天的读数，不是转换当时记下的版本。[N03]
- 耗时（停止报告 01 第 2.2 节，按文件修改时间推出，未重读那份控制台输出）：10-23 16:35:45 开始 [C43]，17:31:54 账本提交 2915 个场景 [C44]。推断转换约 54 min [C45]；按录制数比例推算留出转换约 90 min [C46]，推断，没考虑录制长短与机器负载差别。[N03]

## 4 第 1 项：243 的空间、CPU、系统（停止报告 01 已交，复述）

- 根分区可用 55G、已用 97% [C47]；`/home` 可用 665G [C48]；`/mnt/disk1` 可用 3.2T、已用 78% [C49]。[N01]
- CPU：AMD Ryzen 9 9950X 16-Core Processor [C50]，有 avx512 标志（如 `avx512_vbmi2`）[C51]。系统：Ubuntu 22.04.5 LTS，内核 6.8.0-138-generic [C52][C53]。[N01]

## 5 第 4 项：241（SSH #5890）

- `df -h /home`：可用 2.3T、已用 69% [C54]。[N01]
- CPU：Intel Core Ultra 7 270K Plus [C55]。`/proc/cpuinfo` 里没有 avx512 标志：标志段开头与结尾之间是空的 [C56]；numpy 运行时识别的 AVX512 特性为空表，AVX2 为真 [C59][C60]。系统：Ubuntu 22.04.5 LTS [C57]。[N01]
- CL133 环境：解释器 `/mnt/evo/.../envs/unitraj_cu128/bin/python` [C62]，numpy 2.2.6 [C58]。[N01]
- 与 CL133 记录逐项比对（`compare_241_r1_b.py`，读本机保存的控制台副本）：源码树 1473 个文件 [C61]、(SHA, 路径) 集合与 CL133 的 `src_sha256.txt` 相同，E 包、代码目录、输入与计划文件的摘要都与 CL133 计划和构建回执一致，numpy 版本与解释器路径一致；28 项，0 项不符 [C63]。[N01]
- 写入器没有运行；没有打开禁止的两个路径。[N01]

## 6 申报与工程记录

- **比对脚本的一次修正（核对纪律 v4 E，只涉及工具）**：第一次比对 `compare_241_r1.py` 报 1 项不符：`run_full_autobot_h5.py` 的本机对照副本写成“无副本” [C64]。原因是我的脚本只在 CL133 的 `tools/` 下找本机副本，而 CL133 把这个文件放在 `deploy/code/`。新文件 `compare_241_r1_b.py` 开头写明理由 [C66]，改动只是本机副本找不到时退到 `deploy/code/`，没有删项、没有改期望值；在同一份保存的输出上重跑一次，该项 PASS [C65]，全部 0 项不符 [C63]。没有重发 SSH。[N01]
- **第 4 轮脚本注释写错了编号**：注释说第 3 轮是 SSH #5865 [C73]，实际是 #5888 [C74]。注释不影响执行，脚本已运行，没有改。[N01]
- **按确切名字多读了范围外的文件**：补充点名的三处之外，我读了 `code/task_C_cross_stage_ledger_v1_0` 下的入口与 3 个模块、`configs/task_C_cross_stage_ledger_v1_0/production.json`，并以 `-I -B` 运行 `convert_nuplan` 解释器打印版本。名字取自冒烟报错栈与 CL82 报告第 3.1 节，没有目录遍历；都在访问块的 243 读取范围 `/mnt/disk1/thsxw` 之内。[N01]
- **第 3 轮打印了续跑输入里的分片与片段编号**：对续跑目录查字样时，`inputs/*/sample.json` 的 `member_path` 行被打印出来，录制名部分已遮成 `<REC>`，共 263 行 [C21][C20]。打印出的是分片名（`test`、`val`、`train_*`）和录制名后面的数字区间。我没有判断这些输入属于哪个集合；是否记账请把关方定。[N01]
- 本机检查了 `cl82_dev_v1_evidence` 与 `cl133_dev_to_241_and_783` 两个读取范围内的文件夹，查 dbroot 字样，没有命中。[N02]
- 每次 SSH 先执行 `nvidia-smi` 与 `free -g`：243 两轮 GPU 有别人的负载（85%、23%）[C67][C68]；241 见 [C76][C69]。服务器上没有写入，解释器以 `-I -B` 运行。[N01]
- SSH 记录的请求摘要等于本机脚本摘要：#5888 对第 3 轮、#5889 对第 4 轮、#5890 对 241 脚本 [C70][C71][C72]。三次 rc 都是 0。[N01]
- 没有用子代理或工作流。[N01]

## 7 前提文件节

底单由共用扫描脚本生成：`records\scan_session_02.txt`，覆盖从读补充起的 44 次工具调用 [C89]。之后写本报告、跑提交检查的调用不在其中。[N01]

| 行 | 标记 | 支撑 |
|---|---|---|
| 补充 01 与其回执 | 前提 | 第 0 节；若不同，第 0 节结论不成立 |
| 派发、停止报告 01 | 前提 | 第 2 节候选、第 3 节耗时、第 4 节读数的出处 |
| `cl133...\deploy\inputs\dev2915.cbound.json`（声明块引用的那一行） | 前提 | 第 0 节相对路径的写法 |
| `cl133...\evidence\step2\src_sha256.txt`、`E_sha256.txt`、`build_receipt.json`、`deploy\plan_cl133_b1.json`、`deploy\code\`、`tools\`、`deploy\inputs\` 下两份输入 | 前提 | 第 5 节比对的期望值；若不同，第 5 节 28 项结论不成立 |
| SSH #5888（`records\r3_243_console.txt`） | 前提 | 第 1、2、3 节 |
| SSH #5889（`records\r4_243_console.txt`） | 前提 | 第 1、2、3 节 |
| SSH #5890（`records\r1_241_console.txt`） | 前提 | 第 5 节 |
| `records\compare_241_r1_01.txt`、`_02.txt`，`records\scan_rec_tokens_01.txt`，`records\selftest_fm_local_01.txt` | 前提 | 第 1、5、6 节 |
| `cl82_dev_v1_evidence\` 文件名列表、`cl133_dev_to_241_and_783\` 的字样查找 | 背景 | 第 6 节，没有命中 [N02] |
| `ssh_log.py`、`scan_session.py`、提交检查工具 | 工具 | SSH 包装器、扫描、提交检查 |

应有却不存在：dev 转换启动命令行的记录（三处配置与运行目录里都没有）。[N02]

## 8 破坏性命令扫描

扫描标出 20 次调用 [C89]：写或改本任务 `scripts\` 下的新脚本（第 3、4 轮、本机演练、两版比对、事后检查），以及把输出重定向到本任务 `records\` 下的新文件。每个脚本的改动都在它第一次运行之前；已运行的脚本没有再改。没有删除，没有改动交付过的文件。[N01]

## 9 文件

- 脚本：`scripts\r3_243_entry_config.sh` [C77]，`scripts\r4_243_entry_root.sh` [C78]，`scripts\r1_241_env.sh` [C79]，`scripts\selftest_fm_local.sh` [C80]，`scripts\compare_241_r1.py` [C81]，`scripts\compare_241_r1_b.py` [C82]，`scripts\scan_rec_tokens.py` [C83]。[N01]
- 原始输出：`records\r3_243_console.txt` [C84]，`records\r4_243_console.txt` [C85]，`records\r1_241_console.txt` [C86]；SSH 记录 #5888、#5889、#5890 在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 检查输出：`records\compare_241_r1_01.txt` [C87]，`records\compare_241_r1_02.txt` [C88]，`records\scan_rec_tokens_01.txt` [C90]，`records\selftest_fm_local_01.txt` [C91]，`records\scan_session_02.txt` [C89]。[N01]

本报告交付后停下，等把关方对第 2 项来源的决定。[N01]

SUPERSEDED-OK compare_241_r1.py 有意绑定第一版，它是第 6 节申报的那次不符的出处；结论以 compare_241_r1_b.py 为准

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C02 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_01_CL968_H5_PRECHECK.txt | 2 | contains "draft sha256 after fill: eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a"
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_SUPPLEMENT_01_CL968_H5_PRECHECK.txt | 18 | contains "RESULT: PASS"
C04 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C05 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 0f70dda437aa06ca0e54fb1e0ae4284c2fd82543f1c5728878484c518dbf0bf4
C06 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 16 | contains "读不到路径就停下报告，不回到目录遍历"
C07 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 22 | contains "过滤规则在发送前写进脚本并记摘要"
C08 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 18 | contains "照原样发送一次"
C09 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 10 | contains "任何会话都不再打开该文件第 317 至 361 行"
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r3_243_entry_config.sh | 17 | contains "fm() { awk"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 5 | contains "SELFTEST PASS"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 5 | contains "SELFTEST PASS"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\selftest_fm_local_01.txt | 1 | contains "PASS masked_one"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_01.txt | 8 | contains "files: 6, failures: 0"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 849 | contains "reconcile_dev.py"
C16 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 850 | contains "run_e_native_h5.py"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 856 | contains "root / interpreter strings in text files"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 857 | contains "masked recording ids on 0 lines"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 864 | contains "DEPLOYED_FILES.json"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 912 | contains "data/cache/test/<REC>_02323_03371.db"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 1438 | contains "masked recording ids on 263 lines"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 44 | contains "--dbroot"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 45 | contains "--map-root"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 27 | contains "build_converted_anchor(row, args.dbroot, args.map_root)"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 53 | contains "database = (dbroot / str(row["
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 60 | contains "1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 769 | contains "logs/smoke.stderr.log"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 770 | contains "mtime 2026-10-23 16:29:45"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 775 | contains "data/raw/nuplan/maps/extracted/nuplan-maps-v1.0.json"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 785 | contains "build_converted_anchor(row, args.dbroot, args.map_root)"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 813 | contains ": 16,"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 814 | contains "COMMITTED"
C33 | line | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 16 | contains "data/cache/train_vegas_1/"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 15 | contains "9620 bytes, mtime 2026-10-23 16:24:52.791093821 +0800"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 16 | contains "550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae  /mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_0/production_entry.py"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 18 | contains "96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 20 | contains "d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 22 | contains "cc45a2fabbe64d5b75591f48ce15223c713afad71480ad7f21b28a233d23da25"
C39 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 773 | contains "envs/convert_nuplan/src/nuplan-devkit"
C40 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 144 | contains "python 3.9.23"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 146 | contains "numpy 1.23.4"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 145 | contains "executable /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python"
C43 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 45 | contains "16:35:45 写入"
C44 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 47 | contains "COMMITTED、2915 个场景"
C45 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 49 | contains "转换约 54 min"
C46 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\STOP_CL968_H5PRE_01.md | 50 | contains "约 90 min"
C47 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 34 | contains "55G  97% /"
C48 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 39 | contains "665G  82% /home"
C49 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 40 | contains "3.2T  78% /mnt/disk1"
C50 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 53 | contains "AMD Ryzen 9 9950X 16-Core Processor"
C51 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 58 | contains "avx512_vbmi2"
C52 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 60 | contains "Ubuntu 22.04.5 LTS"
C53 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 62 | contains "Linux 6.8.0-138-generic"
C54 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 40 | contains "2.3T  69% /home"
C55 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 45 | contains "Intel(R) Core(TM) Ultra 7 270K Plus"
C56 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 50 | contains "[end flags]"
C57 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 52 | contains "Ubuntu 22.04.5 LTS"
C58 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 1623 | contains "numpy 2.2.6"
C59 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 1625 | contains "AVX512 true: []"
C60 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 1626 | contains "AVX2: True"
C61 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 143 | contains "all files: 1473"
C62 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 1622 | contains "executable /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C63 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\compare_241_r1_02.txt | 29 | contains "items: 28, failures: 0"
C64 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\compare_241_r1_01.txt | 22 | contains "FAIL code run_full_autobot_h5.py vs local tools copy"
C65 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\compare_241_r1_02.txt | 22 | contains "PASS code run_full_autobot_h5.py vs local copy"
C66 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\compare_241_r1_b.py | 1 | contains "Revision b of compare_241_r1.py"
C67 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 9 | contains "16318 MiB, 32607 MiB, 85 %"
C68 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 9 | contains "16100 MiB, 32607 MiB, 23 %"
C69 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 36 | contains "Mem:             125"
C70 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5888_10.4.42.243\meta.json | 5 | contains "9c14577125fcc14ecaa312d206939275761fbe8922f25167a515e9affdadee44"
C71 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5889_10.4.42.243\meta.json | 5 | contains "35d36b9df5ef2cdf7b02b76727baf1ee0996662f24bae7ac8f5fe8ac0c9ebc70"
C72 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5890_10.4.42.241\meta.json | 5 | contains "83556e278af9b8edd49343bdb93507262f821bc11b4d070562bd29ed5944edce"
C73 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r4_243_entry_root.sh | 3 | contains "ssh_log #5865"
C74 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 1441 | contains "#5888 host=10.4.42.243 rc=0"
C75 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r1_241_env.sh | 10 | contains "hidden by name filter"
C76 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 4 | contains "== nvidia-smi"
C77 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r3_243_entry_config.sh | 9c14577125fcc14ecaa312d206939275761fbe8922f25167a515e9affdadee44
C78 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r4_243_entry_root.sh | 35d36b9df5ef2cdf7b02b76727baf1ee0996662f24bae7ac8f5fe8ac0c9ebc70
C79 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r1_241_env.sh | 83556e278af9b8edd49343bdb93507262f821bc11b4d070562bd29ed5944edce
C80 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\selftest_fm_local.sh | 907aeb41fa32c7f5de8ac409e1fca74cbb1723df359f79162668f7f20dbc1567
C81 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\compare_241_r1.py | e4e3046f611ab69ddd67199bf8daf3d563c4e25d32aceab836b51ef29fc0c9a9
C82 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\compare_241_r1_b.py | 2d60faeeafcae58763ea45367ac32ef61d7b1294169739e1e9d1bc92ec719bac
C83 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\scan_rec_tokens.py | cba6f004d4eb396e5c03eed3ee18073e00af52d074353fd96fb2672bec205173
C84 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r3_243_console.txt | 3d4efee0adee7b57a38db3fa83423c59f09f726cea9a30e96cb4110977c59b74
C85 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r4_243_console.txt | 45c433bbb5afe19e402e86f6c96ed5b7580550bfaf5092915bee6c0979f7dff7
C86 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_241_console.txt | 9c0742422d4eb80965ec50d4d3e81360b13839f4f9278e8cbd7b19462d450f73
C87 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\compare_241_r1_01.txt | a60bb3560b0759d36acc9c0ef9a248511824a364606f58a3e65f9cf7948b152e
C88 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\compare_241_r1_02.txt | f81dbc6134b465f227504202dc4e05e7268a13cbfb4235863ece4f7791f336a0
C89 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_02.txt | fd188957b0127f1f2d22b652bbea58e08e6cab0a5a08587c7b6ddb2b06046c4a
C90 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_rec_tokens_01.txt | 8a886b3c3d92b32989614caa819de568ed3541f81dd6e88c34586ff2601ca0dc
C91 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\selftest_fm_local_01.txt | ef92fe3e89ad2cfb4f196b38752be78d77e84c74e5e9679e3316a0b7b2a483a9
N01 | nocode | 执行方的读数出处、申报与工作记录；不是对代码行为的断言
N02 | nocode | 第 2 项查过的位置、未找到的结论与执行方提议的来源；不是对代码行为的断言
N03 | nocode | 由文件修改时间、报错栈与录制数比例推出的结论，标为推断
```
