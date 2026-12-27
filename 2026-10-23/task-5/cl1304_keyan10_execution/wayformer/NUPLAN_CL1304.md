# CL1304 · nuPlan 两线接入与单项操作申请 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 01:33 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]


## 真实依赖和新增修订 [C005][C006][C007]

目标是用冻结开发端策略验证留出上的校准、方向修正与选对象增量，排除输入错位、批次与架构差。241 优先 A、确认不可用才采用 B，签收证据仍缺，三令未发。新保管职责只管桌面记录。现有设施接入估 A 1–2 人日、B 2–4 人日，三颗四线程 CPU 盲终拟合逐令不并发。CL1267:37–48 旧情景为 3×8＋2×0.5＝25 小时，另给合并与审批排了14小时；都是预算，等待和实速未知。[C008][C009][C010][C011][C001]

1. 现定位 142 的 38 个必需源码和另一个候选 run_stage_b_r6.py，TREE142 给绝对路径与摘要。用 Z21 承接 r3、C13 叠 r4，补入原转换、入口、历史、合法性与计数代码。UU16 从 C12:118–124 提取所需集合并静态逐一查得。尚缺现场完整树、所有动态导入、解释器、加载库、CPU 和 GPU、足额空间、隔离输出和真实许可。对照 C12:143–152，核销模块导入早于后置搜索路径设置，可信引导须预先只读固定路径，检查实际模块来源、缓存与重名，禁止让命令行自证。[C012][C013][C014][C015][C016][C017][C018][C019][C005][C006]
2. 非速度名单有可追溯的**候选输入**。UU10:15、UU12:41–57 的 e0a2073f… 选取摘要只钉 243 个录制及车日配对，不能证明另生成的 JSON、城市、DB、车辆或日期。获准后由名单端核原选择、录制—车日、城市及车和日期字段来源，与准入清单和独立 SQL 共同键逐一对，窗口身份取原录制、锚时与中心，L 取同缓存外部候选数。无合法来源就停，不从名字猜，不借 AutoBot 的旧许可。[C020][C017][C021][C022][C007]
3. 本轮发现 r4 第76–87行对 vehicle、date 只验非空。USES 在 actions 与 bridge 的 Batch 直接访问中未见用于决策，但不能据此删字段。METADATA.diff 与 apply_session_r5.py 加两列对已签名单的核验，若名单缺列拒绝。采用时须替换 TREE142 中 apply_session.py 的摘要，名单与第13项同步重绑。静态补丁不授复读。速度仍按 I10:341–347 同遍历取自车锚点35、36分量，三颗逐字节复核；全窗使用，P_diff 的位置差分不变。[C007][C023][C024][C025][C026][C027][C028][C029]
4. 同一可信会话核每阶段单独授权、access、done、STOP、原清单和批准比较。build→compare→project→06→07→08，按顺序重开投影、索引、表头、控制及实际账。新头必须声明 04r5-r1，混入旧布尔拒绝，旧开发 True 保留。另签 CPU 套用，核销最先，六个前序再验，逐颗首成和独立归档、转运、模型、盲件、实际投影一致后由内部构造一次 handoff_ctx，三份同域隔离暂存齐才可对账，部分未知冻结，绝不自动发布。独立许可端、实际名单、接收端和受控部署未证。[C014][C030][C031][C032][C007][C025][C027][C008]

## 可分开审阅的签署范围，不是即时执行令 [C033][C034][C035][C001]

|项|拟请签的最小用途和结束条件|
|---|---|
|E-A|142 GPU1 整卡120分钟，仅 UU01:12–15 独立模拟根、三颗同序、101 个固定合成历史窗和经批权重。100个满槽正 L 按1至4各25，另1个 L=0 仅一名非目标，每颗10,952动作。可验 T5、满槽、单删后未满槽同步、短尾和 L=0 排除；不能验 L=0 未满槽原生同步、该窗 T5、真实签收或正式套用。不改名单、不注入故障、不计正式号。[C033][C036][C037]|
|E-B|另一根，142 GPU0 MIG 与 GPU1 各15分钟，仅原开发31窗、每颗每卡54,354动作，同权重、同输入和实际批行。比六路、概率、首选、前30与全长、A 动作等权和 W 窗内最大后窗均；按原规则记录，不添新线。缺窗或构建不一即停。两项各一次，不相互放行。[C033][C038]|
|P|当前不暂停。若短期确需让卡，先确认用途是演练还是正式。CL1207:24 只针对主线正式留出前向，不能借给演练。P00 的演练用途须另签。实际仍为 a0001、未见验证测试、演练已齐且互斥获核，才可按另签令在首个合格轮末停一次，保留请求与发布证据、退出12、子进程清空和交还。不得伪作事故。[C034][C039][C036][C001]|
|R|另签恢复。原 a0001 是父，核末轮、同支链、文件及张量、随机状态、顺序、配置、累计预算与副本，专用恢复入口核原请求，空闲 a0002 才能接，不删除父请求、不借旧看守。若以后再为正式前向申请暂停，须按当时活动父号另裁，一次例外不复用，例如 a0002→a0003。自然完成不办暂停恢复。[C035][C034][C039][C036]|
|正式|隔离部署与第13项、留出修订适用域、7b、三颗正式前向、受控套用分别放行。训练尝试号不作为前向号，演练另根，正式六阶段各核原许可，套用首次 attempt=1。任何访问或退出不明先对账。[C007][C014][C020][C001]|

