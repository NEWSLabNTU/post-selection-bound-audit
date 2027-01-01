# AutoBot WOMD 训练缺口复验与三格补表回单
Tier 1 - 判错会把未验的程序当成可读版本。保留失败记录、源码和同样本对照，可在替身上复核。
Action: none

台北 2027 年 1 月 1 日。仅记录观察和候选修复。未改变实发程序、已签门槛、在跑的 NDPNet 或任何真实读取权限。〔[C01] 第三至六节 [N01]〕

## 先给结论

**属于下界计算和数值核验问题。** 两种机制都能使好解被拒。实际一次事故的触发折和原因尚没有足够记录。不能依据合成例认定它必为误拒。原实发训练、候选验证门槛均为 0.001 mm。甲至戊已在合成数据或指定失败注入上通过。己已起跑，须等真实退出和 60 折结果。Claude 对话审数学与六项，Claude Code 审入口。两份复核都拿到之前不提重读。〔[C01][C02][C03][C04][C05][C06][C07]〕

## 第三节逐项

| 项 | 证据 | 判读 |
|---|---|---|
| 甲 | 一维嵌入 30 帧，权重 2 及求解器返回的 1.999999999999926 通过，1.9 拒绝。 | 过 |
| 乙 | 同五个种子，原版两组各有失败，三组也一并检查。新旧拟合权重和预测各数组字节相同。 | 五例过 |
| 丙 | 1.9 的真实超额约 0.033333 mm，原阈值拒绝。只在隔离进程临时改到 1 mm 则通过。 | 正反均过 |
| 丁 | 60 份造数乘五臂，含重复列。300 次下界均未超过本点，亦未超过精修可行点加 0.000001 mm。相同 3-4-5 反例在内存移除方向限长后给出 25，原最优为 5，程序因次序错误拒绝。 | 正反均过 |
| 戊 | 原入口的错误流保留，普通异常不保留参数。候选把失败臂的种子、折、分组、臂、收紧前后两端、严格更优或尚未证明，写入同一私有错误流。已在隔离环境调用实际失败函数检验两类。 | 函数级通过，整条接线待 Claude Code 复核 |
| 己 | 第 13529 号 22:10:13 确认起跑。原无标签替身读入，5,867 项预筛，5,858 窗，四世界、三颗、五折、两种分组、五臂。363 mm 只用公开量级及独立造数定标。比较每次求解返回值及实际输出，不走无关重抽。 | 在跑，启动回执的 0 不代表计算通过 |

〔[C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]〕

| 种子 | 原两分组最差上端，mm | 候选两分组最差上端，mm | 候选三分组最差上端，mm |
|---|---:|---:|---:|
| 24 | 0.002074 | 0.000837 | 0.000818 |
| 27 | 0.001268 | 0.000447 | 0.000643 |
| 100 | 0.002242 | 0.000655 | 0.000662 |
| 103 | 0.001782 | 0.000925 | 0.000785 |
| 212 | 0.089516 | 0.000294 | 0.000920 |

〔[C05] 第 13528 号。行内是各臂最差上端，前后未必同一臂。与请求件的末位略有差别，表内只用 NODE_A 同环境配对结果。〕

## 为什么能收紧，又不会偷换权重

对目标 u、训练列 X 和任意非负权重 w，逐帧方向 z 满足长度不超过 1，且每一列与 z 的加权内积非正时，有

\[
 L(w)=E\lVert u-Xw\rVert\;\geq\; E\langle z,u-Xw\rangle\;\geq\; E\langle z,u\rangle.
\]

因此可在原权重之外另找方向。候选对未证过的臂求平滑方向并精修，向单位圆内取整，原列上精确投影，重新查长度和内积。只在严格提高下界时替换证明。用于判断“确有更优”的另一个可行权重只产生一个保守的目标差，既不替代原权重也不参与评分。若仍未证过，继续停。随机测试不能证明全称命题，保证来自上述不等式与逐项核验。〔[C02][C03][C07][N02]〕

原候选在五个样本均失败。只加精修仍五例失败。归一化用浮点除法后，即使再向零取整，仍可能有个别向量略长于 1。旧候选遇到一帧就弃用整个备用证明。第五版逐帧以整数平方根收回越界分量，再作精确投影，既不把超长向量当合法，也不让一个舍入问题丢掉整块。第 13528 号原始输出的整数平方根计数也含原算法调用，不能读成修复帧数。〔[C02][C05][C15][C16][N02]〕

