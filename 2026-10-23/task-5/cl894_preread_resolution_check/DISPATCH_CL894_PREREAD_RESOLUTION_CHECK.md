# 派发 CL894：读取前测算——选择相对 N6 的增量按窗口分组后，带有多宽（不读真值，用假标签）

级别 1 - 由已存结果做的开发集测算，可重做；写错的代价是执行方多跑一轮。本件不放行真值读取、封存或冻结。
Action: run
写于 2026-12-04 19:17（UTC+08:00），审查会话「模态翻转做强」。收件方：交付了 `T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md` 的执行会话 [C01]。负责人转发本件即同意按本件执行。核对纪律按现行版本 [C02]，从其中 `---` 一行起到文末适用。[N01]

## 0 为哪句话服务，结果改变什么

论文句子：选择超出同信息修正的那部分收益，集中在少数位移大的窗口。CL891 已在未修正基线上给出点值 [C01]。修正后基线上的对应读数（选择 S(F0) 相对 N6 的增量按窗口分组）还没有做，做它要重跑选择并读一次开发集真值。[N01]

负责人 12-04 19:13 的裁定（原话“这两件事都按照你建议的来”），对应审查方 19:00 的两条建议：登记补充文本的分组以位移大小为主、四格作描述；开发集是否读真值先不定，先做本件，再问询一轮。[N01]

本件问：如果将来按“位移最大的五分之一”这样的分组去读，带会有多宽。它用已存的逐窗收益和随机造的假分组来回答，不涉及真实的位移分组。结果用于决定开发集那次读取值不值得做；本件不设通过线。[N01]

## 1 定义

输入是 CL259 三个系统的逐窗文件 [C03][C04][C05]。对每个系统的每个评估窗口 w：[N02]

- x_w 等于 `total|S|F0` 列减 `total|N6|F0` 列。[N02]
- A 是 `act|S|F0` 列为出手的窗口的集合。[N02]
- α_w 是三层聚合里该窗口的份额，取 `cl162/core.py` 的 `Dev` 对象的 `alpha` [C06]。[N02]

对 A 的一个子集 G，记 π_G 为 G 内 α_w 之和除以 A 内 α_w 之和。逐窗定义四个量，A 之外与 G 之外按式子自然为 0：[N02]

- 富集量 E_w = x_w·1[w∈G] − π_G·x_w·1[w∈A]。
- 过半量 M_w = 2·x_w·1[w∈G] − x_w·1[w∈A]。
- 出手部分 T_w = x_w·1[w∈A]。
- 未出手部分 X_w = x_w·(1 − 1[w∈A])。

聚合与带照登记代码的同一条路径：逐窗值经 `agg3`（全部 2,915 个窗口，不设保留掩码）得到日序列与均值 [C06]；带由 `Reporter.band` 的做法得到，即把日序列连同日的城市层交给登记的 `analyze_effect`，重复数、种子与城市层参数取 `Options` 的默认值 [C07][C08]；三系统平均照 `Reporter.average` 的做法，先把三个系统的日序列逐日取算术平均，再做带 [C07]。半宽定义为带上端减带下端再除以 2。[N02]

`Reporter` 的构造函数会读标签表，本件不得构造它；`band` 与 `average` 用到的是 `Dev`、统计模块与 `Options`，执行方照这两个函数的做法直接调用统计模块。[C07][N03]

## 2 假分组

对每个系统分别造，三个系统的分组互相独立。组的大小为 round(f·|A|)，f 取 0.20（主）、0.12、0.02。两种造法，每种每个 f 各 200 次：[N02]

- 随机：在 A 内等概率不放回抽取。
- 按幅度：在 A 内不放回抽取，概率与 |x_w| 成正比。若某系统 A 内 x_w 非零的窗口数少于组的大小，停报。

随机数用 `numpy.random.default_rng`，种子序列为 [20261204, 系统编号, 造法序号（随机 0、按幅度 1）, f 的序号（0、1、2）, 次序号（0 到 199）]。[N02]

不得使用任何真实的分组：不读 CL887、CL891 的逐窗格与位移，不计算任何动作的位移，不重跑选择。[N03]

## 3 要报的量

1. 固定量（无分组）：T 与 X 两个量，每个系统与三系统平均的半宽。不报它们的点值与带端点。[N02]
2. 对每种造法、每个 f、E 与 M 两个量：三系统平均的半宽在 200 次上的中位数、第 5 与第 95 百分位；每个系统的半宽中位数。[N02]
3. 随机造法另报：三系统平均的带不含 0 的次数占 200 次的比例，E 与 M 分别报。[N02]
4. 按幅度造法另报：三系统平均的点值在 200 次上的均值、第 5 与第 95 百分位，E 与 M 分别报。这是“分组只与收益幅度有关时会机械地出现多大的富集”的参照，不是任何真实分组的读数。[N02]
5. 每个系统的 |A|、A 内 α_w 之和、A 内 x_w 非零的窗口数。[N02]

报告给定义、数字与核对，不解读，不写建议，不写“够不够”。[N01]

## 4 科学约束（不可改）

1. 不读真值：不构造真值读取对象，不调用拆分检查，不打开开发集 H5、解锁文件或标签表。[N03]
2. 不做前向，不训练，不改任何已有文件；241 上写入限于访问块里的任务目录之下的新建子目录。[N03]
3. 定义、造法、次数、种子与要报的量照第 1 至 3 节，不因结果调整；不加第 3 节之外的分组或读数。[N03]
4. CL259 逐窗文件的收益列由开发集真值得出。读它不算读真值，照 CL891 的做法在开发集真值访问日志追加一条记录。[N03]

