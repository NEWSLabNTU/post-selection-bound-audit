# 派发 CL965：留出集无标签套用入口（第一阶段：接标签之前的全部步骤），并用冻结拟合入口产出的替身交接物走通一遍

Tier 1 - 写代码并在替身与开发集无标签输入上演练，可重做；写错的代价是执行方多跑一轮，或盲终拟合在交接物缺字段时被迫重拟合。本件不放行 7b、任何真值读取、封存、真实拟合或留出集访问。
Action: run
写于 2026-12-05 15:27，会话「留出线7b」。收件方：交付了 `T5\cl949_heldout_v1_1_scripts\exec_r2\REPORT_CL952.md` 的执行会话 [C01]。归属：本件由会话「留出线7b」把关，交付发给它。负责人 15:17 把执行会话交给本会话来填 [C02]；他转发本件即同意按本件执行。[N01]

## 0 为哪句话服务，结果改变什么

论文主句是留出录制上冻结的 N6 相对冻结校准的收益与 S 相对 N6 的增量 [C03]。要在留出集上算它，接标签之前的动作、参照、供体映射与封存必须由一个没有真值能力的入口生成 [C04]。这个入口还不存在：盲终拟合规格 v0.2 的待写清单第 2 项就是它 [C05]，CL449 的代码只做拟合 [C06]。负责人定了：盲终拟合的真实运行排在这个入口用冻结拟合入口产出的替身交接物走通一遍之后 [C07]。本件就是那一遍，外加入口本身。[N01]

## 1 要写的部分

规格以盲终拟合规格 v0.2 第 6 节第 1 至 8 项为准 [C08]，本件不重抄；与规格或冻结登记原文不一致时以原文为准，并停下报告。[N02]

- A1 无标签套用入口：规格第 6 节的入口约定 [C04] 与第 1 至 8 项。受保护构建与资格检查（第 1 项）写成独立进程，本件只在替身数据上跑它；它要接上登记 11.21 的四项绑定，即独立的录制到锚点枚举器、时间网格与场景配置、键序列化、独立覆盖比较器 [C09][C10]。[N02]
- A2 位移份额的标签前封存：按 v1.1 模块的接口说明的入口次序调用它们 [C11]；传入的三级权重须在双精度下按冻结件第 1.2 节算出 [C12]；输入出错的失败与三项核对的失败在封存件里分开记 [C13]；接标签之前对外可读的是合并位与退出状态 [C14]。[N02]
- A3 接口说明：入口读哪些输入、写哪些封存件、对外可读什么；交接物的哪些字段被入口读到，逐个对应到规格第 3 节的表。[N02]

本件不含：接标签之后的分析代码（十二项带目录与 θ 的调用层、各报告表、逐动作评分的保留），那是第二阶段，另发派发；留出集的真实构建，那在 7b 获批之后。[N01]

## 2 演练

- R1 替身交接物：在 241 上用冻结的拟合入口 v5（部署包 [C15]，可执行文件清单 [C16]）按 CL449 报告第 4 节的演练方式 [C17]（真实无标签输入，替身标签，不构造真值读取器）为三个系统各产出一份交接物，放在本任务目录下的新运行根里。冻结包的字节不改。[N02]
- R2 走通：A1 读这三份交接物，在开发集的无标签输入（账本、缓存、特征）上当作替身留出批，一直走到第 8 项的标签前封存 [C18]。另加一个合成批，每个车日一个录制，使录制内匹配就是车日内匹配（登记第 6.5 节的留出集情形）。[N02]
- R3 交接物够不够：列出 A1 从交接物读的每个字段；若某个字段在冻结交接物里不存在或形状不符，停下报告，不填默认值。这一项决定盲终拟合要不要先改拟合入口，它的结果单列在报告最前面。[N02]

## 3 科学约束（不可改）

1. 不读真值：不构造真值读取对象，不调用拆分检查，不打开开发集 H5、解锁文件、标签表或任何逐窗收益文件。[N03]
2. 不碰留出集：不打开、不列出留出集的清单、数据或结果；本件没有任何留出集输入。[N03]
3. 不做新的前向、不训练、不做真实盲拟合；R1 只用替身标签。不在开发集上算任何收益、比率或表现。[N03]
4. 冻结的拟合入口、冻结核心与 v1.1 模块的字节不改；套用所用的数值门槛、校准表、标准化、主轴与系数一律取自交接物，不在批上重取分位或重拟合 [C08]。[N03]
5. 供体、两种匹配、分位与缺失的分支照登记与规格原文，不因演练结果调整 [C19][C20]。[N03]

