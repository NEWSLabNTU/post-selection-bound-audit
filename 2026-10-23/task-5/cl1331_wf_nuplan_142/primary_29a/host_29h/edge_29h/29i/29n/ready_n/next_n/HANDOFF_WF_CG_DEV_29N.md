# Wayformer nuPlan　CG(F0) 开发终拟合入口、用量与 CG_S 证据 [C2010][C2012][C2013]
Tier 1 - 限原程序岗的本机静态核对和排期说明。真实拟合须负责人单批，旧参数保持封存 [C2010][C2012][C2013]。
Action: none
台北 2026-12-29 13:52。**补充分析，非登记终点。** 建议沿原 241 数值环境另接只拟合 CG(F0) 的受控分支。现有函数能承担校准、岭、门和独立选参，旧入口直接运行会再次拟合原有策略。按旧发布规律、相近负载且各颗赶上首槽估计，每颗约 15 分钟，三颗按原顺序及相近交接速度预留约 50 分钟。没有 CG(F0) 独立实测。这里未制作启动票、未接站、未触及真实输入或原封存物 [C2010][C2012][C2020][C2023][C2032][C2034][C2037][C2038][C2053][C2054][C2065][N01]。

## 0　原权与第零步 [C2010][C2011][C2012][C2017][C2018]

实收派发与相邻回执的两个摘要、填时后摘要、43 项、零标记和末行 RESULT: PASS 核符。另核补臂口径页及其指定第三份回执、原开发计时回执及核验时点说明。原两技能第 07 版及 v4 适用。受托写端 #12832 的公用状态为 SOFTWARE_ONLY，未启用。独立读回岗的验真与出具不由本岗替代 [C2010][C2011][C2012][C2013][C2014][C2016][C2017][C2018][C2023][C2024][C2025][C2026][C2052][C2053][C2068][C2069]。

逆核时将补页第四节与负责人最后限定合读。Wayformer 是构建开始后、见本格评分前追加的描述分析。仅 S 减 CG(F0) 回答主比较，S 减 CG_S 只作同参诊断。方向相反时分列，CG(F0) 未齐由负责人决定等或舍，舍时主比较留缺。原 11.6 的盲态边界仍在，新增分析的例外没有打开原件或授予新的开发读取权。旧三颗的首次执行与接续均已结清，不能再用。现有程序缺 CG 输出与补页提出的缺项一致，未见相反行政依据 [C2010][C2012][C2013][C2015][C2020][C2021][C2022][C2023][C2024][C2037][C2046][C2053]。

## 1　入口与最小增量 [C2027][C2028][C2029][C2034][C2037]

**原路。** 原准 B 包以申请第 13 行的 CODE43 清单为准。对照 43 项目录中的本次相关 14 件和来源表中的 4 处绑定。桌面 adm02/admit_pc_adm02.py 绑定已用的三颗原号。原 B 外壳 blindfit_launch.sh 第 6 行交 setB/launch241.py 第 19–69 行，按系统核版本、显式原令和独占预约，再交 B 版 cl449/supervisor.py 第 271–334 行，由其传入同次绑定给 cl449/worker.py。旧 CPU 树的同名发起器不适用。原签发、入口、私存和返回均不得借给本次另一次拟合 [C2020][C2021][C2022][C2023][C2027][C2028][C2029][C2030][C2031][C2032][C2033][C2053]。

**断点。** worker.py 第 232 行先造无标签输入，第 248–280 行依次核开发许可、排他占读、输入身份和受控取窗。第 292–300 行调用 fitcore.run_section2 后另跑 P_diff。fitcore.py 第 285–314 行只会全量回拟 N6 和 S，直接调用 fold_scores 也会算 N6 和菜单。seal.py 第 46–100 行交接结构含原臂及 P_diff。旧整套入口无法直接充当 CG(F0) 单臂运行入口 [C2034][C2035][C2036][C2037][C2039][C2053]。

