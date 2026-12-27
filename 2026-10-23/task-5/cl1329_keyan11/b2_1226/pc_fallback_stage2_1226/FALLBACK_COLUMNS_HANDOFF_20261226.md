# 科研（11）｜补位表四臂原列核对与逐颗送审清单 [C90]

Tier 2 - 同一个微小增量，加上校准再减回可能变成零。用金额容差裁决出手会改变补位窗。本件只核原列接入与本机手例 [C01][C84][C85][C90][C111]。
Action: none

**交接结论。** AutoBot 新列候选见 C96，差异见 C98，逐颗清单见 C113。三个可能使用代理的臂，两种零位冲突各自均已拦住。真开零保留，旧对照不改。首个实算缺口是每颗各臂的最终门源或确实缺位的证据，尤其 CG。现有表头、初始字典和选参汇总不能替代这份证据。先用原岗已有的写出版本和签收清单核，不需预开逐窗表 [C01][C42][C90][C95][C96][C98][C111][C113][N01]。

## 第 0 步与版本关系 [C90][C91][C93]

先核原派发及相邻回执，正文和回执原字节、填时后正文摘要与末行均符。再核所用文证和软件 22 件，其中四对正文与回执另核绑定、末行。前次核收止于合成及公开纸面对照，首颗表头确有四臂总量与增量，旧候选仅核 S、N6 存增量。未见与本次理由相反的证据。未复跑旧验收、乙部或重抽，未读真实记录 [C02][C08][C42][C82][C83][C90][C91][C93][C94][C95][C98][C115]。

范围由正文第 17 行给出。为先读派发，在前轮 pc_fallback_1226 目录新增了 zero_columns01.py 和 records/zero_columns01.txt。获知新目录后只在 pc_fallback_stage2_1226 新增。C94 按原字节把这两项同步到新目录并核两边摘要，两个原件仍在原处，未改已交文件 [C90][C92][C93][C94][C95][C115]。

## 一　新候选及验收 [C96][C98][C108][C111]

**原接法。** 若另准组包，在独立新包以 columns.py 绑定 columns_ab02.py 的原字节，配原 fallback.py 和 run_fb.py。C113 的 code_for_review 给三摘要。原目录的入口仍会导入原列模块，不能就地执行来代替新包。旧 C42 仅作差异依据，其余口径沿 C82。未改 MTR [C41][C42][C44][C82][C90][C96][C98][C113][N01]。

只改 AutoBot 提取段。每窗从同一 ARM_GAINS 缓冲取 CG、S、Sdonor、N6 四个 F0 的 total_mm、increment_mm 及校准 C_eval_minus_S0_mm。新表仍取总量减校准，存增量只用于核对和原需要它的旧对照。逐臂核存增量加校准与总量的最大绝对差不超过 0.001 毫米。W2 沿旧候选的两路差。缺列、非有限、超差即停。代理资格先要有原岗独立缺位证，逐窗两种表示的等零布尔须全同，无近零阈值。真位按原位决定，开可恰零，关则两种表示均须为零。真位存在时不以非零判门。程序不自行认证签批或断言缺位 [C01][C04][C08][C41][C42][C96][C98]。

乙部 AutoBot 回算仍按存 N6 非零选用存 N6 或存 S。组合与修正各自在窗内取颗均再相减，沿原矩阵、浮点完整表示及旧显示规则。三格旧点和两端仍须同算对回，0.001 毫米不适用于这项比对。新例只核本次列与旧对照接口，未重做三格旧表 [C06][C08][C41][C54][C58][C82][C90][C96][C111]。

**验收计划。** C108、C109 为首次运行前计划与相邻有效回执，C110 记原工具核 41 项含工程说明一项、零标记、无递延。原验收脚本与摘要见 C99，实测原输出 C111。第 6 至 32 行共 27 个观察，含 17 个应拒例，不含脚本、依赖、导入和顺序核对。首次退出为 0，前后摘要相同 [C99][C108][C109][C110][C111]。

