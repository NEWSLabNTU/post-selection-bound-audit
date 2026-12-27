# 把关记录：深度专项查新的补充交付（补充件一）

Tier 1 - 若有错，论文里“首次”这一句的范围和相关工作的引用会写错；投稿前可以重查改正 [N01]。
Action: none

写于 2026-12-24 00:49，主线总表（二）（Claude 对话）。收件：负责人。被把关的是会话「深度查新（同先验修正）」按补充件一和答复一交回的补充报告 [C01][C03][C04]。本件引用了我封存判断里的一个概率，不给该会话看 [N02]。

## 一　结论

1. 补充交付收下 [N02]。报告的摘要与它旁边回执记下的相同，回执结尾是通过 [C01][C05][C06]。
2. 对（a）的答复不变 [C07][C26]。两轮合计，范围 1 的 100 条检索式都有了答复；读到正文的论文里，没有一篇在轨迹或运动预测里把“选对象、选邻居或选上下文”与“同样信息下直接修正输出”放在一起比较 [C31][C61][C07]。
3. “首次”的条件就此落定：可以写，要带“据我们所知”，范围写成“轨迹预测的对象选择” [N02]。这与封存判断里事先写定的读法第二条相同；封存的第 6 条我给的是 0.85，结果落在“可以写”一侧 [C27][C28]。负责人的意见是在本领域内可以写“提出”，同时把边界说清楚，这一条照此办 [C56]。
4. 这个“没找到”有多实，要分两半说：公开能读到的一半核得实，付费墙后面的一半基本没有读到 [N02]。数字在第三部分 [C24][C25]。所以不带限定的“首次”不写 [N02]。
5. 新增的 A 级一篇（S-A01）在驾驶规划里，它报告换输入几乎没有用，修正输出有用 [C57][C09][C11][C13]。相关工作里要把它与首次报告的 A24 一起引 [C29][N02]。

## 二　核对表

| 项目 | 出处 | 结果 |
|---|---|---|
| 三份交付文件的摘要 | 设备上重算 | 与交付说明相同 [C01][C02][C30] |
| 过门 | 回执第 2、86 行 | 回执记下的摘要是这份报告的，结尾通过 [C05][C06] |
| 改动范围 | 把过门前的稿子与交付件逐行对比 | 第一处不同在报告第 6 行（写于的时间），其余都在第 488 行（第八部分开头）之后；第一至七部分逐字未变 [C63][C64][N04] |
| 五条行号 | 报告第 492 行；我上一轮的核对记录 | 新行号与我按规则算出的相同 [C16][C31] |
| 卡片数 | 报告第 19 行；我的复算第 6、7 行 | A 1、B 17、C 7，阅读记录与报告相同 [C08][C21][C22] |
| 筛选与阅读的数 | 报告第 16 行；我的复算第 4、5 行 | 返回 2442 篇；读到正文 276 篇，没有正文 163 条 [C18][C19][C20][C58] |
| 读到的是不是正文 | 我的复算第 17 行 | 276 份存档都在，最短的 9081 个字符，开头没有验证页字样 [C23] |
| S-A01 预测器冻结 | 存档 w1825 第 824 行 | 属实 [C10] |
| S-A01 比较目的 | 存档 w1825 第 16、1089 行 | 属实：正文说直接换输入多出 0.048，并据此主张信息应当用在输出一侧 [C11][C13] |
| S-A01 结果 | 存档 w1825 第 875 行 | 88.589 在表里 [C12] |
| S-B01（DeFeeNet） | 存档 w2312 第 848、1095、1124 行 | 预测器与反馈模块一起训练；有“只加在输出上”的一臂；0.4187 在表里 [C14][C15][C52] |
| S-B02、S-B04 的结果数字 | 存档 w2376 第 910 行；n_retromotion 第 786 行 | 0.905 与 0.64 都在表里 [C53][C54] |
| 复核 | 报告第 483 行；我的复算第 18 行 | 另一批读者看了 91 篇；最后的记录与复核读者不同的有 2 篇，复核读者给的都是 B，不涉及 A 级 [C42][C43] |
| 验收检查 | 最后一次运行的汇总第 20 行 | 九项如期 [C44] |
| 看过门脚本 | 报告第 490 行 | 这是我派发的缺口，已在答复一里认下 [C45][C04] |
| 删除 | 报告第 556 行；检查纪律第 33 行 | 删的是它自己刚生成、还没有发出的任务书，纪律允许 [C46][C47] |
| 被拒的网址 | 报告第 497 行；补充件一第 40 行 | 同一个网址没有请求第二次，符合补充件一 [C48][C49]。OpenReview 同一篇论文的另外两个网址各请求过一次，都被拒；这是执行方自述，我没有逐条翻请求记录 [N03] |

