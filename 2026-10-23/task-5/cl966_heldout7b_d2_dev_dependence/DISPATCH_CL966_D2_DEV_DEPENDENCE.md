# 派发 CL966：开发集依赖诊断 D2（F1 规格的 D-dev 部分），先只读找输入，找到再算

Tier 1 - 在开发集已存结果上重抽，可重做；写错的代价是执行方多跑一轮。本件不放行任何真值读取、留出集访问、封存或 7b 批准。
Action: run
写于 2026-12-05 15:28，会话「留出线7b」。收件方：一个新开的执行会话，负责人按本件开会话即可，会话名建议为「D2诊断」。归属：本件由会话「留出线7b」把关，交付发给它；把关之后结果交负责人签字。负责人 15:17 把执行会话交给本会话来填 [C01]；他转发本件即同意按本件执行。[N01]

## 0 为哪句话服务，结果改变什么

7b 的凭据清单第 2 项是 D2 的执行及审定记录 [C02]。负责人 10-31 10:20 已定它必须在 7b 放行前完成、绑定证据并签字 [C03]。D2 是 F1 规格定义的开发集描述性方差比与留一影响范围 [C04]；正式总体推断无论结果如何都保持关闭，未检出依赖也不开门 [C05]。它进论文的方式是描述留出集名义带所忽略的车辆与日期依赖有多大。[N01]

## 1 第 1 步：只读找输入（先做，结果单独报）

D2 的输入是开发集 40 个车日上、每个系统的四维日级收益向量 (θ1, θ2, θ3, θ4) [C06]，它来自策略阶段的真实运行 CL231 [C07]。按下列次序只读查找：[N02]

