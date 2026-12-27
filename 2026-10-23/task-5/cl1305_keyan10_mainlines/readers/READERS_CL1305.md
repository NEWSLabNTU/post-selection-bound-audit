# CL1305 · 跨架构正式主读准备和 MTR 收货判读 [C001][C002]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 02:42 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C003][C004][C005]


**目标**　用同信息检验输出修正，再问真正换对象能再取多少。W4 是 J(C-eval)−J(N6)，W2 是 J(N6)−J(S(F0))，W1 是两者逐窗和。W3 是 J(S0)−J(C-train)，不能拿训练校正替评估校正。H 大、位移大和 W2 大是三个问题。WOMD 以同一合格场景内先平均通过系统为主，nuPlan 的录制、车日和量尺不移植。[C006][C007][C008][C009]

## 可直接独审的程序及边界 [C010][C011][C012][C013]

|模块|已接实算|仍待核的接口|
|---|---|---|
|native.census_wf、menu、decode|Wayformer 按第 17 行要求先核 5,867 份资格普查，再对 5,858 份缓存。模型输入中心为 0，历史驻留对象、候选、S0、单删和 R 逐键核，R 按槽再按候选。S0 与原生参考及完整 F 的 S0 分开，正式模型取后者。|实际普查、轨迹变换、原生例外验真和全部许可仍须绑定。MTR 用独立原生普查，不继承 WF 的例外。物理 ID、源顺序、姿态、字节和批历史先由原适配器证明，不能信任拼接数组自报。[C014][C007][C015][C010]|
|模型分支|WF 六路 60×5、六概率、首大。MTR 64 路 30×2，64 分首大并列取最小原号；返回六路逐一核原号、内容和实际次序，不重排或重做 NMS。加权 ADE 用全部概率，minADE6 只用实际六路，误差同分取最低原号。|MTR 第 58、64 行明确 q 可在 R 外，原生安慰剂仍给 q 独立弃权。N4 原函数第 44–52 行却需要六路内的一项作为原点。未查到此分支的独立 N4 映射，当前整合拟合会在可替换 S0 遇此情形时报错，不能据此说现场有反例。先在读前无标签核是否触发，触发才单列 N4 的定义处理，不擅改 W4 或 W2。[C008][C016][C017][C018][C015][C010]|
|reduce_window、items18_k31|按 CL245 历史定义核上下文 18 列，N/100、L/100、锚速，六分、首二差、首选 1/2/3 秒 xy、六终点总体标准差共 36 列。MTR 六分按保留序不归一，首二差和首选取原 64。L=0 保留在全体，禁作替换训练样本。|原 items18 第 80 行只认 14 行，独立副本改为 31 行，保留零候选形状。原函数负责边界替换、H/W、合法删除、顺序统计、加性及标注置换；仍需针对实际导入的统计库逐个验传参、零窗、列留出、标注授权和模板。未改历史 AutoBot 程序或读数。[C019][C020][C021][C022][C023][C024][C010]|
|fit_seed|复用原 score_ext 的场景单位，场景 SHA 五折、内外排除、P10 中位数和 P3 回退；空层失败，按折拟合、标准化、调参、严格过门，弃权延续 C-eval。S 在 R 行选数值首大，保留选择及出手。训练表独入 W3。|现场要绑定真实读者树、C 表、上下文与速度来源、配对、配置、源序、平台和预算。空训练表返回 W3 缺失只供开发核算，不代表准拆读；不替代合同要求的真实表。[C025][C026][C027][C018][C008][C010]|
|placebo、joint|按异场景同 P3 及 J0 正的最近 20 名构池、按过滤前 UTF-8 序号独立流抽 20 次，缩放残差；反号与两方向旋转单列，交换与原生均含弃权。S_donor 另在可换集中按速度名次取首供体，无真实误差。|逐颗分子按非空、分母按全体，缺池、零分母和未定义重抽原样记，跨颗取比值的平均。场景序和三颗共享矩阵逐项复算，禁止把该比值解释为因果份额。[C028][C029][C018][C007][C008][C010][C013]|
|independent、joint|独立重列动作、逐项轨迹、首选、列序、外折及内折、校正、岭、SVD、N6、R、折门、实际出手和选择、训练表套用与供体序列。先核 2,000 行再同一流追加 18,000 行。可用门用配对模型减 CV 上界严格低于零。|三颗均须完成各自判定，过两颗须反复注明，两颗及以上在带前固定 Δ，两端等号按原规则。一颗只报该颗，零颗不判。内部数值需另走小格、访问、保管和披露；验错不重算选臂。历史前缀、独立 18 列输入、子进程适配、容差、全故障和正式回读未验。[C030][C031][C022][C007][C008][C011][C013]|

