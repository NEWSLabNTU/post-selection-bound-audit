# CL1304 · 论文主句与 AutoBot 正文替换稿 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 01:35 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]


## 研究范围 [C001][C005]

在固定输入对象预算下，轨迹预测的事后最优对象选择上界，在多大程度上反映了决策时真正可以利用的选择机会？本文面向五种预测模型，系统审计事后收益的场景特异性、同等信息条件下输出修正能够取得的收益，以及实际改变输入对象所能提供的额外价值。[C001]

第一问并列事后上界、供体安慰剂与投影和符号。第二问分开校准相对原生与 N6 相对校准。第三问先看 S 相对 N6，再用出手窗和动作参照定位差别，并在允许处考察多对象。TABLE 保留十格，五个 WOMD、前三个 nuPlan 为当前八格。其余两格可选，未获得的数值留空，不要求跨架构同方向。[C001][C005][C006]

## 正文表　AutoBot，三系统共同支持上的 Top-1 ADE 降幅（mm） [C006][C007]

|评估域|校准−原生 c|N6−校准 y|S−N6 x|N6−原生|S−原生|不换对象占总收益|方向修正占校准后收益|
|---|---:|---:|---:|---:|---:|---:|---:|
|WOMD|6.536|15.406|1.209|21.942|23.151|94.78%|92.73% [C008][C009][C006]|
|nuPlan 留出|14.264|2.530|3.794|16.794|20.588|81.57%|40.00% [C010][C011][C009][C006]|

A−B 表示 B 的误差减 A 的误差。末两列分别为 (c+y)/(c+y+x) 与 y/(y+x)，仅对未舍入点值算术分解，不作因果分摊。AutoBot 在两个评估域均能通过保留原对象、先校准再修正输出，得到相对原生总收益的八成以上。以校准为起点，方向修正的占比在两域分别为92.73%和40.00%。跨域差异未作显著性检验。[C012][C006][C013][C001]

WOMD 以三颗共同5,858场景先在场景内合颗再等权；C 是评估场景嵌套五折的 C-eval，描述带 [5.254,7.821]。另列 W3 的训练校正6.821，不能代入 c。W4 为15.406，95%带约 [13.007,17.788]；W2 为1.209，95%带约 [−0.573,3.070]，含零，上端低于 Δ_W≈3.789，按原规则丁。[C014][C008][C007][C013][C015]

nuPlan 留出每颗4,817窗，其中4,081可替换，按原窗内观测、录制及243车日层级等权合并。C 是开发40日选五折参数并全开发重拟的 C-med，P10 速度层逐坐标中位数，缺层回退 P3。两边都要先拟合先验；N6 用 F0 岭预测残差与主轴投影，α、κ、τ 控制拟合、步长和出手，S 有自己的 α、λ、τ，对全菜单合法替换打分，过门才用首个最高，未出手保留校准。相同决策信息下，S 另付候选预测查询成本。开发上 N6 是六选一，披露选优。[C016][C013][C017][C015]

## 选窗、选动作与修正输出 [C017][C010][C016]

下表总体点值和两带来自原正式汇总。端点向外保留三位，CONTROL 同列逐系统及未舍入值。日带与双向聚类带均为名义 98.75%，对这些对比未经验证，正式总体推断关闭。[C012][C018][C016][C010]

|留出问题|对照及干预|点 mm|日带|聚类带|
|---|---|---:|---|---|
|难度挑窗是否足够|S−W-S 系统内干预次数相同|1.989|[0.955,3.023]|[0.803,3.175] [C018]|
|录制内匹配开窗率|S−W-S 每段录制同数|1.608|[0.693,2.523]|[0.547,2.669] [C018]|
|同一批出手窗里选了什么|S−A-S 全部合法替换精确等概率平均|7.076|[4.776,9.376]|[3.918,10.234] [C018]|
|同信息修正能否替代|S−N6 关键次要|3.794|[1.981,5.608]|[1.755,5.834] [C018]|

W-S 在去门后有合法动作且难度有限的候选中依 P_diff 选窗，保留 S 在这些窗的动作规则。A-S 固定 S 的实际出手窗口、以全部合法动作精确平均替代选择，其余窗增量为零。+7.076 是原总体权重下的差，支持换哪些对象在这些窗中有价值，非出手子集条件均值，也不代表达到事后最优。W 与 A 两类参照均在看过开发收益后设计，只作次要描述，不把三个差相加，不自行移植至其他模型。[C016][C017][C010][C001]