1. 本机 `T5\cl231_policy_stage_real_run\results\` 下各文件。[N02]
2. 241 上 CL231 的运行目录 `/home/thsxw/cl131/policy_real_cl231/`（报告第 6 行记它只写这个目录 [C08]），解锁子目录除外。[N02]

找到逐车日的 θ 贡献（或可由冻结的报告代码不读标签表就复算它的已存逐窗收益），就进入第 2 步；读这类由开发集真值得出的已存结果，照 CL900 与 CL949 的做法在开发集真值访问日志追加一条记录 [C09]。若只有读真实标签表（经解锁）才能得到它，停下报告：写明缺的是哪一层、需要读哪张表，不读。那是一次真值访问，要负责人另行放行。[N02]

## 2 第 2 步：照 F1 规格计算

方法、参数、退化规则与披露一律照 F1 规格 [C04] 与 11-02 14:40 的裁定 [C10]，本件不重抄；不一致以原文为准并停下问。下面三点是本会话对原文未写明之处的约束，交付时请列出：[N03]

- 随机流：三种方案各自新建 PCG64(20261021) 并记录。原文写“分别建立并记录各方案的随机流” [C11]，留出登记对每个 θ 效应也是各自新建同种子的流 [C12]，照这个先例。[N03]
- 范围：每个系统各算一次，另在三个系统共同支持的车日上先逐日平均三份贡献再算一次；原文没有写三系统均值，这是本会话加的，把关时由负责人确认。[N03]
- 正对照：重抽之前先由日级向量按日等权复算四个 θ 的点值，与 CL231 报告所记的三系统点值 [C13] 及本机结果文件 [C14] 对照，相差不超过 1e-9 mm 才继续。[N03]

## 3 科学约束（不可改）

1. 不打开开发集 H5、真实标签表、解锁文件；不构造真值读取对象；不调用拆分检查。[N04]
2. 不碰留出集、confirmation 或 sealed 的任何东西。[N04]
3. 不做前向、不训练、不重拟合任何策略；不改任何已有文件（访问日志的追加除外）。[N04]
4. 方案、次数、种子、SE 与方差比的定义、NA 规则照原文，不因结果调整，不加别的检验或区间。[N04]

## 4 验收的性质（执行方据此写验收计划，摘要在第一次运行前记下）

- P1 输入正确：日级向量复算的四个 θ 点值与 CL231 所记相同（第 2 节正对照）。应失败的情形：车日内录制不等权或窗口未先在录制内平均 [N05]。
- P2 重抽单位与均值：replicate 均值等于带重数的日贡献之和除以本次实际抽到的日实例总数 [C15]。应失败的情形：固定除以原日数 N，或先算簇均值再簇等权 [N05]。
- P3 随机流与次数：每种方案新建流、10,000 次、同一方案内四个 θ 共用同一组索引。应失败的情形：四个 θ 各抽各的 [N05]。
- P4 退化与 NA：照原文第 5 节记 NA 并写原因，不删 replicate、不补抽、不填零 [C16]。应失败的情形：把非有限 replicate 丢掉后再算 SE [N05]。
- P5 披露：城市未知组单列，Boston 的固定披露附在全部 2A 与车辆方差比结果上 [C17]。应失败的情形：漏掉固定披露 [N05]。

## 5 给新会话的工作约定

- T5 = `D:\Codex\2026-10-23\task-5`；文件夹权限只申请这一个。设备端不能删除文件；已交付或已发出的文件不改，改正出新文件名。[N06]
- 受保护的名字：名字里含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的文件或文件夹，以及 T5 顶层以 _s 结尾或编号后紧跟 s 的文件夹，一律不打开、不列内容、不 grep；规则全文见统筹交接第 1 节 [C18]。开发集真值访问日志由你按第 1 步的规定追加，追加前后各记一次摘要与末条编号，不读其中别的条目的内容。[N06]
- 不在 T5 根目录做递归 find、grep 或 ls -R；只在访问块点名的目录里查，并加 timeout。[N06]
- SSH 经包装器 [C19]，只连 241；先只读执行 `nvidia-smi` 与 `free -g` 并记录；只用 CPU，`nice -n 19`，线程数不超过 4；脱离终端运行，留开始、结束与返回码文件。241 上有别的任务在跑，不碰它们的进程与目录。[N06]

## 6 授权、交付与停止

工程问题在第 3 节约束之内自行解决、重试，事后记入报告。不用 sudo，不碰别人的进程，不发信号。可以用子代理，其结论要由保存的脚本重算后才进入交付，交付附子代理的调用范围记录。提交检查对你自己未交付稿子的拒绝若属标注一类（缺 C 或 N 标签、未标注的期望词或代码断言、手写时刻），属工程：补正或改写措辞（不改实质与判据）后重新过检，保留被拒回执并列出改动行；摘要不符仍然停。检查纪律照现行版本 [C20]。看不懂的地方不要猜，停下问。[N01]

交付放在访问块的本机写入目录：第 1 步的查找记录（查了哪些路径、找到什么）、计算脚本与摘要、验收计划及其摘要、结果文件（每个系统与三系统均值的四个 θ：三种方案的 SE、两个方差比、2E 的变化范围与最大影响单元、NA 及原因）、报告（中文：P1 至 P5 的观察值与期望值、访问日志新增条目编号、SSH 记录编号、用时）。报告带声明块并过提交检查。交付后停下，把报告的路径与摘要给负责人，由他转给「留出线7b」。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900 与 CL949 派发
```access
READ   | pc  | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md
READ   | pc  | T5\plan_2026-10-31_first_training\RULINGS_2026-11-02_1440_D1_D2.md
READ   | pc  | T5\plan_2026-10-31_first_training\f1_facts\*
READ   | pc  | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md
READ   | pc  | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc  | T5\cl231_policy_stage_real_run\REPORT_CL231.md
READ   | pc  | T5\cl231_policy_stage_real_run\results\*
READ   | pc  | T5\cl162_policy_pipeline_code\code\*
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py
READ   | pc  | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md
READ   | pc  | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl966_heldout7b_d2_dev_dependence\exec\*
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
WRITE  | 241 | /home/thsxw/cl131/cl966_d2
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```
```claims
C01 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 7 | contains "执行会话：（由你填）"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 289 | contains "dev 依赖诊断 D2 的执行及审定记录"
C03 | line | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md | 11 | contains "必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字"
C04 | sha | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0
C05 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 74 | contains "D2 未检出依赖不自动开门"
C06 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 23 | contains "每个 vehicle-day 携带同一个四维日级收益向量"
C07 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C08 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 6 | contains "241 只写新建目录"
C09 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 36 | contains "照 CL900 的做法在开发集真值访问日志追加一条记录"
C10 | sha | T5\plan_2026-10-31_first_training\RULINGS_2026-11-02_1440_D1_D2.md | b03344cf1a578a7167de04694b09a24afa2d678fe82917f60c8fa4de5a7aba0c
C11 | line | T5\plan_2026-10-31_first_training\RULINGS_2026-11-02_1440_D1_D2.md | 29 | contains "分别建立并记录各方案的随机流"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "每个进入重抽的 θ 效应各自新建 PCG64(20261021)"
C13 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 106 | contains "−1.0058710909463209"
C14 | sha | T5\cl231_policy_stage_real_run\results\runs\own\report_P7.json | e6ab9d689eeaa9ac9c6090aafe93f607a910ec9cef93114b6423c978b37385e3
C15 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 36 | contains "本次实际抽到的日实例总数"
C16 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 47 | contains "不删除异常 replicate、不补抽、不填零"
C17 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 56 | contains "**固定披露**"
C18 | line | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | 21 | contains "A. 名字里含下列任何一词的文件或文件夹"
C19 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 派发的范围、收件方、归属、负责人原话的出处、流程与交付要求；不是对代码行为的断言
N02 | nocode | 第 1 步的查找范围与停止条件
N03 | nocode | 本会话对原文未写明之处的约束，交付时列出，把关时由负责人确认
N04 | nocode | 科学约束：对执行方脚本的要求
N05 | nonacceptance | 验收性质与应失败的情形由执行方的验收计划落实，期望值由脚本从原文读出
N06 | nocode | 新会话的工作约定
```