**正控**　joint.planted_and_broken 传入已钉人工关系，保留同支持、同背景、原信号与按组排列整条增量的打断。三次分别从新状态经拟合、调参、门及兑现，第二程序核离散和连续量。不把结果表换行当打断。WF/MTR 尚须各绑定其信号与验收，不从旧 AutoBot 或 S5/S6 移植合格。按正式合同覆盖故障及全规模干跑，未实跑。还没有真值供应、独立签发、完整联合包装、逐件故障对照、实测 K6 或独立验收结论。[C032][C013][C009][C033][C034]

## MTR WOMD　已签范围与实际状态 [C008][C035][C036]

签字 B 第 8 行覆盖 Annex W 及明引定义，签署时无先验声明按原时间保留。按第 263–269、285、288、301–305、320–325 行，正式 F 窗内连续 128 及实尾是主账，逐行 C 为证书，不因 C 更有利而挑选。06、07、08 的 O/O_CERT 各有 148,468 动作的原链；08 的顺序件在 133，F 在 139，不能由位置或完成认定两臂同构。筛过 CL829、训练提及清单、读者、设计签字和补查索引，未找到可归到三颗指定训练自车的完整误差封存与校正回执。不能拼用 WF-T 或假设已授权重制。[C037][C038][C008][C035][C039][C040][C041]

**原许可继续**　241 的 06 F 已回读 5,858 窗、3,150,786 动作，EXIT 0，C 已绑定该回读。12 月 16 日 02:37:45 已报 650 窗、396,685 动作。02:38:39 的 651 个提交标记不作验收。按累计与近 50 窗，分别约 12/17 23:14 和 12/20 10:50 计算结束，等待回读、退出及实际放卡。12/17 06:00 是状态检查。[C042][C043][C044][C045][C046][C047][C002]

**到货后逐项核**　先核原 F/C 进程、真实构建、权限、选集、装批、原键、全量回读、原发布与退出。严格大于 1 mm 的单坐标峰值分别按实际首选、六个返回位置、64 个同号查询计，另列共享号与首选、顺序、集合切换。A 为实际首选 30 帧欧距按动作均值，W 为每窗最大动作均距再窗均。明细按触首选、触保留、其余分层。T12 第 38–69 行检全查询明细，另算首选和位置超线减已覆盖数，差额仅报缺口，不造明细；原 32 窗逐字段与原汇总双核。当前无完整 C、逐动作收货或论文效果结论。[C048][C046][C047][C049][C050]

|06 旧证|严格超线，首选／位置／同号|首选／序／集合变化|A、W 毫米|
|---|---|---|---|
|32 窗 21,357 动作 highest|0／0／4|0／0／0|0.00101247、0.00243370。仅为对照锚。[C050]|
|同样本 medium|1,244／7,352／21,357|6／88／31|0.250626、16.772206。[C050]|
|medium 同机 718 窗|原汇总缺三项|162／1,927／581|0.361924、21.587158。[C050][C036]|
|medium 混机 5,140 窗|原汇总缺三项|1,367／12,096／3,864|0.402653、23.686291。[C050][C036]|

