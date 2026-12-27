# CL1325 · 五模型实收与交卡安排 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 14:28 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮没有新增获准报告的正式模型数字。** Wayformer 的签发和收货程序已装到 241，仍在等 MTR 放卡。DenseTNT 未收到首组预算决定，AutoBot 多对象尚未开件。[C001][C005][C006][C007][C008][C009]

**纠正 AutoBot 原判读**　上一版摘要只写方向未定，漏报相对预设幅度的结论。沿用[原主表](D:/Codex/2026-10-23/task-5/cl1324_keyan10/AUTOBOT_MAIN.tsv)，没有重读场景旧表或重跑。[C001][C010][C011][C012]

> AutoBot WOMD 单次替换 S 相对同信息输出修正 N6 的 W2 为 +1.209 mm，95% 配对区间为 [−0.573, 3.070] mm。方向尚未确定，但该区间上端及 AF 带上端 3.466 mm 均低于预设 Δ_W = 3.789 mm。两项原判均为「丁」。[C001][C010][C013][C014][C012]

这不支持宣称等效、收益为零或 N6 胜出。净多改善 +0.198 mm、净少损失 +1.011 mm、逐窗事后二选一对照 R 为 −18.182 mm，均只作描述。07 的净多改善和 08 的净少损失为负。nuPlan 原留出 W2 为 +3.794 mm，两带均高于零且包含该域 Δ，不能据此断言域间差异显著。[C001][C010][C011][C015]

## 实际运行与接手安排 [C001][C005]

下表均用台北时间。预测按剩余动作数及最近两段速度计算，交卡还要通过实际验收。[C005][C001]

| 主线 | 启动、退出及实收 | 当前阻塞与接手人 | 最早下一步及依据 |
|---|---|---|---|
| Wayformer WOMD | #9705 已登记等待。14:24:57 服务器回读签发及收货入口成功，O 尚无生产及退出回执。 | 科研（10）接收真实放卡订单，原端跑 O。缺 MTR 终验、空卡、实际排程及独立核定订单。 | 若交卡条件齐，12/19 约 07:07–08:43 有机会接卡。全程预排 120–150 分钟，顺利时约 09:07–11:13 交还。[C016][C007][C017][C005][C001] |
| MTR WOMD 06 · 241 | 14:14:04 连续 5,126/5,858 窗，2,759,763/3,150,786 动作。GPU0 利用率 97%，仍有两个计算进程。 | MTR 原端核 F/C 退出、回读、全窗和原 32 窗验收，再核实际空卡。 | 近 200/50 窗约 7.28/6.58 动作每秒，12/19 约 05:07–06:43 完算，另假设两小时收尾。[C005][C018][C019][C001] |
| DenseTNT WOMD | a02 已独立运行。14:13:19 [原号查收](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9731_10.4.42.241/stdout.txt) 未收终态。 | 241 原端保留现场，等首组、预算、最终峰值、退出和释放回执。 | 无可靠结束时间。原预算继续由服务器判定，不用观察间隔替代实测。[C006][C020][C021][C022] |
| AutoBot HP07 | 14:25:11 受理入口回读成功。H 三颗均未开，未用权重，无首批配对动作。 | 科研（10）预记和独立对账，原保管端执行，CL253 供核。缺内存、有效配额、峰值依据、现场原号核对及连续时段。 | K6 退出释放后重核。若双方均就绪，按上列 O 交还窗口接手。其余条件未齐时无法定开件时间。[C008][C009][C023][C024][C025][C001] |
| MTR WOMD 07 · 139 | 14:13:21 原进程在，2,578 窗、1,446,735 动作，未见停线。 | 139 原端收尾，验收、排除共性停因并核 06 状态及资源后自主接 08。 | 两段约 6.06/6.15 动作每秒，12/21 约 19:11–20:23 完算，未含收尾。[C005][C026][C001][C011] |
| 142 nuPlan | MTR 07 自然完训，08 不恢复。Wayformer 7b 三令暂停。 | 两原端保留原账。 | 暂无新发令日期。[C001][C011] |
| 243 NDPNet WOMD | 沿用 N1 三颗、N2 仅 06 和原 V，未新增签收。[C001][C011] | 原端独立准备无噪声主读，噪声暂停，不调往 133。 | 无正式读取日期，辅助只用剩余卡。[C001][C011] |

