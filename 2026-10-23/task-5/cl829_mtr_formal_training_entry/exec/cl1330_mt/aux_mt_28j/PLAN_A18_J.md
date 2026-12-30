# MTR WOMD 28J　A18 独立接点验收计划 [C01][C04]

Tier 1 - 若误接将把部分核对当成整批核收。本次只判本机新接点，错则保留首证并按原纪律处置 [C01][C04]。
Action: none

## 0　范围与事前依据 [C01][C02][C03][C04]

派发正文与回执、原行政依据、两技能和文证门已按第 07 版核第零步，见 records/intake_j.txt。本岗的原手表差异仍按 28I 续件处理，未见与本单理由相反的证据 [C01][C02][C03][C04][C10][C11][C15][C81]。
本轮仅把原解包后传给 mtr_fallback 的两对内存字段接到独立端，分别核单颗单折与三颗合并。原入口先按速度分层，原核算所需的两个投影本身无需速度。实取仍随 A17 一批一次，原独立端身份与整批核收规则不变。不得把本件当成独立凭据 [C01][C16][C34][C41][C42][C43][C45][C82]。

## 1　预置纯造输入与手表 [C42][C43][C84]

本目录 a18_j.py 的 SHA-256 为 a1d60572020ecd4c3a5c60e56321d0997c716e95e97758a0ed76a15cd720b008。唯一检查文件和固定手表同在 check_a18_j.py `b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651`。锁定本计划填后文本与相邻文证回执，再运行一次，首输出记在 records/check_a18_j.txt。计划未要求重验旧试件 [C01][C04][C80][C82][C84]。
原折函数作用于虚构名，每折取前五个，按位置穿插。每折第一个位置 S 有动作且无增量，第二个位置随种子及折号轮换，第三个位置 CG 打开，第四个位置不可换，第五个位置 S 关闭。最后一颗的末折可换位置均由 CG 占用。手表 BOOK 在检查文件内按原序逐格明列，独立于归约器 [C42][C43][C84]。
按零起始的颗位 z 与折号 f，第一个、第二个、第五个位置的 C 增量分别是 f+1、−f−4、−2×(z+1)。第二个位置在 (z+f) 除三余零时由 CG 占用，余一时进入 U，余二时只进 O。末颗末折例外沿上段。逐折取原序二进制双精度带符号和。两支持四差及同窗差由原共用函数对同一纯造投影和同一原式抽号给出对侧字段，禁止以待核函数输出作预期 [C43][C45][C84]。

## 2　逐项性质、来源和单改 [C01][C04][C84]

|项|本目录脚本与 SHA-256|预期、来源与正例|只改一个字段的拒例 [C04][C84]|
|---|---|---|---|
|J1|check_a18_j.py `b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651`|先于抽号，逐颗逐折单独给基线、C、可换位和 C、CG、S 真门。O 取可换且 CG 关闭，U 再取 S 打开。核两数和两项 C 增量和，三颗各五折逐格同 BOOK 的四列并逐字比较，含空 O [C42][C43][C45][C82][C84]。|各格轮转把一个输出字段加一，各拒为 review-values，共十五次 [C45][C84]。|
|J2|check_a18_j.py `b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651`|不传速度量。正式三颗同一纯造抽号下，全窗与可换窗各五行，连带各折投影须与原 mtr_fallback 交给 peer28 的相应字段按相同序列化相等。原分母不换作 O 或 U [C34][C41][C42][C43][C45][C84]。|只将首抽首号加一后对窗数取余，拒为 matrix-order [C42][C84]。|
|J3|check_a18_j.py `b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651`|上述同批合计的全部逐折投影须与单折手表及原对侧一致，包括末颗末折。原独立端整批门不变 [C34][C42][C43][C45][C84]。|只换第一颗动作头的原序摘要，拒为 unit-order [C42][C82][C84]。|

## 3　前提和命令范围 [C04][C15][C80][C81]

本次授权及身份为第 0 节前提，原程序与检查文件内的虚构字段为第 1、2 节前提。文证工具按既定设计读取所绑普通文件。完整会话命令、前提底单与破坏性命令扫描并入本单交班。本次无现场、无原流、无研究件 [C01][C03][C04][C10][C14][C34][C41][C42][C43][C45][C80][C82][C84]。
SUPERSEDED-OK post27.py 为原式和内存边界依据。本次沿用其已绑定的原序与抽号函数 [C42]。
SUPERSEDED-OK fallback.py 为原共用计算，作为新接点的对侧参照 [C43]。
SUPERSEDED-OK paired_i.py 沿 28I 续件的独立核算，仅复用原程序。本次新接点另名 [C10][C45][C82]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C03 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\HANDOFF_MTR_A17_A18_28I_R2.md | 946045f829f49837d0f47d577c3f5bf8e6e8fae09a57616c5f66bc61dcb039b0
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\CLAIMS_HANDOFF_MTR_A17_A18_28I_R2.txt | 4f35611d9665f9212b237e2aaa5b967c1eae15e1412bd6bd8a3ac1374e6d7652
C14 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\intake_j.py | 2d192b68ab37e231638a0a2ae24cf326d8ff8575282b6cf8bdd47b54a3f7f4d7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\HANDOFF_REMAINING_28.md | d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\doc_j.py | 076c9ef8d38abf3fc44c5008c2e5a787063b057b1a18745b2d4d1f1e6f30b647
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\intake_j.txt | b396167a316f9346ea168fbb6adb998c6652cee0eb3942bfb6cf836fb61fa922
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\a18_j.py | a1d60572020ecd4c3a5c60e56321d0997c716e95e97758a0ed76a15cd720b008
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\check_a18_j.py | b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651
```
