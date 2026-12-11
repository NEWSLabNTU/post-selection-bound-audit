# CL417 暴露对 dev 评估走查

Action: none

级别 3。正式 F3 和评分各花一次用途登记，先冻结科学、源、现场与恢复边界。241 已用旧 CL770 B7 钉住的 UniTraj Python 完成生产调用链的 CPU 合成演练。正式运行身份、授权、权重/GPU 与受保护原件仍须按表闭合。[C01][C02][C03][C04][N01]

## 1. 人员、进程与现场

协调方绑定真实候选和独占根，确认 B3 历史证据、每臂用途、P6、封存和评估资源。独立复核方核验源、进程加载、读入和消费顺序。负责人按每次各自的确切适用范围签认。执行方用冻结入口与日志包装器，按证据清单保存首次回执、停止原因、退出和写后保护证据。[C01][C02][C03][N01]

241 实测 Python 3.10.22、NumPy 2.2.6、h5py 3.16.0、HDF5 2.0.0，来源为已登记的 `unitraj_cu128` 环境。系统默认 Python 3.10.12 缺 h5py。CPU 验收在私有临时根内运行，外层一个前台作业，`entry.py` 在隔离 Python 中起一个受限 worker。worker 逐阶段写证据，原 CL149 和 CL131 评分加载器实际加载同一路径和摘要的 CL100。相同文件、实际 callable 及 PID 的见证代替阶段之间盲信导入状态。真实 GPU、自带 CUDA 依赖、权重和许可路径需在正式绑定点确认。[C04][C05][C06][N01]

## 2. 逐步走查

