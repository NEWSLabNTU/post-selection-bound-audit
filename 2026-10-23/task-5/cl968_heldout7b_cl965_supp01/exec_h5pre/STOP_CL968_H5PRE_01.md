# 停止报告 01（CL968 留出 H5 前提只读检查）：第 2 轮在 243 上列出了按录制命名的目录，停下请示

Tier 1 - 写错的代价是把关方按不全的读数排工作，或留出线上一次录制名列出未被申报；恢复途径是按本文所列 SSH 记录与原始输出重核，未做的项按把关方的决定补读。
Action: none
写于 2026-12-05 16:43，执行会话「留出H5前提」。派发 `DISPATCH_CL968_H5_HOST_PRECHECK.md` [C01]。交给「留出线7b」把关。[N01]

## 0 第 0 步

- 派发旁的 `CLAIMS_DISPATCH_CL968_H5_HOST_PRECHECK_2.txt` 最后一行是 `RESULT: PASS`，其中记录的填时后摘要等于我收到的派发摘要 [C02][C01]。同目录另一份较早的回执 `CLAIMS_DISPATCH_CL968_H5_HOST_PRECHECK.txt` 记的是另一份字节，结论是 REFUSE（等级低于 run 的下限）[C03]；以带 `_2` 的这份为准。[N01]
- 审查方的理由：派发第 0 节说 dev 场景在 243 转换、现行 dev H5 在 241 写成。我读到的 243 记录与此一致：dev 转换的运行目录在 243 的 `runtime/task_D_dev_conversion_2026-10-23_v1`，产物写在 243 的 `data/scenarionet/task_D_dev_anchors_2026-10-23_v1` [C10][C11]。没有发现与理由矛盾的文件或输出。[N01]
- 派发列的是要读的项目，没有列验收性质，所以本次没有验收计划；只读脚本的摘要在第 6 节。[N01]

## 1 停下的原因（核对纪律 v4 A 第 1 类：触及派发写明的科学约束）

- 派发第 2 节第 1 条写“不按录制逐个列名” [C04]。[N01]
- 第 2 轮脚本 `r2_243_conversion.sh` 为找 nuPlan 原始数据根目录，对五个候选目录各做了“只列目录、深度 4”的 find [C05]。名字过滤只挡含受保护词的名字。[N01]
- 其中 `data/cache` 下面是一个 10-22 的试跑缓存 `gate_s_pilot_v0_1/published`，它按录制建子目录。输出因此列出了 20 个形如“日期时间_车号”的录制名，每个带 `control`、`scenarios` 两个子目录，见 SSH 记录 #5864 的 stdout，本机副本 `records\r2_243_console.txt` 第 317 至 361 行 [C06][C07]。[N01]
- 我没有打开这些目录里的任何文件，没有拿这些名字去对任何清单，也没有推断它们属于哪个集合。本报告不转抄这些名字。原始输出原样保留，未删除、未改动。[N01]
- 这些名字是否属于留出录制，我不知道，也不去查。是否算触及约束、要不要记账，请把关方定。[N01]
- 原因：我用目录遍历去找原始数据根，而没有先从转换记录里读出根目录的路径；名字过滤没有考虑按录制命名的目录。[N01]

同类情况一并申报（dev 集，非留出）：[N01]

- 本机读 `cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json` 开头 3000 个字符时，看到了 1 个 dev 录制名及其 3 个锚点 [C08]。[N01]
- 第 1 轮打印 dev 场景清单结构时，打印了清单第 1 行（同一个 dev 录制）[C09]。[N01]

被名字过滤挡下、没有打印的条目：`unitraj_av2_v1` 根目录 2 个 [C12]，`data/extracted` 下 19 个 [C13]，`extracted` 下 2 个 [C14]。[N01]

## 2 停下之前已得的读数（服务器读数，观察时间见各行；243 的时钟比本机慢约 3 min）

243 时钟 16:35:51 [C15]，同一次调用本机包装器记的开始时刻是 16:39:02 [C16]。[N01]

### 2.1 第 1 项：243 的空间、CPU、系统（SSH #5863）

