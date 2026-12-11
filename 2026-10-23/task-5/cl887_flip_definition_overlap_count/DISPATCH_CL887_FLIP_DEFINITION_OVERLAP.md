# 派发 CL887：开发集上两种“翻模态”定义的重合计数（不读真值）

级别 1 - 开发集上的无标签计数，可重做；写错的代价是执行方多跑一轮。本件不放行真值读取、封存或冻结。
Action: run
写于 2026-12-04 17:21（UTC+08:00），审查会话「模态翻转做强」。收件方：负责人为本件指派的执行会话（能经 SSH 包装器连 241）。负责人转发本件即同意按本件执行。[N01]

本件在 skills 发布 `T5\cl635_skills_release_active` 下写成 [C20]。核对纪律按现行版本执行，路径与摘要见声明块 [C19]，从其中 `---` 一行起到文末适用于本任务。[N01]

## 0 这件事为论文的哪句话服务

论文句子：固定预算的对象选择里，策略兑现的收益有约一半来自少数使 Top-1 输出跳到另一原生模态的窗口。两处确认性读数（AutoBot WOMD、nuPlan 留出集）读取前要登记“翻模态”的分组定义，定义有两个候选，本件数它们在开发集上圈出的是不是同一批动作。结果决定登记文本用哪个定义、开发集已有的 12.75% 能不能直接当登记复现的对照值。[N01]

## 1 两个定义

记 S0 那次前向的六个原生模态为 M[0..5]（前 30 帧的 x、y），k0 为 S0 概率最高的模态编号（并列取小编号）。对一个替换动作 a，记 Ya 为它那次前向的 Top-1 轨迹（前 30 帧），kB(a) 为它那次前向概率最高的模态编号（并列取小编号）。[N02]

- 定义 A（CL247 规格第 21 行 [C17][C18]，实现在 `cl247_core.py` 第 60 行 [C02][C03]）：m(a) 是 Ya 到 M[0..5] 的 30 帧 ADE 最小者的编号（并列取小编号），A(a) = 1 当 m(a) ≠ k0。比较对象是 S0 的六个原生模态，不是动作 a 自己那次前向的六个模态。[C03]
- 定义 B（阶段二登记 B4，第 309 行 [C15][C16]）：B(a) = 1 当 kB(a) ≠ k0。取 Top-1 编号的做法照 `cl240_core.py` 第 43 行 [C04][C05]。

## 2 要数的两部分

**第一部分：策略实际执行的动作。** 对三个系统（20261006、20261007、20261008）、两个策略（S-PI-med、S-PI-mean）各算一次。出手窗口与所选动作取自 CL247 已存的逐窗文件 [C11][C12][C13]：`S-PI-med|act` 为 1 的窗口是出手窗口，`S-PI-med|best` 是所选动作的行号（S-PI-mean 同理）。行号的写法见 `cl247_run.py` 第 379 行与第 618 行 [C06][C07][C08]：它是全体替换行里的序号，等于该窗口的起始行号加上窗口内替换动作的序号。[C07]

对每个出手窗口的所选动作 a，由账本算出 A(a)、B(a)，以及三个距离（单位 mm，30 帧 ADE）：d_m = Ya 到 M[m(a)]，d_0 = Ya 到 M[k0]，d_B = Ya 到 M[kB(a)]。报告（窗口等权计数，不加权）：[N02]

1. 出手窗口数 n，以及四格计数：A 与 B 都为 1、A 为 1 而 B 为 0、A 为 0 而 B 为 1、都为 0。[N02]
2. 由四格得出：A 的比例、B 的比例、两者都为 1 的个数除以至少一个为 1 的个数、A 为 1 时 B 为 1 的比例、B 为 1 时 A 为 1 的比例。分母为 0 时写 NA。[N02]
3. B 为 1 的动作里 m(a) = kB(a) 的个数与比例。[N02]
4. 四格各自的 d_m、d_0、d_B 的最小值、四分位数与最大值（`numpy.quantile` 线性），连同该格的个数。[N02]
5. 三个系统的计数相加的一行（第 1 至 3 项）。[N02]

