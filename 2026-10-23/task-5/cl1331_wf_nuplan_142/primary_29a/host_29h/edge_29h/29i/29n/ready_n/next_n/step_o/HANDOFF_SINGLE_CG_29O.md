# Wayformer nuPlan　29O 单臂 CG(F0) 开发程序和合成验收 [C2100][C6251]
Tier 1 - 仅交本机工程与合成原证。真实开发读取、拟合和任何站点动作均未授权 [C2100][C6251]。
Action: none
台北 2026-12-29 14:13。**补充分析，非登记终点。** 三颗合成输入各自从核对绑定走到独立选择、全量回拟和输出读回 [C2119][C2120]。首次验收实退 0，共 175 项检查通过，含 24 次预期的程序拒绝 [C2119]。可审查入口 [cg_single.py 第 344 行](cg_single.py#L344)，申请范围见 [INPUT_CONTRACT_O.json](INPUT_CONTRACT_O.json) [C2115][C2124]。本次真实输入读取和真实拟合均为零 [C2115][C2118][C2119][C2120][C2124][C2126][C2127]。

## 0　第零步、适用范围和旧拒 [C2100][C2101][C6251]

首核本单两件的原摘要、正文填时后摘要、31 项、零标记和末行 RESULT: PASS，按第 07 版两技能和纪律 v4 办理 [C2100][C2101][C2111][C1800][C2188][C2189]。另按普通件清单核 32 个摘要，核本单、签页、前单及原开发回执四对旁证，核直接回复序号 0 为“同意代转准备，真实拟合另批” [C2113][C2114][C6251]。上次 C2036 路径保护拒绝保留，只采用原拒绝事实，未重取、改路径、改守卫或沿用其未核结论，真实读取器留作独立未核项 [C13][C27][C1800][C4038][C5800][C6148][C6149][C6244][C6245][C6251][C2100][C2101][C2110][C2111][C2112][C2113][C2114][C2188][C2189]。

签页第四节与负责人签转限定合读，Wayformer 属构建开始后、见本格评分前追加的描述分析 [C6136]。只有 S 减 CG(F0) 回答主对照，CG_S 仅作同参诊断，方向不同时分列 [C6136]。若主对手未备齐，由负责人定等或舍，舍则主比较留缺 [C6132][C6136]。旧三颗已按旧号结清，原全入口还会拟合其他臂，本次没有沿用其启动权或读取权 [C2023][C6181]。只核本岗以上依据，未见与本项理由冲突的原证 [C6132][C6133][C6136][C6180][C6181][C6223][C2020][C2023][C2024][C2025][C2026][C2032][C2100][C6251]。

## 1　可审程序及计算口径 [C2115][C2116]

程序 SHA-256 为 `7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6` [C2115]。入口为 `Cohort.fit_one(seed, expected_sha256=..., binding_bytes=..., rows=..., source=..., put_and_readback=...)` [C2115]。同次使用一个 Cohort，注入对应颗的独立绑定、已验窗口投影、单次游标和私域写回 [C2115][C2124]。入口第 64–117 行核城市分层、整日轮转、键与菜单，第 118–271 行计算和回拟，第 283 行起核读序及输出 [C2115]。调用方仅收绑定摘要、输出摘要、颗号、取窗数和本次返回状态等行政字段 [C2115]。合成追踪参数在开发模式被拒 [C2115]。模块仅依 Python 标准库和 NumPy，未加载或调用 CL449 全程序，不拟合 N6、S、P_diff 或 CG_S [C2115][C2124][C6180][C6181][C6182]。

每市按原前缀和车日的 SHA-256 升序自折 0 轮转 [C2015][C2115]。评折 k 排除 k，训练行所属折 j 再排除 j [C2015]。用可替换训练窗拟合 P10，各时间各分量取中位数，空层退同支撑 P3，双空即停 [C6180][C2115]。标准化限训练折，零方差列归零，截距不惩罚 [C2040][C2115]。回拟残差排除各自车日的折，最终校准表、标准化和所选岭用全开发支持 [C2015][C2115]。每窗的原生误差按预测减目标取有符号的 30 帧二维量 [C2015][C6180][C6182][C2040][C2041][C2070][C2071][C2115]。

κ 固定为 0 [C6132][C2100]。201 份无扰动向量相同，直接以 λ 乘岭预测残差，按其逐帧长度均值换算毫米 [C2042][C2043][C2115]。分数有限且严格大于数值门槛才从校准轨迹减该向量 [C6132][C2042]。没有合法替换的窗不出手，其增益和出手均按零留在分母中 [C6184][C2041]。合并五折后按窗、录制、车日三级等权，独立评 5 个 α、8 个 λ、12 个原格号，共 480 行 [C2115][C2119]。保留重复格、正负无穷和零门槛 [C2045][C2115]。最高值差距不超过 0.000001 毫米时依次取较小 λ、较大 α、较低动作率、较小格号 [C2043][C2045]。保留获选数值门槛和原格号，回拟时不重取分位数 [C6132][C6136][C2015][C6180][C6184][C2041][C2042][C2043][C2045][C2115][C2119]。

## 2　如另批，开发输入和取窗预算 [C6184][C2023][C2124]

| 系统 | 受控开发访问 | 取窗调用 | 本颗不同窗 | 拟合 | 每颗独立核定项 |
|---|---:|---:|---:|---:|---|
| 20261006 | 1 | 2,915 | 2,915 | 1 | 06 权重身份、账首、索引、投影、授权、独占号 [C2124] |
| 20261007 | 1 | 2,915 | 2,915 | 1 | 07 权重身份、账首、索引、投影、授权、独占号 [C2124] |
| 20261008 | 1 | 2,915 | 2,915 | 1 | 08 权重身份、账首、索引、投影、授权、独占号 [C2124] |
| 三颗合计 | 3 | 8,745 | 2,915 | 3 | 同一份 40 车日全名单，按窗口键跨颗去重 [C6184][C2023][C2124] |

三颗共同核范围和登记、程序与实际运行环境、原特征清单及其七个成员、原折表、缓存索引、评估名单、开发 H5 身份、录制与车日城市映射、有序名单及 36 列顺序 [C6182][C2124]。分颗凭原预测账核模型、epoch、精度、确定性、装批、分片、主键、槽和候选原序 [C6182][C2124]。只需本系统 S0 的六模式前 30 帧二维轨迹、六概率和首个最大值，配原 18 个上下文量、对象数、备选数和原锚速度 [C6182][C2072]。逐个可替换窗保留 31 个槽与全部候选的合法配对，不能以重排身份改变候选原序。无需重新前向 [C6182][C6184][C2070][C2072][C2115][C2124]。

外层核完原物与投影对应、独立实读批准并排他预记后，才可由持有人供给游标 [C2124]。逐键核身份、前 30 位有效及坐标有限 [C2115]。同颗的五折和回拟共用内存，单次游标先占键，失败或重复禁止再取 [C2115]。外层必须独立认证数据与摘要，核同次私域写回、锁、真退和归档 [C2124]。程序内的锁不跨进程 [C2115]。合同的空位表示未取得实权，不能提交为许可 [C2124]。本次没有核真实开发读取器、受托投影、实际环境、逐颗批准与预约、独立封存和核收链 [C2124][C2126]。未获负责人另批前不得实读或拟合 [C2015][C6181][C6182][C6245][C6251][C2115][C2124]。

## 3　验收计划和合成原证 [C2117][C2118][C2119][C2120]

首次运行前固定 [10 项验收计划](PLAN_O.tsv) 和脚本，摘要分别为 `55a8d16cf08c39fa6474650391726a0257014829d7bc49b646d869444543dd32` 与 `3661bea065682494b225115a7939ff754815026cb9795e8eea3b9b6f2360972c` [C2117][C2118]。实际命令和三项线程环境变量见命令底单第 20 条 [C2126]，原输出在 [records/accept_o.txt](records/accept_o.txt)，含观测和预期，退出及执行后原摘要见 [同次退出记录](records/accept_o_rc.txt) [C2119][C2120][C2126]。三件输出均为纯造数据，已在原运行中逐件读回 [C2117][C2118][C2119][C2120][C2121][C2122][C2123][C2126]。

每颗虚构 12 车日、18 录制、36 窗，三颗成功路径合计取窗 108 次，去重 36 窗 [C2119]。故障例另用虚构对象 [C2118]。独立参照只解析八件已核普通源码中的无输入数值声明，另行形成校准表、排折残差、岭预测和逐级聚合 [C2116]。每颗核 25 次折内岭与 1 次回拟，候选表、赢家、完整模型和列均同，逐颗另对 14,880 个可替换窗与格号组合的门和增量 [C2119]。独立指计算路径另写，仍共用 NumPy 与原定义，不证明真实输入或异机复现 [C2040][C2041][C2042][C2043][C2045][C2070][C2071][C2072][C2116][C2118][C2119]。

反例覆盖错误折号、错颗与共用身份冲突、缺配对、候选越界、等号过门、错数值门槛、重复窗、坏掩码、失败后重入和读回篡改 [C2117][C2118][C2119]。24 次预期程序拒绝另与独立比较器发现的单字段差异分列 [C2119]。未改旧程序、参数、门槛或判据，原拒仍在 [C2117][C2118][C2119][C2120][C6245]。

## 4　时间和排期 [C2023][C2038][C2119][C2124]

本机 Python 3.9.13、NumPy 2.0.2 [C2113]。单调钟仅围绕各次 fit_one，含入口核对、模拟取窗、数值计算和合成文件写回，不含构造小账、独立参照和实机读盘 [C2118]。06、07、08 各为 38.2831、35.3747、28.9333 毫秒 [C2119]。解释器与包入口摘要见首核记录，未据此声称实机底层数值库相同 [C2113][C2118][C2119][C2124]。

历史三颗旧组合拟合各 901 秒，含规定回执时点，首发至最后退出约 48 分 08 秒 [C2023][C2038]。若沿用相近发布节奏且逐颗赶上首槽，可按每颗约 15 分钟、三颗含衔接预留约 50 分钟作排期参考 [N01]。现无单臂实测，实际耗时取决于受托验源、逐窗取数、核收和发布时间，无法从小账线性外推 [N01]。旧申请不赋予本次发令权 [C2020][C2023][C2024][C2038][C2119][C6251][N01]。

## 5　前提文件及破坏性命令扫描 [C2125][C2126][C2127][C2128][C2129]

[前提底单](records/premises_o.tsv) 按本稿节号区分前提、背景和工具 [C2129]。原样附 Codex 本会话从 29O 首核至材料摘要清单的命令快照、扫描程序、[扫描原输出](records/audit_o.txt)及退出 [C2125][C2126][C2127][C2128]。覆盖 25 次本机命令、8 次新增文件编辑和 53 项文件记录，以及四件自写程序的调用名 [C2127][C2129]。扫描范围内没有破坏性或远端命令命中 [C2127]。执行声明只载入已核普通数值代码，替换调用只生成反例，合成文件独占新增 [C2116][C2118][C2127]。无服务器命令、SSH 行或现场观察 [C2125][C2126][C2127][C2128][C2129]。

手工补列快照之后的审计、正文编辑、摘要读取、原 v6 文证核验与读回，均为本机交件操作 [C2129]。未扫描解释器及工具内部系统访问 [C2127]。无应有而未得的本轮本机合成件，未来所需实际凭据仅列缺项，不据此查找或列目录 [C2074][C2124][C2125][C2129][N01]。

## 6　采用理由与绑定 [C2100][C2110]

SUPERSEDED-OK ENGINE_29O_CG_DIRECTION_AND_KEEPER.md 本次单臂合成仅依第一项及共同条款 [C2100]。
SUPERSEDED-OK CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt 本次派单相邻核验回执 [C2101]。
SUPERSEDED-OK OWNER_1308_20261226.txt 统筹原职责边界 [C13]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 两项技能核定版本表 [C27]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本次检查纪律全文 [C1800]。
SUPERSEDED-OK owner_primary29h.json 前序原岗分工 [C4038]。
SUPERSEDED-OK owner_primary_29n.json 前序工程边界 [C5800]。
SUPERSEDED-OK SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md 已签补页中的连续修正和独立选参 [C6132]。
SUPERSEDED-OK CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt 该补页指定的第三份回执 [C6133]。
SUPERSEDED-OK signed_heldout_29n.json 签转时对比较及追加时点的限定 [C6136]。
SUPERSEDED-OK PRIMARY_SIGN_AND_ENGINE_29N.md 前段仅限原程序调查 [C6148]。
SUPERSEDED-OK CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt 前段派单原回执 [C6149]。
SUPERSEDED-OK fitcore.py 沿其排折和校准逻辑用于核源 [C6180]。
SUPERSEDED-OK worker.py 旧入口流程边界仅作静态比对 [C6181]。
SUPERSEDED-OK inputs.py 特征及合法菜单定义 [C6182]。
SUPERSEDED-OK plan.md 原种子、总体和权重定义 [C6184]。
SUPERSEDED-OK PRIMARY_STATUS_29N_r2.md 本单前的统筹状态依据 [C6223]。
SUPERSEDED-OK HANDOFF_WF_CG_DEV_29N.md 只定位上次交接的原稿，不据此确认其内容 [C6244]。
SUPERSEDED-OK CLAIMS_HANDOFF_WF_CG_DEV_29N.txt 原拒绝记录保留，仅作停点依据 [C6245]。
SUPERSEDED-OK owner_29n_cg_direction.json 只采纳问题序号零的直接回复 [C6251]。
SUPERSEDED-OK HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md 第十一点六节的折外排除、全量回拟和盲态边界 [C2015]。
SUPERSEDED-OK REQUEST_WF241_CUDA.md 原三颗的历史申请范围 [C2020]。
SUPERSEDED-OK WF241_RECEIPT_r2.md 原号已结和历史计时依据 [C2023]。
SUPERSEDED-OK CLAIMS_WF241_RECEIPT_r2.txt 该历史计时件的相邻回执 [C2024]。
SUPERSEDED-OK cl244_core.py 中位数和岭数值参照 [C2040]。
SUPERSEDED-OK cl245_core.py 折外残差键和十二格参照 [C2041]。
SUPERSEDED-OK cl248_core.py 严格过门的纯函数参照 [C2042]。
SUPERSEDED-OK cl253_core.py 连续修正与独立并列规则参照 [C2043]。
SUPERSEDED-OK core.py 原分位数及逐级等权参照 [C2045]。
SUPERSEDED-OK cl240_core.py 速度层和原生首个最大值参照 [C2070]。
SUPERSEDED-OK cl243_core.py 同支撑两层表参照 [C2071]。
SUPERSEDED-OK features_v1.py 上下文列顺序 [C2072]。
SUPERSEDED-OK CLAIMS_FIT_TIMING.txt 原时点说明的相邻回执 [C2026]。
SUPERSEDED-OK FIT_TIMING.md 原时点与归档证据边界 [C2025]。
SUPERSEDED-OK receipt.py 旧回执的发布时刻定义 [C2038]。
SUPERSEDED-OK launch241.py 旧核发程序仅说明原号不得复用 [C2032]。
SUPERSEDED-OK cl247_core.py 仅查过导入声明，未作为合成计算依赖 [C2073]。
SUPERSEDED-OK gate_all.py 本稿按原审查入口办理 [C2074]。
SUPERSEDED-OK ordinary.json 本次三十二件原文摘要索引 [C2110]。
SUPERSEDED-OK scope_o.txt 本件首核原始观察与范围 [C2111]。
SUPERSEDED-OK verify_o.py 首核程序 [C2112]。
SUPERSEDED-OK verify_o.txt 首核输出与原退出互补 [C2113]。
SUPERSEDED-OK verify_o_rc.txt 首核同次退出记录 [C2114]。
SUPERSEDED-OK cg_single.py 唯一交付的单臂计算入口 [C2115]。
SUPERSEDED-OK reference_o.py 独立数值参照 [C2116]。
SUPERSEDED-OK PLAN_O.tsv 程序首次执行前固定的十项计划 [C2117]。
SUPERSEDED-OK accept_o.py 唯一合成调用及正反例 [C2118]。
SUPERSEDED-OK accept_o.txt 本轮合成逐项原证 [C2119]。
SUPERSEDED-OK accept_o_rc.txt 同次退出及运行后摘要 [C2120]。
SUPERSEDED-OK synthetic06.json 第一颗纯造输出 [C2121]。
SUPERSEDED-OK synthetic07.json 第二颗纯造输出 [C2122]。
SUPERSEDED-OK synthetic08.json 第三颗纯造输出 [C2123]。
SUPERSEDED-OK INPUT_CONTRACT_O.json 三颗未签发的外部绑定要求 [C2124]。
SUPERSEDED-OK audit_o.py 本轮会话范围扫描程序 [C2125]。
SUPERSEDED-OK calls_o.json 本轮会话命令原文 [C2126]。
SUPERSEDED-OK audit_o.txt 本次命令扫描原输出 [C2127]。
SUPERSEDED-OK audit_o_rc.txt 扫描同次退出与摘要 [C2128]。
SUPERSEDED-OK premises_o.tsv 逐行前提分类及覆盖说明 [C2129]。

```claims
C2100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINE_29O_CG_DIRECTION_AND_KEEPER.md | 927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4
C2101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt | d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6132 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C6133 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt | 81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5
C6136 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C6148 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C6149 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C6180 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\fitcore.py | 90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5
C6181 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C6182 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C6184 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C6223 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29N_r2.md | 149855fc4b37995d85723691d037f13c3617ce9b6df3ed52a6f4e581256f063e
C6244 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\HANDOFF_WF_CG_DEV_29N.md | 4517b2331b94b92eeae3d13c7bbf6b0c8210749d0f94048c8281af456306a897
C6245 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt | 4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d
C6251 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29n_cg_direction.json | be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12
C2015 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C2020 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C2023 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C2024 | sha | T5\cl1330_keyan10\wf\CLAIMS_WF241_RECEIPT_r2.txt | ab0a90cb0664d9b9686c05c25f5517304dc85f936b2dc7623d4addcd0baf8c1f
C2040 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C2041 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C2042 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C2043 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C2045 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C2070 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl240_core.py | bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e
C2071 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C2072 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C2026 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\CLAIMS_FIT_TIMING.txt | 2ed94466e0c0cf21f98b8880e9a5250c90d6776b14aaa133cdc890bb03f2e4f1
C2025 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md | 2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51
C2038 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C2032 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\launch241.py | 4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf
C2073 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl259\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C2074 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C2110 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\ordinary.json | 48fdf8b55cacbb9273123cefd21f277f38bfd8c54a3a448c151064547baf3dea
C2111 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\scope_o.txt | b2a052481e6356cd1b112dd9cfda83da032ad2be21f5d21312e958371eabf3e6
C2112 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\verify_o.py | 9a2d83428fd9bff84b163aff9f057d57a9b282c997861e11bf580c5751ebd7ad
C2113 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\verify_o.txt | a5e2572444267e002740b71e7d3ab40b9a304dfbbde3a42928fcc6efb23f6d42
C2114 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\verify_o_rc.txt | 105288b72ad9447755812b044e41651914917e94b1d6332dd111f5d367dd36f8
C2115 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C2116 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\reference_o.py | 8cc035257c2d6a2922fc45d4ec15b10c9dc090a003ef9ae820a6171109ce453a
C2117 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\PLAN_O.tsv | 55a8d16cf08c39fa6474650391726a0257014829d7bc49b646d869444543dd32
C2118 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\accept_o.py | 3661bea065682494b225115a7939ff754815026cb9795e8eea3b9b6f2360972c
C2119 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\accept_o.txt | f4e20d35bd1463f943f0217935f53cc572faf5658b2a9fac1f20f5dbfefafd88
C2120 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\accept_o_rc.txt | 92a40490568abea85e056c923dcf21fd224fae358493932bf06a6bdaca3286f2
C2121 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\synthetic06.json | 923e00067b09224d70b2ee1ab8759aa4896adf1c014a244b07a79f0ef394abfb
C2122 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\synthetic07.json | 851c13fe6c4ec03339197caa407403edc22edfcd0555d737c315d19709f3d364
C2123 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\synthetic08.json | cf2c9dd63c78ed8047323076b7a57638b7172bbf256bac84bc03f33e3e172317
C2124 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\INPUT_CONTRACT_O.json | 222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979
C2125 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\audit_o.py | 9f45a54b980bb5720eeaa9066626a0692f856d9d761574fe7f98db75298e6f35
C2126 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\calls_o.json | fb6b25557c6fc1ae298c211e75cdf0ba52215b65f00629e96c764305119f4dd0
C2127 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\audit_o.txt | ab6257e1069135df2d1bf71e1830ef8ae62cd648f6e664a899c5be81dea3e207
C2128 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\audit_o_rc.txt | 33e5c5bc7a02a8cc1707e7d009d723174a76509bb1cca0690a97d2a9ff9d8792
C2129 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\records\premises_o.tsv | 1f39cbecaad292337a32dfb0c1117913e71a28af254c86ce50e582707543a832
C2188 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C2189 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 排期仅为历史节奏下的预算估计。范围陈述仅及本岗本机调用，不确认现场或签发权限。
```