- `nvidia-smi`：RTX 5090，显存占用 14992MiB / 32607MiB，有 CarlaUE4 与 deepsight243 的进程 [C17]。`free -g`：总 60，可用 47 [C18]。[N01]
- `df -h` 全部挂载点见 `records\r1_243_console.txt` 第 32 至 48 行 [C19]。要点：根分区可用 55G、已用 97% [C20]；`/home` 可用 665G [C21]；`/mnt/disk1` 可用 3.2T、已用 78% [C22]。[N01]
- CPU：AMD Ryzen 9 9950X 16-Core Processor，32 个逻辑核 [C23]。有 avx512：`avx512f`、`avx512_vbmi2` 等 13 个标志 [C24]。[N01]
- 系统：Ubuntu 22.04.5 LTS，内核 6.8.0-138-generic [C25][C26]。[N01]
- 243 绑定环境（v4 配置的 `python`）：Python 3.10.22，numpy 2.2.6，h5py 3.16.0；numpy 运行时识别到 AVX512F 等特性 [C27][C28]。[N01]

### 2.2 第 3 项：dev 场景在 243 上的转换耗时（SSH #5864）

- 运行记录在 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_dev_conversion_2026-10-23_v1`。任务 `task-d-dev2915-v1` [C29]。[N01]
- 没有找到写明开始、结束时刻的日志行。下面的时刻都是文件修改时间（2026-10-23，+0800），据此推出的时长是推断：[N03]
  - 开始：`dev.pid` 16:35:45 写入，进程号 4092049 [C30][C31]；
  - 场景产物写完：`production_manifest.json` 17:29:57 [C32]；
  - 账本提交：`logs/dev.stdout.log` 17:31:54，内容为 COMMITTED、2915 个场景 [C33][C34]；
  - 事后对账：`reports/dev_final_reconciliation.json` 17:43:23，PASS，146 段录制、2915 行 [C35][C36][C37]。
- 推断：转换约 54 min（开始到产物写完），到账本提交约 56 min。stderr 有 61 行同一种非致命的 Route correction 错误 [C38]。[N03]
- 按录制数 243/146 比例推算留出转换约 90 min（推断，没考虑录制长短与机器负载差别；当时 GPU 上的其他进程情况未查）。[N03]
- 转换脚本的路径与 SHA-256：**未找到**。`code/task_D_dev_conversion_2026-10-23_v1` 里只有清单生成与校验脚本 6 个，没有转换入口 [C39]。真正的转换入口可能在 `code/task_D_dev_runner_v1_0` 或 `code/task_D_continuation_v0_27`，未查。[N02]
- 转换所用环境的 Python 与 numpy 版本：**未确定**（入口未找到）。上面 2.1 的版本是 243 绑定环境现在的读数，不是转换当时的记录。[N02]

### 2.3 第 2 项：原始数据根目录（部分）

- dev 锚点清单里每段录制的来源写作相对路径 `data/cache/<分片>/<日志>.db` [C40]。[N02]
- 候选目录：`data/raw/nuplan`（含 `zips`、`maps`、`mini`、`manifest`）[C41]，`extracted/nuplan-v1.1/trainval`（另有 2 个被过滤的条目）[C42][C14]，`data/extracted`（19 个条目全部被过滤）[C13]。[N02]
- 哪一个是 dev 转换的根目录：**未确定**。计数没有做。[N02]

### 2.4 第 4 项：241，未做

- 脚本 `r1_241_env.sh` 已写好、摘要已记，没有发送 [C43]。[N01]
- 它会运行 CL133 用的解释器打印版本；该解释器在 `/mnt/evo/.../env` 下，不在派发访问块点名的 241 路径 `/home/thsxw/cl133` 之内。派发第 1 节第 4 项点名要核“CL133 写入时用的环境”，我读作授权这一项；请一并确认。[N02]

## 3 请把关方决定

我的决定（待确认）：[N02]

1. 第 2 项改为先从转换入口的配置读出根目录路径：按名字读 `code/task_D_dev_runner_v1_0` 与 `code/task_D_continuation_v0_27` 里的配置与启动记录，不再做目录遍历。找到根目录后对它做计数：各一级子目录的文件个数、`.db` 总个数；一级子目录名若形如录制名或含受保护词，只计数、不打印名字。[N02]
2. 第 3 项的转换入口路径、SHA 与环境版本，随第 1 条一起从入口配置读出。[N02]
3. 第 4 项照原脚本发送一次。[N02]

主要风险：转换入口的配置若是在运行时拼出根目录（不写在文件里），第 1 条读不到路径；那时我停下报告，不回到目录遍历。[N02]

另一种做法：第 2 项只报候选目录的总文件数与 `.db` 总数，不判断哪个是 dev 的根目录。[N02]

## 4 前提文件节

底单由共用扫描脚本生成：`records\scan_session_01.txt`，覆盖本会话从收到派发起到 16:41 的 53 次工具调用 [C44]。之后写本报告、跑提交检查的调用不在其中。[N01]

| 行 | 标记 | 支撑 |
|---|---|---|
| 派发 `DISPATCH_CL968_H5_HOST_PRECHECK.md` 及两份回执 | 前提 | 第 0 节；若不同，第 0 节结论不成立 |
| `NOTE_02_CL968_H5_HOST_PREMISE.md`、`COORD_REPLY_2026-12-05_1623.txt` | 背景 | 派发的来由 |
| `HANDOFF_CL962_HELDOUT_7B_LINE.md` 第 1 节 | 前提 | 受保护名字的规则，即名字过滤的依据 |
| `DISPATCH_CHECK_DISCIPLINE_v4.md` | 前提 | 第 1 节停下的类别 |
| `REPORT_CL133.md`、`STEP1_TRANSFER.md`、`CL82_REPORT.md` | 前提 | 第 2.2、2.3 节的路径来源（dev 场景目录、v4 配置与清单路径） |
| `cl133...\deploy\inputs\dev2915.cbound.json`（开头 3000 字符） | 前提 | 第 2.3 节第 1 条 |
| `cl133...\deploy\plan_cl133_b1.json`、`stage_b_build.sh`、`stage_a2_import.sh`、`evidence\step2\E_sha256.txt`、`build_receipt.json`、`src_sha256.txt` | 前提 | 第 2.4 节脚本的比较对象（未发送） |
| `ssh_log.py` | 工具 | SSH 包装器 |
| `ENVIRONMENT.md`、两份审查工具 README、`scan_session.py` | 工具 | 提交检查与扫描 |
| SSH #5863（stdout 与 `records\r1_243_console.txt` 同内容） | 前提 | 第 2.1、2.2、2.3 节 |
| SSH #5864（stdout 与 `records\r2_243_console.txt` 同内容） | 前提 | 第 1、2.2、2.3 节 |
| 记忆文件 15 个（`memory\*.md`） | 工具 | 本会话的工作约定 |

应有却不存在：dev 转换的开始、结束时刻日志行（`logs/dev.stdout.log`、`logs/dev.stderr.log` 里都没有）[C33][C38]。[N02]

## 5 破坏性命令扫描与工程记录

- 扫描标出 5 次调用：3 次是写本任务的新脚本，2 次是把 SSH 控制台输出重定向到本任务 `records\` 下的新文件 [C44]。扫描把读记忆文件的那次调用也列成 SSH 调用，因为文件名里有 ssh 字样，实际没有连接。[N01]
- 服务器上没有写入：两轮脚本只读、只输出到 stdout，解释器以 `-I -B` 运行。[N01]
- 每次 SSH 先执行 `nvidia-smi` 与 `free -g` [C17][C18]。[N01]
- SSH 记录的请求摘要等于本机脚本摘要：#5863 对 `r1_243_discover.sh`，#5864 对 `r2_243_conversion.sh` [C45][C46]。[N01]
- 没有用子代理或工作流。[N01]

## 6 文件

- 脚本：`scripts\r1_243_discover.sh` [C47]，`scripts\r2_243_conversion.sh` [C48]，`scripts\r1_241_env.sh`（未发送）[C43]。[N01]
- 原始输出：`records\r1_243_console.txt` [C49]，`records\r2_243_console.txt` [C50]；SSH 记录 #5863、#5864 在 `cl131_post_seed2_tools\phase_b\ssh_log\`。[N01]
- 扫描：`records\scan_session_01.txt` [C44]。[N01]

本报告交付后停下，等把关方的决定。[N01]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C02 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_DISPATCH_CL968_H5_HOST_PRECHECK_2.txt | 2 | contains "draft sha256 after fill: 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a"
C03 | line | T5\cl968_heldout7b_cl965_supp01\CLAIMS_DISPATCH_CL968_H5_HOST_PRECHECK.txt | 20 | contains "tier 0 below minimum 1 for action 'run'"
C04 | line | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 20 | contains "不按录制逐个列名"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh | 35 | contains "-maxdepth 4 -type d"
C06 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 316 | contains "data/cache/gate_s_pilot_v0_1/published"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 361 | contains "/scenarios"
C08 | line | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 17 | contains "recording_id"
C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 725 | contains "recording_id = "
C10 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 101 | contains "data/scenarionet/task_D_dev_anchors_2026-10-23_v1"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 10 | contains "runtime/task_D_dev_conversion_2026-10-23_v1/dev.pid"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 99 | contains "[hidden by name filter: 2]"
C13 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 305 | contains "[hidden by name filter: 19]"
C14 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 311 | contains "[hidden by name filter: 2]"
C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 3 | contains "2026-12-05 16:35:51 +0800"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5863_10.4.42.243\meta.json | 4 | contains "2026-12-05T16:39:02+08:00"
C17 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 14 | contains "14992MiB /  32607MiB"
C18 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 29 | contains "Mem:              60          12          12           0          35          47"
C19 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 32 | contains "Filesystem      Size  Used Avail Use% Mounted on"
C20 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 34 | contains "55G  97% /"
C21 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 39 | contains "665G  82% /home"
C22 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 40 | contains "3.2T  78% /mnt/disk1"
C23 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 53 | contains "AMD Ryzen 9 9950X 16-Core Processor"
C24 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 58 | contains "avx512_vbmi2"
C25 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 60 | contains "Ubuntu 22.04.5 LTS"
C26 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 62 | contains "Linux 6.8.0-138-generic"
C27 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 733 | contains "numpy 2.2.6"
C28 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 731 | contains "python 3.10.22"
C29 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 37 | contains "task-d-dev2915-v1"
C30 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 11 | contains "mtime 2026-10-23 16:35:45.859105168 +0800"
C31 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 13 | contains "4092049"
C32 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 285 | contains "685 2026-10-23 17:29:57.124161659 +0800"
C33 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 96 | contains "375 bytes, mtime 2026-10-23 17:31:54.829163704 +0800"
C34 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 103 | contains "2915,"
C35 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 176 | contains "mtime 2026-10-23 17:43:23.697175673 +0800"
C36 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 233 | contains "PASS"
C37 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 227 | contains "146,"
C38 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 243 | contains ": 61"
C39 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 267 | contains "./validate_c_smoke_v0_2.py"
C40 | line | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 16 | contains "data/cache/train_vegas_1/"
C41 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 300 | contains "data/raw/nuplan/zips"
C42 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 310 | contains "extracted/nuplan-v1.1/trainval"
C43 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r1_241_env.sh | 83556e278af9b8edd49343bdb93507262f821bc11b4d070562bd29ed5944edce
C44 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\scan_session_01.txt | 682937cece8636d624f8a0f9a1e64063c6c0b4ac75a47bf79fb6a741c7f874a8
C45 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5863_10.4.42.243\meta.json | 5 | contains "a2ea5c7aea24ce7cdabcab0d2306a44561dd446736b3dc6dd3b8b11af3e3c895"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5864_10.4.42.243\meta.json | 5 | contains "0e830afa785a1198c79886a0bf69eac0bd80fbc4600320d2faaa47d7e2d049cd"
C47 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r1_243_discover.sh | a2ea5c7aea24ce7cdabcab0d2306a44561dd446736b3dc6dd3b8b11af3e3c895
C48 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\r2_243_conversion.sh | 0e830afa785a1198c79886a0bf69eac0bd80fbc4600320d2faaa47d7e2d049cd
C49 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r1_243_console.txt | 51685bc3f155d88170bf9cbcddbdac54776bcf22f6082e600eddeaf4b6a93470
C50 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r2_243_console.txt | 5516525ec6624ff7014f6eecf05942df607a88b760b16a9b0dd9766432d22f3f
N01 | nocode | 执行方的停止经过、读数出处与工作记录；不是对代码行为的断言
N02 | nocode | 未确定项、查过的位置与执行方待确认的做法；不是对代码行为的断言
N03 | nocode | 由文件修改时间与录制数比例推出的时长，标为推断
```
