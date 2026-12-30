# 科研（11）NDPNet T1　原接收保管端一次行政核对候选 [C3200]

Tier 1 - 每颗签收、关闭和整次提交分开返回。只证哪一项就用哪一项，缺上游不取物 [C2828][C3200]。
Action: none

**送审状态。** 本格未发、未核销。已定位原过程产生的具名记录，缺原保管资格、同号原签收和相邻阶段独立参照。第 #11469 和 #11473 号只证原启动和首颗预约。科研（11）是原执行线，现有资料未证明本岗持有原签收，不能替持件人发。先由原 T1 接收岗指明已有独立移交号及可认证的对象子集，交统筹核发该子集。无可验参照的件不上单。不得补查原库岗、A6、A7、旧错调或旧会话 [C2817][C2824][C1816][C3206][C3200]。

## 只选缺项的报文 [C3210]

限定 model 为 NDPNet，host 为 241，原号 NDPNet-CL1330-T1-a01，合计最多一笔。签发号只用于本格。port.bound_root 必须由原保管端独立证实为该号受托根。下表 L 指原程序行号，名称为原根内的逻辑位置。仅列名称不视为存在证明。最大范围九个行政对象，七个 journal 对象各核同名 .done 目录的元信息，不读目录内容。只取还缺且可证的对象，不重开 begin、reserve 或原口日志 [C2817][C2827][C2828][C3210]。

| 选项与对象 [C3210] | 所需独立参照及仅核字段 [C2827][C2828] | 仍缺什么 [C3206] |
|---|---|---|
| deployment，只认原签发所附纯行政部署记录 [C2819] | 原号、会话、发布、配置 pin、原工作进程、包、套件、读端、写端及八件版本，逐一对前单版本映射 [C3142] | 原记录号和独立配置、实装映射未证。不取实际配置正文 |
| journal 内 accepted-20261006、closed-20261006 [C2828] | 原同号预约前驱、首颗签收字节及关闭前驱，L295–320。签收才有 private 身份 | 首颗预约报文不含本次所需完整签收链 |
| journal 内 accepted-20261007、closed-20261007 [C2828] | 只核中颗的种号、前驱和原签收身份。已核其中一项可只选另一项 | 缺中颗专属签收原参照 |
| journal 内 accepted-20261008、closed-20261008 [C2828] | 只核末颗的种号、前驱和原签收身份。末关闭另与跨段证明衔接 | 缺末颗专属签收原参照 |
| journal 内 complete [C2827] L393 | 核同号、上个已提交身份、阶段序和交接类别。只收原保管方已认证的跨段证明，绑定末关闭、through、尾摘要和 handoff | 无独立跨段证即排除此项。不得开 primary、supplement 或结果 |
| exit 对原监督 admin 下 exit.json [C14] L19–24 | 原退件字节身份、同一工作进程号和正常退出。与本次行政请求的退出另核 | 原报起跑进程号不能代工作进程号 |

prior 固定 session、release、config_pin、pid、uid、root 和按选项提供的 prefix、accepted、terminal。prefix 只收相应原预约记录的独立摘要。只验关闭时必须另有同颗签收摘要，不能反推其 private。若两项都选则强制同一签收。原独立透传证明由原持件端验证，不从本次新算值倒填。journal 核原序列化、同号、同属主、目录与单链接普通文件模式、提交目录及整帧。行政核对不提供原键、折表或行的读取权。原首颗接点仍须独立键序和折源等条件 [C2828][C3142][C3206][C3210]。

回报类别只限 deployment、accepted、closed、complete、exit。三项整次状态在各颗重复标示，不能推出各颗通过资格或私件已获准。只核中颗关闭的合成例只调用该一项，签收保持未证。未指定根、缺历史摘要、混存或不能先证行政属性时无该项读取。未形成实发摘要 [C3210][C3217][N01]。

## 如何核发与收回 [C3200][C3210]

