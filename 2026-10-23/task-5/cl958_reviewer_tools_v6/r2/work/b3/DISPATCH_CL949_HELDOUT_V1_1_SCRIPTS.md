# 派发 CL949：留出登记 v1.1 位移份额补充文本所要求的脚本（7b 之前要定稿并跑通的部分；不读真值，不碰留出集）

级别 1 - 写脚本，并在开发集已存结果与替身数据上演练，可重做；写错的代价是执行方多跑一轮。本件不放行 7b、任何真值读取、封存或冻结。
Action: run
写于 2026-12-05 01:41（UTC+08:00），统筹会话「科研（2）」。收件方：交付了 `T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md` 的执行会话 [C01]。归属：本件的把关归审查会话「模态翻转做强」，交付发给它；统筹只看把关结果。负责人 2026-12-05 01:37 同意由统筹把这件事派给执行方；他转发本件即同意按本件执行。核对纪律按现行版本 [C02]，从其中 `---` 一行起到文末适用。[N01]

## 0 为哪句话服务，结果改变什么

留出登记 v1.1 已冻结并推送。它的补充文本 [C03] 第 6 节规定：7b 之前脚本定稿并记摘要，七项核对全部跑通；第一种位移一路在开发集的已存结果上跑，第二种位移用替身数据跑。这些脚本现在都还没有。本件把它们写出来并演练。它们跑不通，7b 不能批准。[N01]

定义、封存项、带、核对与门槛一律以补充文本 [C03] 与 v1.0 冻结件 [C04] 的原文为准。本件不重抄定义；本件与原文不一致时以原文为准，并请停下报告。[N01]

## 1 要写的五个部分

写成可以被 7b 的入口调用的模块：输入是数组与键，不在模块里写死开发集或留出集的路径。[N02]

- M1 计算：由每个系统的窗口键、三级窗口权重、S 与 N6 的出手标志、S 的输出、S0 的输出、N6 的输出，算出出手集合、两种位移、两个分点、两个大位移组、四个份额、四格的两个指标；接入增量之后算各逐窗量、各组贡献、C_x、三个超比例量、每毫米收益。出处：补充文本第 2、4、5 节。[N02]
- M2 标签之前的封存：把补充文本第 2 节“标签之前封存”一段所列各项按系统写成封存件并记摘要清单，连同它们与窗口键、账本摘要、录制－车日－城市映射的绑定。[N02]
- M3 标签之前的三项核对与合并位：补充文本第 6 节第 1 至 3 项及其增补；明细进封存件，对外给出一个合并的通过或失败位。[N02]
- M4 标签之后的四项核对：补充文本第 6 节第 4 至 7 项。[N02]
- M5 三项新带的调用层：V′、V″ 与 C_x 的两条带，照补充文本第 3 节与 v1.0 冻结件第 4.2、4.3 节，调用 CL900 所用的那份统计代码 [C10]，不改它。它是不是 v1.0 冻结件第 4 节所引的那一份，请在第 0 步对照冻结件的引文核对并写进报告；对不上就停下报告。[N02]

另交一页接口说明：每个模块的输入、输出、文件格式，7b 的入口要按什么次序调用它们，哪些输出在接入标签之前可读、哪些只封存。[N02]

## 2 两路演练

- R1 第一种位移，开发集已存结果：用 M1、M4（能用已存结果算的各项）与 M5 的日级带，在未修正基线的 S-PI-med 上重算位移最高组的各量，与你 CL900 的结果文件 [C05] 对照。输入与路径同 CL900 派发 [C06]。开发集上没有可对照的聚类带数值：聚类带跑通并报可用状态与原因即可。[N02]
- R2 第二种位移与其余各项，替身数据：替身的要求照补充文本第 6 节“7b 之前”一段。标签之前的三项、标签之后的各项，每一项都要有通过的情形和被检出的情形，被检出的情形用补充文本在该项下写明的那一种。[N02]

## 3 科学约束（不可改）

1. 不读真值：不构造真值读取对象，不调用拆分检查，不打开开发集 H5、解锁文件或标签表。[N03]
2. 不碰留出集：不打开、不列出留出集的清单、数据、动作或结果；本件的演练里没有留出集的任何输入。[N03]
3. 不做前向，不训练，不在开发集上重跑选择或 N6，不在修正后基线上做新的开发集比较；不改任何已有文件（第 5 条的访问日志追加除外）；241 上写入限于访问块里任务目录之下的新建子目录。[N03]
4. 定义、分组、容差、随机流与要核对的项照原文，不因演练结果调整，不加别的量、分组或检验。[N03]
5. CL247 逐窗文件的收益列由开发集真值得出。读它不算读真值，照 CL900 的做法在开发集真值访问日志追加一条记录。[N03]

## 4 验收的性质（执行方据此写验收计划，摘要在第一次运行前记下）

