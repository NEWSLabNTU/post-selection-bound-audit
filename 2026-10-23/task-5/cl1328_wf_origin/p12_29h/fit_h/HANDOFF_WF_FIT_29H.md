# P12 29H　Wayformer WOMD 单格模拟拟合交接 [C1][C6][C11]

Tier 1 - 仅本机程序和二维人工例。若把可换训练窗当全窗分母，或把内折预测当外折结果，模拟会失真。实物与现场未接 [C1][C3][C38][C39][C42]。
Action: none

## 0　第零步和适用范围 [C1][C2][C3][C4][C5][C6][C7][C11][C12][C14]

本次只接第 1 项。先核新单回执存在、填后摘要和末行。新单、首批单、共用约定、原岗首交的回执依次与正文 18、17、13、62 项逐行相符。仅按已签回执行核原引用，未沿引用去读日志或资料。两技能与第 07 版一致，按 v4 全文办理。未见与派发理由相矛盾的文件或状态。统筹既有两格合成只验传入，故沿用投影，新增本格模拟拟合及回传。本人四处修订不变，既往签收缺项不另立前置。原通信状态沿派单第 4 行，本次未确认变化 [C1][C2][C3][C4][C5][C6][C7][C8][C9][C10][C11][C12][C14][C21][C30][C49]。

## 1　接法与真实来源边界 [C6][C8][C11][C13][C19][C38][C39]

调用方沿原共用程序加载 intake_h。令 cell = intake_h.project(data)，bank = intake_h.shared(cell, world, generate)，将两者原样交 p12_29h.fit_h.prepare_h.prepare(cell, bank)。若尚未投影可选同模块 project_and_prepare(data, world, generate)。两法只走其一。由共用方每格每世界给同一目标，按原窗序一次交三颗共用。本岗不造生产目标。返回 p 后用 p12_29h.fit_h.choose_h.iter_folds(p) 顺取颗 06、07、08 各外折 0 到 4。每项保留全轴，只有 f.test 标出的整折才可拼回折外量。f.test_idx 是其中可替换位，不能用来构成全窗分母 [C6][C8][C9][C13][C18][C25][C26][C27][C28][C29][C38][C39][C40]。

真实输入仍须按原岗首交第 1 至 3 节核定独立名单、例外和缓存原序、正式 F 账本与首读同摘要、原写端及物理行版本、整件无标签资格、父端鉴真、逐件审计与隔离。程序只认上游原投影，不能由 action 序列推出名单。四个外部账本模块与实际部署一致性尚未核定。本机未接站、未开实件、未读旧评分和真值、未签发。首格原域总时长和全进程树峰值由共用侧实测，不能由小例估算。下游机制、抽号和计量仍归共用岗，本次不认整链完成 [C1][C4][C6][C11][C13][C15][C18][C19][C20][C21][C22][C23][C24][C30]。

## 2　公式、单位与支持 [C11][C13][C16][C17][C32][C35][C37][C38]

本次不执行原评分入口。仅从原安装源码静提取指定定义，另件核对原函数与类的语法树，去掉跨模块限定名以独立使用。原算式、网格和排序沿原定义。有限数组守卫单独接成 finite。来源见原软件树 readers39 下 native 第 115–146 行、cl298_core 第 153–178 行、analysis_core 第 50–66 行和 cl243_core 第 15–61 行。原可用性门、外部对照、N4、其他轨迹和旧评分入口均未接 [C1][C11][C15][C16][C17][C31][C32][C33][C34][C35][C36][C37][C40][C42]。

prepare_h 第 22、79、94 行起分别核轴、校准和组装。沿原 vehicle_day 和折函数复核，保留原 36 列、全部窗与 L。L 为零时历史前 18 列按首读置零。只取 x 第 20 个零基位置的锚速。p.train[K] 只含排除集合 K 外可替换窗，决定十分位切点、右入层及训练。p.tier 是原三层，p.cuts 和 p.strata 按排除集合取。空十分位回退同三层中位数，仍空则停。p.keep[a] 含外折以外全部窗。训练残差在 K 之外再排该窗自身折，候选效用和行动率先在全轴补零再按 keep 取均值 [C8][C11][C13][C16][C17][C23][C32][C35][C37][C38][C39]。