1. 此稿为原保管端受托函数候选，无联网入口。本机 holder_once28.py 的 SHA-256 为 975368cba0bb4d1d2f8d4666f9e83d74709de268f5ed02eb7aa157963932dc01，复用 link28.py。原端先由有权外层查验原持件人、仅缺项的批准、既有历史参照及逐件纯行政证明，只选已确定原件的项。原文若含研究载荷、混存或来源不明，整件排除。不得拿现场新算摘要、手写通过位、路径猜测或原发令人的角色代原证 [C3142][C3200][C3210]。
2. review 收单格 m。字段为派发 order、前接点 source、待装候选 program、原口命令 command、保管人 holder、独立号 issue、host、model、限定用途 purpose、缺项 objects 和该格历史参照 prior。每个对象三项分别为唯一原定位的认证索引 locator、独立历史字节摘要 history、具名纯行政批准 clearance。均留在原域。按原持件人已核清单映到实物，一项一定位，不能传自由路径。无可发项则不生成报文 [C3210] L39–109 [C3200]。
3. 原端受托器先独核实际装入代码与入口、原权限和未占用。用冻结的原命令字节作 command，控制面用独立句柄交报文，避免命令自含摘要。review 返回按键排序紧凑 ASCII 加 LF 的原字节，单独算报文摘要。须由统筹核实发命令和该摘要后另行签发，封在同一作业，不能只凭源码摘要送出。bound 只取实装、实际号和授权的八项，由受托外层独立构成。接口检验对应关系，不代验签 [C3210] L55–65、129–147 [C3200][N01]。
4. run 调原端受托 port.consume，只收同一签发号与报文摘要的不可重复核销回信。原端必须保证独占、撤回检查、原子核销、不可变快照和超时。既有审计保留。每个选定对象只允许 port.once 取一个同名同身份缓冲，先核授权与纯净来源，禁止跟随链接或打开混存，再限长取齐、核前后身份及原字节。随后只在同缓冲按原格式投影。每件上限 1 MiB，整格拟单进程、单核、64 MiB、60 秒、无卡、站端无新增文件。原域不提供此能力或预算不足就留缺 [C3210][C3206][N01]。
5. 成功只交三颗固定顺序的 seed、verified、missing 三个字段。未选项列在本笔未证，旧有证据独立沿用。失败空输出，原位保留且无重试。finish 仅在独立监督方确认受托子进程和原口同号真退后调用，核 issue、command、pin、两退码、无停报、空错误流及整帧字节。任何异常或失联立即停，不以已核销当取回，不以取回当研究许可。原端核销、监督及真实签名均为外部能力，本次未调用 [C3210] L43–53、189–209 [C3200][C3217]。

## 第 0 步与验收原件 [C3203][C3214]

相邻回执存在、原件摘要、填时绑定和末行 PASS 核符。两条原答各第 7 行明确缺项各一次，低速暂不实算。13 个前单引用逐项相同，未见与本岗理由冲突的实证。无新增调查范围 [C3200][C3201][C3079][C3080][C3203][C3205]。

本岗两格同一预定验收计划 [C3214]、计划回执 [C3215] 及核稿原件 [C3216]。首次合成脚本 [C3211]，原样输出 records/check_holder28.txt，SHA-256 e043b2d88ef52f8e49bbcc1a23c0661edc5230c73edad2b51931067fba34996d，实退 0。两格各核正常收回、重复受理不增读、八种终收错位，另有只缺单颗关闭例和 16 个受理或内容错配例。均与指定预期相符。只检验新增接口，未试实发或重跑已交部分 [C3217][N01]。

## 前提文件、运行与扫描 [C1800]

- 授权前提为派发、有效旁证及两条答复 [C3200][C3201][C3079][C3080]，第零步工具与输出 [C3202][C3203]，原单对照工具与输出 [C3204][C3205]。直接沿前单两格结论、回执、文证输出和合成原件 [C3206][C3207][C3208][C3148]，前单自用索引错误及另版保留在该交接的前提节，不在此单复跑 [C3206]。
- 两格对象与用途前提 [C2817][C2819][C2826][C2827][C2828][C2829][C14][C2824][C3029][C13152][C1922][C1996][C2310]。背景为前单 [C3100][C3101]、分工与并行规则 [C13][C27][C1800][C2591][C2592][C3000]、原停点及用途边界 [C1816][C2707][C2717]。仅引用本机已核原证，不补查旧停点，不推断对象不存在，无查缺目录或站端观察 [N01]。
- 程序底稿 once28.py 仅作起草记录，未运行。验收前另存 holder_once28.py，核销必须收到本号与本摘要，签收和关闭可独立选择，避免再取已核项。仅后者与原 link28.py 为候选，检查脚本只载两者，余用自造材料 [C3209][C3210][C3142][C3211]。
- 工具命令为 python -IB -X utf8 加对应脚本，原样输出在同目录 records。原 v6 入口另传正文名、核前摘要，按绑定设计读取 [C3144][C1944][C1945][C1946]。本会话扫描工具和原样快照 [C3212][C3213]。同一时段前单收尾另记，脚本间接读写按上列补足 [N01]。

