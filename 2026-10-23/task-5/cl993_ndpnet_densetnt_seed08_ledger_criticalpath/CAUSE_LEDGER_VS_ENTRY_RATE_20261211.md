# 主账本实测与入口外推的工时差：原因核查（只读）、对噪声工时的含义、133 盘位腾挪方案

Tier 1 - 若写错，噪声工时会按错的速度排，代价是 133 的卡天或排不进 12-29；改正靠重算。本线不读任何标签。
Action: none
Inputs: 统筹 12-11 的消息 [C01][C02]；两个入口的代码（本地副本，与 133 上跑过的是同一字节）；PC 上已存的 133 读数（dense07_concurrency\records\server_*.txt）、首小时取回的 timing.jsonl 与 samples.txt、窗口表 windows.jsonl、12-05 的 133 盘位调查。写本文件时没有访问任何服务器，服务器写入次数为零。下游：统筹定噪声工时按哪个数算；腾挪要另行放行，删本地文件要负责人签字。

2026-12-11 16:04，NDPNet/DenseTNT 执行会话写。时间为 UTC+08。

## 0 结论

1. 查到：不是代码差。两个入口每次前向做的事相同，线程、环境变量、梯度模式、源码目录、numpy 目录、设备都一样（第 1 节逐项列文件和行号）。每动作的差别都是小的固定开销：主账本每个动作重建一次 tracks 字典（predict_ledger_133.py 第 97 行 [C33]），写的行带 60 步轨迹（第 109 行 [C107]）；入口每窗建一次 tracks（n0_ledger.py 第 128 行 [C30]），每动作多一次零位移的 apply/restore（第 155、182 行 [C108][C109]）。这些都未单独实测；固定开销不会让同一个程序的速度随时间变。
2. 查到：不是窗口构成。用首小时 95 窗的分层耗时去预测主账本每一段实际跑过的那些窗口，预测的每次前向是 9.49–10.31 ms，各段几乎一样；实测是 12.50–53.74 ms（第 2 节）。
3. 查到：同一程序在同一张卡上，速度随时间变，倍数不固定。06 主账本前 1,191 窗 50.08 ms/次 [C49]，后 4,649 窗 14.25 ms/次 [C51]；07 主账本第 4–393 窗 16.79 ms/次 [C54]，第 394–3,513 窗 33.30 ms/次 [C55]。实测比预测，按段从 1.48 倍到 5.27 倍 [C51][C49]；全程 06 是 2.322 倍 [C52]，07 是 3.226 倍 [C58]。
4. 推断，未用对照实测证实：慢的段与他人在同一张卡上的计算同时出现。06 慢段的两次读数，卡上都有他人进程 3314439 占 26,206 MiB、sm 63–91% [C59][C60]；07 慢段两端的读数，卡上都有一对他人进程，各占约 6.4–8.6 GB，sm 最高 71–76% [C62][C63][C64]。首小时 164 次采样里 156 次卡上只有 N0 自己；他人进程只出现在开头 8 次采样（约 80 秒，其中 6 次与 N0 同在卡上）[C65][C66]。读数只是段两端的点，段内是否一直有人用卡不知道；也没有在同一时刻做过有无共卡的对照。
5. 查不到：06 后 4,649 窗（段内没有读数）仍比首小时慢 1.48 倍 [C51]；07 第 4–393 窗慢 1.77 倍，段首卡上没有他人，段尾有 [C61][C62][C54]。这部分是否也来自共卡，现有记录分不出，缺段内的共卡记录。133 的核数本线记录目录里没有。
6. 噪声工时按哪个算：入口外推（三颗方案 A 含 O 153.9 h [C69]）是卡上没有别人时的速度；133 的卡与他人共用，主账本实测是共卡下的速度。建议按主账本全程倍数排：三颗方案 A 含 O 357.3–496.4 h [C71][C72]。12-11 15:56 到 12-29 00:00 还有 416.1 h [C74][C75]，上端排不进。只有整段独占一张卡时，才可按入口的数算。改不改用别的卡由统筹定（第 4 节）。

## 1 代码对照：两个入口每次前向做的事

