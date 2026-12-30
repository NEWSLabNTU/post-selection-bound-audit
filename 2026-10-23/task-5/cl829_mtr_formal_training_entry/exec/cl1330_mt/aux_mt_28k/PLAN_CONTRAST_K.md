# MTR WOMD 28K　A17、A18 同批对照接点验收计划 [C103][C104]

Tier 1 - 若把局部字段核对当作原端全件确认，会错误放行后续阶段。本轮只验新增本机接点，遇意外保留首证并按原纪律停该支 [C04][C103]。
Action: none

## 0　第零步与范围 [C03][C04][C103][C104]

派发与本岗前件的正文、回执和填后绑定以及两技能见 records/intake_k.txt。本人原答与前件的核收支持先接独立部分，未见本岗证据与派发理由矛盾。行政原据另见 records/authority_k.txt。无站端、真票、实物、标签、旧批重取或签发步骤 [C101][C102][C103][C104][C105][C112][C113][C145][C147]。
缺口已先记在 INTENT_K.txt。前件完成 A18 逐折与两支持，仍须从已核行接到三阶段完整对照。独立端向原 review/contrast 交 expected，历史、位置、身份、接收与授权仍由原端核。本机比较不产生真实确认。只接本目录 contrast_k.py，SHA-256 为 d9cab036faa29f36212f77a81739c05c6de8d9d5e5ece92d86f5724030b94a78 [C23][C101][C118][C132][C137][C138][C143][C146]。

## 1　手例与独立预期 [C42][C43][C44][C45][C148]

每折依次五个虚构位置，首位 S 开且增量为零，第二位 CG 开，第三位 S 与 N6 开，第四位只在正式投影另带供体动作，末位不可换。首四位可换。按原折函数交错排窗，原抽号同一份。低层取每折首位，近静止取前两位，各应五窗、十窗。颗位 u 与折 f 从零起，C 增量为 f+u+1。每折 O 含首、三、四位，U 含首、三位，故两计数为三与二，两和分别是该增量的三倍与两倍 [C42][C43][C44][C45][C148]。
先从独立侧已核行取原序、头、总量和真门，按原分层和独立核算生成期望。另一侧只用同手例的虚构成员字节，经原 analyse、aggregate、selection 给出待比件。按原序列化逐字节等值，并在造身份下由原 Peer.verify 逐阶段核回。原函数使用的抽数、运算和缺值规则照旧。纯造字段的核算容差只在手例中指定，全件比较无容差 [C42][C43][C44][C45][C132][C133][C134][C135][C146][C148]。

## 2　预定检查和反例 [C04][C103][C148]

|项|本目录唯一脚本与 SHA-256|来源、正例及预期|只改一字段的拒例 [C04][C148]|
|---|---|---|---|
|K1|check_contrast_k.py `55b8cd24b5f823d49445701d53f96fb6a3570457f03d43bbe3f607f3f33b0fd7`|植入单颗。原前核行接出两种低层和中高段，不出补位及折表，整件相同，原端收首阶段 [C42][C44][C45][C132][C134][C146][C148]。|仅改核后动作头的 source，拒为 identity [C42][C146][C148]。|
|K2|check_contrast_k.py `55b8cd24b5f823d49445701d53f96fb6a3570457f03d43bbe3f607f3f33b0fd7`|空白单颗。独立来源及原序对上，层别人数符合手例，完整比较相同，原端收第二阶段 [C42][C44][C132][C134][C146][C148]。|仅改动作头的 order_sha256，拒为 unit-order [C42][C146][C148]。|
|K3|check_contrast_k.py `55b8cd24b5f823d49445701d53f96fb6a3570457f03d43bbe3f607f3f33b0fd7`|正式三颗。上述两块与两支持各五行、十五个逐颗逐折四合计同入原接收端。手算四合计与整件均须相符，原末次绑定汇总摘要 [C42][C43][C45][C132][C133][C134][C146][C148]。|独立反例仅将末颗末折 n_U 加一，原端须以 review-values 拒绝并停在前两项 [C132][C148]。|

## 3　前提与留存 [C04][C103][C145]

上列来源仅依本岗具名普通件。文证门核后固定本计划及相邻回执摘要，首跑一次，原输出写在 records/check_contrast_k.txt。命令和文件底单及破坏性命令扫描随交接附，不重复旧验收 [C04][C103][C142][C143][C145][C148]。
SUPERSEDED-OK post27.py 为原序、总量和抽号定义，沿原版接入 [C42]。
SUPERSEDED-OK fallback.py 为原共用计算，本次只在原对侧调用 [C43]。
SUPERSEDED-OK paired_i.py 只复用原独立核算，不复跑旧手例 [C45][C146]。
SUPERSEDED-OK peer28.py 取根版本交班所指接收端，沿用比较式 [C23][C132]。
SUPERSEDED-OK route28.py 取同一版本的纯内存绑定和汇总函数 [C23][C133]。
SUPERSEDED-OK reduce_remaining28.py 保留原余项计算和两种角色格式 [C23][C134]。
SUPERSEDED-OK admin27.py 取同根原版的解析及摘要函数 [C23][C135]。
SUPERSEDED-OK front28.py 及原登记只作同域对照接口依据 [C23][C137]。
SUPERSEDED-OK admission28.py 只核原独立端与已用历史交接条件 [C23][C138]。

```claims
C03 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\ROOT_VERSION_HANDOFF_28.md | 264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C101 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\HANDOFF_MTR_WOMD_28J.md | 5b389baf7aac62f156ac1bc5d0dbfcb969aa9bde6e07ca65ae2c094e5f3e0a46
C102 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\CLAIMS_HANDOFF_MTR_WOMD_28J.txt | c5df0f1484b50d2a0e99bf7896eb390a15a13d66c1576284a142c452fd2898ca
C103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433
C104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt | ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446
C105 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\intake_k.py | 28c93607739311a92b154224f56f7ed11effe6d4ce1dc3d3af5e1995f73a2d72
C112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28J_r2.md | e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b
C113 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_status_28k.json | 4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb
C118 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md | 0dcedb9d21d2bb6a8d97fdc9d06a8d9f288d56f26e560a5322a1dedd4d52f369
C132 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C133 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\route28.py | 182463c2b7b0cb53d4d4b1a61fa6f5bd440dc6ba09374ca4ba26358b3bb7d029
C134 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C135 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\admin27.py | 1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92
C137 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\front28.py | e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c
C138 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_root_pc_1228\admission28.py | 24e5523562707e714e17ab09f33a317a634ce36ed827894e0ce05b737ad62ae0
C142 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\doc_k.py | 91c13da236fe71525143bbfd4905c039dd1c8cae4ac709643b4de59f14fbc9a8
C143 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\INTENT_K.txt | 690c3180c9645472b753408622736ad0e2bca5b3b28b943550522cdfab3c37bc
C145 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\records\intake_k.txt | e6ea3d61b6391bdd9d223bbc6a6b4db7e7024728e11841c2939de13c1b8ba915
C146 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\contrast_k.py | d9cab036faa29f36212f77a81739c05c6de8d9d5e5ece92d86f5724030b94a78
C147 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\records\authority_k.txt | c6941fc60e7f863fd540c6c2894bfef2151de26d2411908357dd267076439666
C148 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28k\check_contrast_k.py | 55b8cd24b5f823d49445701d53f96fb6a3570457f03d43bbe3f607f3f33b0fd7
```
