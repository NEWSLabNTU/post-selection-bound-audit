# 乙　28E　四格模拟诊断的条件登记增页 [C616][C680][C681]

Tier 1 - 若三颗目标不同，或直接平均比值，就会把生成及分母差异带入诊断。随原域同一次模拟核共同目标和归约次序 [C574][C616][C680]。
Action: none

## 0　登记范围与第零步 [C27][C680][C681][C682][C683][C684]

与 CONDITIONAL_REGISTER_28D.md 合读，补主视图、三颗共用和逐颗并列，不取代其余条件。新旧派单、相邻回执及原答已核，原先写入错误按恢复单另留。就本次点名的文本，未见与此增页相反的已锁生成要求。原域真实生成器和输入身份不在本次核实范围。发现实质冲突报统筹转科学裁定，保留原规则。缺证一格不影响其他已具备条件的格 [C40][C41][C42][C43][C44][C574][C575][C616][C617][C675][C676][C685]。

## 1　信号来源与原域条件 [C185][C616][C680][C681]

仅限各格另批的同轮原域模拟。签字附页与补充 03 第十六版并用，冲突以附页为准。原正控、判读及三颗原锚不变。MTR 独立。无需为本登记另起模拟、训练、读数或重抽 [C181][C183][C187][C188][C572][C574][C675][C680]。

|WOMD 格 [C616]|生成信号所用主视图 [C680][C681]|本次未核的前件 [C616]|
|---|---|---|
|AutoBot [C616]|本格正式 F0 [C680]|主视图具体绑定、同轮入口与批准 [C681]|
|Wayformer [C616]|本格正式 F0 [C680]|主视图具体绑定、同轮入口与批准 [C681]|
|DenseTNT [C616]|F0-29 [C680]|该版本实际交接、同轮入口与批准 [C681]|
|NDPNet [C616]|F0-29 [C680]|该版本实际交接、同轮入口与批准 [C681]|

同格、同世界、同窗只认一份共同模拟目标和原锚，三颗共享，不逐颗另造，不跨世界挪用。按原四种世界分别处理空白、仅不换对象修正信号、仅位移信号、两者都有。保留当次模拟先验与示范、原排折、外折切点和原学生正控。沿实际可换支持保留关窗及无供窗，最低三层和其余七层分开。不得挪用甲的分档、实物示范或人工正控缓存 [C185][C187][C574][C616][C680]。

## 2　逐颗与合并并列 [C572][C616][C680][C681]

每格、每世界、每速度组分别列三颗各自结果和合并结果。下式 E 在单颗列按该颗原支持归约，在合并列先核同景三颗支持与分组一致，再在景内三颗等权，最后按景归约。每个分子分母分别走这一顺序。不能平均逐窗比或逐颗比，不能用部分颗的交集改权。支持错位单列，空组未定义 [C185][C187][C574][C616][C680]。

沿原定义，s 为 S 实际执行位移，p 为该颗学生的折外位移。B、V、J 分别是底、底加本窗、底加学生的折外误差，沿原配权与继承。F 沿 V 的同一配方和权重，只把 S 换成该学生位移，不再过门。误差用前三十帧平均平面误差，单位毫米 [C181][C183][C187][C616][C680]。

|四项 [C616][C680]|每一列分别计算 [C574][C681]|
|---|---|
|模仿降幅 [C187][C616]|M0＝E[坐标均值(s²)]，Mp＝E[坐标均值((s−p)²)]。报 1−Mp/M0，M0 非正只令本项无定义 [C680]|
|恢复比 [C616]|甲＝E[B−V]，戊＝E[B−J]。报戊/甲，甲非正只令本项无定义 [C680]|
|丁 [C616]|E[J−V]，同支持下核甲−戊。比值无定义仍保留此项 [C680]|
|同权重 F−V [C616]|E[F−V]，同支持下核丁＝E[J−F]＋E[F−V]。比值无定义仍保留此项 [C680]|

## 3　前提、验收与扫描 [C43][C48][C1800]

同次六项、共同目标和原锚、原折和组属、格内三颗完整支持、实际配权及出域手续均由各格原岗核，缺则列缺。四数只作描述，不设新门或扣真实差额。仅为条件清单，无乙实验、样本或程序验收。本轮前提与扫描附 28E 交接 [C616][C617][C675][C680][C681][C683]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原主文与本单指定补件合用 [C185][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 沿本单指定第九版 [C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 指定签字附页优先 [C181][C183]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_28e.json | ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12
C681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C682 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C683 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_RESUME_PC_WRITER_28E.md | 5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b
C684 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt | 5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54
C685 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/pc_writer_stop_28e.json | 44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C40 | sha | T5\cl1329_keyan11\range_a04_28e\start_e.py | 0adf3a33638268b590833e62ba32e4fbe5f6d65a01fd85369692c83d7b683658
C41 | sha | T5\cl1329_keyan11\range_a04_28e\records\start_e.txt | ac5c3e8c83a5c796c2f12b0ed342094292005045e2804db350581f3c063a4783
C42 | sha | T5\cl1329_keyan11\range_a04_28e\sources_e.py | d3dbc2ececda4404bd7e83b1e78dd05a96a6a16cd55640b13b8875719be9416b
C43 | sha | T5\cl1329_keyan11\range_a04_28e\records\sources_e.txt | 53f5740237b519d2f2d6a1e78a2a171ef2ff632b09e4bb9602dfdc5d8d5b3ded
C44 | sha | T5\cl1329_keyan11\range_a04_28e\records\writer_change_e.txt | f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb
C48 | sha | T5\cl1329_keyan11\range_a04_28e\gate_e.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C188 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_r16_decisions_28.json | bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C575 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C616 | sha | T5\cl1329_keyan11\range_a04_28d\CONDITIONAL_REGISTER_28D.md | 2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819
C617 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_CONDITIONAL_REGISTER_28D.txt | b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb
C675 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C676 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
```