## 三　覆盖有多实

各渠道带回的论文（同一篇可以由几个渠道带回；我的复算第 13 行）[C24]：

| 渠道 | 返回 | 要打开 | 读到正文 | 有卡片 |
|---|---|---|---|---|
| arXiv | 905 | 167 | 167 | 16 [C24] |
| Crossref | 955 | 193 | 50 | 4 [C24] |
| 网页检索 | 163 | 75 | 68 | 8 [C24] |
| Zenodo | 482 | 26 | 16 | 1 [C24] |

- arXiv 带回并要打开的 167 篇全部读到了正文 [C24]。
- Crossref 带回并要打开的 193 篇，读到正文的是 50 篇 [C24]。检索带回而没有正文的条目里，有 143 条来自 Crossref 一个渠道，主要是 IEEE、AIAA 的会议和期刊 [C25][C17]。
- 22 条自然语言检索式是靠“任一词出现、按相关度取前面的部分”得到答复的；OpenAlex 和 Semantic Scholar 这次仍然限流，没有用上 [C32][C33]。
- 两轮重叠的估计（推断）：按同一条领域规则数，第一轮在本领域有卡片 22 张，第二轮新卡片 21 张，第二轮又带回第一轮的卡片 7 张 [C35]。按两次取样的估计式，本领域“两侧都有数字”的论文约 82.4 篇，区间 44.9 到 119.8，两轮见到 43 篇，约一半 [C35]。
- 这个估计假设两轮相互独立、每篇被带回的机会相同 [N03]。付费墙后面的论文两轮都难读到，所以真实的总数会更多，不会更少 [N03]。
- 读到正文、两侧都沾边却判“没有做”的有 39 篇，其中题名或说明里讲到挑对象、挑邻居或挑上下文的是 0 篇 [C60]。
- 题目最接近而没有读到正文的，我另查了三篇的摘要：ARNet、早晚融合那篇、意图反馈加残差修正那篇 [C37][C59]。三篇的摘要都不是（a）要找的比较 [C38][C39][C40]。读的是摘要，不是正文，不定级 [N03]。

## 四　对论文的含义（我的判断与建议）

1. 贡献句按台账里记有改后写法的那一条的两句英文写，保留“To our knowledge” [N02]。
2. 相关工作里要处理四篇：A24 与 S-A01（驾驶规划里的同类对照）；DeFeeNet（运动预测里最接近的一篇，预测器不固定）；Peisen Yang 的邻居选择稿（文件封存，按公开摘要列为同期工作）[C29][C57][C14][C50][N02]。
3. S-A01 的结论是修正输出更好，首次报告里其他领域两个方向都有；这支持把这组对照写成“要实测的一步”，不写成“输入选择理应更好” [C11][N02]。
4. 可以再补的一步：报告第六部分列出的题目最接近的那批论文，负责人用学校图书馆的权限下载正文，交给查新会话读 [C51][N02]。次序排在三个模型的首读之后，摘要截稿前做完 [N02]。理由：没有读到的主要是 IEEE 一侧的会议论文，轨迹预测方向的审稿人熟悉这一侧 [C25][N02]。

## 五　没有核的