**替换 CL1303 总报第27行**　AutoBot nuPlan 留出 S−N6 点值 3.794 mm，超过操作性参照 Δ＝3.185 mm。两带都高于零且均包含 Δ。三系统点值分别约5.001、4.545、1.837，08 两带含零。点值与带的位置同时保留；无总体推断或跨架构结论。[C019][C001][C016][C017][C018]

**版本与数值环境**　ENV 第10行已更正。WW09:2、10、18 及 WW10:12 证明 AutoBot WOMD 原 F 在241 GPU0、0、1，highest、窗内128及实际尾批。原 Torch 未查到。R/V 在 GPU1、0、0 使用其自身的 Torch 2.11.0+cu128。R 前向最大单分量差约0.294、0.114、0.130 mm，首选均无变化；V 逐颗原对照相同。AB_WOMD_ARMS 分列，峰值不能替代动作均值或收益误差。其余模型仍须逐臂实证。[C020][C021][C022][C023][C024][C025][C026]

多对象 WOMD 已结项且未定。S_k−N6 为主，S_k−S 是见两域单对象结果后的描述增量，不能单独触发或否决扩模型。探索 A 间接支持未定，B 证据不足独立未定。大位移与大收益、净贡献与正收益集中、登记平均与个体典型表现分开。两项仅在获准正式汇总出现时随附更新，不追加任务或验收条件。[C001][C019]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

AA00 [C001]　H91 [C002]　H92 [C003]　AA05 [C004]　WW00 [C005]　PP02 [C006]　S03 [C007]　I17 [C008]　S02 [C009]　I20 [C010]　I26 [C011]　PP01 [C012]　S06 [C013]　I16 [C014]　D06 [C015]　A42 [C016]　I19 [C017]　PP03 [C018]　AA01 [C019]　I45 [C020]　PP04 [C021]　PP05 [C022]　WW09 [C023]　WW10 [C024]　MM09 [C025]　N25 [C026]

```claims
C001 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\REGISTER_CL1304.tsv | f7d6950ccdedc9b3584db2d0e480900b40c46009444c94921f68a35daa687795
C005 | sha | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 35d7e357d0a7239689e0838ee5ecfb80b34691f780f26e99bd196fe51e07ea0e
C006 | sha | T5\cl1304_keyan10_execution\paper\TABLE.tsv | bdd6db685fbab6e4afaa755e3f0b73c63cbe5f361b32f83531101451c25299e3
C007 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C008 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C009 | sha | T5\cl1303_keyan10_mainlines\paper\BOTH.tsv | 881e022f5ba664bec7ef0ea352c4ad14b5f31449bd9979cb08b0d311fb2235ae
C010 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C011 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91
C012 | sha | T5\cl1304_keyan10_execution\work\paper4.py | 9207300975985305a9ca2d63614b8b6a89cdeb9f6f921cf144e0c1c68582afb1
C013 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C014 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\REPORT_CL989.md | bc7af27568c20dfe715a87a1c633373369dac90bfbbf04b51fe87c5a652d55a9
C015 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C016 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C017 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C018 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C019 | sha | T5\cl1303_keyan10_mainlines\SUMMARY_CL1303.md | a2d4f5b127a5a6063ceeb2b24fc033fdf4cfc5014b290be01c2bed2c7f3fa1c0
C020 | sha | T5\cl1303_keyan10_mainlines\ENV_CL1303.tsv | 2ef3af50ff5dc5187ce030307deb98377940ef30a4ce14819433a5794f2dfcd5
C021 | sha | T5\cl1304_keyan10_execution\paper\ENV.tsv | 2f3153fa93d59dc8beba211d1852e0bf30fadbba587fb83bc6e498976a6724a8
C022 | sha | T5\cl1304_keyan10_execution\paper\AB_WOMD_ARMS.tsv | 4b31f8b2939c760653262a147788c786c30e8f3187a04e9a6ef951c8231c6acd
C023 | sha | T5\cl1280_environment_evidence\PROCESS_CL1280.tsv | 08953f1b63557436d360d29f46b5ac6a91a17b732473ec1d26c3dffcf36d9932
C024 | sha | T5\cl1280_environment_evidence\REVIEW_CL1280_PROCESSES.md | f036306a3a461f35046cc99105068d2ffe3742e5d15e11aca6b00af27be7cbd8
C025 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C026 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
```
