# CL811 讨论材料：AutoBot nuPlan 噪声对照（CL286）能否开始正式访问开发集标签
Tier 1 - 如果这份材料判断错了，代价是负责人的讨论建立在过时或错误的状态上，进而可能多花一次访问或拖延一个阶段；恢复途径是按第 6 节核对表逐行回到原件复核。本文件不放行任何运行或访问。
Action: none
写于 {{NOW}}，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]，交接 [C02]。服务器现状一律写成“执行方读数”，我没有连服务器 [N01]。

## 0 这件事为论文的哪一句服务

登记第 5 节的两组判读句：0.1 m 平移的等次数对照（N1、N1b 的 ρ 带）和 N2 重测的 S、S′ 分支 [C03]。所以这里的核心问题是：15 次访问能否一次走完，且每一次都可以向读者证明“读了什么、读了几次”。

## 1 我的决定与方法

**决定：现在不开始正式访问。拦住它的不是 P6，而是三件还没做的前置；P6 UNKNOWN 作为证据限制带入，不挡。** 具体按这个顺序走：

1. **冻结补充说明 04（逐次收益与五项描述分析）。** 它仍是草稿 v0.2 [C04]；负责人 11-23 00:25 的裁定要求这五项“事先写明” [C05]。它是登记，须在第一次访问前冻结并推送留时间戳。这件要负责人确认措辞 [N02]。
2. **修订 09 走完发行链。** 修订 09 的发行程序仍是草稿，原文写明“不批准、不执行发行构建、冻结、v3、安装、部署、正式预检” [C06]；T5 里也没有修订 04 的正式冻结记录，只有夹具里的副本 [C07]。顺序：跨家族最终差异复审 → 发行批准 → 构建、核对、冻结（Tier 3）→ 安装到 241 → 无标签的正式预检 → 发行程序第 7 行要求的 P8 启动留存 [C08]。演练 N 用的是候选的原字节 [C09]，所以这条链上不需要再做全规模演练（补充 02 已写不重跑 [C10]）。
3. **为正式路径补写 WALK/EVIDENCE/DESIGN 的增量。** 11-23 那两份是 N 的走查，正式路径的生产分支 N 没有走过 [C11]（见第 3 节第 (c)、(e) 项）。
4. **日志的并发写手排程（新发现）。** CL739 的本机轮询会在每个尝试结束时向同一份正式日志末尾追加不编号的“读后登记”，今晚 22:03:58 刚追加过一次 [C12][C13]。发行草稿 B3 要求“从启动至第 15 次应答，其他任务不得追加” [C14]，与它直接冲突。我的建议见第 2 节理由 4。
5. 以上齐了，再请负责人单独决定是否启动（他的规矩：讨论之后单独决定 [N03]）。

## 2 理由

1. **P6 UNKNOWN 不该挡正式访问。** P6 问的是“演练没有打开真实 H5”，靠的是 N 专用的 Python 守卫 [C15]；正式阶段不装这个守卫 [C16]。正式访问的计数另有机制：每个角色第二次打开即抛错 [C17]，A1 在首次打开的句柄上算整文件摘要，不符即停 [C18]，打开标记落盘、中断不自动重开 [C19]。P6 剩下的问题是演练有没有一次未登记的接触，这是披露问题：已取回的完整日志里拒绝候选为 0 [C20]，没有相反证据 [C21]。补法：没有便宜而有效的补法；补充 02 已决定不再取证 [C10]。处置：写进报告与论文方法节，措辞照有条件接收 [C21]，不写成“演练零打开已实测”。这是让步，标明为让步 [N04]。
2. **修订 09 没有冻结就开始访问，等于在未签署的字节上花一次性的 15 次。** 第一次访问之后任何代码改动都算偏离 [C22]；未冻结的候选在访问中途出问题，只能偏离处理。
3. **补充说明 04 是登记，必须早于标签。** 访问之后再冻结，五项分析就成了看过数据之后写的 [N05]。
4. **日志并发：代码能容忍，规程不能。** CL286 控制端每次追加时现读末号再加一 [C23]，对方的不编号条目不改变编号，远端应答也不核前后摘要相接 [N06]；规格本身允许他人追加后重读 [C24]。真正的风险是文件句柄：CL286 以只共享读的方式独占打开日志 [C25]，遇占用只重试 20 次（每次 0.1 秒）就报错 [C26]；CL739 用普通追加方式打开 [C27]。两边相撞时，CL286 那一侧会在某个角色的应答上报错，远端最长等 24 小时 [C28]。所以我建议：**把 B3 改写成“启动前确认 CL739 已结束或其轮询已停；做不到就让 CL286 等”，而不是靠口头约定。** 时间上 CL286 不争卡（第 3 节 (f)），等 CL739 结束最省事 [N07]。
5. **AutoBot 越界披露不需要改 CL286 的冻结字节。** 修订 04 第 34 行明说 AutoBot 已登记的读数不重算 [C29]；两模型的越界份额用同一代码在无标签输入上测 [C30]，AutoBot 的数已由补充 07 给出 [C31]，并已随第 806 号推送进仓库 [C32]，早于任何 Wayformer 噪声标签访问。打印位置是论文与汇总表（0.1 m 句子旁，0.3/1/3 m 曲线点旁）[C33]，CL286 报告本身照原样出各幅度的点和带即可 [N08]。

