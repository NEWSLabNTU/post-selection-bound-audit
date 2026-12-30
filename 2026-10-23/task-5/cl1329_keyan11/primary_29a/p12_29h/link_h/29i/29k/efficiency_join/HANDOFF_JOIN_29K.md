# P12　29K 精确内积和固定上端的本机联调交接 [C3570][C3571]

Tier 1 - 仅用于工程选型。把人工块耗时当成现场工期会误排作业。原件、部署和运行中的两个作业未动 [C3570][C3577][C3594]。
Action: none

**给统筹**　可继续审查本机副本。八窗点值与首抽合计用时各自缩短，首抽峰值略升。两窗和八窗点值的第三步仍超限。七项端点与空支持路径的整条核对限于新增小例，未证明现场等值或整格内存下降 [C3558][C3560][C3587][C3589][C3590][C3591]。

## J1　第零步、验收计划与接法 [C3570][C3571][C3574][C3575]

先核相邻回执存在、摘要、末行及填后派单绑定，再核两份候选、原程序和先前成本记录。沿用第 07 版发布清单和 v4。原记录缺完整权重及证书，内积原验收和上端原验收均未覆盖本次联合调用。所核材料无与派单理由相反的证据。第零步程序和[原输出](../efficiency/records/zero_inner_band.txt) 先放在前项 efficiency，读到新目录要求后，联调新增件均在 efficiency_join [C3202][C3519][C3567][C3568][C3574][C3575][C3577][C4927][C4928][C4934][C3594]。

[验收计划](PLAN_JOIN_29K.md) 和[计划回执](CLAIMS_PLAN_JOIN_29K.txt) 在五个隔离子进程启动前固定。检查用 compare_join.py 与 cap_join.py，原输出各存一件。限时五十八秒，数值库线程环境设为一。三档计时及两个配对进程都在时限内退出零。程序、计划、记录的摘要列于末表 [C3581][C3582][C3583][C3584][C3585][C3586][C3587][C3588][C3589][C3590][C3591][C3594]。

1. 入口为本目录 [paired_h.py](paired_h.py) 的 paired(cell, rows, ids)。本机在新解释器先绑定本目录的 plane_29d.py、reduce_29g.py、paired_h.py，配统筹原位的 band_k.py 和未改的 blocks_29g.py、book16.py、exact16.py，导入后逐件核路径。不得与已加载的旧同名模块混用。[组装和逐行差异](records/build_join.txt) 可追到原件。正式清单没有重绑 [C3232][C3233][C3239][C3248][C3286][C3288][C3572][C3573][C3576][C3577][C3578][C3579][C3580][C3581]。
2. 每次 execute 仅对同一个不可变块和次数向量复用 Gram 导出的最小特征值下界。首次、重启与借来起点共用这一量。accept 依原列、保留列序及原次数独立重建缩放列，复算 Gram 和证书。未跨块共享。两条证明路径均保留 [C3572][C3577][C3578][C3579]。
3. 求解缓存容量从一百二十八对收至一对，消费后在 finally 中清空，点权重在首次全一向量时记录。归约缓存保持二百五十六项。按八窗三十帧双轴十列估，重建缩放列至多额外持有四千八百个分数，Gram 至多十行十列。分母分组、长整数、归约部分和根缓存仍占内存。减少高位宽证书留存不保证峰值降低 [C3232][C3577][C3578][C3579][C3580][C3584][C3589]。

## J2　同一人工块点值和首抽 [C3552][C3558][C3559][C3560][C3581]

沿用原数组前缀、三份行和第一颗出手块，核数组摘要和首抽次数。旧栏从已存首证读取。时间为 solve 与 consumed 合计微秒，按未舍入总数取整。峰值为各自进程至该段结束时的工作集，单位字节。候选各段结束 RSS 在本次读取时等于所列候选峰值。未计事后原公式复核。缓存命中行中原程序查询两层缓存，副本只查询归约层 [C3552][C3558][C3559][C3560][C3581][C3582][C3587][C3588][C3589]。

