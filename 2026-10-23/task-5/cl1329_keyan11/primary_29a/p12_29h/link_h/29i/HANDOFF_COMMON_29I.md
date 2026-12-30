# P12 29I 第 2 项　共用生成、首格计时入口和第二格交接 [C3200]

Tier 1 - 生成口、拟合支持和计时范围分别交。仅本机新例，原域请求留统筹核发 [C3200][C3201]。
Action: none

**先接首格。** 由 Wayformer 原岗在具备原准入的单独进程传入 binding、parent、view 和空报告字典。共用入口 [chain_i.py 第 185 行](chain_i.py#L185) 的 wayformer 依次调用原 assemble、同格生成、模拟拟合、学生与五组合、固定配对和重解。当前可交审核的为程序连接与下面的局部实测。尚无原域四世界全链实测，不能据此发站 [C3200][C3209][C3224][C3250][C3260][C3265][C3269]。

## 1　第零步及范围 [C3200][C3201][C3202][C3215][C3216]

第零步脚本及原输出在 primary_29a 的 zero_29i.py 和 records/zero_29i.txt。读到正文第 10 行前这两件先落在上级的本岗原工作目录，保留原位。随后所有新件都在 p12_29h/link_h/29i。核派单及相邻回执存在、尾行、填后绑定和所列十五件摘要。两技能和纪律按第 07 版与 v4 核。未接站，未用旧输入、旧整入口、研究实物、评分、标签或私表 [C3200][C3201][C3202][C3203][C3204][C3215][C3216][C3285][C3300]。

- 上单生成函数留缺。原岗交接第 2 节及原配置已指到同一生成段，不再用旧手例补定义。原 Wayformer 给出全轴折流，原 AutoBot 只交校准和先验，符合本单分工。未见与本项派发理由相反的文件。通信状态沿派单，未另探 [C3200][C3205][C3206][C3207][C3208][C3209][C3210][C3211][C3212][C3241][C3252]。

## 2　原生成与首件 [C3207][C3213][C3214][C3240][C3241][C3250]

- [worlds_i.py 第 97 行](worlds_i.py#L97) 用原读端 data 和独立 view。view 沿 common_link.View，格名、F0、列名与单位、全轴和逐窗锚标识按原序给。只在本格取 06 第一条原生轨迹为锚，按物理行取 R 原序米制轨迹。先核原字段、三颗菜单、折和轴。锚标识不代替上游实际内容鉴真 [C3226][C3228][C3234][C3247][C3250]。
- 普通生成源码第 17 至 70 行逐行相同，原配置见交付第 165、166、181、192 行，对应顺序沿原守卫 AB、none、A、B。同一格采用本格 F0 和 v0，按原窗名播种，A 的毫米幅度先换米，B 的推力只用于挑选最近原替换。原米制加法顺序和单精度舍入后交毫米。空菜单仍有噪声，整格无替换按原投影停止。四世界顺序由本次 ORDER 指定，未调旧 four 的循环 [C3207][C3214][C3218][C3219][C3220][C3241][C3250][C3258]。
- 首件 [PLAN_WORLDS_I.md](PLAN_WORLDS_I.md) 先过文证，运行 python -B -X utf8 verify_worlds.py。原输出 [verify_worlds.txt](records/verify_worlds.txt) 共 56 项合成与来源对照，四种开关逐项按原式核，独改单信号分别不符。三颗在每一世界共用同一只读目标，空窗留在轴上。原迭代器在此只交接 [C3253][C3254][C3255][C3256][C3257][C3258][C3300]。

## 3　Wayformer 首格、共用下游与实测范围 [C3200][C3209][C3213][C3260]

- 原岗先落实原有序名单及例外、同一内容与首读原账绑定、父端鉴真、整件无标签证明和原软件身份。此处只接原读端 assemble(binding,parent)，普通源码按摘要装入。外部读取与核准均留原岗。本轮未尝试任何实物读取 [C3200][C3209][C3224][C3225][C3269]。
- wf_stream 消费 prepare 与 iter_folds。按 06、07、08 各五折逐项验全窗、可换训练、测试、共用目标与源窗动作。留原米制排序给出的赢家、分数、物理位置和门位，不用旧小例的毫米重排。门前 CG 及 S 场用选定尺度，N6 和菜单用执行后位移。保留供体自选、T 和反换、无供窗标志与校准。训练用该外折迭代器给的嵌套残差，留出误差以共享目标减该窗校准。只有测试位拼回折外 [C3221][C3222][C3223][C3228][C3233][C3244][C3245][C3246][C3260]。
- [chain_i.py 第 68 行](chain_i.py#L68) 每折对可换窗的 F0、该折 S 先验和外折切出的速度层接 28C 原学生库，示范为实际动作。原抽种不变。底、加本窗、加借用、加学生、合用按低三高七两组训练，继承用训练窗合并的平均误差。F 只在 V 原位换入同一学生位移。28E 四项按各颗和合并原量归约 [C3213][C3230][C3235][C3237][C3238][C3244][C3245][C3259][C3260]。
- 数值接法为 weights_i.py 的非负平均平面距离拟合。沿原继承线，先用 SLSQP 求主目标，列别名时按相同拟合场取更近表示，必要时再对损失约束求靠近起点的解。求解器退出异常会报错。这里只核零增量继承及本例的可行输出，未证一般非唯一情形下最近解及数值全局最优。不能把训练配权当作重解证书 [C3238][C3259][C3261][C3265]。
- [第 150 行](chain_i.py#L150) 按原全轴共用抽号，固定组合保留逐抽值，重解交原 paired_h.paired。仅返回内存对象，原域输出保管由受托调用者接。本次不交论文全表或正式判读。固定组合抽样与平面重解分列，未改原证书、重解判据或抽种 [C3232][C3233][C3239][C3260]。
- [PLAN_CHAIN_I.md](PLAN_CHAIN_I.md) 先过文证，执行 python -B -X utf8 verify_chain.py。原输出 [verify_chain.txt](records/verify_chain.txt) 28 项。人工新轴十一窗，十窗可换，仅双信号一世界。三颗五折，学生 75 组，30 行到平面分块，固定组合 2000 抽。记录含目标错位、颗错位、训练位和测试位反例。总计时约 89 秒，采样进程树峰值 142557184 字节。精确阶段数在该输出的 synthetic measurement 行。排除解释器、预先导入及报告导出。这个测试用人工读头，未运行真实父端或两千次平面重解。原域运行时长、内存及求解覆盖率仍未知 [C3231][C3253][C3261][C3262][C3263][C3264][C3265][C3300]。

## 4　AutoBot 已接与待接 [C3211][C3212][C3266][C3270][C3271]

- 原岗 load_autobot_views 的 data 和 rep 加独立 view，经 read_ab 返回 data、view、rep。autobot_i.py 第 7 行核全轴二十列与可换三十六列的键、位置、折、颗和 v0。只取 06 原可换矩阵造信号，整窗保持原锚与噪声，未把全窗列补成可换特征。原 fit_shared_target 交校准与嵌套岭先验 [C3242][C3243][C3266][C3269][C3273][C3275][C3277][C3278]。
- 第 24 行 autobot 接原岗 fit_module、math_module 和待接 select_packets(cell,rep,bank,priors)。后者须按 chain_i.py 第 17、42 行交每颗每折的全轴包，内折误差须排外折与接收折，另给本格门、菜单动作及供体双向反换。不得把旧校准的单排残差代入。现有来件不能证明该回调与实际原岗新程序一致，留此接点，不代造动作 [C3200][C3211][C3242][C3260][C3266]。
- [PLAN_AB_I.md](PLAN_AB_I.md) 先过文证，执行 python -B -X utf8 verify_ab_i.py。原输出 [verify_ab_i.txt](records/verify_ab_i.txt) 56 项，四世界三颗到原拟合，核空菜单位、物理顺序、两视图绑定和单位。未运行原岗旧验收、读端或 AutoBot 选参与下游。该段不作为第二格全链 [C3279][C3280][C3281][C3282][C3283][C3300]。

## 5　验收计划、前提底单与破坏性命令扫描 [C3202][C3284][C3285][C3299][C3300][C3301]

三份计划各自先固定脚本、预期、来源、须过例及单字段反例。三份原输出均为首次，实退零，三脚本及所绑程序摘要前后相同。扫描按非文件检查行计数共 140 项，无需另版重试。未将本机合成当作站端执行 [C3254][C3258][C3261][C3265][C3279][C3283][C3300]。

- 原样附 [本会话事件](records/session_i.json)、[前提底单](records/premises_i.tsv)、[扫描原输出](records/audit_i.txt)。Codex 本岗本轮两页至取页脚本回读，54 条命令、19 项新增。逐件 99 行，按所支撑章节列前提、背景或工具。未见破坏性或远程命令匹配。无服务器命令、SSH 记录行或需声明缺失的点名文件。原域未核资格另见第 3、4 节 [C3284][C3285][C3299][C3300][C3301]。
- 手补工具为采集后脚本摘要回读、会话记录落盘、扫描脚本与底单、本文及文证门、相邻回执和 records/gate_handoff_i.txt。V8 编辑、系统库、工具内部隐式读取不在命令匹配内。绑定程序依自身设计读取普通源码，列入底单。前提 §2 的投影和生成也用于 §3、§4，§3 的共用程序也用于 §4。分列前件只取原有效版。原版本及旧输出均未改 [C3243][C3249][C3270][C3284][C3299][C3300][C3301]。

SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 仅取原生成配置四行，不取旧输入 [C3214]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 依第十六版与签字附页合用，冲突按附页 [C3244][C3245]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 沿用原签定第九版配权与学生 [C3238]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 仅取第五版符号与原造数来历 [C3246]。

```claims
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3204 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C3205 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\HANDOFF_LINK_29H.md | ee7c8f9c1a56a561d0971d531c69a8b563b3e7ba251042e7a4b331213c144c33
C3206 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\CLAIMS_HANDOFF_LINK_29H.txt | cc19321f52422d26484dd4cd3fd705a3ca71901c51cfbb8320c423a44d87280f
C3207 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\HANDOFF_P12_SOURCE_29H.md | 80f049233b3e3229879eac08142919a1f904cfa5a629d869165d923dbbb331aa
C3208 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\CLAIMS_HANDOFF_P12_SOURCE_29H.txt | 4c8e96ed4b159603281e829ecb68d9e4601f0cc94dd4bbc4fad11b2ecfbb20df
C3209 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\HANDOFF_WF_FIT_29H.md | 73d44a406f975319c387d584cd8da7c6a408b4ef7a4e960af524069e9c3ed872
C3210 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\CLAIMS_HANDOFF_WF_FIT_29H.txt | d7302456da2939bc501d8f0eec1a9fe72bf685c3f24e38c6710b557ff8d09b81
C3211 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\HANDOFF_AB_SIM_FIT_29H_r2.md | 98a8761d5b49ddfb0d8c9603d721263b35cb5803e15f917ba1d930a3dd883ce4
C3212 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\CLAIMS_HANDOFF_AB_SIM_FIT_29H_r2.txt | 9a455b5b7b5d13347009fb296bfb45363b7b9b1acf904ae5d0a23645832dc6dc
C3213 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C3214 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C3215 | sha | T5\cl1329_keyan11\primary_29a\zero_29i.py | b1b98305df8788b76f1917431f29fa6182574912585dd61b9c99e6d36e7d8364
C3216 | sha | T5\cl1329_keyan11\primary_29a\records\zero_29i.txt | d7b284627951394c570363fe5018459f3d63da2eb2fd5f951334e628ea76f352
C3218 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\try53.py | 881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9
C3219 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\gate54.py | 79624d16dd36377794e303732588769fb1ec3b42679fbb9978d6607e6a0be7a7
C3220 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\cut53.py | ff231f7de04baeb04d8a6dc29c8746dbd3841cd2605ec911c85e6be0907a5248
C3221 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\kernels.py | 2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9
C3222 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\prepare_h.py | bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75
C3223 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\choose_h.py | e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28
C3224 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C3225 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C3226 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3228 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C3230 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C3231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3233 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3234 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C3235 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\sample28c.py | 19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365
C3237 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C3238 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3240 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\sources_i.py | 50dcdc66f1b762340ccc6873027f95e18d279f964c04337d83c8389a800fc5bb
C3241 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\sources_i.txt | 6b73e35f4b0ff80f87a6665c7f8b2763e018e2c165812a728c8f7ec3c4ed4300
C3242 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\autobot_fit_h.py | b0d6405338eaa225d6f9c94584ba22aad86311fba32730674b5ea5daf90e1a49
C3243 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\original_math.py | f1efcd2ee9fc85b5c9091179686e0a2f4e83ebb13fa5d6793b76116ea116e717
C3244 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C3245 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C3246 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C3247 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C3249 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\gate_i.py | 1a796b7d135fb5421cfaa0890407a254b5cd7cef49bf276bf96071cf5b80aea7
C3250 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C3252 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\port_sources.txt | 2e08609780a3bb0e125ddf3905ef97cfc6aa76cfad32663bafa16f653c2791c4
C3253 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\artificial_i.py | 993a976f67d8259aff808ec8e89f8daf78c2c7616b0a926fd5566f0859082b11
C3254 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\verify_worlds.py | 8a1a20aa6a8fc78b55cd9ff0d39196da5073d045d5389d44f2e86a4520b66068
C3255 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\PLAN_WORLDS_I.md | 38e8cf4e42ab2e4109aec3a3bf5d898714ed4dfa93da8025357a64b98eb4e0e7
C3256 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\CLAIMS_PLAN_WORLDS_I.txt | 3f966c662c5d3f759d0060fcc5f9d9ef59334a93a97ba376f6e2279df28560a8
C3257 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\gate_plan_i.txt | 6f917b61d8b7a9c3079eb4696457a6effb35892c4132d46ab1c82db950287090
C3258 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\verify_worlds.txt | 1436e21fdc3d3be23efc3526413a951c9ec6cceac81abee76ff8dd3d60f92ef4
C3259 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\weights_i.py | 08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906
C3260 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\chain_i.py | 91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949
C3261 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\verify_chain.py | 2be616c7383f9734f77f22c069206e7d25b57080d571f116e5a143e3df2bafed
C3262 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\PLAN_CHAIN_I.md | 4eb71c751c23f885c191988cb99aeecd4ddc472eefbc6d5ce2bb96178ae3ac2b
C3263 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\CLAIMS_PLAN_CHAIN_I.txt | c57645a3c511af99dc4e64470ac9b9ca981238c6a62da4553bae906785b49223
C3264 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\gate_chain_i.txt | ca2d282a48c5a3bf881bc82f285caa232ccc5c531fc5a315b9106d50f7586c52
C3265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\verify_chain.txt | c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9
C3266 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\autobot_i.py | a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f
C3269 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\ab_source_i.txt | ecb79f17c59153df3ab1d026311f118028a11fbc7341c53ac685ece88a39dec8
C3270 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\HANDOFF_AB_P12_F0_SPLIT_29H_r2.md | e1f79f70bf9e206d9a233879fc0c887bec2ec7c0af605807b5c8c2cf1d7a6ffa
C3271 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\CLAIMS_HANDOFF_AB_P12_F0_SPLIT_29H_r2.txt | 0dac5a691484ef7e2aa8786b2c38f1af331c7f10990a252f29cda0a733954c4e
C3273 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\ab_views_i.txt | 6e4612afb909e68515588debb072cb76cbfed71abdd9a980df1074820175a51b
C3275 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\autobot_f0_supports.py | 975ceb0639106b93cb53f55f5571ec441d0a459812715e6c2b2c810307f9d284
C3277 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\ab_binding_i.txt | 00e8cd50bbc05c2f961c5fd865a9f74fa05c2436f46d2492a8bf154646db768b
C3278 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\autobot_p12.py | 491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365
C3279 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\verify_ab_i.py | 5296f05c73d2421fc0115b38778b3728265112343c984173feb24143b509155f
C3280 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\PLAN_AB_I.md | 0d31a68619c83f4794b2e28e4c30de075cd638cdb2020c5b21aecfb9cb42418f
C3281 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\CLAIMS_PLAN_AB_I.txt | 9b9dd34c4725d0fdf2d9493d0813e4f50b6874cb0bcb1cf2cc509b2a768358dd
C3282 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\gate_plan_ab_i.txt | dcca3370bfa6f8807906f935d6681a2699d59e72f612895653962ea5a9b2e8c4
C3283 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\verify_ab_i.txt | 5ec1f8e566943b6360c1c098f0451c701c7a1e43db6dd10deae89ab040d3811c
C3284 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\pages_i.js | 56ccac87498d5e1ede5f2f4db0be898003c0d412b0bd3f69d3703da793b3b322
C3285 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\session_i.json | 0098a9823dcdf944164cbabd3bb05109e5112b85b793ec05d87ef9ad28f3062e
C3299 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\audit_i.py | 7243ceb850b4c3e0fb1c7df8151026fee1a02bf4f29129d1dab27a9a5166d4fa
C3300 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\audit_i.txt | c9fd07d4d9eacb288d5f202dfbed6cb4ea6bb1e1f78f5975bee12c9cf1b9f5f8
C3301 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\records\premises_i.tsv | ba4bfd0081d43a2cbc79873250e1a785d2ee2eeb74294befcf9901c712ed4f97
```
