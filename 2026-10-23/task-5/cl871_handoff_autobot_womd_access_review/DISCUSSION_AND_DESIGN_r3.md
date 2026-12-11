# AutoBot WOMD 负责人讨论材料 r3
Tier 1 - 本稿比较准备方案；误判可在正式访问前对照冻结登记纠正。
Action: none
本轮决定是进入准备。D、F 可独立先裁；其余三项按本版讨论，CL176 改动与否待 B 实测后决定。各项均为建议。经 CL635 发布的核对纪律与 commit_gate v5 提交；本轮 research-core 工作副本摘要前缀 2c40ce9e。已全文阅读并绑定执行方 A–F r6 和它引用的 D 草图 r2。草图尚未应用，五个模块的差异和待调整的替身验收均属于提案。[C23][C24]

## 准备顺序与 241 资源

先做 B。三颗原账本分别按窗计数，以“数值相等且不同于 S0”的换入动作对为暴露。任一颗暴露合计非零，先把计数和条件解释交负责人裁定，再考虑 A。零暴露只排除这一类结构性并列。D 若采纳，先重建候选，随后在新字节上做 A；提供者顺序若修正，也须纳入同一最终候选。候选、放行构造、合成数据生成与核对、启动器和环境就绪后，A 才依次运行三颗种子与 joint。已有替身证据按其覆盖范围计入。[C05][C14][C15][C16][C23][C24]

241 还要容纳 CL417 第二对与 MTR WOMD。这里把两线列为同机负载，不估算它们此刻各占多少。A 前由执行方只读记录现场可用内存、运行根和临时目录所在挂载及 /mnt/evo 的磁盘余量，与合成产物 6,467,423,079 B、规划内存 13 GiB、arms 检查点 12 GiB 和原有磁盘留底分别核对。资源不足则让本线等，不调整同机作业；A 期间用进程外读数报告四个进程的峰值。正式提供者、真实掩码与条件分支仍有额外不确定性。[C14][C15][C16][C23][N03]

## 五项拟裁定

### D · 访问前被拒是否消耗该颗

**决定与做法**　建议以首次真实查找尝试计访问次数，以第一次状态写入开始计候选是否已占用这次尝试。三颗均未开始访问、第一次状态尚未写、且可证明没有按生效规格计为访问的查找时，拒绝不花该颗读取机会。保留运行根外的拒绝回执和原绑定，由负责人确认后才可重新发起。写状态结果不明视为已记。首颗已读，后颗即使在打开前被拒也应停止整次运行；该颗实际访问次数与整次运行能否继续分开记。[C04][C05][C23][C24][C36][C37]

**理由**　规格把一次尝试打开列为消耗点；补充 04 对已经开始的三颗及 joint 规定中途失败即停。草图 (a) 防首颗忽略后颗已有记录，(b) 把首次状态写入前的拒绝留在根外，(c) 阻止替身复用已有正式放行的根，含 joint。这三处不能单独授权续跑。[C04][C05][C23][C24]

**风险与改判证据**　先把三颗可在盲态核的放行身份与容量前移。容量条件暂不满足时，优先在启动前等待。若拒绝发生于首次状态写入之后、访问记录前，或发现提前查询、记录不全或更换配置，就保全原状态，不按“干净拒绝”处理。[C23][C24][C25][C26][C36]

**备选（让步）**　如负责人确要允许首颗已读后的后颗重启，须在首次读取前明订例外，指定同字节配置、外部尝试记录、审核人和可续跑的启动器。现有 D 草图不足以支持此例外。[C23][C24]

### F · joint 被外部终止

**决定与做法**　建议当前规则下保全三颗已写出的获准产品和失败现场，原地及逐字节副本都不重来。先用独立于会话的串行启动器、事前容量检查与完整退出来降低断线或资源不足的风险。[C05][C23][C34][C35]

**理由**　joint 不再开标签，但它生成跨颗阈值和解读。规格要求失败结束且不得提升失败阶段的结果；写出阈值前被杀，在当前入口可能技术上还能重新进入，一次计算的约束需由启动和裁定落实。[C04][C05][C23][C34][C35]

**风险与改判证据**　只有能从终止信号及来源证明是外部终止，区分 OOM、确定性数值错误、并列和序列化错误，并证明输入、代码、配置与原尝试身份完全相同，才值得讨论例外。原因未知保留未知；可单独申请标明范围的不完整报告。[C05][C23]

