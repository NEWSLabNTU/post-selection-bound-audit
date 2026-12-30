# P12　29J 补充程序逐项走查与新增接口 [C3440][C3441]

Tier 1 - 本机人工验收。若把局部通过当成整格证据，须从原计划、原输出和本次范围逐项恢复。未发站 [C3440][C3491]。
Action: none

**走查结论**　补充 02、03 的原程序手例覆盖二十一项编号，学生正控另有原证。本次只验人工平面输入的新边界，三十七项符合预期。两格仍缺按拟用程序、原生菜单和分折包把这些检查接齐的证据，不能据此批准真读。计量沿原入口，独立于这次补件 [C3440][C3466][C3470][C3491][C3500]。

## J1　第零步与证据边界 [C3440][C3441][C3443]

先核相邻文证存在、摘要、填后绑定和末行，再核所列正文、原批、纪律、两技能和共用监督件。原稿分两组，重调归约没有带出全部训练权重的证书。现有证据支持分开补接口与准备计量，未见与派单相反的实证。核对件及原输出见 [第零步](records/zero_j.txt)、[交付索引](records/proof_map_j.txt)、[原验收来源](records/formal_j.txt)、[原行定位](records/anchor_j.txt) [C3202][C3203][C3437][C3438][C3442][C3443][C3445][C3446][C3447][C3448][C3471][C3472][C3259][C3232]。

六组历史交接分列回读、正控、单颗、同窗共用、平面分块和平面修正版。手例的目标、反例和期望沿 计划 PLAN_R16.tsv 第 28–48 行。原验收第 86–106 行逐项不符为零，第 107–108 行十六链通过，原启动第 87–90 行退零。旧回读差异保留，28B 原记录第 130–135 行仅证统一单位后一千五百一十二个端点，与学生正控分列。没有复跑旧例 [C3450][C3451][C3452][C3453][C3454][C3455][C3456][C3457][C3458][C3459][C3460][C3461][C3466][C3467][C3468][C3469]。

学生恢复按 28C 第 16–24 行。唯一正式正控为二值先验硬门固定步长，按未舍入甲大于零且十倍戊不小于九倍甲判，原输出第 352–357 行通过。连续门、变步长两项仅作描述。不能把原手例末行暂缓当作后续正控失败，也没有给两个难例增设门槛 [C3237][C3244][C3452][C3453][C3465][C3466][C3470]。

## J2　逐项对照 [C3238][C3244][C3245][C3462][C3466]

下列“原”均指 accept16.py 行号，“证”指 first16.txt 行号，“新”指本次 verify_fields_j.txt 行号。依补充 02 第 107–110 行和补充 03 第 308–324 行，原编号从 19 跳至 21。比对原程序实测内容，不把手例通过外推为所有指定反例均已在拟用程序实现 [C3238][C3244][C3462][C3466][C3491]。