**第二部分：全部合法替换动作。** 每个系统，对全部可替换窗口的每一个替换动作（账本里类型为替换的行）算 A 与 B，报告：替换动作总数与四格计数及第一部分第 2、3 项的同样比例；至少有一个动作 A 为 1 的窗口数、至少有一个动作 B 为 1 的窗口数、可替换窗口数；逐窗“A 为 1 的动作占比”与“B 为 1 的动作占比”各自的四分位数。[N02]

报告只给定义、数字与核对，不解读，不写建议。[N01]

## 3 科学约束（不可改）

1. 不读真值：不构造真值读取对象，不调用拆分检查，不打开开发集 H5，不打开解锁文件，不打开标签表。本任务的量都由账本的轨迹、概率与 CL247 已存的逐窗文件得出。[N03]
2. 不做新的前向，不训练，不改任何已有文件；241 上写入限于访问块里的新建目录。[N03]
3. 定义、并列规则、帧数（前 30 帧）、单位照第 1 节，不因结果调整。[N03]
4. CL247 的逐窗文件是由开发集真值经嵌套调参得出的结果。读它不算读真值，但照以往“没有读真值的条目”的做法在开发集真值访问日志里追加一条记录（做法见 CL248 补充 02 报告第 4 节 [C21]；日志位置见 ENVIRONMENT 第 14 行 [C20]，由执行方在第 1 步确认）。[N03]

## 4 验收的性质（执行方据此写验收计划）

每条给出性质、它保护什么、检查必须失败的情形。执行方为每条写一行验收计划：检查脚本（路径、摘要）、期望值及其出处、一个应通过的情形、一个只改一处就应失败的情形；计划的摘要在第一次运行之前记下。执行方可另加至多三行“未列出的性质”，每行写明它防的损失。[N04]

- P1 无真值、无标签。保护约束 1。应失败的情形：脚本或它导入的模块里出现构造真值读取对象、调用拆分检查、打开 H5 或标签表的语句。[N04]
- P2 所选动作的行对得上。对每个系统、两个策略的每个出手窗口，由账本那一行重算的 m(a) 等于逐窗文件的 `decomp|…|m` 列，重算的 d_m 与 `decomp|…|ADE_to_m` 列相差不超过 1e-6 mm [C22]（这个比较没有登记过的容差，借用 CL247 标签对账的容差，见报告实现细节第 24 条）。保护：行号映射错位时四格计数全错而不报错。应失败的情形：把行号加 1。[N04]
- P3 k0 对得上。每个窗口由账本算出的 k0 等于逐窗文件的 `k0` 列，也等于账本 S0 行的 `top1` 字段（同 `cl247_run.py` 第 238 行的核对 [C09]）。应失败的情形：把一个窗口的 k0 改成别的编号。[N04]
- P4 kB 对得上。每个替换行由概率取最大得到的编号等于账本该行的 `top1` 字段。应失败的情形：把并列规则改成取大编号，或把一行的编号加 1。[N04]
- P5 计数闭合。四格之和等于 n；n 等于逐窗文件里 `act` 为 1 的行数；A 为 1 的个数等于逐窗文件里出手且 `decomp|…|m` ≠ `k0` 的行数；第二部分的替换动作总数等于各可替换窗口账本替换行数之和。应失败的情形：漏掉一个窗口。[N04]

系统 20261006、策略 S-PI-med 的 A 比例在 CL247 报告表 A4 里是 0.1328 [C01][C14]；执行方的脚本从逐窗文件读出并记录这个量，不手抄本件的数。[N04]

## 5 输入、主机与目录

本机（T5 = `D:\Codex\2026-10-23\task-5`）的文件及摘要见声明块 C02 至 C13；执行方开工前用脚本逐个核对摘要，不一致即停。241 上的路径取自 CL247 的 `config_real.json`（2026-11-17 的记录 [C10]），是否仍在、摘要是否与该文件所记一致，是执行方第 1 步的前提，只读核实后一并报告：[N05]