**建议接法，未实施。** 在另版受控入口中沿用原开发身份关口和同次取窗，保留有符号误差 E，单独组织折外岭预测、连续修正、十二格选择和一次全量回拟。无需新模型训练或前向，无需重跑 N6、S、P_diff 或借菜单臂。只为 CG(F0) 新建独立封存和最小公开回执，不能把旧交接的空字段或旧选中行当作新结果。工程前提是新入口及相应输入绑定、独立验收与负责人单批，原生产规则的实证留给实际发前核验 [C2010][C2012][C2013][C2015][C2034][C2037][C2039][C2040][C2041][C2042][C2043][N01]。

## 2　拟请批的读集及选择口径 [C2013][C2015][C2019][C2034][C2035][C2036][C2037]

|范围|最小用途与边界|
|---|---|
|每颗的身份与索引|20261006、07、08 各自的原 Wayformer 开发模型及正式预测账身份、同一 2,915 窗和 40 车日、录制及城市分层、同序窗口主键和五折表。输入检查依原特征清单、开发缓存索引、评估名单和账首、分片及装批绑定。模型身份随账核实，不要求再载权重前向 [C2019][C2020][C2023][C2032][C2035]。|
|无标签输入|逐窗原生 S0 的 Top-1 轨迹 Y0，原多模态预测及概率用于 15 列 S0 摘要。可替换窗沿原顺序构造 F0，含 18 列上下文、N/100、L/100、锚点自车速度及上述 15 列，共 36 列。需要合法替换资格和折内支持。旧 LabelFree 还会检查动作枚举并读完整账行和菜单。若复用它，审批需要明确这一读幅，不能只报 S0。连续修正计算本身无须挑菜单 [C2035][C2037][C2043][C2047]。|
|开发目标|各颗以原开发 H5 身份、逐窗唯一组映射、开发专属解锁及逐颗新授权核准受托读取。按原每颗每窗一次估，共 8,745 次受控取窗，只有 2,915 个不同窗。只需同窗前 30 帧有限 xy 和 30 个全有效二值掩码，E 为 Y0 减目标。旧 truth_pass 同时算 J0，单臂需求可止于 E，保持原校验，不需另算或披露 J0。没有留出标签需求 [C2013][C2015][C2020][C2023][C2034][C2036][N01]。|

1. 使用各城市内原车日排序轮转五折。评估折 k 的 C-med 排除 k，训练折 j 的残差排除 k 和 j。P10 空桶才退 P3，双空停止。可替换训练行上使用原标准化、常数列处理和 36 输入至 60 输出的岭回归，验证折不进入训练。最终全量回拟时每个训练残差仍排除自身折 [C2015][C2035][C2037][C2040][C2041]。
2. 只保留修正臂的零尺度 κ＝0，独立选择 α、λ、τ。这里的 κ 和 N6 的步长网格分属不同定义。禁止先跨尺度选赢家再置零，也不能抄 S 的选中行。可复用 cl253_core.py 第 18–19、116–135 行的五个 α、八个 λ 及 select_joint3。对每组取 p＝λe，其中 e 为该折预测的校准后残差。按 cl248_core.gate_score 取逐帧二维范数平均再乘 1000，按 cl244_core.corr_gain 取未过门的增量。cl253_core.cg_outer 可表示固定门动作。不能把 cl248_core 自己另一组 λ 网格带入 [C2013][C2037][C2040][C2042][C2043][C2044][C2053]。
3. 同一组五折折外分数合并，取可评分且可替换的有限分数生成十二个原编号门槛，保留重复格及合法无穷值。严格大于门槛才出手，过门输出 C-med 轨迹减 p，否则保留 C-med。无合法替换不出手。用 cl245_core.grid_candidates 和原 agg3 对全评估窗补零，窗、录制、车日逐级等权。最大 U 容差沿 1e−6 mm，并列依次取较小 λ、较大 α、较低动作率和较小原格号 [C2013][C2015][C2037][C2040][C2041][C2042][C2043][C2044][C2045]。
4. 用选中 α 在全部开发支持回拟一次，独立保留校准、标准化、常数掩码、列顺序、岭参数、λ、数值 τ 和原格号及内部选参表。保持原盲态，不能据留出分数另取分位点。任何候选收益、所选参数、动作率、是否全弃权均不公开。上述是程序对应说明，未取得或验证任何实际参数 [C2015][C2037][C2039][C2040][N01]。

