# P12 29I AutoBot 模拟选参、门位和物理动作交接

Tier 1 - 仅本机合成，沿原 AutoBot 支持、算法和共用输出约定。[C01][C05][C06]
Action: none

## 第零步及接口

恢复派令、同一填时摘要及相邻 PASS 已核。沿第 07 版与 v4。原拟合首段及原回执保留。实际新增在原岗的 fit_h/29i，另一 A19 文件夹不参与模拟。[C01][C02][C03][C04][C24]

共用侧调用 fit_actions(cell, bank, rep, original)，原始纯函数用 bind_selection(workspace) 核代码身份后取用。传已审投影、同一次银行目标和本格分列的可换特征。返回 blocks 与 traces。blocks 可直接交 common_link.align 的 fit 回调。按颗及外折输出全窗，含原目标对象、校准、原速度层、稀疏训练和全窗效用支持。无替换窗保留原位并且没有臂；可换窗的门位、速率和效用沿正式支持。上游拟合只做一次，在原校准表产出时转交同一内存供选参。[C03][C05][C06][C07][C08][C09]

## 选参、门位与动作

1. C、CG、S、S_donor 与 N6 均用同轮模拟目标。原尺度、岭强度、门栅格、并列及供体搜索由原纯定义供给。训练效用按全窗零扩展，外折与请求折排除继续使用原校准支持。N6 按训练速度层拟合原方向与幅度；无层或零内积强制不出手。[C07][C08][C10][C11][C12][C13][C14]
2. traces 对每颗每折回参数、S 本窗与供窗动作、T° 和 S° 交叉选择、C 位移，以及原门分。动作同时给 R 子序、原物理行号与对象对。按原分数作严格门控，原有同窗输出中的物理位移决定执行；关门的可换窗仍保留门前赢家和零执行位移。无供窗留缺。[C07][C08][C10][C11][C14]
3. 共用 blocks 的 S 分数按共用毫米接口重算；实际门位与 traces 的原分使用原数学。两条路径若对物理赢家不一致则拒绝。只在这一边界校验，保留原选择及动作顺序，不以毫米显示分数代改原栅格。[C05][C06][C07][C08][C10]

## 首轮验收与来源

新验收首轮十三项合成核对通过，按共用 align 实收十五个颗折块。首峰并列取原行、相等门限关闭、缺供窗、占全窗分母、外折扰动不改变已选参数及错动作／错折拒绝均已核。保留计划、原始输出、脚本前后摘要和命令扫描。此处只认证人工输入上的交接与逻辑，原份 29H 测试未重跑。[C05][C06][C07][C08][C09][C14][C15]

本机受约束的普通行政副本显示，三颗的 HEADER、INDEX 与身份文件摘要都分别吻合原 CL250 出具说明。第三颗账本适用同摘要条件，与前两颗同法。原缓存 superset 索引和原折的同序关系由原普通写端和正式读取器交叉给出。本轮没有读取实际窗名单。实际逐件获准时，用其原 INDEX、缓存键及同序折核完逐行之后交付。[C16][C17][C18][C19][C20][C21][C22]

第三颗 S0 特征的正式配置和代码清单指向一致，CL279 已见交付未列它的独立产物及写出身份。与账本同摘要这项分开保留缺口。输入须按首次读取绑定做逐件匹配及整件无标签确认。实际原锚和正式共同目标按共用岗结论；本模块不造目标。下游组合、学生、重抽和计量照原分工。未开放实物、站端或评分，未发令。前提和首证见正文及 records。[C01][C05][C16][C17][C19][C22][C23][C24]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C03 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/HANDOFF_AB_SIM_FIT_29H_r2.md | 98a8761d5b49ddfb0d8c9603d721263b35cb5803e15f917ba1d930a3dd883ce4
C04 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/CLAIMS_HANDOFF_AB_SIM_FIT_29H_r2.txt | 9a455b5b7b5d13347009fb296bfb45363b7b9b1acf904ae5d0a23645832dc6dc
C05 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/FIT_PORT_29H.md | 16e1cf7c8f915d18145e3f8c54027bf1ca38949c07cbf910a02d5d520a2c8512
C06 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C07 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py | 96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0
C08 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py | cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2
C09 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/autobot_fit_h.py | b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C12 | sha | cl162_policy_pipeline_code/code/cl162/core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C13 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/PLAN_ACTIONS_29I.md | ca292cbc9a2a4c277082aa53571f5bbc7cd1d41b771d5919c7a8eaf4d88cd55d
C14 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/records/synthetic_actions_first.txt | f2a33bd1bff89af907f8154e7da082b32b5085347fd56c87808948a23167d5d1
C15 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/check_autobot_actions_29i.py | 4edaf56124ef25d46442430ee18504685a55cc02c1f38a0090cba2544119849b
C16 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C17 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C18 | sha | cl250_womd_eval_ledger_forward/REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C19 | sha | cl279_womd_analysis_port/REPORT_CL279.md | a4f7502ac9e4169bd1f96a0159868a0c5bc46f88a1d639563f47c76ec93fc142
C20 | sha | cl250_womd_eval_ledger_forward/REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C21 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C22 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/records/source_binding_first.txt | 826bda32216b892269b32d1b284f229067a9c825aaa787c3e18eb2a91924c0e3
C23 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/PLAN_SOURCE_BINDING_29I.md | c4b68bece0644771b3262ca6a7d684a298b778681aeaccf8dada2f10f5ceb681
C24 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/records/command_scan_actions_29i.txt | a6241ed757a70dd7ac2d78798e73c1c345d1c50f5ef5ecbaa210e48a04a6f6df
```