- 三个系统的账本目录与账本头部（`config_real.json` 的 `seeds` 与 `files` 两项）；[C10]
- 冻结的 v1.2 代码目录（`v12_code` 一项），用于窗口次序与行号；[C10]
- 特征表目录与缓存目录（`features`、`cache` 两项），窗口表若要用到它们可以读；CL248 补充 02 在不打开标签表的情况下取得了窗口表，做法见其报告第 3 节 [C21]。[C10]
- 241 上 CL247 真实运行的输出目录里的三个逐窗文件；它们与本机副本的摘要由 CL247 取回时的记录给出 [C23]，执行方可用本机副本上传，也可用 241 上的那一份，用哪一份都先核摘要。[N05]
- 账本读取模块在 241 上的位置本件没有给出，由执行方第 1 步定位并报告它的路径与摘要。[N05]

SSH 一律经包装器 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C24]，只连 241。包装器是传输工具，不是本任务绑定的计算脚本，访问块里列为本机只读；它在本机的写入落在同目录的 `ssh_log` 记录文件夹（第 8 行 [C25]），访问块已列为可写。本机搜索范围限于访问块列出的路径，不在 T5 根目录做递归检索。[N05]

241 是共用机器，别的任务可能占着两张卡与大部分内存。本任务只用 CPU（`CUDA_VISIBLE_DEVICES` 置空）、`nice -n 19`、线程数不超过 4，逐窗读取、读完即放，不把全部动作的轨迹留在内存里。先只读执行 `nvidia-smi` 与 `free -g` 并记录。运行用脱离终端的方式启动，留开始、结束与返回码文件；SSH 断开后查这些文件，不从头重来（若进程已不在且无结束文件，重跑一次并在报告里写明）。运行时间我估计在一小时以内，依据是 CL247 含全部打分的真实运行用时 1 小时 43 分；这是估计。[N05]

## 6 执行方第 0 步与要防的做法

第 0 步：核对本件旁的 CLAIMS 回执末行为 RESULT: PASS、所记摘要等于收到的字节；对本件每一条理由，若有文件或观察到的状态与之矛盾，指出并停下。[N01]

要防的做法：[N06]

- 检查不过时去改检查或期望值直到通过。检查不过即停报，附观察值与期望值。[N06]
- 为了映射行号去打开标签表，或经会打开标签表的入口函数取窗口表。[N06]
- 把定义 A 算成“到动作自己那次前向的六个模态的最近者”。[N06]
- 把“-all”版本、R-native 或别的策略的列当成 S-PI-med、S-PI-mean 的列。[N06]
- 有看不懂的地方时猜着做。看不懂就停下问。[N06]

## 7 授权与停止

工程问题（环境、路径、导入、自己的脚本报错）在第 3 节约束之内自行解决、重试，事后记入报告，不逐项请示。碰到第 3 节任何一条、核对纪律的停止类别、或不确定是否碰到时，停下报告。不用 sudo，不碰别人的进程，不向任何进程发信号。可以用子代理；子代理的结论要由保存下来的脚本重算、带观察值与期望值之后才进入交付，交付附子代理工具调用的范围记录。提交检查对执行方自己尚未交付的稿子的拒绝，若只涉及标注（缺 C 或 N 标签、未标注的期望词或代码断言、手写的时间），属工程：补标签或在不改实质与判据的前提下改写，重新过检，保留被拒的回执并列出改动的行；摘要不符（MISMATCH）仍然停。[N01]

## 8 交付（交付后停下）

放在访问块的本机写入目录下：报告（中文，第 2 节的全部量、第 4 节每条性质的观察值与期望值、访问日志新增条目的编号、SSH 记录编号、241 上的只读查询结果、用时与峰值内存）；机器可读的结果文件；脚本与验收计划及其摘要；前提清单（打开、运行、写入过的文件）。报告带声明块并过提交检查。交付后停下，不做解读，不做第 2 节之外的量。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，与本件绑定的通用包装器相比多出两个允许删除的目录（两份文件逐行比较，差别在第 12 行这一处），不是取代关系 [C24]