## 放卡后由谁执行 [C001][C027]

**Wayformer。** 服务器的[调度入口](D:/Codex/2026-10-23/task-5/cl1325_keyan10/coord/registrar.py)核原订单，按原接口接收 MTR 两份退出、两份原回读、全窗与 32 窗验收及释放凭据。科研（10）在原服务器独立会话核实际进程和排程，调用原等待端。签收须六路退出、外层退出、39 项绑定、交还和落盘回读一致。独审和安装回读通过，现场版本命令支持所需选项。尚未有真实订单触发或端到端签发实绩。[C028][C029][C019][C030][C017][C007][C031]

双方就绪且 Wayformer 只差 O 和签署时先 O，收齐即交还，不占卡等签字。若 O 有实质阻塞而 HP07 已就绪，先 HP07。只有 O 就绪时须证明不拖延 HP07。净前向约 11 分钟，不含装载和验收。暂不共卡。[C001][C027][C005]

**首读。** 沿用已核代码、WF9、人工正控和六件训练表。O 实收后合送冻结、时间戳、正式首读及对应表用途，分项生效后逐颗一次，同次核 5,867 件资格、九例外和 5,858 成功窗。CV 配对带上端严格低于零才用本颗训练表及 12b。零颗留缺，一颗单报，至少两颗按原规合并。保留原生 ADE/FDE、空集、弃权、双基线和独算。[C001][C027]

CPU 首读已知主要数组约 6.94 GiB，未证完整峰值。原进程检查仍为 12 GiB，主机预留与进程限额分开核。确需变更随首读合送，不套用 DenseTNT 的 32 GiB。获准且增量内存相容即可与配对并行。[C032][C033][C020][C001]

**HP07。** [受理接续](D:/Codex/2026-10-23/task-5/cl1325_keyan10/coord_r2/hp25.py)已补旧代码目录冲突、有效配额和峰值依据检查。登记前复核原号、隔离、文件描述符、显存和全时段排程。含替代号在内的 K6 必须全部退出，至登记关闭保持互斥，无须等正控科学通过。[C034][C023][C009][C025][C001]

14:14 的可用内存约 68.81 GiB，距最低 107,045,211,160 字节尚差 33,164,373,016 字节，约 30.89 GiB。只扣未反映的增量承诺。GPU 空闲 23,716 MiB，描述符软限 1,024。磁盘余量不能证明有效配额，原查询未证至少 2 GiB。阶段预算核算一致，同配置峰值仍待证，72 小时仅为规划。[C018][C035][C036][C009][C037][C025]

三颗 H 通过才按序各用一次权重。O、U 各 9,446,433 个基础动作，U 重选最多另加 36,729 个。首批实速、峰值及完算估计待实收。分列 H→O、O→U、H→U，独算 k＝2、3、5 的S_k−N6 和 S_k−S 点值偏移界。未读标签不能判定真实收益或双带，Q6 另批。[C001][C038][C009]

## DenseTNT 的成本与科学边界 [C001][C020]

沿用 B3 联合验收、B4 关闭、B5 证据核验和统一 B 切源。保留 a01 失败、#9726 未知和原等待到时记录。a02 未改程序或重交私表。[C010][C011][C020][C006]