- 25 张新卡片里，我对照存档核了 4 张（S-A01、S-B01、S-B02、S-B04），其余 21 张看的是卡片 [N03]。
- 196 篇判“没有做”的论文我没有重读，其中多数的结论来自一位读者 [C21][C41]。
- 没有正文的 163 条；Peisen Yang 的稿子；EARefiner 与 PIRR [C58][C50][N03]。
- 拟引用各篇的 DOI 与 arXiv 编号，入稿前另核 [N03]。

## 六　我这边的错

- 补充件一把“答复”定成“至少在一个渠道得到答复”，门槛偏松 [C34]。执行方照做了，“32 条全部答复”因此不能读成“32 条都查透了”，要看第三部分按渠道的数 [N02]。
- 本轮两次取样的估计，第一遍把两套领域口径混在一起（第一轮的卡片含机器人策略，重叠里含领域外的论文），发现后统一口径重算；第一遍的数没有写进任何结论 [N03]。

```claims
C01 | sha | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | f9ac23918d17384c8970e1518095f51d26d8b0fd09c25d57337958943d01ad46
C02 | sha | T5\cl_mainline_novelty_deep_20261223\out2\SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json | 26cfe6b571fe918ba5faa53e460aa9c881a5c211a28263b60b5217cce875adc4
C03 | sha | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 5b2e76d9b12fae6edacf3e6cd6399dc429297d57c578b2df89f02587583b2687
C04 | sha | T5\cl_mainline_novelty_gate_20261223\RULING01_NOVELTY_SUPP01_REGATE_20261224.md | 4c3832638208a8584e12fc70150eb81183b2831a325645e10d9c1f9992446e40
C05 | line | T5\cl_mainline_novelty_deep_20261223\out2\CLAIMS_REPORT_NOVELTY_DEEP_SUPP01_20261223_2.txt | 2 | contains "f9ac23918d17384c8970e1518095f51d26d8b0fd09c25d57337958943d01ad46"
C06 | line | T5\cl_mainline_novelty_deep_20261223\out2\CLAIMS_REPORT_NOVELTY_DEEP_SUPP01_20261223_2.txt | 86 | contains "RESULT: PASS"
C07 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 12 | contains "仍然没找到"
C08 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 19 | contains "两侧都有数字的 25 篇"
C09 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 24 | contains "换的是自车的候选轨迹，不是场景里的对象"
C10 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1825\text.txt | 824 | contains "WoTE [10] as the primary frozen world-model planner"
C11 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1825\text.txt | 16 | contains "0.048 PDMS"
C12 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1825\text.txt | 875 | contains "88.589"
C13 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w1825\text.txt | 1089 | contains "This supports adapting the imagined future"
C14 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2312\text.txt | 848 | contains "we jointly train each baseline with our DeFeeNet"
C15 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2312\text.txt | 1095 | contains "DeFee-corr: a post-processing step"
C16 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 492 | contains "C26 从 743 到 739"
C17 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 467 | contains "IEEE，连续三次拒绝"
C18 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 16 | contains "去重后返回 2442 篇"
C19 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 4 | contains "2442 unique returned"
C20 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 5 | contains "read in full 276"
C21 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 6 | contains "made the comparison 25; did not 196; outside the denominator 55"
C22 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 7 | contains "A 1, B 17, C 7"
C23 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 17 | contains "shortest 9081 characters"
C24 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 13 | contains "crossref 955/193/50/4; arxiv 905/167/167/16; zenodo 482/26/16/1; web 163/75/68/8"
C25 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 14 | contains "'crossref': 143"
C26 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 11 | contains "没找到"
C27 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 21 | contains "A 级只出现在别的领域"
C28 | line | T5\cl_mainline_sj_20261223\SJ_NOVELTY_DEEP_20261223.md | 12 | contains "0.85"
C29 | line | T5\cl_mainline_novelty_deep_20261223\out\REPORT_NOVELTY_DEEP_20261223.md | 45 | contains "轨迹与运动预测里没有 A 级"
C30 | sha | T5\cl_mainline_novelty_deep_20261223\out2\ACCEPTANCE_PLAN_NOVELTY_DEEP_SUPP01_20261223.md | c4ed54329506b838f86dd5757fca6759843414a207291a7acdab9eaaf0d6c72a
C31 | sha | T5\cl_mainline_novelty_gate_record_20261223\REGATE_CHECK_SUPP01_20261224.md | ebdcf7b9b7e419a3cedcdb2393f193ab5727905218e2a2e9ce8c47e82d4537ec
C32 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 49 | contains "Crossref 与 arXiv 各前 50 条"
C33 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 51 | contains "OpenAlex 和 Semantic Scholar 仍然限流"
C34 | line | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 31 | contains "至少在一个渠道得到答复"
C35 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 16 | contains "n1=22, n2=28, m=7; Chapman estimate 82.4, 95% normal interval 44.9 to 119.8; seen in either round 43"
C37 | sha | T5\cl_mainline_novelty_gate_record_20261223\OWN_LOOKUPS_SUPP01_20261224.md | 92ad068c6de22a5ee7b8fcb45d331a9b194180c114c3ef15bbb6a4d25cf346b9
C38 | line | T5\cl_mainline_novelty_gate_record_20261223\OWN_LOOKUPS_SUPP01_20261224.md | 2 | contains "摘要里没有冻结的预测器"
C39 | line | T5\cl_mainline_novelty_gate_record_20261223\OWN_LOOKUPS_SUPP01_20261224.md | 3 | contains "模型各自训练，不是固定的预测器"
C40 | line | T5\cl_mainline_novelty_gate_record_20261223\OWN_LOOKUPS_SUPP01_20261224.md | 4 | contains "摘要没有说把两部分分开比较"
C41 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 484 | contains "结论来自一位读者"
C42 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 483 | contains "看了 91 篇"
C43 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 18 | contains "differs from the second reader's level or verdict in 2"
C44 | line | T5\cl_mainline_novelty_deep_20261223\out2\records\checks\r4_final\SUMMARY.txt | 20 | contains "ALL AS WANTED"
C45 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 490 | contains "看过门的脚本"
C46 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 556 | contains "删除有一处"
C47 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 33 | contains "本会话新建、尚未交付的工作草稿不在此限"
C48 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 497 | contains "同一个网址没有请求过第二次"
C49 | line | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 40 | contains "不再请求这个网址"
C50 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 30 | contains "文件封存到 2027 年 10 月 9 日"
C51 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 31 | contains "又挑出 17 篇"
C52 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2312\text.txt | 1124 | contains "0.4187"
C53 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\w2376\text.txt | 910 | contains "0.905"
C54 | line | T5\cl_mainline_novelty_deep_20261223\out2\fulltext\n_retromotion\text.txt | 786 | contains "0.64"
C56 | line | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | 12 | contains "边界说清楚"
C57 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 105 | contains "级别：A"
C58 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 465 | contains "没有正文的 163 条全部列在附录 B"
C59 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 449 | contains "ARNet: Adaptive Refinement Network"
C60 | line | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 10 | contains "read, both sides touched, judged no comparison: 39; of these with a title or note about choosing agents, neighbours or context: 0"
C61 | sha | T5\cl_mainline_novelty_gate_20261223\RECOUNT_NOVELTY_LOG_20261223.md | 4b3444ef5d09d27104865997461426a6c96b29dcd91bc52092a0fdb7996df8f1
C62 | sha | T5\cl_mainline_novelty_gate_record_20261223\RECOUNT_SUPP01_20261224.md | 68a5baa2c4ab27f39e177264912f94df59e2305ca01de24f261e576c8b3f247f
C63 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 6 | contains "写于 2026-12-24 00:29"
C64 | line | T5\cl_mainline_novelty_deep_20261223\out2\REPORT_NOVELTY_DEEP_SUPP01_20261223.md | 488 | contains "与补充件不同的地方"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与次序
N03 | nocode | 推断、执行方自述或没有核的，原因写在句内
N04 | nocode | 本轮在设备上实测，输出没有另存成文件
```
