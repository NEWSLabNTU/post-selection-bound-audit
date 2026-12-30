# P12　平面多臂可行点与下界　29D 修正交接 [C2970][C2971][C2987][C2991]

Tier 1 - 首版曾在求逆矩阵行和时中断。另版按原范围只验收一次，保留错误和不够紧的下界 [C2984][C2987][C2991][C2992]。
Action: none

## 1　第零步、首错与版本 [C2900][C2901][C2902][C2966][C2967][C2970][C2971][C2973][C2986]

首轮与修正轮均先核 29D 旁证存在、末行通过、填后绑定和正文摘要。原 29A、已交共用目标、方法及附页、纪律及两技能和本次指定首件均与记录吻合。旧同轴程序只投影一轴，29A 已接三颗共用目标。首错与统筹给出的分母错误相符，无与上述补件理由相反的证据 [C2900][C2901][C2966][C2967][C2970][C2971][C2972][C2973][C2975][C2977][C2985][C2986]。

首轮 plane_29d/records/verify_plane.txt 第 17–29 行保留首次错误和退出 1。第 109 行误把逆矩阵的整行元组传给绝对值函数。原稿只作首错证据。依据本会话修正令，先写 records/decision_fix.txt。plane_29d_r2 下的程序和验收脚本取代 plane_29d 下两件同名脚本，限本次小例。原计划和回执继续有效 [C2978][C2979][C2981][C2982][C2984][C2986][C2987][C2988][C2989]。

差异见 records/verify_patch.txt。程序共 276 行，仅第 109 行分母改取逆矩阵各行绝对值和的最大值。验收脚本共 192 行，仅第 23 行的受验路径及摘要改变。对批准替换以外的字节逐一核同。原 e、严格条件、输入、期望、限差和各项检查未改。首轮保留，另版实退 0，前后摘要一致 [C2984][C2987][C2988][C2989][C2990][C2991][C2992][C2997]。

## 2　实接位置及舍入范围 [C16][C17][C181][C183][C185][C187][C2916][C2924][C2955][C2975][C2977][C2988]

调用环境沿旧 exact16.py 与共用投影。plane_29d.py 第 92 行 from_29a 从已核的合成颗取可替换窗，核窗键、折及锚顺序与目标减校准。第 81 行 deployed 依次放入 CG 两轴、N6、底和底加本窗的直接修正截，前三列权重正负均可，后两列非负。各窗三十帧两坐标，不把两轴当两个观测。这里只接出过手块，状态、组和列须由上游确定。第 60 行 block 只去全零和逐位重样，重样先留自由列，按二的幂缩放。复用旧二进制缩放、分数点积、矩阵乘法与求逆，不调旧同轴求解器 [C16][C17][C181][C183][C2916][C2924][C2955][C2975][C2977][C2988]。

第 197 行 propose 在小块内用平滑长度迭代加权最小二乘，枚举非负列取零的组合，只给候选。第 155 行 certify 以提交的有限双精度坐标、位移和候选权重对应的精确分数核原误差，含权重符号和每帧方向长度。计数沿每窗重复到所有帧，正质量归一为 p。零次帧不贡献，空块另标。第 25 行取正的二次幂 s，以整数平方根夹住 s²x 的平方根，除回 s。根号完全平方时两端相同，否则两端相差 1/s。长度向上夹，方向用残差除以上夹长度，零残差方向取零。故方向在单位球内。分数内积和乘回矩阵的舍入余量为零，浮点显示值不参加证明 [C181][C2916][C2977][C2988]。

- 第一条路。令 X 为缩放列，G 为按 p 加权的列内积矩阵。取 R 为其逆，按最大行绝对和算 e＝‖I−RG‖，只在 e 严格小于二分之一时用 λ＝(1−e)/‖R‖。由逆矩阵范数上界与对称性，λ 不超过最小特征值。最优误差不高于不动的 U，故平均位移至多 2U。每帧位移长度乘其质量均不超过 2U，所以加权平方和至多 (2U)²/p_min。每个缩放系数的上限可取 2U 除以 √(λ p_min)，分子用上夹，分母用下夹。由方向与目标内积减去上限乘列内积罚项之和，自由列扣绝对值，非负列扣正部。最后与零取大 [C181][C2977][C2988]。
- 第二条路。奇异时按原质量精确投影到自由列的正交补，非负列中仍有正内积的加入方程再解。独立基只供解方程，所有原列逐一验回。修正长度用未归一次数加权平方和的根上夹，每个正质量帧的修正长度都不超过它。整体除以一加该值，保持内积约束与单位球条件。用这一方向的目标内积与零取大。第 256 行 fit 分存最低可行误差上夹和最高已证下界，缺口超千分之一毫米则另一起点再解，仍超限记 open。第 264 行 ledger 只作手例拆账，浮点差不用于判正 [C181][C2977][C2988][C2989]。

