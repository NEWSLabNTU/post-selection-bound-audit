# P12　29H 四世界共用接口交接 [C3090][C3092][C3111]

Tier 1 - 若误把人工输入当原格生成或拟合，模拟解释与排期都会错。可回核原出处和两格独立手例 [C3090][C3098][C3101][C3111]。
Action: none

**结论。** 两个本机人工输入已从投影接到四世界的目标对齐、折外支持、组合、分组归约和重抽前分块。正式生成的最短缺口是第五版第 90 行所指的原 06 之前四世界生成函数与配置。请统筹向该程序原保管岗取普通源码定位，连同原锚、修正和位移字段定义交共用岗。两岗拟合仍可独立按 FIT_PORT_29H.md 接校准和支持 [C185][C3090][C3092][C3100][C3101][C3102][C3105][C3111]。

## 1　第零步及生成核对 [C2902][C3090][C3091][C3092][C3093]

两份新单、原接口、上次交接的旁证存在、末行通过、填后摘要相符。第 07 版两技能与纪律见上级 records/zero_link_29h.txt。既有两格投影原证含空菜单及第三颗折错。r4 虽已完成缩量全抽次，直接入口仍接特制例。与本轮派发理由相符。连通状态沿派单背景，本轮没有核站 [C3020][C3021][C3074][C3079][C3084][C3085][C3094][C3096][C3097]。

- 点名普通程序的对应段见 records/sources_link.txt。book16.raw 是按颗人工轴，29A 早期单颗从人工校准起算，shared_target 的表为三个人工锚，28C 是学生专用对照，r4 是固定轴上的双信号手例。旧整入口函数清单没有提供该次正式生成绑定。不从这些例子推定哪颗、哪条位移或何种 F0 变换构成原信号 [C16][C185][C2924][C2955][C3024][C3036][C3074][C3095][C3098][C3099][C3100]。
- 确定可接的内容为按格独立、原序、主视图、四世界和同窗同世界三颗共用目标。原岗应核原锚标识与坐标、正式 F0 到修正场的列与尺度、合法替换选取与空池处理、信号组合及原有随机性。只求原函数依据，不要求开旧记录或提供逐窗实物。历史签收不另挡当前工程 [C185][C2952][C3020][C3090][C3092][C3098][C3100][C3101]。

## 2　两岗接口和实际接点 [C3031][C3032][C3101][C3102][C3104][C3105]

1. 两格各自用本格 F0。common_link.py 第 193 行 four(read_cell,view,generate,fit,combiner,downstream,report) 每格一个新报告，一次投影。第 35 行由 generate(cell,view,world) 返回格名、视图名、世界名和原序的键、原锚、毫米目标三元组序列。全窗按世界各生成一次，保留不可换窗。同一格不跨世界复用输出。视图和原锚须先独立提供，名称一致不证明来源 [C2952][C3039][C3092][C3101][C3105]。
2. 第 98 行 align(cell,bank,fit) 可单接两岗校准和支持。fit(cell,bank) 依次给三颗各五外折的全序元组。校准未到臂时允许缺臂，组合入口拒绝带缺继续。Outer.training 按支持名和接收折取训练索引，排除外折与接收折。selection 单列效用支持。weight_fit 只含非外折可换窗，held 只含本外折可换窗。核的是所交掩码，实际拟合是否正确用这些索引仍须各岗核 [C187][C3092][C3101][C3105][C3111]。
3. 第 169 行 assemble 逐颗逐折接 combiner(cell,outer)，返回两组配权及以原位为键的留出增量。第 151 行把实际门后臂和给定权重合成底、本窗、借来、学生和同权替换，再沿 r4 核门前赢家、目标、原锚和顺序。组内保留逐颗列，合并列按景先均三颗原量，再归约后相除。测试用显式权重、人工学生与无供窗，不证明原配权求解、合用臂、供体或学生重拟 [C181][C183][C187][C2952][C3004][C3075][C3105][C3106]。
4. 第 189 行 original_draws 接原 paired_h 的完整轴抽号和归约。本轮下游只执行原分块准备，未调用重抽、求解或 r4 造例。两个输入以不同列宽和不同窗位检验主视图交接，修正和位移均是人工平面向量。每格的真实训练、一般二维拟合和原域成本仍留缺 [C3041][C3075][C3090][C3105][C3106][C3107]。

## 3　验收计划和本机计量 [C3107][C3108][C3109][C3110][C3111]

验收脚本与两个人工输入先定，计划逐项含来源、须过例和单错例。计划文证通过后在 link_h 用 python -B -X utf8 verify_link.py 一次，实际退出零。原输出 records/verify_link.txt 第 51–64 行共十一项按预期拒绝，单独的跨世界错误保留失败阶段。两个正常作业以新报告完成，未混入该失败作业 [C3106][C3107][C3108][C3109][C3110][C3111]。