## 3　排期的可证部分 [C2020][C2023][C2034][C2037][C2038][C2053]

每颗最多五折乘五个 α 共 25 次折内岭拟合，再加一次全量回拟。每折无可替换评估窗时跳过该折。λ 和门槛复用折外预测，每颗 5 × 8 × 12＝480 行，三颗共 1,440 行、最多 78 次岭拟合。零尺度下 201 份修正候选重合，按补页使用直接修正的同定义计算，免去重复构造。完整数值等价尚未实证 [C2013][C2037][C2040][C2041][C2043][C2045][C2053][N01]。

原开发回执第 13–15 行记台北 2026-12-20 三颗各 901 秒。三段合计 2,703 秒，从 20:36:06 到 21:24:14 共 2,888 秒，之间空档合计 185 秒。原单第 8 行首发 900 秒，worker.py 第 124–133、351–352 行等待发布，receipt.py 第 19–20 行的时间是发布槽。旧单每颗 28,800 秒是原保护上限。上述记录不能给出纯计算秒数，也不能按候选行比例缩放 [C2020][C2023][C2024][C2033][C2034][C2038][C2053]。

原包仅 P_diff 使用 CUDA。单独的岭及门路径用 NumPy，沿原四线程环境估算，无新 GPU 数值任务。旧 worker 有 CUDA 环境核验，不能把这一判断当作旧入口可原样在无 GPU 机运行的证明。若仍用 900 秒首发、输入核验与主机负载相近且一次赶上，按原节奏单颗约 15 分钟，三颗依次约 45 分钟加交接，建议留约 50 分钟。此为排期参照，三颗串行仅作历史参照情形。新入口开发、审查、等资源另计。读取完整账、H5 摘要、文件缓存、并发负载和错过发布槽均可能改变实际墙钟时间。未量新容量或本次运行时长 [C2020][C2022][C2023][C2032][C2033][C2034][C2035][C2040][C2053][N01]。

## 4　CG_S 只核行政与代码 [C2012][C2013][C2023][C2025][C2039][C2046][C2047][C2048]

原三颗证据是首次成功锁及 ACCOUNTED_DECLARATION_ONLY。FIT_TIMING.md 第 9–15 行说明原拟合进程的验证与以后获准套用的边界。seal.py 第 64–75、189–228 行分开保存并核对 S 的 mu、safe_sd、keep、ybar、beta、alpha、lam、tau、grid 和 row。程序支持这些字段，实际持有状态未查，未开封或重新解码 [C2015][C2023][C2024][C2025][C2026][C2039]。

ref22 的 actions.py 和 bridge.py 与 INSTALL71 的两项摘要相符。bridge.apply_private 第 12 行起在同一受托上下文中按系统核验身份、账序及 F0。actions.apply_system 第 136–158、207–241 行已在内存中取得 C-med 轨迹 baseline、可替换索引和 s_rhat。若将来有获准的同次无标签套用，可在这里用原 S 的 λ 乘 s_rhat，按同一范数严格过原 S 的 τ 后从 baseline 减掉整段，未过门或无合法替换保留 baseline。不能用 S 的菜单得分、S 出手布尔或 N6 门替代。无需重新拟合或开发标签 [C2013][C2039][C2042][C2046][C2047][C2048][C2053]。

原返回未显式带 CG_S，也没有交出完整的 s_rhat。旧选中菜单、误差标量不能补出连续动作。接点依赖未来获准同次可用的原 S 参数和同窗数据，若没有合法来源，交缺。不得因缺证重开原封存件。本次未实施套用、动作冻结或断言业务等价。后续数值验收仍要核 S 出手包含、唯一匹配替换的符号及逐位一致、零尺度独立选择的一致性，均未在本轮静态检查中执行 [C2010][C2012][C2013][C2046][C2047][N01]。

## 5　验收计划、前提与命令扫描 [C2018][C2050][C2051][C2052][C2053][C2054]

先定六项文证性质和逐项单改反例，计划含脚本路径及摘要。只读 39 件明确列名的普通代码与行政文本，核对 4 对文稿回执、相关代码身份、入口、字段及旧时钟。脚本仅读取源码字节、解析语法树和计时表，128 项检查含反例与工具自身检查，退出 0。未导入原业务程序，未核未点名清单成员、实际输入、实物状态、数值效果或服务器。前提文件逐行列明支撑节次。旧版入口只作背景 [C2050][C2051][C2052][C2053][C2054][C2055][C2067]。

