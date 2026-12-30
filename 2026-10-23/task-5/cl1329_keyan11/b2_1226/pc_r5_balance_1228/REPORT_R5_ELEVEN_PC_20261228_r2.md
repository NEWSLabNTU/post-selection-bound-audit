# 科研（11）第五版余十一项　独立手例交接 [C2800]

Tier 1 - 核原验收工具在手例上能抓到的错误。不得据此认定正式实现或实物通过 [C2800][C2814]。
Action: none

**本机结论**　首次合成退出 0，共 265 次比较，11 组正例符合预期，32 个单改反例均识别到指定字段。原始输出 L264–270 有性质序列、输入和独立预期的复核、汇总、脚本后摘要及退出码。没有意外失败或重跑 [C2817][C2818]。可以并入原纸面计划的工具核收，未执行研究任务 [N01]。

## 第 0 步与先后次序

1. 先核原派发相邻回执的存在、摘要、末行和填时后摘要，再核正文。派发所列二十项原字节与另两份相邻回执的对应关系见底单，含九对正文绑定。原先已收四项与本次编号不重叠，未见与本次理由冲突的原证。旧拒件只作版本背景。与行政索引单独立推进 [C2800][C2801][C2803][C2805][C2807][C2715][C2716][C2787][C2788][C2799]。
2. 预先固定输入、手算答案及单改清单、程序、计划。先取得计划的 v6 有效回执，再首次合成。原样扫描 L101963、101970 对应两个调用。检查脚本首尾同摘要，输入和答案也分别在首尾核对。没有根据输出重写判据 [C2808][C2809][C2810][C2814][C2815][C2816][C2817][C2818]。

SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 原表与两份手例补页合读 [C2792][C2793][C2794]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 与设计补充 01 合读，本次只取原十五条内未办部分，不纳入后列组合、七代表或补充 03 [C1804][C1806][C1807][C2790][C2800]。

## 验收逐项判断

每项的逐字段预期、脚本路径和完整摘要、通过例及各单处错误按事先留存的计划和独立预期件。下表末列为原样输出行号，反例计数按独立改动计。一般反例核对受测记录副本与预期的精确差异，性质 13 还把三份单改送入替身落盘回读 [C2808][C2809][C2810][C2814][C2817]。

| 原性质 [C2792][C2793] | 正例判断及拒错范围 [C2817] | 识别数 | 原样行 [C2817] |
|---|---|---|---|
| 1 | 存位、重建、仅总数、缺证四路相符。增量抵消仍有出手位，单改证据或增量会错 | 5 | L5–19 [C2817] |
| 5 | 关门时沿原场和门前首个同分项。错取末项与把假想量清空均可识别 | 2 | L20–26 |
| 6 | 四群三段与原抽和重复抽均闭合。第三段反号、掩码和群外漏值均定位 | 3 | L27–40 |
| 7 | 连续修正独有的信号及两起点误差相符。N6 反号或漏加起点均定位 | 2 | L41–47 |
| 8 | 另路从原始小账本遍历键及增益，逐颗比最大值。漏非赢家、混入删除、漏不动均定位 | 3 | L48–73 |
| 9 | 两起点分别核开关及上界。S 关仍枚举。跨目标时重选和 S 单用都不能代原选 | 3 | L74–87 |
| 10 | 六个原边界档号、逐窗界、计数、均值与贡献相符。两倍边界和双零错档均识别 | 2 | L88–102 |
| 11 | 原表及两个重复抽号、分层、误差方向、比值和手例端点相符。逐颗先掩码，E 窗先取最大。固定分母、混用两列、换起点、错最大及错比值均识别 | 5 | L103–127 |
| 12 | 四个替身新域与旧域分开，旧件快照前后相同。开启调试或单格换版标记均识别 | 2 | L128–138 |
| 13 | 每颗每折写前独选，回读序号、参数、效用、赢家及首读替身一致。错序号或参数时赢家可不变。只改 CG 效用会错选 N6，写前参照也抓到这一点 | 3 | L139–236 |
| 14 | 独立穷举与两界逐颗、均值及重复抽均合。L260 的错误上界仍满足两界，穷举参照能识别。另识别漏不动 | 2 | L237–263 |

## 未覆盖项与后续

- 所有结果限合成。第 1 项仅以单窗总数示路径，不能补出逐窗证据。第 8、14 项三颗复用同一账本，颗间不同由第 11 项覆盖。第 10 项两种支持在手例中相同。第 11 项只核两种抽号等重时的常值尾段，没有选定研究分位算法或核真实配对表 [C1804][C2792][C2793][C2808][C2810][C2814]。
- 第 12 项是权限标记、目录、文件和本脚本摘要的替身。没有测操作系统权限、正式取场或正式程序链。第 13 项为固定候选与首读替身，各颗折复用同一并列例，只有 C 有两个候选。未核其他臂的选择细则、真实训练支持、容差或实际效用。没有以这些例子代替研究实现内的故障注入 [C2808][C2810][C2814][N01]。
- 本单只交工具及记录，实际正式版本、实物身份、授权与全链均无本轮结论。原四项不复跑，后续组合和新增议题不在本单。没有新的现场请求 [C2800][N01]。

## 前提底单、命令与破坏性命令扫描