- 新增计划和输出 [C3214][C3215][C3216][C3217]。本会话收尾扫描原样附 [C3218]，L102552–102722 共 21 个工具调用，无词表命中。间接读取按前提现列。快照后只核阅缓存与计划结果、编两格可审稿及提交各自文证。无现场口或原件取回，未发给其他会话 [C3212][C3218][N01]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C14 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1922 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce
C1944 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C1945 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C1946 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C1996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C2310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_CARD27_BYTE27_20261227.md | aaa531f2e4174e28fa8ca34839b57fc44141f12959be55ec71c5b3c3b223207b
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C2717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_B3_SPEED_SYNTH_20261226.md | 38c833e980213ece4a8ef783e06728029cef102e0da01f1c1d8d736374aec03d
C2817 | sha | T5\cl1329_keyan11\REPORT_T1_START_20261224.md | 0ee000518075ba4186baa5ff3424458a56fd3753eaee41fface6b5cfb3f0c5d9
C2819 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
C2824 | sha | T5\cl1329_keyan11\b2_1226\pc_receipt_trace_1228\TRACE_AB_NDP_PC_20261228_r2.md | ec9e2fde07443b2be38908622d83e579b766c04a852ea18117ec399c92a00900
C2826 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1
C2827 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806
C2828 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C2829 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\authorize_evidence_28.json | 4fd158c7c6be032810b2cc9f4ce79ba95c10dd793ec14845d76a2bdc661a0fa4
C3029 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\records\assembly_and_admin01.json | 1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1
C3079 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_oldfour28.json | 9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb
C3080 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_twohold28.json | 30d0dbf900e0f47b3f2fefd47029fb0fc0ed38f0aeb62e4da7af2c901a8d2db4
C3100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md | 71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4
C3101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.txt | 786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032
C3142 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\link28.py | 70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac
C3144 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\gate_links28.py | 8c13955463b14040c06239823f84c2dbfbed3c1a97a3d83eff93f7c35debe604
C3148 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\check_links28.txt | f8ab2b60d5097b76bdc5a4af62e98dd050b5e0ae0dafbb43f799ef73f218c1be
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md | 31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt | 1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4
C3202 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\zero_once28.py | e1ee6f522a7bd9ebc6f733b360755646d0c55274d375518234e4712bafec2118
C3203 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\zero_once28.txt | 4e61e609ae4271c01d1e7ee2008f4233f033f035f5e64a06e36943ea7ccb642c
C3204 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\authority_once28.py | 2cf407267a797004f23a5c9dfbeae8624510526bed230013dd494d7eaac2a4e7
C3205 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\authority_once28.txt | ed8cf2b3cb3a71cb1e0c9e1a3be427d1c40bccf06b4fdba00fe2f9f3cafa1b07
C3206 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\LINKS_AB_NDP_PC_20261228.md | 8987b645a2be6b9e53f352d3ceaf21db1504398d755c3480376839613bae81cb
C3207 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\CLAIMS_LINKS_AB_NDP_PC_20261228.txt | 61e492de51aeadeecbea75258818ae243e08be933dda911d15d1d4fb1a24d5e7
C3208 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\delivery_links_gate.txt | 181535ae94762c688ca4bc57a4b10efeb2524c1c203e170c8f74e512859fc29a
C3209 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\once28.py | c2f8ef1125ea1b20e863bd5db791182311d38872512dfbd3905af7795324956c
C3210 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\holder_once28.py | 975368cba0bb4d1d2f8d4666f9e83d74709de268f5ed02eb7aa157963932dc01
C3211 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\check_holder28.py | c72fdc765b4ad1e41ae26bb3f491a4fdd6269fde88d323e1c1f9f462055ab984
C3212 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\scan_holder28.py | 1449990c1a96d3ed9fc7c5f1ae73514740a355b78a706534435914b2f427903c
C3213 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\scan_holder28.txt | 835f671ff040a41dee313b6ccd9d386ec0d6a69e86d472d8ae590a782d25e6d7
C3214 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\PLAN_HOLDER_ONCE_PC_20261228.md | a82ea1a71333afbe421dc87a3763008231c68d16b107c46e7beefa39f5610d97
C3215 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\CLAIMS_PLAN_HOLDER_ONCE_PC_20261228.txt | 7ec8dc139949ef3e13e867772d1f367e4325a9a67be4d2e6e8a8b963ca155f06
C3216 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\plan_holder_gate.txt | ecc7da9fa2d70d274421eecd42afbc4f303a69c16b96064b432082fdbb279cc6
C3217 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\check_holder28.txt | e043b2d88ef52f8e49bbcc1a23c0661edc5230c73edad2b51931067fba34996d
C3218 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\scan_holder_final.txt | f769803ba4ce579b14f514bdea56716f19a765c6e92ff799c9372a4dcede4c8c
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
N01 | nocode | 本岗操作说明、核对范围、未见反证或未核边界与快照后手工补记，限本次本机任务，不推断站点和其他岗位状态。
```