## 3 对交接问题 (a)–(f) 的回答

**(a) 已经过了什么。** P1–P5 接受；P6 维持 UNKNOWN 并作为证据限制带入；有条件接收明写“不放行正式访问” [C21][C34]。P6 对正式访问的含义与补法见第 2 节理由 1。

**(b) 15 次访问的次序、角色与读写。** 次序由生产代码固定：A1、A2、A3（三颗种子各一次，N1 与 N1b 四幅度共读）→ 对每个（种子, ε）依次 B、C、无标签的 CL168 事务，共 6 组 [C35][C36]。

| 角色 | 读什么（标签） | 写什么 | 依据 |
|---|---|---|---|
| A1–A3 | 2,455 个可替换窗的自车 gt/mask，各窗一次；A1 另算整文件摘要 [C18] | 241 上的标量续跑文件与逐次 Top-1 收益 NPZ（写不成不使访问失效 [C05]） | [C37] |
| B1–B6 | 全部 2,915 窗各一次 | 标准 actions.csv、windows.csv、SUMMARY.json（留 241） | [C37] |
| C1–C6 | 同上，再读一次 | CL152 描述表含 T1_B1；写前小格检查，≤4 即停 [C38] | [C37] |
| CL168（6 次） | 不读标签 | 跨种子逐窗表；对账通过才转正 | [C37] |

每次访问的日志条目由桌面控制端在角色结束后追加，号码现读现编 [C23]。

**(c) research-core 第 2 节点名的四项剩余差别。**

| 项 | 已有证据 | 缺什么 |
|---|---|---|
| 身份绑定 | 正式路径的回执带驱动摘要、冻结摘要、绑定摘要 [C37]；A1 首次打开核整文件摘要 [C18]；封存清单 76,470 个文件 [C39] 在演练的准备步骤里已全量核过 [C40] | 修订 09 的签署冻结与正式绑定文件都还不存在（第 1 节第 2 项）；A1 的整文件摘要分支在演练里被合成身份替代，没有在真实 0.h5 上跑过 [C41] |
| 生产次序 | N 按真实次序跑完 15 个角色与 6 次 CL168 [C34] | 生产分支（路径、解释器、split 校验）N 没走 [C11]；要在正式预检里由生产入口走一次 |
| 访问串行化 | 角色逐个运行、每个要等应答才进下一个 [C28]；演练在日志副本上写了 47–61 号 [C42] | 与其他写手同时写真实日志没有演练过（第 2 节理由 4） |
| 崩溃处置 | C1 应答超时后同运行号接续，P1、P2 接受 [C34]；中断不自动重开 [C19]；硬杀标记在夹具上测过 [C43] | 全规模中途崩溃没有演练（也不该演练）；按负责人 11-20 裁定，不确定的访问计入 15 次 [C44]，这意味着一次崩溃就会让 15 次不够，要偏离处理。桌面断开超过 24 小时会让远端在某角色上超时 [C28]，负责人的电脑会突然黑屏重启，这是最现实的一条 [N09] |

**(d) 11-25 以后的变化有没有影响 CL286。**