- **实测**　初始化 I＝615.419642186 秒。13:39:58 进程累计峰值约 19.666 GiB，13:58:23 仍有计算。14:13 查收缺预算决定、预算关闭、返回、最终退出和故障终态。该次查询无法证明当前存活。完整首组 G、全程预计时间及最终峰值均待收。[C010][C039][C006][C040]
- **预算**　[完整接收端](D:/Codex/2026-10-23/task-5/cl1325_keyan10/dense/closed_k6_25.py)改用与生产端相同的整数纳秒上取整，核对首组总时间 I＋G 和 ceil(I＋133.5G)＋7,200 秒。I＝60 秒、G＝1,240 秒时报 172,800 秒，G 增加 1 纳秒时报 172,801 秒并拒绝。生产端仍核实已耗时间、有效期和资源。[C041][C021][C042][C043][C044]
- **能否排下**　以实收 I 计算，48 小时最多容纳 G＝1,235.839553242 秒。缓存后至查收相隔 9,097.630 秒。若这段时间仍在首组，原计划已放不下。仅作成本情景，以该间隔为基准至少要提速约 7.36 倍，减少约 86.42% 墙时。没有分段实测支持这一承诺。[C006][C045][C036][C021]
- **如何验收**　stop 即使退出为零也只记录计时。full107 须核对原域完整预算、首组秒数、报价、三颗摘要、组数、返回和外层退出，逐组保留通过集合。行政投影不能替换原预算。若决定与实耗矛盾，先锁原号核清。[C041][C040][C046][C044][C022][C001]

**精简只用于后续 K6 候选。** 两视图的 N6、S 拟合、复核、选择、W4、W2 和 CV 门先于附加训练完成。联合、恢复与独算未取用被移除的训练输出。仅分离 G_direct 及 forced 衍生、P_del、G_rank，保留原线程和精度设置时点、H_cv 等对照及 K1、K2、K7。已更新离线源码清单和独算端绑定，未加载到 a02。[C047][C048][C049][C022][C050][C051][C052][C053][C044]

每完整组可省 180 次内拟合和 45 次重拟合，约 184.5 万至 225 万次优化更新。107 组共省 24,075 次拟合。调用次数不能直接换算成墙时。[C048][C049][C054][C036]

[构造核对](D:/Codex/2026-10-23/task-5/cl1325_keyan10/work/verify25_01.txt)用 15 个合成窗、缩短步数和第二轮拟合替身，三颗保留项及随机状态一致。另用两个视图、三颗各 5,858 行合成固定策略核 W4、W2 四格交叉评分、独算和合并，严格过门边界正确，故意改坏轨迹被拒绝。未实测完整生产拟合、耗时或内存，不能据此认证正控。[C042][C043][C055][C056][C057][C058]

保持同抽同剂量的未打断增量、打断残余、衰减、联合报告、故障注入和 CV 正反分支。19 次零档极差只筛查，不保证错误率或联合置信，不证明信号消失。未有效改变对应、恢复锚点不衰减或打断后仍恢复，均不认证。区分信号不足与程序错误，M 仅描述。[C059][C022][C060][C050][C001]

若预算停止，再据实际耗时合送精简差异、新号全扫、三颗私表各一次、预算与自动停续条件。新号不抢 HP07 时段。末 7 组未获批，单留它们将失去 19 个校准零档、24 个校准植入和 57 个校准打断组，无法复用原筛查和完整剂量证据。若另议，只能另定三锚同剂量恢复、衰减及打断后不再恢复的有限判据。[C001][C054][C060][C020]

T1 保留全部对照、原资源检查和专属来源登记，待 K6 实测获验后合送正式读取和对应私表用途。五模型随各自获准读取按 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1 逐颗和合格合并先交原主表与原带，再交同支持的收益分解及逐窗事后二选一对照。负值、未定和缺格照录。[C001][C061][C062][C011]

## 现在需要负责人决定的事项 [C001][C020]
暂无新增申请。下一次送审由 O 实收或 K6 原号实收触发，先到先交。原件、失败记录与恢复映射保留，本轮未认定可安全释放的冗余件。[C001][C027][C020]


