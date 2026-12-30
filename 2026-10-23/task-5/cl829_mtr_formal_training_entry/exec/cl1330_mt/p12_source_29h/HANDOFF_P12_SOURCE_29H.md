# P12　29H 原造数函数交接，MTR WOMD 仅供定位 [C01][C04]

Tier 1 - 把单信号快算误写成正式全链会误认覆盖范围。本件止于本机源码和普通文证 [C01][C05]。
Action: none

**四种输入共用生成函数。** 原交付第二、三节只记双信号和空白走正式入口。仅 A、仅 B 都走快算法。第五版第九十行提出的四种全程演练不能以此抵交。MTR 不入四格 [C01][C04][C05][C10][C12][C14][C15][C23]。

## 0　第零步 [C01][C02][C03]

[接单原件](records/intake_h.txt) 核派发、旧交付各自的相邻回执、末行和填后摘要，均相符。第 07 版 research-core 与 research-analysis 实摘要依次在第二十五、二十七行，与发布表相符。原交付第 20、31、50 行和当前源码支持本岗分工及入口区别。科研（11）的分块未独验。未见相反的本岗证据 [C01][C02][C03][C05][C06][C07][C09][C17][C23]。

## 1　最短定位及身份 [C05][C13][C23]

以下源文件均相对 T5 下 `cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal`。入口为 **try53.py 第 35–39 行 truth**，生成细节在 **truths53.py 第 17–70 行**。原交付第 20 行点名后者，本岗直核原路径的完整当前摘要见 [静核原输出第 32 行](records/source_h.txt#L32) 和下方 C28。原文证门依名称规则不直接打开该文件，C13 仅核原交付引文，C28 核本次已存输出。其余源码摘要列在各自绑定行 [C13][C14][C19][C23][C28]。
对照七件，原交付直接绑定了纸面计划和 read54.py。其余五件能核当前字节及调用关系，未从该交付直接独证当时运行字节。未跟读间接摘要、旧试算或现场记录 [C05][C06][C10][C11][C12][C14][C15][C16][C23]。

## 2　如何接回原规则 [C01][C04][C23]

|接点|代码所定及复用边界 [C19][C23]|
|---|---|
|原锚及合法池|cut53.py 第 36–49 行按 06 的 F 窗序取原首选 S0，核首位相同后只保留原序 kind 为 2 的替换。try53.py 第 25–32 行按 count 加一切回，首条作锚，余项作池。模型槽位、候选顺序、可换标记及折号需各格原定义 [C05][C14][C16][C23]。|
|同名同噪声|纸面计划第 12、19 行用 before06。旧交付第 165、166、181、192 行四个配置的前五字段同为 name、axis、metres、size_a、push_b，原主轴 across。gate54.py 第 11–18 行要求末字段依次为 AB、none、A、B，不接附加噪声名。stream 第 23–24 行以竖线拼名，取 SHA-256 的前十六个十六进制位作 PCG64 种子。noise 第 27–33 行按名字、noise、窗名产生一次和二次漂移及逐帧扰动，metres 为米。AB 与空白显式逐位核噪声 [C05][C10][C12][C14][C15][C19][C23][C28]。|
|方向和 A|sides 第 36–48 行仅在有替换的窗上用首轮 X，剔除零方差列，标准化截到正负三。按 A、B 分名各取一套权重，速度十分位右分，层内高于中位数为正，平局为负。注释说原格 36 列，函数按保留列数取权重，列序和语义不能假定跨格一致。A 沿主轴施加均值为一的时间形状，入口把 size_a 从毫米转米 [C13][C14][C19][C23][C28]。|
|B 与空池|nearest 第 51–54 行用另一轴的 push_b 米构造目标，按逐帧欧氏距离均值选最近合法候选，同距取原序第一项。signals 第 57–66 行取候选减 S0 作 B。推力只用于选候选。单窗无候选时 A、B 皆零，位置为负一，仍保留噪声。整批无可换窗时未见单独分支，不能将单窗规则推广到空批 [C14][C16][C19][C23][C28]。|
|四种合成及布局|逐窗先取 S0 加噪声，再按末字段依次加 A、B，均在最后经 rounded 转单精度再回双精度。原时间形状为归一化的 t 加 t 平方，固定三十帧、二维，正式有效位全真。可复用同锚、同噪声、池内选择与加法顺序。帧长、有效位、轴、特征及池布局不同的格不直接照搬 [C12][C14][C16][C19][C23][C28]。|
|主视图和入口|try53.py 第 42–59、81 行使用 F0 的 N6、S，W4 为 N6 减基线，W2 为 S 减 N6，W1 为 S 减基线。pre06_54.py 第 31、73–105、109–116 行只给双信号和空白组装正式造数入口，原各种子共用相应构造。read54.py 第 60、65、94、107、126 行对应。原计划第 13 行已修正固定轴说法，两类信号能否分开要看原判据，不能由造法单独推定 [C10][C11][C12][C14][C15][C23]。|

## 3　验收、前提文件和命令扫描 [C03][C20][C21][C23]

[计划](PLAN_SOURCE_29H.md) 与 [回执](CLAIMS_PLAN_SOURCE_29H.txt) 先固定。仅跑一次 [静核脚本](source_h.py)，实退 0，脚本前后同摘要。四种角色、锚与替换类别、快算臂三组文本正例符合原句。各只换一个字段的反例均不匹配，见原输出第 93、130、146 行。未执行生成、拟合、重抽、原入口或新演练，未实测其他格 [C18][C19][C20][C21][C22][C23][C26]。
[逐行底单](records/premises_h.tsv) 与 [原样扫描](records/audit_h.txt) 来自 [本会话调用记录](records/calls_h.json)。Codex 自用扫描覆盖本轮前三十次外壳或新增文件事件，底单三十项，按章节标前提和工具。底单静核编号 13 为原生成源码。没有推断应有件不存在。未接站，无站端命令和日志行。脚本命中仅字符串替换、本机文证门和本机输出，无破坏性或远端命令匹配 [C03][C08][C09][C18][C19][C24][C25][C26][C27]。
手工补列。门按自身设计读取普通绑定。扫描不展开库和原门内部，不追溯旧会话。截点后只新增扫描脚本、调用底稿、前提表、扫描输出、本交班、相邻回执及 records/gate_handoff_h.txt，并作相应摘要核对。无研究读数转交 [C01][C03][C08][C18][C24][C25][C26][C27]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 只核原第九十行造数出处 [C04]。
SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 仅用于历史入口与造数设计引文 [C05]。
SUPERSEDED-OK CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt 只核同版交付的原回执 [C06]。
SUPERSEDED-OK ACCEPTANCE_PLAN_PRE06_20261225_r2.md 只用当时的生成规则与快算限制 [C10]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_GENERATOR_SOURCE_29H.md | aa01db4d6d2b30ad134f7f5da09ed9e58d7aabbe4fbaa99990916d49015ae26a
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_GENERATOR_SOURCE_29H.txt | 73664eaa86843ceee484141092519816e45d6eddad6900af499024b1c5108024
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt | ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8
C07 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C08 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\intake_h.py | 66b6a3157ecdc92e3e4cbc95dce9d63612b54063b5b6a411c7020252fa41f885
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\ACCEPTANCE_PLAN_PRE06_20261225_r2.md | 26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\pre06_54.py | e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\try53.py | 881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\gate54.py | 79624d16dd36377794e303732588769fb1ec3b42679fbb9978d6607e6a0be7a7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\cut53.py | ff231f7de04baeb04d8a6dc29c8746dbd3841cd2605ec911c85e6be0907a5248
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\intake_h.txt | d34340e4cce19093b046bad655b90b7f8150c3498533dfc5864bd34f7161199c
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\paper_h.py | e21602f61370cbbde8328dec457f0ba630974467bd6f25ffe82253b1ccdb0f9b
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\source_h.py | e3f12acdcd975843aa19cb4bf3eb6ad09f33b6ef8f5af3706c75e630c327953b
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\PLAN_SOURCE_29H.md | 252b0b19d60a2b2f96c2e69394a9f9af830f261c88550a342b4d00f51e3b3e07
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\CLAIMS_PLAN_SOURCE_29H.txt | 0ab66fbd2a953c530562b4adce11dc97d36b68c6982f43b046b23d8e3504fc2a
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\gate_source_h.txt | 87ae3745e6a0b71e075f349615f1160a88e2518355d14367d487949cc4f6b33a
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\source_h.txt | ac89a0fda5937ecda9c569c33ed513f7e143edcca7d2804d8c234ff15cf8dccb
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\audit_h.py | a473e1c119b0e736513a05039b83f6b8789fc94990e8e4aab8375955040ad42a
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\calls_h.json | 6b373039a99531347253756f22f9f47c2fcd8f478b2403673282cf3f5e33c4ae
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\audit_h.txt | cb0318f178ed99ad52ee6cf03a8480a395024121941f8b40e901d47d6bcbddec
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\premises_h.tsv | 54062d863bd5d4a4327d294430d55973d671e1a2a1201a0f767070804816b0c7
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 20 | contains "truths53.py"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\p12_source_29h\records\source_h.txt | 32 | contains "truths53.py observed= f8a24cbced751d840d6975f2a76c9a3f97d2dfb9fba04fab1de784756c8cbe2b"
```
