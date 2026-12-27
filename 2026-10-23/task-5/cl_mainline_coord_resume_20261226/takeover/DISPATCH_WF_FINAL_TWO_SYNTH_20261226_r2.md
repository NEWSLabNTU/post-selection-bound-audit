# Wayformer nuPlan 最后增补　独立合成实现与核验

Tier 2 - 归约错误可能抹掉强制替换的负值或改变两种分账，影响唯一评分 [C16][C36]。限可撤回的本机合成候选，无实物或现场权限 [N01]。
Action: none
台北 2026-12-26 14:58。初稿因等级行缺依据退回，现补出处，保留旧稿 [N01]。原 MTR nuPlan 会话续办，依据本人委托、已登记最后一页和交接分工。上单的只读盘点已按范围核收。只接盘点明确缺的两项，不新增问题。08 的原有查因继续，不加探测或指令 [C04][C05][C16][C20][C27][C40][C41][C42][C49][N01]。

**本机范围。** 先核原件和第 0 步。沿盘点列明的程序、文稿及无研究输入的合成工具，允许在本岗 T5\cl1332_mtr_nuplan_118\wf_final_synth26 下独占另目录，用自造数组写接口候选、验收计划和纯合成测试。可以载入所列原纯计算模块。真实服务用替身，原件不改不重跑。先定计划再测，保留脚本摘要、输出和失败病例，按 v4 记录。只交源代码与合成证据，不写正式入口 [C04][C06][C16][C17][C18][C35][C36][N01]。

1. 在同一批校准供体伪目标尚在时独立归约。固定开门、同一抽号，强制合法单换排除不动。手算一例所有替换都差，控制开门、关门、缺池和分母非正，真零与缺失分开。核两组允许不动的贡献能回原均值，不能以该均值代替强制量 [C16][C17][C36]。
2. 原两赢家保持不动，分清物理动作和行号，用两颗误差和位移的混合差求两项。独立手算验证有符号分项、相加恒等和正部先后顺序。三对和同日平均的描述带、两套分档与原支持相合，缺失按原文；沿用合成日索引，不改原随机流。只作补充描述 [C16][C17][C18][C35]。
3. 验主件未提交不进入、单项失效不影响既有项。原登记与算法有冲突或尚无可用接口时单列，先交可核部分，不自行定科学规则。当前没有许可碰数据、运行已封过程、读任何私有件、接站、封存、推送、改权或删除。不得加 N6 起点项或新增逐窗留存 [C04][C16][C19][C41][C49][N01]。

按原两项研究规范形成正文与相邻有效回执。写明已测的支路、尚缺的实际衔接、对真实一次读取的影响。不得把合成等同于实装验收 [C16][C27][N01]。

SUPERSEDED-OK after_host22.py 采用原实现作接口参照，另有同前缀的合成测试，关系见盘点第 62 至 64 行与核收 [C04][C06][C40]。

```claims
C04 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\REPORT_NUPLAN_RETURN_20261226_r2.md | d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902
C05 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\CLAIMS_REPORT_NUPLAN_RETURN_20261226_r2.txt | c9fed611a552e6ce11f1d11562b1181bc3330269eae3174d5f51eae2a523ee8b
C06 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C18 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C19 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md | 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C35 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C36 | sha | T5\cl1328_wf_origin\nuplan_donor_pc22\calibration_v1\three.py | 5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2
C40 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md | b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C42 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.txt | 6bfaf29f99f5af1082c6ee0e14acf135feda89bc1c964a1421161f66076a8326
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
N01 | nocode | 新单只允许本机候选和合成，正式和已交程序均不动
```
