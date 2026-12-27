# CL1307 · 本轮完整交付 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 13:04 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 原端回执与执行准备 [C002][C003][C001]


**本轮新增正式论文点值为零。** Wayformer WOMD 已进入真实训练侧私封，AutoBot 的两次原端元数据核验均已完成。WF-O、DenseTNT B1 和 B2 的实际入口已通过独立技术复核。三项均待原任务完成与接卡，本轮没有正式读取、评分或 Q6。有效决策表取 DECISIONS_CL1307_r2，第 2–13 行。[C001][C004][C005][C006][C007][C008][C009][C010][C011]

**论文要区分三个问题。** 事后挑选的上界有多少场景特异性，同信息下输出修正贡献多少，实际换对象再增加多少。五模型、八个模型与数据集组合保留异质和未定。W4＝N6−C-eval，W2＝S(F0)−N6，同支持 W1＝W4＋W2，W3＝C-train−S0 单列。保留 S−A-S、S−W-S 与 S−N6 各自分母，合同允许才报同出手窗合法替换均值。大位移不能推出大收益，两个集中性假设本轮无新增证据。[C001][C012][C013][C014]

## AutoBot 多对象留出 [C015][C016][C005]

**H0 已闭合。** 12/16 台北 12:03:30 预记。留出线 12:05:28 核 9 件、CL253 12:05:37–38 核 3 件，两端各一次，元数据相符且退出 0，12:06:30 对账。只证明当前持有对接，不证明 H 内容合格。无须重查。原号 HP07-a01 获批申请第 18、22–26 行，接受桌面行政计次无法技术排除共同改写的局限，原域隔离和逐件计次照旧。[C017][C018][C019][C008][C015][C005]

**实件尚未消费。** 旧入口 50 件和外层分别通过独审，实际隔离发现静态挂载无法在三颗 CPU 全过后才按序接权重。新候选由原端外层在同号、当颗获准且已计次后交单一只读描述符，受审域不预挂权重。首轮差异保留 46 件、改 4 件、新增 1 件。正式以本段后列最终复核版为准，不拿旧审覆盖差异。[C020][C021][C022][C023][C024][C025][C026][C027][C028][C029][C030][C031][C032]

SUPERSEDED-OK revhp.txt 仅作初始核心复核凭据，revhp2、revhp3 分别核对当时接入与外层，revhp4 的拒件已由 revhp5 核对修正。现行差异结论只取 revhp5。[C020][C021][C025][C033][C034]

**接卡只取 cl1307_hp_fd_r2。** 先前静态检查发现标准字符设备可能被误拒，三方空摘要有误收风险。r2 的 hp07_fd.py 第 86、108–110 行核六个精确路径及设备身份，桌面要求外层 PENDING_PC、原始退出 0、三方非空且非全零的相同摘要、宿主与隔离进程身份相合。最终差异独审通过。协调端复核 14 项绑定及包内 51 件加清单，原端已确认有效复核链和待接状态。旧版留档。未做真实挂载、开件、启动或 GPU 前向。[C033][C035][C036][C037][C038][C039][C040][C041][C034][C042][C043][C044][C045][C046]

**执行顺序。** 241 GPU0 要待 MTR 06 原回读、科学验收并实际释放。原域临场复核隔离、可用配额、运行身份和受限出口，按号激活 18 项预记，H 的 24,104 个文件成员按白名单一次使用。三颗同次 CPU 查 56 项布局、17 键、23 项投影，全部通过后才按序用卡。12:47 原账号核到解释器与隔离工具，两次现场记录见 #9503、9504。12:52 可用内存 120.159 GB，已知项 74.833 GB、含索引 75.288 GB，实峰值和个人配额仍未证。中速 30.38–30.48 卡时，慢速 56.88，另加 CPU 与验收。若 12/17 中午开始 GPU 段，约 12/18 18:23–18:29 或 12/19 20:53 结束。[C015][C023][C047][C048][C049][C001][C031][C050][C051][C052][C053][C054][C055][C056]

H→O 复原、O→U 摆放、H→U 总变化分报。O、U 各 9,446,433 基础动作，U 重选至多另 36,729，固定选择同跑。查数值、首选、出手与组合重选，旧 O 缺键报覆盖。两项同真值点偏移界按 k＝2、3、5 分别算 S_k−N6、S_k−S，不能推出收益方向、双带或判读不变。双带、小格和扩模型原裁定保持。[C015][C001][C057][C058][C059][C060][C061][C062]

## Wayformer WOMD [C063][C064][C006][C065][C066][C007]

**WF-T-CL1307-a01 已提交一次。** 未找到等价旧件。100 根、三颗末轮 epoch 150，指定 142 GPU0 MIG 7g.40GB。独审核 34 件。12:24 首次现场无法核一处进程描述符，保留中止记录，未提交。原端改用 325 件只读租约检查后，12:27:47 提交，父进程 989273、生产进程 989278。原始启动凭据 ZW21。GPU1 原训练继续。[C063][C067][C068][C069][C070][C071][C009][C072][C073][C048][C074]

**13:03:21 回执 #3068 仍在运行。** GPU 进程 989278 占 27,212 MiB。按历史 1.39 卡时折算约 13:51，仅为前向代理，不能确定读写和封存耗时。原端每 120 秒收货，核终态退出、行政件及仅含计数、速度分布和摘要的获准回执，不开封。缺证或异常锁原号，禁止另起。[C075][C076][C077][C078][C079][C063][C080]

**WF-O-CL1307-a01 已核到实际入口。** 241 原端核对三颗 F 的进程、账头、索引、源与配置，权重完整摘要留在获准加载时。采用 cl1307_wfo_a01，run.py 第 122–147 行和 site.py 第 54–56 行，06、07、08 各用新解释器生产及另一个无 GPU 解释器回读，六步串行，各步退出 0 且凭据相符才继续。19 件包、25 项绑定及 17 份本机凭据独审通过。尚未预记、部署或发令。[C081][C082][C083][C084][C010][C085][C086][C087][C080]

每颗 5,858 窗、148,468 动作，合计 445,404 动作。空窗零动作零参照。末槽移出再放回以同输入 F 的 S0 作内部数值参照，保留真实批位置和首选，不能把摆放差归给顺序。净输出约 3.218 GB，0.182 卡时仅等行速，另计装载与回读。放卡后 HP07 优先。若 HP07 尚未就绪且短作业不会延误接卡，可先 O。[C007][C065][C081][C010][C085][C086]