| 性质与脚本 [C99][C108] | 必过手例与实测 [C111] | 单项变化的预期拒绝与实测 [C111] |
|---|---|---|
| 四臂金额与算序 [C08][C96][C99] | P 只把存 S 改成 5.0005，新表仍为 5，旧对照为 5.0005 [C111] | 每臂单独加 0.25 或缺该存量列，分别拒 ab-W 和 ab-column [C111] |
| 真位与对照 [C01][C96][C99] | A 真开 CG 零，四差为 0、0、0、−7，旧对照为 7。Z 真开 S 零仍开 [C111] | S 改代理拒 prefer-bit。真关 CG 只填入被相加吞掉的增量拒 closed [C111] |
| 非零代理 [C01][C90][C99] | P 为 5、5、5、0。基线 32 加 2 的负 54 次方再减回确为零 [C111] | CG、Sdonor、N6 分别只动存量或只动总量，六例均拒 ab-zero。撤去缺位确认拒 absence [C111] |

## 二　逐颗清单的读法 [C95][C96][C113][C114]

C113 列 12 项，每颗的文件名按 C96 路径函数与另一份明列规则逐项比，24 个名字无重无漏，见 C114。只比拼写，未查存在性。column_evidence 是旧文证范围，gate 是待核路径提示，domain_check 是原域工作。public_hint 空表示本次未给该件可用原摘要，不能据此断言没有原凭据。此件严禁直接充作 review.json [C42][C43][C44][C95][C112][C113][C114][N01]。

| 格与原颗号 [C41][C113] | 本轮有据 [C04][C48][C49][C53][C95] | 逐颗待核，均含身份、资格、位和评估数 [C96][C113] |
|---|---|---|
| NDPNet 20261006 [C113] | 首颗主视图首行有 S_abstain、S_action、N6_abstain。种子件与行文件各有一条摘要线索 [C04][C95][C113] | 核全列一致及 N6 原位，CG、借菜单是否有等义位。该颗另承担规范序 [C44][C96] |
| NDPNet 20261007 [C113] | 该颗种子件摘要线索见 C113。没有用首颗行证 [C49][C53][C113] | 核该颗 rows 绑定、S 两字段、N6 存在性与其余两臂 [C96][C104] |
| NDPNet 20261008 [C113] | 该颗独有种子件摘要线索。旧阈值描述不作位 [C48][C113] | 同该颗签收核 rows 及四臂，不能从阈值复造门 [C01][C96][C104] |
| DenseTNT 20261006 [C113] | 仅主视图键并集有 S 两键，未见名为 N6_abstain 的键 [C53][C95] | 由原岗确认本版写端与封装，检查 S 全覆盖、CG、借菜单、N6 等义位 [C48][C96] |
| DenseTNT 20261007 [C113] | 没有本颗逐窗键并集依据 [C53][C95] | 原域对本颗原件及四臂独核，不套前颗 [C96][C113] |
| DenseTNT 20261008 [C113] | 甲部的该格缺键记录未给本颗所有位的证明 [C49][C53] | 原域对本颗原件及四臂独核，不从汇总还原 [C96][C113] |
| AutoBot 20261006 [C113] | 首颗表头有四对金额、校准和 S_F0_action_row [C04][C95] | 核三个原件同颗，S 行号非负判开，另三臂须查等义位，逐项核原计数 [C96] |
| AutoBot 20261007 [C113] | 原文有该颗选参结构，不证明 CSV 表头 [C49] | 本颗独核四对列、S 行号、另三臂和评估数 [C96][C113] |
| AutoBot 20261008 [C113] | 原文有该颗选参结构，不证明 CSV 表头 [C49] | 本颗同样独核列、位和评估数，不能借其他颗的门或计数 [C96][C113] |
| Wayformer 20261006 [C113] | 仅首颗 stats 键名及旧约简说明，非逐窗位证 [C04][C48][C95] | 逐项确认无名元组各槽含义及四臂标记来源，核 zv、stats 的评估计数路径 [C43][C96] |
| Wayformer 20261007 [C113] | 旧软件给读取列序，未见本颗布局证 [C04][C43][C95] | 核本颗版别、键序与四臂等义位，不能直接照旧两臂代理 [C96][C113] |
| Wayformer 20261008 [C113] | 旧软件给读取列序，未见本颗布局证 [C04][C43][C95] | 独核本颗约简槽、四臂和评估数，折须按键接回 [C96][C113] |

## 三　可从源码确定的口径与送审顺序 [C04][C08][C44][C96]

**先核门源与计数。** 每颗四臂分开。T1 主视图只用 F0-29，S、N6 及 other_totals 内 CG、Sdonor 都减 C_eval，逐窗核 W1、W4、W2。S_abstain 取反，S_action 核替换行形态。已存的同名拒动位必须全列布尔且优先。C104 第 229 至 237 行先写 S 两键和其他总量，随后才调 policies。初始字典不能证明落盘最终键，尤其不能据此推翻首颗 N6 原键。C53 第 27、28、201 至 216 行只对首颗行文件做键普查，其他颗即使种子件有记录，仍缺同样的行证。各格按本次原域可用的最终写出版本或原结构签证逐臂认定 [C04][C08][C48][C49][C53][C95][C96][C104]。