**备选（让步）**　若要保留一次纯 joint 恢复机会，须在正式读取前修订，写定外因和 OOM 的归类、判断人、原始运行根、逐字节副本、签过的新根及尝试记录；同时绑定状态、三颗产品、共享文件、放行与三条访问回执。确定性失败或改码重算仍停。[C05][C23]

### CL176 · 一次停步会失去哪些论文读数

**决定与做法**　先做 B，每颗同时看暴露对数和至少有一对暴露的窗数。若三颗均为零，我建议按现有停步规则接受剩余风险。若非零，保留当前规则，先由负责人看数裁定，再做 A。暴露位于超集窗口；能否进入最终人群、能否取得正最大值，都要到正式访问才知道。[C05][C23][C40]

**理由**　三颗种子的读取已结束，joint 才逐对调用 CL176。一次正最大值并列就会抛出停止，后面的 assemble 无法生成 W1–W4 的联合读法。由此会损失主终点 W4 和关键次要终点 W2；即使种子产品仍在，若采纳 F，不能重跑 joint 补出读法。CL176 与 F 叠加才是这里科学后果最重的失败路径。[C31][C32][C33][C41][C04]

**风险与改判证据**　同窗许多对可以集中在一处，窗数更能说明风险分布。B 为零仍允许不同轨迹的 ADE 相等且同为正最大值。对此没有发生率测量；仅凭 float64 精度无法给出概率，几何对称也可能产生精确相等。我接受零暴露后的剩余风险，依据是已排除可盲测的结构性来源，而继续测真实并列本身要花一次访问。[C05][C23][C40]

**备选（B 非零后才讨论）**　在读取前修订规格，把这类正并列的失效传播限于 CL176 所属登记行，明示缺失原因，不事后破平。修订前须按生产者与消费者核清直接和传递依赖，用替身证明 W4/W2 的输入、支持和区间均独立于失效产品；有依赖的行一并标为不可判。其余完整性失败仍按原规则。没有这份证明与负责人裁定，就保留原停步范围。[C05][C23][C32][C33][C41]

### 启动前 · 哪些准备可以在持久登记前做

**决定与做法（乙）**　我倾向于读取前修订规格，仅允许对签署放行已逐项点名的路径作存在性检查，并在启动记录中记载。范围限于存在与否，禁止枚举目录、读取内容或解析标签。执行方先走读实际加载的构造器、基类与导入路径；只有证明其只做许可初始化的部分才可保留在登记前。未能排除触达受保护对象的部分移后。这项走读不在本次 B 派发中。[C05][C23][C25][C26][C27][C42][C43]

**理由**　11 月 21 日审查方在补充 03 第 1 项把存在检查、导入和数据集构造提前，目的是避免登记后才暴露准备失败，浪费一次读取。管辖条文仍是规格第 49 行的“先登记、后首次查找或打开”。现行候选由种子先构造提供者，准备函数检查标注文件并构造数据集；随后才写种子状态，扫描开始时才持久登记。审查方的工程指示不能替代负责人的事前修订。[C25][C26][C27][C28][C29][C30][C42][C43]

**风险与改判证据**　存在检查披露文件是否在位，通常不披露标签值；数据集构造可能发生传递 I/O，不能一并豁免。乙需要明确的许可清单和可核的构造器路径。若提前检查或初始化越界，或记录无法区分检查和真实打开，应采用甲。两种安排都要在合成路径核对登记失败后受保护查找为零。[C05][C23][C25][C26][C27][C28][C43]

**备选（甲）**　保持规格原文，把对保护路径的存在检查和未证实安全的构造移到持久登记之后。负责人须同时裁定“已登记、尚未打开、第一次检查发现路径不存在”的消耗口径。我建议按已尝试首次真实查找处理，消耗该颗并终止整次运行，回执另记未读内容。这样次序清楚，代价是路径或环境问题可能在登记之后才暴露，三颗联合读法随之失去。[C04][C05][C23][C28][C43]

### A · 合成轨迹的场景间幅度

**决定与做法**　建议沿用 r6 甲，保留三颗 S0 Top-1 在场景间均衡轮作基底。预先指定 PCG64 主种子 20261204，以注册场景键派生可复现的独立子流；每场景抽一次速度幅度 v，均匀分布于 [0.5, 1.5] m/s，再独立抽均匀方向。三颗共享该场景同一条合成未来。第 j 帧加 (j/10)·v 的定向位移，j 从 1 到 30；三秒末幅度 1.5–4.5 m。基底分配与噪声抽样分流，生成前固定键编码、子流派生和单位。这是演练参数提案。[C23][N04]

