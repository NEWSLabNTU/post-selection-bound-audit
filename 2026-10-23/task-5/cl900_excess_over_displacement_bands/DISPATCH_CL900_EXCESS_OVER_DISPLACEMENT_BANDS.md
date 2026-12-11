# 派发 CL900：未修正基线上“收益超出位移质量份额的部分”，补登记带（不读真值）

级别 1 - 由已存结果做的开发集描述量，可重做；写错的代价是执行方多跑一轮。本件不放行真值读取、封存或冻结。
Action: run
写于 2026-12-04 20:36（UTC+08:00），审查会话「模态翻转做强」。收件方：交付了 `T5\cl894_preread_resolution_check\exec\REPORT_CL894.md` 的执行会话 [C01]。负责人转发本件即同意按本件执行。核对纪律按现行版本 [C02]，从其中 `---` 一行起到文末适用。[N01]

## 0 为哪句话服务，结果改变什么

论文句子（开发集，未修正基线，探索性）：选择的兑现收益大体落在位移所在之处。一个窗口的收益绝对值不超过所选输出的位移，所以位移大的组承载更多收益有一部分是几何必然。审查方用已存文件自算的点值是：位移最高的五分之一占位移质量约 61%、承载收益约 72%，超出部分约 0.97 mm，第三个系统约为零。这些点值没有带，也未经执行方复核。[N01]

负责人 12-04 20:34 的裁定（原话“我决定做，并且可以迅速安排”）：让执行方给这个超出部分补带。带的结果决定这句话能否写成“多于按位移成比例”，还是停在“与按位移成比例分不开”。[N01]

## 1 定义

对每个系统、每个策略（S-PI-med、S-PI-mean）：[N02]

- A 是该策略出手的窗口；U_w 取 CL247 逐窗文件的 `<策略>|U_w` 列 [C03][C04][C05]；d_w 取 CL891 逐窗文件的 `d_0_mm` 列，格取其 `cell` 列 [C06]。[N02]
- α_w 取 v1.2 的 `Dev` 对象的 `alpha` [C07]。[N02]
- 对 A 的子集 G：位移质量份额 σ_G 等于 G 内 α_w·d_w 之和除以 A 内 α_w·d_w 之和；权重份额 π_G 等于 G 内 α_w 之和除以 A 内 α_w 之和。[N02]
- 超比例量的逐窗值 V_w = U_w·1[w∈G] − σ_G·U_w·1[w∈A]，A 之外为 0。[N02]
- 三个组：位移最高的五分之一（分组规则与 CL891 相同：在 A 上取 d_w 的线性 80% 分点，等于分点的归较低组）；格为 `10` 的窗口；格为 `11` 的窗口。[N02]

聚合与带照 CL894 已验收的同一条路径 [C08]：逐窗值经 `agg3`（2,915 个窗口，不设保留掩码）得到日序列与均值；带照 `Reporter.band` 的做法调用登记的 `analyze_effect`，参数取 `Options` 的默认值 [C09][C10]；三系统平均先把三个系统的日序列逐日取算术平均再做带。不得构造 `Reporter`。[C09][N03]

σ_G 与 π_G 由不含真值的量算出，在带的计算里当作常数。[N02]

## 2 要报的量

对每个策略、每个组，每个系统与三系统平均：[N02]

1. 组的窗口数、π_G、σ_G。三系统平均一栏的 π_G、σ_G 用三个系统分子的平均除以分母的平均。[N02]
2. 该组的贡献（U_w·1[G] 的三层均值）与出手部分的贡献（U_w·1[A] 的三层均值），点值。[N02]
3. 超比例量：点值、带下端、带上端、半宽。[N02]
4. 每毫米位移的收益：该组的贡献除以该组的 α_w·d_w 之和，以及全部出手窗口的同一比值，点值。[N02]

