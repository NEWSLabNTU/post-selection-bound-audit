# P12　一般二维多臂下界部件验收计划　29D [C2970][C2971]

Tier 1 - 漏列、权重符号错或仅报迭代点都会损害下界证明。只在本机合成块上接线 [C181][C183][C2970]。
Action: none

## 1　第零步及边界 [C2900][C2901][C2902][C2966][C2967][C2970][C2971][C2973]

29D、29A 和已收共用交接相邻回执末行通过，填后绑定与实件一致。两技能、纪律和指定两页摘要相符。旧 account16.py 第 126–141 行的横向以外列为零，exact16.py 第 114–145 行是同轴求解。签字附页规定的逐轴省列在上游先定，本次不另判。旧三颗共用合成已收，未见与本单补一般平面下界的理由矛盾的证据 [C16][C17][C181][C183][C2916][C2966][C2970][C2973][C2975][C2977]。

## 2　冻结部件与独立预期 [C181][C183][C2978][C2979]

检查脚本 cl1329_keyan11/primary_29a/plane_29d/verify_plane.py，SHA-256 在每行的 C2979。受验件 plane_29d.py 为 C2978。原文性质在第十六版第 311–313 行。下表手算独立于程序。距离单位毫米，三十帧，每帧两轴先取长度。以根式为准，核对打印的手算近似用十亿分之一，原列等式、符号、方向球及限差用精确分数。签定缺口仍为千分之一。无随机抽种，无真实输入 [C181][C185][C187][C2975][C2977][C2978][C2979]。

|性质、脚本与摘要 [C2979]|须通过及依据 [C181]|只改单字段须失败或与正例有别 [C2979]|
|---|---|---|
|24 verify_plane.py [C2979]|末位差、三倍舍入、近和、二的负六百次幂四例，后半帧转九十度。用原存数可行权重逐帧精确抵消，点与界都为零。保留全部非重列，按幂缩放。另核相关块非负列激活、次数三比一、空块和超限重解 [C181][C2977][C2978]|只把末位差列换成首列，应拒 wrong-column。另以零权重点核首次超限和扣项为正，须换起点再解至限内 [C181][C2979]|
|25 verify_plane.py [C2979]|两折手例 B 为根号五，V 为根号五一半，对手为根号二，甲等于两笔之和。第一与第三列重样，交换列及整体转向不变。和列限非负时第二路仍得根号二，放开才为一 [C181][C2975][C2977]|只放开底的符号须拒 wrong-column，错题另算得一减根号五一半。只设底负权须拒 weights [C181][C2979]|
|26 verify_plane.py [C2979]|置 S 截为零，直接修正截取两窗横向二与零，V 与对手均为一，差零 [C181][C2975]|只删该直接修正列须拒 wrong-column，错题另算得根号二减一 [C181][C2979]|
|24 接入 verify_plane.py [C2979]|防三十帧错轴。29A 合成 AutoBot 两种信号同在，首颗两处可替换窗。人工五列，三路各取一，余取零。前半帧只剩纵向 375，后半帧只剩横向 125/2。残差逐帧垂直于每列，故上下界都为 875/4 [C2955][C2966][C2978][C2979]|只反转列的窗键序须拒 keys，避免拿同长数组当同窗 [C2979]|

## 3　核验范围及前提 [C2902][C2974][C2975][C2976][C2977][C2978][C2979]

四个消去见证逐列给定。末位差乘二的五十二次幂，三倍舍入差乘二的五十五次幂，近和差只在末帧留一位，微小列乘二的六百次幂。两折手算由第一窗横向二、第二窗横向零、共同纵向一和非负底推出，最优共同横向为一。以完全相同的平面旋转保持距离与列约束。拟合候选只用于另核拆账及重解，判界不使用浮点秩。首次验收待本文回执核准，原输出独占记 records/verify_plane.txt。前提与扫描随交接。不重跑原投影及学生验收，不作全表、真实拟合或原域演练 [C17][C181][C183][C2915][C2916][C2955][C2966][C2970][C2978][C2979]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 指定十六版与签字附页并用，有冲突依附页 [C181][C183][C2970]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主文与已签补充合用 [C2900][C2970]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 仅沿签定第九版 [C187][C2900]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C2900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C2901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2915 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\accept16.py | 2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484
C2916 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C2966 | sha | T5\cl1329_keyan11\primary_29a\shared\HANDOFF_SHARED_29A.md | ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033
C2967 | sha | T5\cl1329_keyan11\primary_29a\shared\CLAIMS_HANDOFF_SHARED_29A.txt | b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4
C2970 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8
C2971 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_FOLLOW_ON_29D.txt | 995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35
C2973 | sha | T5\cl1329_keyan11\primary_29d\records\zero_29d.txt | ff59a50015e1ed95e26efd33d7e102302649ca560a63f4b056970ddcb8ccb87c
C2974 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\contract_29d.py | 92d6d509064f27cdb877f7c5ca952a66adb60904dea9decc8e29c9cec9fa2b68
C2975 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\contract_29d.txt | 07c4b48718289c1e241f7f3e12985108677c9955f6d5b40c9b6b470d0f8e8fc2
C2976 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\routes_29d.py | bf41ba981c831bf960ccfb525e3a58f7d35f5d81457430a8fd38adc1c7f92b1e
C2977 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\routes_29d.txt | 79ec199cf5027abfa18500cd3dbd1723924fd4c215305db58b31159604cdbf12
C2978 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\plane_29d.py | 3bce433884b7d3a430fdf1c7c042ff41e1c9328d6a9ea6b6cd9e98e832248073
C2979 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\verify_plane.py | 5199be12938b34ec5972ea38475655795fb707d29ddddb2882a76a47cf8f2b63
```