## 5 验收的性质（执行方据此写验收计划，摘要在第一次运行前记下）

- Q1 无真值、无标签。应失败的情形：脚本或其导入路径上出现标签表的打开、解锁文件的读取、真值对象的构造或拆分检查的调用。[N04]
- Q2 带的路径对得上已存结果。对 x_w 本身（不分组）走第 1 节的路径，每个系统与三系统平均的点值、带下端、带上端，等于 CL259 汇总文件 [C09] 里 `results/systems/<系统>/pairs/K6: S(F0) - N6(F0)/1_U` 与 `results/average/pairs/K6: S(F0) - N6(F0)/1_U` 的 `value`、`band/low`、`band/high`，相差不超过 1e-9 mm，且 `bootstrap_index_sha256` 相同。这个比较没有登记过的容差；1e-9 mm 是同一代码同一输入下浮点重现的量级，由我设定。期望值由脚本从汇总文件读出并记录，不手抄。保护：权重、日的城市层、重复种子或三系统平均的做法有一处不同，后面的半宽就不是登记带的半宽。应失败的情形：改用窗口等权；或把重复种子改一位。[N04]
- Q3 行对齐。逐窗文件的 `window_id` 列与 `Dev` 的 `window_id` 顺序逐行相同。应失败的情形：交换两行。[N04]
- Q4 闭合。每个系统 T 的日序列加 X 的日序列等于 x 的日序列，逐日相差不超过 1e-9 mm；每次抽取的组都在 A 之内、大小等于 round(f·|A|)。应失败的情形：组里混进一个未出手的窗口。[N04]
- Q5 可重现。同一种子序列重算前 5 次抽取，组的成员与半宽逐位相同。应失败的情形：种子序列漏掉次序号。[N04]

验收性质不过即停报，附观察值与期望值。执行方自己加的前置检查若与冻结代码或输入的实际形态矛盾，照 CL889 的规则处理 [C10]。[N04]

## 6 输入、主机与目录

本机文件及摘要见声明块；开工前用脚本逐个核对，不一致即停。CL259 的逐窗文件与汇总文件用本机这几份，上传到 241 的任务子目录后重核摘要。241 上的 v1.2 代码目录与特征目录见访问块；开工前核对 241 上 `cl162/report.py`、`cl162/core.py`、`inputs/stat_inference.py` 的摘要与声明块里本机副本的摘要相同，不同即停。[C06][C07][C08][N05]

SSH 经同一包装器 [C11]，只连 241；只用 CPU，`nice -n 19`，线程数不超过 4；先只读执行 `nvidia-smi` 与 `free -g` 并记录；脱离终端运行，留开始、结束与返回码文件。带的计算约一万次；运行时间我估计在几分钟到一个多小时之间，依据不足，不作为超时依据。为省时间给 `analyze_effect` 传可复用的索引对象属工程选择，前提是 Q2 走的是同一条调用路径并且通过。[N05]

## 7 要防的做法

- 为了让 Q2 通过去改权重、种子、容差或三系统平均的做法。Q2 不过即停报。[N06]
- 为了拿到 `band` 而构造 `Reporter` 或打开标签表。[N06]
- 用真实的位移、格或任何由动作内容得到的量来造组，或“顺便”报一个真实分组的数。[N06]
- 报第 3 节第 1 项两个固定量的点值或带端点。[N06]
- 看不懂的地方猜着做。看不懂就停下问。[N06]

## 8 授权、交付与停止

工程问题在第 4 节约束之内自行解决、重试，事后记入报告。不用 sudo，不碰别人的进程，不发信号。可以用子代理，其结论要由保存的脚本重算后才进入交付。提交检查对执行方自己未交付稿子的拒绝若属标注一类（缺标签、未标注的期望词或代码断言、手写的时间），属工程，补正后重新过检并保留被拒回执；摘要不符仍然停。[N01]

交付放在访问块的本机写入目录：报告（中文，第 3 节全部量、Q1 至 Q5 的观察值与期望值、访问日志新增条目的编号、SSH 记录编号、用时与峰值内存）、机器可读结果、脚本与验收计划及摘要、前提清单。报告带声明块并过提交检查。交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL891 派发

```access
READ   | pc  | T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md
READ   | pc  | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md
READ   | pc  | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv
READ   | pc  | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv
READ   | pc  | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv
READ   | pc  | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\core.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\report.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl894_preread_resolution_check\exec\*
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
WRITE  | 241 | /home/thsxw/cl131/cl887_flip_overlap
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md | 3be557a05f1127c151876696b9e1e661cfc6fdf0fe6b01ac094795cbd8fe2d63
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv | c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15
C04 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv | a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025
C05 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv | 9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5
C06 | sha | T5\cl162_policy_pipeline_code\code\cl162\core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C07 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C08 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C09 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b
C10 | sha | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md | 6b407684fac9d652a19f464085daf5b4b463226035e7a4863a2165c5bad98ee3
C11 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 派发的范围、收件方、负责人裁定的出处、流程与交付要求；不是对代码行为的断言
N02 | nocode | 本任务要计算的量、假分组与要报的量的定义；聚合与带的路径由 Q2 对已存结果的重现落实
N03 | nocode | 科学约束：对执行方脚本的要求
N04 | nocode | 验收性质及其必须失败的情形，由执行方的验收计划落实
N05 | nocode | 输入位置与资源安排；运行时间标明为估计
N06 | nocode | 要求执行方防范的做法
```
