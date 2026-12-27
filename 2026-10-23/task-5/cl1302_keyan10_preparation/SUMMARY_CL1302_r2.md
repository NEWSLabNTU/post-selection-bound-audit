# CL1302 · 科研（10） · 四项裁定生效与六条主线准备结论 [C01]
Tier 3 - An incorrect decision could compromise the one permitted read. Hold execution and retain evidence.
Action: none

科研（10） · 2026-12-15 22:45 台北 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis · 仅供审阅 [C02][C03]

## 本轮结论 [C01]

**现在有两件可决定，均不含实验启动。** 一是 Wayformer 241 桌面日志保管人的最小变更，二是 DenseTNT 下一版统一 B 的准备方向。AutoBot 全菜单一次性申请已可审阅，但旧锚合法核对通路、最终执行器与真实签收尚未齐备。没有新增作业、真实访问、打开封存件、真值读取、训练操作、部署、正式演练或评分。原执行分工不变。[C01][C04][C05][C06][C07]

**论文主句。** 先分清事后知道未来时菜单能改善多少，再问决策时一次输出修正已经拿到多少，最后才问多花前向成本换对象能否继续改善。留出多换相对 N6 回答第三问，相对单换的同窗差额只作补充描述。WOMD 多对象结项未定，不重开。跨架构主张仍等各自的同条件证据。[C08][C09][C10][C11][C12][C13][C01]

## 负责人原话与效力 [C14]

本机 OWNER_CL1302.txt 保留本次原始指示。RULINGS_CL1302.tsv 将第 7–45 行的 22 个非空原句分别对应消息、行号、原摘要、用途及禁止外推范围，四项即日起生效。与旧建议不同处按负责人本次裁定。以下为执行摘要。[C01][C14]

1. k 为 2、3、5。甲要求带可用、点值及两端有限、下端严格大于零且点值至少为未舍入的 Δ。同一 k 双甲才阳性，不能跨 k 拼接。无阳性时三个 k 六个上端均严格低于 Δ 才阴性。点值等于 Δ 写达到，上端等于 Δ 不能算严格低于，下端等于零不为甲。某 k 缺带或两带对甲冲突不能使该 k 阳性，不抹去别的完整阳性。对零有分歧仍可同时低于 Δ。缺带不能凑全局阴性。余项未定。双触发、上下端倒置或支持错位停判查原件。CL1225 的扩展触发仍只看 S_k−N6，S_k−S 不触发也不否决。[C01][C15][C11][C14]
2. 无标签核查统一做全菜单，固定原选择嵌在同次配对内，不再排一轮。只批准证明范围，未批准前向或卡时。[C01][C14][C16]
3. 小格按 A 同查所有非空有机会和无机会子格，沿用 CL1232 第 22 行和 scene.py 第 121 行。披露条件不清取 C。若探索妨碍主表须在正式访问前定 OFF，不重开。完整性错误立即停，不能靠改披露通行。[C01][C14][C17][C18][C19]
4. 241 若可独立见证实际操作用 A，确认现场无法提供才可用 B。B 证明受审程序按约定发出严格完成声明，独立端持久签收，不能独立还原逐项系统操作。缺可靠签收暂停。O4 公开成功即锁首次，归档待核仍不重试。[C01][C14][C20][C21]

## 六条主线的证据与排期 [C04][C22]

以下均为安排依据。人日是接入与核验估算，卡时是计算量，实际日期取决于到件、占用与另签。12 月 20 日和 29 日是提速目标。辅助工作只能用主线用不上的卡。[C01][C23][C04]