**判断**　已有同机同号超线，补 medium 历史计数不会决定能否沿用其证书，暂不做。07 在 139，08 证书另含 133 的 2,213 窗；均须各自证明。若 06 全窗通过适用判据且保留三颗同口径，建议 07、08 各回 139 同构 F+C，按各自短段约 30.83、29.42 卡时，合约 60.25，未含回读。若 06 仍有不合原规则的差异，先定位首选、NMS、原号及覆盖，审清处理再决定重算版本。当前不送启动，不借 06 豁免，不把 W4/W2 估成零。[C036][C050][C008][C051][C052][C002]

## NDPNet 与 DenseTNT 读者可继续的部分 [C053][C054][C055]

原 J75、J73 和独算 J64 保留各颗 S0/D/R/O、两视图、三颗支持和独立封存入口。新增 k6_cells 以 2 对比×2 视图×4 层共 16 格检查 19 个零档、4 档首抽向上封闭，最低稳定档以上及邻低三抽。用原 U>B、I>0、V>max(0,V_ref)，M 只描述，不能代证归零。逐项需证漏折、错号、反向、漏支持、交换视图、出手后换臂、错用目标与置换失败均被检出。107t 和 59t 仅是完整／短检查的组数乘实测时长，短版不识别打断尾部。未新增 K6 执行。[C056][C055][C054][C033][C057][C012][C009]

NDPNet 三颗主账继续保留。第 06 颗 N2 新增 s07 的 137 窗、70,207 动作，首选零切换，同次键、身份及值失败为零，全长最大 0.263528 mm。原 s01 首选变化 1 行、0.35707942 mm 只计一次。原 V 未过，不能等同于主账身份错误；噪声继续停。三颗历史进程均未证有效构建与精度，历史补查已结束。签字要求新读前清单逐数字对应进程及审查，当前 T1 仍被此项独立阻塞。[C052][C058][C041][C059][C060][C061][C062][C063]

三颗各自 W4 的 S0、W2 的 S0 加 R、整站含 D/O 所需卡时见 J62 第 3–6 行，三颗分别合 0.282、144.45、158.735，训练另约 1.062。前两项仅是逻辑依赖，不能换半套主账或事后拆读。完整严格路径压力约 414.68–547.44 卡时，暂保留缺格，零卡准备不影响优先模型。[C053][C059][C052]

## 现在需要负责人决定的事项 [C005][C006]

不重复确认已有合同。先做实际分支与最终读者接合独审，核补真实输入证据、适用正控和故障表，再分别送操作。MTR 依原收货，不签 07/08；NDPNet 不签重建、T1、T3 或 T4。研究者未开真值或原受限件，草稿只供静态审查，未形成部署或实跑记录。[C002][C006][C034][C056][C036]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

ZA00 [C001]　ZA01 [C002]　H91 [C003]　H92 [C004]　ZA02 [C005]　AA00 [C006]　WT08 [C007]　MM01 [C008]　D03 [C009]　RX01 [C010]　RX02 [C011]　RX03 [C012]　RX04 [C013]　WW05 [C014]　DX26 [C015]　MM03 [C016]　WW35 [C017]　DX05 [C018]　DX02 [C019]　DX11 [C020]　DX17 [C021]　DX22 [C022]　DX23 [C023]　DX25 [C024]　DX01 [C025]　DX06 [C026]　DX08 [C027]　DX12 [C028]　DX03 [C029]　J64 [C030]　DX13 [C031]　DX19 [C032]　J78 [C033]　WT11 [C034]　MM02 [C035]　MM04 [C036]　MM12 [C037]　MM13 [C038]　DX20 [C039]　DX21 [C040]　WW47 [C041]　YS15 [C042]　YS33 [C043]　NY05 [C044]　NY06 [C045]　H21 [C046]　H22 [C047]　I40 [C048]　T12 [C049]　MM14 [C050]　T13 [C051]　N25 [C052]　J62 [C053]　J75 [C054]　J73 [C055]　J63 [C056]　W08 [C057]　N31 [C058]　DD37 [C059]　DD16 [C060]　YS18 [C061]　NY01 [C062]　NY02 [C063]

