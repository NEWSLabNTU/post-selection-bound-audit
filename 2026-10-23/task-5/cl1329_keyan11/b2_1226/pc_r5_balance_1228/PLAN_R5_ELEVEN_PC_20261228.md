# 科研（11）第五版余十一项　首次合成前核对计划 [C2800]

Tier 1 - 只检验原手例能识别哪些错误。小例相合不能证明正式代码或研究产物合格 [C2800][N01]。
Action: none

## 第 0 步

先核派发有效回执的存在、原字节摘要、末行 RESULT: PASS 和填时正文摘要，再核正文原字节。派发所列二十件以及原计划、首补的相邻回执逐件定位，九对核末行及正文绑定。此前四项另有核收，本单余下十一项与原纸稿及补页相合，未见派发理由的反证。不复跑性质 2、3、4、15 [C2800][C2801][C2803][C2805][C2807][C2715][C2716][C2787][C2788]。

SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 原表与两份手例补页合读 [C2792][C2793][C2794]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 与设计补充 01 合读，本次只取原十五条内未办部分，不纳入后列组合、七代表或补充 03 [C1804][C1806][C1807][C2790][C2800]。

## 验收计划

各行的脚本均为本目录 check_eleven.py，SHA-256 be93e40e4314fd488370b4fde0183926aeb16faf16af0c465e2bcdd5316385fd，表列函数为同一文件的入口。输入 [C2808] 和独立手算预期 [C2809] 分存，先核各自摘要。只用同轴毫米整数、30 帧相同轨迹和分数算术。逐项核正确输出并逐字段对齐，负例每次从原正例单改一处，定位必须仅有该处。编号按原表，括号为单改数。手例条件据第五版 L88–112 与原表 L22、26–35，详细改位清单为预期件的 faults [C1804][C2792][C2793][C2810]。

| 性质及入口 [C2810] | 应符合的手算值与来源 [C2808][C2809] | 单处出错例，均须识别 [C2809][C2810] |
|---|---|---|
| 1 p01（5） | 单颗同折四臂增量依次 0、1、1、1。S 存位真、CG 比分数与门重建、N6 仅对总数、C 无证。不可拿非零代出手 [C1804][C2790][C2792] | S 位改假而增量不动。另各改重建、总数、证据类和增量 |
| 5 p05（2） | CG 同场不过门得 2。S 的 2、4 同分取序号 0，得 2，关门实得均为 0 [C2792] | 选末个同分项，或另把关门的 CG 假想量写成 0 |
| 6 p06（3） | 依次 11、10、01、00，三列各只在对应窗非空，合计 1、2、−3。重复 01 后总差 −3 [C1804][C2792] | 第三列负号改正，另改群掩码或群外值 |
| 7 p07（2） | 只有连续修正可达时得 2。两起点加 2 再加 1 误差 2。跨目标双开误差 1 到 3 [C2792][C2793] | N6 符号错使误差成 6，另漏起点使跨目标误差成 1 |
| 8 p08（3） | 手写账本另路从终点减原首选逐键穷举。含不动排删除，三颗同例上界依次按窗取 3、0 [C1804][C2792] | 单漏得 1 的键，另加删除键或负菜单不取不动 |
| 9 p09（3） | 两起点分别核，起点关得 1、上界 3，S 关得 0、上界仍为 3。跨目标开时原选 −2、重选上界 1，关时均 4 [C2792][C2793] | S 关上界清空，另用重选或 S 单用代双开原选 |
| 10 p10（2） | 六对按原序进 1、2、3、4、1、4 档。手例双开与可换支持相同，计数 2、1、1、2，贡献合 1/6，另验逐窗界 [C1804][C2792] | 把两倍边界或双零窗改入第 4 档 |
| 11 p11（5） | 原表和两抽按下文。两起点逐颗掩码再均，CG 总体与叠为 0、−4/3，N6 为 2、−2/3 [C2792][C2793] | 第二抽固定除 4，另改原表叠、起点、先均后取大或比值 |
| 12 p12（2） | 自造旧树快照不变，四新域写替身，四格同一脚本，旧域只读、第三格受限、新表不回写、调试关闭 [C1804][C2792] | 仅开启调试，另把一格同版位改假 |
| 13 p13（3） | C 同效用选小尺度、原序号 1。八臂 CG 与 N6 同为 3，较早的 CG 胜。写前独选，写后逐臂比序号、参数和效用，再比赢家及首读替身 [C2792][C2793] | 单改序号或参数仍须拒。单改 CG 效用为 2，回读改选 N6，须与写前赢家不符 |
| 14 p14（2） | 再据独立穷举逐颗核 H_C 不小于 S，CG 减 H_C 不超过 CG 减 S。第一窗为 1 对 3，另核关门、均值及重复抽 [C1804][C2792] | 只把 3 写成 2，两界仍成立，需由穷举识别。另改负菜单上界 |

### 性质 11 的分母与带

每场景先对三颗取均，最大值逐颗先取。按 ABCDE、AABDE、AABDD，全体分子依次为 (6,1)、(7,2)、(4,2)，全体分母均 5，可换分母依次 4、4、3。均值之比分别 6/8、7/9、4/6。分层按该抽重复次数。原表总体误差从 23/5 到 17/5，后两抽从 21/5 分别到 14/5、17/5。配对差按同抽减，独立核两端。手例只将后两抽各等重重复一万次，两尾邻位各落在同一常值段，故总体两端为 4/5 与 7/5，叠加两端同为 2/5。可换两端和比值端点同法见预期件。只检验这两种抽号，不指定分位算法，不生成或读取实际重抽表 [C1804][C2792][C2793][C2808][C2809][C2810]。

## 前提文件与命令扫描

- 第零步及排期前提 [C13][C2591][C2592][C2700][C2800][C2801]。规范第 07 版、纪律 v4 及原单首稿拒件为背景 [C27][C1800][C2799]。原四项只用上述收件与派发界定范围。正文、补件及回执为各行前提 [C1804][C1805][C2790][C2791][C2792][C2796][C2793][C2797][C2794][C2795]。后续版本仅作边界依据。无查缺目录或站端读数 [N01]。
- 工具与同名 records 原样输出分别为第零步 [C2802][C2803]、原件核对 [C2804][C2805]、条文定位 [C2806][C2807]、Codex 本会话扫描 [C2811][C2812]。命令为 python -IB -X utf8 加该脚本。文证工具及规则 [C2813][C1944][C1945][C1946] 另传本稿名与摘要，按绑定设计读文件。首次合成只在本稿文证通过后以同样解释器调用 [C2810]，留原样输出及独占替身目录 [N01]。
- 扫描快照 L101610–101927 共 33 次调用，所列词项未命中破坏性命令。仅为词法扫描，旧缓存和间接读写按上列补记。同期行政单及其显示工具另记，不用于本例。快照后仅整理摘要与文稿、复阅工具说明和提交文证。权限标记只作替身，其他带门臂只用单候选，不代定其并列规则，不验证真权限、正式容差、完整拟合、首读或真实带 [C2812][C2810][N01]。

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
N01 | nocode | 本岗操作说明、核对范围、未见反证或未核边界与快照后手工补记，限本次本机任务，不推断站点和其他岗位状态。
```
