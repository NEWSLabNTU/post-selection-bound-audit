# 总表 r7_12 交付与 AutoBot 训练缺口复核回单

Tier 1 - 总表若混淆旧读数、条件描述与可部署比较，会改变论文判断。按本版来源订正，沿用原保护范围。
Action: none

**交付给负责人，2027 年 1 月 2 日台北时间。** 先读 23:52、再读 23:06 两件私件，随后执行主请求及补充 01。四件 SHA-256 与指定值逐一相符。原第四节只按补充 01 的改写执行。未新读标签或目标，未改在途任务，未新增门槛、测试或防护。〔[C501][C502][C503][C504][N01]〕

## 一　交付位置

[总表 r7_12](../MAINLINE_BOARD_6_20270102_r7_12.md)　[原有核对回执](../CLAIMS_MAINLINE_BOARD_6_20270102_r7_12_3.txt)。总表 SHA-256 为 `55365fff447e243d78f0dceb717cfb8349d0cfb2599f2ce5597c8a5ae86e597a`。原 r7_11 与旧交付保留。〔[C576][C577]〕

|请求|去哪里看|结论与缺项|
|---|---|---|
|第二节，既有结果连接|§2.5、§3.1.1–2、§3.2.1、§3.4、§4.1.1|只重排已有结果和既有复算。消融对照覆盖五模型八格，代理门、同参修正和独立调参分开|
|23:06 私件第三、四节|§4.4 固定 S 与允许加入 S|接受“旧问题”与“对分组敏感”。固定 S 减强对手可以为负，两个嵌套集合的同集最优之差非负。旧表不单报十层 0.681，也不混用合并选臂和按颗选臂|
|第四节，已存评分新算|§3.1.3 主表、附表与逐格链接|五岗均交回可算范围。两个受限格只交状态。Wayformer WOMD 没有同轴原速度和门，不能从粗档汇总或臂的收益推回。没有新增数据源|
|第五节，原生三格并排|§4.2.5–6|路径份额与两格命中拆分为本次计算。第三格沿用旧表。AutoBot 初稿把候选序号当收益计算均匀基准，原岗纠正为原拆分函数同一份基准。采用 r2，初稿作废|
|第三、六节，文献与排期|§8.3、§9.8|保留触发。新增文献清点按旧报告、原答、复核和未读项分列|

来源见原请求、补充、两件审阅、五岗回复与本次总表。新增的两类计算不更改主读或论文终点。〔[C501][C502][C503][C504][C507][C508][C509][C511][C576][N01]〕

## 二　原问题的可回查答复