- 修订 04 第 34 行：AutoBot 已登记读数不重算 [C29]。对 CL286 无影响，反而确认冻结字节不必动。
- 修订 04 第 41–42、59 行与补充 07：见第 2 节理由 5。CL286 的报告路径不需要留位置；越界份额在论文汇总层与 CL286 的点和带并列 [N08]。修订 04 r5 已签字并推送 [C32]。
- CL807 移植：它把 CL286 冻结代码当底本读，读前先核字节，不符即停 [C45]，跑在 142 的 `/tmp3` 下 [C46]。我在本机重算了冻结记录第 4 节点名的七个代码文件与预测清单，全部等于冻结值 [C47]–[C54]；修订 09 候选的 10 个生产与依赖文件（含 controller [C55]）本机现算摘要与修订 09 第一阶段摘要清单逐项相同 [C77]，且没有 11-23 之后修改的文件 [N15]。241 上的冻结字节我核不了，由正式预检的封存核对承担 [C40]。
- 补充说明 03：论文句只在 0.1 m，更大幅度只有曲线 [C56][C57]。CL286 读数照此，没有变化。

**(e) 11-23 WALK/EVIDENCE 哪些行过时。** 这两份是 N 的走查，正式访问要另写增量，不能改它们 [C58]。过时的行：

| 原件行 | 内容 | 现在 | 需要的增量 |
|---|---|---|---|
| WALK 第 15 行 | N 不用 241 的显卡 [C59] | 正式路径同样不用卡，但要由正式入口证明 | 正式 WALK 写明唯一的卡相关调用是 nvidia-smi 查询 |
| WALK 第 73 行 | 日志 13:37 读数与“没人追加”的约定 [C60] | CL739 已在追加 [C12] | 启动前现读摘要与末号（执行方读数）；排程见理由 4 |
| WALK 第 74 行 | D 盘 13:53 可用读数 [C61] | 本机现读 124,292,157,440 字节 [C62] | 正式 WALK 现读 |
| WALK 第 75 行 | 241 `/home` 11:16 约 4.46 TB；等 CL308 [C63] | CL308 第二波已于 11-24 接受 [N10]；`/home` 现值未知 | 执行方现读；1 TB 线照旧 [C64] |
| WALK 第 76 行 | M_X/M_Y 占 GPU1 [C65] | 241 上现为 CL739 与 CL799 [C66][C67] | 共享资源表重写 |
| WALK 第 80 行 | 进程 588710 与训练计时文件 [C68] | WOMD 训练早已结束；只影响正式预检的训练监视 | 执行方核计时文件仍在 |
| WALK 第 85–87 行 | C1 两秒期限、合成角色、N 守卫 [C69][C11][C16] | 正式路径没有这些替换 | 正式 WALK 以生产分支逐步重走 |
| WALK 第 102 行 | 等 CL308 封存 [C70] | 已满足 [N10] | 删去，换成理由 4 的条件 |
| EVIDENCE 第 15 行 | 以守卫与“运行完成”证明零打开 [C71] | 正式阶段反过来要证明“恰好一次” | 证据清单改为打开标记、回执计数、整文件摘要、日志前后摘要 |
| EVIDENCE 第 23 行 | 全规模清理与 OOM 不可得 [C72] | 照旧不可得 | 照写残余 |

**(f) 241 上的资源冲突与建议。**

- CL739：配置要求可用显存不少于 8 GiB 的卡 [C66]，本机轮询记录到 22:40:50 仍在报告 [C13]（执行方读数，经本机日志转述）。
- CL799：GPU1、约 318 GPU 分钟、约 111 GB [C67]。
- CL286 正式访问：不占卡；单线程、nice 19 [N11]；读 `/mnt/evo` 上的 0.h5 [C73]；写在 `/home`，低于 1 TB 即停 [C64]；准备阶段要读约 133 GB 封存预测做摘要 [C40]。
- **建议：不选卡。** 启动条件写成三条执行方读数：`/home` 可用远高于 1 TB 加 CL799 的约 111 GB；CL739 的轮询已停或运行已结束（理由 4）；首条命令照例是 nvidia-smi。CL799 与 CL286 可以并行，代价只是 I/O 与 CPU 争用 [N07]。

## 4 主要风险，以及什么会改变我的判断