## 3　沿原验收计划的实际结果 [C2981][C2982][C2983][C2989][C2992][C2997]

原 PLAN_PLANE_29D.md 已逐行固定性质、正反例及独立预期，另版以 C2989 的绑定执行。原输出 records/verify_plane_r2.txt 有 15 条证明记录，含错题对照、修正示范及重解，另有 5 个预期拒绝。下列行号均指该原输出 [C2981][C2982][C2983][C2989][C2991][C2992][C2997]。

|项目 [C181][C2981]|可行点与已证界 [C2992]|覆盖限度 [C2988][C2989]|
|---|---|---|
|24　第 18–58 行 [C2992]|末位差、三倍舍入、近和及极小列四个转向例，上界、下界和缺口均为零。篡改末位差列被拒 [C2992]|消去权重由手算给定，未声称迭代能自行找到这些权重 [C2981][C2989]|
|25　第 60–133 行 [C2992]|手例两笔相加等于甲。重复列调序与转向仍夹住根号二。相关和列限非负时夹住根号二，改自由后为一。错误放开底、输入负权均被拒 [C2992]|根号二的上下夹显示相同，精确缺口非零且低于原限。相关列走第二路 [C2989][C2992]|
|24　第 134–141 行 [C2992]|次数三比一的非最优点触发非负列加入，原列约束成立。另一个零权重起点确有扣项，换起点一次后缺口在限内。空块单列 [C2992]|第 134 行只验修正方向。该点与界之差超过一毫米，不能列为求解达标，也不能用第 140 行另一题的重解替代 [C2981][C2989][C2992]|
|26　第 142–165 行 [C2992]|S 截置零，对手误差与 V 均为一，差零。漏直接修正列被拒，错题另算多出根号二减一 [C2992]|保留完整列与错题各自的点和界 [C2989][C2992]|
|29A 接入　第 166–178 行 [C2992]|合成首颗两窗五列，帧中转向，原列、残差与独立数组相符。上下界同为 875/4，缺口零，逆窗序被拒 [C2955][C2989][C2992]|只接人工列，不从真实误差或标签反推列 [C2966][C2989]|

**未覆盖。** 本件未复跑三颗共用目标旧验收。未对真实拟合、所有训练组合、按折并列选择、逐块省轴、全部抽次与两路都不成时的外层记零、继承及计数做全链认证。一般小块候选可留下大缺口，不能从点值直接判正。原域仍须另批并逐格核源。未接站、未读真实研究件，未启动其他线 [C181][C183][C185][C187][C2915][C2966][C2970][C2988][C2989][C2992][C2997]。

## 4　前提底单与破坏性命令扫描 [C2902][C2994][C2995][C2996][C2997]

原样附 records/session_29d.json 和 records/audit_29d.txt。Codex 本岗两轮至取页点共 41 条命令、14 个文件新增事件，逐项前提、支撑节号、背景与工具见底单。仅命中首轮验收退出 1。命令扫描未命中破坏性命令和直连，文件事件均为记录内新增。无服务器命令、SSH 行段或本次应有而缺的指定文件 [C2984][C2994][C2995][C2996][C2997]。

**位置单列。** 读到派单要求在 primary_29a 内另设子目录前，我将首轮第零步脚本和输出写在本岗并列的 primary_29d 下。该两件留在原处，首轮其余件在 primary_29a/plane_29d，本次修正件在 primary_29a/plane_29d_r2。未移动、覆盖旧件 [C2970][C2972][C2973][C2974][C2976][C2980][C2985][C2987][C2995][C2997]。