- 16　原 128–143，证 86。改外折目标核教师、权重、学生字节，固定教师后改单折模仿目标核该折。新 82 只证明评价目标不进训练证书，未在两岗完整流逐折扰动 [C3462][C3466][C3473][C3491]。
- 17　原 87–89、144–146，证 87。两套非负权重，学生与本窗同列时继承学生并令 S 权重为零。新 76–81 验两种分组与窗数权重，未单验指定一维反号例 [C3462][C3466][C3473][C3491]。
- 18　原 147–151，证 88。抹掉评价候选，核学生和底加学生。未对新版整包另作候选、动作号和出手位同时抹除的字节核验 [C3462][C3466][C3237][C3483]。
- 19　原 90–92、152，证 89。丙取原底减单用 S，独立于三条等式。新 103–104 手例取负一，误取 CG 得正一，能区分 [C3462][C3466][C3484][C3491]。
- 21　原 75、93、153，证 90。逐窗先含不动独立穷举全菜单与代表菜单。新 105–106 验平面小菜单，未把三颗先平均 [C3462][C3464][C3466][C3486][C3491]。
- 22　原 94、154、276，证 91。代表命中保持决策。新 106 拒单号替换。真实代表须由原零模型独立给出，不能自填同一列充当对证 [C3462][C3466][C3486][C3491]。
- 23　原 95–96、154、196，证 92。核最近号、距离、两截和总额。新 105 核三十帧平均距离，同距时零号优先。未独立重算所有原生菜单 [C3462][C3464][C3466][C3486][C3491]。
- 24　原 155–162、199，证 93。结合平面修正版的二幂缩放、原列有理数乘回和方向证书。见证内用精确分数与根的上下界，不在浮点求解器上假定舍入为零。原重解逻辑保留。新 76–84 对两组与三组各五套训练权重，只核原坐标的可行点和下界，按训练窗数加权。超过千分之一毫米单列未解，不能改权重消除。尚无整格逐抽未解数 [C3462][C3466][C3288][C3239][C3460][C3473][C3491]。
- 25　原 163–165、204，证 94。核拆账总额及底系数不得放负，平面证书沿修正版。未据此宣称两岗全流已经逐列做过所有置换 [C3462][C3466][C3460][C3288]。
- 26　原 166–169，证 95。单例核去掉 S 后可追平，尚不能证明所有二维块均做过删列对照 [C3462][C3466][C3233]。
- 27　原 198、237，证 96。保留逐抽下界、最低六十抽和点值给出的固定候选，左端不高于右端。新 92–94 走原抽号接口，不涉及再读取 [C3462][C3466][C3232][C3485][C3491]。
- 28　原 205–209、239，证 97。原分块第三步保留双起点。新按块核 B₁、补出手、B₃ 与底及借来臂，原样本按折核 B₅。新 97 只有人工关窗小块，未证每个真实折 [C3462][C3466][C3458][C3239][C3485][C3491]。
- 29　原 210–213、240–242，证 98。新 97–99 核两道瞄准不等式、证书余量和短帧宽度，三比一加权与等权可区分。按块保存点值与缺口，不能将小例当全域精度证明 [C3462][C3466][C3485][C3491]。
- 30　原 170、214，证 99。只在两臂均未出手处补列，原两截分开；未在本次单折包复现两则完整反例 [C3462][C3466][C3233][C3485]。
- 31　原 98、171、215–216，证 100。用 CG 与 N6 出手位分截，每抽加回己，不能由增益推断掩码。新 89–94 同查缺供贡献 [C3462][C3466][C3484][C3491]。
- 32　原 217–220、243，证 101。新 95–96 两路先各取下端再取小，拒逐抽取小后取分位。原生 S 与借来规则还需按程序、参数和窗键独立核同 [C3462][C3466][C3484][C3485][C3491]。
- 33　原 221–224、245，证 102。两截分别核上界。签页第 11–20 行优先，分块程序第 71–116 行求解前固定，核岭参数、十进制网格整数交叉乘与出手块内 CG 未出手处先验。条件不齐保留原列，S 打分不动。三列借来位移仍需整格逐列复核 [C3462][C3466][C3245][C3233][C3248][C3485]。
- 34　原 100、172、227–231，证 103。签页第 30–34 行规定全有供窗且同菜单才卡零。缺供时借来不动，直接项保留，卡整截 W₂ 减 V。新 89–102 拒缺供误开和子集冒充整截。若实际缺供，读法须说明借来只能不动 [C3462][C3466][C3245][C3483][C3484][C3485][C3491]。
- 35　原 225–226、246，证 104。正反拆账每截每抽均保留缺供项。新 86–87 区分反向 W₃ 和细分 W，89–94 验逐抽等式 [C3462][C3466][C3245][C3483][C3484][C3491]。
- 36　原 103–104、173–178、234，证 105。轴向、翻面、换臂和同菜单沿原件。新 107–108 在两菜单按门前先验独立找赢家，拒门后替代。还要绑定原生门前赢家与方向拆账 [C3462][C3463][C3466][C3486][C3491]。
- 37　原 106–108、179–183、232–233，证 106。新保留同一学生与本窗权重，不过门。新 89–94、109–110 核双路径、空层与零分母。平面账本已有残差长度，尚缺独立逐窗核 F 减 V 不超过加权残差长度的正式证据，原标量检验不能替代 [C3462][C3466][C3473][C3484][C3491]。

签页第三节第 38–43 行仅修正文义，不产生新判据或新用例 [C3245]。

## J3　验收计划、接法和首轮原输出 [C3487][C3488][C3489][C3490][C3491]

[定稿计划](PLAN_FIELDS_29J.md) 第二节逐条写明预期、正例与单项变体，文件和脚本摘要见本件末表。文证通过后首次执行 [核对件](verify_fields_j.py)。[原输出](records/verify_fields_j.txt) 第 74–110 行为三十七项实质比较，末三行通过、脚本摘要不变、退出零。定稿前未运行的草稿和更名原因另存，差异见原扫描。反向 W₃ 与细分 W 分列，AutoBot 训练保留双排除，评价才取同窗目标减校准，未修改已验版本 [C3481][C3482][C3487][C3488][C3489][C3490][C3491][C3494][C3352][C3353]。

