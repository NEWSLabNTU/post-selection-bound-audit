# CL1324 独立复核｜第二个模型的正式结果还缺什么

Tier 2 - 若误判预算或接卡条件，会耽误一次性读数。以原始终态和有效许可纠正，本件仅供讨论。[C01] 7、95–107，[C08] 7–17
Action: none

**建议把 Wayformer WOMD 放在第二个模型的首位，同时把 DenseTNT 正控里重复训练的部分拆出来核算。** DenseTNT 已切源，K6 尚无完整首组回执。Wayformer 还没跑顺序对照 O，AutoBot 留出还没开 H。本轮无第二、第三个模型正式收益。现场截点为 2026-12-18 台北时间 13:58。[C01] 7、95–107，[C07] 1–3，[C11] 26–47，[C24] 1–6

## 1　DenseTNT 已经推进到哪里

| 核查 | 结论与依据 |
|---|---|
| 真实交付 | B3 于 10:14:28 联合验收，B4 于 10:17:12 成功关闭，B5 于 10:24:56 仅验来源，10:38:42 才启用统一 B。保留四步原收货，无需再次转运。[C04]–[C07] 各 1–3 |
| 原号 a02 | 初始化 I 为 615.420 秒。11:41:41 缓存就绪，13:58:23 进程 531296 仍在计算，未见预算决定、关闭、返回、外层退出或故障回执。两次观察之间平均约 7.83 个 CPU 核，读取计数未变，不能据此确定具体耗时函数。[C09] 1，[C10] 15–35、41，[C11] 26–64，[C03] 4–6 |
| 预算复算 | 48 小时内须满足 `ceil(I + 133.5 × G) + 7200 ≤ 172800`。完整首组 G 最多 1,235.84 秒。缓存就绪后已过 8,201 秒，约为该上限的 6.64 倍。若仍在首组，原 107 组方案已无法按预算继续。8,201 秒只用于排程判断，不能代填 G。程序在首组及独算收齐后才判预算。[C08] 7–13，[C12] 24–26、96–123，[C13] 141–159，[C03] 4–5 |
| 如何收尾 | 让 a02 按原逻辑收尾。若返回 `stop`，只承认计时，保留实际 G、峰值和完整退出。即使进程退出码为 0，也没有正控通过或失败的科学结论。禁止据此自动重发私表或进入正式读取 T1。[C08] 5–17，[C13] 146–159，[C14] 107–128，[C21] 76、101 |

### 两件工程问题，处理方式不同

**先改接收端的旧公式。** a02 写出的 `first_seconds = I + G`。完整结果接收候选 `closed_k6_24_r2.py` 第 36 行仍要求 `ceil(133.5 × first_seconds) + 7200`，把初始化多算了 132.5 次。本次 I 对应约 81,543 秒，即 22 小时 39 分。若沿用它接收完整结果，会误拒符合新公式的回执。该处只走完整接收分支，不能解释首组慢。建议由执行端按原批准的分项耗时和取整规则统一核算，用构造值核对边界，不碰在跑任务和历史回执。[C12] 24–26、96–115，[C13] 148–157，[C14] 115–121，[C15] 28–37，[C03] 4

**再把正控每组的工作量压回科学问题。** 我沿 a02 实际绑定查到三颗种子每组都会调用完整策略程序。除 N6、S 的拟合及四格交叉评分外，另训 `G_direct`、`P_del`、`G_rank`。仅这三项就是 3 颗 × 3 策略 × 5 外折 ×（4 内折 + 1 外折重拟合），合计每完整组 225 次，原计划合计 24,075 次。这是代码路径推算的拟合次数，实际完成量与耗时占比未查到。[C42] 1，[C43] 1，[C03] 2、11，[C13] 43–64，[C16] 73–99，[C17] 143–163、289–307，[C18] 16–27、670–700