**理由**　对被选作基底的种子，原固定 v 的欧氏误差与方向无关，在 30 帧全有效时平均位移是 1.55v 米。只换方向不会产生实质的场景间 S0 ADE 差异。变幅直接消除了这项人为退化，且保留 1 m/s 的中心值；不据此推断真实误差分布。[C23][N04]

**风险与改判证据**　事前按每场景记录的抽样幅度验证欧氏位移和有限值，再用登记允许的残差、覆盖状态和峰值评价数值路径。未走到的过闸分支列未覆盖，不按得分重选幅度或种子。真实提供者和真实标签下的余量仍未知。[C23]

**备选（让步）**　如需使合成轨迹独立于模型预测，可保留这套变幅规则，改用历史常速度外推作基底，预定短历史退路，接受过闸分支可能覆盖较少。[C23]

## 本线在论文中的权重与结果后的行动

WOMD 是同一模型跨数据集的预登记外部检验。W4 支撑一次前向定步修正在 WOMD 的效应，W2 识别完整选择策略相对 N6 的额外收益；W1 与 W3 作次要解释。成功仅支持已登记人群、种子和策略比较。S1 是损失侧符号模式的单站点确认，供体只作描述；它与 oracle、噪声和偏差剖面均不能替代 W4/W2。单模型 WOMD 结果也不承担跨架构普适性或真实交通因果结论。[C04][C05][C07][C08][C13]

主论文问题是一次前向定步长修正 N6 在 WOMD 上能否优于按评估折训练的修正 C-eval（W4）。关键次要问题是换对象策略 S(F0) 在 N6 之上还能增加多少收益（W2）。W1 比较 S(F0) 与 C-eval；W3 比较训练偏差表 C-train 与不修正。保持同一批场景可核 W1=W2+W4。W2 比较完整策略，不能把差值单独归因于对象身份。[C04][C13]
对照包括已知答案的替身和独立重算、零幅度整账本复现、正幅度扰动复测、同方向信息的一次前向臂，以及用供体残差重算菜单的安慰剂。机会大小、改善是否来自方向先验、选择是否在已有修正上增益，分别由 oracle、修正臂、W2 回答。供体只作描述。S1 用损失侧 L 判断符号，不把几何上保证的收益侧一致率当独立证据。[C04][C05][C07][C08]
分辨率为通过种子原生平均 ADE 的 1%，按种子等权得到 Δ_W。W1–W4 用配对场景重抽 20,000 行的边际 95% 带。同批次的前 2,000 行供原登记项使用。两颗通过须标“三颗登记种子中两颗通过”；一颗只列该颗，零颗只列门与缺失。搜索与扰动复测的读法另需三颗通过。[C04][C05]

| 结果区间 | 可写的句子 | 得到该结果后具体做什么 |
|---|---|---|
| 甲：带下端正，点值达到 Δ_W | 收益为正且点值达到登记尺度 | W4 或 W1 按原句报告复现；并列展示 W2，区分一次前向已有收益与选择新增收益。[C04] |
| 乙：下端正，点值低于阈值，上端达到阈值 | 正收益已显示，大小仍可能达到阈值 | 主文报告点值、上端和种子限定语，将“达到尺度”保留为不确定。[C04] |
| 丙：下端正，上端低于阈值 | 有收益，上界小于登记尺度 | 写出上界；若是 W2，结合 W4 报告选择在 N6 之上的增量上限。[C04] |
| 丁：下端非正，上端低于阈值 | 可以排除达到阈值的优势 | 核整带是否为负，若是则点名哪个参照更好；按 W1=W2+W4 对账后限制跨集主张。[C04] |
| 戊：下端非正，上端达到阈值 | 登记区间容纳零与有意义改善 | 报有效种子、支持量与带宽，标明本次比较无定论，保留原终点与阈值。[C04] |
| 不可判 | 通过颗数或所需带不足 | 按登记列门、缺失原因及可用单颗结果；不给缺失的池化量赋状态。[C04][C05] |

S1 的 L 达到 0.80 时用冻结确认句并核种子限定；在 [0.50,0.80) 时按部分确认并列切换分层；低于 0.50 时报告该站点未确认。供体结果不改分档。保留 r1 独立概率的同一份承诺，未重开；摘要分段 78bd93a2e3b2186b5daaeeaa017abc80 5de70613af6f09fea20d47592470207a。[C07][C08][N01]