1. 先依原版本绑定 chain_i 及依赖，在同一进程引入本目录。每个世界的同一份同窗目标与三颗五折包交 packet_fields_j.consume(cell,bank,packets,ab=None)。Wayformer 沿原校验，AutoBot 另传同一 chain_i 下的 autobot_next_r2 模块。不得顺次消费两回。training_j.bind 保留一次学生，主分组沿原 fit，细分沿原求解、全训练窗继承。输出按颗、折、方案、臂列未证缺口 [C3259][C3302][C3371][C3473][C3483]。
2. 原抽号 ids 交 profile_fields_j.assess(cell,out,ids)。固定部分用 ledger_fields_j.series，重调在同一求解处观察实际可行点与下界，原样本补按折块、瞄准、新动作和宽度。未定义保留计数。菜单另由 menu_fields_j.review、axis、ratios 接原顺序的动作位移、同单位原始分数与门槛、独立代表号和门前赢家，沿相同键与抽号归并。不得从已报增益倒推这些输入 [C3232][C3483][C3484][C3485][C3486]。
3. 本次只以一个 Wayformer 人工折调用 fold_records。另用两个人工窗、三颗、二千个预置索引数组验记账和重调，前一千九百九十九次同号，最后一次只取开窗。它们不是二千份独立样本。未运行新增 AutoBot 完整流，未给两格做四世界联验，未将这些模块装入原监督。旧包与共用链原证只在原范围有效 [C3265][C3325][C3361][C3371][C3437][C3487][C3491]。

**放行影响**　走查须先分清原手例、当前平面小例和逐格实接。两岗应对接原生字段及整格隔离证据，本岗仍需将上列逐窗独立对证、拟合证书缺口和两条菜单路径接到拟用的完整程序。真实读入还须逐格演练、科学走查、易逝证据清单及本人决定。补充 04 不在此次证明范围。未取得真值、站点或额外输出权限 [C3440][C3483][C3484][C3485][C3486][C3500]。

## J4　前提底单、破坏性命令扫描与未覆盖项 [C3479][C3492][C3493][C3494][C3495]

[本会话两页](records/session_j.json) 经 [自用扫描](audit_jk.py) 生成 [逐项底单](records/premises_jk.tsv) 和 [原扫描输出](records/audit_jk.txt)。底单一百四十一行按前提、背景、工具逐行列明 J 与 K 支撑节号。截点内六十一条命令、二十四个新增事件，破坏和远端命令均无命中。无本轮应到而未到的具名来件，无服务器命令、SSH 行段或现场读数。未覆盖解释器库内部、V8、嵌套进程和其他会话 [C3479][C3492][C3493][C3494][C3495]。