| 原 WALK 行 | 现行步骤和入口 | 产物、消费者与失败处置 | 241 CPU 合成／正式待核 |
|---|---|---|---|
| 0 | P6 在新输出前绑定同一正式清单，核根的解析、归属与独占创建。现有 `entry.launch` 对已生成的独立基线先核。 | `parent_control/P6_before.json`，进程才启动。清单或根冲突即停，保持现场。 | 241 stand-in 前哈希及故障已验。正式三地凭证、保护挂载和批准输出根由协调方绑定。 |
| 1 | 先按每臂确定候选、epoch 100、删表、配方与正式运行环境。由 CL131 `ledger.run_ledger` 生成台账，依照原入口 B128、磁盘 10% 比例限制和严格元数据。 | 台账 `HEADER.json`、索引和分片，给 identity、A1、A2、score。末件身份、源或分片不符则停止。 | 原 CL131 台账与分片已验。合成底层为 `ForwardFixture`，CPU，不加载 AutoBot 权重。生产模型配置、权重 SHA、GPU、环境和完整账本另核。 |
| 2 | 原 `cache_build.t1_compare`、`ledger.run_window` 和 `invariants.run_all`，核每窗身份、批大小、cache 和工具、T1–T5、置换、批次翻转。 | `identity/identity.json` 与阶段回执，B3/F3 的先决证据。超限或原管线重复对照不一致停报。 | 合成底层跑过原 CL131 数值路径，T3 为其原内置部分。完整 CL135、CL143 自检、正式阈值输入与 GPU 数值待现场。 |
| 3 | 比较正式 M_Y 训练暴露顺序与冻结名单，核两臂 run/config 和平台声明，关联 CL652/CL767。 | 真实无标签核对回执、差异和范围。错误或变更须交裁定。 | 初始参数一致、前 73 行及 M_X S1 全程验收沿原件。M_Y 全 100 轮暴露日志和两臂平台逐项比较待独立范围。 |
| 4 | 在进入任一 F3 前验第一层安全键、输入清单、预承诺、代码摘要和三正式种子 B3。每臂、每用途登记先定稿。 | `preaccess.json`、`B3.json`、真实登记及访问根，供两阶段 F3/评分。历史查不齐、授权或用途错即停。 | 241 用三个合成身份的原生生成切片。正式三种 B3、真实历史衍生切片或批准盲比较的身份待核。 |
| 5a | A1 在每臂联合 F3 放行内，先核运行身份和 joint 登记，再调用原 CL149 `assemble` 与 `rehearse`。 | `A1.json`、实际 CL100 及资格加载记录、anchor/ego/身份摘要。A1 不开 H5，A1 任一错误不消费 A2。 | 241 用新生成 pickle 验了原场景路径、SHA、ego、anchor。真实场景读取及单臂场景一致性由正式联合 A1 完成。 |
| 5b | 同臂 A2 校验 A1 原身份摘要，独立固定登记根记 `f3_started.json` 后才进原 `check_split`、`H5Truth`、`run_gate`。 | H5 open/close、两字段读次数、原 F3 逐窗与分布、匹配支持、阶段回执。均值与 bootstrap 上界严格负且两比较均过才准后续。 | 241 原 CL100 分布实测。一个车日为合法不可算，掩码不一致、未来帧无效、缺字段、外链为异常。真实登记与真值源待签。 |
| 6 | 私有捕获由父进程及 worker 的阶段封存负责。阶段旧原版 CLI 会打印数值，本次直接用其生产函数并在调用外捕获，前台仅允许状态或一位追加。[C06][C08][C09] | `process.json`、原 stdout/stderr、源和回执摘要。失败保全，若泄漏或封存问题优先停报。 | 241 检查 worker 公流、父子 PID、前台回执和退出。正式写权限、读者及外层实际访问账本另核。 |
| 7 | 仅在当前拟合对两臂 F3 通过后进入评分。每臂单独核 `scoring` 登记、候选和 F3，发出固定根的唯一消费记录。[C06][C08][C09] | `claim.json` 与先于 H5 的 `execution_started.json`。用途或身份变化拒绝，失败后保留已消费，不因换输出根再领。 | 241 以模拟登记及实际 dev 分支演练。模拟口令和根留于演练目录，正式登记另签。 |
| 8 | 原 CL131 `score_ledger` 做全量评分与内嵌 T6，保存 `actions.csv`、`windows.csv`、`SUMMARY.json`；原 CL169 `collect/save` 复用同批缓存真值。 | `score.persisted.json` 先写，接 `store.persisted.json`、`store.npz`、T6 复核。任何动作键/残差/来源失败保全，消费不退。 | 241 每用途一次真实 HDF5 句柄与各窗读计数。模拟故障从已持久化来源离线恢复。正式打分尚待专用登记。 |
| 9 | CL173 现行官方三种转换和新原生臂的 `build_new_arm_slice` 分开。新臂逐窗从实际 CL131/CL169 键提取 J、H、Hdel，依同一特征分母与策略槽位。 | 新臂自身的 `HEADER.json` 与 `window_metrics.json`。结构零保留，动作键、行序、模型身份与 1e−9 量值核不合即停。 | 原数值链和新臂入口 CPU 验证。真实 CL173 派生表/B3 与特征 manifest 尚待作用域授权和绑定。 |
| 10 | 对账由 `convert_and_reconcile` 将 checkpoint、原生 run、cache、ledger、原评分、CL169 store 和新切片串联。 | `reconciliation.json`、`seal.json`、每臂实际阶段索引供触发。若仅转换故障，按绑定来源审核后离线恢复。[C06][C09] | 241 已用原评分和 store 验证离线转换恢复，恢复阶段无需打开 H5。实际部署和授权条件另核。 |
| 11 | D5 用原首对有效覆盖，`publication.evaluate` 验所有回执及既定 preaccess 后盲判 M3/S3，写一次触发与 seal，只发布追加位。[C06][C09] | `first_pair_index.json`、私有首对统计与 `trigger_control`。合法首对 F3 失败不触发，若封存/完整性事故保全并停报。 | 241 实测首对位在不同后续条件中保持一致。统计真值表沿 FIX02 同摘要继承。 |
| 12 | 追加时才可启用既定第二对的 dev 评估。合法等待输出暂定，确定不可用逐 Q 记录原因，损坏优先；完成时用四模型共同支持。最后一个写入者和父进程捕获关闭后核同一 P6。 | `terminal_report.json` 在私有根内，保留首对原支持、四种 SE 与原触发。P6 后核或封存失败停止放行。 | 241 真实入口在生成件上闭合。正式结果披露、P6 三地原件和后续独立 7b 仍有单独批准。 |

表中原流程、T6 的 1e−6 mm 与同臂 1e−9 mm 口径来自冻结设计、实际源码锁、FIX02 和 01b。完整源码、实际记录和未闭项由随件 EVIDENCE 逐一对应。[C01][C02][C03][C07][C08][C09][N01]

## 3. 联合 A1/A2 签认与止步