|窗数与阶段|原微秒|副本微秒|原峰值|副本峰值|原证与本轮原输出 [C3582]|
|---|---:|---:|---:|---:|---|
|二窗点值|788622|334389|35721216|35938304|[二窗](records/join_2.txt) [C3558][C3587]|
|二窗首抽命中|1|1|35721216|36098048|[二窗](records/join_2.txt) [C3558][C3587]|
|四窗点值|1655177|460248|37990400|37924864|[四窗](records/join_4.txt) [C3559][C3588]|
|四窗首抽|2206529|384298|38469632|38830080|[四窗](records/join_4.txt) [C3559][C3588]|
|八窗点值|18193900|1171363|42364928|42356736|[八窗](records/join_8.txt) [C3560][C3589]|
|八窗首抽|11501949|661410|43134976|43253760|[八窗](records/join_8.txt) [C3560][C3589]|

五次未命中各计算四次下界矩阵，两次在求解端，两次在独立接受端。两窗首抽与点值重合，直接沿用超限标记。八窗点值求解和归约分别为 855786500 与 315576200 纳秒，首抽为 436434900 与 224974800 纳秒。两段仍以求解较长。单次样本不能分离内积和矩阵复用各自的贡献 [C3579][C3580][C3587][C3588][C3589]。

对五次未命中的第二、三步共十份所选证书，先比全部已存见证摘要字段、位宽、路径、方向界和超限。计时结束后才以原 certify 对本次提交的各向量重建证书，比重启条件、尝试数、最小上界及其权重、最大下界所选证明全部字段的无损编码摘要。各项相符，单改下界可识别。两窗、八窗点值第三步原超限未消失，四窗和八窗的首抽无超限。宽块所选证明均为求逆路径。未独立重跑旧提议器，未核另岗正交候选，也未把宽块扩至整轮 [C3288][C3558][C3559][C3560][C3581][C3587][C3588][C3589]。

## J3　完整配对的新增边界 [C3232][C3573][C3580][C3581][C3582]

[原配对](records/join_base.txt) 和[联调副本](records/join_joined.txt) 各走三颗、两个可用位置的开关例及另加一个不可用位置的例。每例按原序两千抽。用分子、分母及类型的无损编码比对点值、逐抽返回、左端序列与统计摘要，抽号按原数组字节核对。两例均一致。可定义例的 B1、two、two_off、two_on、three、three_off、three_on 七项完整返回一致，含两端、最低六十个抽号的顺序和六十一个候选。固定上端沿用原 q025，分母过宽仍可回到原分数逐项计算。另一例双方均有七十四次空支持，提前返回，未再次调用 make_band [C3232][C3573][C3580][C3581][C3590][C3591]。

改单个固定端点摘要可识别。另用已存记录副本核计划中的首抽一项计数变化、少一次独立接受、少一个计时阶段、未定义数变化，四项均判为不等。仅核比较器，未再运行求解或配对。没有计量现场、全宽两千抽或独立上端净耗时 [C3582][C3584][C3591][C3593][C3594]。

## J4　前提文件和命令扫描 [C3479][C3592][C3593][C3594][C3595]

本会话本轮 [Codex 采集](records/session_join.json)、[前提底单](records/premises_join.tsv)、[破坏性命令扫描原件](records/audit_join.txt) 随交。截点内二十二条命令、六次新增，未匹配破坏性或远端命令。底单按前提、背景、工具列项，尾列另记交接。未覆盖 V8、解释器内部、子进程与截点后动作。手补为组装器生成三份副本、计划和终稿文证工具、五个本机限时子进程、采集器后摘要、采集记录写入、本轮扫描和底单、交接稿及相邻回执与门检记录。未发现应到未到的具名输入。无现场命令、SSH 行段或现场读数 [C3295][C3296][C3576][C3577][C3581][C3582][C3583][C3586][C3592][C3593][C3594][C3595]。

