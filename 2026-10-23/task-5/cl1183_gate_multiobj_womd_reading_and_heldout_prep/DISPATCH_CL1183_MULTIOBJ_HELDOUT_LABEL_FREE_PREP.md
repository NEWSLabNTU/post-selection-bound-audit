# 派发 CL1183：AutoBot 多对象，nuPlan 留出集。先做不用标签的全部准备，交我写走查和签字单（本件不开标签）

Tier 1 - 判错的代价：准备件有错而没查出，会把留出集那一次追加访问花在错的程序上；恢复途径：本件全部不用标签，可重做；开标签另由负责人签字、我照摘要批准 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 13:20，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1178 的会话（AutoBot 多对象 WOMD 正式运行）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]
SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本 [N01]

转发即可执行 [N01]。**WOMD 那一份已收货**，判读在同目录的把关记录 [C03]。**本件不批准：** 打开留出集 H5 的任何内容；往留出集访问记录写字；改任何已封存或已冻结的文件 [N01]。

## 0 服务哪句话

主线后半：决策时能兑现的，基本等于同等信息下对输出的修正；一次换多个对象时还成不成立 [C04]。负责人已同意留出集为多对象只再访问一次，已登记的结果不重算、不替换 [C05]。

## 1 与 WOMD 不同的地方（先看这一节）

1. **决策时臂在开标签前就能全部做完。** 留出集用盲终拟合交接物里的一套全开发集参数，没有折；r̂ 可以不用标签重算 [C06]。所以 S_k 的挑选、真实前向、输出轨迹，全部先算好并封存；开标签之后只剩打分 [C07][N01]。
2. **标签来源不同。** 标签是留出 H5 里每窗前 30 帧，读取器已有一份 [C08]。它把访问目的写成了固定文字（第 39 行），又绑定了上一次的放行单格式 [C09]。这一次是第二次访问，这句话会不实，所以要出一个新版本，只改目的文字和所绑的封存清单、放行单，检查次序不动 [N01]。
3. **判读用留出集登记的两条带和 Δ** [C10]。聚合是车日等权，共 243 个车日 [C11]。
4. 三份账本、缓存、交接物、封存包都在 241 的 `/home/thsxw/cl999_ho7b_decision` 下 [C12][C13]。

## 2 要做的事

**第 1 步（只读，先报）。** 核对三份账本、缓存、三份交接物、两个封存包、供体映射仍在，摘要等于登记值 [C12][C14][C15]。留出 H5 只许 `stat`，不许打开、不许算摘要 [N01]。另报一个我不知道的数：新账本的批次排法，从账本头读出 [N01]。缺一样就停下报我 [N01]。

**第 2 步，写程序。** 从 WOMD 的 v4 代码移过来 [C16]。开标签前一个程序，开标签后一个程序 [N01]。

**第 3 步，跑开标签前的部分**（真实账本、真实模型）：挑选、前向、封存 S_k 和随机删除的组合；封存清单的摘要写进交付 [N01]。

**第 4 步，用合成标签演练整条链**，照正式的进程布局和次序；起跑、采证、退出报告照搬 WOMD 第 4 版的做法 [C17][C18]。