**首错及 E 处置。** 本会话辅助扫描器对本岗静态工具第 123 行只取末段 walk，首次退出 1。前提表尚未生成，故外层对其取摘要也报缺，原 audit_rc.txt 及 premises.tsv 均未形成。原输出、错误与命令完整留存。只打印原值的诊断显示调用是 ast.walk(route)，遍历内存语法树。先记修正原因，在独立输出目录保留原项与空危险调用预期，补核模块身份与调用者。裸 walk、os.walk 和未知对象照常识别。只复扫同一份已存命令底单一次，退出 0。未重跑静态核对，未触及冻结程序或阈值。对照见 audit_delta.diff [C2050][C2055][C2056][C2057][C2058][C2059][C2060][C2061][C2062][C2063][C2064][C2065][C2066]。

原样附 Codex 本会话第零步起至静态退出的 30 条本机命令及 4 项新增、两轮扫描输出和逐件分类表。第 14 条仅上段已收安装文证的本机审查，绑定工具依其设计核原行政引用，没有新站点访问。第 30 条为本单静态检查。本段没有 SSH 命令、服务器读数或实物访问。快照后的扫描、首错诊断、另版扫描、文书与校验属于工具步骤，单列在前提表。扫描不覆盖解释器或系统内部访问。所列行政输入已齐，新许可、当前受托持有和实跑时间均在核查范围外 [C2055][C2057][C2058][C2060][C2062][C2063][C2065][C2066][C2067][N01]。

## 原件用途及核验索引 [C2010][C2018]