133 上跑的就是下面读的这两个文件：06、07 账本的元数据各自记下写入程序 adapter_sha256 = 68cce20c… [C05][C06]，与本地副本相同 [C03]；首小时回执记下 n0_sha256 = dac5ce25… [C07]，与本地副本相同 [C04]。

| 项 | 主账本 predict_ledger_133.py | 入口 r1 n0_ledger.py（首小时跑的） |
|---|---|---|
| torch 线程 | 第 25 行 set_num_threads(1) [C08] | 第 317 行同 [C09] |
| BLAS 线程环境变量 | run_ledger_133.sh 设 OMP、OPENBLAS、MKL 为 1；该脚本由 adapt.sh 第 11–22 行写出（第 19 行 [C10]），这段文本的 SHA 与 133 清单里 entry/run_ledger_133.sh 的 SHA 相同 [C11][C12] | first_hour_job_r2.sh 第 35 行同设 [C13]；133 上的作业脚本与本地同字节 [C14][C15] |
| numpy 目录 | 07 发起脚本 launch07.sh 第 3 行 PYTHONPATH=runtime/dense06_np1264 [C16]，发起记录里的脚本 SHA 与本地相同 [C17][C18] | first_hour_job_r2.sh 第 50 行同 [C19] |
| 源码目录 | 第 10、43 行 sources/densetnt/formal [C20][C21] | 第 32、99 行同 [C22][C23] |
| 梯度 | 第 65 行 inference_mode [C24] | 第 350 行同 [C25] |
| 设备 | cuda:0（launch07.sh 第 13 行，adapt.sh 第 21 行）[C26][C27] | cuda:0（first_hour_job_r2.sh 第 53 行）[C28] |
| 窗口表 | 第 24 行断言 SHA 7ebad77d… [C43] | 第 37 行同值 [C67] |
| 每窗解析 | 第 76 行 FromString + roadgraph [C29] | 第 127–128 行同，另建 tracks 字典 [C30] |
| 每动作输入 | 第 95 行 vector_input(scene, roster, 20, 60, dargs, False, worldmap) [C31] | 第 167 行同参数 [C32] |
| 每动作 tracks 字典 | 第 97 行每动作重建 [C33] | 每窗一次（第 128 行）[C30] |
| 模型调用 | 第 106 行 model([item], device) [C34] | 第 186 行同 [C35] |

另两项旁证：

- 入口的数不是靠同一窗跑三遍摊薄出来的。首小时三个臂按窗轮转，排第一、二、三个跑的每次前向分别是 9.59、9.42、9.37 ms [C36][C37][C38]。
- CPU 时间分不出原因。主账本写入进程在每个读数时都占约 1 个核，CPU 毫秒与墙钟毫秒几乎相等（07 第 394–3,513 窗 33.24 对 33.30 ms/行 [C39]）；首小时 9.45 对 9.59 ms/次，0.985 个核 [C40]。CUDA 等 GPU 时默认在 CPU 上自旋（推断，未在 133 上查），所以 CPU 时间说明不了是算得慢还是在等卡。这同时说明读数时写入进程没有被其他 CPU 任务抢走核：06 慢段 load 39 时仍是 1.001 个核 [C41]。

## 2 窗口构成检验

方法：窗口表 windows.jsonl（5,858 窗，SHA 7ebad77d… [C42]）。每个读数的已提交行数都等于按表序前 k 窗的动作数之和，10 个点全对上 [C44]，所以每段跑的是哪些窗是确定的。预测秒数 = 首小时 main_0 在该窗所在 L 层的每次前向耗时 × 该窗动作数 + 该层每窗准备时间（同估算器 r2 的规则）。旁证：用 tracks、map_features、roster 拟合的逐窗模型，加权 R² 0.342 [C45]。

