# P12　四格无外来目标的本机接点交接　29A [C2900][C2901]

Tier 1 - 误将原评分混存件用作演练材料会越出本次范围。仅交纯合成投影与开件证据 [C185][C2900][C2921][C2924]。
Action: none

## 1　第零步与可送批的版本 [C2900][C2901][C2907][C2909][C2921][C2922]

r2 相邻旁证存在，末行通过，填后绑定与实件及来文相符。指定的 v4 全文、原单、学生续单与核收件摘要吻合。两技能与既有手例沿原版。原单与 r2 都明确第五版及签定补充合用，相冲依附页。28B 只结回读量纲差，28C 只结学生合成专项，未见与第 1 项补证理由矛盾的文件。未复核旧拒稿或重跑旧验收 [C181][C182][C183][C184][C185][C186][C187][C260][C261][C520][C521][C2900][C2901][C2902][C2903][C2904][C2905][C2907][C2909]。

已先交 P12_INPUTS_29A.md 和相邻回执。程序清单与完整摘要见该页和下列原据，原启动件 launch16.py 第 28 行至 accept16.py 第 250、268–277 行，四格共用 book16.py。旧 adapt 的四种布局含人工目标，原学生小例与 student28c.py 及 run28c.py 的正式专项分别留存。旧件未原地变更 [C12][C16][C17][C18][C500][C503][C2911][C2913][C2914][C2915][C2916][C2917][C2919][C2921][C2922][C2923][C2942]。

## 2　新旧差异和实际边界 [C16][C185][C1611][C1624][C2924][C2942]

新增 p12_bridge.py 第 215 行 run，例为 `run('AutoBot', 0, 'plane', 'both')`。只接内建格、合成颗索引、几何与世界。第 128 行只造无目标的菜单结构和人工坐标，第 41、93 行把已分离的原列布局归为窗键、折、物理替换行、对象对、原生与校准轨迹及位移，第 179 行在其后才构造目标。对外无文件读取器、回调、标签或真实示范接入。ledger 只认内部常量，demo 与 target 只准为空，额外误差列在投影前拒绝。此设计选择内存造例，避免先开旧容器再挑列。内部函数仅供合成接线，不构成来源核准或系统级隔离 [C16][C185][C2900][C2913][C2919][C2924][C2925][C2942]。

- AutoBot 保留原身份给出的物理顺序，核偏移跨度，按类别筛替换。手例反排替换，不能按候选排序替代物理行。NDPNet 和 DenseTNT 沿原 T1 排列，核递增序号、槽位与外池、替换次序，剔除删除和 O。DenseTNT 单核统一 B 的人工版标。Wayformer 由 b7 的窗键和外池数、连续有效槽和外池顺序恢复物理行。旧源码只作结构依据，未调旧读取器 [C1611][C1624][C185][C2913][C2919][C2924][C2929]。
- 坐标是另外造的米制轨迹，不能从模式、旧误差或聚合列推出。逐帧按替换后首选减原生首选取位移，按模拟目标减校准取残差，转毫米后核含不动的校准菜单上界。三个窗中无替换窗留空菜单。四种世界只核模拟目标所在窗、方向和大小，不判策略能否学到信号 [C185][C2919][C2924][C2925][C2929]。
- 同轴新例实际调用旧 book16.adapt，核可替换行号、折、位移和残差。只消费投影，不送入旧 learn。二维新例在第十六帧转向，保留每帧两坐标，核到上界。此前学生正控已核一般二维学生与单臂小例，不能据此称一般二维多臂拟合、求解证明、配对重抽或出表全链已过 [C16][C17][C260][C520][C2905][C2911][C2924][C2929]。

**下一接点。** 原岗先从首读绑定和逐颗访问账确认原程序树、合同、账版和对应成员、特征矩阵宽度及同折顺序。须单独证明合法无标签投影能覆盖首选轨迹、特征和原程序所需成员，混存件不能交给本入口。真实校准场、选参效用、赢家和阈值、各臂门位的可重建性仍未证。机制对照禁止用非零代理代真门。还缺一般二维联合解、原域无真值演练与真实首读逐窗恒等重现的独立证据。原域演练需另令，真实额外读取仍须逐格逐颗明确、走查与易逝证据清单。本轮没有现场核取、没有占用读取次数，MTR 另案 [C185][C186][C187][C2900][C2903][C2919][C2921][C2924][C2942]。

## 3　验收计划、实际开件与未比项 [C2924][C2925][C2926][C2927][C2928][C2929]