AutoBot 的 SEED_AGGREGATES、ARM_GAINS 和 window_quantities 逐颗成套，核 n、scenario_id 对 window_id、replaceable 对 L_w。S 行号取非负，不能把拟合时存在 ACT 当成落盘时已存位。C06 第 224 行和本次 C98 绑定 C103。第 211 至 232、274 至 302、353 至 379 行，CG、S、借菜单、N6 的候选都从排除本外折的 tr 选，实际出手写 te。C105 第 42 至 52 行中 acted 数的是 eidx 上的候选出手与 keep 的交，S_size 数有限打分。该副本给算法解释，未另证它与 AutoBot 部署的辅助模块同字节。原域核同版后，若原样序列化 chosen.acted，标记 training，不能作本外折评估计数 [C04][C06][C08][C95][C98][C103][C105]。

每臂凡有 arms.acted_counts 同名项必须核总数。有外折评估数就以 outer_fold 对应每折，核本颗同臂真位或已准代理的和。outer 或 chosen 下若另有 acted，逐项绑定 acted_scope 和实际路径。核清是训练侧才排除。只有总数不摊给折，只有门位不伪造独立计数。真位缺失但代理与原计数不符即停。非 AutoBot 也要核已存评估数，路径根为本颗元数据，Wayformer 从 zv 或 stats 定位。原折数量的路径不明不能默认空 [C01][C41][C42][C82][C96][N01]。

Wayformer 的 REDUCED.bin 依旧按原序解码。零基 1、2、3、12 是四臂增量，不再减校准。zv.gate.pass 核资格，b7 按键核 rows 的候选长度。能按键定位布尔、反位或行号才能把位置填进 policy。无名元组要核写端布局，缺一个 S 选择行不等于没有 S 出手位。若原记录有位但当前路径提取不能表达，须先报具体槽位差异，不能降为代理 [C04][C08][C43][C48][C49][C96][N01]。

**既有绑定与待补身份。** C113 保留可直接取用的软件、三格公开 g_ref、原抽表和折函数文件摘要。原矩阵取 C49 第 370 行的引文，和 C44 同值。C04 第 68、924 行绑定 deep_sec4_01.py，这只证应采用的源版本。C43 的 AutoBot header、index、identities 属前序账本，WF_F_PIN 属 F.json。二者不能填本次三件或约简件的输入摘要。原始支持、折和名单同样不能用文件名代证 [C04][C43][C44][C49][C58][C112][C113][C114]。

NDPNet 只按 C49 第 36、328 至 334 行及 C53 写序，列出三颗 seed.json 与首颗 actions.jsonl 的四项 public_hint。引文给完整摘要但没有在同一引文中列全名，须对原签收的文件名、种号、版本、身份。夹在其间的 components 摘要不用于行文件。原有可用凭据优先，未为补证打开这些文件或键名日志 [C49][C53][C98][C113][C115]。

**同次可以核到哪里。** 下列为原岗送审路径，本单未实施现场读取。C44 的现成能力和仍依赖原岗的工作分开列 [C44][C90][N01]。