截点后手补。采集器回读、扫描脚本、扫描原件与底单作工具及本节依据。另一目录交接草稿、同字节 gate_j.py、相邻拒件和 gate_meter_k.txt 属背景。该次两项安装路径引证被拒，原地停报，不作通过证据。本件、同目录 gate_j.py、相邻文证和 records/gate_end_j.txt 为本次独立交付与文证工具，终态以实际回执为准 [C3478][C3479][C3492][C3493][C3494][C3495][C3518]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 沿用已签合并第九版 [C3238]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 原第十六版与指定签字附页并用 [C3244][C3245]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 冲突按原签字附页 [C3245]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3233 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3237 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C3238 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3244 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C3245 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C3248 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C3259 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\weights_i.py | 08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906
C3265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\verify_chain.txt | c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9
C3288 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3302 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\HANDOFF_COMMON_29I.md | 1f57b3fa297f3af4c91b5fb7198d56a892ddbcd09a9ac13b80ff78618b95b04d
C3325 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\wait_next.txt | 2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322
C3352 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33
C3353 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C3361 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\records\verify_packets_r2.txt | 039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30
C3371 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C3437 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\HANDOFF_SUP_OPEN.md | 9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473
C3438 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_HANDOFF_SUP_OPEN.txt | 9aef29a6b9d10b82ff2fd806b15212c6e284f00ee84b3902a04a8c5dfc710428
C3440 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C3441 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PER_CELL_29J_r3.txt | c0d8903e9b139a714a6d20b1002cd610d5e7c508a1bbe6383fbde92048e04437
C3442 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\zero_j.py | 50cc9ed6ff3cdaad9909197a34c835fa1b7468527da4d0676255d60d7f50530b
C3443 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\zero_j.txt | f1b9f32c0f1b0becdcb5d295ad4e7b06ba39dafbb339bd8846bb79dc1600fc0a
C3445 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\proof_map_j.py | 6bc586e1b9e2e9ce8f8dbd2c08f9b14640f0665d04069857f1e124b39e440f7c
C3446 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\proof_map_j.txt | d6c9e05e244833f442c364615a858a734327b302fd53067de9724493c0cf0b20
C3447 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\formal_j.py | 9b425815b39512932a22defc2f71a4668efe153abb361a11d3ed763162797e0b
C3448 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\formal_j.txt | b8b9beaa0214699901df53118d3eb55de5a2de9bbd88593127fd0153d95c1880
C3450 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C3451 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\CLAIMS_HANDOFF_R16_READBACK_28B.txt | 95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af
C3452 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C3453 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\CLAIMS_HANDOFF_STUDENT_28C.txt | 8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69
C3454 | sha | T5\cl1329_keyan11\primary_29a\HANDOFF_P12_29A.md | 8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af
C3455 | sha | T5\cl1329_keyan11\primary_29a\CLAIMS_HANDOFF_P12_29A.txt | c632382aec51019dfe6d7d575ab74cfc36e0d6bf709d2c6ac8b638aea91e07c5
C3456 | sha | T5\cl1329_keyan11\primary_29a\shared\HANDOFF_SHARED_29A.md | ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033
C3457 | sha | T5\cl1329_keyan11\primary_29a\shared\CLAIMS_HANDOFF_SHARED_29A.txt | b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4
C3458 | sha | T5\cl1329_keyan11\primary_29a\block_29g\HANDOFF_BLOCK_29G.md | dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633
C3459 | sha | T5\cl1329_keyan11\primary_29a\block_29g\CLAIMS_HANDOFF_BLOCK_29G.txt | 73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a
C3460 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\HANDOFF_PLANE_29D_r2.md | 5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad
C3461 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\CLAIMS_HANDOFF_PLANE_29D_r2.txt | 2d54dbf791df2a50a6a6a940450e8257d04d52c606ba526630d40cadd021d622
C3462 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\accept16.py | 2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484
C3463 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C3464 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\oracle16.py | e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791
C3465 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\check28c.py | 56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3
C3466 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\first16.txt | 6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f
C3467 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\launch16.txt | daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7
C3468 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097
C3469 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\readback16_28b.txt | bf97588ec15aa017fbd13ad2d5ec4273097d477994b2e5a068d7f68d54e65174
C3470 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\run28c.txt | 69761f61972aa408da1c8c846af898808087271c1db57c5dda2e50ced82ab729
C3471 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\anchor_j.py | bf33cdf4dd869a249bf569ed24e0d963146f0f5ac9dd6111bd2f5b1d57471d07
C3472 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\anchor_j.txt | b1066c47bf53ab8d4e2071dc521e5082774304ae47887c8e79be33659e1e9eea
C3473 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\training_j.py | ae5ff76960defea2eba8bfb6a6a80561ddc87badcd1b6dd3a59293960dee4dde
C3478 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\gate_j.py | 2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3481 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\before_plan_j.txt | dc76ffc1cc2cc0039be3417e7913f1f901f8e6ded3102efd5905830b2dfe45b0
C3482 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\before_ab_j.txt | c899fa73589ec24dceb04ad5e99583363f2fee4f17c179b0d0b9186c1e2eb36f
C3483 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219
C3484 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ledger_fields_j.py | 0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1
C3485 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\profile_fields_j.py | cf1e94722592d0fe3bfd77375e65e4c0ff7032e1d83ed035ac53d5aeda7a7fb6
C3486 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\menu_fields_j.py | 9cf54852b9f6c037e4e88b3c53c3356686ef44d61c96693a4d09f31adeea0fae
C3487 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\verify_fields_j.py | b817b395febc17c7c4697c72190a9bc43ac4058270a4e4ad27e954c449bdc770
C3488 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\PLAN_FIELDS_29J.md | 24d4f1113ef1a0310915239f92c230b0e0a30d63dc7f4926ed2815bb181939d6
C3489 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\CLAIMS_PLAN_FIELDS_29J.txt | b21748e581b3e1707f901212a97dad9ee60235c38b26b4d82cbfd458d2ced6e6
C3490 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\gate_plan_j.txt | 2de2902d069bff99037ffcd948336722ebd5b3a4d2da6060bfccd3efb9ccb7bb
C3491 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\verify_fields_j.txt | 45e71461717438d4d268769fcfbffcb0db6e5af74d29bca00eb754d781066651
C3492 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\session_j.json | 0321575d709a0026c1c5796f493047153726f9c4742d7d418798d114d5a651ff
C3493 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\audit_jk.py | bca4ccdfd7cab9acea7b4765451a495ef1b9c624d19d13108078ff8638ce6a72
C3494 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\audit_jk.txt | 5e369b007701bee7f7a1559da8838271c00542256cda7e01d63f4f2b2a9ad4ce
C3495 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\premises_jk.tsv | 98ce810a9ef527d394b9777ee314d3cdc91dd75d6d518f40ad8ac61f6f0f34ed
C3500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C3518 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\records\gate_meter_k.txt | a5af0682b95b1d7d5736f9f7d896bfc404c044b793b003d889d791563c47afc2
```