**正式出数。** 保留 P7 的 39/39，不重跑。依补充第 565–568 行和 v0.5 第 139–149 行，三颗私封闭合后才完成精确文本独审、负责人批准及原时间戳，另准训练制表。最终绑定模型、校正表、O、资格及读者后再准主读，噪声和曲线另行。新增 read/three.py 接同流首选核对、三颗独算、门、共同抽样和合并前阈值记录。原生过滤前 5,867 与 5,858 缓存须逐一交代 9 个例外。36 列、两类供体、正控和独算沿用下列模块，尚未经真实流验证，不能由训练私封推出 W4 或 W2。[C012][C088][C089][C013][C090][C091][C092][C093][C094][C095]

## DenseTNT WOMD [C007][C065][C066]

**118 仍在跑原子集。** 原端 12:59:12 的 cl1307_state02 核到 96＋36＋0＝132/288，只有 06 总检退出 0，原双卡四进程。三处新根均不存在。原任务每颗 96 片触发总检。须见 288 不重标记、三颗总检退出 0、FINISHED_288、原两路退出 0、无 STOPPED、真实进程退出且两卡释放。原程序不会自动启动统一 B，协调收货时回原端接续。[C096][C097][C098][C099][C100][C101]

**两域入口复核均通过。** 原端 cl1307_dense118/r1 的 B1 清单 14 项、B2 清单 19 项，外加参数程序与契约均已核。B1 主账依次核 S0、D、R、O，六路 60 帧、原始对数分数及首最大，每颗 3,299,254 动作，每行 5,845 B，三颗净 57,852,418,890 B。逐窗写后核与一次独立全读。B2 单独训练域 100 根、每颗 36,854 条。原接入参数顺序已修正，training.py 第 9–19、104–115 行对同一配对流保留独算输入，主算右归身份送核，独算按 CL1148 近端插值并比切点和表的原始字节。接入不要求二读，未开本次生产件。[C102][C103][C104][C105][C106][C107][C108][C109][C110][C111][C112][C113][C114][C115][C116][C011][C065]

**先后顺序已通知原端。** 12:32 两盘按规划合差 18.234 GB，12:52 合余 6.308 GB，12:59 可用 48.175 和 63.048 GB。按默认分盘先做三颗 B1，第二盘预计只余约 19.633 GB，低于 boot.py 第 107–117 行 B2 每颗启动所需的 20 GB。放卡时重核配额、块、整窗分配、索引与临时峰值。若冲突仍在且 B2 独立就绪，先 B2，独算收货后用完成凭据置 training_done 为真重排 B1。优先同批，否则先 06、07，08 取当时实余量，不能假定前两颗完成就回收空间。[C007][C117][C110][C112][C118][C011][C119][C099][C100]

两项 a01 均未签发或占卡，现场仍需核真实构建、输入、有效配额、权限、新根及预记，运行中核 PID、设备、实载库、独算与退出。B1 约 28.009 卡时，B2 约 0.389。理想双卡 B1 加串行 B2 约 14.39 小时，另计新读写及复核。旧 15.23 小时含转运代理。B3 若另批，可按原生账逐项重建键序并流转每路前 30 帧，三颗净 29,030,135,946 B，接收端须独立校验，当前不转运。CL1205 与旧源保持，B4、B5、切源和正式读取未获准。[C001][C007][C065][C120][C114][C099]

## MTR WOMD [C001][C121][C122]

**06 仍在原作业。** F 原回读退出 0。13:03 的 #9507 第 19–24 行，原 run.log 第 124 行于 12:58:49 报 C 2,500/5,858 窗，1,399,226/3,150,786 动作。2,514 个提交标志不计作验收。近 300 窗和累计动作速度推算 12/17 04:42、09:58 完成计算，另计回读及 1.5–3 人时。12/17 06:00 按原安排查状态，不承诺届时结束。[C123][C124][C125][C126][C127][C128][C129][C001][C012]

收货用 mtr/receipt.py 对照两臂真实环境、退出与摘要，按首选、返回次序六路、64 路同号分别核严格超过 1 mm 的动作，列首选、次序、集合变化、A 动作均值、W 窗内最大值的窗均值。现有逐动作明细以同号超线为入口，另两类差额必须报缺。逐字段复核 32 窗、21,357 动作，原锚 0／0／4。旧 medium 718 同机窗首选、次序、集合变化 162／1,927／581，5,140 混机窗为 1,367／12,096／3,864，分列不补算。[C130][C131][C132][C122][C012][C133]

**三颗训练核验。** mtr/ROOTS 与 BINDINGS 接 100 根、486,484 条正式成员，排除 507 条，按场景和中心对象映射。06 和 08 的运行配置与顺序摘要相合，08 外部预期字段缺失不据此认定实际消费。07 的 a0008 终态权重、配置摘要及恢复链已定位，旧 a0004 的顺序不能替代 a0008 实录。MTR 原执行目录、上轮 MTR_TRAIN_HITS 和 SEARCH 未定位合格同源逐记录数组或校正表。下一步先补 07 对应正式配置原证并核训练自车映射，既有 142 身份来源不能直接当作 241 读取许可。[C014][C121][C134][C135][C136][C137][C138][C139][C140][C141][C142][C143][C144][C145][C146][C147][C148][C149][C150][C012]

同源路径用原末轮 40，训练侧只取冻结成员中的自车，先无未来前向，再在独立训练配对域按记录等权制表。原始 64 路首最大与全 64 加权保留，速度至少 0.5 m/s、九切点右归、各层至少五条，低速不校正。train.py 第 12–94 行与 check_train.py 供独审，后者在同一流按排序手算切点、逐元素中位数、逐条分层再核。按 48,379 场景每颗至多一条、三颗及第 31 行历史批速、单行速，纯前向量级约 0.16–1.24 卡时，未含输入构造、装载、读写、复核，未获生产许可。[C147][C148][C151][C152][C153][C014][C121]

原始首选与实际 NMS 六路的关系只在已准的完整性流内核。尚未见真实反例，若可替换 S0 的首选落在六路外且影响 N4 才单报。同支持只将 F 的冻结选择套给 C，不能另拟合。**mtr/AFTER06.tsv 是条件申请准备稿**，06 通过且需保留三颗同口径时建议在 139 依次重算 07、08，30.83＋29.42 卡时另计回读。若 06 尚有选择影响待查，先定位。08 有 2,213 个历史跨机窗，06 不能替代其环境证据。尚未送签或启动。[C090][C095][C154][C155][C153][C122][C012][C001]