| 顺序 [C44][C90] | 既有能力与同一缓冲可核事项 [C41][C44][C96] | 仅在缺独立凭据时待办 [C82][N01] |
|---|---|---|
| 先核身份 [C44][C104] | 已有原签收优先。C104 第 327 至 347、397 至 417 行有逐颗签收与 seed.json 内 rows 的绑定关系。原域若核定同版，可先核原种子摘要及 model、seed、scope、binding，再以其中 rows 核同次行缓冲。不得为此调用会多读 components 的旧 accepted [C06][C104] | C44 当前先要所有 inputs 的已审摘要，未实现从种子件动态接出行摘要。若现有签收足够直接填。若仅有种子签收，需另审原岗同缓冲接法。DenseTNT 不能照搬 NDPNet 的部署证明。AutoBot 和 Wayformer 各取原保管清单的成员绑定，缺哪个只报哪类身份待核 [C43][C44][C96][C104][N01] |
| 再核名单与门证 [C41][C44][C96] | 逐颗核 gate.pass 与原已认的有序 passers，未过颗也核资格。C104 的 joint 按原门生成 passing，优先沿已有行政投影。各臂以独核过的 policy 定位，已知原位用 record，额外位按 flag、abstain 或 row。计数可在同次核对，无需预取数量 [C41][C44][C96][C104] | C44 要求名单与 policy 先给。proof 只验格式，必须另核真实依据。仅证明确未存等义位时才可 absent 并明确标出代理。没有已证布局就留门源待核，不能因未找到某个名称而填确认。C104 已知有名单生成逻辑不构成打开整份联合表的理由 [C44][C96][C104][N01] |
| 原序与折 [C04][C44] | 规范序为 NDPNet 首颗，独立按已核 S4.fold_of 逐键确定折。用 C44 的 enc 对有序键折对数组做紧凑 ASCII 加末尾换行再摘要。C44 用同一首颗行缓冲核 5858 个唯一键与五折，对照 order_folds_sha。通过颗逐一对键、折与格内可换位。再沿原抽号及 NDPNet 各颗 bootstrap.sha 核对 [C04][C41][C44][C96] | 先找原序折证及序列化规则。C104 的 fold_sha、ordered_ids_sha256 和输入级 order_sha 含义不同，未证同序同编码前不得挪用。C44 不自行运行独立折函数。若没有现成配对摘要，可另审原域从认证的首颗有序键在同一缓冲独算折并逐键比，不能把本列自算摘要当独立参照 [C04][C44][C104][N01] |
| 核完再算与退出 [C41][C44] | C44 封定文件后用同一字节解析，每格全部颗身份和资格核过，适用颗经 C96 核列和门，C41 在逐颗合成前核对应计数。原入口逐格计算，最后才交普通结果及完成件。DenseTNT 所有数量、结果及异常细节均留原域 [C41][C44][C96] | 当前无实际批准包、可用时段或外层权限复核。若授权只容窄列，现有整容器入口不能直接用。仅可沿受托原缓冲按审定位点供给，不另开整表。异常按原纪律停，真实退出、隔离和终收待原岗核 [C44][C82][C90][N01] |

若原凭据不能闭合，先回非数值状态即可，如身份待核、真位已证、缺位已证、门源待核、计数范围待核、名单待核、序折待核、接法待审或留置。原件摘要、数量、逐窗行、方向均无须为这一步外送。原域内部仍要留独立证据。现场按原排期，未占用任何时段 [C01][C23][C44][C90][N01]。

## 四　前提文件与本会话扫描 [C94][C100][C115]

下列标记与文末完整相对路径和原摘要逐件对应。C90、C91 及本轮第 0 步原输出 C93 为范围前提。C01、C02、C07、C23、C24、C82、C83 界定第一至三节任务与旧交接。C84、C85 为第一节浮点问题背景。C08、C41、C42、C96、C98、C108、C109、C110、C111 为第一节实现、预期和结果前提，C06、C54、C55、C58 为旧公开对照身份背景，未复验读数 [C90][C93][C95][C98][C110][C111]。

第二、三节前提为 C04、C06、C08、C41、C43、C44、C48、C49、C53、C95、C96、C98、C103、C104、C105、C113、C114。C95 第 73、75、85、88 行是派发限定的原列证据，对应原单列名记录第 77、110、206 行和另件第 4 行结构。只核指定范围，未做整件散列，也未另开乙部对照原输出。C94 另据甲部绑定核两份核心程序及一份辅助程序，路径与原摘要逐件在 C95 的 C49 引用行。它们是计数出处背景，不作跨部署认证 [C49][C90][C94][C95][C98][C114]。

工具为 C92、C94、C97、C99、C100、C102、C106、C107、C112。C101、C115 是扫描底单。C92 原始运行位置与副本关系见第 0 步。两次扫描用本岗 Codex 记录，行段分别为 98641 至 98846 和 98641 至 98960。末次共 41 条调用，原样随附 records/delivery_scan.txt。第 98836 行的 del 是合成例删除字典字段，第 98868 行为计划解释这个词。没有文件删除。操作名中的 src 和 sha 前缀可为内存变量，数据文件名来自源码筛选词、表格文字或路径拼接，不代表开启。动态文件对应 C94、C97、C99、C102、C112 的明确路径，文件检查器按绑定清单读取 [C94][C95][C97][C98][C99][C100][C101][C102][C108][C112][C114][C115]。

