# 派发 CL891：把 CL247 已存的兑现收益按四格与位移大小拆开（不读真值）

级别 1 - 由已存结果做的开发集描述量，可重做；写错的代价是执行方多跑一轮。本件不放行真值读取、封存或冻结。
Action: run
写于 2026-12-04 18:24（UTC+08:00），审查会话「模态翻转做强」。收件方：交付了 `T5\cl887_flip_definition_overlap_count\exec\REPORT_CL887.md` 的执行会话 [C01]。负责人转发本件即同意按本件执行。核对纪律按现行版本 [C02]，从其中 `---` 一行起到文末适用。[N01]

## 0 为哪句话服务，结果改变什么

论文句子：选择的兑现收益里，少数窗口承载了不成比例的部分。CL887 显示按“最近原生模态”定义为翻的出手窗口里，只有约七分之一同时换了预测器自己的最高概率编号 [C01]。本件问：未修正基线上那部分“翻模态”的收益，落在“两个定义都是”的一格，还是落在“只按最近原生模态为翻”的一格，以及它与位移大小的关系。结果决定登记文本里用“翻模态”还是“大位移”来分组，以及论文那句话的措辞。[N01]

## 1 定义

四格与三个距离照 CL887 派发 r2 第 1、2 节 [C03]，实现照已验收的计算脚本 [C04]：对每个系统、每个策略（S-PI-med、S-PI-mean）的每个出手窗口，得到格（都是、只 A、只 B、都不是）与位移 d_0。[N02]

逐窗的三个量取自 CL247 逐窗文件 [C05][C06][C07]：`<策略>|U_w`（兑现收益）、`decomp|<策略>|Dsw`、`decomp|<策略>|Din`。[N02]

窗口权重：每个窗口的权重等于 1 除以（车辆日数 × 该车辆日的录制数 × 该录制的窗口数），在全部 2,915 个窗口上计，车辆日与录制取特征目录的窗口表里的 `vehicle_day` 与 `recording_id` 两列。某一组窗口对某个量的贡献 = 该组窗口的权重乘以该量之和（组外记 0）。三系统平均 = 三个系统贡献的算术平均。[N02]

## 2 要报的量（只报点值，不做带）

对每个系统、每个策略，以及三系统平均：[N02]

1. 四格各自：窗口数；权重之和占出手窗口权重之和的比例；对 U_w、Dsw、Din 的贡献（mm）；该格对 U_w 的贡献除以全部出手窗口对 U_w 的贡献。[N02]
2. 按位移分五组：在该系统该策略的出手窗口上取 d_0 的五等分点（`numpy.quantile` 线性，20%、40%、60%、80%），落在分点上的归入较低一组。每组：窗口数、d_0 的上下界、对 U_w 的贡献及其占比、组内四格的窗口数。[N02]
3. 逐窗的无标签文件一份（每个系统、策略、出手窗口一行：窗口标识、格、d_m、d_0、d_B），放在本机交付目录。它不含收益列。[N02]

报告只给定义、数字与核对，不解读，不写建议。[N01]

## 3 科学约束（不可改）

1. 不读真值：不构造真值读取对象，不调用拆分检查，不打开开发集 H5、解锁文件或标签表。[N03]
2. 不做新的前向，不训练，不改任何已有文件；241 上写入限于访问块里的任务目录之下的新建子目录。[N03]
3. 定义、权重与分组规则照第 1、2 节，不因结果调整；不加带、不加检验、不加第 2 节之外的分组。[N03]
4. CL247 逐窗文件的收益列由开发集真值得出。读它不算读真值，照 CL887 的做法在开发集真值访问日志追加一条记录。[N03]

## 4 验收的性质（执行方据此写验收计划，摘要在第一次运行前记下）

- Q1 无真值、无标签。应失败的情形：脚本或其导入的模块里出现真值对象的构造、拆分检查的调用、H5 或标签表的打开。[N04]
- Q2 聚合对得上已存结果。对每个系统、每个策略，四格对 U_w 的贡献之和、对 Dsw 的贡献之和、对 Din 的贡献之和，分别等于 CL247 汇总文件 [C08] 里该系统该策略分解一项的 `U`、`U_switch`、`U_within` 的 `value`，相差不超过 1e-6 mm（这个比较没有登记过的容差，沿用 CL887 所借的 CL247 标签对账容差）。期望值由脚本从汇总文件读出并记录，不手抄。保护：权重或零扩展算错时各格的数全错而不报错。应失败的情形：改用窗口等权，或漏掉一个录制。[N04]
- Q3 格对得上 CL887。每个系统、每个策略四格的窗口数等于 CL887 结果文件 [C09] 里的四格计数。应失败的情形：把行号加 1。[N04]
- Q4 分组闭合。四格窗口数之和、五组窗口数之和都等于该系统该策略的出手窗口数；五组对 U_w 的贡献之和等于四格对 U_w 的贡献之和（相差不超过 1e-9 mm）。应失败的情形：漏掉落在分点上的窗口。[N04]