| 账本 | 窗 | 前向数 | 实测 ms/次 | 预测 ms/次（分层） | 实测/预测 | 来源 |
|---|---|---:|---:|---:|---:|---|
| 06 | 1–1,191 | 731,270 | 50.08 | 9.50 | 5.27 | [C49] |
| 06 | 1,192–1,209 | 7,742 | 53.74 | 9.49 | 5.67 | [C50] |
| 06 | 1,210–5,858 | 2,560,242 | 14.25 | 9.62 | 1.48 | [C51] |
| 06 | 全程 | 3,299,254 | 20.423 h | 8.794 h | 2.322 | [C52] |
| 07 | 1–3 | 1,040 | 12.50 | 10.31 | 1.21 | [C53] |
| 07 | 4–393 | 235,199 | 16.79 | 9.51 | 1.77 | [C54] |
| 07 | 394–3,513 | 1,811,160 | 33.30 | 9.56 | 3.48 | [C55] |
| 07 | 3,514–4,114 | 319,558 | 30.93 | 9.70 | 3.19 | [C56] |
| 07 | 4,115–5,858 | 932,297 | 30.02 | 9.66 | 3.11 | [C57] |
| 07 | 全程 | 3,299,254 | 28.372 h | 8.794 h | 3.226 | [C58] |

- 预测的每次前向各段只差几个百分点，实测差到 3.6 倍以上，所以窗口构成解释不了。
- 抽样确有偏：L 61–120 层与 L ≥ 121 层抽到的窗地图要素偏少（179.2 对 268.7 [C46]，86.8 对 198.0 [C47]）。但计入地图要素的逐窗模型预测全表 8.904 h，只比分层的 8.794 h 多 1.3% [C48]，解释不了 2.3–3.2 倍。

## 3 读数时刻卡上的他人进程

都是 133 上同一张卡（GPU-d009f623…）；首小时作业用的也是这张卡 [C76]。

| 读数 | 所在段 | load（1 分钟） | 卡上他人进程（pid:MiB） | 他人 sm% 最高 | 来源 |
|---|---|---:|---|---:|---|
| 12-07 01:08 | 06 第 1–1,191 窗（50.08 ms/次） | 39.04 | 3314439:26206 | 91 | [C59] |
| 12-07 01:13 | 06 第 1,192–1,209 窗（53.74 ms/次） | 20.10 | 3314439:26206 | 63 | [C60] |
| 12-07 21:15 | 07 段首（12.50 ms/次） | 0.39 | 无 | — | [C61] |
| 12-07 22:20 | 07 第 4–393 窗末（16.79 ms/次） | 3.17 | 3222117:7886, 3222366:8582 | 76 | [C62] |
| 12-08 15:04 | 07 第 394–3,513 窗末（33.30 ms/次） | 3.15 | 1623746:6398, 1623993:8582 | 71 | [C63] |
| 12-08 17:50 | 07 第 3,514–4,114 窗末（30.93 ms/次） | 3.03 | 1734811:7934, 1735074:8430 | 0（该刻） | [C64] |
| 首小时 12-09 01:38–02:05 | 9.59 ms/次 | 1.00–3.11 | 只在开头 8 次采样有 1955709（teacup1117 的 CarlaUE4）、1956027；其余 156 次没有 | — | [C65][C66][C40] |

## 4 对噪声工时的含义

| 按什么速度 | 每颗方案 A 含 O | 三颗 | 来源 |
|---|---:|---:|---|
| 入口（卡上没有别人） | 51.3 h | 153.9 h | [C69] |
| 最快的长段 1.48 倍 | 75.9 h | 227.7 h | [C70] |
| 06 全程 2.322 倍 | 119.1 h | 357.3 h | [C71] |
| 07 全程 3.226 倍 | 165.5 h | 496.4 h | [C72] |
| 最慢的长段 5.27 倍 | 270.3 h | 810.9 h | [C73] |

- 12-11 15:56 到 12-29 00:00 有 416.1 h [C74][C75]。
- 建议排期用 2.322–3.226 倍（三颗 357.3–496.4 h）。入口的数只在整段独占一张卡时成立，在 133 上做不到保证，因为他人的任务不归本线管。
- 不加卡时的办法：噪声跑时照首小时的样子每 10 秒记一次卡上进程（samples.txt），入口本身每窗记完成时刻（n0_ledger.py 第 397–398 行 [C68]）。这样正式跑自己就能给出有无共卡时的每次前向耗时，可以证实或推翻第 0 节第 4 条。不多占卡时。

## 5 133 盘位腾挪：目标盘方案

现状：