- P1 无真值、无标签、无留出集输入。应失败的情形：脚本或其导入路径上出现标签表的打开、解锁文件的读取、真值对象的构造、拆分检查的调用，或任何留出集路径。[N04]
- P2 R1 重现 CL900。每个系统与三系统平均：位移最高组的窗口数、两个份额、组贡献、出手部分贡献、超比例量的点值与日级带两端，等于 CL900 结果文件 [N90] 里的对应值；贡献、点值与带端相差不超过 1e-9 mm，重抽索引的摘要相同。容差沿用 CL900 的 Q2。期望值由脚本从结果文件读出并记录，不手抄。应失败的情形：改用窗口等权 [N90]；把等于分点的窗口归入较高组。[N04]
- P3 每项核对都能失败。七项核对各有一个通过的情形和一个被检出的情形，后者是补充文本在该项下写明的应失败情形 [N90]；出手集合为空时标签之前三项记通过。应失败的情形：某一项在它写明的故障下仍报通过。[N90]
- P4 封存件与可读输出的边界。标签之前的封存件里没有任何由标签得出的量；接入标签之前，模块对外可读的输出是合并位与退出状态，不含成员、份额、动作率或可识别全弃权的状态。应失败的情形：标准输出、日志或返回值里出现组的成员数、份额或某个系统是否出手。[N04]
- P5 带的批调用。三项另作一批，新建随机流的种子为登记值，按登记的次序为每个签名取索引束并记摘要；不导入、不推进别的目录的随机流；聚类带在最大修正方差分量不大于零时不可用并列原因。应失败的情形：与别的批共用随机流；对这三项用零宽回退。[N04]
- P6 算式闭合。逐系统的三个超比例量各等于组贡献减份额乘相应的出手部分贡献，相差不超过 1e-9 mm；两条约束的违反数按容差 1e-6 mm 计。应失败的情形：把第一种位移的份额用到第二种位移的量上。[N04]

验收性质不过即停报，附观察值与期望值。执行方自己加的前置检查若与冻结代码或输入的实际形态矛盾，照 CL889 的规则处理 [C13]；绑定的本机副本与 241 文件摘要不同而 241 摘要等于被复现那次运行的配置所记的值，照 CL895 第 3 节处理 [C14]。[N04]

## 5 输入、主机与目录

本机文件及摘要见声明块；开工前用脚本逐个核对，不一致即停。R1 的输入、241 上的代码目录与特征目录同 CL900 派发 [C06]；计算可在你 CL900 的脚本 [C07] 基础上另存新文件名修改，开头写明改动。[N05]

SSH 经同一包装器 [C15]，只连 241；只用 CPU，`nice -n 19`，线程数不超过 4；先只读执行 `nvidia-smi` 与 `free -g` 并记录；脱离终端运行，留开始、结束与返回码文件。241 上现有别的训练与演练在跑，不碰它们的进程与目录。[N05]

## 6 要防的做法

- 为了让某项性质通过去改权重、分组规则、种子、容差或核对本身。不过即停报。[N06]
- 为了拿到带而构造会打开标签表的对象。[N06]
- 用增量或任何由真值得出的量来定义分组、分点或份额。[N06]
- 把合并位之外的标签前信息打印出来“方便排查”。[N06]
- 看不懂的地方猜着做。原文读不明白、两处原文相抵、或本件与原文相抵，就停下问。[N06]

## 7 授权、交付与停止

工程问题在第 3 节约束之内自行解决、重试，事后记入报告。不用 sudo，不碰别人的进程，不发信号。可以用子代理，其结论要由保存的脚本重算后才进入交付。提交检查对执行方自己未交付稿子的拒绝若属标注一类，属工程，补正后重新过检并保留被拒回执；摘要不符仍然停。[N01]

本件不含的事：把这些模块接进 7b 的无标签套用入口。留出线的入口还没有写，会话名册里也还没有负责留出线的会话，这一步由负责人另行安排；你的接口说明就是为那一步准备的。[N01]

交付放在访问块的本机写入目录：五个部分的脚本与摘要、接口说明、验收计划及其摘要、报告（中文：P1 至 P6 的观察值与期望值、R1 的对照表、R2 各情形的结果、访问日志新增条目的编号、SSH 记录编号、用时）、前提清单。报告带声明块并过提交检查。交付后停下，把报告的路径与摘要给负责人，由他转给「模态翻转做强」。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900 派发

```access
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc  | T5\cl900_excess_over_displacement_bands\DISPATCH_CL900_EXCESS_OVER_DISPLACEMENT_BANDS.md
READ   | pc  | T5\cl900_excess_over_displacement_bands\exec\*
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
WRITE  | pc  | T5\cl949_heldout_v1_1_scripts\exec\*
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
N90 | nonacceptance | 此句描述检查规则
C01 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | sha | T5\cl900_excess_over_displacement_bands\exec\RESULTS_CL900.json | 964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8
C06 | sha | T5\cl900_excess_over_displacement_bands\DISPATCH_CL900_EXCESS_OVER_DISPLACEMENT_BANDS.md | 0b5035816bd76dac6f3bcbbfed5ea99d18f0189229376760cb4304ba74e3ef75
C07 | sha | T5\cl900_excess_over_displacement_bands\exec\excess_displacement.py | aa927fb18827f8171be10287d8483adbb57a75df514bb148523c57f039ba3384
C10 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C13 | sha | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md | 6b407684fac9d652a19f464085daf5b4b463226035e7a4863a2165c5bad98ee3
C14 | sha | T5\cl895_cl894_ruling_core_binding\RULING_CL895_CL894_CORE_BINDING.md | c5373ff00ca4670c5c5bf5bd7228d152c46a7af7dd8442a2bbb8e6fd3205dddb
C15 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 派发的范围、收件方、归属、负责人同意的出处、流程与交付要求；不是对代码行为的断言
N02 | nocode | 要写的模块与两路演练；定义以所绑的冻结原文为准
N03 | nocode | 科学约束：对执行方脚本的要求
N04 | nocode | 验收性质及其必须失败的情形，由执行方的验收计划落实
N05 | nocode | 输入位置与资源安排
N06 | nocode | 要求执行方防范的做法
```
