# 给科研（10）｜CL1324 后的并行推进指令

Tier 3 - 误用一次性授权会损害论文证据。以原号、原权限和真实回执为准，受影响的步骤单独处理。[C01][C06][C18]
Action: none

科研（10），我同意这轮独立复核的意见。**本轮优先争取 Wayformer WOMD 的正式首读，DenseTNT 和 MTR WOMD 谁先就绪谁先出数。AutoBot 多对象留出同步推进。** 第二、第三个模型有了获准报告的结果就立即交，负值、未定和缺格都照实保留。不要等整轮材料齐全。[C01] 5、33–38

收到后先按最新原端回执更新状态，已经完成的直接沿用。以下为协调优先级和处理原则，原执行单继续有效，不新增真实读取、私表使用、重跑、改组、预算或对外发布许可。[C03] 95–128，[C06] 3–17，[C07] 12–18

## 一、现在同时做三件事

| 责任方 | 立即推进 | 我下一次要看到的结果 |
|---|---|---|
| 241 Wayformer 原端与科研（10） | 放卡前接好服务器实际签发和收货，准备冻结及首读 | WF-O 三颗实收后立即合送正式首读。若未执行，点明哪个实际条件还缺。 |
| DenseTNT 原端与科研（10） | 收 a02 原号，同时修预算接收端、精简正控，准备 T1 | 实际首组耗时、预算决定、退出和资源释放状态，外加精简后可执行的成本判断。 |
| 241 原保管端、CL253 与科研（10） | 同步落实 HP07 受理、内存和连续时段 | 三颗 H 的实际核验结果及首批配对进度。未开件就报具体缺口及解决时间。 |

三条线只在资源确实相冲时错开，科研（10）负责协调接续。已批准的服务器任务由原端自主收尾，本机只收通知。必须本机在线的既定密文中转单独安排，不把我的电脑变成常驻调度器。[C03] 102–118，[C05] 29–43，[C07] 6–18，[C18] 1–4

## 二、DenseTNT 先修公式，再减少每组重复计算

**保留统一 B 和 B3、B4、B5、切源实收。** 不再转运或切源。a02 按原逻辑收尾，不中途换程序。交回一次性初始化 I、首个完整零档含独算及回执的 G、峰值、真实预算选择和最终退出。缺哪项就写待收。若为 `stop`，即使退出码为 0 也只算计时完成，不能据此判正控成败。若为 `full107`，按原批条件继续，若与耗时证据矛盾，先核原号，不另起作业。[C01] 12–15，[C06] 3–13，[C10] 141–159

