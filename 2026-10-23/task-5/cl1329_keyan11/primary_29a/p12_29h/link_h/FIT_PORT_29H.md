# P12　29H 两岗拟合与共用端内存交接 [C3090][C3092]

Tier 1 - 混用训练支持、目标或锚点会改变原比较。先独立核合成字段，再由各格按原件绑定 [C3090][C3092][C3098]。
Action: none

## 1　第零步和生成依据 [C3090][C3091][C3092][C3093][C3096][C3097]

两单及合同的旁证存在、末行通过、填后绑定相符。两格先前投影接通，空菜单和单颗错折已有原证。r4 直接调用为九景可分例。已核范围未见与本次分工相反的证据，不重测原例 [C3031][C3032][C3074][C3075][C3079][C3084][C3085][C3094][C3097]。

**正式生成尚缺原函数。** 第五版第 90 行指向原 06 起跑前的四世界做法。当前只可绑定四个世界名、主视图、同窗同世界三颗同目标与原锚、原序及单位。book16.py 第 21–47 行按颗变换人工轴，p12_bridge.py 第 189–194 行从单颗人工校准出发，shared_target.py 第 13–16、46–61 行为三窗人工锚，r4/reduced_h.py 第 50–58 行为九景特例。旧读端给出菜单来源，其校准残差和选择分数不定义生成信号。28C 是学生对照。上述普通程序均不足以确定正式生成。原运行保管岗须指回该次原生成函数与配置的普通源码位置、版本绑定，核原锚选择与基准轨迹、正式 F0 列及归一化到修正场、位移取哪颗哪条合法动作及空池处理、信号的方向尺度与合成次序、如有噪声的抽种和共享规则。不索取旧账本、目标或评分，不以假设填缺 [C16][C185][C2952][C2924][C2955][C3024][C3036][C3074][C3095][C3098][C3099][C3100]。

## 2　给两岗的接口选择 [C3031][C3039][C3090][C3092]

- 每格各自供 fit(cell, bank)。cell 是 intake_h.project 的 Cell。bank 为 intake_h.shared 产生的全序元组，与 cell.keys 同长，逐项为 (key, anchor, target)。anchor 为原锚标识，target 为只读 float64 数组，形状 (30,2)，毫米。每世界调用一次，同窗三颗各折保留同一对象。AutoBot 和 Wayformer 均用各自正式 F0 与各自列序、原窗及特征支持，不拼格、不硬写宽度。世界由共用端绑定到本次 bank，两岗无需按世界分支 [C2952][C3031][C3039][C3092][C3094]。
- fit 依次给出 (tag, a, rows)，tag 为字符串 06、07、08，颗在外，外折 a 依次为整数零至四。允许逐块 yield。rows 是全序元组，含无替换窗，逐窗 dict 只交 key, fold, anchor, target, cal, speed, train, utility, arms。前四项沿原窗及 bank。cal 为本折该窗校准位置，float64 (30,2) 毫米。speed 为该外折原切点给出的零基整数层号。train 和 utility 各是本格相应支持名到 bool 的字典，保留全窗、稀疏或分臂的实际差别，名由本格附说明。train 为非 a 折中本列可训练的行，供预测 f 时再排 f，utility 为本次选参的非 a 折效用支持，不能拿可换窗代替。原列缺失就报缺，不填假零 [C185][C187][C2952][C3039][C3092]。
- 校准段可先交 arms=None。进到后续拟合才将可换行的 arms 填成 dict，键为 rg, rs, cg10, s10, pg, ps, cg, nh, n6, score, pick, s_on, s。前两项为原岭网格位置，随后为原尺度乘十的整数。pg、ps 为已按各自尺度取向、未过门的场，cg、nh、s_on 是实际门位。n6 和 s 为已执行的增量，均沿加到校准上的方向。平面量一律 float64 (30,2) 毫米。score 为 S 门前分，pick 为本窗 R 子序列从零计首个最大，经 cell.records[j][i].positions[pick] 回到原动作行。无替换时不造赢家。各格另留选参、训练折来源和效用原证。没有原校准或速度层的窗不得冒充齐件 [C185][C187][C3004][C3039][C3075][C3092]。
- 共用端取 target 减 cal，核对原序、原锚、同窗目标、可换支持、同景分层与折外支持。格内拟合仅由原岗提供。共用端按外折组装学生和组合输入，后续底、本窗、借来、学生、合用及供体等量有原版实现才接。留出折输出再按原颗和可换序接 r4 的 bind、groups 与 paired_h 的全序同抽。关窗和无供窗保留。拟合材料未齐时停在可证层，不将缺项当零 [C181][C183][C185][C187][C2952][C3004][C3041][C3075][C3090]。

## 3　计划和前提 [C2902][C3090][C3097][C3100]

本件先交接口与来源。静核脚本 zero_link_29h.py 和 link_h/sources_link.py 的原输出分别在上级及本级 records。验收计划、两个全合成输入、计量及会话底单随本单续交。未接站、未打开实物或重跑旧例 [C3096][C3097][C3099][C3100]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本单指定第十六版与签字附页并用，冲突按附页 [C181][C183][C3090]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原第五版与签定补充合用 [C185][C3090]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 继续沿签定第九版 [C187][C3090]。
SUPERSEDED-OK deep_02.py 只读已点名普通源码的函数定义作来源，旧入口不导入 [C3024][C3020]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2952 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C3004 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C3024 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C3031 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C3032 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CLAIMS_CONTRACT_P12_29H.txt | 6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039
C3036 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\sample28c.py | 19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365
C3039 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3041 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3074 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\reduced_h.py | 6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d
C3075 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C3079 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\records\verify_groups_h.txt | d4b0bdac46dae89b82bcc19e88d566ec347c3d27b048eb179b64267ac46ea8c8
C3084 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\HANDOFF_P12_29H.md | 32903089f0da9ea5a4fca641427a09f32e6304765839c5d4a800e09deb501096
C3085 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CLAIMS_HANDOFF_P12_29H.txt | 204a9cb53f48d4120f2f000791376c455a87046cda2244b1013d15e76a26c882
C3090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_COMMON_LINK_29H.md | cb74de472afea145c095bdb5e52d54ea196aab50b797f6fde3164139a758d60f
C3091 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_COMMON_LINK_29H.txt | ca921e6ea012716a22f59e38b9907f81d3abe82c32127ab143bd37517f84a3cf
C3092 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_LINK_29H.md | 31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849
C3093 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIT_LINK_29H.txt | 1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83
C3094 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p12_two_ports_29h.txt | b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab
C3095 | sha | T5\cl1329_keyan11\primary_29a\shared\HANDOFF_SHARED_29A.md | ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033
C3096 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\zero_link_29h.py | 3f3349a4fdb2d472b88e674e1356cfd11354f28a549b4058389ceadd90c21814
C3097 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\zero_link_29h.txt | 8fa89c0970db9166969fc1ba8e697be3312ec0f859098f71e23d2916b6924252
C3098 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C3099 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\sources_link.py | e1246828851247e64562cd475f67633e757d7175ee0d4409fa443a9d0a9eec3d
C3100 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\sources_link.txt | 293fd5fe549d14b37766a8edbe6bc6319715e25571a9f817e47a42e8b3e16076
```