## 4 验收的性质（执行方据此写验收计划，摘要在第一次运行前记下）

- P1 入口没有真值能力：套用进程对开发集 H5、场景未来轨迹、解锁、评分与离线动作标签没有读句柄或文件权限，并由实际读集证明 [C04]。应失败的情形：入口或其导入路径上出现真值对象构造、拆分检查调用或 H5 目标字段的读取 [N04]。
- P2 数值全取自交接物：校准、门槛、标准化与系数逐个与交接物相等，批上不重取。应失败的情形：在替身批上重算门槛分位 [N04]。
- P3 交接物字段齐全（即 R3）。应失败的情形：入口在缺字段时用默认值继续 [N04]。
- P4 供体映射照登记第 11.19 节与规格第 6 节第 4 项 [C19][C20]。应失败的情形：先取共用的前 20 个候选再过滤，或从同一车日取供体 [N04]。
- P5 两种匹配与分位照规格第 6 节第 5、6 项 [C21][C22]。应失败的情形：同分不按窗口编号的 UTF-8 字节序拆，或 W 的候选池不要求难度分数有限 [N04]。
- P6 位移份额的标签前封存：权重在双精度下复算并核对，可读输出只有合并位与退出状态 [C12][C14]。应失败的情形：换成窗口等权，或在标准输出里打印组成员数 [N04]。
- P7 四项绑定：期望键由枚举器从录制与冻结配置独立导出，不从 H5 或既有 ego 清单反推；两侧分别查重、按两个方向核对 [C10]。应失败的情形：只做一个方向的比较 [N04]。
- P8 标签前封存齐全：规格第 6 节第 8 项所列各项都封存并记摘要 [C18]；暴露标志与两档历史命中键来自另行绑定的暴露管线，本件只留接口并用替身。应失败的情形：缺 M2 映射的摘要仍报封存成功 [N04]。

验收性质不过即停报，附观察值与期望值。期望值由脚本从冻结原文或交接物读出并记录，不手抄。[N04]

## 5 第 1 步（只读，与开工前的摘要核对一起报）

在 241 上只读记录：`nvidia-smi`、`free -g`、`df -h /mnt/evo /home`；241 上 CL449 v5 的部署目录与冻结清单 [C16] 是否同字节。`df` 的结果交「留出线7b」，用于和统筹对齐 7b 之后留出集 H5 重建的盘与时间（负责人 15:17 第 4 条 [C23]）；本件不在 /mnt/evo 写任何东西。[N05]

## 6 输入、主机与目录

本机文件及摘要见声明块；开工前用脚本逐个核对，不一致即停。241 上的无标签输入（三个系统的正式账本、共用缓存、策略特征、冻结代码目录）与 CL449 报告第 10 节所列相同 [C24]。SSH 经同一包装器 [C25]，只连 241；先只读执行第 5 节各项；只用 CPU 时 `nice -n 19`，线程数不超过 4；R1 的拟合入口按 CL449 报告第 8 节的运行环境 [C26]，要用卡时先看 `nvidia-smi`，不挤别人的显存；脱离终端运行，留开始、结束与返回码文件，断线后能续跑。241 上现有别的任务在跑，不碰它们的进程与目录。[N05]

可预见的失败与处置：替身生成器、演练脚本或你自己的检查脚本出错，属工程，修正后另存新文件名、重跑一次并在报告里列出；冻结入口在替身模式下报 REFUSED 或 FAILED、交接物缺字段、任一验收性质不过，停下报告。[N05]

## 7 要防的做法

- 为了让某项性质通过去改权重、分组、种子、门槛、核对本身，或改冻结包的字节。不过即停报。[N06]
- 为了方便排查而打印合并位之外的标签前信息，或打开替身之外的封存物。[N06]
- 看不懂的地方猜着做。规格读不明白、两处原文相抵、或本件与原文相抵，就停下问。[N06]