扫描截止后只汇集本轮原摘要、生成本页、以 C102 对本页跑原文证工具、留相邻回执和 records/handoff_gate.txt 及回报。无服务器命令。未以列目录判断任何外部件不存在。待证项仅表示上述原件未提供足以核定的证据，实际可用性未查 [C90][C102][C115][N01]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt | 28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_TRANSFERRAL_20261226.txt | 9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FALLBACK_PC_20261226.md | c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_FALLBACK_PC_20261226.txt | 0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\fallback.py | f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\columns.py | 044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c
C43 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C48 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C49 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C53 | sha | T5\cl1329_keyan11\b2_1226\fstat_keys_01.py | 0b7cb6d329ac832010af4f6abd1f1f63e74f53d0f564ad58db48993c80888ce2
C54 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\paper_g.py | 75098c6681e20ef7ecea3a2e5461cde6ed4ac66d3f940983c7ae2036b911c8d7
C55 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C58 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\g_ref.json | 7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2
C82 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\FALLBACK_PC_HANDOFF_20261226.md | aed6ed6cae5601e84ee7808784127aed5d49aab6ee267263224b335783ce835f
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_FALLBACK_PC_HANDOFF_20261226.txt | d22ee9d949f5555f3072f07b3587e8d490b7c943b2508aefe1f929a4df74e219
C84 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_fallback_handoff26.py | a8af2d59dbe45fc8e863f6f3e2d2520475effe2a4f25225cbc8fdcbf3c5be796
C85 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_fallback_handoff26.txt | d66b4a82a40d4d2668fdca25a9cfa1e81c3e167ecf7f38bee5bb8bcc734b30e8
C90 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md | c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.txt | 592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc
C92 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\zero_columns01.py | 7ab113397cfd242f9d627353963316a21aaa447c4d28b9eb7f62a849b3df2f08
C93 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\zero_columns01.txt | 4ff85fff3faaca545a5c157e8bc7f7f7095ddf177170e910ec312fe09a0e63c1
C94 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\scope02.py | a41f01050a4990116e01847c8fcdefa933d6f76a6c5b788d52c30666c5c226df
C95 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\scope02.txt | 0ebe8417c89ab59fb7179aed783fb046ea4e397a41b8cb3b59b14275c8c80c0d
C96 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\columns_ab02.py | 6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066
C97 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\source_columns.py | 519c147fa3a52ce0bbfe620d1d09ec93441aed1449e349869e151862c1eeed63
C98 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\source_columns.txt | 3e7eb4227ff6a17973477a8f65ae47449eba394569a352c008170b1e42d0eba7
C99 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\synthetic_columns.py | 60ff3f790503f30f995ccdfabd05319016e880cc8c0b3f60d8d55a9a18847648
C100 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\scan_columns.py | 7002679500fec7bfb2a4a7dd9a93c9ffeff9a7e4a98f64dd92ed73ec5946fa0d
C101 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\pre_scan.txt | c892a70aef61272472794fe0593b153292e5c11d9e1a77171fa36a3b92fc92c7
C102 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\v6_columns.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C103 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C104 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C105 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C106 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C107 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C108 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\PLAN_AB_COLUMNS_PC_20261226.md | e62ffdb2002da70383c04f7ca35cd09277b0bc8f8684c13367e99b3dc4d62205
C109 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\CLAIMS_PLAN_AB_COLUMNS_PC_20261226.txt | 80977dc476f9d4aef31c191457d8f81c5ae6bae8f62be406e610905a3f9b2d7a
C110 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\plan_gate.txt | 8e8a532657869eaee8dd9f091137934491cfc99dcfe37aaa2310255b221ad6d5
C111 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\synthetic_columns.txt | 6fbeba29ad71266ff04a6e223d4dfb17bfac9b2cc5550e7d20962815051fc1be
C112 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\inventory_columns.py | 2d984cce593921ad865ec169408b14e3026c2c64ee8cd9be81402d12e5ac9b62
C113 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\column_checklist.json | 9a59a6feb219bcf356579d63623835027cc3343d214f37d75a72df52c8a8b160
C114 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\inventory_columns.txt | e828996d8e87fddbee500b13a8494d3239d0517d9298a9d0a48373c170a4cd64
C115 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\delivery_scan.txt | f93b6576a62748172f6bc89dfe653bafdeb0982a7a5d128d26e9d3c45a7cc1dc
N01 | nocode | 仅本机工程范围、构造手例、人工审读与待核条件，不作现场或研究结论。
```
