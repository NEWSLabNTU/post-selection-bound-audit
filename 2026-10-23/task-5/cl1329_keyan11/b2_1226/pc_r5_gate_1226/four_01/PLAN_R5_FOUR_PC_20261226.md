# 科研（11）　第五版四项手例的本机验收计划

Tier 2 - 两臂参数或实际门位错配会改变四群。最短距离错用赢家会漏掉交集。本次以独立答案和单处错误区分 [C01][C04][C09][C83]。
Action: none
本页只约定本机造数。承接原性质 2、3、4、15，不修改其他项，不接实物 [C01][C85]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版合读设计补充 01 [C24][C04]。
SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 十五条保留。补页 01 属其他四项，补页 02 补本单四项 [C09][C10][C83]。

## 第 0 步

先核派发与相邻回执的原字节、回执末行及填时后摘要 [C01][C02][C13][C14]。读取范围指示前的第 0 步记录在同级 pc_r5_four_synth_1226_01，保留原件。读到 L9 后转入指定的 pc_r5_gate_1226/four_01，复核原记录身份 [C01][C31][C32]。
复核设计、计划、补页与核收六组，设计补充按末尾 _2 回执，原计划和第一补页的回执按本地原字节取锚 [C04][C05][C09][C10][C11][C12][C24][C25][C83][C84][C85][C86][C32]。设计 L28–36 与独立穷举要求 L91 支持两臂分取、先验键再核增量。补页 L41 的零增益例与 L73–83 的交集例分别支持逐键核门与两套支持。未见与派发理由相抵触的证据 [C24][C04][C83][C32]。

## 验收计划

同目录运行入口 run_four.py，SHA-256 f135c5726e8cd5671cd4112e7073c121af3ca76df440ac5313e255055bfcac85 [C43]。命令为 python -IB -X utf8 run_four.py --fixture-only。输入 cases.py [C36]，独立手写参照 answers.py [C37]，被查小例生成端 mini.py [C38]。先存本页及其文证，再运行。入口在导入前与完成后核七件身份。每个正例逐项印观察和参照，每个反例还要准确命中指定首错字段，其他异常不当作检出 [C36][C37][C38][C43]。

| 原性质 | 检查脚本及 SHA-256 | 通过例和独立依据 | 单处变化，须拒 |
|---|---|---|---|
| 2 | checks/p02.py 58930c9e36194647e5dd71ff6a456cf480942999f76ccc7e5138d2c9f1d22966 [C39] | 原计划 L23、设计 L28–36、100、补页 L24、36。按臂对键、岭、尺度、门、带符号场和分数。双开窗 S 选乙得分 3，CG 加 1。另例 CG 场 2，门 1 时旧量 2，门 2 时旧量 0 仍有假想增益 2 [C09][C24][C83][C37] | 只换 CG 尺度为 S 尺度。另各自改 S 岭或分数、CG 开门位或关门实加值 [C39][C43] |
| 3 | checks/p03.py adae550110df93056a190d28d2cced798d46bfd5143e3a4cf9af034792f59d86 [C40] | 原计划 L24、设计 L31–33、48、101、补页 L25、35–37。物理序列中先不动和删除，替换 0 指甲，实加 2。S 等门关闭时留门前乙，旧量 0。N6 自己开时实加 2，关时 0 [C09][C24][C83][C37] | 单改开门执行索引为 −1。另各改物理行、S 门、N6 门、位移符号或关闭位移 [C40][C43] |
| 4 | checks/p04.py 8d34ae0044e85dade87cd61b885d947626ce06c9b51a3db679368a52bcd384ba [C41] | 原计划 L25、补页 L39–53。11、10、01、00 各一。第二窗 S 出手仍得 0。两臂各验普通开、等门关、负无穷门开及三种非有限分数配两门均关 [C09][C83][C37] | 只改第二窗标签为 00。另逐一错模型、颗、场景、折、账本键或消费位，错用含等号、误判负无穷门或漏判有限性。两零收益窗只错一处消费映射，群数和臂总量各自仍一致，逐键须拒 [C41][C43] |
| 15 | checks/p15.py c661a6ee267d02f66c6242aecf4d56717f39f831a45a4fd68919d7e536886427 [C42] | 原计划 L36、设计 L34–36、64、91、113、设计补充 L28–37、补页 L57–83。先从账本逐一穷举合法替换，原例最近 2、赢家距离 4。甲乙丙丁最近依次 3、3、1、2，双开仅甲乙 [C09][C24][C04][C83][C37] | 只换最近值为赢家距离。另分开误用 S 场、纳入不动、纳入删除、漏交集、两个严格边界各纳等号、混支持、漏掉不超过 e 的等号、调换分位标签 [C42][C43] |

### 手写参照与边界