## 3 性质（验收计划由你写，期望值由你从代码和已存输出读出）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C19] |
|---|---|---|---|
| Q-1 | 照账本自己的批次排法重跑抽定的窗口（每颗 500 窗，抽法先写定），六个模态的轨迹和概率与账本逐位相同 [N01] | 组合前向与账本在同一把尺上 | 故意接错槽位、候选、窗口各一次 |
| Q-2 | 一个动作的决策时臂走多对象的同一段代码，出手的窗口、所选动作、输出轨迹与封存包里的 S 逐位相同，三颗、全部窗口 [C20] | 参数、r̂、符号都接对 | 基线、误差、位移、评分器四种符号各接反一次 |
| Q-3 | 重算的 N6、C-med 输出与封存包逐位相同 [N01] | 主读数的另一半 | 换一颗的封存包 |
| Q-4 | 开标签后的打分代码，在同一份合成标签上，与上次正式入口用的打分代码给出逐位相同的 S、N6、C-med 逐窗误差 [C21] | 打分口径与登记一致 | 合成标签错一帧 |
| Q-5 | 开标签后第一件事：S − N6 与 N6 − C-med 的三系统和逐系统点值、两条带，与登记汇总逐位相同；不同就停，不写多对象结果 [C22] | 读到的是同一份标签 | 合成标签下给一个改错的参照值 |
| Q-6 | 标签只留在内存；逐帧误差、r̂ 不写盘、不进管道、不进日志；前向子进程看不见标签、账本和运行目录 [C23] | 科研（6）12-11 定的做法 | 子进程尝试打开合成标签 |
| Q-7 | S_k 的主结果先写出、封存，之后才做事后臂、安慰剂臂、多删除；后者任何失败不影响前者 [C24] | 主读数优先 | 主结果写出后故意失败 |
| Q-8 | 主结果里同时写 S_k − N6 和 S_k − S(F0)，各带两条带、逐系统值；程序不写“阳性、阴性”，只写端点相对 0 和 Δ 的位置 [N01] | 判读规则由负责人签的那一页定 | 无 |
| Q-9 | 供体与随机流：照留出集已用的供体规则（同速度层、不同车日、最近 20 个）和那里写定的种子序列；新增的随机删除另立一条种子序列，先写定 [C25] | 安慰剂与已封存的 (a) 可比 | 换一条序列时，与已封存的供体比值对不上 |
| Q-10 | 输出、日志、SSH 记录里没有录制名、车日、时间戳；逐窗的东西只留在 241 私有根，权限 600 [C26] | 留出集清单不外露 | 对清单本身计数大于零 |

正式运行里 Q-5 的登记值不同，或访问记录写下以后的任何失败：不重启、不重读，只报告 [N01]。

Q-6 取代设计页第 43 行“把逐窗真实误差数组写进私有根”的做法 [C31]；负责人对这一处的原话我没有找到文件，我会写进签字单请他定 [N01]。

**一个默认关着的开关** [N01]：把全部动作的原生 Top-1 误差标量写进 241 私有根。7b 第 8 项原来把它列为保留项目，上次入口没有写 [C27]；以后要做读后证书就得靠它，而访问只有这一次。做成主结果封存之后的最后一步，失败不影响别的。开不开由负责人在签字单上定；请给出它的字节数和用时 [N01]。

## 4 卡和次序

- 用 241 GPU0。那张卡上现在排了 06 种子的 8 行 MTR WOMD；**你的无标签前向和演练可以与它同卡**，门是空闲不少于 8,192 MiB；运行中别的进程不用等 [N01]。显存不够就改 CPU 或等一会儿，不碰别人的进程 [N01]。
- WOMD 那次运行中的一次采样：前向子进程占 4,420 MiB [C28]。
- 留在 241，不换机器：账本就是在这张卡上建的，开发集对照换卡后逐字节相同 [C29]。
- 时间：请在开工一小时内给出你的预计完成时刻。我希望 12-15 12:00 前拿到交付，好在当天写走查表、证据清单和签字单；这是目标，不是门 [N01]。

## 5 交付后停下

1. 验收计划（上表每条一行），摘要在第一次运行之前记下 [N01]。
2. 封存清单、两个程序、起跑脚本、新读取器：路径与 SHA-256；新旧读取器的差异全文 [N01]。
3. 第 1 步的只读输出；演练原始输出；显存、用时、盘的实测 [N01]。
4. 开标签前就能算的描述：三颗里 S_k 与 S 输出不同的窗口数，真实位移与可加位移之差 [N01]。不要算任何要用真值的数 [N01]。
5. 自行修复清单 [N01]。