## 8 授权、交付与停止

工程问题在第 3 节约束之内自行解决、重试，事后记入报告。不用 sudo，不碰别人的进程，不发信号。可以用子代理，其结论要由保存的脚本重算后才进入交付，交付附子代理的调用范围记录。提交检查对你自己未交付稿子的拒绝若属标注一类（缺 C 或 N 标签、未标注的期望词或代码断言、手写时刻），属工程：补正或改写措辞（不改实质与判据）后重新过检，保留被拒回执并列出改动行；摘要不符仍然停。检查纪律照现行版本 [C27]。[N01]

交付放在访问块的本机写入目录：入口代码与摘要、接口说明、验收计划及其摘要、R1 至 R3 的记录、第 5 步的只读读数、报告（中文：最前面是 R3 的结论，然后 P1 至 P8 的观察值与期望值、SSH 记录编号、用时）、前提清单。报告带声明块并过提交检查。交付后停下，把报告的路径与摘要给负责人，由他转给「留出线7b」。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900 与 CL949 派发
```access
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md
READ   | pc  | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md
READ   | pc  | T5\cl449_heldout_blind_fit_entry\deploy\*
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\*
READ   | pc  | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2\*
READ   | pc  | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md
READ   | pc  | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md
READ   | pc  | T5\cl964_heldout7b_rulings_1517\RULINGS_2026-12-05_1517_heldout7b.md
READ   | pc  | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt
READ   | pc  | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl965_heldout7b_apply_entry\exec\*
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ledger
READ   | 241 | /home/thsxw/cl131/formal_s20261007/cache_v2
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
READ   | 241 | /home/thsxw/cl131/cl449_blindfit
WRITE  | 241 | /home/thsxw/cl131/cl965_apply_entry
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\REPORT_CL952.md | 2c4f5af66f3cc00bd655bcc3132a58d3485eae83b726d3679a2865d71aa936f2
C02 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 7 | contains "执行会话：（由你填）"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "主终点为 N6 − C-med"
C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "It must have no read handle or filesystem permission to the source H5"
C05 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 157 | contains "A hash-bound apply worker with no truth capability"
C06 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 328 | contains "bound separately by the label-free apply entry"
C07 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 5 | contains "盲终拟合真实运行排在"
C08 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C09 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "the independent recording-to-anchor enumerator, grid/scene config, key serializer and coverage comparator"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 343 | contains "由已绑定枚举器从获批录制及冻结时网"
C11 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\INTERFACE.md | 13 | contains "**入口次序。**"
C12 | line | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 36 | contains "权重核对按双精度"
C13 | line | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 78 | contains "7b 的入口应当把两种失败在封存件里分开记"
C14 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "接入标签之前可读的是一个合并的通过或失败位"
C15 | exec | T5\cl449_heldout_blind_fit_entry\deploy\deploy_cl449_v5.tar | 52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b
C16 | sha | T5\cl449_heldout_blind_fit_entry\deploy\SHA256SUMS_deploy_v5.txt | 31888eb570594bf376841b730183bf4846e6bf98f2c1b1770fcd5a822e9e6565
C17 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 209 | contains "## 4. 确定性演练"
C18 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "8. Before **one** label join"
C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 330 | contains "3. 每次以“本系统合格供体掩码加当前受体”调用绑定的"
C20 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 100 | contains "4. Build M2 maps **per seed**"
C21 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 101 | contains "5. Score P_diff on held-out replaceables"
C22 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 102 | contains "6. For P_diff, form window-equal type-7"
C23 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 6 | contains "241 那块盘"
C24 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 384 | contains "**241（读，全部无标签）：**"
C25 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C26 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 329 | contains "## 8. 建议绑定的运行环境"
C27 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 派发的范围、收件方、归属、负责人原话的出处、流程与交付要求；不是对代码行为的断言
N02 | nocode | 要写的部分与演练；定义以所绑的规格与冻结原文为准
N03 | nocode | 科学约束：对执行方脚本的要求
N04 | nonacceptance | 验收性质与应失败的情形由执行方的验收计划落实，期望值由脚本从原文读出
N05 | nocode | 第 1 步只读项、输入位置与资源安排、可预见失败的处置
N06 | nocode | 要求执行方防范的做法
```