| 优先项 | 本轮实质进展与仍缺证据 | 下一步和成本 |
|---|---|---|
| AutoBot 多对象留出 | 三颗各 4,817 窗。以原输出 H 为锚，复原原批 O，同一真实模型输入逐行 U。O、U 基础各 9,446,433 动作，新增 U 组合最多 36,729。分开检查数值、首选、门、组合及最终送评输出。旧组合仅有首选轨迹，不能补出旧六路分数和可靠首选编号。[C16][C24][C25][C26][C27][C28][C29][C30] | 首先确定必要旧锚能否由合法保管端域内核对。接入与独审约 1.5–3 人日。原组合每批 20 ms、U 每行 10 ms 的情景约 30.38–30.48 卡时，其他情景约 17.24–56.88。额外传输、核验和签收未测，64 卡时仅为规划。241 GPU0 在 06 实际释放后优先。[C07][C31][C32][C33][C01] |
| Wayformer 241 与真实服务 | 查了旧签发、挂载、事务和保管依据。未证已具独立见证、跨恢复计次、可信启动和隔离保管，也未证 A 必不可得。B 独立稿换根牵涉 realbind，43 项中第 5、7、43 项有差异，需沿配置与授权重新绑定。三颗启动仍暂缓。[C21][C34][C35][C36][C37][C38][C39] | 先核真实主体与既有能力。负责人可在独立设备保管外部前缀，执行者不能改写，授权与计次凭证隔离，独审另行。服务具备后 A 约 1–2 人日或 B 约 2–4 人日。AutoBot 从零约 3–6 人日，接口具备后另约 135–255 分钟。不重复无关练习。[C21][C35][C40][C19][C41] |
| DenseTNT WOMD | 本轮核 41 份关联记录和程序，含重复凭据。133 三颗原生 60 帧及来源可定位，同次运行的框架构建和实际精度无法核清。W4、W2 仍须评估侧身份，重制 W3 的表不能补主账。结束补查，CL1205 不变。[C42][C43][C06][C44][C45][C46] | 建议定统一 B 为准备方向，先用约 1 人日定绑。仅制表约 0.39 卡时的必要条件不成立。B 约 28.40 卡时，按旧双卡加 R9 约 15.23 小时、116.03 GB，复验及排队另算。[C47][C48][C06] |
| NDPNet WOMD | 39 份关联材料内仍无三颗同进程闭合证明，结束补查。旧读取路径未消费特征扫描摘要，候选副本已连到实际构造与三颗核签摘录。尚无实际验证。06 的零幅反例只否定逐位条件，保留账、V 及噪声暂停。[C42][C43][C49][C50][C51][C52][C53][C54] | 静态补齐独立复算、K6 归零定义及故障证据约 1–2 人日。S0 各约 5–6 卡分钟，含 R 各约 42.52、50.63、51.30 卡时，只是依赖下界。完整合同不得拆读。整账原速率约 158.74 卡时，不启动。K6 组时未测，不送签 T1、T3、T4。[C55][C56][C49][C04] |
| Wayformer 142 | 旧 r2 有上下文入口但查阅范围内没有调用方。r3 核销、持锁、复核六阶段及三颗含 08、核首次签收后按序套用。源码静态接通，未获真实外签或运行证据。控制名单不能替代全量锚点速度。[C57][C58][C59][C60][C61][C62] | 原执行端核引导、来源与私有保管约 1–2 人日。101 窗不能覆盖 L＝0 未满原生同步和该窗 T5。原演练另签 150 卡分钟。MTR nuPlan 07 保持原跑，暂停、演练、恢复和正式操作分开。[C63][C64][C65][C66][C01] |
| MTR WOMD | F 原回读与退出 0 已证。本轮沿用台北 12 月 15 日 21 时 38 分 54 秒的旧收件，C 末点 215 窗、140,635 动作。没有新终态或放卡凭据。原许可、收货安排不改。[C67][C68][C69][C70][C71][C72][C73][C74][C75][C76] | 旧速率推算 12 月 17 日 04 时 28 分左右完成计算，另计中断和原回读。齐件后先留 1.5–3 人时核原件、超线和 32 窗，缺证另计。原 medium 不补，07、08 等全窗审定及另裁。若重算，历史代理共约 60.25 卡时。[C77][C78][C79][C01] |