四格评分代码确实接上了，当前零档下四格可相同，尚无植入与打断实测。沿输出追到恢复判据，我找到的是 W4、W2、过门集合、出手与打断记录，没有找到上述三项训练输出直接参与恢复判定的地方。调用过程还带有一致性检查，不能整段删除。[C19] 44–76，[C13] 25–41、74–105，[C20] 216–281，[C15] 50–78，[C17] 294–300

**建议只合送一次方法与成本决定。** 等原号收尾期间，先拆明每组必须运行的 N6/S 与仅供正式主读的对照。保留全窗、三颗、两策略、嵌套拟合、过门、四格评分、同抽打断、独算、故障检查和联合报告。保留正式 T1 的全部规定读数。验证分离后不改变主计算、随机状态和检查覆盖，再提出缩短正控的方案。先看能否保留现有组数，别按原样再开一轮 48 小时。[C21] 39、56–57、76、101，[C22] 31–45，[C08] 9–17

若仍超预算，原表末 7 组提供一个可讨论的缩减方案，含独立零档、3 个植入锚点及对应打断。它只能检查关键锚点的恢复与打断，无法保留 19 次零档极差、重复剂量曲线及原判据的全部含义。采用它须在观察非零档前另定判据，明示损失，不能把 7 组直接称为原 K6 通过。本件不批准改组或重跑。[C23] 2–108，[C13] 25–41，[C22] 35–43

## 2　接卡和正式首读怎样并行

| 主线 | 实况与最短下一步 |
|---|---|
| 241 MTR WOMD 06 | 13:58 已提交 5,116／5,858 窗、2,753,729／3,150,786 动作，GPU0 仍有两个计算进程。近 200／50 窗为 7.249／6.264 动作每秒，分别推算 12/19 05:10／07:34 完算。若验收另需两小时，约 07:10／09:34 有交卡机会，仍看原回读、全窗和 32 窗验收及实际空卡。[C11] 26–37、65–74，[C33] 4–15，[C03] 7–8 |
| Wayformer WOMD | #9705 证明入口已登记，13:58 同 PID 仍在等待。交接说明明确列出现场签发、核验和独占时段尚待落实。放卡前由现有原端确认谁在服务器上响应、采用什么已授权凭据，避免到点才发现需本机在线。现有材料还不能证明自动触发。净前向估计 11 分钟，含装载和回读的 120–150 分钟仅为规划。[C24] 1–6，[C11] 28–37，[C25] 7–54，[C44] 1–8，[C01] 96 |
| AutoBot 多对象留出 | 已准在 241 受理，实际 H 未开。13:58 全机可用约 69.71 GiB，低于 HP07 最低约 99.69 GiB。当前入口要求包括替代号在内的 K6 活动作业数为零，直至登记关闭。K6 即便只完成计时，确认退出、释放资源后即可按原条件核 HP07，无须等 K6 科学通过。72 小时是规划情景。[C27] 1–4，[C28] 104–133，[C29] 3–18，[C11] 31，[C03] 6，[C01] 97、116–118 |
| 139 MTR WOMD 07、08 | 本机 13:58 读取时，139 时钟为 13:54:44。07 C 达 2,567／5,858 窗、1,441,512／3,150,786 动作，四个计算进程。按同机近 206／55 窗各 7.705／6.086 动作每秒，以本机时刻外推约 12/21 03:36／19:59 完算。原 12/20 估计已有变化，维持验收后顺接 08。[C30] 1、6–24，[C31] 1–5，[C32] 1、13，[C34] 5–12，[C03] 9–10 |

**执行次序建议**　两项均就绪且 Wayformer 只差 O 和签署时，先做 O，核六路退出及 39 项绑定后立即交卡给 HP07。Wayformer 的冻结、时间戳和正式首读合送，CPU 读取与 HP07 仅在实际内存允许时并行。若只有 O 就绪，且确认不推迟 HP07，利用空档先做 O。若 O 仍有实质阻塞且 HP07 就绪，先做 HP07。新一轮 K6 不抢这段资源。Wayformer 首读的 12 GiB 检查随原申请一次解决，不能沿用 a02 特例。HP07 无标签配对也不能充当留出正式收益。[C01] 102–107、114–118、133–138，[C25] 41–72，[C26] 1–7，[C08] 3、15–17

