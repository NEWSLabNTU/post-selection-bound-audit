# 29L 第 2 项 NDPNet 原账本单次投影交接 [C01][C05]
Tier 1 - 接错列会误判辅助项可用性，保留旧入口，可撤下本地适配器并从原交接恢复 [C01][C5117]。
Action: none
2026-12-29 12:04 台北。本机首次合成验收通过。只交原账本岗的内存接口与证据，供原统计岗接入 A25 对 N6 及 A27。原生菜单上界 H 在这份投影报缺。未开实件、接站、触及旧锁或追查 A20，无正式次数或计算资源支出 [C01][C05][C09][C10][C12][C14][C5100]。

## 0　核对派单 [C01][C02][C03][C04]

原单及相邻回执摘要、回执末行和填时后绑定相符。本岗所用十五项与原单一致。两技能按第 07 版，纪律按第四版。负责人要求并行，统筹授权限工程。原入口需要按键的双计数，旧简化行未保留 N6 原位，旧乙又可用非零代替，故从原行适配有实际缺口。未见本岗范围内与派单理由矛盾的原证 [C01][C02][C03][C04][C13][C27][C1800][C5114][C5123][C5126][C5127]。

## 1　接口及最小调用 [C05][C06][C5117][C5123]

同 verify.py 装入原六个普通模块，令 nd 为 ndp29l，op 为 one_pass_k。原岗分别核定授权侧 scope 和来源侧 bound，held 为本批已持原列集合。最小调用为 `op.reduce_once(scope, nd.source(bound, held, decode), ('A25', 'A27'))`。只需一项时仅列该项。不得把授权字段并集直接当作库存 [C05][C06][C1641][C1714][C1939][C5117][C5123][C5124][C5125]。

- decode 接收本次所需列集合，返回各颗的颗号、原过门布尔和独立单次行流。原解码端已核实菜单和索引后，需计数时在同一行用 `nd.Frame.measured(row, rb)`，rb 是原合法替换块。只取块长度和原 outside 长度。只做分解用 `nd.Frame(row)`。可直接传已核长度对 `nd.Frame(row, (nR, outside_length))`。合成验收走前两种形式，未独立验第三种调用。行由原解码器供给，适配器不读文件 [C05][C06][C5124][C5126][C5127]。
- 原列为 id、fold 和 F0-29 内 C_eval、S、N6、W1、W4、W2。A25 还要 S_abstain 及 N6_abstain 两个真布尔。旧乙第 301 至 306 行允许缺后者，本次不推断。任一列确认整列缺时，A25 单列缺项，A27 仍用可证增量及另一臂的真位。声明有列却行内缺失或类型不合则拒绝 [C05][C09][C5123][C5124][C5125][C5127]。
- A27 另取同层 other_totals 中的 CG|F0，保留原校准相减。nR 为合法替换行数，外侧长度决定可换资格。缺长度对或 CG 时不挡完整 A25。选择逐键比对三颗原长度对，仅核可换与否会漏掉正长度变化。长度相同不能证明身份或菜单相同。W 列与原总量的关系沿原核法，不能凭此检测同名 CG 数值被调包 [C05][C09][C5123][C5124][C5125][C5126][C5127]。

## 2　验收计划及首次结果 [C06][C07][C08][C09][C10]

PLAN.md 逐项绑定检查脚本、手算预期及单改反例。首次运行退出为零，运行前后脚本、适配器和计划摘要一致。原输出 records/first.txt，运行记录 records/run.txt。六个共用模块的摘要与加载位置相符，未启动旧解码程序或旧测试 [C06][C07][C08][C09][C10]。

完整手例只请求十三列一次，每颗四行。两臂均保留已出手但增量为零的情形。另四组分别缺 S 位、N6 位、外侧长度、折，最后一组未取流。十个反例覆盖错键、原序、折、资格、外侧长度、颗门、W 列、CG 列及两真位，拒绝原因均与预期相符。合成输出只说明此接口行为 [C06][C07][C09][C10]。

## 3　实跑边界 [C01][C05][C5100][C5119]

原岗仍须独立核对同版同批、三颗原门、原键序与原抽号及含重复的位置。已有原轴时首颗必须同序，其余按键归齐。无独立原序时，只能由原域在获准的同一遍首颗投影内核定并绑定，此接口不发轴、不替其他格造键。原索引递增、菜单合法性和 S 动作归属仍由原解码端承担。未验证实际库存、部署、原轴、真实过门或原抽 [C01][C05][C5117][C5119][C5123][C5124][C5127]。

原乙第 314 至 327 行从动作误差形成窗统计，现有单次入口第 57 至 59 行不提供 H。比值未接，未请求动作误差或额外流，不把未核库存判为不存在。实跑须由统筹核当次请求和环境后另给工程令 [C01][C05][C09][C5100][C5123][C5127]。

## 4　前提与扫描 [C11][C12][C14][C15][C16]

records/register.txt 逐项标注前提、背景与工具及所支持的编号。底单为本会话本单前二十二条本机命令和退出码。scan.py 同扫四个本机脚本，原样输出在 records/scan.txt。命中为新建目录、写新稿、输出重定向及程序内比较和注释。动态引用、导入及扫描后的交付工具已在登记中补记。无服务器命令，无应到未到的本机文件 [C11][C12][C14][C15][C16]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\step0.ps1 | 3f54d14ca00cde870d57c4a1becb0d3a65f1b4936b90d3a0a0f0fdcada6763fd
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\step0.txt | 959d19ff2784e5e6c129ae143f0664f013bd674a7699bc8b3d68ef85560d4e48
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\ndp29l.py | a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\verify.py | 354383e8ed9cc380e23296f51fa3024261362b7cf78cf60c3a2343f1dce1d500
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\PLAN.md | 178dca019dc02e8917c8a78c75bd7c827ad25b65a02188bf96c6d7431786f8bd
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\run.ps1 | cd4497f28b97a5aa334e02a383018e1a612227a5cfa5f06840fcbd6a778b8b11
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\first.txt | fc758f3422292ebb2b734a93803b796d77033b51b32543939dedb72d90b8e11d
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\run.txt | 79882f70bda575e574e896ef8c4905d8272938178d8bcdf695efe9e2cc16b33e
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\scan.py | 22cb6a012e29d8c636b6e7f891eb4296db693b33af1b6ae6d61eb467d519cbee
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\scan.txt | 2f08ad509d9750bb71642376a5640cd15409531140dfba6cb9e3f2ebd9c25fbf
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\register.txt | fab854b728b2b37ed2b433a4398555b042e8471bb5c7f872e8de1885656ad95e
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\commands1.jsonl | fc482706cac8443661de74deca58ef1cb2a3a4ad38ff695659d70256dae90826
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\records\commands15.jsonl | f692fc4d2c5707d5bef80d899ea7378192069d5e21b843eaa720f503c2b916f5
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5117 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\HANDOFF_ONE_PASS_K.md | 174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483
C5119 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C5123 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C5124 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C5125 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C5126 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C5127 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
```