p.seeds[tag] 的 Y0_m 和 E_m 为米，误差按原生减模拟目标。calibration_m 是单折排除校准，residuals_m[K] 保留额外排除的残差。cal_mm、target_mm、u_mm 为毫米，u_mm 为目标减校准后原生。baseline_mm 保留无替换窗。折对象 f.u_mm 在内折另排外折，训练时不能用单折量替代。本岗收到的是共用方毫米投影，计算前按原定义转米，原生与相对位移重组 R，无新增轨迹来源。未用实件验证跨单位转换后每个浮点位 [C6][C8][C11][C13][C16][C38][C39][C42]。

## 3　拟合、候选与物理动作 [C16][C32][C35][C37][C39]

choose_h 第 15、26 行起按排除集合训练岭模型和 N6 层方向，内折排外折与本折，外折只排外折。第 79 行选参用 f.train_idx 的内折预测，按 f.keep 计零延拓。沿原 cl298_core 第 178–232、274–301、306–376 行，C 用精确平手，CG、S、Sdonor 和 N6 沿原容差、缩放或步长、惩罚、行动率与网格次序。f.grids、f.choices 给各候选和原胜出参数，U 为模拟毫米增量。f.arms 按 C、CG、N6、S、Sdonor 取，门位 act 单独给出。未取用其他科学分支 [C1][C11][C16][C32][C37][C39][C42]。

第 45、54、111、124、145 行起分开菜单、实现和返回。仅原生和 R 参与，等分取原序首个。供体沿 cl259_core 第 243–255 行用可换同层异日、原速序及 UTF8 键。两菜单先定赢家，再以受体对应残差算模拟增量。j 为 R 内序号，position 是源窗原物理行，actions 为出入对象，source 是源窗位。executed_position 在未动时为负一，缺菜单不造动作。raw_mm 是门前建议，move_mm 是执行位移，gain_mm 是相对该校准的增量。S 两路 prior_mm 为位移方向，直接修正的 raw_mm 已含负号和所选步长。T 以 S 所选参数换供体菜单，R 以供体参数换回原菜单，复用已算候选。C、CG、N6 的 prior_mm 是未缩放预测的反号，不能拿来替代 move_mm [C6][C8][C16][C26][C27][C28][C32][C35][C37][C39][C42]。

## 4　预定验收与实退 [C3][C40][C41][C42][C43]

先定验收脚本及计划，独立手算和单错反例见 C41。以真实共用投影、共用目标接口接人工三颗十五窗，三颗五折均走本机新程序。每外折八个可换训练窗，十二个分母窗。校准排除、等速并列、空层、原动作次序、同一外折单改一个目标时内折候选与动作不变、无替换窗补零均按计划核。验收脚本内的源码与合成比对合计 865 项相符，首次退出 0，计划、脚本和三模块前后摘要不变。仅为二维人工工程验收，未做真实模拟、正式评分、共用重抽、其他格验证或重跑原验收 [C8][C9][C10][C11][C20][C38][C39][C40][C41][C42][C43][C49]。

## 5　前提与命令扫描 [C3][C44][C45][C46][C47][C48][C49][C50]

Codex 当轮本单实际 shell 第 1 至 29 条按原前缀和独占新件正文索引留底，扫描命令和新增脚本。逐件用途与支撑节见 C47。核 43 件及两技能，三个脚本实退均为零，未见破坏性命中。扫描原文及外层退出见 C49 和 C50。没有应有却不存在的本机派件。未向其他会话另发，未访问原日志 [C3][C14][C30][C33][C36][C43][C44][C45][C46][C47][C48][C49][C50]。