| 卷 | 读数 | 判断 |
|---|---|---|
| /mnt/p5plus（工作盘，ext4 NVMe） | 12-11 15:11 可用 107,672,694,784 B [C77][C78]；06、07 两个已关闭账本共 58,033,602,014 B [C79][C80][C81] | 两个账本移走后可用 165.71 GB [C82] |
| 133 项目 NAS：/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203（下称 L） | 12-05 01:37 未挂载 [C95]；之后用户确认已挂载、归档可读 [C89]。12-05 盘位方案已定：账本关闭并核对后，另行授权发布到 NAS 的 L/ledger_MODEL_SEED [C90][C91] | 建议的目标盘 |
| 133 根盘（ext4 NVMe） | 12-05 可用 465,938,632,704 B [C84][C86]；/mnt/nas、/mnt/newslab_nas 是 root 的 755 目录 [C87][C88] | 不建议：没有 thsxw 可写的项目目录，要管理员 |
| 133 /home（ext4 HDD） | 12-05 可用 38,125,621,248 B [C85] | 不建议：放不下一个 29 GB 的账本 |

方案（目标盘：133 项目 NAS 的 L）：

1. 只读，不需放行：nvidia-smi；df -B1 看 /mnt/p5plus 和 L；findmnt 看 L 的挂载类型；test -w 看 L 是否可写；列 L 的现有目录。
2. 放行后：把已关闭的 06、07 账本目录复制到 L/ledger_densetnt_20261006、L/ledger_densetnt_20261007。先在本地算 SHA-256，再从 NAS 读回算一遍，相等才算完成。复制用 nice/ionice，避开 08 主账本或噪声在写 /mnt/p5plus 的时段。
3. 负责人签字后：删除 /mnt/p5plus 上这两份（永久删除，须签字）。之后可用 165.71 GB [C82]，放 08 主账本加一颗噪声（方案 A 含 O，共 112.45 GB）余 53.25 GB [C83]；放两颗噪声仍差 30.18 GB [C94]。所以每颗噪声关闭核对后也照第 2、3 步搬到 L，再开下一颗。
4. 可选：/mnt/p5plus 上的 native_history_complete_v1.tar（2,661,324,800 B）在 NAS 上已有一份 [C93][C89]，签字后也可删，再腾 2.66 GB。

不知道的：

- 133 上 L 的账户配额：118 上看到的同一远端 NAS 可用 19,899,748,900,864 B，是 sshfs 式挂载 [C92]，配额不知道。
- 133 到 NAS 的复制速度：估不了，缺实测；第 2 步第一份的复制时间就是实测。
- 12-05 方案写明活动中的 SQLite 不直接写 SSHFS [C96]；这里只搬已关闭的文件，不受影响。

不选的另一条路：把根盘作目标。它空间最大，但没有 thsxw 的项目目录，要管理员建目录并授权，等的时间不归本线控制。

## 6 未做与未读

- 本文件只用 PC 上已存的文件；没有访问服务器，没有读任何标签或真值。
- 133 的核数：本线 records 目录（n0_entry、dense07_concurrency）里没有记录，load 39 是否超过核数不知道 [N01]。
- 段内的共卡情况：除上表读数外没有记录。
- 第 2、3 节的分析脚本第一次运行在第 E 段（共卡表）因解析错误中止，未写出输出文件；修正解析后重跑一次，输出即本文件所引 [C97][C98]。