独立 T5 硬门保持。旧固定置换只记数值和首选；修订04 r5 对非恒等序须有独立输入变化见证，原生及适用单删才做同步，至少两个占用非目标。六路同号前30帧最大平面欧距 ≤1 mm 且首选不变，等号可过。真实引导和隔离副本未验，不将静态结果记为演练。[C040][C041][C037][C031]

01:32:22 的 /tmp3 可用 1,305.362 GB，182,540,074 个 inode。沿 UU10:33 低压力算例留约109.45 GB，高压力仍差约90.55 GB，不能签容量。前次含 /home 的查询超时，本次只取任务盘。142 接入核定约1–2人日，可与 241 服务并行。E 两项如同窗顺排占墙钟135分钟，共150卡分钟。正式起点取实际释放、E 结论、241 三颗及合并审批、142 构建和各阶段许可中最晚者，另加历史前向约12小时、套用、独核和评分等待。[C042][C043][C020][C033][C001]

## MTR nuPlan　07 继续，08 暂缓 [C044][C045][C046]

- 科学签字 A 覆盖 §8.6 及相应依赖，分开看后续操作。06 已完训，开发正式账及单行证书 2,915 窗、2,563,170 动作，K4 双卡18,832动作一致，V 全量相同、R 2,484,681 行最大0.048 mm、首选变化0。K4 同摆放不证明正式128与单行相同。核原比较与各噪声终态、资格、物理动作和控制，按实际范围办开发读取、供体、投影、独算及盲拟合，冻结后另办留出，不把开发数作留出。[C045][C044][C047][C048][C049]
- 07 在 142 GPU1 的 a0001，01:32:22 第6/40轮 batch 3860。实际 epoch005，步13790，摘要前缀 5fb4c92c，连回004，头与日志匹配范围见 SS40:55–68，未重新打开权重。用第6轮首批至当前已耗约3,433秒，余35轮总长扣该段，按最近一轮10,419和近四轮10,534秒，约12/20 05:53–07:00自然终训，另计收尾。若其余均齐且自然释放后再演练，最理想当日08:08–09:15后接前向、20:08–21:15算完；此下界不含审批与其他等待。[C042][C043][C050][C051][C052][C001]
- 08 a0001 退出12，保留第1轮步2758。CL1250:10–16 只准短测，曾有共享磁盘竞争。旧归还与绑定保留，恢复须另签排程、原证据、承接及放行件，现场复核后才可办。07、08 两颗都要终态、开发正式和单行证书及对应控制，再按登记及适用门交联合。06 证书10小时25分是旧单颗代理，余两颗按同速仅证书约20小时50分，不能替代正式及后续总预算。当前可锁三颗共同键、两种批表、配置谱系、评分接口和验收清单，未获权不补算。[C046][C050][C048][C045][C001]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

AA00 [C001]　H91 [C002]　H92 [C003]　AA05 [C004]　UU16 [C005]　UU17 [C006]　C05 [C007]　HH45 [C008]　B00 [C009]　B10 [C010]　UU02 [C011]　Z21 [C012]　C13 [C013]　C12 [C014]　F75 [C015]　F41 [C016]　UU12 [C017]　UU13 [C018]　UU14 [C019]　UU10 [C020]　Z13 [C021]　UU03 [C022]　UU18 [C023]　UU19 [C024]　UU20 [C025]　F50 [C026]　C11 [C027]　C01 [C028]　I10 [C029]　Z06 [C030]　Z11 [C031]　Z10 [C032]　UU01 [C033]　P00 [C034]　R00 [C035]　C06 [C036]　F00 [C037]　WW34 [C038]　UU08 [C039]　F04 [C040]　F05 [C041]　SS40 [C042]　SS41 [C043]　MM10 [C044]　MM01 [C045]　WW33 [C046]　MM07 [C047]　MM08 [C048]　Q13 [C049]　SS27 [C050]　DD22 [C051]　DD23 [C052]