取页后补记 pages_29d.js 的后摘要与回读、底单保存、audit_29d.py 和原输出、本文及文证工具 gate_k.py、相邻回执与 records/gate_end_29d.txt。未覆盖 V8 编辑、解释器和原生库隐式加载、系统其他进程，未核实物不推断缺失 [C2993][C2994][C2995][C2996][C2997]。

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
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C2966 | sha | T5\cl1329_keyan11\primary_29a\shared\HANDOFF_SHARED_29A.md | ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033
C2967 | sha | T5\cl1329_keyan11\primary_29a\shared\CLAIMS_HANDOFF_SHARED_29A.txt | b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4
C2970 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8
C2971 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_FOLLOW_ON_29D.txt | 995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35
C2972 | sha | T5\cl1329_keyan11\primary_29d\zero_29d.py | 27e14924818e97d9513a9f98b808566f8f9943be7ea16d3db9e9003692c75407
C2973 | sha | T5\cl1329_keyan11\primary_29d\records\zero_29d.txt | ff59a50015e1ed95e26efd33d7e102302649ca560a63f4b056970ddcb8ccb87c
C2974 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\contract_29d.py | 92d6d509064f27cdb877f7c5ca952a66adb60904dea9decc8e29c9cec9fa2b68
C2975 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\contract_29d.txt | 07c4b48718289c1e241f7f3e12985108677c9955f6d5b40c9b6b470d0f8e8fc2
C2976 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\routes_29d.py | bf41ba981c831bf960ccfb525e3a58f7d35f5d81457430a8fd38adc1c7f92b1e
C2977 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\routes_29d.txt | 79ec199cf5027abfa18500cd3dbd1723924fd4c215305db58b31159604cdbf12
C2978 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\plane_29d.py | 3bce433884b7d3a430fdf1c7c042ff41e1c9328d6a9ea6b6cd9e98e832248073
C2979 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\verify_plane.py | 5199be12938b34ec5972ea38475655795fb707d29ddddb2882a76a47cf8f2b63
C2980 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C2981 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\PLAN_PLANE_29D.md | 7933cc857a4b08f952a793cfec473ec5f9e11b4f05cb725f25ac13287e36e6ae
C2982 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\CLAIMS_PLAN_PLANE_29D.txt | 8af43d9937be829b1933db17c47fb8948446d7514626e99e514dbc044b5add8e
C2983 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\gate_plan_29d.txt | 83a4ce7bd939177d69839ad3d928fb92d5ac471bb6069307ac000f50014b4fec
C2984 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\verify_plane.txt | 717ecc9bf3f031aa91b9ae1056eeb4e84672ce88be7804df8cfa0269f5c0d93e
C2985 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\zero_fix.py | 5194a7510d77238cf7e9142e71762f7b762424a74c234f06dfff490f3393e038
C2986 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\records\zero_fix.txt | f92c26170e064351aa7490221eecc32cdce3587d79a30dabcece938daa89f2ca
C2987 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\records\decision_fix.txt | 835974dd15a03d2f0685224df6a0cc66e33d00d636b09d5316cff8d01432a0fb
C2988 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C2989 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\verify_plane.py | 18e79040b0e0cf681757168ac5e238e1c1458780637a7f187c8ca6d5526c34b0
C2990 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\verify_patch.py | cb6c534eabfdeb5b0dd1aa92995cd8cf654c0c2662570d25fdb5b31353095f86
C2991 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\records\verify_patch.txt | e597c770e7e00a62208fd8e84e8812a23750dabe83778bfc59530b1937205b96
C2992 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\records\verify_plane_r2.txt | 7d900c2dc76a81e6c16a26d277cc09abda9a732c2d6e94a5b71791611d8556ef
C2993 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C2994 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\pages_29d.js | b638b62b67040d62170ba3dcbd83098105bfd6d196bb1f783f67bbb4724ba0e4
C2995 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\records\session_29d.json | 3b8ea2138d7d7eefb8483db2ea77954baa9b0571f48d70fb8e32310073d81f2f
C2996 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\audit_29d.py | 52ed693aec268b18fc464d553912b0cb9faf938705aebf1ba39ad7f291da44ab
C2997 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\records\audit_29d.txt | bab8368b273e00633109c4882f1b89283651e364e22257130fe62a13651244d2
```