## NDPNet WOMD [C001][C156]

**新增两片，合计 127,597 动作。** #9506 第 14–17、22–27 行，N1 07 s01 的 88 窗 60,760 动作、N2 06 s16 的 109 窗 66,837 动作，均退出 0 且核对通过。全长单坐标峰值分别 0.023205 和 0.040559 mm，新增首选变化及超 1 mm 均零。N1 07 前两片共 123,194 动作。N2 06 前 17 片 1,112,744 动作，仍为 s01、s14 两次首选改变，全长峰值 0.367866 mm。s14 整片 0.053431 mm 不能指派给翻转行，更不能作位移或收益。原 V 仍失败，噪声科学暂停。[C156][C157][C158][C159][C012][C001]

原队列 N1 三颗、N2 仅 06。既有三账保留，V 反例不证明主账身份错。无噪声仍缺原进程环境、实根和表、最终支持与读者、K6 实际验收。仅复核 S0 代理 0.282 卡时不能证替换菜单，若历史环境不能满足签字，S0＋R 约 144.45 卡时才覆盖两臂，仍不替代其余必需臂，全账约 158.74 卡时。未找到等效低成本替代，不启动重建。[C160][C161][C162][C012][C001]

## nuPlan 及六机安排 [C001][C129]

**Wayformer 241。** 负责人第 135–166 行的行政签收修订只管开发三颗各自首次。历史 3×43 与候选核对，40 件继承，主管、realbind、启动脚本三件变动，另核启动器和外层。桌面程序分开首次成功锁、归档声明、真实退出、收权、目录同步与同号对账。新 verify_binding.py 按实际签件检查参数、三颗各自绑定、登记、释放和代码清单，未生成授权。缺实际新根、解锁、重签和现场复核，outer.py 第 17 行仍未绑定。O4 首次公开成功立即锁定，待核和中断不重开。无不可共同改写的技术保证。06 独立、07 与 08 条件接续，尚不部署或启动。[C163][C164][C165][C166][C167][C168][C169][C170][C171][C172][C173][C048][C049][C174][C175][C001]

**Wayformer 142。** 沿用 04 r5 的 38 件。convert142 第 41–58 行只给 243 对，未在已核 241 交接和 142 适配中找到获准的城市、车辆、日期与分片映射。仍缺名单、实装父端核签上下文、前序绑定、现场构建与隔离暂存、操作许可。101 合成窗不覆盖 L＝0 未满原生槽，E-A/B 维持 150 卡分钟、顺排 135 分钟。等 GPU1 原训练自然结束，不暂停。[C012][C176][C177][C178][C168][C001]

**12/16 台北 12:52:23–26 的现场。** 命令与时间见各对照原件，243 主机时钟落后约 204 秒，估时用台北。所有区间均为两种速率外推，不是保证或预约。[C096][C074][C179][C180][C097][C181][C182][C183][C056][C184][C185][C156][C157][C158][C128][C129]

- 241 GPU0 仍为 MTR PID 3892119，GPU1 返回 Unknown Error。按前述顺序接 HP07 与 O。[C056][C186][C007]
- 142 GPU0 MIG 为 WF-T，GPU1 PID 2751054 跑 MTR nuPlan 07，第 10 轮 batch 2449。按近四轮和最近一轮，约 12/20 06:25–17:08 自然结束另计末检。06 只作开发、08 保持暂停。[C074][C181][C129][C001]
- 118 双卡四进程，近 4 和 8 片滚动外推约 12/17 12:33–15:21 计算结束，另计总检。243 原 N1 06 完成、07 为 2/48，N2 06 为 17/48。按最近一片、两片，N1 余 94 片约 12/23，N2 余 31 片约 12/18 晚，未计总检及竞争变化。[C096][C156][C128][C129][C099]
- 139 GPU0 当时未见计算进程，仅作 MTR 后续候选。133 三个 CarlaUE4。未迁移、抢占或预订。[C179][C180][C182][C183][C001]

## 第二、第三个模型及现在需要负责人决定的事项 [C001][C007]

**当前无需重签。** 第二个同口径模型优先 Wayformer。冻结与精确文本审查争取在私封验收后立即完成，与 O 排队并行。若 O 能在 12/17–20 放卡后衔接、私封和制表获准完成、正式读取器及独算同步就绪，按原复审约半日、读数与对账约 1–1.5 日的规划，争取 12/19–22。12/22–26 仍作较慢情景。时间取所有实际前件的最晚者，不能用私封算时预测正式读数。[C012][C001][C063][C065][C088][C013][C129]

第三个模型让 DenseTNT 和 MTR 按合格时间竞争。118 若 12/17 放卡且准入和配额均满足，统一 B 最早 12/18 加新读写及回读，尚差 B3–B5、切源与读数，若这些在 12/20 前闭合，再按 1–2 日读数复核的规划假设，争取 12/21–22。MTR 若 12/17 午后即准重算，两颗最早 12/20 左右结束计算，另计训练来源、证书验收、正式读取。这些日期只是条件估计。[C001][C012][C007][C154][C129][C065]

下一次真正要裁定的事项取最先就绪者。WF-T 成功收货且独审完成后，送确切科学文本与时间戳，表和正式读数仍按原序另办。06 科学验收后按结果送或暂缓 139 两颗。D 的后续转运切源、AutoBot 的正式唯一追加评估和 Q6、nuPlan 真实操作均保留原边界。独立服务不建设，不需负责人另找设备、管理员或代做日常计次。本轮按负责人第 781 行直接交本人。[C001][C007][C004][C154][C088][C015]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，授权范围与实际执行分别列示。