验收性质不过即停报，附观察值与期望值。执行方自己加的前置检查若与冻结代码或输入的实际形态矛盾，照 CL889 的规则处理 [C10]。[N04]

## 5 输入、主机与目录

本机文件及摘要见声明块；开工前用脚本逐个核对，不一致即停。241 上的账本、特征目录与 CL247 输出目录沿用 CL887 已核实的路径与摘要，开工前重核一次摘要。计算脚本可在已验收的 `count_overlap_r2.py` 基础上另存新文件名修改，开头写明改动。SSH 经同一包装器 [C11]，只连 241；只用 CPU，`nice -n 19`，线程数不超过 4；先只读执行 `nvidia-smi` 与 `free -g` 并记录；脱离终端运行，留开始、结束与返回码文件。运行时间我估计在半小时左右，依据是 CL887 重跑用时 20 分 38 秒 [C01]；这是估计。[N05]

## 6 要防的做法

- 为了让 Q2 通过去改权重的定义或容差。Q2 不过即停报。[N06]
- 把未出手的窗口算进任何一格，或把 `-all` 版本、R-native 等别的列当成这两个策略的列。[N06]
- 把逐窗收益写进第 2 节第 3 项的无标签文件。[N06]
- 看不懂的地方猜着做。看不懂就停下问。[N06]

## 7 授权、交付与停止

工程问题在第 3 节约束之内自行解决、重试，事后记入报告。不用 sudo，不碰别人的进程，不发信号。可以用子代理，其结论要由保存的脚本重算后才进入交付。提交检查对执行方自己未交付稿子的拒绝若属标注一类（缺标签、未标注的期望词或代码断言、手写的时间），属工程，补正后重新过检并保留被拒回执；摘要不符仍然停。[N01]

交付放在访问块的本机写入目录：报告（中文，第 2 节全部量、Q1 至 Q4 的观察值与期望值、访问日志新增条目的编号、SSH 记录编号、用时与峰值内存）、机器可读结果、第 2 节第 3 项的逐窗文件、脚本与验收计划及摘要、前提清单。报告带声明块并过提交检查。交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL887 派发 r2 [C11]
SUPERSEDED-OK DISPATCH_CL887_FLIP_DEFINITION_OVERLAP.md 本件绑定的是 r2，不带 r2 的那份是被提交检查拒绝的作废稿 [C03]

```access
READ   | pc  | T5\cl887_flip_definition_overlap_count\DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md
READ   | pc  | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md
READ   | pc  | T5\cl887_flip_definition_overlap_count\exec\count_overlap_r2.py
READ   | pc  | T5\cl887_flip_definition_overlap_count\exec\RESULTS_CL887.json
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\SUMMARY.json
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261006.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261007.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261008.csv
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl891_gain_by_flip_cell\exec\*
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ledger
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
READ   | 241 | /home/thsxw/cl131/cl247_bias/real/out
WRITE  | 241 | /home/thsxw/cl131/cl887_flip_overlap
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl887_flip_definition_overlap_count\exec\REPORT_CL887.md | 233dc4887032e92c9c41d5ab8c15716261c7a6d36de69721f346af3d6b5a8436
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl887_flip_definition_overlap_count\DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md | bc8b1022c7b0d60fdf4d789d05e3919c3d780d104fcdd1f0dbcf574e96bf1c09
C04 | sha | T5\cl887_flip_definition_overlap_count\exec\count_overlap_r2.py | 4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7
C05 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261006.csv | 00d8b15f0d658b122447d6b03998dc48e2ef68c5244dcd224d495dc3bef9c341
C06 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261007.csv | a5ced2feb484be1c4e32a3933c5810d31070fbc51303e1f22c8eaf6d58af2ade
C07 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261008.csv | 1d36c4ffb6e695a8a481876b904fca2fc01f267b6f126550baf4a1f80d75b517
C08 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\SUMMARY.json | fa78d9fda529a4f5e709f156696712abba6bd14fb72835e96de590d112465bdc
C09 | sha | T5\cl887_flip_definition_overlap_count\exec\RESULTS_CL887.json | 7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210
C10 | sha | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md | 6b407684fac9d652a19f464085daf5b4b463226035e7a4863a2165c5bad98ee3
C11 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 派发的范围、收件方、流程与交付要求；不是对代码行为的断言
N02 | nocode | 本任务要计算的量的定义；权重的定义取自 CL247 报告实现细节第 15 条与冻结窗口表代码的字段名，由 Q2 的对账落实
N03 | nocode | 科学约束：对执行方脚本的要求
N04 | nocode | 验收性质及其必须失败的情形，由执行方的验收计划落实
N05 | nocode | 输入位置与资源安排；运行时间标明为估计
N06 | nocode | 要求执行方防范的做法
```