- **多对象。** CL1225 第五条和 12 月 20 日复核第 24 行均已核。12 月 20 日后到本次决定前，所核台账及文证里未定位到撤销扩模型或已经排定的负责人决定。按台账（二） [private link omitted] 00:06 和本轮直接指示，原触发条件保留，1 月 8 日前后再结合主线进度定 Wayformer nuPlan 一格排期。未开新实验。〔[C544][C562][C576][N01]〕
- **H_cv。** 已找到 AutoBot nuPlan 留出的 [policy.json](../../../../cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/policy.json)，字段 policies/H_cv/average/1_U。点值 +2.085 mm，车日带 [−0.123, 4.294]。不要把换入分量的正带移给整条策略。〔[C547][C503]〕
- **Yang 的两个编号。** [旧编号 23137015 的服务端记录](https://zenodo.org/api/records/23137015) 是软件条目，因重复于 2026-10-09 撤下，状态 410。[现行预印本 23266553](https://zenodo.org/records/23266553) 元数据已发布，全文封存至 2027-10-09。正文只引现行编号。〔[C563][C564][C565]〕
- **漏列的轮次与对应先例。** §9.8.1 补列 Jerry 首稿、三方重排原答、CL639、12 月 23–24 日两次独立核读，注明哪些只是同轮复核。没有证据把 CL113 断定成另一个正式第二轮。CL241B 仅有任务稿，取文优先三篇未补成已读。Makansi 等的随机跨比赛替代核至附录 B 图 6，PDF 第 13 页。Urano 等核到 §4.2 与表 1、2，第 4 页。〔[C519][C527][C529][C530][C531][C533][C538][C560][C561][C576]〕
- **任选一侧。** [AutoBot 原表 488–489 行](../choice_pair_0101/AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md#L488)，[NDPNet 原表 63–64 行](WITHHELD_INPUTS/record_v2_2569d669c16f53c461f6a84a#L63)。这是可不动的 X，和强制换人的单侧上界分列。〔[C552][C553]〕

## 三　训练缺口第五版，合成验收的两种缺口

**现场快照，不是放行。** 台北 00:44:09，原第六项检查进程在计算，4 个模拟世界中完成 2 个，34/60 折。已完成的 340 个臂与分组组合里，旧版 56 个未通过，候选版 0 个未通过。34 折的求解尝试、拟合权重及预测字节一致。现场为原替身，绝非正式成绩。〔[C574][C575][C559]〕

|统计范围|记录所支持的说法|
|---|---|
|五个平滑例|原回单候选两组的最差上端为 0.000294 至 0.000925 mm，逐例取五臂最差。Claude 对话复验说明实际走新路径者低于 10⁻⁸ mm。两者不能互换 [C501][C558]|
|正式规模替身第六项，原来未通过|截至快照 56 项。候选缺口上端的最大值 8.925667964722138×10⁻¹⁰ mm [C574]|
|同一快照，原来已通过|284 项，候选缺口上端的最大值 0.000992410194603868 mm。仍属原路径，不是替代见证精度 [C559][C574]|

**给 Claude Code 的四项入口复核说明，供负责人转交。** 本次只对已存程序差异和回执作静态判断，没有部署、重启或新增检查。〔[C501][C502][C557][C559][C569]〕

1. **何时沿用原结果。** 第五版补丁 7–14、96–103、113–130 行显示，原来已过的不再求替代方向。若新下界不更强则返回旧结果。若 require 抛错，当前函数无捕获回退。153–166、212–219 行的逐臂记录依赖带 training_gap_rows 的特定异常。提前抛出的校验异常只能沿普通异常路径，不能保证留下这组逐臂明细。复核时应明确两者区别，不得把异常改写成通过。〔[C557]〕
2. **同一处入口的合并。** [CC-NODE_A 的取证补丁](../review_2133/CC_NODE_A_WF_P12_BING_PROPOSED_r2_20270101.patch#L55) 在 measured_next.py 变更 entry 绑定。[训练补丁](../review_2133/AB_TRAINING_PROOF_r5.patch#L180) 在同一文件变更 train 和 packet。两份差异涉及不同项，但合并后整件摘要会变。不得沿用任一单补丁版的摘要作为合并版。〔[C557][C569]〕
3. **摘要对应。** [入口基础版](../../../../cl436_womd_reader_implementation/s12/records/second_use_r5_interface/p12_ab_31f_20270101/evo20_r5/entry.py) 摘要前缀 9dfe1c24，补丁绑定的改后前缀 f08078dd。已确认的是候选源码的对应。训练与汇总件 → measured_next → 模型入口 → 外层启动件要按各格实际加载关系核，不能由 AutoBot 一格推定另三格。四棵实际部署树尚未取得 Claude Code 复核回件。〔[C503][C557][C566][C575]〕
4. **正式规模耗时。** 已完成 AB 世界 3,593.0 秒、无信号世界 2,941.9 秒。check_ji.py 175–199 行计的是整世界的新旧对照，包括拟合、学生与验算。没有单独的新路径秒表，不能把整个世界的时间说成新算法额外耗时。〔[C559][C574][C575]〕

第六项须看全部完成与实退。数学复验与入口复核分列，尚未取得完整第六项及 Claude Code 入口复核，不提 AutoBot 重读。〔[C501][C502][C558][C574]〕

SUPERSEDED-OK REQUEST_CODEX_BOARD_LINKS_AND_LIT_INVENTORY_20270101.md 原件其余各节仍有效，仅第四节以补充 01 为准。〔[C501][C502]〕

## 四　五件原件交付

以下文件按补充 01 第四节原样放入指定的私件子目录 [private link omitted]，逐件回读 SHA-256 与本机一致。最后一件是原时间的快照，当前进度见第三节。没有向主目录或 GitHub 另发总表和私件。〔[C502][N01]〕

- REVIEW_SUPP06_BOARD_Q6_20270101_r2_PRIVATE.md [private link omitted]
- OOF_SWITCH_AUDIT_20270101_r4_PRIVATE.md [private link omitted]
- switch_existing_arithmetic.txt [private link omitted]
- switch_existing_arithmetic.py [private link omitted]
- AB_ACCEPTANCE_PROGRESS_20270101.md [private link omitted]

```claims
C501 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REQUEST_CODEX_BOARD_LINKS_AND_LIT_INVENTORY_20270101.md | adf55e73b9735cb5c72f0346cc500d450b3f7ef3f06bdeb7574695d3b3580656
C502 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REQUEST_CODEX_BOARD_LINKS_AND_LIT_INVENTORY_20270101_SUPP01.md | c8d02a737d4f86b563636e16d46f357f321b8a76ec1fac0ecfd8c4aae792a807
C503 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REVIEW_CODEX_2352_THREE_ITEMS_20270101_PRIVATE.md | 20f6eda319cd3fb87811c001d2733a1e73e23e2bacaed213ece26a87487d26b6
C504 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\REVIEW_CODEX_2306_SWITCH_AND_LEAK_20270101_PRIVATE.md | 5e2b45e5f23639ab8f1b7fa601fd369f078966648f50194d4cd244d41a22f3f9
C507 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AUTOBOT_WOMD_METHOD_LEVEL.md | 193d576c659fc28e8b1b2a3c4e8e84e87471c97b5b9c930b4d2feebdd74909ee
C508 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\AutoBot_private\AUTOBOT_WOMD_HIT_COMPOSITION_r2.md | 235231435f20a4e6abe9daf84ff9c35b2a27acad09ce7e9d7fb7c182d14aeffa
C509 | sha | WITHHELD_INPUTS/record_v2_e7773b8a7a58eaed6276bb12 | 9b76aa9048fc49ca60f7fdb81b1b8cac320419c24f3fed5bd64145f4041d375f
C511 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\Wayformer_private\WF_method.md | 37d3f608253167afb31e74a740a6b76b90c30df22d6206a581b11e594a2530ff
C519 | sha | T5\cl241b_lit_round4_gemini\PROMPT_CL241B_lit_round4_gemini.md | b924d49da878d82689f39abf41cddf2c7c2c3baab372a53a557e053bdd90e841
C527 | sha | T5\cl639_cl638_survey_gate\FACTS_CL638_FOR_STAGED_DISCUSSION_r2.md | f7ad71d48605b5ffea3ac4fb40b9d670b345c341bed4980c72f9a2b99b3ba3d1
C529 | sha | T5\lit_frozen_trajectory_reranking_codex\REVIEW.md | a7c16e34cffc87f5d3462e2d147cea8779aba43a002cb40270da3ad3f34d1c38
C530 | sha | T5\lit_frozen_trajectory_reranking_claude\report.txt | 544898175313bbcbc99d5166e2ab1c95eea36553e7380696888b462161e7138e
C531 | sha | T5\lit_reranking_original_answers_20261125\GEMINI_FINAL.txt | eaab69185d30997e117a40fd0fab2a5e61d443332aaf0ac402ea60709bb5dc20
C533 | sha | T5\lit_jerry_efficient_oracle\LIT_JERRY_EFFICIENT_ORACLE.md | 58be4618ed98b8e636d2344dfea85ab3f8d1d07b86fb55fb24d71171863a29f8
C538 | sha | T5\novelty_crossref_20261226\INDEX_CROSSREF_20261226.md | 558fcaa7298a63c85466a0970ac960a9f8f25b1d3ec44376c7b3ffec39fc577e
C544 | sha | T5\cl_mainline_q6_seed_review_20261220\REVIEW_r2.md | d262f99e7c6405d8b1a03294e5fc547f9f8de8869b38e7de09f9e1d18d9bda00
C547 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\policy.json | 3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1
C552 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md | ab2e3230a1c1d4d2f3c28ef6d2b8a05d944ca93f169578c387f612286f847eb6
C553 | sha | WITHHELD_INPUTS/record_040 | c4a1ed029c27d6aa72a70f6ae139f66517ea1bdcb9e7285aa44943c875dd2d4f
C557 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AB_TRAINING_PROOF_r5.patch | f2c39c06f7c957d74cd48da53370186fb61d9abf37b83f2469c5ea81c0f23e2e
C558 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AB_ACCEPTANCE_PROGRESS_20270101.md | b588a304e6334ea134da59d8f11c62c7753a248055af94ebf0f86aec65290d5c
C559 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\acceptance_ji\check_ji.py | 2276a8b9287c9b1dc1c69b7e2fa0cb074cb89b41fbb49eaed4759aab7ae434e7
C560 | sha | T5\cl_mainline_novelty_gate_20261223\OWN_SEARCHES_20261223.md | fc96982aeb06ffc090b868066f3a9b1aec526b95a381c79a7f119b2fe75dded9
C561 | sha | T5\cl_mainline_novelty_gate_record_20261223\OWN_LOOKUPS_SUPP01_20261224.md | 92ad068c6de22a5ee7b8fcb45d331a9b194180c114c3ef15bbb6a4d25cf346b9
C562 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C563 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\za23266553.txt | ed290b72da6a06b7d8890421660f3100d9e206f20293b35555119414da35cc21
C564 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\zn23266553.txt | 70ff65ec3274a77ea577f862274fb6ea67f1b3a0e20041df7d97fd9f28032cbb
C565 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\zenodo_23137015.json | 4efff6562065ff5b2b67d11b7a6d63201c6ae315c036d6cf0f878a1ed592a395
C566 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\entry.py | 9dfe1c24055a4ac5f49b266b3c82546b221348302a924031b9bad824739b1edf
C569 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_WF_P12_BING_PROPOSED_r2_20270101.patch | e7e3b93eaeaf69682f6c38934c8b0ddc3ff6d9864ab70fa7b9570922d9ebc058
C574 | sha | WITHHELD_INPUTS/record_v2_46ec7c9f9199acf6b7c15f57 | bfae717be582e8849b394cd648ae86de2c499cdae4ca6e2f5c26f93d13a8ec69
C575 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\acceptance_ji\expect_ji.json | 64207610d826fd42fb38c1b9f4c3b3ef0c6f454859d77690bf9e85b8f026450d
C576 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\MAINLINE_BOARD_6_20270102_r7_12.md | 55365fff447e243d78f0dceb717cfb8349d0cfb2599f2ce5597c8a5ae86e597a
C577 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\CLAIMS_MAINLINE_BOARD_6_20270102_r7_12_3.txt | 981f9d88361b6b26f9c076a16fb228e19c2c5ae88f5314053fbb87b6fce99031
N01 | nocode | 负责人本轮指示、两份原件的优先顺序、原岗状态和私件目录的实际交付，含读回核对的行政说明。
```