```claims
C001 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\REGISTER_CL1304.tsv | f7d6950ccdedc9b3584db2d0e480900b40c46009444c94921f68a35daa687795
C005 | sha | T5\cl1304_keyan10_execution\work\modules4.py | 2a51351e66d4e3f07af94b82323baf9c975508410c5303f49c4db7d580fcc673
C006 | sha | T5\cl1304_keyan10_execution\wayformer\TREE142.tsv | 8c3df7f7522ed8f9f746844e229f7535485366e0e47e78dce58f17babeaf2448
C007 | sha | T5\cl1303_keyan10_mainlines\wf142\apply_session.py | cdf50740723759fa4bfdd0ac91aacb9a4ccaa9b28cc76d7879edc0656a98f46f
C008 | sha | T5\cl1304_keyan10_execution\auto\SITE_CL1304.md | b848b09c357771fc3227de0640005bf636f6437151332b0480e1f76013ee17a5
C009 | sha | T5\cl1293_wf241_exit_archive\REVIEW_CL1293_B_ORDERS_r3.md | cfcfc451c3138d232d8041ce19f8069d32a202ac54bb7cd59f5ab524612981f4
C010 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C011 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C012 | sha | T5\cl1302_keyan10_preparation\wf142\MODULES.tsv | c3dd8d569311507722acf1eabb6e41a90e2fab1c03d4edf293efbafb8d62ddce
C013 | sha | T5\cl1303_keyan10_mainlines\wf142\MODULES.tsv | 0d36c243f556287ea266030e34f3686e0ed5caf43c4c732b8575cb92e320cc54
C014 | sha | T5\cl1303_keyan10_mainlines\wf142\phase.py | 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
C015 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\build142.py | 88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13
C016 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C017 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\convert142.py | 3acd0b6b3c2bc6da725ff67bcdcfa6c32eafbbc79b3605f1a74821fe64337897
C018 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\eligibility_v1_0_1.py | 0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945
C019 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\registered_counts.py | c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9
C020 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C021 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\census.py | 234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635
C022 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\DISPATCH_CL1206_WF_NUPLAN_7B_BUILD_KEYS_AND_MASKS_142.md | 32a56fd160123cf627927cd0df62255e5f4812212a5ced544e9596bf1efc535a
C023 | sha | T5\cl1304_keyan10_execution\wayformer\USES.tsv | a68ccfb8da3588e476849f857d269f86b270cfc08ab60e1744fdf6958c7ece47
C024 | sha | T5\cl1304_keyan10_execution\wayformer\METADATA.diff | 18835b8966cdb766c19cbea407bc24fcc291772b97649a24f0f24d6048022147
C025 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C026 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\apply\actions.py | 6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68
C027 | sha | T5\cl1303_keyan10_mainlines\wf142\bridge.py | 94bebd9f4213b53d8970a01659cbf4b2eb57585096da573268a224e676397e14
C028 | sha | T5\cl1303_keyan10_mainlines\wf142\speed.py | 3976bbd4228b538e8db5454ed7339604b8fc657cc52a0797cf3944c649198cac
C029 | sha | T5\wayformer_posttraining_ports\policy31\features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
C030 | sha | T5\cl1302_keyan10_preparation\wf142\r3\host142\forward142.py | d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
C031 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C032 | sha | T5\cl1302_keyan10_preparation\wf142\REVIEW_CL1302_142.md | a7740a50a49bfcbbae1083665345f7ebc152c1040d30c7238f9e73e082f75b2a
C033 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
C034 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_PAUSE.md | b734bb71e7025b3d5b179ec40f2e9cbbf717a7adb5993177fcc3bcbc1463139c
C035 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_RESUME.md | 9d7b5a15c17c17dc517f95d71dde35e67e5413c8025c946b02565e6650c20970
C036 | sha | T5\cl1303_keyan10_mainlines\wf142\DEPENDENCIES.tsv | d585ff49cb41cec2887b23d2d53550d67c99a6acd8727405b024606863392f32
C037 | sha | T5\cl1295_wf142_control_resume\REVIEW_CL1295_ENTRY_r2.md | d3ea03c3318835e552afbe3d07fc13020da63c81e833cd6ce041cac973f786a6
C038 | sha | T5\cl1285_wf142_code_and_slot\REVIEW_CL1285_WF_7B_r3.md | 4f4311e32503c00fb88be4370660fb0b35be8452ca89bbedd234bd7398d87728
C039 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C040 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C041 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C042 | sha | T5\cl1304_keyan10_execution\work\obs142status.txt | a42aed97de028fa47424c32914baa0b1d4670807e8b7029f233c6a28595b607e
C043 | sha | T5\cl1304_keyan10_execution\work\check142status.sh | e865ea898130bfe54c32c0c338009697855d051e10cf197fbf637a28becad72e
C044 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C045 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C046 | sha | T5\cl1250_mtr142_mig_io_readiness\GATE_CL1250_MIG_IO_AND_FINISH_r3.md | a93254c699595b9950c90fd1593f45343aa3c6a032b891c878dd196cd1940ac4
C047 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_FORMAL_S06_END_20261212.md | c1005f967f5b507b91925f4e8cfa5398724e9fe0c405796f8a5c971c91ff9f50
C048 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | fb3b310705df54e5a37a14d33c94503686f69e2981226518f9507cfcecf2b368
C049 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C050 | sha | T5\cl1304_keyan10_execution\work\obs142full.txt | f8388f96d2f116588010635ab1c9474c24ab91cfb1b5e61bbc9caab144a27e78
C051 | sha | T5\cl1304_keyan10_execution\work\eta4.py | 326045a336b346642d81e7abfe60b1f47b1ef200cbb9b11451efb222bc0f9691
C052 | sha | T5\cl1304_keyan10_execution\work\early.tsv | 657da95b5671d9bf19c5f81ee6127c58323e30bdf6a137846d23326953bf2c31
```