ZX00 [C001]　H91 [C002]　H92 [C003]　ZQ19 [C004]　ZH02 [C005]　ZW13 [C006]　ZQ00 [C007]　ZX04 [C008]　ZW21 [C009]　ZQ30 [C010]　ZA70 [C011]　ZX06 [C012]　WT08 [C013]　MM01 [C014]　ZH00 [C015]　ZH01 [C016]　ZX01 [C017]　ZX02 [C018]　ZX03 [C019]　ZH07 [C020]　ZH08 [C021]　ZH11 [C022]　ZH12 [C023]　ZH13 [C024]　ZQ02 [C025]　ZA60 [C026]　ZA61 [C027]　ZA62 [C028]　ZA63 [C029]　ZA65 [C030]　ZA68 [C031]　ZA69 [C032]　ZA82 [C033]　ZA95 [C034]　ZA86 [C035]　ZA87 [C036]　ZA88 [C037]　ZA89 [C038]　ZA90 [C039]　ZA91 [C040]　ZA92 [C041]　ZA97 [C042]　ZA98 [C043]　ZA99 [C044]　ZT04 [C045]　ZT10 [C046]　ZH15 [C047]　ZB15 [C048]　ZB16 [C049]　ZA76 [C050]　ZA77 [C051]　ZA78 [C052]　ZA79 [C053]　ZA80 [C054]　ZA81 [C055]　ZS08 [C056]　ZX25 [C057]　ZX26 [C058]　ZX27 [C059]　ZX28 [C060]　ZX29 [C061]　ZX30 [C062]　ZW10 [C063]　ZW11 [C064]　ZM24 [C065]　ZM25 [C066]　ZW14 [C067]　ZW15 [C068]　ZW18 [C069]　ZW19 [C070]　ZW20 [C071]　ZW28 [C072]　ZW29 [C073]　ZS01 [C074]　ZT07 [C075]　ZT08 [C076]　ZT09 [C077]　ZW22 [C078]　ZW25 [C079]　ZA73 [C080]　ZQ22 [C081]　ZQ25 [C082]　ZQ26 [C083]　ZQ29 [C084]　ZQ43 [C085]　ZQ44 [C086]　ZA72 [C087]　CC20 [C088]　CC21 [C089]　OB65 [C090]　ZQ14 [C091]　ZQ15 [C092]　ZQ16 [C093]　ZQ17 [C094]　ZQ18 [C095]　ZS00 [C096]　ZS04 [C097]　DD17 [C098]　ZA83 [C099]　ZA85 [C100]　ZA96 [C101]　ZQ03 [C102]　ZQ13 [C103]　ZQ35 [C104]　ZQ36 [C105]　ZQ37 [C106]　ZQ38 [C107]　ZQ39 [C108]　ZQ40 [C109]　ZQ41 [C110]　ZQ46 [C111]　ZQ47 [C112]　ZQ48 [C113]　ZQ50 [C114]　ZQ51 [C115]　ZQ52 [C116]　ZQ34 [C117]　OB92 [C118]　ZA71 [C119]　ZQ45 [C120]　MM02 [C121]　ZM11 [C122]　ZT00 [C123]　ZT01 [C124]　ZT02 [C125]　ZT03 [C126]　SV11 [C127]　ZT06 [C128]　ZT05 [C129]　ZM23 [C130]　T12 [C131]　H22 [C132]　CC31 [C133]　ZM00 [C134]　ZM01 [C135]　ZM02 [C136]　ZM03 [C137]　ZM04 [C138]　ZM06 [C139]　ZM07 [C140]　ZM08 [C141]　ZM12 [C142]　ZM13 [C143]　ZM14 [C144]　ZM16 [C145]　ZM17 [C146]　ZM18 [C147]　ZM19 [C148]　ZM21 [C149]　OB44 [C150]　ZM20 [C151]　ZQ49 [C152]　ZM10 [C153]　ZQ20 [C154]　ZM09 [C155]　ZS12 [C156]　ZS13 [C157]　ZS14 [C158]　ZV12 [C159]　N25 [C160]　N31 [C161]　J62 [C162]　ZB00 [C163]　ZB01 [C164]　ZB02 [C165]　ZB03 [C166]　ZB04 [C167]　ZB07 [C168]　ZB08 [C169]　ZB10 [C170]　ZB11 [C171]　ZB13 [C172]　ZB14 [C173]　OB72 [C174]　ZQ21 [C175]　UU12 [C176]　OB93 [C177]　ZB05 [C178]　ZS02 [C179]　ZS03 [C180]　ZS05 [C181]　ZS06 [C182]　ZS07 [C183]　ZS09 [C184]　ZS10 [C185]　ZS11 [C186]