每臂按 01b 把 A1 和 A2 放在同一份确认件内。登记先定稿，A1 用 matched 40 条录制的真实 dev 场景和该臂台账。进程会反序列化包含未来位置的完整 pickle，传给资格的场景内容只有 `metadata.sdc_id`、ego 类型及 `state.valid[0:51]`，另构造锚定时间。真实 A2 日志须披露这次 A1 活动，按 01b 不另算一次 H5 读取。A1 成功才以其身份摘要及同批授权登记执行 A2。历史三种的原版场景证据不能代替新臂在该次联合范围内的 A1。[C02][C07][C10]

F3 数值、全量评分、同臂质控、触发细节和安慰剂都在私有根，恢复先判记录是否已完成或已消费。若消费回执缺失不重领。恢复允许的输入只用已绑定的持久化结果和同臂合法配置，重新打开 H5 需另有明确裁定。实际登记须由固定根在换输出目录后仍能拦同一身份同一用途。旧演练的模拟登记仅对应 CPU 合成程序。本轮新增生产入口草稿见 §5。[C90][C92][C01][C02][C08][C09][N01]

## 4. 运行预算与尚待闭合的门

入场先核运行计划、真实设备和无排队主线的要求、文件系统空间、候选及 pin、真实任务使用的解释器和依赖。当需要 GPU 证据时先满足补充件的资源条款。目标环境探针只记录时点显存和利用率。旧每臂 CL169 的估计约 3 分钟、约 392 MB，仅用于现场预算初算，需用正式动作数与实际盘量重核。第二对训练、真实访问和留出 7b 的授权各循原流程。[C01][C02][C03][C04][N01]

当前交接还需决定或取证的最小项为真实候选端点字节摘要及根、两臂正式平台与全量 M_Y 训练暴露身份、B3 的三种历史表或批准盲比较、真实无标签 GPU/T1–T5 及 M4 现场计划、正式保护与登记根、四个首对用途的确切承诺、最后产物回执和独立最终放行。每项在 EVIDENCE 列出生产者、首次要用的消费者及最晚采集时点。[C01][C02][C03][C07][C08][N01]

旧 WALK 0–12 的全部行均在 §2 重写。旧 5 按 01b 拆为 5a 和 5b，旧 4 的登记与披露在 §3 补齐。旧“尚未建成”状态由实际 SHA、241 原始回执和正式待核事项代替；正式保护与访问条款保持冻结来源。[C01][C02][C03][C04][C07][C11][N01]


## 5. 生产入口的阶段表

下面是本轮草稿的交接顺序。部署者给出每次只限一项操作的独立批准及 SHA，使用互不包含的专用控制根、读入投影、私有输出根、固定登记。控制记录来自独立审查通过的只读投影，入口的受信发起方提供实件摘要。草稿空值没有现场效力。[C90][C91][C92][N01]