尾段手列。独占写三份底单、前提表、扫描脚本，固定后执行并留外层退出，查看末行。其余为工具内展示与组织、独占写本稿及原 cl958_reviewer_tools_v6/r3/commit_gate.py 和 cl834_reviewer_dispatch_conflict_check/handover_digest.py 对本稿、已列本机普通依据和相邻回执的核对，文证以实际回执和终交读回为准。未改原件或清理 [C3][C44][C45][C46][C47][C48][C49][C50]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIT_LINK_29H.md | 31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIT_LINK_29H.txt | 1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83
C3 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C5 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C6 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C7 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CLAIMS_CONTRACT_P12_29H.txt | 6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039
C8 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_two_ports_29h.py | cffd7a9e92316383dfb7456519e35ec0f94596c007874f6e4842f701b45ce085
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p12_two_ports_29h.txt | b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab
C11 | sha | T5\cl1328_wf_origin\p12_29h\HANDOFF_WF_P12_29H.md | 4e9a3b2e10aba70da6918902a49cb1da5b92f86ca157db34df548ead2fff73e9
C12 | sha | T5\cl1328_wf_origin\p12_29h\CLAIMS_HANDOFF_WF_P12_29H.txt | 343d08c791681dd2617913f8dcdf6110200047c2d60bdba9f863ecbd4ff3f3c5
C13 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C14 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C15 | sha | T5\cl1328_keyan10\wf\cpu28\inactive28.sh | 7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2
C16 | sha | T5\cl1328_wf_origin\p12_29h\records\fit_source.txt | aaf5ae71e8d347e6502294b0529ffc80716684cf8f349bc5d274839fb886f477
C17 | sha | T5\cl1328_wf_origin\p12_29h\records\fold_rules.txt | 8691cd3b5d97a3f9130d5cc19d592c225415c26623098cbf5db5ca11bc07199e
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C19 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C20 | sha | T5\cl1328_wf_origin\p12_29h\verify29h.py | 7e9ed911a1dfd3af5336087fa1f6d2fe0dbc1c266a42a9feddf0721cf5f2e508
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C22 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
C23 | sha | T5\cl1328_wf_origin\p12_29h\records\feature_source.txt | decbbf33213e88759c2af281c376ead5ad000e168391c6b76ca994f12ef5eaf3
C24 | sha | T5\cl1328_wf_origin\p12_29h\records\source29h.txt | 27aee33fd1b0473d21323e92f6e40e814ea63364fc22ad4c3d1abfe4c96c50a5
C25 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C26 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C27 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C28 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C29 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C30 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\SCOPE.txt | 7255802e5470ee182cb98ee0ba3b6f0cae90d152a09827c75ff5ddb749ced0c4
C31 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\terms.py | d05b7a616cc6a9860a59956964f74e79fcadc534ccceaa408920f1d5bacd1141
C32 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\terms.txt | 4c0fa1c339537946b5aece6b5c3dab4ebe5455a4fafbf2b58db01b43df792a0e
C33 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\outer_terms.txt | fd019694c82c16e0927b38af25cde5ef03310e8bce1f73d98342947fcbabc258
C34 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\deps.py | 211804b813390306d326037515b41dfd939e024891e9841e06818842a0781e34
C35 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\deps.txt | 0296572b68ac15b600a19ffe53776ddf355a88aba64e5762205da52a971fb2f5
C36 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\outer_deps.txt | 35aedb35e48c0da914c701e3d8ffdde3ae2ab6d7d05336741bbae7c994d476ed
C37 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\kernels.py | 2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9
C38 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\prepare_h.py | bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75
C39 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\choose_h.py | e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28
C40 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\verify_h.py | d3c772ee0be500047459d00831eeb77f71c8af66e8e219e74d2a390e58f62caf
C41 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\PLAN.txt | 3574c2d01bbfccf6a04b7eccde1b74459af6cc5cee8ec739576f86697f9c8ac5
C42 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\verify.txt | 72e51b24c81f75c795428e587d61c1877b21ca42d4b2c1c503813abc283cce3c
C43 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\outer_verify.txt | 42785e33eb333b8e1b60453cd46349cd2005bc8d4924a4a2ed0156e12dc303c3
C44 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\log1.json | 9215b2c35f0334a6b0a38c2336807cb27d422846288824ef2950054ff15231a4
C45 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\log2.json | ce914085bd262da4745a0882fac84053ff8817a8255c8d356ac78375b18289be
C46 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\log3.json | 039f0134137bded614f1a7897afb7c34a12a7d9228662d803bb82145cdd9e390
C47 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\files.json | 4990718d45e9e75546160b20e3a1fe99bba9783b48e0a103c0f2398e5b46ff2c
C48 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\audit_h.py | 57c17995d382bf5a1877659f3bbac9a494e4d6ad9361238dfb5fb2c419b507d4
C49 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\audit.txt | fb57b68175cc6b35b5e92e1c96a2e9cbe9f39f6363e3cf38a027d14a3d00ce93
C50 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\records\outer_audit.txt | 9dece48c9d226985dd3d77a50a48cd3e22f0ae30d8f7627505b4490f4483baf7
```