**AutoBot 无标签证据上限。** 每个比较取两臂最终轨迹跨摆放的帧均欧距之和，用反三角不等式界定真实 ADE 收益点值的偏移。主算嵌套汇总，独立端核逐帧整数界和展开权重，逐组复核 24 项。原输出与重选 U 直接比较，不累加分段界。若 O 自选组合改变原批同伴关系，不给自然 O→U 的全窗界。无标签无法证明收益方向、双带或判读不变。[C16][C80][C81][C27][C12]

**MTR 待收。** 核完整退出和原回读，分列首选、六路按位和 64 路同编号各自严格超 1 mm 的动作数，另列首选、次序、集合、A/W。above1 只覆盖同编号超线。逐窗扣对两类另有超线的缺口，取原 32 窗逐字段复核。历史同机 718 与混机 5,140 分列。未见对实际选择的全窗影响前不变更论文方向句，不把 C 当更准确的版本。[C77][C82][C83][C84][C85][C86][C87][C88][C67]

## 有效版本与范围 [C89]

CL1300 的指定 SHA-256 及相邻回执一致。原会话定位表只供定位，分工不变。主表按 r2 定位。其第 1197 行 C174 列出旧表摘要，与原表通过回执相符，不把旧回执移作 r2 的背书。CL1301 原有效索引 69 件逐件核对。CL1302 七份专题有效稿共 263 条来源绑定已核。专题有四次引用位置退件，另有本总稿首次把已替代的旧主表列作直接来源，版本检查拒收。本稿改按 r2 及其内部原表记录核对。五份退稿及对应回执或检查日志留本机。流转只用 AutoBot 申请 r3、两份现场稿 r2、CODE43_r2 及有效索引所列版本。文档门检不授操作权。[C90][C91][C92][C09][C93][C94][C95][C13][C96][C97][C89][C98][C99][C100][C101][C102][C103][C36]

定位用 INDEX_CL1302.tsv，证据用 SOURCES_CL1302.tsv，主机及双臂用 ENV_CL1302.tsv，未读项、工具、专题退件和抽核用 TALLY.tsv，总稿退件补记见上段。只读本机现成证据和代码，未打开保护内容，无外部模型咨询。归档只含可交付副本。原始指令、含现场绑定的整件、部分复用副本按索引留本地。审阅包不能部署，需原授权环境方可复核执行依赖。[C89][C98][C104][C105][C106][C22][C107][C108][C109][C110]

## 现在需要负责人决定的事项 [C04]

1. **建议签日志保管职责的最小变更。** 只覆盖 241 本次开发盲终拟合。O4 第 28、39 行及同职责原任命须同步明确。双方各约 15–30 分钟，零卡时。签后还须锁内对账、旧人解除和新人接受。未签或未交接仍由科研（9）独占，无法值守时等待。[C05][C111][C112][C113][C20][C39]
2. **建议同意 DenseTNT 统一 B 的准备方向。** 只投入约 1 人日定稿，不消耗卡时。不选则保留 133 原账，主读的运行环境缺口继续存在。未来重建约 28.40 卡时，重建、切源和主读均须另行决定。[C06][C44][C45][C04]

## 来源与摘要

行号从 1 起，T5 是本机项目根。