另报一项核对用的计数：每个系统、每个策略里 |U_w| 大于 d_w 加 1e-6 mm 的出手窗口数。[N02]

报告给定义、数字与核对，不解读，不写建议。[N01]

## 3 科学约束（不可改）

1. 不读真值：不构造真值读取对象，不调用拆分检查，不打开开发集 H5、解锁文件或标签表。[N03]
2. 不做前向，不训练，不改任何已有文件；241 上写入限于访问块里的任务目录之下的新建子目录。[N03]
3. 定义、分组与要报的量照第 1、2 节，不因结果调整；不加别的分组、检验或对照。[N03]
4. CL247 逐窗文件的收益列由开发集真值得出。读它不算读真值，照 CL894 的做法在开发集真值访问日志追加一条记录。[N03]

## 4 验收的性质（执行方据此写验收计划，摘要在第一次运行前记下）

- Q1 无真值、无标签。应失败的情形：脚本或其导入路径上出现标签表的打开、解锁文件的读取、真值对象的构造或拆分检查的调用。[N04]
- Q2 带的路径对得上已存结果。对 U_w·1[A]（即该策略的兑现收益）走第 1 节的路径，每个系统与三系统平均的点值、带下端、带上端，等于 CL247 汇总文件 [C11] 里 `results/section2/<系统或 average>/decomposition|<策略>/U` 的 `value`、`band/low`、`band/high`，相差不超过 1e-9 mm，且 `bootstrap_index_sha256` 相同。容差沿用 CL894 的 Q2，由我设定。期望值由脚本从汇总文件读出并记录，不手抄。应失败的情形：改用窗口等权；或把重复种子改一位。[N04]
- Q3 组对得上 CL891。每个系统、每个策略：位移最高组的窗口数与贡献等于 CL891 结果文件 [C12] 里 `systems/<系统>/<策略>/quintiles` 第五项的 `n` 与 `U`；两个格的窗口数与贡献等于同处 `cells/<格>` 的 `n` 与 `U`；贡献相差不超过 1e-9 mm。应失败的情形：把等于分点的窗口归入较高组。[N04]
- Q4 行对齐与闭合。CL247 逐窗文件的 `window_id` 列与 `Dev` 的顺序逐行相同；CL891 逐窗文件里每个系统、策略的窗口集合等于该策略出手窗口的集合；超比例量的点值等于该组贡献减 σ_G 乘出手部分贡献，相差不超过 1e-9 mm。应失败的情形：漏掉一个出手窗口。[N04]

验收性质不过即停报，附观察值与期望值。执行方自己加的前置检查若与冻结代码或输入的实际形态矛盾，照 CL889 的规则处理 [C13]；绑定的本机副本与 241 文件摘要不同而 241 摘要等于被复现那次运行的配置所记的值，照 CL895 第 3 节处理 [C14]。[N04]

## 5 输入、主机与目录

本机文件及摘要见声明块；开工前用脚本逐个核对，不一致即停。CL247 的逐窗文件与汇总文件、CL891 的逐窗文件与结果文件用本机这几份，上传到 241 的任务子目录后重核摘要。241 上的 v1.2 代码目录与特征目录同 CL894；三份代码的摘要与声明块相同 [C07][C09][C10]。计算脚本可在已验收的 CL894 脚本 [C08] 基础上另存新文件名修改，开头写明改动。[N05]

SSH 经同一包装器 [C15]，只连 241；只用 CPU，`nice -n 19`，线程数不超过 4；先只读执行 `nvidia-smi` 与 `free -g` 并记录；脱离终端运行，留开始、结束与返回码文件。带的计算不到一百次；CL894 约一万次用了 1 分 12 秒 [C01]，本件估计在一分钟以内，是估计。[N05]

## 6 要防的做法

- 为了让 Q2 或 Q3 通过去改权重、分组规则、种子或容差。不过即停报。[N06]
- 为了拿到 `band` 而构造 `Reporter` 或打开标签表。[N06]
- 用 U_w 或任何由真值得出的量来定义分组或 σ_G。[N06]
- 看不懂的地方猜着做。看不懂就停下问。[N06]