复核只用第五版文件 AB_TRAINING_PROOF_r5.patch、check_ab_synthetic_r5.py、EXPECTED_AB_r5.txt、AB_TRAINING_GAP_SYNTHETIC_EVIDENCE_r5.txt。早先 r2 是原始查因材料。第五版针对实际 evo20_r5 入口，连同入口和内部相互引用更新。部署清单与批准不由补丁替代。〔[C02][C03][C04][C17]〕

## 第五节只读回报

- AutoBot 从 15:42:10 到 19:30:41，按起跑回执计 3 小时 48 分 31 秒。退出 1，停在 packet_fields_j.py 原第 480 行。没有写出正式汇总。〔[C18][C19][C20][C21]〕
- 错误流丢弃与否。AutoBot 没有。Wayformer 有。DenseTNT 业务子进程及工人有。NDPNet 主进程没有，六个工人有。〔[C12][C22][C23][C24][C25][N03]〕
- NDPNet 按原岗核过的实际发出清单第 47、64、44 行，依次为 training_j.py、plane_29d.py、packet_fields_j.py。摘要见 [C25]。与 AutoBot 的三个文件版本相同，风险相同，不能由此判断此次失败。未接触运行中进程。〔[N03]〕

## 第四及第六节

原查因三件、私有总表 r7_11、AutoBot 和 NDPNet 拆分表六件的私件目录与 SHA-256 均已回核。MTR WOMD 新读数仍只交负责人。〔[N04]〕

| 格 | 第一份表的回执时间 | 本次补表 | 结果 |
|---|---|---|---|
| MTR WOMD | 19:24:42 | 21:51:42、21:54:22 | 结构与命中、六项参照差均已封在原账户 |
| AutoBot WOMD | 19:36:59 | 21:55:03 | 完成，第一份为回执退出时刻 |
| NDPNet WOMD | 20:03:49 | 21:54:17 | 完成 |