G00 [C01] · H91 [C02] · H92 [C03] · V71 [C04] · Y23 [C05] · W10 [C06] · X16 [C07] · H28 [C08] · Q13 [C09] · H36 [C10] · Q01 [C11] · A42 [C12] · G01 [C13] · G24 [C14] · L02 [C15] · X11 [C16] · A53 [C17] · A15 [C18] · H16 [C19] · B10 [C20] · Y24 [C21] · V88 [C22] · H02 [C23] · V77 [C24] · X01 [C25] · X02 [C26] · X09 [C27] · G04 [C28] · G05 [C29] · G06 [C30] · X17 [C31] · X05 [C32] · X07 [C33] · Y26 [C34] · Y09 [C35] · Y16 [C36] · Y17 [C37] · Y22 [C38] · B09 [C39] · Y03 [C40] · A54 [C41] · W02 [C42] · W03 [C43] · V79 [C44] · D02 [C45] · N25 [C46] · G08 [C47] · G09 [C48] · W11 [C49] · V80 [C50] · J02 [C51] · J04 [C52] · W22 [C53] · W06 [C54] · W04 [C55] · W09 [C56] · Z10 [C57] · V81 [C58] · Z03 [C59] · Z04 [C60] · Z08 [C61] · Z19 [C62] · G12 [C63] · G13 [C64] · Z20 [C65] · Q14 [C66] · L07 [C67] · L27 [C68] · G15 [C69] · T06 [C70] · T09 [C71] · H17 [C72] · H18 [C73] · H19 [C74] · H32 [C75] · H33 [C76] · V70 [C77] · G14 [C78] · T13 [C79] · X03 [C80] · X04 [C81] · H20 [C82] · H21 [C83] · H22 [C84] · T10 [C85] · T11 [C86] · T12 [C87] · M19 [C88] · V72 [C89] · H00 [C90] · V82 [C91] · V83 [C92] · H27 [C93] · H14 [C94] · V89 [C95] · G02 [C96] · G03 [C97] · V73 [C98] · V87 [C99] · X14 [C100] · X15 [C101] · V75 [C102] · V76 [C103] · V74 [C104] · V85 [C105] · V86 [C106] · G22 [C107] · G23 [C108] · L16 [C109] · V84 [C110] · Y25 [C111] · G25 [C112] · G26 [C113]