## 3　论文应保留哪个结论

**AutoBot WOMD 应写「方向尚未确定，S 相对 N6 的优势上界低于预设幅度」**。原 W2 为 +1.209 mm，95% 配对区间 [−0.573, 3.070] mm，另一条 AF 带上端 3.466 mm，也低于 Δ_W = 3.789 mm。两条登记判读均为「丁」。本轮主表记录正确，摘要只写「未定」遗漏了阈值判断。不能进一步写成两策略等效。[C01] 12–14，[C35] 541–555、1923，[C36] 420、457，[C37] 31

- 三颗等权复算得到净多改善 +0.198 mm、净少损失 +1.011 mm。相对 N6 的正负贡献分别为 +27.819 和 −26.611 mm，未舍入值相抵得 +1.209 mm。54.430 mm 是先按每颗每场景取绝对值再平均，不是典型场景的收益。R 为 −18.182 mm，即 S 平均仍落后于看过结果再逐窗择优的校准与 N6。既不能由此断言能预先识别获益场景，也不能把点值拆分当作稳定的选择机制。[C38] 2–5，[C39] 2–5，[C02] 38–49，[C03] 3
- nuPlan 原留出 +3.794 mm，两条名义 98.75% 带都高于零，也都包含 Δ = 3.185 mm。校准基线及权重与 WOMD 有别。两个域的判读不能直接证明域间差异显著，也没有形成五模型结论。[C40] 2–3，[C41] 26，[C21] 56–57

## 4　把流程减到一次交代清楚

建议后续每轮只交一份 Markdown，只列新增数字、实际退出、阻塞与下一步。原始回执、脚本和数据表按需链接。摘要核对可以自动做，报告无需反复列文件数、重排旧表或生成 PDF。原端在已批范围内处理格式、资源核算和部署，改变科学判据、增加一次受限使用或突破原预算时再合并送审。[C01] 45–53、65–69、128–138，[C08] 7–17

---

**复核范围**　输入为本机交付包、旧汇总、冻结件、源码及两机只读行政记录。复核了 208 项索引、173 条摘要、包内 23 项，并沿签发记录核对 65 个数值程序文件。摘要一致只说明版本匹配。未重做云端比对，未重采样区间，未读真值、标签、逐窗研究数据或私表内容。未干预任务、联络执行端或消耗实验次数。仅本地复核目录新增本报告和核算底稿。时间推算均为场景估计。复算见 [脚本](check24.py) 与 [输出](CHECK24.txt)。[C02] 1–77，[C03] 1–11，[C10] 1–8，[C11] 1–25，[C30] 1–5

### 原件路径与 SHA-256（正文引用编号后为行号）