SUPERSEDED-OK n0_ledger.py the first hour's timing came from entry r1, so r1 is the file compared here; r2 and r3 are the positive-run entries and are not cited

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261211_THREE_TASKS.txt | 2 | contains "(2) 只读查明主账本实测(20.42、28.37 小时)与入口外推(8.79 小时)差 2.3–3.2 倍的原因,查到写文件和行号,查不到写查不到;噪声工时按哪个算取决于它。"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261211_THREE_TASKS.txt | 2 | contains "133 盘位腾挪的目标盘你提方案"
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_04_readback06.txt | 8 | contains ""adapter_sha256": "68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109""
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_11_readback07.txt | 8 | contains ""adapter_sha256": "68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109""
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\receipt.json | 23 | contains ""n0_sha256": "dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59""
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 25 | contains "torch.set_num_threads(1)"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 317 | contains "torch.set_num_threads(1)"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\adapt.sh | 19 | contains "OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\check_run_ledger_sh_20261211.txt | 3 | contains "slice sha256 e4d54efac8f44dd1635cab9797c748378e2a72763104f040a54e99b58346d00b"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\manifest.txt | 1 | contains ""entry/run_ledger_133.sh": "e4d54efac8f44dd1635cab9797c748378e2a72763104f040a54e99b58346d00b""
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 35 | contains "OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch_first_hour_01.txt | 8 | contains "24b068d2403d7aa038867a7e2399ecc51fd2b79a3a7789ce349b6b17afcb8208  /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_20261207/code/first_hour_job_r2.sh"
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 24b068d2403d7aa038867a7e2399ecc51fd2b79a3a7789ce349b6b17afcb8208
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\scripts\launch07.sh | 3 | contains "export PYTHONPATH="$W/runtime/dense06_np1264""
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_09_launch.txt | 3 | contains "SCRIPT_SHA256 2b5232f5e58f9b1fca4572af81212bea2c3f9a28cfef3bd6ac5ec0fe6c6a1408"
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\scripts\launch07.sh | 2b5232f5e58f9b1fca4572af81212bea2c3f9a28cfef3bd6ac5ec0fe6c6a1408
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 50 | contains "env PYTHONPATH="$W/runtime/dense06_np1264""
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 10 | contains "DROOT=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources')"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 43 | contains "sys.path[:0]=[str(DROOT/'densetnt/formal')]"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 32 | contains "'/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources'"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 99 | contains "sys.path[:0] = [str(SOURCES / 'densetnt/formal')]"
C24 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 65 | contains "with torch.inference_mode():"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 350 | contains "with torch.inference_mode():"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\scripts\launch07.sh | 13 | contains "run_ledger_133.sh densetnt 20261007 cuda:0"
C27 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\adapt.sh | 21 | contains "--device "$DEVICE""
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 53 | contains "--rotate --device cuda:0"
C29 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 76 | contains "scene=cls.FromString(raw);worldmap=bridge.roadgraph(scene)"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 128 | contains "tracks={t.id: t for t in scene.tracks}, worldmap=self.bridge.roadgraph(scene)"
C31 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 95 | contains "item=bridge.vector_input(scene,roster,20,60,dargs,False,worldmap)"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 167 | contains "item = bridge.vector_input(scene, roster, 20, 60, self.dargs, False, ctx['worldmap'])"
C33 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 97 | contains "tracks={t.id:t for t in scene.tracks}"
C34 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 106 | contains "result=model([item],torch.device(args.device))"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 186 | contains "result = model([item], torch.device(device))"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 2 | contains "rotation slot 0: 57,072 forwards, spf 9.59 ms"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 3 | contains "rotation slot 1: 57,172 forwards, spf 9.42 ms"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 4 | contains "rotation slot 2: 56,991 forwards, spf 9.37 ms"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_CPU_PER_FORWARD_20261211.txt | 11 | contains "mean cores 0.998; 33.24 cpu-ms/row; 33.30 wall-ms/row"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_CPU_PER_FORWARD_20261211.txt | 14 | contains "9.45 cpu-ms/forward, 9.59 wall-ms/forward, mean cores 0.985; samples 164; load 1-min min 1.00 max 3.11"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_CPU_PER_FORWARD_20261211.txt | 2 | contains "5s cores 1.001; rss 144 MiB; load 39.04"
C42 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C43 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 24 | contains "assert sha(args.inputs/'windows.jsonl')=='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'"
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | regex rows = prefix sum of actions: yes$ | exactly 10
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 16 | contains "weighted R^2 0.342"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 14 | contains "map_features 268.7 vs 179.2"
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 15 | contains "map_features 198.0 vs 86.8"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 20 | contains "stratum rule 8.794 h, model 8.904 h, 3,299,254 forwards"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 26 | contains "windows 1..1191: 731,270 forwards, measured 36,620 s (50.08 ms/forward); predicted stratum 6,950 s (9.50), model 7,080 s (9.68); ratio measured/stratum 5.27"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 27 | contains "windows 1192..1209: 7,742 forwards, measured 416 s (53.74 ms/forward); predicted stratum 73 s (9.49), model 71 s (9.12); ratio measured/stratum 5.67"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 28 | contains "windows 1210..5858: 2,560,242 forwards, measured 36,488 s (14.25 ms/forward); predicted stratum 24,635 s (9.62), model 24,904 s (9.73); ratio measured/stratum 1.48"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 29 | contains "whole run: measured 20.423 h, stratum 8.794 h, model 8.904 h; ratios 2.322, 2.294"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 37 | contains "windows 1..3: 1,040 forwards, measured 13 s (12.50 ms/forward); predicted stratum 11 s (10.31), model 11 s (10.16); ratio measured/stratum 1.21"
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 38 | contains "windows 4..393: 235,199 forwards, measured 3,948 s (16.79 ms/forward); predicted stratum 2,236 s (9.51), model 2,298 s (9.77); ratio measured/stratum 1.77"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 39 | contains "windows 394..3513: 1,811,160 forwards, measured 60,306 s (33.30 ms/forward); predicted stratum 17,307 s (9.56), model 17,494 s (9.66); ratio measured/stratum 3.48"
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 40 | contains "windows 3514..4114: 319,558 forwards, measured 9,883 s (30.93 ms/forward); predicted stratum 3,099 s (9.70), model 3,169 s (9.92); ratio measured/stratum 3.19"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 41 | contains "windows 4115..5858: 932,297 forwards, measured 27,987 s (30.02 ms/forward); predicted stratum 9,006 s (9.66), model 9,083 s (9.74); ratio measured/stratum 3.11"
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 42 | contains "whole run: measured 28.372 h, stratum 8.794 h, model 8.904 h; ratios 3.226, 3.186"
C59 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 45 | contains "server_02_solo.txt 2026-12-07T01:08:44: load 39.04; gpu 96%; apps 631116:828 3314439:26206; sm 631116:18 3314439:91"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 48 | contains "server_05_solo_after_readback.txt 2026-12-07T01:13:59: load 20.10; gpu 90%; apps 631116:828 3314439:26206; sm 631116:33 3314439:63"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 53 | contains "server_10_both.txt 2026-12-07T21:15:19: load 0.39; gpu 34%; apps 3184314:784; sm 3184314:34"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 55 | contains "server_13_both.txt 2026-12-07T22:20:22: load 3.17; gpu 90%; apps 3184314:828 3222117:7886 3222366:8582; sm 3184314:20 3222366:76"
C63 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 56 | contains "server_14_both.txt 2026-12-08T15:04:45: load 3.15; gpu 98%; apps 3184314:828 1623746:6398 1623993:8582; sm 1623993:71 3184314:42"
C64 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 57 | contains "server_15_both.txt 2026-12-08T17:50:52: load 3.03; gpu 27%; apps 3184314:828 1734811:7934 1735074:8430; sm 1735074:0 3184314:31"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 58 | contains "app sets ['1955709', '1956027'] x2; ['1955709', '1956027', '1986113'] x6; ['1986113'] x156"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\job.log | 30 | contains "1955709, /var/tmp/teacup1117_carla0916/CarlaUE4"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 37 | contains "WINDOWS_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 398 | contains "time=time.time()"
C69 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 4 | contains "option A with O at entry (card not shared): per seed 51.3 h (2.14 d); three seeds 153.9 h (6.41 d)"
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 5 | contains "option A with O at lowest segment 1.48: per seed 75.9 h (3.16 d); three seeds 227.7 h (9.49 d)"
C71 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 6 | contains "option A with O at 06 whole run 2.322: per seed 119.1 h (4.96 d); three seeds 357.3 h (14.89 d)"
C72 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 7 | contains "option A with O at 07 whole run 3.226: per seed 165.5 h (6.89 d); three seeds 496.4 h (20.68 d)"
C73 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 8 | contains "option A with O at highest segment 5.27: per seed 270.3 h (11.26 d); three seeds 810.9 h (33.79 d)"
C74 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 9 | contains "hours from the clock to 2026-12-29 00:00: 416.1 h"
C75 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 1 | contains "clock 2026-12-11T15:56:03+08:00"
C76 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 12 | contains "GPU=GPU-d009f623-6933-aef3-659f-46d609b322b8"
C77 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_first_hour_01_d.txt | 70 | contains "/dev/nvme1n1p1 983349346304 865657843712 107672694784  89% /mnt/p5plus"
C78 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_first_hour_01_d.txt | 1 | contains "PC_START 2026-12-11T15:11:17"
C79 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\ckpt_list133_01.txt | 33 | contains "ledger_densetnt_20261006: 1 sqlite; 29016741175 B"
C80 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\ckpt_list133_01.txt | 34 | contains "ledger_densetnt_20261007: 1 sqlite; 29016860839 B"
C81 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 11 | contains "ledgers 06 + 07 on /mnt/p5plus: 58,033,602,014 B = 58.03 GB"
C82 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 12 | contains "available after moving both ledgers off /mnt/p5plus: 165.71 GB"
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 13 | contains "DenseTNT 08 ledger (07 size) + one noise seed A with O: 112.45 GB; margin after the move 53.25 GB"
C84 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey133.txt | 1 | contains "2026-12-05T01:37:08+08:00"
C85 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey133.txt | 10 | contains "5952693100544 5854538969088 38125621248 100% /home"
C86 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey133.txt | 20 | contains "/dev/nvme0n1p2 1967317549056 1401369096192 465938632704  76% /"
C87 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey133.txt | 18 | contains "/mnt/nas root root 755"
C88 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey133.txt | 23 | contains "/mnt/newslab_nas root root 755"
C89 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\USER_133_MOUNT_UPDATE.txt | 2 | contains "133 project NAS is mounted. /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1.tar is readable."
C90 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PLACEMENT_133_SURVEY_r2.md | 10 | contains "then publish the closed, verified database to the project NAS after separate authorization"
C91 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PLACEMENT_133_SURVEY_r2.md | 29 | contains "proposed at L/ledger_MODEL_SEED"
C92 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey118.txt | 11 | contains "thsxw@140.112.28.100:/home 113997365571584 94097616670720 19899748900864  83% /home/thsxw/labdrive_home"
C93 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey118.txt | 13 | contains "native_history_complete_v1.tar 2661324800"
C94 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 14 | contains "08 ledger + two noise seeds A with O: 195.89 GB; shortfall after the move 30.18 GB"
C95 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\survey133_more.txt | 4 | contains "ABSENT /home/thsxw/labdrive_home"
C96 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PLACEMENT_133_SURVEY_r2.md | 28 | contains "Local ext4 working database, not direct SSHFS writing"
C97 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\cause_window_mix_20261211.py | 0a673ae7ff32ff3affd151967dc7bf12108f92181c5adf048b0e9dad040ce2ed
C98 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_WINDOW_MIX_20261211.txt | 32a8604fdb195641ee663c2b16baf0149a0f4eabf5718d51999d853356da8d73
C99 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\cause_cpu_per_forward_20261211.py | 1929140f26aa7baadb36814f51dca518f4432040eebac5d4cb024836dd0b3277
C100 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_CPU_PER_FORWARD_20261211.txt | 915eb2ff1d096992c0afa1f379b036ee71b90b0d658421e111c577a36e404eb6
C101 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\cause_numbers_20261211.py | 29bf55fdf36e272bb018e22e897c9a39513828ada14d5c8724771f1ff415843f
C102 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\CAUSE_NUMBERS_20261211.txt | 8faa74a7817733ee6659bb38e1bb7240a3a9c92aa81b156c18baf416521efd81
C103 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\check_run_ledger_sh_20261211.txt | 6281dcc1ecd9a6fbba8505a94116453ebceaf6c490906c99747620c0e30c8172
C104 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\adapt.sh | d5d95e0ebf586e75ff3c959a0bba7925ef50e04fab60eac1cde3174c08ff0705
C105 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\run_copy\timing.jsonl | 35cfc5e11380a404ee5cfb2fb0c8069173a6b9b434f59800b94e1347aa98dc76
C106 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\samples.txt | 61df4f5e380f7047933c5bedd3f2d9d1c94b35911af20a7548bd3f7cbfe461ac
C107 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 109 | contains "db.execute('INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)'"
C108 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 155 | contains "saved = self.apply(ctx, offsets)"
C109 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | 182 | contains "self.restore(ctx, saved)"
N01 | nocode | a statement of absence: the 133 core count was searched for only in this line's named record folders (n0_entry\records, dense07_concurrency\records); no server was read for it
```