```claims
C01 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C03 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C04 | sha | T5\cl1302_keyan10_preparation\PENDING_CL1302.tsv | 1aef1ea659be9e356eeb35662d90d60a51bf947301c166ad57e887c00f097b58
C05 | sha | T5\cl1302_keyan10_preparation\site\SIGN_CL1302_CUSTODY_r2.md | fd0d99e4e8f7a8a4fbb145f3803ccf76d0d6215cc176c156a2f23309e1a2a334
C06 | sha | T5\cl1302_keyan10_preparation\womd\SIGN_CL1302_DENSE.md | 542974e5169be8464c863f28828a70372b72a913cb5928fc7a1ec8057fda4cbf
C07 | sha | T5\cl1302_keyan10_preparation\auto\FORM_CL1302_AUTOBOT_r3.md | d013ea4af9f6dce32c2ac96af8911a98482ce45e6d44426216b49a11305aa03d
C08 | sha | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 35d7e357d0a7239689e0838ee5ecfb80b34691f780f26e99bd196fe51e07ea0e
C09 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C10 | sha | T5\cl1220_multiobj_readiness_and_deployment\CL1183_LEDGER_READBACK.txt | 6982c85666e568f57c1c735a6bc13cfac8343da3ef6de68a5b99cf53ee567504
C11 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C12 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C13 | sha | T5\cl1301_keyan10_mainlines\SUMMARY_CL1301_r2.md | 4720361da10cf1f23d1696159929bcfff490078444f44d7dab877ff623cdd220
C14 | sha | T5\cl1302_keyan10_preparation\RULINGS_CL1302.tsv | a4a0b614fdec890c7923e02d1279f2d9b2412a438bd95c07a3453ed83a2c188e
C15 | sha | T5\cl1301_keyan10_mainlines\autobot\DRAFT_CL1301_TWO_BANDS_r2.md | 2e676bb804fd04ac9be4672bdca1a471768f4cf8b9f9c41d947f21656dd1959f
C16 | sha | T5\cl1302_keyan10_preparation\auto\DESIGN_MENU_20261215.md | 852ef12bf08a230d47fa78475145f5cdefe1f5f625a970074cd0099bb85e7288
C17 | sha | T5\cl1232_heldout_small_cell_review\SIGN_CL1232_DISCLOSURE.md | 3e03ec9b2ae7444e056669ec4d1f6d8c00f07110bd08425ecc1b60caa5bf8b8c
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C19 | sha | T5\cl1235_q6_owner_record\OWNER_CL1235.txt | e54b331e8bd5579c1d7c632c65e3ea0a4a926deb00aa54cda355d00fb0d2cc98
C20 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C21 | sha | T5\cl1302_keyan10_preparation\site\SERVICE_CL1302_r2.md | ef17a3b20fd192a00b093ffb53fe6cf438b54f94a8c4d588fe8a2007878d47e3
C22 | sha | T5\cl1302_keyan10_preparation\ENV_CL1302.tsv | 9e5f2aa87759090473d9356e2c7823de4766cf5e80c02febe4c713f433aeabff
C23 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C24 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_DESIGN_MENU_20261215.txt | 94c0d36f781761298df646d85da7c04fdafa4d8d0d7bca5bcb0450d87ac411b9
C25 | sha | T5\cl1302_keyan10_preparation\auto\pair.py | 8394bf2be397501152105554867340db5e8f98de4e748a52b051de8a7de023c5
C26 | sha | T5\cl1302_keyan10_preparation\auto\policy.py | e4bd6603fd75806b7d8eb921569522bd844d70c3f05971f5f27556522190c006
C27 | sha | T5\cl1302_keyan10_preparation\auto\observe.py | 40501ad0559324df3a4b06dbffc49338ac490410695a301615d9688716d27148
C28 | sha | T5\cl1301_keyan10_mainlines\autobot\SCALE.tsv | 1725728c4b22e67ebc166283ae0563331ae1e3567bf2e485aafdad57cc68b6d0
C29 | sha | T5\cl1301_keyan10_mainlines\autobot\ARMS.tsv | 7ce236bf9516d69210a469ee615824cfce9139d6cdb188543d93689d8df81d93
C30 | sha | T5\cl1301_keyan10_mainlines\autobot\ENVIRONMENT.tsv | 4018fcc79ec3defd947b722e89514fe5089d3b2f0a8bba6fbe09b637bd07de12
C31 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_FORM_CL1302_AUTOBOT_r3.txt | 6046b31349de6e8930b5bac67509a67d53a795ada5db039a1829376659db92e8
C32 | sha | T5\cl1302_keyan10_preparation\auto\INPUTS.tsv | bf71f7493d70b0200f2104a4847bf3ff496608b89bd7aefebc0ff760d923e6ef
C33 | sha | T5\cl1302_keyan10_preparation\auto\BUDGET.tsv | cb0b90206310ddbeb940d108ecc04fdab4effa912faef96b73eefbd5bdc4e001
C34 | sha | T5\cl1302_keyan10_preparation\site\CLAIMS_SERVICE_CL1302_r2.txt | 1372c1fc335623243ca716aae0996bd083fc76d90dc0a5ecb7b3fb3cbbbbd245
C35 | sha | T5\cl1302_keyan10_preparation\site\CONDITIONS.tsv | f25dfe97fe01a7910cfab6488146ab14826363d3b60748c65903829120f211ce
C36 | sha | T5\cl1302_keyan10_preparation\site\CODE43_r2.tsv | 5eb0203bfbf50bf4702f6cec0c349cf1faffbaf315df9d4d73b1606a7c886468
C37 | sha | T5\cl1302_keyan10_preparation\site\realbind_fields.tsv | 03211bda6ecf7001e2f0c3950d821763ad1f4b1e0f8f392721a62610de369a1b
C38 | sha | T5\cl1302_keyan10_preparation\site\LOOKUP.tsv | ee1fdd6cf018fd3e2d48d656b906b08a650c11b7ff1e0b1d80ba9c2dd5958ef1
C39 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C40 | sha | T5\cl1302_keyan10_preparation\site\REBIND.tsv | 0653586aeaf8cb7e186d21bccdc9664e358b1796baaacb38892e0a327d580731
C41 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C42 | sha | T5\cl1302_keyan10_preparation\womd\SEARCH.tsv | 2052796f425d6ea65299002aa4b67167cd3fb92fa874c300b84e3fdd053107c6
C43 | sha | T5\cl1302_keyan10_preparation\womd\ENDS.tsv | 31630ed96ef28d2a55cb3c216320620f6b25692adfa6a276a1bc3d85e9df72af
C44 | sha | T5\cl1302_keyan10_preparation\womd\CLAIMS_SIGN_CL1302_DENSE.txt | b405e25bd87e8dd6962400822baad8527b00945f174e218665e1a7cd6bbe2909
C45 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C46 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C47 | sha | T5\cl1301_keyan10_mainlines\dense\PRODUCERS.tsv | 4a2277547caf9cc763f13e6933b2258bb3d3703007b9cdcb5aa399f01af594ae
C48 | sha | T5\cl1301_keyan10_mainlines\dense\ESTIMATE.tsv | beefc42f786fcea9a858ba012ca29824fd4b512976f099961853675a536879aa
C49 | sha | T5\cl1302_keyan10_preparation\womd\REVIEW_CL1302_NDP.md | 3edb8f4a74a0df5d3cdcea84ce069f493afc86ab92d481bd0f32a6cae6abb94b
C50 | sha | T5\cl1302_keyan10_preparation\womd\CLAIMS_REVIEW_CL1302_NDP.txt | caf779f3f0945f8d2850686feb09106465d81026c896a6a050a29f90280d9a5f
C51 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C52 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C53 | sha | T5\cl1302_keyan10_preparation\womd\BINDINGS.tsv | d1b3a5441378bfd159d3101bb9775b651977bf9b7dae707a631ece385bf99b94
C54 | sha | T5\cl1302_keyan10_preparation\womd\reader.diff | 494e758e00cd327260370ca7917c70e4822a98e6bd509c26e3cbdf62e9941917
C55 | sha | T5\cl1302_keyan10_preparation\womd\NEED.tsv | be74bed1537652ca2863ee08ab63bde9286ea778d4113520705a1b5ae28821d7
C56 | sha | T5\cl1302_keyan10_preparation\womd\K6.tsv | 99104b2d497bea80f8f920184b4f8614726959ab38ecc3feb36014062989aa3c
C57 | sha | T5\cl1302_keyan10_preparation\wf142\REVIEW_CL1302_142.md | a7740a50a49bfcbbae1083665345f7ebc152c1040d30c7238f9e73e082f75b2a
C58 | sha | T5\cl1302_keyan10_preparation\wf142\CLAIMS_REVIEW_CL1302_142.txt | 925c1b61701c73e36465eb268a7219de3e04e1325ac9b69385b24d742b1d9f07
C59 | sha | T5\cl1302_keyan10_preparation\wf142\FILES.tsv | 42d734712979d307fbf8943ddf2ac36a234789276a6401becf37d86c9fcb04e4
C60 | sha | T5\cl1302_keyan10_preparation\wf142\CALLS.tsv | 46618fb2dbab38a5b1f878165f4d43fad70dc26d8052e5fd7c13fe0b35c492d1
C61 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\apply_session.py | 220f9423ce8f90d092dcd641b45571dea205394ad20174827ae487656fcfea04
C62 | sha | T5\cl1302_keyan10_preparation\wf142\REQUIREMENTS.tsv | 9fd134c3b1114ceb9c42bf4557d6c958b49c62d940f17a74502e004477833d3d
C63 | sha | T5\cl1301_keyan10_mainlines\wf142\ATTEMPTS.tsv | 4203c96e9c35bf73e2527276dc0d196d56707d20d453252033d2079412391b48
C64 | sha | T5\cl1301_keyan10_mainlines\wf142\COVERAGE.tsv | 4aeaca3297fafee1e9150a1662f6a0ef51bd9b87bd9adfbd38298e4a00acf93a
C65 | sha | T5\cl1302_keyan10_preparation\wf142\BRANCHES.tsv | 6235a8e28bf58b46cf5d54836988a4a07aa07ad6dff01750f49283329d50989e
C66 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
C67 | sha | T5\cl1301_keyan10_mainlines\mtr\REVIEW_CL1301_MTR.md | 3fba9c671e200a96d28925d9185d528f99caae6bd122c54379adb3d5365ed53a
C68 | sha | T5\cl1301_keyan10_mainlines\mtr\CLAIMS_REVIEW_CL1301_MTR.txt | 80f646751828488630c81b46931a03e4cb8942f50284bba39c5959a0d40a22af
C69 | sha | T5\cl1301_keyan10_mainlines\mtr\STATUS.tsv | c8abdcf5e4e3646f0ab9915fa917879b3d4208ed861157a569049f39ed4af79b
C70 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9469_10.4.42.241\stdout.txt | 06fd4e067c300d2e6d3fdc9f1911008774ea8655137246db5bcd7438debcb568
C71 | sha | T5\cl1301_keyan10_mainlines\mtr\F_BOUND.tsv | 4bd00db35f56791d3dd6c93092a96ce4640c2a728e28f66edc9e787520505364
C72 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C73 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C74 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C75 | sha | T5\cl1284_mtr06_highest_full\OWNER_CL1284.txt | f9395f6a659d5db8835dfedf55f2b8eb97d128ea1d0d0e09c06d279c917019bb
C76 | sha | T5\cl1284_mtr06_highest_full\RELEASE_CL1284_F06_r3.md | 3fd893bb34ee7d5b2538dd5d57fb53df05e18ce571c867bb524bcfcdfa732b40
C77 | sha | T5\cl1302_keyan10_preparation\mtr\HANDLING.tsv | 82d7df6f6f122088ef3020d16c7b8886d245e4674dea3d0d26d2b1413caaa97a
C78 | sha | T5\cl1301_keyan10_mainlines\mtr\REVIEW_PLAN.tsv | cacad41ebf270a3390073fb7f630329b9431449dc538b51f1836a73e58861b9d
C79 | sha | T5\cl1301_keyan10_mainlines\mtr\COST.tsv | b318857391a5561c02e960b0617a8cbf0085617a347e4086b74e686969813bea
C80 | sha | T5\cl1302_keyan10_preparation\auto\bounds.py | a35e8f4040eea376da33bd30395ca3ca4bbd523c546e5feea96b49ce9103b9d6
C81 | sha | T5\cl1302_keyan10_preparation\auto\independent.py | 458e1f1f09fd874615bdcde2962932e0b80538e67f71158e1225f5a579ba51f6
C82 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C83 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C84 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C85 | sha | T5\cl1301_keyan10_mainlines\mtr\PAIRS.tsv | c33ca074252f54bb8c4b70bb7575bdbe0a9e5f43a26947aa1cc5f6524eadb7f6
C86 | sha | T5\cl1301_keyan10_mainlines\mtr\SAMPLE_REVIEW.tsv | 4767a5c20c6a8083cac1512366f4f61ce4bf5b1076aa1ac7c44f9cd107fc84c1
C87 | sha | T5\cl1301_keyan10_mainlines\mtr\AFTER_COMPLETION.py | eddb0cc5da4e885672cd865defb2e3c775d400f639a4146112ff572f884b18bb
C88 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C89 | sha | T5\cl1302_keyan10_preparation\TALLY.tsv | e14ed70c182b9de8c123e00e223ea76de1c080bb1ffad057c136867ce7b48b75
C90 | sha | T5\cl1300_handoff_keyan10\HANDOFF_CL1300_KEYAN_10.md | b5aef779f1938fcf16f849ee328823930ea0158d293d71be0db9a8225f5e8cdf
C91 | sha | T5\cl1300_handoff_keyan10\CLAIMS_HANDOFF_CL1300_KEYAN_10.txt | a256cff04febafc525d065ca9ff78f77245310e72dd001fb20e7c34674057a78
C92 | sha | T5\cl1300_handoff_keyan10\THREAD_LOOKUP_CL1300.tsv | ea4e508823afac284f06d43dcb829e41691bae2f37c0c2258b86bf5dc385157e
C93 | sha | T5\cl_mainline_board_20261215\CLAIMS_MAINLINE_BOARD_20261215_2.txt | c6b20a73a2e8dede9b968b40c1d6a25ef12c1c0e2c900f190d9e9a92ada025ff
C94 | sha | T5\cl1270_coordination_record\RECORD_CL1270_LEDGER_AND_DELIVERY_r2.md | e92a0e2ee9f2eba4c2b083f05161be8fe96573b03aa83ee5e5081a473e19fad2
C95 | sha | T5\cl1302_keyan10_preparation\work\gate_SUMMARY_CL1302.txt | 2156ef050903fe8c0267de2e89f308e195697cb9ab6c29ef966803d94cea00fe
C96 | sha | T5\cl1301_keyan10_mainlines\INDEX_CL1301.tsv | 6f6e25fdfce570ef526543b2f5603b483b5158a7e9e186301a7c85759ff2b83f
C97 | sha | T5\cl1301_keyan10_mainlines\CLAIMS_SUMMARY_CL1301_r2.txt | 27b4f70a0ab16b7a81ba9a358c84c637968fb5b40998ce6032be6273eceec0cd
C98 | sha | T5\cl1302_keyan10_preparation\work\verify.py | 066edfee48ca8bb272c3b20c8f53d27778e4a8d992017d4e1a748749785162e5
C99 | sha | T5\cl1302_keyan10_preparation\work\checked.tsv | 517fc96d4d147ae6ec374d38ed0e3b90dc49ca13d7bbcc6338f639996da47736
C100 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_FORM_CL1302_AUTOBOT.txt | 918a987842fb206ab180855e7f5a72995d1a1f558a0798c4871a5b2168565262
C101 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_FORM_CL1302_AUTOBOT_r2.txt | 8741f8f0e67f563204cb963b929d9ef3a907f6a7962adbcf1e1277a04f8298b5
C102 | sha | T5\cl1302_keyan10_preparation\site\CLAIMS_SIGN_CL1302_CUSTODY.txt | 62abcd495286a7e774305b762f0ffbd68795e2544754c9a12b3775552d587507
C103 | sha | T5\cl1302_keyan10_preparation\site\CLAIMS_SERVICE_CL1302.txt | 1e0b823fd1ec7c8e0969a22ba8f948cba78f37ed9f978fc7b1ee4254c55ece4b
C104 | sha | T5\cl1302_keyan10_preparation\work\package.py | da4784397855a58dfd81cbc2a0528932a3eaa83a70d442a58ab0aa334d1684ec
C105 | sha | T5\cl1302_keyan10_preparation\auto\INDEX_AUTO_CL1302.tsv | 4c73c7e59af5b58fc7e53ace9d44be119e3b5e3525baabe679d6b7efff983c1b
C106 | sha | T5\cl1302_keyan10_preparation\site\INDEX_SITE_CL1302.tsv | 47d92f78ebd118360865b6a66f430201e9065a03504252c8cc83e6db06902a03
C107 | sha | T5\cl1302_keyan10_preparation\work\base.py | e6e3078fbc89f0162cd764e5482709cbd99c184cc0ec9d81a46894df10487109
C108 | sha | T5\cl1302_keyan10_preparation\work\compile.py | 22113492f08ee79c545aad5722afd4d70942b7c41c1cc3103fda299b49143243
C109 | sha | T5\cl1301_keyan10_mainlines\RECORD_CL1301.tsv | 629db63e0d819443b5d52ca64ce1384d2d237780f035a0f40fcbcd0455ca28f6
C110 | sha | T5\cl1302_keyan10_preparation\work\gate_REVIEW_CL1302_142.txt | 05f63fe2356cd2145f01a124afe9f1ad1452fc470febd62e9f1b6d53f5ca909f
C111 | sha | T5\cl1302_keyan10_preparation\site\CLAIMS_SIGN_CL1302_CUSTODY_r2.txt | f2a8deaee17c81c2ac089a62154228fda315459d60aef9270f23cec10577a0ae
C112 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C113 | sha | T5\cl1210_wayformer_7b_route\OWNER_DECISION_A_ONLY.txt | f513aaf158d3528d59b1b122ad696b7a2cd9b605eff03ea8659643f0017bc4d7
```