| 顺序 | 实际草稿与进程 | 精确范围、写域与停止点 | 目前证据 |
|---|---|---|---|
| 0 只读探针与预留 | 原日志包装器配 `probe_241_DRAFT.sh`；现场环境与 P6 各自经既有审批采证。 | 先集合同一正式清单的三地证据与 241 保护元数据。探针只采设备汇总，不列其它用户进程。预留输出根和固定登记在首写者前依 P6 独占，核源、解释器、库、设备、空闲算力、显存、预算和挂载。 | 计划与脚本已准备。本轮最新资源待现场。 |
| 1 模型 smoke，每臂 | 冻结 shell 草稿 → `production_entry.py` 父进程 → 受限 worker → `formal_model.smoke` → 原 CL131 模型适配器。 | 读确切模型代码/YAML、候选元数据与已批准权重、生成历史 NPZ。实际 CUDA ordinal 0 由宿主 UUID/BDF 绑定。查严格 load、run、末轮、step、配置、前向重复。用已签期限前台退出，stderr 和原 GPU 记录私有。此相位无 dev 场景、dev cache 或 H5。 | 已静态核源码调用，真实加载和 CUDA 待现场。 |
| 2 P4 身份，每臂 | `identity` 使用单独获批历史字段投影。现场采用原 CL135 check/cmp403，CL131 invariants，CL143 A/B 与原 ledger B128。 | T1 用独立 native 历史字段投影，403 新旧组只取原白名单字段。CL143 保存 A423、B1400、R0/R0'、扰动/跳过及幅度，重复不符停报。扰动变化按原 B10 披露。输出每臂原 native HEADER、包装身份、散列、阶段 stdout 与身份回执。 | 源与数值调用链静态核，历史 403/T1 投影和实证待授权与现场。 |
| 3 B3 和首次读前演练 | 原三 seed 审计或独立获批的同口径盲比较，生成受审 `cl417-production-b3-proof-v1`。在目标机按真实无标签输入与隔离生成真值复核全部消费后路径。[C90][C92] | 先绑定两臂身份、输入、用途、挂载、末阶段依赖及 B3，留独立同摘要回执。合成矩阵仅覆盖旧接受范围。[C91] | B3 的真实历史输入和新的隔离生产路线尚待批准与验证。 |
| 4 联合 F3，每臂 | `f3` 经单臂实件批准，`coordinator` 先验 B3、身份和固定登记，再调用原 A1/A2。 | A1 读 matched 40 条录制的完整场景 pickle，含未来位置。交给资格模块的是 sdc_id、ego 类型、51 帧有效位和锚定时间。A1/身份绑定未过则 A2 无消费。A2 的登记、已花标记与目录 fsync 先于唯一真值句柄。H5 的权威容器摘要来自已批准只读快照，打开前后核文件对象身份。[C90][C92] | 生成场景的原链已有旧接受。本轮真实 A1/A2 准入和正式挂载待核。 |
| 5 独立 scoring，每臂 | 两臂 F3 合法通过后，另一个单用途操作带同臂登记、原身份、B3、真值范围。 | 只开获批 H5 的两个 ego 字段。真实登记先落盘，原 CL131/T6 评分落盘后由 CL169 复用同次缓冲。转换失败保留已花、原评分和 store，独立 `offline_reconcile` 走新局部根，结果交复审。 | 旧目标合成演练已证实基本链，新的实际登记根和生产句柄待验证。 |
| 6 首对与第二对 | `decision` 以原固定支持产生一位决定，独立 `terminal` 验原绑定。 | 追加只启用已事前绑定身份，实际第二候选和先前计划、触发实件绑定后才准。同臂评分/对账与首对同序。等待报告落独立暂定文件，合法不可用与损坏分别按现有规则处理。 | 科学判读继承已确认和旧验收。新生产入口的独立验收待现场。 |
| 7 最后写者与正式封存 | 每步父进程保留子进程退出、关闭原流和 P6 本地保护复核。终局之后 `p6_final` 逐件比对先前所有操作退出和末写者之后的原 P6 对照。[C90][C92] | 已花、部分完成或不清楚的操作都留原证据。任一耗尽、失败或通信不明，不补发已花的读取。正式资料的外发上另走原有复审。 | 最后写者路径静态定位，需实际退出证据与三地凭证。 |

每次的批准、范围清单、资源期限和退出条件须匹配该次具体脚本。显存与计算调度作为各自观察，不用历史样本代替新现场。CL135 403 若须从旧/新真实 H5 生产白名单历史投影，需在本入口外明确授权生产者；新入口读取经批准的仅历史投影。正式权重导入依赖中，AutoBot/基类/公共工具/YAML 与动态加载的 UniTraj 依赖都须固定全摘要。脚本执行草稿本轮只在本机做静态核对。[C90][C91][C92][N01]


## 6. R1 修订后的失败与重入

§5 正常路径仍以两臂身份、用途、阶段回执和同臂对账为准。下列步骤适用于已成功评分并持久化、随后转换出错的单臂。受信发起方另行绑定离线操作 SHA。[C93][C94][C95][N01]