```claims
C001 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1307_keyan10\DECISIONS_CL1307_r2.tsv | 339fdfb8ed2f89b20b5f238ecd1cd93017fffb227e7ffcbcb4f56c602b06bb74
C005 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C006 | sha | T5\cl1307_keyan10\OWNER_WFT_REVIEW_CL1307.txt | ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c
C007 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C008 | sha | T5\cl1307_keyan10\H0_CLOSED.tsv | 65b8d2b11f7672924f5a632937b45408ed9185ee6862fdce901f07ccecf98ddc
C009 | sha | T5\cl1307_wf_womd_origin\a01\WF-T-CL1307-a01.STARTED.json | 463e3ba79620dfe20f9e2ab27cb0b92d1a0f7afaf5bf4dbc7554ae225854af1a
C010 | sha | T5\cl1307_keyan10\work\revo.txt | e372fe93393655a33e72c1e76b6acf484284dfc5610d945a42d65d73e771d82e
C011 | sha | T5\cl1307_keyan10\work\revd2.txt | d323c88166bc864c428287456cbe4102a0c9f210b06bedfd3034603d791eb4f7
C012 | sha | T5\cl1306_keyan10\SUMMARY_CL1306.md | a634a7b58800ddf030aa95dd8694c655c1ad5e017b5747e4b7f087181bc64b99
C013 | sha | T5\cl1305_keyan10_mainlines\wayformer\MODULE_WOMD_v0_5_CL1305_DRAFT.txt | 95781ccdc0b50fd1f1a1688fcb5d43f409d960b67b3bbbc57e48444585da0d9f
C014 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C015 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C016 | sha | T5\cl1307_keyan10\CLAIMS_REQUEST_HP_CL1307.txt | f3efd5d70aed206d75c21657b2d3409810e510a200268c1c4c437955b346e38e
C017 | sha | T5\cl1307_keyan10\PC_H0_CL1307.tsv | f24e480a76ec431616735a4e3e06623076948c5b5a69b816b79ab26fa24e89ca
C018 | sha | T5\cl1307_keyan10\RECEIPT_H0_heldout_CL1307.json | e055465b5c41601ff88b8a3edd127a7ea5ff79533878b5fd54f8998e08f45645
C019 | sha | T5\cl1307_keyan10\RECEIPT_H0_COMBO_CL253.txt | afccb78791759482bb9150225226ba52af8dc9220d637f463d9ea0491f1c786e
C020 | sha | T5\cl1307_keyan10\work\revhp.txt | e32966df65da021864d2828f156dfeb4e8f59b435861e186f20fb56cf2c62485
C021 | sha | T5\cl1307_keyan10\work\revhp2.txt | c9e5cfeaf6bcc8a7168a962d78fbefa6e25d830e3e0a854cb11c8097eed92d96
C022 | sha | T5\cl1307_keyan10\hp\CODE.tsv | 837b853853abfcd6888bfa20e9bf79caf13bed4382718d6e70374ddcb5e950d3
C023 | sha | T5\cl1307_keyan10\hp\PLAN.tsv | 4c32df9542b47a563eca283bf3056d5bb80e18a31c0589b47670aac24193b83f
C024 | sha | T5\cl1307_keyan10\hp\files.json | c130be02853237af3d8cbe63fb4d5e42fa4338f5b6eedbec219e38fa6a5295da
C025 | sha | T5\cl1307_keyan10\work\revhp3.txt | db8ff696a2d90b56a193d62da53a892664e5f72d65c9990e8508de1f46f4ffae
C026 | sha | T5\cl1307_hp_fd\CODE.tsv | aed3c50a78fd470b55fb90a6b741e85a20b344a1bce34b56ae00bfb2defd5e50
C027 | sha | T5\cl1307_hp_fd\files.json | 1e0528a0cd59d22c7b54b8ceba8b97c0f9039bc81bd100a72ab26009e856c353
C028 | sha | T5\cl1307_hp_fd\origin_outer.py | 671b325412b01201ddc0dfca1fd12989dff66a366416a0dffe10c92c47491487
C029 | sha | T5\cl1307_hp_fd\pc_reconcile.py | 44c2e86692be2bcf163f352cfb5e80c19d9b291a35dc9ae2f84e5f8182f8756d
C030 | sha | T5\cl1307_hp_fd\static.txt | d7a878269c1d78da403768f2e2f9f76740f8f5bf3b309f74c436d8e07ca972ec
C031 | sha | T5\cl1307_hp_fd\HANDOFF_HP07_FD.md | c5f8e6fd73ff827a2b99c7c791efd024c900e2ebcfd4f8d943531cad04f61e9f
C032 | sha | T5\cl1307_hp_fd\CLAIMS_HANDOFF_HP07_FD.txt | 80caf0a4c8ffe999590d79bd9b05984bab031750b036fb5c35223e36cc9de646
C033 | sha | T5\cl1307_keyan10\work\revhp4.txt | 852f6b1991699c89638dbc350be103759ed190cdb74b8a033cc4dbbe949bff0a
C034 | sha | T5\cl1307_keyan10\work\revhp5.txt | 0015160ab905b3dcacab73cd6f1eacc81e56f1ae9ff4a2f83083f028984bcde1
C035 | sha | T5\cl1307_hp_fd_r2\CODE.tsv | 3f1ebf66144429816758a95cbbff06db471b2236d219f93203328f5098e96c91
C036 | sha | T5\cl1307_hp_fd_r2\files.json | 8a7fa1274abef0406fffbcb0432f4df2cbb97202b5f3b13f5e78b3da43c8b341
C037 | sha | T5\cl1307_hp_fd_r2\origin_outer.py | 417213896714f186f2e28a0bdcb1cc697b0ebe4096a9b4b34cd4ed686080c77c
C038 | sha | T5\cl1307_hp_fd_r2\pc_reconcile.py | 92e0ebe2aa9966009a14893bfc0bb3452fe2317feafd902b40e60498987cb11e
C039 | sha | T5\cl1307_hp_fd_r2\SHA256SUMS.txt | 8fe9c77f04cd4f62077838acaf5a7d045407d7fae144aa4c12e7679ae2d57775
C040 | sha | T5\cl1307_hp_fd_r2\static.txt | 1de55679da525b771d59f18e71549145885242bd94612514aebd635c4a934218
C041 | sha | T5\cl1307_hp_fd_r2\patches\hp07_fd.py | da43f2e62904d57f36c7a55158b4997ff266e0a704ec6be625e0c022ef123597
C042 | sha | T5\cl1307_hp_fd_r2\HANDOFF_FD_R2.md | d49c1bde6dbc7343da218a982ad2ba5662283ea0726dff6d2c16052d2a39ece1
C043 | sha | T5\cl1307_hp_fd_r2\CLAIMS_HANDOFF_FD_R2.txt | 99a1136b3f4704bcd8caedeaab1761d84630d5dc0e3dd583571e627176d64c61
C044 | sha | T5\cl1307_keyan10\work\confirmed_static.txt | a48726f1e3637a1cd912ed761cc63268a0a6640ae31112b2ebf5b3d53b580b8f
C045 | sha | T5\cl1307_keyan10\work\msg_hpseq.json | 7bb40ff0d95ee22694f5aaa0f995c597b2b88010c09df5bb681068aa4d1e76f0
C046 | sha | T5\cl1307_keyan10\work\hpseq.txt | 9897b041120356e39bee48fdc47ed9247ecc3309951fc437553f52a4e11f7d71
C047 | sha | T5\cl1307_keyan10\hp\dispatch.py | 2e4b0504886ddc1d3c6eb7c711d2becce6261f019d3a6957f0dd782cfe699748
C048 | sha | T5\cl1307_keyan10\CHECKS.txt | 79e341c6bbfe6b038748e2d4b04dcb6f7500848171616f5020f19c5cf4d60682
C049 | sha | T5\cl1307_keyan10\work\verify7.py | 2219120c6aff094b44e88d0a9aeb9b8bb38d8585852cef134d2d732b8e8fa2b0
C050 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9503_10.4.42.241\stdout.txt | 8a2613b0df368acdc5f474d70586b83c0d8341bb6738cf7743f901bd6d5156c1
C051 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9503_10.4.42.241\request.txt | 731778c9e3f66fcaef7fa3d35d86fec34e463b65ff9a0237a7d772d14e2356d0
C052 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9503_10.4.42.241\meta.json | 701f535c9db9821971751dfd7958d02252de29992b4e2c0d91c48ea144fa2154
C053 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9504_10.4.42.241\stdout.txt | 8cf1a37ed4d6e5ca7a49a6cdc8721eb5f12643550d0d3125f6374b4986d8fc51
C054 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9504_10.4.42.241\request.txt | e42512a4d99f765f4b14481918e421db9253128929cbb63b049e5d644830fedf
C055 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9504_10.4.42.241\meta.json | 6c70fedf28c4fef5266d3ea8df6e1b8f7c655d354ae4077a8b0631e34e5c0754
C056 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9505_10.4.42.241\stdout.txt | 39582162b1d16a035d963ddfbc58d6ffacd20948dd119626c724e1e63f51e69f
C057 | sha | T5\cl1306_keyan10\auto\core\identity.py | fd5b92d56c4ddd30a26f9e6d157af452c36653457be3549754fcf030c89df390
C058 | sha | T5\cl1306_keyan10\auto\core\fields.py | adb5c9f1b3931abee809b28d2690e21ce15c78551e18dc41774b8c6430689ad6
C059 | sha | T5\cl1306_keyan10\auto\core\policy.py | 23a5ba8b5836c7152aa1700a0ed5150cfb944efdc8da90c59795b6995219def3
C060 | sha | T5\cl1306_keyan10\auto\core\pair.py | d8d843b70522f490390bbed6533b92a73e51194730be493dabfd0f447413a947
C061 | sha | T5\cl1306_keyan10\auto\core\observe.py | dd1e1b284a8d2fcc55687a510dba9fd47ffc5a863004b168b8d1e439023a342e
C062 | sha | T5\cl1306_keyan10\auto\core\transport.py | cebe670acc79207b28861f44d8377cc407ff9a52bea999b66cffff773e43a892
C063 | sha | T5\cl1307_keyan10\REQUEST_WFT_CL1307.md | f6c04fafb92975b5823bee1c31b08598cb35c918396b634b1e9dc6147b22f1cb
C064 | sha | T5\cl1307_keyan10\CLAIMS_REQUEST_WFT_CL1307.txt | 3f6380953cb6b0266dada93fba53370943d662e52e008beeb24d9fee462eab95
C065 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C066 | sha | T5\cl1307_keyan10\CLAIMS_REQUEST_NEXT_CL1307_r2.txt | 1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0
C067 | sha | T5\cl1307_keyan10\work\revwt.txt | 863d3450c1712eaf51e88f4fc56f7b019c8213e462af89b5eccf4ab1b020863f
C068 | sha | T5\cl1307_keyan10\PC_WFT_CL1307.tsv | 80a63bfd82dc45a53260152b3e1e1311cfa96610a62f5767fc2ebe7f5db29ea1
C069 | sha | T5\cl1307_wf_womd_origin\a01\WF-T-CL1307-a01.HOLD.json | 711d37093165bcfcb2c2fb06ba4abfef978796b0938751157c84387858fc4d6b
C070 | sha | T5\cl1307_wf_womd_origin\a01\WF-T-CL1307-a01.ADMISSION_CORRECTION.json | c42a4259f1c907d028d4a95de16e9f13661dc835a36bd45666e05d2505d94b88
C071 | sha | T5\cl1307_wf_womd_origin\a01\WF-T-CL1307-a01.ACTIVE.json | aabf75d20880c6cd140e6cf0534f65f1491dccbbe06706d841cc6da162c4f34e
C072 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3043_10.2.15.142\meta.json | eece0bd5a25f918a6f2fb13046ff2c53b0eef8cded135c2d4db1f316d3ca9211
C073 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3043_10.2.15.142\stderr.txt | 2d64451d8f65f6a8f7f829aa77db3e80057fee8206779b55cc5e3d4529ccb0c7
C074 | sha | T5\cl1307_keyan10\work\obs142w.txt | 5906600620cea72f791ea290049203f83e1ced806805e414a272a48e6da82b80
C075 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3068_10.2.15.142\stdout.txt | bfd0ad49337d19be56caea22169d2ae827676a31216d799ddc98142e22ce3c9f
C076 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3068_10.2.15.142\meta.json | bc886fd336fe7f9291740ebcb4d148f9fa575e8b6ca5b4dba2f15f7cefd81e51
C077 | sha | T5\cl1307_wf_womd_origin\a01\receipt_3068.json | bc886fd336fe7f9291740ebcb4d148f9fa575e8b6ca5b4dba2f15f7cefd81e51
C078 | sha | T5\cl1307_wf_womd_origin\a01\collect.py | 077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879
C079 | sha | T5\cl1307_wf_womd_origin\a01\collect.sh | 298528cbe132593873714c56ebae7ca52b630ab4720bb53e000898fb86dd303a
C080 | sha | T5\cl1307_keyan10\work\oseq.txt | 24bdc3f04d7fdae2132c78603f629a0ff84c6c2d57d626c654cbde7fd3f94dc1
C081 | sha | T5\cl1307_keyan10\work\wfo.txt | f89387c74883cae0af2562a361d3737d4fcac4df42c71501d0ab0f07cb056ef3
C082 | sha | T5\cl1307_wfo_a01\REVIEW.json | 373cccd52b2ce0be8c09fa78951852826b6ea59def50a5241980b49c5c67ff8b
C083 | sha | T5\cl1307_wfo_a01\SITE_EVIDENCE.json | 0b286be031ba2a30145ba0c5d920bd4bd9cb6b37918579f71ec76f9944ea4dd8
C084 | sha | T5\cl1307_wfo_a01\entry\FILES.json | 8bd0e92e264697f2c8ce3c8313ba798ad8b5c36570acc863bbb7b9fe631daa6c
C085 | sha | T5\cl1307_wfo_a01\entry\run.py | dc7ec167361e171568a49061460ccf5ae8b8fb0eeb53f06dfbd84f19b25a97a5
C086 | sha | T5\cl1307_wfo_a01\entry\wayformer\site.py | ca87c0c1d418441daf7a32f4b40e6936fe46acabc37570836beb05db5668a386
C087 | sha | T5\cl1307_keyan10\work\msg_oseq.json | 3c1d9be01b2df4194b23d639b1d5064cda50f6fb7e55943484311c2873aa3ef8
C088 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C089 | sha | T5\cl1036_gate_cl1027_k31_reader_pc\GATE_CL1036_CL1027_READER_AND_SUPPLEMENT_01_r3.md | 69614c1a5fb013d940930a4ec4fccf0eade32a41277cda345dd4767dfbfe113f
C090 | sha | T5\cl1306_keyan10\readers\main.py | 626612ecfa9f8da25b1753d5d778d38d1dc0cb35cedbd46c96a6596ac2670e62
C091 | sha | T5\cl1306_keyan10\readers\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C092 | sha | T5\cl1306_keyan10\readers\independent.py | 291fc4a1b72cb036db1df517462924439b0833f61312a5e2f53ac47e5ab2272a
C093 | sha | T5\cl1306_keyan10\readers\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C094 | sha | T5\cl1306_keyan10\readers\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C095 | sha | T5\cl1307_keyan10\read\three.py | b0da8587d1c8c61920f8a2422f3e70f738b115b4cf5ebd7bb0f7b5522f242b41
C096 | sha | T5\cl1307_keyan10\work\obs118w.txt | b1644a0b9464aaa62c707fcf4941b9e6318d62471a927ae7dfd84bddc6d07e25
C097 | sha | T5\cl1307_keyan10\work\check118w.sh | db5f46396fb8802f56e1dc1d2ca338c065a6d84644cde902e70de2c78d90d2cf
C098 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C099 | sha | T5\cl1307_keyan10\work\dseq.txt | 64cfb78cbad050b8a2b230efb756674067b6f2a6d864d5d10ecb8ab53ed2d0a1
C100 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1307_state02 | b5eefadecf75a70f9c9e0560836061c33e04657bd7abc00fda0be8f8455f1a28
C101 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\state118.sh | 5744fdec6113bdd64053a3bbabf09ea651bb0761a29b9016759b8c6221d6af3a
C102 | sha | T5\cl1307_keyan10\work\revod.txt | 9d9ab9d3901f11ea1e7ab16ce0f31ad1b006108075c3df7c447ab6ffbea11fa8
C103 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\recompute_table.py | 5f8143e98ee1da7d591251f4c4c2e9730158e4410a40fc0cf0f8a0b0226ee097
C104 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\MANIFEST.B1 | f0ea95e41057bd6cc52673a793d3b9ad7dcf3088d3c301b77fe16b1e27bc493b
C105 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\MANIFEST.B2 | 834f05af1451ccf4d4343bb3e422b519188810491780613901a62ebc84baf68a
C106 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\control.py | 465bf6d833532c79f380637ae17299df3edda6277a3cbe2655d961c8b6a1e0ff
C107 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\training.py | e2b37647b01061690a8efcc8ba8d8ffed5643ff9f67288546ee6987e52c0597d
C108 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\independent.py | 3088a53268d6264514faf6dd6857b1b3c6d1600f965a7acf8943e1b8cff9686e
C109 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\issue.sh | e3b7fe88af86d3d3bd513d2a21a8475af7a804beb84cd501044e318c26c7f24d
C110 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C111 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\assemble.py | ea730599b291eeb0c282ac21e023f9fc2d2ab7bfb71461efbc7833191a507135
C112 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\parameters.py | 4c66a51216c4f89c5f338bdb90b7b58bfda09ca7ac3d7ea31f612b7bd4a10c71
C113 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\STATIC_r1.txt | 975e0275c8cc3d58400f9f28dc9855dee49b7e34ed9c83903c77d11f7d29b916
C114 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\REVIEW_CL1307_118_r2.md | ad3c00ea88f7606a682db1250debe9863db88340df3b53d2144124de7849856e
C115 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\CLAIMS_REVIEW_CL1307_118_r2.txt | a91ba3f7601cb989e719c927a19036e061020ad075bf0eff65c05f69798a2682
C116 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\PARAMETERS_r1.txt | bc21191402f09fa04aaa64c82354d1d87a60f5b3392e935ea9c085bc7052715a
C117 | sha | T5\cl1307_keyan10\dense\SPACE_r2.tsv | c3c9d73c5a10348b882e14bc300a04f78c5b4c0f99fb32909a7aa0e0eedc8f5e
C118 | sha | T5\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C119 | sha | T5\cl1307_keyan10\work\msg_dseq.json | a383cc3d2696760a95ee471f10aa82ae9f370ac5051fa6d34992b2466c39ce87
C120 | sha | T5\cl1306_keyan10\dense\b3.py | bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878
C121 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C122 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C123 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9507_10.4.42.241\stdout.txt | ecc3b83eb63128fc107317ae18b3dcd69acc092483566cbe7bd6cfa4bef0d576
C124 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9507_10.4.42.241\request.txt | bcd8fed463f2231be273a493b079e88feaee2b4c9d656e39c2b4e81e61e38960
C125 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9507_10.4.42.241\meta.json | c72ff84c38e1ff60152e20f07d3b52ca730b037f390167d7f6df1fd41000cd5e
C126 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9507_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
C127 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9492_10.4.42.241\stdout.txt | b4d84bfbcd957534f21cfe3e4524dae1c0e99b366076999b524dc95e91729077
C128 | sha | T5\cl1307_keyan10\work\current_r2.py | 606e66ac59157b65a9e116af5161522c3177520473a29aeb2c04d901d51a22ca
C129 | sha | T5\cl1307_keyan10\ETA_CL1307_r2.tsv | f9211bc0db8b3edb54be00d9191c43c1c504d382e21e2211a696a188914cbb3d
C130 | sha | T5\cl1307_keyan10\mtr\receipt.py | cb054d0c81ce6079d8ce23f7d4614d6adbcd58610162c66a7420b7e44fb4856c
C131 | sha | T5\cl1301_keyan10_mainlines\mtr\AFTER_COMPLETION.py | eddb0cc5da4e885672cd865defb2e3c775d400f639a4146112ff572f884b18bb
C132 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C133 | sha | T5\cl1305_keyan10_mainlines\readers\READERS_CL1305.md | efd21584f2486bd22c4c6aff6fa27d1e546122b4eff1a5f69c172a73ab23d504
C134 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C135 | sha | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665
C136 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_job_241_womd_membership_prepare_v1\womd_membership_spec.json | e9a83c20b12890c41e975c0da978ff328a5e725c40fa647fb1e78248a8daa163
C137 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_wait\mtr_ordered_data.py | 58cb75f1773697928fd74b155eb38c1bb5959966e362d2ff2c24d2537369ed8e
C138 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C139 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C140 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s07_formal__RUN_IDENTITY.json | d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790
C141 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__RUN_IDENTITY.json | 4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce
C142 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\observed\6252\MTR_WOMD_S20261006_NAS.json | efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548
C143 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6697_10.4.42.241\stdout.txt | e4a42123a2673dd623303600704886d065e46cb6319a8ec8422b17032d2e8532
C144 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\config_s08_a0004.json | b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b
C145 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6675_10.4.42.241\request.txt | c5b793eac8119592eaefdadb5f813230d182454476bf65768af6e7dd267ced36
C146 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6675_10.4.42.241\stdout.txt | 424c86774cebb0af0acc0b68bb0e74e003ed7f2b23dfefa808ba1d068fd11268
C147 | sha | T5\cl1307_keyan10\mtr\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C148 | sha | T5\cl1307_keyan10\mtr\BINDINGS.tsv | 8303059be1e49c4157fc273f2087290483b461559e6fd4fcc457c0b67b9545f0
C149 | sha | T5\cl1307_keyan10\work\mtbind.py | 98d0f7fd33a36399959a855a68feeba6af74773da87908b78c418abf38e54a1d
C150 | sha | T5\cl1306_keyan10\wayformer\ROOTS.tsv | f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9
C151 | sha | T5\cl1307_keyan10\mtr\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C152 | sha | T5\cl1307_keyan10\mtr\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C153 | sha | T5\cl1266_mtr_womd_highest_139\REPORT_CL1266_READOUT_139.md | 76aae6f046a7db8a091414cd3942dbe8c7cec9c7779ffdd09429d1f81937d134
C154 | sha | T5\cl1307_keyan10\mtr\AFTER06.tsv | aba579e4785d636af4fd66bd4d9547916ef2fe80fa6c3846a0cd50a9e25e1af4
C155 | sha | T5\cl1245_mtr_womd_primary_path_draft\DRAFT_CL1245_MTR_WOMD_ANNEX_W.md | 980b1d09e3782e26d61441f4df525b024a1a299831aa7ebcc43c9dadfded1f0e
C156 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9506_10.4.42.243\stdout.txt | 5a4a720bed46a424578771d0fa04f9b8b3cdddcbf03db9296e393dc579a8936e
C157 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9506_10.4.42.243\request.txt | a6b50b641c8953f330adc75c5ad9057fb9911dd17648b69345ef71e10a88a19d
C158 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9506_10.4.42.243\meta.json | 68d2ea40a04cb4d378c0fb104e6a14a3a4c764bebd6380327c2dad9fa4770833
C159 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9500_10.4.42.243\stdout.txt | 5b6aeb2b55f944cfe90212d888173385cc79858d03f74ad28b685a8f4ad25966
C160 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C161 | sha | T5\cl1298_ndp_v_scope\ENV_CL1298_NDP.tsv | 9bcbbdef2921576cc9276b5295a35b6f1da3e38cd84e634b420151be37438b06
C162 | sha | T5\cl1303_keyan10_mainlines\womd\NDP.tsv | 42e919dca085732ec1273ab76e5d40a5150ca54a36a7c4e60574ea0c24af99e0
C163 | sha | T5\cl1302_keyan10_preparation\site\CODE43_r2.tsv | 5eb0203bfbf50bf4702f6cec0c349cf1faffbaf315df9d4d73b1606a7c886468
C164 | sha | T5\cl1302_keyan10_preparation\site\b\launch241.py | 53bf07b77d97fe5b47f9bdc7aeb76cbcfdb73a3d52f9806b445288e5b7d96329
C165 | sha | T5\cl1302_keyan10_preparation\site\b\launch\blindfit_launch.sh | ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22
C166 | sha | T5\cl1302_keyan10_preparation\site\b\cl449\realbind.py | 8cebd72c0084ccc96a83277625c10812894f643e87099d461ac59b9cf39550b5
C167 | sha | T5\cl1302_keyan10_preparation\site\REBIND.tsv | 0653586aeaf8cb7e186d21bccdc9664e358b1796baaacb38892e0a327d580731
C168 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C169 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\ARGUMENTS.tsv | 0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2
C170 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\derive.py | ee4837f086e72505f00d61c8662d4a7bd13dcdd666120d369f81a12198439f6a
C171 | sha | T5\cl1306_keyan10\DECIDE_B_CL1306.md | 785289ae745f5a967e8b6b2d5812291f6383bcfdff30d4048faebf71f1309326
C172 | sha | T5\cl1307_keyan10\nuplan\desktop.py | e3be987a91f9038c03c9f9cf0a575147ceccbf6b65cf454a2e755b066464c95b
C173 | sha | T5\cl1307_keyan10\nuplan\RECHECK.tsv | 4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c
C174 | sha | T5\cl1306_keyan10\nuplan\outer.py | c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f
C175 | sha | T5\cl1307_keyan10\nuplan\verify_binding.py | 563a792984fce68b266c05a4c7ec840253f640a3d7e32c7ef6680402b56ffcf7
C176 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\convert142.py | 3acd0b6b3c2bc6da725ff67bcdcfa6c32eafbbc79b3605f1a74821fe64337897
C177 | sha | T5\cl1306_keyan10\nuplan\metadata142.py | 05c49f6f457ada8ee2e6f4befc0568223aaa3924b6ce19dc6cd157b809feaa8e
C178 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267a_members\REPORT_CL1267A_MEMBERS.md | 8caab604a0c0757bfb7804b3c85c727c08483ad254291e05f43e0e0e6b4a71b6
C179 | sha | T5\cl1307_keyan10\work\obs133w.txt | 6ad87e3921721d6bb9952df9a5fa0b207a3f1a5900c739b0cef3b84a34643d98
C180 | sha | T5\cl1307_keyan10\work\obs139w.txt | d2dc3d24f42f37363d9c0a7717b7fe05827decb8f3dddb2e3daa3523372d7384
C181 | sha | T5\cl1307_keyan10\work\check142w.sh | cfe1d109c2e35d8ff9ab8b00a7028d3faa5a8f1e0bf18a264c36fe24f85763e4
C182 | sha | T5\cl1307_keyan10\work\check133w.sh | 43ce40836a515e9dd9508f04f780a42a0b2b15bfa683515c75f9652fd1d6cb51
C183 | sha | T5\cl1307_keyan10\work\check139w.sh | 06512c8305a8592b75c11da4c01bd84b2a59021f75ffdcd308713b78c1ce1ad5
C184 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9505_10.4.42.241\request.txt | bcd8fed463f2231be273a493b079e88feaee2b4c9d656e39c2b4e81e61e38960
C185 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9505_10.4.42.241\meta.json | be99ed40030b0c118b1e1fd0d82b94254e87173e9eb7b68ed59c8d460d5f43d2
C186 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9505_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
```