## 7 授权、交付与停止

工程问题在第 3 节约束之内自行解决、重试，事后记入报告。不用 sudo，不碰别人的进程，不发信号。可以用子代理，其结论要由保存的脚本重算后才进入交付。提交检查对执行方自己未交付稿子的拒绝若属标注一类，属工程，补正后重新过检并保留被拒回执；摘要不符仍然停。[N01]

交付放在访问块的本机写入目录：报告（中文，第 2 节全部量、Q1 至 Q4 的观察值与期望值、访问日志新增条目的编号、SSH 记录编号、用时）、机器可读结果、脚本与验收计划及摘要、前提清单。报告带声明块并过提交检查。交付后停下。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL894 派发

```access
READ   | pc  | T5\cl894_preread_resolution_check\exec\REPORT_CL894.md
READ   | pc  | T5\cl894_preread_resolution_check\exec\preread_resolution.py
READ   | pc  | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md
READ   | pc  | T5\cl895_cl894_ruling_core_binding\RULING_CL895_CL894_CORE_BINDING.md
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261006.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261007.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261008.csv
READ   | pc  | T5\cl247_bias_audit_native_rerank\results\real\out\SUMMARY.json
READ   | pc  | T5\cl891_gain_by_flip_cell\exec\WINDOWS_CL891.csv
READ   | pc  | T5\cl891_gain_by_flip_cell\exec\RESULTS_CL891.json
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\cl162\report.py
READ   | pc  | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl900_excess_over_displacement_bands\exec\*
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
C01 | sha | T5\cl894_preread_resolution_check\exec\REPORT_CL894.md | cc9718b84b3760587ef60a834b36146ec9374cafc88758ed2d7928756bbf21fb
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261006.csv | 00d8b15f0d658b122447d6b03998dc48e2ef68c5244dcd224d495dc3bef9c341
C04 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261007.csv | a5ced2feb484be1c4e32a3933c5810d31070fbc51303e1f22c8eaf6d58af2ade
C05 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\PER_WINDOW_s20261008.csv | 1d36c4ffb6e695a8a481876b904fca2fc01f267b6f126550baf4a1f80d75b517
C06 | sha | T5\cl891_gain_by_flip_cell\exec\WINDOWS_CL891.csv | 8b54d3c53cae9e82c4dccdb561e7d90cc6fe83394b92523db576c54442ab9b88
C07 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C08 | sha | T5\cl894_preread_resolution_check\exec\preread_resolution.py | 55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d
C09 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C10 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C11 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\SUMMARY.json | fa78d9fda529a4f5e709f156696712abba6bd14fb72835e96de590d112465bdc
C12 | sha | T5\cl891_gain_by_flip_cell\exec\RESULTS_CL891.json | 5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a
C13 | sha | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md | 6b407684fac9d652a19f464085daf5b4b463226035e7a4863a2165c5bad98ee3
C14 | sha | T5\cl895_cl894_ruling_core_binding\RULING_CL895_CL894_CORE_BINDING.md | c5373ff00ca4670c5c5bf5bd7228d152c46a7af7dd8442a2bbb8e6fd3205dddb
C15 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 派发的范围、收件方、负责人裁定的出处、流程与交付要求；审查方自算的点值标明未经复核；不是对代码行为的断言
N02 | nocode | 本任务要计算的量的定义；聚合与带的路径由 Q2 对已存结果的重现落实，分组由 Q3 对 CL891 的重现落实
N03 | nocode | 科学约束：对执行方脚本的要求
N04 | nocode | 验收性质及其必须失败的情形，由执行方的验收计划落实
N05 | nocode | 输入位置与资源安排；运行时间标明为估计
N06 | nocode | 要求执行方防范的做法
```