SUPERSEDED-OK PRIMARY_SIGN_AND_ENGINE_29N.md 本次第 2 项和共同范围 [C2010]。
SUPERSEDED-OK CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt 实收派发旁证 [C2011]。
SUPERSEDED-OK signed_heldout_29n.json 负责人签定与保留的权限边界 [C2012]。
SUPERSEDED-OK SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md 仅 CG 共用定义、Wayformer 及验收条款 [C2013]。
SUPERSEDED-OK CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt 本次签定口径页的指定旁证 [C2014]。
SUPERSEDED-OK HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md 原登记 11.6 的折、门槛和盲态规则 [C2015]。
SUPERSEDED-OK accepted.json 仅核写端已装且未启用的公用状态 [C2016]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单指定两技能身份 [C2017]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单核对范围和纪律 [C2018]。
SUPERSEDED-OK plan.md Wayformer 原计划的开发口径 [C2019]。
SUPERSEDED-OK REQUEST_WF241_CUDA.md 前次开发原单、设备和发布时点 [C2020]。
SUPERSEDED-OK OWNER_WF241.md 前次同意的有限范围 [C2021]。
SUPERSEDED-OK RESUME_WF241.md 前次行政接续只限已用原号 [C2022]。
SUPERSEDED-OK WF241_RECEIPT_r2.md 原三颗的管理员时钟和用尽记录 [C2023]。
SUPERSEDED-OK CLAIMS_WF241_RECEIPT_r2.txt 原三颗行政核收旁证 [C2024]。
SUPERSEDED-OK FIT_TIMING.md 原拟合物的校验时点，不作耗时证据 [C2025]。
SUPERSEDED-OK CLAIMS_FIT_TIMING.txt 核验时点的审查旁证 [C2026]。
SUPERSEDED-OK CODE43.projected.sha256 原 B 包代码来源交叉定位 [C2027]。
SUPERSEDED-OK sources.txt 只绑定原终拟合普通源码出处 [C2028]。
SUPERSEDED-OK project.py 区分原 CPU 文件与 B 包引用的执行来源 [C2029]。
SUPERSEDED-OK admit_pc_adm02.py 前次桌面入口的独占与原号限制 [C2030]。
SUPERSEDED-OK blindfit_launch.sh 原 B 包外壳 [C2031]。
SUPERSEDED-OK launch241.py 原 B 包主机启动端及一次绑定 [C2032]。
SUPERSEDED-OK supervisor.py B 包的受托监督端和发布规则 [C2033]。
SUPERSEDED-OK worker.py 原 B 包数值子进程和任务范围 [C2034]。
SUPERSEDED-OK inputs.py 五折与无标签输入的原定义 [C2035]。
SUPERSEDED-OK truth.py 只核注册读取器源代码 [C2036]。
SUPERSEDED-OK fitcore.py 原终拟合方法与复用边界 [C2037]。
SUPERSEDED-OK receipt.py 固定发布时间定义 [C2038]。
SUPERSEDED-OK seal.py 原 S 字段及封存前自核源码 [C2039]。
SUPERSEDED-OK cl244_core.py 原岭回归和修正增量 [C2040]。
SUPERSEDED-OK cl245_core.py 原折排除及零扩展候选 [C2041]。
SUPERSEDED-OK cl248_core.py 只取连续臂门分数和严格门函数 [C2042]。
SUPERSEDED-OK cl253_core.py CG 联合选择、网格和固定门计算原函数 [C2043]。
SUPERSEDED-OK cl259_core.py S 并列顺序的引用链 [C2044]。
SUPERSEDED-OK core.py 原三级权重和十二格阈值定义 [C2045]。
SUPERSEDED-OK actions.py 原应用的校准轨迹和 S 先验 [C2046]。
SUPERSEDED-OK bridge.py 原无标签套用的逐颗注入边界 [C2047]。
SUPERSEDED-OK INSTALL71.json 核原套用源码版本的纯软件清单 [C2048]。
SUPERSEDED-OK static.py 本单静态证据核对器 [C2050]。
SUPERSEDED-OK PLAN_STATIC.tsv 核对前已定的六项验收范围 [C2051]。
SUPERSEDED-OK scope.txt 第零步原记录及范围 [C2052]。
SUPERSEDED-OK static.txt 唯一一次静态核对的逐项输出 [C2053]。
SUPERSEDED-OK static_rc.txt 同次静态核对的外退和脚本摘要 [C2054]。
SUPERSEDED-OK pc_history.json 本会话三十条本机命令的原始记录和逐件分类来源 [C2055]。
SUPERSEDED-OK audit.py 原辅助扫描器，证实首次停止的原因 [C2056]。
SUPERSEDED-OK audit.txt 首扫保留的原输出，不作通过依据 [C2057]。
SUPERSEDED-OK first_stop.json 首次实际退出和外层缺件的原文 [C2058]。
SUPERSEDED-OK raw_scan_values.py 仅取首错原值的本机工具 [C2059]。
SUPERSEDED-OK raw_scan_values.txt 原值和语法树调用对象 [C2060]。
SUPERSEDED-OK raw_scan_values_rc.txt 原值诊断外退与身份 [C2061]。
SUPERSEDED-OK reason.txt 辅助扫描修正前的理由与边界 [C2062]。
SUPERSEDED-OK audit_delta.diff 首版与补版扫描器差异 [C2063]。
SUPERSEDED-OK audit_qualified.py 本机辅助工具修正版，保留全部检查项 [C2064]。
SUPERSEDED-OK audit_qualified.txt 同底单一次复扫的原文 [C2065]。
SUPERSEDED-OK audit_qualified_rc.txt 复扫及工具实退和摘要 [C2066]。
SUPERSEDED-OK premises_qualified.tsv 前提文件逐件分类及所支撑的节次 [C2067]。