所有量取原 30 帧同轴毫米例。用常值表示各帧，原生位置 10、校准位置 12，给定 u 就确定合成目标。负残差乘负尺度得到手例的场，岭标签 13、17 只用于查换臂，不拟合。用手写整数和分数精确比较，不对正式数据另定容差。两窗交换只改消费键映射，不改任何增量。总额核对是这个反例的前提 [C24][C36][C37][C38][C41][C43]。

性质 15 另一路按原生与动作坐标逐一取距离，按首个最接近 S 场的项独立定赢家。原例把最近值写成 4、0 或 1 仍过两界，须与穷举核对。甲乙丙丁逐窗 δ 为 −4、−3、−2、−2。A、B、交集分别统计窗数、比例和类内 δ 均值。双开的三类均值为 −7/2、−4、−4，全部可换为 −7/2、−3、−4。双开五分位均为 3。全部可换有序样本为 1、2、3、3，核 P10、P25、P50、P75、P90 的列序与暂缺状态，插值未明确前不报该组五个点值。原两套均值、差距及不超过 e 比例照补页底表逐格比。无增补性质 [C04][C83][C85][C37][C42]。

## 前提文件与命令扫描

- 前提按上述四行的编号逐项对应。派发和六组文稿及回执支撑第 0 步和各题来源。输入、候选与独立参照 [C36][C38][C37] 以及四个检查和入口 [C39][C40][C41][C42][C43] 支撑本计划。原第一补页 [C10][C12] 为范围背景。未追看下游材料。原门位来源、真实旧量、登记容差与实版程序不在手例核对内 [C01][C83][C85]。
- 工具为 research-core、research-analysis、PowerShell、Python、编辑工具、两次文稿核对 [C13][C14][C31][C32]、原 v6 [C15][C16] 和文证调用器 [C35]。Codex 自扫源为本线程会话记录，原样附 records/scan_plan.txt [C33][C34]。范围 97316–97471，17 次调用，97456 是扫描词表本身。变量展开见上列文件，截点后新增本计划、文证与核验记录，交付时再补自扫。未对实件作缺失推断，无查缺目录、服务器命令或读数 [C34][N01]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md | 5dd2878eba0313ed91473656b368e535e47bc564d059d8e373ee2a9efe9d1648
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.txt | 0d60bbae296f7d4a4691a84668a1f9f6fbb3f786328cb6f0f5b5922a8dcfef15
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C05 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C09 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226.md | aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md | 1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1
C24 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C25 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C84 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
C85 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_SUPP02_20261226.md | 24a1c6b67fcb6ca5c4c0df6e652d002b568ca89222f04c36f821987e58160ac4
C86 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_SUPP02_20261226.txt | 4a910ae5e1b5e9884a47e44c7e1d43b5064ef63bab80db02312dd13695215383
C11 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226.txt | 796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.txt | 03e9452a79bb33a866f805d224cef2e50ef40bba2758888e9a1ae2d27bd5d4bd
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_four_synth_1226_01\step0.py | c8871e8987b06007376d72d13955648ad4838eecb92e8f4dfdee24438e716aea
C14 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_four_synth_1226_01\records\step0.txt | ae852c106c9d5b88497fd394300f27dc3ce82413a85321d9d82d2cf75ca346fc
C15 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C16 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\paper_sources.py | aba90f8bee6e9f0e0f8438dba23168defe11b432a8f3284e46c75548b139e269
C32 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\paper_sources.txt | 1e4f6aad55fdb4f8fa45787a9d07653f5e5a4a38e255985fbd8410c2fcb54588
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\scan_pc.py | 9aaa810f29e39a288486e247be0b5442d1ad23d64c8c98bd382ef97a892faef0
C34 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\records\scan_plan.txt | 44b4e7541d6261d223e8a77fdf0f202d07ce58277334f0ac077520028a450248
C35 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\v6_pc.py | 600fb3f36362ec443c36c170a568188bd80ad7c04ee5f1190ecc299a0ae2093e
C36 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\cases.py | 2f9537d153072017e6c5529ebf98d3b53909807089d1a07bee202b941bda049c
C37 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\answers.py | 80f4381c4e1c532d9af6b456637330fd55c7048534946fb375269105af7367c2
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\mini.py | bbfd5a121aa367275d5bf308076459609843c8cff5e9d83fec49f276a80faa40
C39 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p02.py | 58930c9e36194647e5dd71ff6a456cf480942999f76ccc7e5138d2c9f1d22966
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p03.py | adae550110df93056a190d28d2cced798d46bfd5143e3a4cf9af034792f59d86
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p04.py | 8d34ae0044e85dade87cd61b885d947626ce06c9b51a3db679368a52bcd384ba
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\checks\p15.py | c661a6ee267d02f66c6242aecf4d56717f39f831a45a4fd68919d7e536886427
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226\four_01\run_four.py | f135c5726e8cd5671cd4112e7073c121af3ca76df440ac5313e255055bfcac85
N01 | nocode | 本次小例的范围、工程取舍及后续科学待定事项
```