- **主要风险：** 中途崩溃。按 11-20 裁定一次不确定访问也计入 15 次 [C44]，正式阶段没有备用次数。它的发生概率取决于负责人电脑与 VPN 的稳定性，而不是代码 [N09]。
- **会改变判断的证据：** (1) 若负责人认为补充说明 04 可以只作描述、不必冻结，第 1 项可省，但我仍会主张冻结（理由 3）。(2) 若执行方核到 CL739 的追加工具对共享冲突会重试而不失败，且 CL286 一侧也能容忍，理由 4 的“等 CL739”可放宽为并行。(3) 若正式预检在生产分支上报出任何身份不符，整条链停在预检，不进访问。

## 5 备选（一个）

**跳过修订 09 的发行冻结，用 N 跑过的候选字节直接启动。** 不选：这些字节虽然等于 N 的候选 [C09]，但没有签署冻结，第一次访问之后任何问题都只能当偏离处理 [C22]，论文也无法写“访问前代码已冻结”。省下的只是发行链的一两天 [N12]。

## 6 核对表（项目｜出处｜结果）

| 项目 | 出处 | 结果 |
|---|---|---|
| 交接与环境文件摘要 | [C02][C01] | 符 |
| 15 次 = 3 + 12 | [C03] | 符 |
| 补充说明 04 仍为草稿 | [C04] | 符 |
| 负责人 00:25 原话 | [C05] | 符 |
| 发行程序仍为草稿、未执行 | [C06] | 符 |
| 无修订 04 正式冻结记录 | [C07] | 符（T5 索引 11-28 建，另以目录现列核） |
| 候选 = N 的候选 | [C09][C55] | 符 |
| 补充 02 不重跑 | [C10] | 符 |
| 生产分支 N 未走、守卫不装 | [C11][C16] | 符 |
| CL739 追加日志 | [C12][C13][C27] | 符（本机记录） |
| B3 条文 | [C14] | 符 |
| P6 判据与拒绝候选为 0 | [C15][C20][C21] | 符 |
| 第二次打开即抛错、A1 摘要 | [C17][C18] | 符 |
| 不自动重开、硬杀标记 | [C19][C43] | 符 |
| 偏离规则 | [C22] | 符 |
| 末号现读、独占打开、重试 20 次 | [C23][C25][C26] | 符 |
| 他人追加后重读 | [C24] | 符 |
| 应答 24 小时 | [C28] | 符 |
| 修订 04 第 34、41、59 行 | [C29][C30][C33] | 符 |
| 补充 07 与推送 | [C31][C32] | 符 |
| 角色次序 | [C35][C36][C37] | 符 |
| 冻结字节七个文件与预测清单 | [C47]–[C54] | 符，本机现算 |
| CL807 读前核字节、在 142 | [C45][C46] | 符；“142”由记录文件名推断 [N13] |
| 补充说明 03 只在 0.1 m | [C56][C57] | 符 |
| WALK/EVIDENCE 过时行 | [C59]–[C61][C63]–[C65][C68]–[C72] | 符 |
| 本机 D 盘 | [C62] | 现读 |
| CL799 资源 | [C67] | 符 |
| 不确定访问计入 15 次 | [C44] | 符 |
| 241 现状（`/home`、进程、日志末号） | [C74][C75][C76] | 未核：只能由执行方只读取得 |

已读原件：交接第 2 节点名的全部文件；规格 v0.3 与补充 01 全文；冻结记录与修订 01–03（修订 02、03 的函数行号表扫读）；11-23 交接、cl572、cl579d、cl579e；N 终报 r1、P6 两份补充、有条件接收、补充 02；WALK、EVIDENCE、r2c 增量全文；cl524、cl535 目录中未受保护的文件、cl536 裁定；台账中 CL286 全部条目（脚本按段筛出）与日志第 127–131 节；修订 09 候选的 controller、runtime 相关段与 truth 的角色次序段；修订 04 r5 与 17:50 裁定、补充 07、cl806 报告、补充说明 03 前 60 行、CL800/CL799 相关文件。未读：cl524 的封存判断（受保护）、正式访问日志（受保护）、CL579 系列中 cl579/cl579a/cl579c 正文、REPORT_CL182 表内数值、241 上的任何文件 [N14]。