```claims
C001 | sha | T5\cl1305_keyan10_mainlines\OWNER_CL1305.txt | a910bd8322d5cf8f76add6068de10eceae58ffec0a8049cc1bccdcbc3cf46e6a
C002 | sha | T5\cl1305_keyan10_mainlines\RELAY_CL1305.txt | 8f9be2984f0893599684d29cefb7cc6b88720ab12a543a07832b6c1885d8e29a
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1305_keyan10_mainlines\REGISTER_CL1305.tsv | 3b270bb24f9a0a4386e3b0bbab5e4c359ccddc34f895fbbdb174ab0339080f15
C006 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C007 | sha | T5\cl1305_keyan10_mainlines\wayformer\MODULE_WOMD_v0_5_CL1305_DRAFT.txt | 95781ccdc0b50fd1f1a1688fcb5d43f409d960b67b3bbbc57e48444585da0d9f
C008 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C009 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C010 | sha | T5\cl1305_keyan10_mainlines\readers\native.py | d2b959d088f2fd5c20b5125998733bb2751b73a0cf1cac74b6bfc1f89d33a290
C011 | sha | T5\cl1305_keyan10_mainlines\readers\independent.py | 291fc4a1b72cb036db1df517462924439b0833f61312a5e2f53ac47e5ab2272a
C012 | sha | T5\cl1305_keyan10_mainlines\readers\k6_cells.py | d23889c26c0eb86951979f91bc371b0450771456391db4a9b5fd41dbe1efebe6
C013 | sha | T5\cl1305_keyan10_mainlines\readers\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C014 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C015 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C016 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C017 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 647a4eadfe18c1bff4e61aa887494899298b6a38065545e04cf014708780e562
C018 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C019 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C020 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C021 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C022 | sha | T5\cl1305_keyan10_mainlines\readers\womdr\items18_k31.py | 45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3
C023 | sha | T5\cl1305_keyan10_mainlines\readers\ITEMS18.diff | c785c583c93bafbb5cc8fc39ce18160eefe8967732398184fcf93b1f81db43ce
C024 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C025 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C026 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C027 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C028 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\item12.py | 3bc504c937f01e504087f7264e47d811d81a412044a2088bb41e9a0a0dfe74ed
C029 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C030 | sha | T5\cl1303_keyan10_mainlines\womd\independent.py | bd861b52f2688d01e3a152749c9c51a2fbd74a1107e90b9ebe6e5e7e92e31021
C031 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C032 | sha | T5\cl1262_k6_threshold_provenance\REVIEW_CL1262_K6_THRESHOLDS.md | 84e69517ee229cd7df3e5a1efdb79792c2cc0b64569105c04992492ee5b58825
C033 | sha | T5\cl1303_keyan10_mainlines\womd\ORACLE.tsv | 3df18318d1bc991e13e84632b10719dc712527b90010e5e191d4da6e6bdd0e55
C034 | sha | T5\cl1305_keyan10_mainlines\wayformer\FIRST_CL1305.md | 42820f28bcaa61d96569319788de1712b17685f0fed7538d3dd075b12bdfef95
C035 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C036 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C037 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\RECEIPTS_CL1259A_r2.md | 41ae7c4a0e901d363dafbd0092e7ec552bf04af006c8565baa97374c74cb8b1b
C038 | sha | T5\cl1304_keyan10_execution\work\MTR_TRAIN_HITS.tsv | a910612e3ea0cfbef95340aa6b1e104bbeb853061e461fad0570363fb9df484c
C039 | sha | T5\cl1305_keyan10_mainlines\work\evidence5.py | 1f5d7cc10f61b9c9eed5af3bebd3de667c45bf6794dc20230e8d3d031bb563b3
C040 | sha | T5\cl1305_keyan10_mainlines\evidence\SEARCH.tsv | 665b4ece9e5f30556b5f916c478327db5c70a9b1e4308af4faeefb89f52076aa
C041 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C042 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9486_10.4.42.241\stdout.txt | 2bf8734b3dc0f88fb39a520edb6c0fa1e5ec35982260e2ca785d57320ee213dd
C043 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9489_10.4.42.241\stdout.txt | 12f47e82da7cd10e1b59298591793bd528d7646415827de5f94ff375f3f1064a
C044 | sha | T5\cl1305_keyan10_mainlines\work\eta5r2.py | 644b49ccf5e2b52386e14f5b0306549d9c2505f88278cff99eb032e127f32845
C045 | sha | T5\cl1305_keyan10_mainlines\site\ETA_r2.tsv | e0bee1395a266584ebb73b5816d3744eeb1011e2f7cbd6533987eddd4322505b
C046 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C047 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C048 | sha | T5\cl1303_keyan10_mainlines\mtr\ACCEPT.tsv | f40eecdccc30ced8645b511c6bcf839a86d412a3e1d3cb8d8e8288592a509802
C049 | sha | T5\cl1301_keyan10_mainlines\mtr\AFTER_COMPLETION.py | eddb0cc5da4e885672cd865defb2e3c775d400f639a4146112ff572f884b18bb
C050 | sha | T5\cl1303_keyan10_mainlines\mtr\REFERENCE.tsv | c33ca074252f54bb8c4b70bb7575bdbe0a9e5f43a26947aa1cc5f6524eadb7f6
C051 | sha | T5\cl1301_keyan10_mainlines\mtr\COST.tsv | b318857391a5561c02e960b0617a8cbf0085617a347e4086b74e686969813bea
C052 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C053 | sha | T5\cl1303_keyan10_mainlines\womd\NDP.tsv | 42e919dca085732ec1273ab76e5d40a5150ca54a36a7c4e60574ea0c24af99e0
C054 | sha | T5\cl1303_keyan10_mainlines\womd\main_candidate_r3.py | 9e39b61d79163a0b0c9dc9a4cfac86e17099e2d90abc91ea18d9f14731068c2c
C055 | sha | T5\cl1303_keyan10_mainlines\womd\adapter_r3.py | f7084f43d4b397c3703cd4f47109c94baed00912e5d19859f92e98aeebc9ce58
C056 | sha | T5\cl1303_keyan10_mainlines\womd\K6.tsv | 4010f56f35d034af498c3b7fab72db8f89aaed072af8c8e5fac7bd99a0d596d9
C057 | sha | T5\cl1302_keyan10_preparation\womd\reader\k6_audit.py | 09c4c23091534ca4bc96b17cf50775e5673595bf022d01f48934c71cd54f5adf
C058 | sha | T5\cl1298_ndp_v_scope\ENV_CL1298_NDP.tsv | 9bcbbdef2921576cc9276b5295a35b6f1da3e38cd84e634b420151be37438b06
C059 | sha | T5\cl1304_keyan10_execution\womd\DENSE_NDP_CL1304_r2.md | 16233d7fc69a584d7904464e177ee46e43c404ce8a38bc97fda5d555a68a1ffe
C060 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C061 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9487_10.4.42.243\stdout.txt | 23b4194ce0059b3d42bbc17aea440dfb3233d70ffc225cd23859b395c7a8504d
C062 | sha | T5\cl1305_keyan10_mainlines\work\count5.py | 423b592d07e260b1369cfd4955890f86a11506e25cc9f5846fad129ea0e05db9
C063 | sha | T5\cl1305_keyan10_mainlines\site\NDP_0236.tsv | 04890264fc2ab44c2cf0f9e9673b50928e38e17103c4df6998d35990973ff5e3
```