```claims
C2010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C2011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C2012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C2013 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C2014 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt | 81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5
C2015 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C2016 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\accepted.json | af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3
C2017 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2018 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2019 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C2020 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C2021 | sha | T5\cl1330_keyan10\wf\OWNER_WF241.md | a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22
C2022 | sha | T5\cl1330_keyan10\wf\RESUME_WF241.md | 34c499fbf3bfa5336becf6a6bb314983358f5d191534ac3e64d5924424998a20
C2023 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C2024 | sha | T5\cl1330_keyan10\wf\CLAIMS_WF241_RECEIPT_r2.txt | ab0a90cb0664d9b9686c05c25f5517304dc85f936b2dc7623d4addcd0baf8c1f
C2025 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md | 2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51
C2026 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\CLAIMS_FIT_TIMING.txt | 2ed94466e0c0cf21f98b8880e9a5250c90d6776b14aaa133cdc890bb03f2e4f1
C2027 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\CODE43.projected.sha256 | d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87
C2028 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\sources.txt | 592fd193d3c3d0641730f4c6c05595197d09d93b44ac251cecff520ca29f6775
C2029 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\project.py | c0baa99343468fad7086dd5bc248d2720fcfa4233864960313f0bd5554913e8c
C2030 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\admit_pc_adm02.py | 2d1404c64921003e76b9ed703f1af569df6773d733c23af21ddb65839818bc38
C2031 | sha | T5\cl1302_keyan10_preparation\site\b\launch\blindfit_launch.sh | ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22
C2032 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\launch241.py | 4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf
C2033 | sha | T5\cl1302_keyan10_preparation\site\b\cl449\supervisor.py | 158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0
C2034 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C2035 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C2036 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\truth.py | 1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc
C2037 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\fitcore.py | 90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5
C2038 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C2039 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\seal.py | 2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f
C2040 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C2041 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C2042 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C2043 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C2044 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C2045 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C2046 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\actions.py | 84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2
C2047 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C2048 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\INSTALL71.json | 02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95
C2050 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\static.py | 91d50cb6cc9ab919f32af0f5b1e4f7a7eda9f3bf4c8be7afaf951391b7af726b
C2051 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\PLAN_STATIC.tsv | 2abd5f501d28dd17f6839c9c55ed04efa457335392b89941a83d579a9335190f
C2052 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\scope.txt | e911c7207a68c692aeff1b81afe4bcda14b12a528e6a202f0768a96b2e6dec2f
C2053 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\static.txt | bac970e5a77c1d0240e55e3fc91ff3ea0141a19d59a1ecb5fe1d8a0e9dc95ac3
C2054 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\static_rc.txt | 94f485cd5c9fdf05e3c9de4e756ea0760f829675e3ad6cf987f5eec72363645b
C2055 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\pc_history.json | 58b4510602ec347b84bea48cd7a84a0b5573dcd1c93b3ca2c271e0801cbaaa53
C2056 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\audit.py | 48b2974e7be418b6cec389261607dcc51cc488bdd3de578e11dab6e938ad24b1
C2057 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\audit.txt | c6a12848fdfd89e6b7ce3313ca3f32eae0becb6685b30f475efaa026a39be206
C2058 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\first_stop.json | 0afc1a44ce2d3474c7ec63448705a0becb83754d9645da66de577c5ccf2d3a55
C2059 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\raw_scan_values.py | 715fad0158ecd475fabc081c67fea637273c4646957c9ec29f19a79b7ecf4f3c
C2060 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\raw_scan_values.txt | b4e6a92a027eeab6cf38319da18eab9ee14ee2353bc146e385dc8a95126e5f93
C2061 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\raw_scan_values_rc.txt | 697f99d0f7318cd7dd8424f10e39aa7d0b8b1b583b47a7ead150390ded6c2491
C2062 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\e1\reason.txt | 1c9ed7984f6b641d650eef7c802c63d5a1460cc64cf32271657ac6e8824969cb
C2063 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\e1\audit_delta.diff | ae0c178d96f8fefa79ff4d54c3750ccac9e53ac09764d0cdae107a20b13322ee
C2064 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\audit_qualified.py | fcdfe5a8db3e0c0259391459d6222ca13fa73386437540af535439d5c1b5daa1
C2065 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\e1\audit_qualified.txt | 23cd32cdf045840d8a90ad11ed6486534c27e46a1759f64e951e3dad11fa32b6
C2066 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\e1\audit_qualified_rc.txt | 964d81402bb91e3a8a1187c30c2791daee74d47bebf95ec50ec89d637e8b6446
C2067 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\records\e1\premises_qualified.tsv | be897090e98aed2eb8e16059f39dadcb2bc350aba0651d93032085fe9078da3b
C2068 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C2069 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 静态工程建议与按历史节奏估计的墙钟时间，未作实际可用性、运行或科学效果声明。此稿不签发或消耗许可。
```