先固定 PLAN_P12_29A.md 和 verify29.py，文证通过后仅跑一次。四格各三颗、同轴和二维、四种人工世界合计 96 例，每例三窗逐窗比九项，另有 10 个单错反例，全部命中。records/verify29.txt 第 19–116 行正例，第 117–136 行反例和事件，第 137 行调用期间事件为空。混存、示范、外来标签仅传虚构路径占位。旧板块和稳定输入未重跑。检查脚本与三份模块前后摘要一致，退出 0 [C2925][C2926][C2927][C2928][C2929][C2942]。

同一记录第 9–18 行列模块装载。三次源码 open、三次字节缓存路径 open 探查、一次旧合成程序目录列名，缓存探查本身不证明读到缓存。三份来源为 p12_bridge.py、book16.py、exact16.py。调用段审计钩子对列明的开件、目录、改动、网络与子进程事件即时拦截，包括反例，均未尝试。范围限此 Python 进程登记的事件，未覆盖解释器启动、标准库与数值库预装、原生系统调用。验证器前后另读绑定源码，普通原输出由外层独占新建。没有打开研究材料 [C2924][C2925][C2929][C2942]。

## 4　前提底单、命令扫描及自用编辑修正 [C2902][C2939][C2940][C2941][C2942]

原样附 records/session29.json 与 records/audit29.txt。Codex 自用脚本从本轮开始到取页点读本会话两页，只留命令、变更和事件元信息，共 50 条系统命令、18 项新增。逐项前提、支撑节号、工具和背景见原底单。破坏性命令、越界变更、直连和系统命令非零退出均未命中。无本轮服务器命令、SSH 行段或应有而缺的指定文件。未证物料不推定不存在 [C2902][C2939][C2940][C2941][C2942]。

**v4 E 单列。** V8 自用写入调用解析时缺外层右括号，无系统命令事件。首片段和首错转录 records/draft_writer29.txt、records/draft_first29.txt，原字符诊断 records/show_draft29.txt 显示目标尚未生成。先写 records/writer_reason29.txt，另存 writer29_e1.js，records/writer_diff29.txt 证仅加一个右括号。仅再执行一次，摘要和生成件见 records/writer29_e1.txt。未改验收内容、预期或输入，未重复验收 [C2930][C2931][C2932][C2933][C2934][C2935][C2936][C2937][C2938][C2942]。

取页后手补工具为 pages29.js 后摘要与回读、底单保存、audit29.py 及扫描输出、本文与摘要、gate_k.py 和绑定文证程序、相邻 CLAIMS_HANDOFF_P12_29A.txt 与 records/gate_end29.txt，终稿文证按实际回读。系统隐式加载及会话内模板编辑未作为现场证据 [C2920][C2939][C2940][C2941][C2942]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主文与补充 01、补充 02 第九版、补充 03 第十六版及签字附页并用，相冲依附页 [C2900][C2903]。

