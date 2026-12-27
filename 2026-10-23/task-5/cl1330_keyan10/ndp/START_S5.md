# NDPNet S5 首组计时交接

**当前交付**　[全规模正控合并申请](START_S5.md#L124)已完成本机接线与增量核对，待受托决定。a02 只按原号核收。　[12 月 21 日台北 13:20:43 的原端回执](../../cl131_post_seed2_tools/phase_b/ssh_log/10331_10.4.42.241/stdout.txt#L15)显示 a02 的 06 策略段已持续至少 147 分钟。进程累计运行 3 小时 30 分 31 秒，CPU 时间 3 小时 29 分 19 秒，驻留 8,417,252 KiB（8.03 GiB）。段内没有逐策略时间记录，不能分摊耗时或用前段速度估算整组。

12 月 21 日台北 10:53:39，[a02 原端回执](../../cl131_post_seed2_tools/phase_b/ssh_log/10324_10.4.42.241/stdout.txt#L15)确认 06 两个视图均完成拟合和独立核对，已进入策略计算。06 从主算开始到进入策略阶段用时 2,113.296 秒，约 35 分 13 秒。进程累计用时 3,807.191 秒，CPU 用时 3,772.633 秒。策略段、07、08 和联合核对仍无完整耗时。[本机核收](receive_s5_a02.py)只核原号行政记录。

| 06 主算分段 | 墙钟秒数 |
|---|---:|
| 主算开始至首次拟合 | 798.463 |
| [第一视图拟合及核对](../../cl131_post_seed2_tools/phase_b/ssh_log/10323_10.4.42.241/stdout.txt#L14) | 651.699 |
| 第二视图拟合及核对 | 663.134 |

进入策略段前的累计峰值为 7,127,324 KiB（6.80 GiB）。稍后在 10:54:51 采样时，[进程驻留量](../../cl131_post_seed2_tools/phase_b/ssh_log/10324_10.4.42.241/stdout.txt#L17)为 7,438,224 KiB（7.09 GiB），仍在运行。全程峰值须等最终回执。

[精简前的 S5 正控候选](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/full107/scoring5.py#L82)走[完整策略计算](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/policies/policies.py#L153)。其中 G_direct、P_del、G_rank 各做[5 个外折，每折 4 次内拟合加 1 次外拟合](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/tree/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/core.py#L670)。G_direct 的强制变体共享拟合。若照搬至 107 组、3 颗，这三项将额外调用 24,075 次拟合。内拟合每次连续 10,000 步留三次快照，外拟合取 1,000、3,000 或 10,000 步。若每次正常完成，合计 197,415,000 至 240,750,000 次参数更新。此处按代码计数，无法据此换算提速比例。

**已批准本机差异验证**　[主线受托决定](DELEGATED_S5_BUCKETS.txt)仅在 S5 合成正控中采用[保留七项的方案](s5_controls_pc.py)，不改当前 a02、正式 T1 或已登记的 107 组设计。保留实际几何拟合结果、两视图、N6 与 S、门限、全部独算、联合核对及 S0、R_swap、H_cv_zero、H_cv、K1、K2、K7。三项额外学习策略及强制变体仍由正式 T1 按原预算运行。正控不能声称覆盖这些策略。

[本机差异核对](check_s5_controls_pc.py)在 25 个自造窗口、三颗、七种组合中逐项比较了保留的七份结果。组合包括零档、P1 两档、P2 一档及三种对应打断。[21 次逐颗对照](../records/s5_controls_pc.txt)均一致，各组两视图及联合核对走通。对照端额外训练只用 1、2、3 步和小批量，不能据此推定正式全预算数值等价或提速比例。原 17 件未改，未取得新运行许可。

## 首次运行

2026 年 12 月 21 日台北 08:59:29，241 登记 `NDPNet-CL1330-S5-cal.1.P0.0.0-a01`。控制进程 455604，计算进程 455606。**a01 已因 12 GiB 检查退出。唯一获准的 a02 已在 241 启动，采用逐行装配及 20 GiB 检查。** [原始登记和开读记录](../../cl131_post_seed2_tools/phase_b/ssh_log/10307_10.4.42.241/stdout.txt#L2)及[命令摘要](../../cl131_post_seed2_tools/phase_b/ssh_log/10307_10.4.42.241/meta.json)相符。这里的 SSH 退出 0 只证明启动交接成功。

09:04:18 进入 06 独立复算。[原进程记录](../../cl131_post_seed2_tools/phase_b/ssh_log/10310_10.4.42.241/stdout.txt#L7)显示三颗输入核对已完成，从启动到完成核对共 292.715 秒。09:04:35 进程驻留内存 11,433,836 KiB，约 10.90 GiB。后续拟合在[原定检查点](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py#L61)仍按 12 GiB 检查。完整计时和正控判定均待后续证据。

## 单组范围与资源

[原批第 33 行](../../cl1273_wayformer_full_standin/OWNER_CL1273.txt#L33)、[本轮指示](OWNER_S5_TIMING.txt)和[本次授权](grant_s5_a01.json)对应同一组。以三颗真实无标签输入配合[人工背景 P0](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/source5.py#L8)，每颗 5,858 窗，含 3,247 个可替换窗。按[原顺序、输入和折核验](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L45)接入。[原机无输入检查](../../cl131_post_seed2_tools/phase_b/ssh_log/10306_10.4.42.241/stdout.txt)覆盖 72 件和运行环境。[25 窗合成结果](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/synthetic5_r3.txt)只验证接线。

启动前主存有效可用 79,160,975,360 字节，DenseTNT 计入已占 48,208,612,848 字节。按原 94 GiB 保护扣除尚未体现的增长后，净余 24.62 GiB。给本次计划 20 GiB 后余 4.62 GiB。仅用 CPU 23，最低常规调度优先级和空闲磁盘优先级。20 GiB 为工程计划。若 T1 交班时仍在跑，只计尚未反映的增长，实退后撤回本次承诺。

## 收货口径

原执行端只收行政记录。完整计时须看[三颗独算与逐折、联合核对](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/s5_timing.py#L76)、[六视图、三十个外折记录](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/source5.py#L118)及原进程真实退出。单列联合池化分支是否实际命中。保留总墙钟、CPU 耗时及峰值，不用启动时长或扫描时长代替全程。

单组未授权读取真实未来、训练私表、正式评分或全套执行。[合同第 76 行](../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md#L76)要求本模型主流程实证。[已有方法和成本表](../../cl1303_keyan10_mainlines/womd/K6.tsv)保留历史估价，本轮按完整 107 组准备。完整正控还需本模型的植入恢复、分层打断、残余判据及逐项故障检出证据。DenseTNT 结果不可代用。

## a01 的运行上限与 a02 的条件接续

a01 的[开工余量](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/host5.py#L113)按 20 GiB 计算。原进程仍调用[12 GiB 驻留量检查](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py#L61)，以各检查点的当时值判断。独算阶段没有这项检查。09:07:19 [进程 455606 正在做 06 独算](../../cl131_post_seed2_tools/phase_b/ssh_log/10311_10.4.42.241/stdout.txt#L8)，驻留 12,362,116 KiB，距检查线 220,796 KiB。当时未停。DenseTNT 的 [a01 退出记录](../../cl131_post_seed2_tools/phase_b/ssh_log/9715_10.4.42.241/stdout.txt#L1)指向同版核心第 177 行及第 65 行。[当时批准](../../cl1324_keyan10/OWNER_E9_A02.txt#L3)将该模型的 E9 上限调至 32 GiB，仅适用于 DenseTNT。

09:12:35 进入 07 独立复算。06 独算耗时 497.301 秒。[09:16:02 的同号进程采样](../../cl131_post_seed2_tools/phase_b/ssh_log/10312_10.4.42.241/stdout.txt#L9)显示驻留 12,376,752 KiB，折合 11.80 GiB。当时没有触发拟合检查，未发 a02。

[负责人条件批准](OWNER_S5_A02.txt)限 a01 确实因上述检查非零退出且未完成计时。计算进程和启动进程均须退出，原端须核对[完整阶段顺序和最后六个调用位置](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/prior_a01.py#L20)。在跑、成功、其他失败、原因不明或证据冲突均不得接续。保全 a01，不改运行中程序。两号共用一份 20 GiB 规划，不能同时运行。

a02 仍由 241 原读取端办理。[独立授权](grant_s5_a02.json)限制为同一组 P0、同一批无标签输入、同一 CPU 和一次新登记，最晚启动时间为 2026 年 12 月 21 日台北 21:30 以前。新版本按行[转换历史数组](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L56)，用[授权的 20 GiB 设置本进程实际拟合检查](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/host5.py#L203)，保留原检查点。[离线差异核验](check_memory_delta.py)使用模拟读数和合成数组。收到条件许可不表示 a02 已经启动。

## 实际接续

12 月 21 日台北 09:41:45，a01 在 06 主视图拟合首次建表后因原驻留检查退出。 [失败和退出码](../../cl131_post_seed2_tools/phase_b/ssh_log/10316_10.4.42.241/stdout.txt#L13)对应 `score_ext:177 → rss_check:65`，全程峰值 14.30 GiB。触发当刻只确认实际驻留超过 12 GiB。2,540.013 秒是中断前耗时，不能用作完整计时。

09:50:17，原端核对失败原因、原流水和两进程实退后，[另号接续一次](../../cl131_post_seed2_tools/phase_b/ssh_log/10317_10.4.42.241/stdout.txt#L7)。a02 计算进程 457032，控制进程 457030。扣除 DenseTNT 未体现的增长后可用 24.52 GiB。实际登记回执确认检查线 20 GiB，已进入输入核对。本次重读权限已经使用，不再发起。

09:52:56，a02 三颗输入核对完成，进入 06 独算。对照 [a01 同阶段](../../cl131_post_seed2_tools/phase_b/ssh_log/10310_10.4.42.241/stdout.txt#L7)与 [a02 同阶段](../../cl131_post_seed2_tools/phase_b/ssh_log/10318_10.4.42.241/stdout.txt#L8)，截至核对完成的进程峰值由 11,076,692 KiB 降至 2,573,240 KiB，减少 8.11 GiB，降幅 76.8%。该降幅只适用于输入核对，不能据此判断全部拟合阶段的峰值。

[10:18:36 原回执](../../cl131_post_seed2_tools/phase_b/ssh_log/10320_10.4.42.241/stdout.txt)确认三颗独算依次用时 502.311、512.619、515.175 秒，共 1,530.105 秒。累计 1,693.895 秒进入 06 主评分，截至该点峰值 4,081,540 KiB。若每组独算都用同样时间，107 次独算为 45.48 小时，未含主算、核验、交接或加速差异。完整计时须按本号实际退出核算。

[10:35:30 回执](../../cl131_post_seed2_tools/phase_b/ssh_log/10322_10.4.42.241/stdout.txt)显示 a02 在第 2,492.358 秒进入 06 的第一个拟合阶段 `fit_F0-29`。截至入段的累计峰值由 [a01 同点](../../cl131_post_seed2_tools/phase_b/ssh_log/10316_10.4.42.241/stdout.txt)的 14,991,804 KiB 降至 7,127,324 KiB，下降 52.5%。第 45 分 18 秒时仍在运行，驻留 5,077,388 KiB。a01 在该阶段开始后 3.169 秒停下。第二视图的实际进入时间见页首。

## 后续 S5 范围

[主线受托决定](DELEGATED_S5_PC.txt)只批准本机接入和合成，已交 K31 原端。S5 使用 125705，按[完整 107 组](../../cl1303_keyan10_mainlines/womd/K6.tsv#L2)设计。19 个零档、24 个双轴四档三抽、57 个分层整向量打断和 7 个独立验收，保留三颗双视图与共同资格、同流 W0、固定策略换目标、干预后重拟合、分层独算、双向 CV 和十项故障检出。只复用不随干预变化的主算分块与抽样。极值限筛查，打断归零仍需证据。P0 计时不留完整 W0 和固定策略，不抵任何科学组。

[精简前 17 件](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/full107/FILES.sha256)已核原字节，含[107 组次序](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/full107/schedule.py#L8)与独立核对。原执行端报告已用 10 组、每组 3 颗各 25 个合成窗测试双视图和联合路径，另检查逐颗 7 种及联合 3 种故障。附加预算策略用了替身。未执行完整正控，仍需核实真实规模的成本和覆盖。

## 并行准备与实测边界

[保留七项的版本](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/FILES.sha256)已核 17 件，在原几何拟合后直接算七项。按[原抽样序列](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/schedule.py#L8)将同一抽样编号 j 的各组[放在同一进程内](s5_buckets_pc.py)，每个进程一次处理一个编号。j=1 至 3 各 12 组优先安排，j=4 至 19 各 4 组，j=0 的 7 组含故障核验。每个编号先算一次 P0，仅在本编号内保留固定策略供换目标比较。每次干预均重拟合。汇齐后按原序核对资格与归约，缺组或重复均拒收。[串行](s5_serial_fixture.py)和[双进程](check_s5_buckets_pc.py)使用同一批 25 个自造窗口核对，启动核对不计入真实实验。

**12 月 21 日本机对照完成。** [串行原记录](../records/s5_serial_01.txt)和[双进程原记录](../records/s5_parallel_01.txt)均退出 0，25 个自造窗、三颗、两视图、107 组。按[原表](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/GROUPS_CL1318.tsv)重建组序，核 20 个编号各一次、数量及原序。两份末行的 11 个字段和序列化字节相同。[对照记录](../records/s5_compare_01.json)涵盖代码、组序、七项、逐组结果、过门名单、诊断、归约、独算、双向 CV 及故障覆盖。完整归约摘要包含逐颗七类和联合三类故障集合。漏组、重复、组内逆序、输入描述改变四种情况均被拒绝。只比较实际保留的规范化字段，未保存的原始张量不在核对内。未改容差，不抵正控实跑。

对照记录首次读回核对时，内存里的编号与组数是元组，JSON 读回是数组。仅将核对端的这 20 对值转为列表，原件字节和全部字段均核符。未改文件或重跑。下文报表增量与父端调度另列，不计入本次串并对照。

[主线受托决定丙](DELEGATED_ADVANCE.txt)要求优先准备在正式首组完成 P0 时测成本、同号接续的方案。[本机接续入口](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/advance_pc/first_bucket.py#L71)在同一进程完成 j=1 的 P0、保留六份固定策略后，在第二组读入前核时长、峰值和原授权范围内的实时承诺。接续时沿用同一份 P0，整组只计一次。若未满足，原号留证停步，不能另起进程补读。只取计时的备选路径须在启动前选定。[模拟检查](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/advance_pc/check_edge.py)覆盖了接续、资源不足、优先任务占用及独立计时，用的是模拟计算。实际签发、登记和原域交接尚未执行。原 a02 仍只计时。a02 三颗独算共 1,530.105 秒，06 主算至两视图结束 2,113.296 秒。若三颗主算都按这个速度，107 组的这两段串行约 234 小时，未包括保留策略、打断、联合、验收和装配成本。按每组耗时相同简化，两进程可分为 52 和 55 组，三进程可分为 35、36 和 36 组。第一组实测完成前不增加并发，优先为 DenseTNT 保留余量。此估计仅用于排程，非完整组实测。

[241 现场](../../cl131_post_seed2_tools/phase_b/ssh_log/10332_10.4.42.241/stdout.txt)于 13:27:51 有 24 个可用逻辑核，三秒平均空闲约 21.62 核。按同刻有效主存加 K6 实抵，扣除 K6 原 94 GiB 和 a02 全额 20 GiB 后差 3.39 GiB。即使假设 a02 的全部匿名页都可抵，净余也只约 4.33 GiB。实发仅计算各项未体现增长一次，实际在用的 K6 优先，交还后按 T1 的 70 GiB 和其他未体现承诺核。241 的 WF 和 MTR 已交还。尚无新增现场运行许可。

[243 资源记录](../../cl131_post_seed2_tools/phase_b/ssh_log/10333_10.4.42.243/stdout.txt)为 32 个逻辑核、主存可用 43.80 GiB，三秒未见换入换出，但有已用交换空间。[原入口](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/host5.py#L110)要求无启用的交换区。243 有原导出来源，三份支持文件与同一运行栈尚未证齐。118 仅证原生窗表同摘要，三颗派生及配套支持未齐，保留给 DenseTNT 交接。两机不分发真实组。 依据[受托决定乙](DELEGATED_ADVANCE.txt)和原端核对，现有凭据未列可用的 243 无交换隔离域，止于已证的交换条件。原端没有再访主机或更改系统。

同份[受托决定甲](DELEGATED_ADVANCE.txt)只准在本机提前准备 Wayformer nuPlan 第 13 项材料、241 与 142 的分机接口及隔离合成。开发三颗已[首次成功并锁定](../wf/WF241_RECEIPT_r2.md#L7)。[原端第 13 项材料](../../wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/ITEM13.md)、[分机接口](../../wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/split.py)和 [101 窗合成输入](../../wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/synthetic101.py)已备。材料未签发，未启用留出或 MIG 实机。

无噪声研究先按[三颗已签收历史账本](../../cl131_post_seed2_tools/phase_b/ssh_log/9375_10.4.42.241/stdout.txt#L26)的固定输出准备，只做同颗、同账、同窗配对。历史进程构建与实际精度未知。保留[十窗复放和历史 3、7 行差异](../../cl_mainline_board_20261221/MAINLINE_BOARD_20261221.md#L401)，[历史清单](../../cl1303_keyan10_mainlines/womd/PROVENANCE.tsv#L5)中 06 的适配器摘要以 `0c6702b5` 开头，07 和 08 为 `c223049d`，三者已逐一对齐[本次绑定](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/full107/binding5.py#L6)。发令前仍须逐数字核环境，合并三颗 E8、训练、实测正控和适用边界。本轮只做无标签正控准备，不开真值、私表或 V。

## 固定历史输出的适用范围与正式首读差异

**固定输出只获准本机候选**　[主线受托决定](DELEGATED_S5_BINDING.txt)确认下列范围，正式适用仍待合案核准。　[原受托决定](DELEGATED_S5_PC.txt)允许把三份固定输出作为无噪声研究对象。现有 [T1 入口](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L345)仍调用[环境核验](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/adapter_r3.py#L22)，逐颗要求生产记录已证、配对环境已解决，且主机、卡、构建、框架、精度、批放置和证据行均已知。现有证据不能通过这条路径。没有更改原程序、原记录或 T1 放行条件。

[三颗逐项对照原件](../records/fixed_output_scope.json)将原清单、原账、生成回执、适配器、检查点和七项读回绑定对齐，逐颗保留构建和有效精度未知。表中给出 SHA-256 前八位，裁定用原件内完整值。原件仅供审查，不授予访问权。

| 种子 | 原账 | 241 只读派生件 | 适配器 | 构建与有效精度 | 已有回执 |
|---|---|---|---|---|---|
| 20261006 | abdb9e42 | 89c3c2cf | 0c6702b5 | 均未知 | [26–39 行](../../cl131_post_seed2_tools/phase_b/ssh_log/9375_10.4.42.241/stdout.txt#L26) |
| 20261007 | 9e19d2b4 | a48ee2c0 | c223049d | 均未知 | [40–53 行](../../cl131_post_seed2_tools/phase_b/ssh_log/9375_10.4.42.241/stdout.txt#L40) |
| 20261008 | b8e81e21 | 0e76de3e | c223049d | 均未知 | [54–67 行](../../cl131_post_seed2_tools/phase_b/ssh_log/9375_10.4.42.241/stdout.txt#L54) |

[本机接入差异](fixed_history_review.diff)保留原环境分支为默认。[候选核验](fixed_history_pc.py)要求在签发前明确选择仅绑定上述三账的固定输出分支，禁止原分支失败后自动切换。只对生产时的环境证明缺项作限定处置，逐颗保留 `producer_record_verified=false`、`paired_environment_resolved=false` 及未知字段。核对三颗完整原账与派生摘要、既有签收、共同窗序、物理动作与折、同一读取进程的实际软件和数值配置。只解释同颗同账同窗的 N6 与 S 配对；跨颗仅按原过门规则汇总，不推断原环境相同或适配器差异无效。十窗交叉复放一致与[相对历史两版首选差 3 行、7 行](../REPORT_CL1330_r5.md#L93)同时保留。任一身份不符或同一对比实际跨环境，先按 [CL1278](../../cl1278_cross_environment_review/OWNER_ENV_SIGNOFF.txt#L4)交逐数字清单、同环境方案与卡时。T1 的原授权、训练处置、实测正控、隔离、核销和同次接收要求全部保留。无独立决定不启用此分支。

[身份核对样例](check_fixed_and_directed_pc.py)对三颗的七项引用逐一置换，另改适配器、折、证据原文、未知项及两项否定状态，[38 项均拒绝](../records/k6_directed_pc_01.txt#L3)。只检验身份匹配，未模拟批准。真实运行仍须核主机、卡、框架、批放置和原证行，以及本次读取的逐数字环境清单和审查原件。候选依赖外部受理端核验与当前配置绑定的限定决定及 CL1278 证据，任何其他缺证原样报回。

### 合同与计算范围

[合同 E8](../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md#L62)管三颗主账读回、完整状态及通过颗范围。[K6](../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md#L76)管模型本身的实测正控。[合同 E9](../../cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md#L63)是真值残差安慰剂，必须另按真实读取规则处理。此处程序的 [`scope=E9`](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L288)只标识 K6 的人工结果，训练为 `pending_control`。

| 环节 | 共用计算与核验 | 仅适用于各自流程的部分 |
|---|---|---|
| 输入与装配 | [正式候选](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/code.json)与 [a02 基础树](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/code.json)各 62 件，61 件同字节。核原有序窗、折、检查点及 S0/F0。 | 两树的 main.py 第 56 行由整表装配改为逐行转 float64，掩码保留原类型。S5 另有 [17 件计算适配](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/FILES.sha256)。不能把两树摘要比较扩展到完整执行路径。 |
| 逐颗评分 | [正式评分](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L175)和 [S5 评分](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/scoring5.py#L15)都做物理菜单、评分核对、抽样矩阵、CV 门、两视图嵌套拟合及 W1、W4、W2。 | S5 使用全有效人工结果，核对后释放部分逐窗字段，[观察原计算的中间选择](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/capture.py#L19)，复用几何拟合并保留七项。T1 按真实有效帧定支持，保留完整策略与三项额外学习及强制变体，逐颗核训练状态和校正表。S5 不证明 W3、合同 E9 或被省略策略。 |
| 联合与交付 | 都用 [main.joint](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L275)对齐三颗，按过门颗逐窗平均后同抽。S5 另做[逐折与联合独算](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02/code/s5_timing.py#L97)。 | 当前 S5 到[联合和归约](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/engine.py#L106)。T1 另有[三颗逐件写回、读回、主表优先交付及补表异常分流](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py#L384)，[收件端](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/receive30.py#L10)只接受 T1。 |

**正控报表接线**　[首版](k6_projection_pc.py)只核静态接口。[第二版](k6_projection_r2.py)在主表核完后单独记录补表状态，补表缺失或异常不改变主表。[接入差异](s5_projection.diff)限定在每组 `v.joint` 核符且逐颗对象仍在内存时调用。用原 `paper1309.build` 与独立的临时 `PaperSummary` 检查 F0-29 主表。0、1、2、3 颗过门对应 0、8、24、32 行，W3 和 B−W3 均须为空。对补表保持 [gain20.t1 的正式限制](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/gain20.py#L133)，按同一键序和分母调用共用算术，保留完整附加字段，核 33 列、成员、W2 原点值与缺失状态。仅留域内核验摘要，不调 T1 受理或接收端。缺列、空值和未命中分支须明列，不能以程序退出成功替代。

[本机八窗算术样例](check_projection_r2.py)在 0、1、2、3 颗过门时分别得到 0、8、24、32 行主表及 0、1、3、4 行补表，补表表头保留 33 列。撤去一颗的出手标记，该颗和均值缺失，其他两颗保留。注入补表异常，主表保持一致。[原记录](../records/k6_tables_pc_01.txt)另含混入 T1、错折、夹入未过门颗和错误末行 W2 的拒绝记录。[一颗及两颗过门的定向核验](k6_directed_pc.py)均[拒绝末成员 W2 换成 W4](../records/k6_directed_pc_01.txt#L1)。这两项只用自造表格，未重跑拟合或计次。原 107 组合成进程不含本次报表增量。

### 正式执行前的核验与计次

1. 冻结同一次实际放行用的最终读取程序、适配器、配置、父端、接收器和独算源码摘要。全规模取同批获准无标签资料，每颗 5,858 窗、3,247 可换窗、3,299,254 动作。按原计划同流生成 W0、植入、打断和干预重拟合。独算从另一路构造输入，先保存参考，再核六视图、逐折选参、过门名单、同抽点值和区间。逐组按原序保存 107 项摘要和资格；名单变动或共同资格不足两颗不报共同结论。记录每一项恢复、失败和局限，保留筛查与归零未证。
2. [j=0 定向核对](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/retained107/coverage5.py#L5)逐颗保存物理动作、折、视图、符号、两臂、原生动作、抽样七项，再保存合并比值、纳入失败颗、置换报告三项。每项绑定同组同源、正确对照、单一改动、实际拒绝位置与证据摘要；双向 CV 分别留两颗过门及一颗过门结果。原报告单错止于联合披露。本机差异将原十错及其拒绝位置逐项登记，另外检查最终表的未过颗排除、均值成员和末行 W2。若末行与 W4 相同，记录为无法分辨。尚无真实规模证据。不能仅凭三个总布尔值证明分项覆盖。
3. [受托决定](DELEGATED_S5_PARENT.txt)仅支持本机接入。[父端 r2](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/parent_pc_r2/parent.py#L126)在 j=1 的 P0 后先落计时，再按时长、峰值、有效承诺和预算决定是否继续。余 106 组、19 次新装配和收尾留量分别计入。其他进程逐个登记，资源短缺可在登记前有界等候。未知、超时、已用后失败保留原号并停新发。j=0 持本次故障证据归约，20 个进程均实退 0 才能收齐。原端的[调度替身](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/parent_pc/check_parent.py)只有两组使用合成计算，另 105 组为传递替身；[等待与停步核对](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/parent_pc_r2/check_queue.py)只验证行政接线。
4. 仍须绑定并核验本次报表增量与最终统一版本、原域独占登记、[实际资源与隔离绑定](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/parent_pc_r2/bridge.py#L39)、受限接收、真实并发和时限核定，再合并送审。正控实测和独立验收完成后，才可将其凭据绑定到 T1 的 `positive_control` 和 `K6_pass`。a02 只计时，不占 107 组。正式读取仍须另批。

**调度上限尚未签定。** [父端估算](../../cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/parent_pc_r2/parent.py#L60)用首组实测墙钟乘预签放大系数，按实际可用并发排余下 106 组，每个新编号另计一次装配。最长一列加收尾时间须落在剩余时限内，已用与余项合计须满足总核时。首组不能单独证明打断或 j=0 故障成本。更新后的真实资源与预约、单进程上限、并发、放大系数、P0 上限、总核时、尾段余量和截止时间须由原端实测与签定；不继承 a02 的 20 GiB、DenseTNT 的 48 小时或已退任务的额度。第一组未准开，实际有效 CPU 与内存以当次为准。

## 12 月 21 日 S5 全规模正控合并申请

[本轮受托决定](DELEGATED_S5_FINAL_PC.txt)限本机。下列五项一起送主线裁定，当前没有发出新票，未到 241 登记或读取。预核、计次和收货都由具名 K31 原端办理，科研（10）独立核版本、用途、资源及结果。在已有批准范围内，DenseTNT 的原交接和 T1 优先。a02 保留原号和原计时，不重启、不计入 107 组。

1. **申请一次同版全规模 K6。** 仅限 241 原域 NDPNet 无噪声正控 S5，随机流 125705，内部范围 `E9`。以[98 件总清单](s5_final/code/FILES.json)整件 SHA-256 `675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55` 为准，[主读取程序清单](s5_final/code/code.json)为 `710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e`。仅按[指定来源](s5_final/code/s5_source_pins.json)在服务器隔离进程内只读原落点记录、三清单、三份无标签派生账、原窗表、缓存索引和历史特征共十件。每个编号允许独立绑定这十件并按原顺序完成各组主算、独算所需的读取。同颗同账同窗，按原物理顺序、五折、双视图、门槛与逐次重拟合核 N6 和 S，数值比较原容差上限为 10⁻⁶，离散身份精确相等。附加项仅限原准七项。只用人工构造的未来，不读取真实未来、训练表或私表，不申请其他主机、GPU、V、重新训练或造账。
2. **申请先核现场再签发一次。** 由原端在既有通道先核未用、CPU 和软件版本、隔离、时限、内存、盘和原优先任务。在新独占目录放置并回读冻结件，允许一次无研究输入的系统接口核对，范围限启动方式、子进程、描述符、线程、禁用 GPU、只读隔离、资源采样和虚构接收。不得调用真实受理、使用十件研究输入或提前占号。全部核符后签一个新身份、独立目录和外部摘要，固定受托决定原件、完整版本、十件来源、CPU 集、承诺及有效期。由原端用支持子进程独立启动的受保护入口调用 [site_entry.run](s5_final/code/site_entry.py#L205) 一次。进程按[隔离规则](s5_final/code/site_entry.py#L178)先核登记再开指定输入。旧程序、旧票或已存在的记录不复用。版本或实质条件有变先停。
3. **申请同号 P0 接续。** 依[固定组序](s5_final/code/retained107/GROUPS_CL1318.tsv)分 20 个编号，先开 j=1 的首组，保留六份固定策略和 W0。首组只做一次并占本次 107 组之一，不另做试时。父端[核实首组成本并记录决定](s5_final/code/parent.py#L128)，只看资源、耗时、优先权和剩余预算，不按结果取舍。合格才由同一进程接余下 11 组并准开其他编号。每个编号单独独占登记一次，各自先做 P0，不能跨干预借用拟合或跨编号借用基线。j=0 保留十类定向故障、两种 CV 分支并按原序归约。资源瞬时不足仅在各编号登记前按原父端在时限内复核。P0 不过、任何故障、冲突、未知或超时均保留原号并停止新发，不重开、不换分支、不用缺组报通过。
4. **申请调度上限。** 仅 CPU，每进程固定一核、单线程、最低常规优先级和空闲磁盘优先级。拟并发上限 3，首组仅 1。每进程预留及原 RSS 检查统一为 20 GiB，另给管理与波动共 2 GiB，记作独立未体现承诺。以 a02 已见约 8 GiB、全版额外保留独算键、固定策略和联合材料为规划依据，无全版峰值实证。逐号用[实时余量](s5_final/code/site_resources.py#L94)核 CPU、无交换、实际限额、磁盘和已占主存。盘余建议至少 2 GiB、十万可用 inode。避开受保护 CPU，留至少两核空闲余量。只在 K6 和 T1 已证互斥时共用一项保护额，另计 a02 当时尚未体现的增长和其他并发承诺。优先任务的后续增长须覆盖全时段，不能仅凭 PID 消失撤销。WF 与 241 的 MTR 已归还。该检查发生在程序规定的检查点，进程退出时再核峰值。

   建议从签发起最多 24 日，累计子进程 CPU 预算 576 核时，P0 组内墙钟上限 4 小时。用实测 P0 时间的 1.25 倍排余组，另计 19 次装配和 6 小时收尾。该预算用于[首组预测](s5_final/code/parent.py#L59)、各次启动前和退出时检查，不承诺用满或精确到秒强停。按[本机算例](s5_final/capacity.py)，假设每次装配 300 秒，若 P0 用 3 小时，按 1、2、3 路并发推算剩余约 405、213、153 小时，计入已用的总规划约 408 核时。4 小时情景总规划约 542 核时。P0 不能证明后续打断和 j=0 的实际耗时。上述期限是保护单路可行性的提议，现场优先权只确认到较短时段则缩短授权，若预计排不下则不消耗首组。
5. **申请一次受限核收。** 仅 j=0 可向[原域接收器](s5_final/code/site_custody.py#L131)写入有序组汇总及核查证据。原端核完外层真实成功、[20 个退出](s5_final/code/parent.py#L243)、唯一关闭凭据与整件摘要后，方可在原域一次核本号汇总。限定使用[核收函数](s5_final/receipt_pc.py) SHA-256 `e18d37ba6302513d965dadc1562b0d538f946bd60355854ba92f229acc4b1757`，不进计算包。仅回各组身份、过门名单、主表行数、补表状态及摘要，十类故障与分支证据、锚点恢复与打断方向、未决原因、时间峰值和退出凭据。不得外传原汇总、逐窗数据、输入、策略数值或私表。独立核原序、共同资格、分项失败和异议后再采信。即使程序成功也保留 `release=false`、`certified=false`、归零未证及极值仅供筛查。

### 本机交付及未覆盖项

- [装配](s5_final/assemble.py)与[回读](s5_final/seal.py)逐件绑定 95 个计算及调度文件和 3 个原端接口。沿用逐行装配和原冻结核，未带入旧启动程序、旧受理记录、试时票或合成夹具。[本机导入核对](../records/s5_final_bind01.txt)得到 63 个读取成员、20 个编号、107 个不同配置，3 种错配均拒绝。只用代码和来源元数据。Windows 上用替身核对 Linux 描述符检查的调用位置，未验证实际进程、隔离、资源或运行时。
- [原 107 组串并证据](../records/s5_compare_01.json)只覆盖已保存的规范化字段，未重跑。报表和故障记录接入后仅用 [25 窗自造输入](s5_final/check_new.py)走 j=0 的 P0 与 P2 第四档未打断组。[两组](../records/s5_final_delta01.txt)各有 32 行主表，补表各 4 行、33 列。逐颗七类及联合三类共 24 对正确与错误输入均被区分，两种定向过门情形均拒绝末成员 W2 被 W4 替换。[独立收货核对](../records/s5_final_receipt01.txt)使用虚构的 107 行元数据，名单一致和变化两种情况、四种补表状态和 8 项拒绝均通过，未重新计算科学组。
- [E8 的三份历史证据](../records/fixed_output_scope.json)仍保留两种适配器、构建和精度未知及两项否定状态。[限定分支](s5_final/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/adapter_r3.py#L26)只供后续 T1 另审，本次未激活。程序内 E9 指人工未来，不能替代合同 E9 真值安慰剂。K6 全规模实测仍未取得。本次不认证省去的 G_direct、强制版本、P_del、G_rank、训练处置、正式接真值及私件写回。T1 另须核原始证据、逐数字环境清单、适用差异、实际 K6 与同版正式入口并单独放行。