交付位置：`T5\cl1005_multi_object_autobot_dev\heldout_port\`，末尾附 claims 块并通过 commit_gate [N01]。

**停下来报的：** 第 1 步缺文件或摘要不符；Q-1 到 Q-5 有一条不过；要打开留出 H5；要碰访问块之外的路径；登记文字与本件有矛盾；原因说不清 [N01]。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C30]。允许用子代理；代理的结论要由保存下来的脚本重新推出才能写进交付 [N01]。

## 6 我没读的

留出集登记 v1.0、v1.1 的全文我这次没有重读，只核了 7b 解读件引的条款；`join_registered.py` 只查了 Δ 的用法；交接物和封存包的字段没有看 [N01]。我写走查表之前会读完 [N01]。

```access
READ   | pc  | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep
READ   | pc  | T5\cl1005_multi_object_design
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\heldout_port\*
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze
READ   | pc  | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign
READ   | pc  | T5\cl1178_approval_multiobj_womd_launcher_r4_and_start
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/heldout
READ   | 241 | /home/thsxw/cl131/cl1005_multiobj
READ   | 241 | /home/thsxw/cl999_ho7b_decision/cache
READ   | 241 | /home/thsxw/cl999_ho7b_decision/ledger_s20261006
READ   | 241 | /home/thsxw/cl999_ho7b_decision/ledger_s20261007
READ   | 241 | /home/thsxw/cl999_ho7b_decision/ledger_s20261008
READ   | 241 | /home/thsxw/cl999_ho7b_decision/inputs
READ   | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_a1
READ   | 241 | /home/thsxw/cl999_ho7b_decision/private_ho7b_v0L_a1
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_r3
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_g1
READ   | 241 | /home/thsxw/cl999_glue_rehearsal/join_build/bound
CHECK  | 241 | /home/thsxw/cl999_heldout_build/h5/0.h5
FORBID | 241 | /home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209
FORBID | 241 | /home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2
FORBID | 241 | /home/thsxw/cl999_ho7b_decision/transfer
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\DELIVERY_CL1178_MULTIOBJ_WOMD_FORMAL_RUN.md | 43266ac6611c17c1b4ca6de12a27fdc54f1ee0e8b94a1fdd1f43dd00aee619c8
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C04 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 9 | contains "本设计问一次换或删多个对象时"
C05 | line | T5\cl1005_multi_object_design\LEDGER_SNAPSHOT_20261211_1039_1140.txt | 20 | contains "同意只访问一次，同意已登记结果不重算不替换"
C06 | line | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 29 | contains "不是逐折参数"
C07 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 42 | contains "决策时臂与随机对照的组合及其前向已全部算完并封存"
C08 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 39 | contains "PURPOSE_HELDOUT = "
C10 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 27 | contains "各集用自己登记的 Δ、带的做法"
C11 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 10 | contains "243 个合格车日"
C12 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 11dadc3233be66fc26ff305467cc4d56f5a089e03ba2d0cf88adcdee822e4815
C13 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\REAL_BINDING_PC_AUDIT_COVERAGE_R2_DRAFT.json | 308cfb6c425c07b377f7cb3b1fb86c243c2a47ae8b917fcd45b16a6efe489460
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 45 | contains "5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 48 | contains "REAL_V0L_MANIFEST = "
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v4.tar | c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73
C17 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5
C18 | sha | T5\cl1178_approval_multiobj_womd_launcher_r4_and_start\WALK_CL1178_MULTIOBJ_WOMD_r3.md | cdc02f5823dc05e43ae2e8e08624b1e317caa3dca51b544f6ef49b3589d19341
C19 | plan | CL1183.Q-1:Q-10
C20 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 34 | contains "逐窗出手相同、收益相同"
C21 | exec | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C22 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C23 | line | T5\cl999_heldout_protected_build_prep\COORD_RELAY_2026-12-11_1433.txt | 6 | contains "标签留在进程内存,逐帧误差不写盘"
C24 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 44 | contains "S_k − N6 先保"
C25 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 42 | contains "SeedSequence([20261208, 7, 系统序号, 窗口序号])"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 14 | contains "没遮锚点时间戳"
C27 | line | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 34 | contains "需在多对象那次访问里一并写出"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\records\W1_01.txt | 41 | contains "pid=3425830"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 44 | contains "结果可以逐字节复现"
C30 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C31 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 43 | contains "这一次访问在私有根内写出逐窗真实误差数组"
N01 | nocode | 统筹的决定、要求、范围、约束、未读未核事项与推断
```