```claims
C12 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\first16.txt | 6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1624 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C18 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C182 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt | 67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C184 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt | e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C186 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C260 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C261 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\CLAIMS_HANDOFF_R16_READBACK_28B.txt | 95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af
C2900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C2901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C2904 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md | 12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d
C2905 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_STUDENT_AND_AUX_28C.md | a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73
C2907 | sha | T5\cl1329_keyan11\primary_29a\records\zero_main.txt | de3baf350fce7b6ef128eb10a78ade35e1418a441df508eaaeb5ef0cfa1cc573
C2909 | sha | T5\cl1329_keyan11\primary_29a\records\sources29.txt | d7b54545f7569bc2982238d9f56c1f90286c661123f88ec60db5561341ce6315
C2911 | sha | T5\cl1329_keyan11\primary_29a\records\entry29.txt | 6a526663a3c72d413a58713eefd967dc6fb2bc6c9f0712c7c56040fbb4e902aa
C2913 | sha | T5\cl1329_keyan11\primary_29a\records\ports29.txt | 58c7352ea36368f7c76fbe44eb180f31e730a32e0f839a0ac7a0c51537b4d2a5
C2914 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\launch16.py | 8df6b5f3b6a0f9e317adf9f591c0ac17907449570ba004c0b9da455ea196a861
C2915 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\accept16.py | 2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484
C2916 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C2917 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\oracle16.py | e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791
C2919 | sha | T5\cl1329_keyan11\primary_29a\records\contract29.txt | 3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac
C2920 | sha | T5\cl1329_keyan11\primary_29a\gate_k.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C2921 | sha | T5\cl1329_keyan11\primary_29a\P12_INPUTS_29A.md | 10e9c5bf9da9fc44602617bacb4438ef0e27c9276fb61aaf9a3cf5699a2e968e
C2922 | sha | T5\cl1329_keyan11\primary_29a\CLAIMS_P12_INPUTS_29A.txt | 963d419000d7c1b754c9a220e1b5c8aba86c94e24952fd58a8104a2da07e5106
C2923 | sha | T5\cl1329_keyan11\primary_29a\records\gate_inputs29.txt | 78574f98952d91ac32d846e4855e2e7831d2987bf524148d2aefa31bab882ca3
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2925 | sha | T5\cl1329_keyan11\primary_29a\verify29.py | d61deb92628e72b0b179e8173b4812b0f0810e9f5169da7ae8b85288de698ac3
C2926 | sha | T5\cl1329_keyan11\primary_29a\PLAN_P12_29A.md | 0f011d99a4dd17b62f17d00df27a4a19d68444e8e3c64dc5bff2893460dc15ac
C2927 | sha | T5\cl1329_keyan11\primary_29a\CLAIMS_PLAN_P12_29A.txt | 35a4583d39cb13e7034865a10ea249d72af421dafcb0751af3590e726db59b9e
C2928 | sha | T5\cl1329_keyan11\primary_29a\records\gate_plan29.txt | 1425a145bee6f0df980fdc35aeb250c679d685fdeb48f2577fb3a547da2b1a81
C2929 | sha | T5\cl1329_keyan11\primary_29a\records\verify29.txt | 5cabb53fbde40cbe5e60abb9bb1cd831b7d05b5e04e36d4de19f9b3c506452ec
C2930 | sha | T5\cl1329_keyan11\primary_29a\records\draft_writer29.txt | 57320a5907cefc37e80d83ae5e9f9c92969541f6275206484f1cdd6990cc3bed
C2931 | sha | T5\cl1329_keyan11\primary_29a\records\draft_first29.txt | 197b97684b323bdb688e46dbd725976fee5ad9c366ff4ad3af1772605fd1efbd
C2932 | sha | T5\cl1329_keyan11\primary_29a\show_draft29.py | 08fb2b171905277f602ff4a2dbf0d89f56e42bdcc285723f37ec91ba656cbff2
C2933 | sha | T5\cl1329_keyan11\primary_29a\records\show_draft29.txt | 740aa71a6fde5107e8a646b814039bc9dfccbe8fe6808dac8c9facae1a675a49
C2934 | sha | T5\cl1329_keyan11\primary_29a\records\writer_reason29.txt | 9fc3d429adc58acc77db45eaa9cc32be11c130694a235b93c1544c11e81c278c
C2935 | sha | T5\cl1329_keyan11\primary_29a\writer29_e1.js | 5418ff4f095f70b44ea0b4a9147cab8aeae828b5abeadcd24ad2c470a5bac39d
C2936 | sha | T5\cl1329_keyan11\primary_29a\writer_diff29.py | 925171919f9a0dbe567896b208924cf23fb1f37dbb839294f8067921bdccc9ca
C2937 | sha | T5\cl1329_keyan11\primary_29a\records\writer_diff29.txt | f9810f5e730e937df35d7e0a6957160a1329c67aa36d2948ba53cb30ae3bbf6e
C2938 | sha | T5\cl1329_keyan11\primary_29a\records\writer29_e1.txt | 6ab2ee786cde8f116c6b036d901a798a708679c5647d413da45287c119155f0b
C2939 | sha | T5\cl1329_keyan11\primary_29a\pages29.js | 028e2d53015c37a0f88de3350de0d61d12ae09f83c42c7f67c88562b4277b355
C2940 | sha | T5\cl1329_keyan11\primary_29a\records\session29.json | 3f92037fa626e68862be6b1d70af97059b36748ce3c0693e7bd6459d89376645
C2941 | sha | T5\cl1329_keyan11\primary_29a\audit29.py | 85a20bfb5ec17336353e47758531a7f060e62ceadcc3be3f576894004ee9a9d3
C2942 | sha | T5\cl1329_keyan11\primary_29a\records\audit29.txt | b741eeed8755b835721c49a891bbee22bffcbeb9875d66ee1869a9821b5ba84a
C500 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C503 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\run28c.py | 3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df
C520 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C521 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\CLAIMS_HANDOFF_STUDENT_28C.txt | 8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69
```