**预算修正属于已裁定的工程适配，直接办。** 对齐[实际生产端](D:/Codex/2026-10-23/task-5/cl1324_keyan10/dense/numeric_a02_r2/budget21_r2.py#L96)和[完整结果接收端](D:/Codex/2026-10-23/task-5/cl1324_keyan10/dense/closed_k6_24_r2.py#L28)。a02 规定 `ceil(I + 133.5 × G) + 7200 ≤ 172800` 秒，`first_seconds = I + G`，不能再将初始化乘 133.5。两端沿用同一整数纳秒取整规则，保留已耗时间、有效期和资源检查。用构造值即可核对，I 为 60 秒、G 为 1,240 秒时应得 172,800 秒，G 再加 1 纳秒应得 172,801 秒。仅核变动及下游，不改原回执，不消费实件。此错误影响完整验收，解释不了首组慢。[C06] 7–13，[C08] 24–26、96–121，[C09] 28–37，[C30][C31]

**同意精简 K6，先保留科学方法和 107 组设计。** 当前每个完整组还会训练 `G_direct`、`P_del`、`G_rank`，按三颗、五外折及每折四内拟合加一次重拟合，合计 225 次。这是调用量推算，耗时占比未实测。沿真实调用核清这些输出对 W4、W2、过门和恢复判定的依赖。确认无影响的训练从重复正控中分离，正式 T1 保留全部规定对照。不要整段删掉一并执行的 K1、K2、K7 检查。[C01] 21–25，[C11] 73–99，[C12] 143–163、289–307，[C13] 670–700，[C14] 39、76、101，[C32][C33][C34][C35]

- 优先用既有证据和本机合成输入核对差异，确认 N6、S 的拟合、随机状态、选择、门控、四格交叉评分和独算保持一致。保留全窗三颗、同抽同剂量打断、衰减、联合报告、故障检查和原恢复判据。19 次零档极差只作筛查，M 只描述。[C10] 25–105，[C15] 35–43，[C26] 44–76
- 若 a02 预算停止，把精简差异、耗时依据、新号所需私表次数、预算和自动停续条件**一次合送**，不原样再申请 48 小时。若仍放不下，再说明缩减到原表末 7 组会失去哪几项证据、拟用什么判据。**本轮未批准改成 7 组**，不得看非零结果后选方案。K6 实测获验后马上合送 T1 及对应私表用途，准备工作现在做。[C06] 5–17，[C07] 12–18，[C14] 76、101，[C16] 2–108

## 三、241 的交卡与正式首读

**放卡前。** #9705 证明 WF-O 已登记等待。现在确认放卡事件由谁接收、谁按原权签发、谁核对退出，落实服务器实际调用。复用已核的 81 件绑定、WF9、人工正控和六件训练私表。把 CPU 首读的 12 GiB 进程检查与实际内存安排一并核清，若需调整随首读合送。DenseTNT a02 的 32 GiB 特例不外推，CPU 检查也不拖住 O。[C03] 96、109–118、133–138，[C17] 7–60，[C27] 1–7

**交卡时。** 以 MTR WOMD 06 的 F/C 退出、原回读、全窗和原 32 窗验收、GPU0 实际空闲为准，暂不共卡。12/18 台北 13:58 的 5,116 窗实收，按近 200／50 窗速度及两小时收尾假设，约 12/19 07:10–09:34 有交卡机会。用新进度更新，不能按钟点开跑。[C01] 33–38，[C25] 7–8

| 放卡时的事实 | 直接按原批准顺序办 |
|---|---|
| 两项均就绪，Wayformer 只差 O 和签署 | WF-O 先做，核实六路退出、39 项绑定及交还，立即交卡给 HP07。不得占卡等签字。[C03] 102–105，[C17] 41–59 |
| WF-O 尚有实质阻塞，HP07 已就绪 | 先做 HP07，Wayformer 同步补缺。[C03] 102–105 |
| 仅 WF-O 就绪 | 计入装载、回读和交接，确认不会推迟 HP07 即做。11 分钟只估净前向，全流程原预排 120–150 分钟。[C03] 96、105，[C17] 48–54 |

**O 收齐就合送代码冻结、时间戳和正式第一读，分项生效。** 冻结、首读及对应表用途均生效后，按原号逐颗读取一次，同次核 5,867 件资格、九例外和 5,858 成功窗。CV 配对带上端严格小于零才使用该颗训练表及 12b。零颗过门留缺，一颗只报该颗，至少两颗按原规合并。保留原生 ADE/FDE、空集、弃权、双基线和独算。CPU 读取获准后，只要和 HP07 的实际并发资源兼容就立即做，无需等配对结束。[C03] 96、102–114，[C17] 41–73

**HP07 等 K6 退出释放资源，无须等其科学通过。** 由科研（10）在 241 逐项预记、独立受理和对账，保管端执行，CL253 供核。确认含替代号在内的 K6 均已退出，至 HP07 登记关闭前避免重叠。13:58 可用约 69.71 GiB，低于当前最低约 99.69 GiB。重核实际可用内存、并发承诺、分阶段峰值、显存、配额、描述符、隔离和连续时段，勿重复扣已计内存。72 小时只是规划。新 K6 不抢本次接卡。[C01] 35、38，[C18] 1–4，[C19] 104–133，[C20] 3–18，[C25] 6

HP07 原号未用且条件齐即执行。三颗 CPU 同次核准 H 后，按原序各用一次权重。原摆放 O 与统一摆放 U 各 9,446,433 个基础动作，U 重选最多新增 36,729 个。分列 H→O、O→U、H→U，交首批动作数、实速、峰值和完算估计。独算 k＝2、3、5 的 S_k−N6 与 S_k−S 点值偏移界。无标签配对不能判定真实收益或双带，正式 Q6 另批。[C03] 107–108，[C05] 29–37

## 四、立即纠正 AutoBot WOMD 原判读

**[上一版指令第 47 行](D:/Codex/2026-10-23/task-5/cl_mainline_next_after1323_20261218/NEXT_KEYAN10_AFTER_CL1323.md#L47)的“保留原未定判读”由下句替代。** 只纠正后续摘要、台账解读与论文措辞。保留原始记录及正确主表，不重开旧表、不重算、不重启多对象实验。[C05] 47，[C21] 541–555、1923，[C22] 420、457，[C23] 31

> AutoBot WOMD 单次替换 S 相对同信息输出修正 N6 的 W2 为 +1.209 mm，95% 配对区间为 [−0.573, 3.070] mm。方向尚未确定，但该区间上端及 AF 带上端 3.466 mm 均低于预设 Δ_W = 3.789 mm。两项原判均为「丁」。

不能据此宣称等效、收益为零或 N6 已胜出。净多改善 +0.198 mm、净少损失 +1.011 mm 和事后对照 R 为 −18.182 mm 均属描述性结果。保留逐颗异质性。nuPlan 原留出 W2 的两带均高于零且包含其 Δ，不据此声称域间差异显著。[C01] 42–45，[C24] 2–5

**五模型随各自已获准的读数出表。** 逐颗及合格合并报告 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1 与适用的原配对带和判读。沿用同支持的正负部与逐窗事后二选一对照，先保主表，补充量缺失单列。AutoBot 留出优先用旧汇总及获准后的 Q6 同次补算，不追加访问。[C03] 120–128，[C05] 56–64

## 五、其余主线及交付方式

139 的 MTR WOMD 07 继续原跑，验收后无共性停因且资源满足即由服务器接 08。近两段吞吐推算 07 约 12/21 完算，按实收更新。142 的 MTR nuPlan 07 自然完训，08 不恢复。Wayformer nuPlan 7b 三令暂停。243 的 NDPNet 保留原账和 V，噪声暂停，无噪声主读独立准备。133 不跨数值环境调换。辅助只用主线用不上的卡。[C01] 36，[C03] 98–100，[C05] 42–43

工程问题在本组资源和已有权限内直接解决，复用成功路径，只复核变化及受影响部分。收尾按权限清理已核无依赖、可恢复的冗余件，保留唯一原件、关键日志、失败记录和恢复映射。改变科学判据、受限用途、正式读数权限或成本上限时再合送，谁先就绪谁先报。[C05] 64–68，[C07] 12–18

**以后每轮只交一份 Markdown 报告，不生成 PDF。** 先报新增正式数字，再用一张表列实际启动与退出、当前阻塞、接手人及下一步预计时间和依据。原始表格和回执按需链接。别重复排旧表或罗列文件数量。完整交付直接给我，由我转主线总表复核。

---

核对入口为 [CL1324 原报告](D:/Codex/2026-10-23/task-5/cl1324_keyan10/DELIVERY_CL1324_r1.md)、[相邻回执](D:/Codex/2026-10-23/task-5/cl1324_keyan10/CLAIMS_DELIVERY_CL1324_r1.txt)、[独立复核](D:/Codex/2026-10-23/task-5/cl_mainline_review_1324_20261218/REVIEW_CL1324.md)、[复核回执](D:/Codex/2026-10-23/task-5/cl_mainline_review_1324_20261218/CLAIMS_REVIEW_CL1324_2.txt)。沿用 CL635 与 v6。下列路径只定位本机协调依据，既有服务器任务沿各自原单执行，本件不另发执行票据。[C01][C02][C03][C04][C28][C29]

```access
CHECK | pc | T5\cl_mainline_review_1324_20261218\REVIEW_CL1324.md
CHECK | pc | T5\cl_mainline_review_1324_20261218\CLAIMS_REVIEW_CL1324_2.txt
CHECK | pc | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md
CHECK | pc | T5\cl1324_keyan10\CLAIMS_DELIVERY_CL1324_r1.txt
```

```claims
C01 | sha | T5\cl_mainline_review_1324_20261218\REVIEW_CL1324.md | 5656b5684b1f1f531f54d5585ca8333ee9ff6dba3e8e91847976110153108997
C02 | sha | T5\cl_mainline_review_1324_20261218\CLAIMS_REVIEW_CL1324_2.txt | f84b9fae0736ad8326fa28f897aa14c4a06514e1e0011b8fe9a0ccc9b997f73a
C03 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C04 | sha | T5\cl1324_keyan10\CLAIMS_DELIVERY_CL1324_r1.txt | 552e701bb54ed267a5dd282c29bf8cdf52fdc37447abc97ce4efce7e9df054be
C05 | sha | T5\cl_mainline_next_after1323_20261218\NEXT_KEYAN10_AFTER_CL1323.md | d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd
C06 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C07 | sha | T5\cl1324_keyan10\OWNER_E9_24.txt | cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c
C08 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C09 | sha | T5\cl1324_keyan10\dense\closed_k6_24_r2.py | 2ad5a9fff58ad1e86cf697e9fb125acc0b2ed9696c5c0b6b725632021e71fc91
C10 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C11 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\capture19.py | a35a709093f17400952ff4894faea46b85293f9755069906d4fe1c56fb32c512
C12 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C13 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C15 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C16 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\GROUPS_CL1318.tsv | 55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952
C17 | sha | T5\cl1324_wf_origin\operator24\schedule24\HANDOFF.txt | 33fcd8aeff2fb7716a34ac62a6c651a490d0a8a1d9c6b0fe074558c4988421ff
C18 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C19 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C20 | sha | T5\cl1324_keyan10\work\cl28_24.txt | 725b73d3e84222da0931d56938022ab9493e74da136ffc3e81d551fb97f82fb0
C21 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C22 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C23 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C24 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C25 | sha | T5\cl_mainline_review_1324_20261218\CHECK24.txt | 878b9354169d3687378971eea140bde23f18d32a739755203fe74bd1a22691b9
C26 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\fixed19.py | 9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553
C27 | sha | T5\cl1324_keyan10\work\wf82_24.txt | 7845971d4318250a8c311a6847604e168611fdc4cd8936740d78ae8105388051
C28 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C29 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C30 | line | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 100 | contains "total=quote(self.init_ns,group_ns)"
C31 | line | T5\cl1324_keyan10\dense\closed_k6_24_r2.py | 36 | contains "math.ceil(267*t/2)+7200"
C32 | line | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\capture19.py | 93 | contains "policies.smoke if short else policies.run"
C33 | line | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 156 | contains "core.nested(d, lab, si, name, cfg, fits)"
C34 | line | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 88 | contains "return dict(cells=cells,passing=passed,choices=choices,moves=moves)"
C35 | line | T5\cl1324_keyan10\dense\closed_k6_24_r2.py | 77 | contains "['cells'][seeds,v][metric]"
```