| 时序 | 生产者与消费者 | 可审原件、范围与停止点 |
|---|---|---|
| 1 原失败 | 原 `production_entry.py` 的 scoring worker 通过 `Producer.stage` 留评分、store 与 T6，再进入 reconcile。 | 转换例外留下 stage `process.json` 和 stdout/stderr、失败目录，父进程关闭回执与原进程 PID 对应。没有成功 reconcile receipt。[C93][C94][C95] |
| 2 授权离线 | 用新 operation id 经过同一 `work→process→phase_config→run_arm→producer_pins`。 | 只有被点名臂的缺失 reconcile 收据在离线收集时暂不读取。前四成功收据、同一评分的失败、已关闭进程、流、同一原评分/store 与固定登记均绑定。任何证据不符在转换前拒绝。[C93][C94][C95] |
| 3 离线转换 | `formal_recovery.recover` 再查原收据和键，使用已存 raw score、store、cache 和已批准特征调用原 `convert_and_reconcile`。 | 本步写该新操作下的 `offline_slice` 和 `recovery_review.json`。默认无 H5 访问或登记写入途径。原失败目录、源文件、正式阶段回执与已花记录继续保留。 |
| 4 恢复产物可审 | 独立审查方核 `recovery_review.json`、其绑定的转换输出、故障记录和原始同臂证据。 | 若只批准恢复产物，状态为可审，未进入正式链。丢失或损坏的原证据不能由该产物补造。 |
| 5 正式链可消费 | 只有后续独立签批的入链操作才能让正规的 reconcile、seal 消费经复审结果，且保留原 T6、失败现场和恢复来源。 | 本版本不发这种入链操作。正式 `producer_pins` 严格收取原链；`complete_pair` 要求双方正式验证。失败段缺收据不能产生追加位。[C93][C95] |
| 6 最终可发布 | 原 terminal 与 P6 最末写者的签认。 | 真实正式结果及退出回执齐备后才有最终发布资格。离线操作的 PASS 仍是处置状态。 |

本机只诊断确定性控制路径。241 的完整入口、原生数值无故障场景及独立故障重入另用目标计划绑定。现场脚本不改变正式运行的主代码，受控故障只在试验生成范围的初次评分子进程中验证。[C93][C94][C95][C96][N01]

```claims
C01 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/DISPATCH_CL770_REAL_ENTRY_INTEGRATION_01.md | 415ac051131f7f416656b47648951b18a6e5ea151d4f1cfde6fddee674219c2a
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/SUPPLEMENT_CL770_TARGET_ENVIRONMENT_01.md | 67fd853e481fa260adc2c304a7f056f9b1dcfac4343a2084ccd380f5a4f556b1
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5130_10.4.42.241/stdout.txt | a1e81fe279f63cd41b04e1cfb7f809a26a888020e894328e31969064151c53ae
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5129_10.4.42.241/stdout.txt | 7710bec6d835dc97fabcbe47c06fbc236396290cc0539aa1685c75d8060ea71b
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5132_10.4.42.241/stdout.txt | 08eb36864c11040c61ee9a32469794c69630a91a99830960d6b00f9ff9727ffa
C07 | sha | cl768_cl417_eval_prelaunch/WALK_CL417_EVAL_20261129_ADDENDUM_01b.md | d28be6f38274607369a81e5cf83368f1daf6511b389abb61c0ea99f2ef31c352
C08 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/input_bindings.json | 6f6757d20b2f36d136d01e0d51cb5865a707e2a0c29bdaeeec80cb7b7d98f5f3
C09 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/REPORT_FIX02_r2.md | 8f4ce939c1fbacb6408b68186e1fc2550058ae277aea52032a49790865a01603
C10 | sha | cl149_seed2_usability_gate/cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
C11 | sha | cl768_cl417_eval_prelaunch/WALK_CL417_EVAL_20261129.md | db9e53f61acbd52b5ff8f6152e756f3fb1fb129ef9b61fd2bc330b08402472b8
N01 | nocode | Operational walkthrough and evidence boundaries, with exact implementation and receipts pointed to separately. No live permission is asserted.
C90 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/SUPPLEMENT_CL770_PRODUCTION_BINDING_PREP_01.md | 0f5c6e00533ab335f98e24e7b898e3532a145f993890ce36659c1f8e86ad3204
C91 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/GATE_CL770_TARGET_CPU_01.md | 292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7
C92 | sha | cl770_cl417_eval_implementation/cl770_production_binding_prep_01/PRODUCTION_SOURCE_LOCK_r2.json | 3a365f4908d1edf8ad7fbbff472f7ec65542770e96d7bf7201c9ddd0079de172
C93 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01.md | 9dae3d2a125f3b5322f1f5285cda42b76e9430b8ccfec9bb72cd585e09d8f897
C94 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01/GATE_CL770_PRODUCTION_PREP_01.md | 4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23
C95 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/PRODUCTION_SOURCE_LOCK_r3.json | 85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a
C96 | sha | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/target_recovery_cases.py | 1f7e5400d458e1794ef3b679d0890f43aab02383011c6d25ca3e05a937ab0f3b
```