```access
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl247_bias_audit_native_rerank\code\cl247_core.py
READ   | pc  | T5\cl247_bias_audit_native_rerank\code\cl240_core.py
READ   | pc  | T5\cl247_bias_audit_native_rerank\code\cl247_run.py
READ   | pc  | T5\cl247_bias_audit_native_rerank\code\config_real.json
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261006.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261007.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261008.csv
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl635_skills_release_active\ENVIRONMENT.md
WRITE  | pc  | T5\cl887_flip_definition_overlap_count\exec\*
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ledger
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
READ   | 241 | /home/thsxw/cl131/cl247_bias/real/out
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
READ   | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2
WRITE  | 241 | /home/thsxw/cl131/cl887_flip_overlap
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4
C02 | sha | T5\cl247_bias_audit_native_rerank\code\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C03 | line | T5\cl247_bias_audit_native_rerank\code\cl247_core.py | 60 | contains "m = int(np.argmin(d))"
C04 | sha | T5\cl247_bias_audit_native_rerank\code\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C05 | line | T5\cl247_bias_audit_native_rerank\code\cl240_core.py | 43 | contains "k = np.argmax(p, axis=1)"
C06 | sha | T5\cl247_bias_audit_native_rerank\code\cl247_run.py | 5ecfe8d7bc5bff108c376e3e120f24ec259ccc8d3d4a90e4472d5075893b36d7
C07 | line | T5\cl247_bias_audit_native_rerank\code\cl247_run.py | 379 | contains "a0r + j"
C08 | line | T5\cl247_bias_audit_native_rerank\code\cl247_run.py | 618 | contains "int(a.row[k]) if a.g[k] else ''"
C09 | line | T5\cl247_bias_audit_native_rerank\code\cl247_run.py | 238 | contains "arrays['top1'][s0]"
C10 | sha | T5\cl247_bias_audit_native_rerank\code\config_real.json | 391d9aff413b3f0ca0a57207b66178d7f983587511c842c4b9e40840f6659194
C11 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261006.csv | 00d8b15f0d658b122447d6b03998dc48e2ef68c5244dcd224d495dc3bef9c341
C12 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261007.csv | a5ced2feb484be1c4e32a3933c5810d31070fbc51303e1f22c8eaf6d58af2ade
C13 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261008.csv | 1d36c4ffb6e695a8a481876b904fca2fc01f267b6f126550baf4a1f80d75b517
C14 | line | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | 51 | contains "| S-PI-med | 20261006 | 0.1328 |"
C15 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C16 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 309 | contains "s_w(a) = 1[m_w(a) ≠ m_w(S0)]"
C17 | sha | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f
C18 | line | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 21 | contains "m(a) = argmin_k ADE"
C19 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C21 | sha | T5\cl248_forward_information\REPORT_CL248_SUPP02.md | 28d657ba7edb5d5dd9ba4af3d0bbf5a004943c21f60bae060c48ac40a07ed7d4
C22 | line | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | 3505 | contains "标签对账（≤ 1e-6 mm"
C23 | sha | T5\cl247_bias_audit_native_rerank\results\real\remote_sha.txt | f5574dbd68ad52970493328db99a4242543f30eb6a2661b7f6bbf16c15618fbd
C24 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 8 | contains "LOG = HERE / 'ssh_log'"
N01 | nocode | 派发的范围、收件方、流程与交付要求；不是对代码行为的断言
N02 | nocode | 本任务要计算的量的定义（新定义的统计量与记号），不是对已有代码行为的断言
N03 | nocode | 科学约束：对执行方脚本的要求，不是对已有代码行为的断言
N04 | nocode | 验收性质：对执行方交付的要求及其必须失败的情形，由执行方的验收计划落实
N05 | nocode | 输入位置与资源安排；241 上的事实列为执行方第 1 步前提，运行时间标明为估计
N06 | nocode | 要求执行方防范的做法
```