正式访问另议。凡本线或 Wayformer（5）将写共享日志，先由负责人对齐次序，需先记后读时访问本身排队。[N02]

 
```claims
C40 | sha | cl873_keyan2_gate_autobot_womd_r2/GATE_CL873_AUTOBOT_WOMD_R2_AND_B_DRAFT.md | b8cafe70d22233a25b6905b0b95265a0057c08f66efece67789bbfbb8114a56c
C41 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 290 | contains "out = assemble("
C42 | line | cl461_cl436_supplement_03/PROMPT_CL436_SUPPLEMENT_03.md | 27 | contains "文件存在性检查"
C43 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 49 | contains "before the first real lookup/open"
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C03 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C06 | sha | T5\cl435_gate_reader_spec_v0_3\GATE_RECORD_SPEC_WOMD_READER_v0_3.md | 9737471fbce3298569f2e2d888ddc5c10e3d225c6f1ced8a001839f91f1cd890
C07 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C08 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C09 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C10 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C11 | sha | T5\cl641_cl308_wave2_final_gate\GATE_CL308_WAVE2_FINAL_AND_SEED08.md | 10df092afd6ad60fd9ee7bd6d2784a70ac0c76d0d985d9b045d325c3a235ac01
C12 | sha | T5\GATE_CL436_TABLE_DESIGN_R3.md | 2638a75e2eccd7205e7ff556770deee5ee11f91d9744339a3a41a071c91123ac
C13 | sha | T5\cl436_results_table_design\WOMD_METHODS_AND_TABLE_LEGENDS.md | e7973ef67892c8dcd17b8bbdaf11d48fcb4fa24079e6d8d2289542ecce02624e
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_candidate_and_originals\FREEZE_CANDIDATE_CL436_dev33_CODEX.md | b546c97c6d5de780126fc80d6938ae8c1f7cfc7d215d3775c685d2428f455f57
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_readback\CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md | 554f6f71493f83b03cb8561bc5b777ff116c06c9a4ace3029c4d38f8536148cc
C16 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_candidate_and_originals\REPORT12_CANDIDATE_AND_ORIGINALS_r2.md | 1c0f4601831c5bdd8deffe6d0becc2dfbfe9c788d8e814b42cfb2a6abb42ea94
C17 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\CL298_DEV33_STATUS.md | 372ba992e0a584b2f285bb89cb0db3ea6cbd1beb8832ef82a2f3307a214aa862
C18 | sha | T5\cl547_cl436_attempt_paths\ADVICE_CL436_ATTEMPT_AND_FAILURE_PATHS.md | d084d2005d5f2bc36bf5c376af4481e2c1d445c0842e5d6f64e9b1718549c5e7
C19 | sha | T5\cl549_cl436_s35_r2\RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md | d149216eaf14b2260ef3a031c3b3dbe29697e25db20268d654c7fad2dc390951
C20 | sha | T5\womd_projection_s1_local_audit\WOMD_PROJECTION_S1_LOCAL_AUDIT_r2.md | 84a9aa712e3f86aad4c180ef796438df490a2bf8bf00659ffbb77cd326fbaf91
C21 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ.md | ae9f11c9101354c7b16c3a2a22c207a77d91d7c086c9bd0dcf3fd28054e218b4
C22 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ_20261125_ADDENDUM_05.md | 4ffe89042681790b646307ef65518975631d6c6f07b793f1c01b61853f1b664e
N01 | nocode | 当前审查者独立的盲态主观概率与加盐承诺；无代码行为断言。
N02 | nocode | 负责人本轮指定的共享日志协调规则。
C23 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C24 | sha | cl436_womd_reader_implementation/s12/src/SKETCH_D_dev33_not_applied_r2.diff | 19f352043a4cc7a87f7893a17a1a4396d97800f66fe07b13ef4888ae294f1c25
C25 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/provider.py | 229 | contains "self._prepare()"
C26 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/provider.py | 247 | contains "os.path.isfile"
C27 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/provider.py | 266 | contains "ST.Stage0Dataset"
C28 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/provider.py | 282 | contains "consume_attempt("
C29 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py | 168 | contains "prov = select_provider"
C30 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py | 173 | contains "prov.scan("
C31 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 331 | contains "flat == flat.max()"
C32 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 422 | contains "cl176_positive_tie"
C33 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 249 | contains "WR.cl176_run("
C34 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 229 | contains "joint/THRESHOLDS.json"
C35 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/entry.py | 69 | contains "run_joint(cfg, a.root)"
C36 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py | 111 | contains "W.seed_state"
C37 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py | 333 | contains "W.seed_state"
C38 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/preflight.py | 131 | contains "np.argmax"
N03 | nocode | 负责人本轮指定的同机负载及执行方现场只读核对。
N04 | nocode | 本轮建议的演练物理尺度，属拟裁定，不是测量。
```