- 第 65–183 行每格四世界共六十个颗折块，AutoBot 五窗中四窗可换，Wayformer 六窗中五窗可换。共四十四份独立窗世界目标，每份在三颗共用。十六组各核三颗与一列合并，每列四项。无位移例的两个比值均留未定义。各世界每格分别移交十二或十五行到原分块 [C2952][C3106][C3107][C3111]。
- 首格 AutoBot 四世界合计约 512 毫秒，树 RSS 采样峰值 33308672 字节，三十六次采样。Wayformer 合计约 621 毫秒，峰值 33656832 字节，三十八次采样。每格各一次计量，十四条记录含整格、读入和各世界三阶段。起止 UTC、实际秒数、采样峰值、间隔、缺项及状态见第 65、122 行，逐段拆行见扫描附录。两次正常例采样读取缺项为零，各只见一进程。采样可能漏短峰，树合计可能重复计共享页。耗时含手例支持记录与分块，不含原域读取、实际训练、两千抽、启动导入或导出 [C3040][C3105][C3107][C3111][C3115]。

## 4　前提文件和命令扫描 [C2902][C3112][C3113][C3114][C3115]

原样附 records/session_link.json、records/audit_link.txt。Codex 本岗同回合截至取页共三页，含上次修正与收尾。前单依据沿旧扫描和终收。本次从 zero_link_29h.py 写入准备起，新增二十五条命令、九项文件新增事件，非零退出为零。六十一项底单按用途和节次逐件列出，未见直连、破坏性命令或任务外改写。新增独立模块，旧件不动。文证包装器相对上单只调目录层数，差异附扫描 [C3030][C3083][C3084][C3086][C3103][C3112][C3113][C3114][C3115]。

手补包括取页后摘要、记录文件和扫描脚本写入、原输出及回读、本件文证脚本与绑定工具、相邻回执和 records/gate_final_link.txt。未覆盖 V8 编辑表达式、系统和原生库的隐式加载及其他会话。本轮无服务器命令、SSH 行段或点名应有而缺的文件。正式生成依据未绑定不表示原程序不存在 [C3103][C3112][C3113][C3114][C3115]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本单指定第十六版与签字附页并用，冲突按附页 [C181][C183][C3090]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原第五版与签定补充合用 [C185][C3090]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 继续沿签定第九版 [C187][C3090]。
SUPERSEDED-OK deep_02.py 沿指定普通定义核来源，原入口不导入 [C3024][C3020]。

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
C3021 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C3024 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C3030 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C3031 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C3032 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CLAIMS_CONTRACT_P12_29H.txt | 6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039
C3036 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\sample28c.py | 19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365
C3039 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3040 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3041 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3074 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\reduced_h.py | 6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d
C3075 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C3079 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\records\verify_groups_h.txt | d4b0bdac46dae89b82bcc19e88d566ec347c3d27b048eb179b64267ac46ea8c8
C3083 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\audit_h.txt | bbad05e52246c8faf8bef0d0511606f8cbffba9fa931cd453b92355fed7a0d04
C3084 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\HANDOFF_P12_29H.md | 32903089f0da9ea5a4fca641427a09f32e6304765839c5d4a800e09deb501096
C3085 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CLAIMS_HANDOFF_P12_29H.txt | 204a9cb53f48d4120f2f000791376c455a87046cda2244b1013d15e76a26c882
C3086 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\gate_end_29h.txt | 54eb062b6407ed403cad04c674c43cdd260433a60b8431d5ecf45de012c61d98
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
C3101 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\FIT_PORT_29H.md | 16e1cf7c8f915d18145e3f8c54027bf1ca38949c07cbf910a02d5d520a2c8512
C3102 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\CLAIMS_FIT_PORT_29H.txt | d3d7eafc3c2394af27d7d7d1f331cc01a6be34a79720e810c1ab3f5bd02d9480
C3103 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\gate_link.py | 8a4e7d03cf71baf05b5d6737f1faef64a65be7dba165d7cb4ad631edbe3d715d
C3104 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\gate_fit_port.txt | e9970db608dd0ef648901394912f51bab9cdd043b6de401c3c182e45ed240f8c
C3105 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C3106 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\two_inputs.py | 5fef92d177f641320fa55fb782e6a9448fcbb1d0f0ee52524f9620d8dda52346
C3107 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\verify_link.py | 3ded07e26012054f633bcfc4293c39277413eda16ee462939baf51cab057731e
C3108 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\PLAN_LINK_29H.md | 9e7283818e5ce43fc4beee787234010f945897bf00ce2ef72b79c4f5f56171e9
C3109 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\CLAIMS_PLAN_LINK_29H.txt | 8a8e9d388a2be30dc3036958230bd2d5942e1f2d5e0a844b4525ed409282db81
C3110 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\gate_plan_link.txt | 8d8669be850b76007a9fb322e74aee7941ebedc1ffbfd26d99145d87e4dbea65
C3111 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\verify_link.txt | 7f5f2cc94a10424e9b2a73c912f97fa8b854fb19f373c3476fb01f0f24adbba4
C3112 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\pages_link.js | 208237703785c27b875429b1f6d598f6292b2bea62916519334cc845ed8bf6e2
C3113 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\session_link.json | eb741c0b0a5f4f3bef5198499a6a87104592f5d6ed14fa9495ff7a56d4e3f8b8
C3114 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\audit_link.py | cd895bc775dac3fe3a8f6331207c1138f9aed1769c609ba3cf672ee4655b835e
C3115 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\records\audit_link.txt | 9c90f0ad66b1cbf6c9a85fbfc1f2a5d6dc935b12936905b1fcbe959f9e1c4e61
```