```claims
C01 | sha | T5\cl1324_keyan10\DELIVERY_CL1324_r1.md | db8a99ff6946eb34e55c04a48b788265ecc71b5939c3566b2ddfbc28fd11dc24
C02 | sha | T5\cl_mainline_review_1324_20261218\check24.py | d3525f012beb23a683af9e657e8cb9d02bb1fb3340a6768fab5ce4e57f6c871b
C03 | sha | T5\cl_mainline_review_1324_20261218\CHECK24.txt | 878b9354169d3687378971eea140bde23f18d32a739755203fe74bd1a22691b9
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9693_10.4.42.241\stdout.txt | 50f5b507c32c8eee8e264a26833567a8f5e52fd5f926ed38bb87e1ad8078b733
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9696_10.4.42.241\stdout.txt | 69b317719669e409d4d024b37c8a24e39d8b8e174b92a74f735d58d75f74cbab
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9697_10.4.42.241\stdout.txt | 1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9700_10.4.42.241\stdout.txt | 8f20b5d8c052533ea0f4c21a2fee3488177504f2ee3ce79a2467f9f6c2e988bc
C08 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\cached241.json | 1d16680cbefe5a6d73eda86aa720a2d498b77cc6af71e484cd633a68601da00c
C10 | sha | T5\cl_mainline_review_1324_20261218\OBS_241.txt | 70aa4da06ae9df259f95fb1bdb86cd5f313e8721ac404d9811e6aac7c0af3f7f
C11 | sha | T5\cl_mainline_review_1324_20261218\LATEST_241.txt | c5a4e280192781001cbc2b9c26de8713ebf9c75058d959e1fa0e52b8338d7720
C12 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C13 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C14 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\runtime24.py | 1a646ce39ab616a50fc64637ab493858056f2d4e9eafe275b3b138b664578f80
C15 | sha | T5\cl1324_keyan10\dense\closed_k6_24_r2.py | 2ad5a9fff58ad1e86cf697e9fb125acc0b2ed9696c5c0b6b725632021e71fc91
C16 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\capture19.py | a35a709093f17400952ff4894faea46b85293f9755069906d4fe1c56fb32c512
C17 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C18 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C19 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\fixed19.py | 9e3993808f289501776247d7820c321ec05bc0972ca74f13bfad7fbb22730553
C20 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C22 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C23 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\GROUPS_CL1318.tsv | 55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9705_10.4.42.241\stdout.txt | 99e0b4a7ff1c906ed7a1090c7130a4fc17091aa87181f337e4152e73e66e8a78
C25 | sha | T5\cl1324_wf_origin\operator24\schedule24\HANDOFF.txt | 33fcd8aeff2fb7716a34ac62a6c651a490d0a8a1d9c6b0fe074558c4988421ff
C26 | sha | T5\cl1324_keyan10\work\wf82_24.txt | 7845971d4318250a8c311a6847604e168611fdc4cd8936740d78ae8105388051
C27 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C28 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C29 | sha | T5\cl1324_keyan10\work\cl28_24.txt | 725b73d3e84222da0931d56938022ab9493e74da136ffc3e81d551fb97f82fb0
C30 | sha | T5\cl_mainline_review_1324_20261218\LATEST_139.txt | 30b86c0c66440f0f7d47a63bc577d64bb701935af9eaffd3d925bbbb16e2dad1
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312014_139.out | 72398a64795b3d799fe1f1a0d474bad8826f851999e1c492c647dabcc1ae57d6
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312013.out | 8230d5f2d97dd3ec8a994f0a47cb2d797c078a78361a269da93de36b58888b83
C33 | sha | T5\cl1324_keyan10\work\refresh24.py | d81e4d169434b60e93cf194b1ff2eaac6fcb187056d60ae81f06b498e3327f9d
C34 | sha | T5\cl1324_keyan10\work\update139.py | 6c6337916151082bc98fc524d0436174f5f3d71ebedbbd4a430002fb89fac66e
C35 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C36 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C37 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C38 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C39 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C40 | sha | T5\cl1303_keyan10_mainlines\paper\BOTH.tsv | 881e022f5ba664bec7ef0ea352c4ad14b5f31449bd9979cb08b0d311fb2235ae
C41 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C42 | sha | T5\cl1324_keyan10\dense\grant_a02.json | bcab549e2c1bd982922a8c476040ed7cdcccee91bf0f02262203b42cdd84c69c
C43 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\FILES.json | 60863b71943673c6c7a2e8874e6c4f043768d4324bfb393170a550e0f28fd384
C44 | sha | T5\cl1324_keyan10\work\rv54_24.txt | d63fe91b6050f1c950ddbbb6422daadc8964bc59a65cc0a726b1166a5702ba9c
```