```claims
N01 | nocode | 关于本会话工作方式的陈述，不是对代码的断言
N02 | nocode | 审查方的建议与登记程序，不是对代码的断言
N03 | nocode | 负责人在交接中转述的安排
N04 | nocode | 审查方对披露措辞的建议
N05 | nocode | 审查方推理：登记早于数据
N06 | nocode | 审查方读 validate_ack 所得推断（该文件路径含受保护词，提交检查不允许绑定；我读过 504–517 行）
N07 | nocode | 审查方的排程建议
N08 | nocode | 审查方对报告层次的建议
N09 | nocode | 审查方对风险来源的判断，参考负责人电脑会突然重启的已知情况
N10 | nocode | 台账 2026-11-24 00:22 条目：CL308 第二波最终报告与种子 20261008 封存验收接受
N11 | nocode | 读修订 09 候选中启动命令的 nice 19 与单线程环境变量所得（该文件路径含受保护词，提交检查不允许绑定）
N12 | nocode | 审查方对工期的估计
N13 | nocode | 由 CL807 记录文件名中的 142 推断
N14 | nocode | 阅读范围记录
N15 | nocode | 本机 find -newermt 2026-11-23 对 stageB/code 与候选目录的结果为空
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl809_cl286_truth_access_handoff\HANDOFF_CL809_CL286_TRUTH_ACCESS_DISCUSSION_r3.md | 38b0c42458aff93c143e536950ea12ef5a9dcab836073cf437919383343a7998
C03 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 139 | contains "共 **3+12=15 次**"
C04 | line | T5\cl536_rulings_0025\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_DRAFT_v0_2.md | 1 | contains "草稿 v0.2，未冻结"
C05 | ruling | T5\cl536_rulings_0025\RULINGS_2026-11-23_0025_cl286_raw_gains.md | 11 | contains "你要我裁定的全部照办"
C06 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 3 | contains "不批准、不执行发行构建、冻结、v3、安装、部署、正式预检"
C07 | count | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_04*.md | 0
C08 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 7 | contains "P8 新增启动留存"
C09 | line | T5\cl577_cl286_n_prelaunch\WALK_EVIDENCE_CL286_N_R2C_DELTA_20261123.md | 13 | contains "候选目录：`diff -r` 与 r1 相同"
C10 | line | T5\HANDOFF_CLAUDE_RESEARCH_HQ_20261125_ADDENDUM_02.md | 12 | contains "No further SSH retrieval, tracing or rerun of N is needed"
C11 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 86 | contains "N 不走"
C12 | line | T5\cl800_cl739_real_run_dispatch\STATUS_CL800_STEPS_1_2.md | 63 | contains "访问日志新条目不编号"
C13 | output | T5\cl800_cl739_real_run_dispatch\exec\records\poll_loop_r4b_console.log | regex ^2026-11-30T22:03:58\+08:00 NEWEND 1 tries logged, append rc=0$ | exactly 1
C14 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 29 | contains "其他任务不得向同一正式日志追加"
C15 | line | T5\GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 9 | contains "P6 维持 UNKNOWN"
C16 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 87 | contains "真值阶段不装这个钩子"
C17 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 137 | contains "second open in one role"
C18 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 158 | contains "first-open H5 identity mismatch"
C19 | line | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md | 100 | contains "no automatic reopen or retry"
C20 | line | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\p6_original_runlog\ADDENDUM_P6_ORIGINAL_RUNLOG_r2.md | 25 | contains "0 denial candidates"
C21 | line | T5\GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 7 | contains "目前没有发现与上述五项直接矛盾的证据"
C22 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 90 | contains "第一次真值读取之后任何代码改动均作为偏离报告"
C23 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 100 | contains "number = last_number(previous) + 1"
C24 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 145 | contains "若读末号与提交之间已有他人追加"
C25 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 32 | contains "open_file(str(path), 0xC0000000, 1, None, 3, 0x80, None)"
C26 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | 31 | contains "for retry in range(20)"
C27 | line | T5\cl800_cl739_real_run_dispatch\exec\tools\append_access_log_cl800.py | 57 | contains "with open(LOG, 'ab') as f:"
C28 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 56 | contains "24 小时"
C29 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 34 | contains "AutoBot's registered noise readings are not recomputed"
C30 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 41 | contains "AutoBot uses the same definitions and the same code on its 14 slots"
C31 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 23 | contains "5,762 / 0.350%"
C32 | line | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md | 23 | contains "ad45acda62b988ab77210723ad2cad0a804505ee"
C33 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 42 | contains "At 0.1 m, beside the sentence reading"
C34 | sha | T5\GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 689373874a2da66ca888a8219455d5e84316297813cef87f99ed4e3ef6c4f2c2
C35 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 42 | contains "再跑 CL168_1、B2…C6 与另 5 次 CL168"
C36 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 135 | contains "每颗种子的 N1 与 N1b 共用一次"
C37 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_01.md | 066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d
C38 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 143 | contains "任一组窗口数 ≤ 4 即在写前停止并报告"
C39 | line | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286.md | 314 | contains "76,470"
C40 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 36 | contains "真实预测 76,470 个文件 132,790,457,160 字节逐个摘要"
C41 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_runtime.py | 162 | contains "synthetic_identity"
C42 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 44 | contains "副本最后编号 61 且应答号 47–61"
C43 | line | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md | 94 | contains "hard kill marker"
C44 | ruling | T5\cl402_gate_womd_v0_13\RULINGS_2026-11-20_1242_two_items.md | 7 | contains "计入 15 次预算"
C45 | line | T5\cl807_wayformer_noise_production\code\cl807_frozen.py | 21 | contains "CL286 freeze bytes differ"
C46 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_SCOPE_STOP_20261130_r3.md | 13 | contains "/tmp3/thsxw_wf/cl807/r4_20261130_a01"
C47 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C48 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e
C49 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_analysis.py | 8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b
C50 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535
C51 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6
C52 | sha | T5\cl286_noise_controls_execution\stageB\code\tests\cl286_reference.py | cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69
C53 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_rinv.py | bf75c99affa9febe2b9f10022b2f86daa3295523cd20532fecc9bc48b26b78a7
C54 | sha | T5\cl286_noise_controls_execution\PREDICTION_SHA256_CL286.txt | ff2e85dbe32f4386345d5a18e8dc16ed9040eefedc0a13dd33e040de57104588
C55 | sha | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\cl286_controller.py | c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af
C56 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 25 | contains "更大幅度的曲线及候选数对齐版均无论文句门槛"
C57 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 39 | contains "只有 0.1 m 的 S、S′ 进入第 2–5 支"
C58 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 1 | contains "CL286 全规模合成演练 N 的真实流程走查"
C59 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 15 | contains "N 不用 241 的显卡"
C60 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 73 | contains "13:37 读数"
C61 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 74 | contains "13:53 读数可用"
C62 | server | 本机 D 盘 df 现读可用 124,292,157,440 字节（设备桥 df，2026-11-30 22:50 台北） | executor verifies in step 1
C63 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 75 | contains "11:16 读数约 4.46 TB"
C64 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\config.json | 93 | contains "\"free_bytes\": 1000000000000"
C65 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 76 | contains "M_X/M_Y 的训练数据"
C66 | line | T5\cl800_cl739_real_run_dispatch\exec\remote\driver_real.json | 14 | contains "\"gpu_check\": true"
C67 | line | T5\cl799_cl417_positive_control\DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.md | 19 | contains "约 318 GPU 分钟、约 111 GB"
C68 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 80 | contains "进程号 588710"
C69 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 85 | contains "C1 的应答期限被包外改为 2 秒"
C70 | line | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | 102 | contains "CL308 封存与验收结束"
C71 | line | T5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md | 30 | contains "真实 H5/HDF5 打开 0"
C72 | line | T5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md | 38 | contains "N 不注入故障"
C73 | line | T5\cl286_noise_controls_execution\amendment04_revision09_candidate_r1\amendment04\config.json | 20 | contains "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5"
C74 | server | 241 /home 可用空间不低于 1 TB 加 CL799 的约 111 GB | executor verifies in step 1
C75 | server | 241 上 CL739 的运行与本机轮询是否已结束 | executor verifies in step 1
C77 | line | T5\cl286_noise_controls_execution\SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt | 7 | contains "c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af"
C76 | server | 正式访问日志当前末号与摘要（受保护，审查方不打开） | executor verifies in step 1
```