```claims
C001 | sha | T5\cl_mainline_next_after1324_20261218\NEXT_KEYAN10_AFTER_CL1324.md | 05110cfef21b5a98638f2a6f7024be246b48dfe20a5fcd709a8a4b1a878ad567
C002 | sha | T5\cl_mainline_next_after1324_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1324_2.txt | 2e394e95d352aabc022ccc89e333f3f1a3141e9dc3fa39a900ff3a346066e108
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1325_keyan10\work\mt25.txt | 3ce0456d11c4582e8a82bf6ec6e391bd6f57959142f67848f0e540a4b75f33c3
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9731_10.4.42.241\stdout.txt | f2690a7e2347a0e8e05e9702599f0c5180e5fc11b470e8631f4ddfb51c349188
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9733_10.4.42.241\stdout.txt | 93c57fe4f9a97863f53871ebd7cb3082f34b45dcab980095a0ff0e8df47bb587
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9734_10.4.42.241\stdout.txt | 2f5335ab992ea04e5a84b10d40089b45c2319a8850b51a721a75e5657575418b
C009 | sha | T5\cl1325_keyan10\work\holder25.txt | b3542f94a455004fa0a225fd10ea232049c05d0b7f2530d407fdf0d99ad99bc3
C010 | sha | T5\cl_mainline_review_1324_20261218\REVIEW_CL1324.md | 5656b5684b1f1f531f54d5585ca8333ee9ff6dba3e8e91847976110153108997
C011 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C012 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C013 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C014 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C015 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9705_10.4.42.241\stdout.txt | 99e0b4a7ff1c906ed7a1090c7130a4fc17091aa87181f337e4152e73e66e8a78
C017 | sha | T5\cl1325_keyan10\work\wfpass25.txt | 606e8a7d908ae063289c4d4a3ac4fe24089ad93d8b8ef8211d1b22dd62ff1224
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9732_10.4.42.241\stdout.txt | b351e4671a70fd5a78cbd29d44bd7a813015f0871d15e9aae808632b68763953
C019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1325_mt\supply25.py | d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a
C020 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C021 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C022 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C023 | sha | T5\cl1325_keyan10\work\cl253r2.txt | 33187018f060e8c5f6733cb1edccf3dc489d252d43122de2b6050fa0673e7210
C024 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C025 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C026 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312015_139.out | 0f4cfef45758542c29c20fba70fcb7df4bd6152c59787b571d00328c906d9324
C027 | sha | T5\cl1324_wf_origin\operator24\schedule24\HANDOFF.txt | 33fcd8aeff2fb7716a34ac62a6c651a490d0a8a1d9c6b0fe074558c4988421ff
C028 | sha | T5\cl1325_keyan10\coord\registrar.py | 5c2a6e426f7af9aafe58efd1693590c8ba42833a969825a1b66ab9e356987481
C029 | sha | T5\cl1325_wf_origin\bridge25.py | a1fffe05100f8fd2ccc3f51d24735f65be520707beb9cbb3e93c744166a1cddd
C030 | sha | T5\cl1325_keyan10\coord\LAYOUT.json | 2c296057c48747b5efd5fade854560c404647a111b387ec38a9ec4858d6b9cb6
C031 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9735_10.4.42.241\stdout.txt | 15615ce0510aadb636bb93864c81c2e9f22bdb036906e60124aa412c4328263a
C032 | sha | T5\cl1324_keyan10\work\wf82_24.txt | 7845971d4318250a8c311a6847604e168611fdc4cd8936740d78ae8105388051
C033 | sha | T5\cl1325_keyan10\work\wf25.txt | 380b9e50080cc44fc1fdde6920cfb47a442385d2fda368311d255ce183b98e5e
C034 | sha | T5\cl1325_keyan10\coord_r2\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C035 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9683_10.4.42.241\stdout.txt | e6c814d7392d618223ef26daaada19498432e9e22030212c78ed1fc61b34a05a
C036 | sha | T5\cl1325_keyan10\work\bind25_01.txt | 37496b858a3dc8d3a30830faafe1b6b4f7e5081280991b998c7754fa7bd1ddcb
C037 | sha | T5\cl1324_hp_origin\budget24\amounts.tsv | 8f06b0810af11db84a46c090da16d846265cf8dac1f2c31f1b3c56a649339c5e
C038 | sha | T5\cl_mainline_next_after1323_20261218\NEXT_KEYAN10_AFTER_CL1323.md | d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd
C039 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9729_10.4.42.241\stdout.txt | 6e160cb65c906fef0194c7352f4cf2322f98fcbbeddf764ee47ab9ec0f6541d0
C040 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\cl1325_terminal241.sh | ce389baaf96dc76a1a92dca43b128904a8b53bcfd3f3ae1644730d12ead175a2
C041 | sha | T5\cl1325_keyan10\dense\closed_k6_25.py | ea30db4d304d069a85987b824ede14b6f0f32c345317326839cf85fa65f2ae56
C042 | sha | T5\cl1325_keyan10\work\verify25_01.txt | 2187766181d86fee216bf2cc744cd410a88149acc055808503d12a9debd2d06f
C043 | sha | T5\cl1325_keyan10\work\verify25.py | 7050edc073fafcc78f89ded337b8b1ab506fa53209819409f8fbde0546673fea
C044 | sha | T5\cl1325_keyan10\work\dreview25.txt | 9d4800f0ce1efe72ca9ca38507e5e757b28418a17119a3090a67421b1e055595
C045 | sha | T5\cl1325_keyan10\work\bind25.py | 1cb86c4cd02f7fcef48797bd606e64612f356d0a7e341a9d841936e5dd15b270
C046 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\runtime24.py | 1a646ce39ab616a50fc64637ab493858056f2d4e9eafe275b3b138b664578f80
C047 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\capture19.py | a35a709093f17400952ff4894faea46b85293f9755069906d4fe1c56fb32c512
C048 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C049 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C050 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\orthogonal19.py | 8a378fce97a758286a3f9bbf9635a975b0114d8d64fa38505623cefbcc643a7d
C051 | sha | T5\cl1325_keyan10\dense\k6r3\capture19.py | 879f8eccb8482805b78c9deb735098480c6883a1c23a157dd09e56c946eecbfb
C052 | sha | T5\cl1325_keyan10\dense\oracle\coverage24.py | a4c9238a8d855a282ef0e28b794bf73c50628098b1f6e590de034000928d68fc
C053 | sha | T5\cl1325_keyan10\dense\NUMERIC_OVERLAY.json | a54f35b5f135456d2706454d651f42c44f91774883f31044038c6c10b1bfb6c6
C054 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\GROUPS_CL1318.tsv | 55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952
C055 | sha | T5\cl1325_keyan10\work\cross25_01.txt | 034a5cbe2a7dfa0856d7798b2b697659af413d68b4b141c1c14f419285a55fcd
C056 | sha | T5\cl1325_keyan10\work\cross25.py | 24be75321cfcaf06ddb0864264b6b104b650cc74150d24c2affa239ac3746678
C057 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\fixed19.py | 9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553
C058 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C059 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C060 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\k6_pairs18.py | 612640d8dca5e0a8dfc355c03a3840fc8c2c1da84efd40a1af589e904ba77e7e
C061 | sha | T5\cl1324_keyan10\dense\t1_prepared\entry24_isolated.py | 6be66bfe2fdbd26b15f8609f7f3602e0b474c08a1c55f92a419e2655d725c856
C062 | sha | T5\cl1324_keyan10\dense\t1_prepared\registrar24_isolated.py | 6a9cc0120a091e6f156fa3ef3212bb61864a2231a821f94812c2106a79b80ff1
```
