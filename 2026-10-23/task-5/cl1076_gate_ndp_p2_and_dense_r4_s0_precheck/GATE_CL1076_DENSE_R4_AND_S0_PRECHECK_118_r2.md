# 把关 CL1076：DenseTNT 噪声入口 r4 可用于预查；放行 118 上的 S0 全窗预查（含空跑、取行、比对） [C01]

Tier 1 - 判错的代价是 118 两张卡照错的放法排几十卡时；恢复途径：预查只做前向和比对，不读标签，产物都在新目录，可以重做 [N01]。
Action: run [C02]

本件取代同一文件夹里没有 _r2 的那一份（过门被拒，未发出）[N01]。
写于 2026-12-13 11:53，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet 和 DenseTNT 训练准备（2）」，即交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_ENTRY_R4_20261213.md` 的会话 [C01]。
发出本件即为批准第 3 节；整套做完再回报，中间不必等我 [N01]。
这项预查支撑的论文句子：DenseTNT 的噪声读数与主读数出自可比的前向 [N01]。

## 0 统筹的更正

我在 11:27 说过要在预查里加测「133 上 DenseTNT 能不能逐位重现自己」，那句话是凭记忆说的，没有先查记录 [N01]。记录里已经有：12-09 在 133 上用入口 r1 重算 95 窗，主臂 58,756 行、零幅 N1 53,723 行、零幅 N2 58,756 行，与 06 主账本全部逐位相同 [C03][C04][C05]。所以这次不在 133 上跑任何前向，133 只做只读取行 [N01]。

## 1 r4 的把关

- 三处改动我对着 r4 全文和差异逐处核了：S0 臂取的是主臂动作表里的 S0 那一项，走同一个输入和预测函数 [C06]；N2 去掉 O [C07]；08 的训练顺序摘要进了表 [C08]。主循环没有别的改动 [C09]。
- 本机测试输出里，r4 各臂与 r3 逐位相同，S0 臂与主臂的 S0 行逐位相同 [C10][C11]。测试跑的是入口的副本，副本只换了窗表摘要这一个常量 [C12]。
- 结论：r4 可以用于这次预查 [N01]。正式噪声的放行另写，那之前还要在真场景上过 P、T、U、K、D（第 3 节第 6 步一起做）[N01]。

## 2 我沿实际代码走了一遍预查，下面这些地方会停，放行里已逐条处理

1. r4 默认的入口目录和源码目录是 133 的路径 [C13]。在 118 上要像 12-11 那样用环境变量指到 118 的副本 [C14]。
2. 输出目录已存在就拒绝 [C15]。每次运行、每颗种子用新目录名。
3. 118 的解释器是 12-11 用过的那个 [C16]；numpy 版本与 133 不同（你的就绪报告第 1 节）[C17]。空跑时把导入和版本一并打印。
4. 08 的权重在 118 上从来没有被这个入口装载过；身份断言是 r4 新加的那一行 [C08]。空跑里先在 CPU 上把三颗权重各装一次。
5. 两张卡在 11:17 都被 MTR 的任务占满 [C18]。等到有一张卡上没有计算进程再跑，不停任何进程。
6. 133 的主账本行存的是 60 步，入口存 30 步 [C19][C20]。比对取前 30 步，与 12-11 的比对脚本同一取法。
7. 08 主账本要等它的写入进程退出、你的读回核对做完再取行 [N01]。

## 3 你要做（次序如下，前一步过了直接做下一步）

1. **部署**：在 118 上新建 `/home/thsxw/dense_s0pre118_20261213`，放入 r4 和作业脚本；入口辅助文件和源码用 12-11 那一套，逐个核摘要 [C02][C14]。
2. **空跑**（CPU，不占显卡）：全部导入；入口辅助文件、源码、窗表摘要、三颗权重的摘要和身份断言；输出目录不存在；`/` 的可用空间；显卡进程表。每项打印看到的值和要的值 [N01]。
3. **冒烟**：06 取 12-11 的两个冒烟窗跑 `S0:0`，与 12-11 在 118 上主臂的 S0 行比，应逐位相同；对不上不算停线，照报并继续 [N01]。
4. **全窗**：06、07、08 各跑一次 `S0:0`（不带窗口清单），06 再用另一个进程跑第二次 [N01]。
5. **取行与比对**：
   - 从 133 只读取出三颗主账本的 S0 行（只读方式打开、不写 133、不占卡、最低优先级），经本机转到 118 或在本机比，由你定 [C21]。
   - 比对脚本由你写，摘要在第一次运行前记下 [N01]。它要保证的性质见第 4 节。
6. **配套检查**：P、T、U、K、D 对 r4 在 118 的 CPU 上用真场景过一遍，可与上面并行 [N01]。它们不过不影响预查，照报。

不做的事 [N01]：不读标签；133 上不跑前向、不写任何东西；不动 118 和 133 上别人的或别的线的进程；不删任何东西；不启动正式噪声。

## 4 比对要保证的性质（期望值的来源写在每条后面）

- **键**：每颗 5,858 个窗，两边各恰好一行 S0，窗号集合相同 [C06][C22]。反例：去掉一行必须失败 [C22]。
- **身份**：133 行里记的权重摘要等于 118 上所用权重的摘要；种子相同 [C21]。反例：换成另一颗的行必须失败 [C23]。
- **数值**：逐窗取 6 个模态、前 30 步的最大绝对坐标差，模态次序不重排；首选序号是否相同；分数最大差 [C19][C20]。反例：把一个坐标改 2e-3 m 必须被数到 [C24]；交换两个窗的行必须失败 [C25]。
- **读数**（这是测量，不是闸，超差不停线）：逐位相同的行数；超过 1e-3 m 的窗数和首选不同的窗数（登记的闸 R 判据）[C26]；另报超过 1e-4、1e-5 m 的窗数，分位数 0.5、0.9、0.99、0.999、1；每个超 1e-3 m 的窗列出窗号、差值、出在哪个模态哪一步、是不是首选模态 [N01]。
- **118 自身**：06 两次运行的 5,858 行逐位相同的行数 [N01]。

12-11 的 95 窗里 S0 最大差 1.53e-5 m、0 窗超差 [C27]；同一批窗的替换动作有 67 行超差、最大 10.76 m、首选都没变 [C28]。所以 S0 全窗的结果事先说不准，照实报 [N01]。

## 5 怎么分工程问题和停线

属工程问题，你自己修了接着跑，次数不限，报告里逐次列出 [N01]：缺目录、缺模块、导入路径、目录已存在、解释器或环境变量、你自己的作业脚本、取行脚本、比对脚本的错。条件是 r4 的字节、判据和访问块的范围都没有变，并且没有删任何东西 [N01]。

停下来报 [N01]：
- 权重身份断言不过，或窗表、入口辅助文件、源码的摘要对不上。
- 比对的键或身份不过（第 4 节前两条）。
- 要改 r4、要写到访问块以外、要删东西，或原因说不清。

## 6 你要报的

一份报告：空跑输出；每颗的运行回执；第 4 节的全部读数；自行修复的清单；P、T、U、K、D 的结果 [N01]。甲还是乙不用你选，我按读数定；有窗超差时由我带着读数请负责人裁定 [N01]。

另请从合同 r3 和噪声登记里给出一处出处（文件和行号，不用跑任何东西）：正幅 N1、N1b 的读数是对主账本的 S0 取差，还是对同一次运行的零幅臂取差 [N01]。两台机器之间个别行会差到米级 [C28]，这决定甲放法下 118 的读数干不干净 [N01]。

报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C29]。

## 7 我读了什么

- 全文：你的 r4 交付和 11:22 的就绪报告；r4 入口；r4 对 r3 的差异和三份配套检查的差异；测试脚本、替身生成脚本和测试输出；12-11 在 118 的作业脚本、133 的取行脚本和取行记录；12-11 的对照摘要；133 首小时的比对结果 [C01][C17][C02][C09][C12][C10][C14][C21][C28][C03]。
- 没有读：三份配套检查的全文（只读了差异）；替身模型和替身场景转换的源码；12-11 的比对脚本全文；合同 r3 和噪声登记里关于读数基准的条文；118 和 133 我没有连 [N01]。

```access
READ   | pc  | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
READ   | 118 | /home/thsxw/dense_x118_20261211
READ   | 118 | /home/thsxw/cl820/cl823/venv
WRITE  | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
```

SUPERSEDED-OK compare.json 这是 12-09 在 133 上首小时的比对结果，引它是为了说明 133 已能逐位重现主账本
SUPERSEDED-OK TEST_R4_03.txt 这是该测试的最新一次输出
SUPERSEDED-OK noise_ready118_02.txt 这是就绪报告绑定的那份记录

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_N0_ENTRY_R4_20261213.md | 94132bf0a9adf3bd315e2f825fd15f5ee9cf7cf5d86aa5b2d0bdeb29cde414a7
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | 97e8bfce687ebf24e7f1aef68cf8baf8c8144e214ffe240825dd8872b0b877cc
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | regex bitwise_equal.: 58756 | exactly 2
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour_01\compare.json | regex main_reproduces_ledger.: .YES | exactly 1
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 119 | contains "for k, r, o, i in actions(row) if k == 'S0']"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 125 | contains "if not k.startswith('O:')"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 166 | contains "20261008: '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\n0_ledger_r4.diff | 7fc92b587c7f7ac702a348a03354b460899b9fd2f46fb56a3411b5d46f11e290
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 18 | contains "R_RUN PASS arms 15 mismatches []"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 20 | contains "R_MIXED PASS S0 in the same run as the other arms, mismatches []"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\make_standin.py | 69 | contains "b = b.replace(REAL_SHA.encode(), sha(table).encode())"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 56 | contains "/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry"
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_job.sh | regex ^export N0_MAIN_ENTRY= | exactly 1
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 391 | contains "exist_ok=False"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_job.sh | regex ^PY=/home/thsxw/cl820/cl823/venv/bin/python$ | exactly 1
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\READINESS_DENSE_NOISE_118_20261213.md | 4424e64949284f01b5971bde8c2c97e3d09cf3b95b4e5f77940de10bdab8b9f9
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | regex ^[01], GPU-.*, 100 %$ | exactly 2
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\scripts\fetch133_rows_01.sh | regex top_index,xy60,scores | exactly 1
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 493 | contains "[:, :30, :]"
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\scripts\fetch133_rows_01.sh | 12db6dfd2c67b93984ab1f816c8b01c438d535230abcf902d897b4e7620e449d
C22 | plan | CL1076.S0-missing-row
C23 | plan | CL1076.S0-wrong-seed-rows
C24 | plan | CL1076.S0-one-coordinate-2e-3
C25 | plan | CL1076.S0-swapped-windows
C26 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 16 | contains "KIND S0 rows 95 over_1e-3_m 0 top_flips 0 max_abs_m 1.5259126485034358e-05"
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | regex ^KIND R rows 53723 over_1e-3_m 67 top_flips 0 max_abs_m 10\.75706305805852$ | exactly 1
C29 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的结论、要求、停止条件与阅读说明
```