- 第零步前提 [C13][C2591][C2592][C2700][C2800][C2801]，背景为研究规范第 07 版、纪律 v4 及上列首稿拒件、前单及核收 [C27][C1800][C2799][C2787][C2788][C2715][C2716]。验收表各行前提为第五版及补充 [C1804][C1805][C2790][C2791]、原计划及补页 [C2792][C2796][C2793][C2797][C2794][C2795]。版本范围另对 [C1806][C1807]，不沿引用开输入。无应有文件缺失的判断，未遍历目录查缺 [N01]。
- 所有相对名在本目录。以 python -IB -X utf8 后接脚本，记录留在 records。原文核对与节选工具依次为 [C2802][C2804][C2806]，输出依次为 [C2803][C2805][C2807]。样例和先定预期为 [C2808][C2809]。文证工具 [C2813][C1944][C1945][C1946] 另传正文名与摘要，按绑定设计读取。计划、相邻回执、文证记录依次见 [C2814][C2815][C2816]。执行 check_eleven.py [C2810]，各项判断直接据 records/check_eleven.txt [C2817]。
- 间接文件补列。合成在 records/toy_only 内独占生成。旧域为 old 下的 registered 文本，新域为 new 下 toy-a 至 toy-d 各自的 toy-window 及 toy-params。另有 selected_颗号_折号 的六个合成入选记录及三个 fault_ 字头的单改回读记录，均为工具产物，仅作写读替身。没有接站、读取研究件、写回旧件或送出数据 [C2810][C2817][N01]。
- 本岗 Codex 本会话扫描 [C2811] 原样附初次 [C2812] 和延至合成后的 [C2818]。末次 L101610–101986 覆盖 41 个工具调用，所列破坏性词项无命中，未见站点调用。只扫调用文字，间接项如上。同期另单的行政索引、旧缓存显示及自用工具更正另留原件，不作这里的结论依据。快照后只回看已存记录、整理本稿、核摘要及办理相邻文证，原样留在 records/report_gate.txt [N01]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1804 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C1805 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C1806 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C1807 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt | e5cc1661b790058f460bb18bcc7f2a32d0affc3b4508a524e7f2dd8c91d48fd4
C1944 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C1945 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C1946 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_queue_28.json | 97ee7234824d7e0e130092009fd378acc71f1fa544e7b1f68221d925f20396ed
C2715 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md | cb18b3d92f4d7962835ae1e4ccdb5f48a413744d8347739dbac3cff7e0b23d33
C2716 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.txt | 521679bf590d1bd0035a54564332eafc3a18cdd98c8297e7fb91ca06034766ef
C2787 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md | 5dd2878eba0313ed91473656b368e535e47bc564d059d8e373ee2a9efe9d1648
C2788 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.txt | 0d60bbae296f7d4a4691a84668a1f9f6fbb3f786328cb6f0f5b5922a8dcfef15
C2790 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C2791 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C2792 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226.md | aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436
C2793 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md | 1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1
C2794 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C2795 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
C2796 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226.txt | 796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97
C2797 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.txt | 03e9452a79bb33a866f805d224cef2e50ef40bba2758888e9a1ae2d27bd5d4bd
C2799 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\r5_eleven_draft_refusal28.txt | ab5ed2cd9c924018db9be747429562fc598b73b7edff582e867d0340aec0f714
C2800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.md | e191fa3415f7b67c1842886eed551623ff5762696c7c3ddcf7ecfac1c41bdd7d
C2801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.txt | e051d5dc78d6316e8c2a2d7af952ec0c71315c382fbf5e50c57e65f363add1d5
C2802 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\zero_eleven.py | c06c31d72319900c2986f1e1239d805391a05028d2538c8e14b2bd594c9a5e64
C2803 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\zero_eleven.txt | f77f0a2ec5b76958a8c899c7b812bf8d130f9f961ad6d7a00cad30b9c8365462
C2804 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\source_eleven.py | c5625744785cb1e099098d38bbd278c24becbe9eb7cc198345cba8184db97193
C2805 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\source_eleven.txt | 2c2a67ad2a8d4ada403926c48e39ef8d33e9b33b6e809e68c85e8d843162b7ae
C2806 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\clauses_eleven.py | ea57d45c0d561d862fa5cbf267e9f7b5dd49f253bbd059f0c43bc8971577851a
C2807 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\clauses_eleven.txt | 4b31bb9e603e998ce203fff9cbac252b235dd1a29a92428027f231fddd2e7bc0
C2808 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\cases_eleven.json | 3594d4416b81c5d62c44ee0619372ef0e7788533db8f7875ce127974aa1bbb3d
C2809 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\oracle_eleven.json | fa7967b582664244442555034a4f9937b64ba677d9a7075253d84f14dd1af1bd
C2810 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\check_eleven.py | be93e40e4314fd488370b4fde0183926aeb16faf16af0c465e2bcdd5316385fd
C2811 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\scan_plan.py | 088a2e05e26297a892c947bdd52d8776a21d09f5efdaf99b19986c831965565f
C2812 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\scan_plan.txt | aba4c0b95303751cceab1c09c6b97025c2043f993e78a0bc1e222ed94df1326a
C2813 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\v6_eleven.py | 8c13955463b14040c06239823f84c2dbfbed3c1a97a3d83eff93f7c35debe604
C2814 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\PLAN_R5_ELEVEN_PC_20261228.md | 3a90051869d2d9e5de99f113df9e8ad36755347256b15ef5e1e063b88bbfc795
C2815 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\CLAIMS_PLAN_R5_ELEVEN_PC_20261228.txt | 0ca43d456f58621e248992d83b961ff4addf1e60ab98de6e6108d97bab53b441
C2816 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\plan_gate.txt | b981115406cf7daf3ba19c5ee94999305225c0b0c64f8306a6732d49d280dc71
C2817 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\check_eleven.txt | 87e481f367ea9eaf8c222ecb453aa99ddb30df1a88821d78cff882da1875ed47
C2818 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_balance_1228\records\scan_final.txt | bf20091958859ab8665f002e31cda9a2b5f8ac75cda6ccffca4b868d9a773705
N01 | nocode | 本岗操作说明、核对范围、未见反证或未核边界与快照后手工补记，限本次本机任务，不推断站点和其他岗位状态。
```