各格沿原场景抽样与配对。补的是既有评分描述行，不能当成机制第二次读取出数。〔[C26][C27][C28][C29][C30][C31][C32][C33][C34][N03]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\REQUEST_CODEX_TRAINING_GAP_AND_WOMD_ROWS_20270101.md | f037a778c8a3139d05dee4e79f50972b59ad77d2b9c82ddbc1411433f761ee45
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AB_TRAINING_PROOF_r5.patch | f2c39c06f7c957d74cd48da53370186fb61d9abf37b83f2469c5ea81c0f23e2e
C03 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\check_ab_synthetic_r5.py | 198b99c4868fab1ffceeba68128109e9f282349473a781953fb7dcf9152cc073
C04 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\EXPECTED_AB_r5.txt | bea242e2c298140d5a5c46e013faf2fba6e30f952026ed38f4daca9e79cd8674
C05 | sha | WITHHELD_INPUTS/record_023 | de301a931e322867951528dc6717fff36a3508e42591b3a4a40930c9d985d112
C06 | sha | WITHHELD_INPUTS/record_024 | f589cbd2e1c40df6d57b1258265ba7c1db86a1e385461e8e7a716570b54e06ae
C07 | sha | WITHHELD_INPUTS/record_025 | 3363e4aa502707f090b3457f2894554b0eb17b8a6413ce875f1084cf2f60e4a3
C08 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\D_UNCAPPED_r5.py | eafbe30d289eead0f303c5c48f8221ba35010c0634570ad57e08208ac75fa22f
C09 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\D_UNCAPPED_EXPECTED_r5.txt | 5b95d1976a6d638e1aae63ba2e636c839bdd2065d6b6c726618dadd52cc0b233
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\acceptance_ji\check_ji.py | 2276a8b9287c9b1dc1c69b7e2fa0cb074cb89b41fbb49eaed4759aab7ae434e7
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\acceptance_ji\expect_ji.json | 64207610d826fd42fb38c1b9f4c3b3ef0c6f454859d77690bf9e85b8f026450d
C12 | sha | WITHHELD_INPUTS/record_026 | caf95908fd1779c29b0c07fd14cd369290edae46a3e8bd40bb60f21a48d76862
C13 | sha | WITHHELD_INPUTS/record_027 | daabcdfe2532a1843caa9328c0dd05951a4e4cceb7e1fbbac26d3c55d02ac02c
C14 | sha | WITHHELD_INPUTS/record_028 | e805e6d13c870d666dec2190178521121f376e74c533e98e9747770899e3d138
C15 | sha | WITHHELD_INPUTS/record_029 | b31fbbfdc3cf2001b28d0a079f48e70630d86d858511a5bf5c424da90f15dbd9
C16 | sha | WITHHELD_INPUTS/record_030 | 051b4ff4bf143e75c0c0c91fe0ad8f8cb71641a5c30113e812412d58b1dc4d88
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AB_TRAINING_GAP_SYNTHETIC_EVIDENCE_r5.txt | 89f156a71fc4d31b4b5620f1a2c5a7eabaaf99c27470aef68c3c9ddfc627ddbf
C18 | sha | WITHHELD_INPUTS/record_031 | b52aefe4580d766c3f6be759632318e28f295958d9e70cf441e9f53d1f81ee03
C19 | sha | WITHHELD_INPUTS/record_032 | 5307d5d34257676ca9976cf0390cff0e2f293bce814026e04d1ef890736706e3
C20 | sha | WITHHELD_INPUTS/record_016 | bc2582991a7e61aa51b3dd8b9e13a5dd12bc5ed388c3b63e97b91461c0cde73e
C21 | sha | WITHHELD_INPUTS/record_033 | fdf311b8961bb40c25fd65a0d5eca7a35615cbcf594dfa0e8d5bdf371f35cefa
C22 | sha | T5\cl_mainline_second_use_20261226\p12_walk_20270101\WALK_WAYFORMER_WOMD_P12_20270101.md | dda3b226f7b92a5cc44b6923a2311e6cd542fb392d96589b6f9f9e5080f73f22
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\issue_f029\t5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 457dc7fb5bcce27b83f3b8218720f73d8ceb25aa5b8140b74c0959f5ba6b5ce8
C24 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\rev\owner_bridge.py | 3435b476b6607dc43505a89548f99ff3d6a03efe4afc291025178403dcdf984c
C25 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\SOFTWARE.tsv | 64ba0a32ac248f14b0b92d84d3d31444652e6e68bf9b7130a131154c8f620c29
C26 | sha | WITHHELD_INPUTS/record_034 | 975222e6108936356c6c4bd9562761aacee50918aef9ca06de2d3c3d49cb8421
C27 | sha | WITHHELD_INPUTS/record_035 | b6808f91b1af448ec7e556c83e040a4193935cd1571633d872e51b51f25354fe
C28 | sha | WITHHELD_INPUTS/record_010 | fdfbf69363ce57ef0950c47283e6c0bcb6cde1ba4be22eddbccb5af4be8e2859
C29 | sha | WITHHELD_INPUTS/record_036 | 514a426ccb04d502ba37328d7c1b0330ded45ff6cfb27dc1a78c7270d20fa8f4
C30 | sha | WITHHELD_INPUTS/record_037 | cd6eb89101cd5e5dd87e486c1c1559482acb369f10f2d7efff9b4d535463b71b
C31 | sha | WITHHELD_INPUTS/record_038 | 971022d5e3627e7dcf6aa1a6aa8f9875043bdc23e3eb33a1bdedcaf3b4d42bf2
C32 | sha | WITHHELD_INPUTS/record_039 | 8560aac3f36d449b60ff75963bfb21e459f1fb445d8666a5b6fa909f25ab2d6b
C33 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\choice_pair_0101\AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md | ab2e3230a1c1d4d2f3c28ef6d2b8a05d944ca93f169578c387f612286f847eb6
C34 | sha | WITHHELD_INPUTS/record_040 | c4a1ed029c27d6aa72a70f6ae139f66517ea1bdcb9e7285aa44943c875dd2d4f
N01 | nocode | 负责人本轮授权为原请求件第三至六节。本文仅汇报，不是任何真实读取授权。
N02 | nocode | 公式由单位球支撑函数与非负权重直接推出，未作数学首创或正式失败归因声明。
N03 | nocode | 执行岗报回实际起跑与原岗绑定。NDPNet 依据原签、实装和读前绑定回执，未检查运行进程内存。MTR WOMD 原岗只回完成状态，无新读数出域。
N04 | nocode | Drive 私件目录只用负责人明确批准的目录，查因报告、旧候选、算术记录、总表和两张旧表均已使用 Drive 返回的逐件摘要同本地文件比对。
```