SUPERSEDED-OK plane_29d.py 分别绑定原公式、统筹精确内积候选和本机仅复用求解侧矩阵的副本，三个文件分目录核验 [C3288][C3572][C3578]。
SUPERSEDED-OK paired_h.py 原配对与本机候选分别作为对照与受验件 [C3232][C3580]。
SUPERSEDED-OK reduce_29g.py 原归约与本机副本分开，原件未改 [C3239][C3579]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3233 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3248 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C3286 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C3288 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3552 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\one_block.py | 384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472
C3558 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_2.txt | abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3
C3559 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_4.txt | 08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3
C3560 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_8.txt | bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831
C3567 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\HANDOFF_COST_29K.md | eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045
C3568 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\CLAIMS_HANDOFF_COST_29K.txt | 39364c474b32933a4ffb87c829b02a98986fcfd58587143858ef0c69b60454b2
C3570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PC_INNER_BAND_29K.md | 2d912b598e68321797555535956938e4fd3d0c2a7dfbf943b87f6abed91082a1
C3571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PC_INNER_BAND_29K.txt | 47d887a77f38d7aa14242d302ea27fed1c30ad01f4189c3320d5f9d8e69a0f28
C3572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_inner_k\plane_29d.py | 9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb
C3573 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_band_k\band_k.py | b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659
C3574 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\zero_inner_band.py | cbcc0ff57c491c5a90053c4b6c1097c92d0ad162f5b146bae5c46ec745399ffd
C3575 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\zero_inner_band.txt | 01ae8a98e4a2d57cbad94a64e36c96f1d6b3350863f2ac7e12d7d82be5353023
C3576 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\build_join.py | 3ed2acf01fdcb9afa479664762669f1a00f0f448b4ddacc2ee577c4caee4283d
C3577 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\build_join.txt | 6fb10029594959715b694148e7d795a72f10bb659d7088fafa1794ea1e355d4f
C3578 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\plane_29d.py | 686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2
C3579 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\reduce_29g.py | b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f
C3580 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\paired_h.py | eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2
C3581 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\compare_join.py | 807b040f15c491010ece8602b4c7f9265571d0afdc09b72e08108624c7a10247
C3582 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\cap_join.py | 720d8d71b70da2a6f9d4a5dcc06d810996033fdd1f2f6c1afa36c988e6a7d3ed
C3583 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\gate_join.py | 2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382
C3584 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\PLAN_JOIN_29K.md | 810ceff989249392925b706547d3969ecdcecf10c765acc5c2e940af5a832452
C3585 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\CLAIMS_PLAN_JOIN_29K.txt | 31f21b5d4184e9f70ce923b2d6ff6c9c190fba02395c1fa30f1cff9b0438e15a
C3586 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\gate_plan_join.txt | a83acb1d97408b7be73f3b75bba8ef607896294a0a5384a149b4e7f0cdcdfba1
C3587 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\join_2.txt | 34a5d557060da45e82e9fab12c9277b74812738835452c532a5c95ea34f61d1f
C3588 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\join_4.txt | 70c93e2777a1ca742f0f5d32c42fee40fcdac2fc916a43fc441dbf240c0bb53b
C3589 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\join_8.txt | 7b7c6388b62c0dc7fb8a052e0fe4cc6768b033ee661b98d9a32eb9a82c867cc4
C3590 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\join_base.txt | 7f3edfc9833fd9445729f9afb8e4b0f33eb251e2edc6915bb4307b506e5a3811
C3591 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\join_joined.txt | 6f9f502b33f44361a0b85f787bb4e6f764da080191c4465401c8b7d6b0d43030
C3592 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\session_join.json | 01cf2efe4043b78a8cbb8cd01b909b39e213a70da1a82aacdc82d646fe7f3030
C3593 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\audit_join.py | 79d2a7bb08875f6881b6b0d68b992be01317a42fde62ac5634f485bf0a79393b
C3594 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\audit_join.txt | d47f6a9004458fc15c4a6c2cfc6ecae81eec71c5bb6f05595d76f54790b9c8ed
C3595 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\premises_join.tsv | 7fa7e0b673cd7df4abe4f06141bd0246656e5d4d39e86614477009ed2be6648b
C4927 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_inner_k\doc_r2\HANDOFF_P12_INNER_PC_R2.md | 37fe3b946da1dc273295b46afb510de1fe4e01bd2e61e19b5d6654c69cba15aa
C4928 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_inner_k\doc_r2\CLAIMS_HANDOFF_P12_INNER_PC_R2.txt | 28c08fed7e17c2bfb742addebd1f619c06acc71311eaa377346e59e0f53178b1
C4934 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_band_k\NOTES.txt | 1f481640574b7532a52223828e30575a1ccc967d9418b154952e390dd918e322
```
