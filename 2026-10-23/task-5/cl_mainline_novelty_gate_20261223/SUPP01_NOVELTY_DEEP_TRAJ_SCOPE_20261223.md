# 补充件一：深度专项查新——补齐范围 1 当时没有得到答复的检索

Tier 0 - 若有错，多跑或少跑几条检索；可以重做 [N01]。
Action: read-only

写于 2026-12-23 21:15，主线总表（二）（Claude 对话）。给会话「深度查新（同先验修正）」，也就是交付了 REPORT_NOVELTY_DEEP_20261223.md 的会话 [N02]。负责人转发本件即为同意执行 [N02]。

## 0　要做的事，一句话

你的交付已经收下 [N02]。只补一处：范围 1（轨迹预测、运动预测与自动驾驶）有 32 条检索式从未得到接口答复，其中 4 条在报告（a）节被列为主要检索式 [C08][C09]。请把这 32 条补跑，按原来的口径处理新命中，另出一份补充报告 [N02]。

我们仍然不知道答案。“补完还是没找到”和“补出一篇”对我们同样有用，不要朝任何一个方向凑 [N02]。

## 1　这一步支持论文的哪句话

论文要写：在轨迹预测的对象选择里，据我们所知，此前没有把“实际换对象”和“用同样的决策时信息直接修正输出”放在同一个冻结预测器上比 [N02]。这句话靠的是（a）的“没找到”，所以（a）的检索要查全 [N02]。

## 2　依据

开工前用脚本核下面各文件的 SHA-256，有一个不符就停下报告 [N02]。

- 原派发件 [C03]，判定口径 [C04]，检查纪律 [C05]。
- 你的报告与检索日志 [C01][C02]。
- 我的复算记录与补查记录 [C06][C07]。补查记录里我对个别论文的看法不作数，级别由你按口径判 [N02]。

## 3　要满足的性质

我只写性质和它保护的东西。检查脚本、对照值和做法由你定，写进验收计划，随交付一起回来 [N02]。

1. 要补跑的检索式由脚本从检索日志里选出，不手抄。选法：范围为 1，类型为 keyword_search，命中数为空，并且同一检索式（忽略大小写和多余空格）在日志里没有任何一条有答复的记录。选出的条数应当与复算记录第 7 行一致；不一致就停下报告 [C08]。保护的是：补的正是漏的那些 [N02]。
2. 选出的每一条，至少在一个渠道得到答复。一个渠道不答复就换一个；所有渠道都不答复的照实列出，命中数留空。必须判为不通过的情形：把没有答复记成零命中 [N02]。
3. 有答复的每一条，返回结果里凡是对一个训练好的轨迹或运动预测器提出或评测了输入侧选择或输出侧修正、而合并记录里没有的工作，都打开正文，按判定口径判级；口径一个字不改 [C04]。必须判为不通过的情形：只看题名或摘要就记“没有做” [N02]。
4. 我的补查记录里列了几条你的记录里没有的工作：Forecast-PEFT、EARefiner、PIRR、RetroMotion，请逐篇打开正文判级；Zenodo 记录 10.5281/zenodo.23009640 只读摘要，记一行 [C07]。
5. 补充报告里把原报告（a）节当时没有答复的检索式逐条列出，写明补跑后的状态 [C09]。
6. 已交付的两份文件不改；新的内容都写进新目录 out2 [N02]。

## 4　边界

- 只读公开页面，其余同原派发件第 0 节和第 20 行 [C10]。不连接服务器，不读 T5 下的其他目录 [N02]。
- 同一个网址一旦对取文脚本返回验证页、登录页或拒绝，本次运行里任何工具都不再请求这个网址，把它记进拒绝清单。换一个客户端重试，算绕过 [C11]。
- 可以不用子代理。若用，每个子代理的任务书全文存进 out2\records，任务书里要有上面这一条 [N02]。
- 不联系任何论文作者 [N02]。
- 工程问题在上面的性质之内自行处理，事后记录 [N02]。你自己的草稿被门拒绝、而且只是标注问题（缺 C 或 N 标记、手写的时间一类）时，补上标记或改写措辞后重新过门，保留被拒的回执并列出改动的行；这不算停止项。出现 MISMATCH 仍然停下 [N02]。
- 拿不准是否触到停止项，就停下来问 [N02]。

## 5　交付

写到 out2，交付后停下 [N02]。

- 补充报告：选出的检索式逐条的渠道、状态、命中数，新打开的论文；新卡片（如有）及级别；对（a）的答复有没有变化，一句话；与本件不同的地方 [N02]。
- 补充检索日志，格式同原日志 [N02]。
- 验收计划：上面每条性质一行，写明检查脚本的路径和 SHA-256、对照值及其来源、一个应当通过的情形和一个应当不通过的情形；计划的摘要在第一次运行之前记录 [N02]。
- 两份文件末尾带 claims，过门 [N02]。

```access
READ | pc | T5\cl_mainline_novelty_deep_20261223\DISPATCH_NOVELTY_DEEP_20261223.md
READ | pc | T5\cl_mainline_novelty_deep_20261223\out\
READ | pc | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md
READ | pc | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md
READ | pc | T5\cl_mainline_novelty_gate_20261223\OWN_SEARCHES_20261223.md
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
WRITE | pc | T5\cl_mainline_novelty_deep_20261223\out2\
FORBID | pc | T5\cl_mainline_sj_20261223\
FORBID | pc | T5\cl_mainline_novelty_gate_record_20261223\
```

```claims
C01 | sha | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0
C02 | sha | T5\cl_mainline_novelty_deep_20261223\out\SEARCH_LOG_NOVELTY_DEEP_20261223.json | 33e1888ecb21b5d3bfb6904e1709a669ca9137857efffb45c41856c40b371f66
C03 | sha | T5\cl_mainline_novelty_deep_20261223\DISPATCH_NOVELTY_DEEP_20261223.md | c551345b728c78bf8c461a53c0fc28aaa7027c7d30b87f5b65df808f2e376daa
C04 | sha | T5\cl_mainline_novelty_deep_20261223\out\records\CRITERIA_v1.md | 1a2cfa646937c11b745651b611b7ebe9862851589ab90334b93bb220f1b27356
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 4b3444ef5d09d27104865997461426a6c96b29dcd91bc52092a0fdb7996df8f1
C07 | sha | T5\cl_mainline_novelty_gate_20261223\OWN_SEARCHES_20261223.md | fc96982aeb06ffc090b868066f3a9b1aec526b95a381c79a7f119b2fe75dded9
C08 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 7 | contains "32 never answered by any keyword channel"
C09 | line | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 8 | contains "keyword ones with no answered record: 4"
C10 | line | T5\cl_mainline_novelty_deep_20261223\DISPATCH_NOVELTY_DEEP_20261223.md | 20 | contains "不绕过付费墙、禁运或人机验证"
C11 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 5012 | contains "这一步不该做"
N01 | nocode | 分级说明
N02 | nocode | 本件新写的要求、边界或口径，不描述已有代码
```
