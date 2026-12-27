# 科研（11）｜修正在先、换对象补位：本机增量程序与送审清单

Tier 2 - 主对照出手但增益为零时，误用非零代理会把窗错给补位臂。门源、配对及交付隔离分开验收，缺依据留待原岗审定 [C01][C23][C35][C36][C37]。
Action: none

**交接状态。** 本机初次合成及三个公开对照的纸面核验已完成。四格研究读数、从逐窗记录回算旧表、MTR 实际合并后同算、现场权限和写入能力尚未验证。请先审逐颗门位依据及计数口径。未充分证明确未保存的格不能直接走非零代理。不要为本件改变连续看守或插队 [C01][C07][C11][C23][C26][C34][C55][C56]。

## 第 0 步与版本关系

原派发先核相邻回执末行、填时后摘要与正文、回执原字节，接着核清单中二十件与便条第二份回执、两份相关回执。原转发、事后分析范围与续单优先次序相符。未见可引证的矛盾。门位是否存在须另证，旧程序未提取某列不能作缺失证明 [C01][C02][C07][C09][C10][C11][C12][C13][C23][C24][C29][C30][C31][C32][C34]。

原计划首次 v6 退出 1，唯一拒因为第 16 行表头缺同行出处，原件、拒件、原输出见 C49 至 C51。核本次裁定及回执后，按裁定第 7 行另存 r2，唯一插入为表头的原派发、手例和工程说明三项标签，移除即逐字节还原。两次原拒因逐字核符。首次合成之前，新计划经原工具核 41 项含一条工程说明，无递延，零标记，正文与相邻回执相符。首次拒件不作为通过依据，脚本、预期、用例及取数边界未变 [C42][C43][C44][C45][C46][C47][C48][C49][C50][C51][C52][C53][C54]。

SUPERSEDED-OK PLAN_FALLBACK_PC_20261226.md 仅保留首稿与拒因，现用同目录 r2 [C43][C48][C49][C50][C51][C52][C53]。

## 一　验收计划与实核结果

每行手例、单处错误、预期及依据沿 r2。本页末附同一编号的完整路径和摘要。原始观察值、预期及程序前后摘要见 records/synthetic.txt、records/paper_g.txt。合成 112 项含软件前后 12 项，故其余 100 项含正例与预定拒例。公开文证 30 项含软件前后 12 项、公开正文存在与身份两项、每处五项及共同回读一项。清点工具的文件名分类把公开正文的存在检查也计入软件类，故其标签为 13，逐项名称可核。两脚本首次退出均为 0。没有重跑第二批入口 [C38][C39][C52][C54][C55][C56][C58][C59]。

| 原性质 [C52] | 本机实核与拒例 [C55][C56] | 仍欠实核 [C23] |
|---|---|---|
| 逐颗合成 | 四格同手例，非零校准、真开零、关零、负数、双开、异门位按原增量及开关逐项核。四个逐窗恒等式逐个改一格均拒。已关非零、以代理代真位及缺位未经证实均拒 [C35][C36][C39][C55] | 每颗原件、字段语义与是否存在真实位 [C23][C26] |
| 资格、支持与配对 | 合成全窗四差点为 (−1,2,−2,−1)/4，可换除以 3。首差带依次为 [−1.5,1.5] 和 [−3,2] 毫米。逐颗全窗关闭 2、3、2，其中 S 开 1、2、1。重复抽、空抽保点、空域、错颗、错序、错折、错可换位、错折计数与错总计均按计划 [C35][C39][C55] | 原名单、同一矩阵及独立顺序与折证 [C04][C25] |
| 乙部对照 | 合成分别核有 N6 位和乙部非零代理。单换列、改一个出手位、翻点号、改下端一浮点档、错上端、错显示均拒。另只读公开稿第 163、165、169 行及其中 C150、C152、C156 的引文，核三处全窗组合减修正，点和上下端的原精度往返及显示均合。未沿引文再开原日志 [C06][C08][C22][C28][C38][C39][C55][C56][C57] | 三处从原记录同抽重算均待办 [C23] |
| MTR | 构造零、一、二、三颗通过情形分别核空、单颗、合并、合并。错一抽号或出手顺序摘要均拒 [C15][C35][C39][C55] | 原岗真实合并交接及两个已有记录的版本认证 [C17][C18] |
| 交付隔离 | 构造成功、占用、末路抛错三例。被测交付双流均空，状态依次为 0、2、2。占用不覆写，末路错无普通表和完成件，仅留受限固定类别。仅模拟目录，不含研究数 [C37][C39][C55][C59] | 真实权限、进程外层与异常时保护未验 [C23][N01] |

## 二　计算与逐颗输入清单

程序入口为 columns.extract、fallback.cell 与 run_fb.application。按已审原名单取每颗同窗原门，不再拟合或按效果筛。按 CG、S、借菜单、N6 顺序记各臂相对校准的毫米增量 c、s、d、n。先合成本窗补位、单用、借来补位、修正补位和单用 S，分别相减，再逐窗独核 (1−a)s、(1−a)(s−d)、(1−a)(s−n)、a(c−s)。a 是 CG 位，其他臂关时其自身增量也必须是零。先在窗内平均通过颗，再按窗等权。两套支持各报四差点和 A95、支持窗数、逐颗关闭及其中 S 开的数量。自己可换位不得借别格。两套都不把仅关闭或仅出手窗作分母 [C01][C04][C05][C23][C35][C36]。

**逐颗展开规则。** 下表每行分别适用于完整种号 20261006、20261007、20261008。每颗单独给文件摘要、资格、四臂真位或缺位证据与计数对照，不能把首颗的键表外推。甲部记三颗平均，本单不将其直接写成新名单。各格新名单待原岗逐颗认证，程序对实际 gate.pass 和名单核同一性，仅用通过颗。下列相对目录均从 /home/thsxw/ 起，源程序的完整文件列表由 columns.paths(model,seed) 生成。它只构造名字，不查目录 [C04][C08][C25][C26][C27][C34][C35][C36][C37]。

| 格与文件 [C25][C36] | 窄列及原位 [C04][C08][C26] | 总数、缺口与旧对照 [C23][C34][C36] |
|---|---|---|
| NDPNet，cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/种号 下 seed.json、actions.jsonl [C25] | seed 的 gate.pass、bootstrap.sha。各行 id、index、fold、outside 非空、F0-29 内 C_eval、S、N6、other_totals 的 CG 与 Sdonor 两条 F0，逐项减 C_eval。S_abstain 取反并核 S_action 形态，原 N6_abstain 取反 [C08][C26][C36] | W1、W4、W2 逐窗对回。CG、借菜单真位及各臂折数或总数位置待逐颗确认。旧 N6 用原布尔，若确无该字段按乙部原式 [C08][C26][C36] |
| DenseTNT，womd_recv_v1/DenseTNT_CL1330_T1/restricted/种号 下同名两件 [C25] | 同一 T1 主视图和总量差、三式及 S 标记。甲部曾报告该格缺 N6_abstain，尚须核每颗是否有其他等义原位 [C26][C27][C36] | CG、借菜单、N6 及各计数来源逐颗待核。所有结果、计数和留置只准原域受限，普通三处对照不含本格 [C01][C23][C37] |
| AutoBot，cl436_womd_reader/formal_dev35_evo20/run-root/seed/种号 下 SEED_AGGREGATES.json、ARM_GAINS.csv、window_quantities.csv [C25] | gate.pass、n、scenario_id、fold、replaceable 对 window_id 与 L_w。四个 F0_total_mm 减 C_eval_minus_S0_mm。S_F0_action_row 非负是真位。独核存 S、N6 增量加基线与总量，W2 对存两增量之差，该差为派生量 [C08][C26][C36] | arms.acted_counts 原键命中必须对总数。arms.per_fold 按 outer_fold 看本项和 chosen.acted，先证评估或训练含义。评估数逐折核，训练数不当评估。CG、借菜单、N6 真位待证。乙部回算仅用存增量及 N6 存增量非零 [C04][C08][C26][C27][C36] |
| Wayformer，WF-MAIN-CL1313-a01/WF-MAIN-CL1313-末两位-a01/private/REDUCED.bin [C25] | zv.gate.pass、b7 的键与可换数对 rows 的候选长度，折随已认证键。arms 的 18 列按原序零基 1、2、3、12 已是增量，不再减 zv.duals 首列。乙部旧 N6 用其增量非零 [C08][C25][C36] | 原约简记录未给 S 选择行的证明，四臂逐窗位逐颗待核。总数和折数只按有依据的 zv 或 stats 路径核。原稿无逐折选参不等于无折计数 [C26][C27][C36] |

**门位处理。** 真位优先。只在缺位已证的臂使用 increment_nonzero，负值也算出手，真开但增量恰零会被漏记，可能改变主门分支与补位收益。输出在每格每颗的 source 明列各臂方法与依据摘要。总数不反推位。折数有则全核，只有总数则只核总数，只有位的仅自洽。counts_checked 记所核层级。核不符停止，不以取整、摊派或更换口径解围。原程序没提取的字段不能径称没存 [C01][C23][C26][C35][C36]。

**原抽号与三处对照。** 规范序取 NDPNet 首颗，验证原顺序和独立折证，再按键一一排列，其余颗同格核可换位。原 PCG64 种子 20261115，一条流先 2000 行再 18000 行，连续小端八字节整数摘要对甲部正文第 370 行及各颗 NDPNet 原摘要。每块 500 抽按重复频次算分子与对应支持分母。空支持点带缺，任何一抽分母为空则该带缺，已有点保留。线性分位 2.5% 与 97.5%。复核旧表单独按原 N6 位逐颗合成，先各取组合与修正的颗均再相减，使用同一矩阵。原列 raw 逐个比浮点完整表示，显示按原点半入、下端向下和上端向上至三位。多线程数值库或矩阵宽度改变末位也须停，未加容差。旧 T1 三式与 AutoBot 存量一致性沿原 0.001 毫米，不能套给公开对照 [C04][C06][C08][C22][C25][C27][C28][C34][C35][C36][C38][C56][C57]。

## 三　可调用接口与送审条件

**MTR 给原岗。** 等三颗首读及原合并交接后，与低速和补页同一批在原域调用 fallback.mtr_fallback。这个函数不打开文件。将原保管程序已认证的同版对象作为仅关键字参数接入，不从本件启动另一读取或再开流 [C09][C10][C11][C12][C14][C15][C16][C17][C18][C19][C20][C23][C35]。

`mtr_fallback(records=records, passers=passers, ids=ids, folds=folds, order_sha256=order_sha256, index=index, receipts=receipts, draws=draws)` [C35]

- records 按完整整数颗号升序，三颗都在。每项依次为 F_statistics 的头与数组、F_acted 的头与数组，形如 ((h,t),(j,v))。同一颗同源，按 staged_r11.kept 确定最后有效版本。原岗先核原证、同一批 F 收件、头和窗口顺序，按正式 joint.passers 传过门元组，receipts 由颗号映到 F 收件摘要，index、order_sha256 传独立认证值，ids 与 folds 用原序与原场景折。调用方保证记录封装、顺序、fold、原门及计数语义，函数不自证外部身份 [C17][C18][C35]。
- t 的 baseline 与 CG、S、Sdonor、N6 四条 F0 总量逐颗相减。v 给同名真位与 replaceable，S_choice、Sdonor_choice 非负对回，逐臂核 counts 的 acted、abstained、not_replaceable。这些计数来自同批位，不能作独立折数。原岗保留原检查器对菜单及其余门证的校验。draws 为原 common41.registered 矩阵，按 100 行一块逐数核原抽号，不重取记录。若另有独立折数须先核，当前接口未传入新折数 [C17][C18][C19][C35]。
- 回传 scope 与 table。no_passer 无表，single_only 仅单颗，至少两颗 joint。table 下 all 与 own 各列 minus_CG、minus_donor_fill、minus_N6_fill、minus_S，每项 n、point、A95。seeds 按颗列两种支持的 n、cg_closed 和 s_in_closed。没有逐窗出口，原岗按原权限承接 [C01][C15][C35][C55]。

**四格现场清单仅供复核，当前未发。** 路径是一组拟用新落点，不声称现场存在、空闲或已领用。首个尚缺项是按模型、种号与臂逐个绑定门源及可用计数证据。填写下列 review.json 必须来自原域独立核定，不能以程序自报或虚构摘要替代。若原证不能确定，保留未发 [C23][C34][C36][C37][N01]。

| 项目 | 原岗送审内容 [C23][C36][C37] |
|---|---|
| 身份 | 拟在 /home/thsxw/cl1329_b2_01/fallback01_review 下放经审软件、review.json 和仅三格公开参照 g_ref.json。scope 为 WOMD-F0-fallback-01，draws 用甲部原矩阵完整摘要。software 以三个文件原名为键，分别绑定 C35、C36、C37。g_ref 取 C57。review.json 自身的真实批准摘要从外层传入，不写入自身 [C27][C35][C36][C37][C57] |
| 窗序与名单 | canonical_proof 为 NDP06/S4.fold_of，order_folds_sha 独立取规范序的键和旧折配对数组，按 run_fb.enc 排序紧凑 ASCII 加换行取摘要。models 的键为 NDPNet、AutoBot、Wayformer、DenseTNT。各值中 passers 是有序整数列表，seeds 的键为三个完整十进制种号字符串。每颗 inputs 是前表列明的原绝对文件名到原字节摘要的精确映射。不可用颗也要核资格 [C04][C25][C36][C37] |
| 每颗 policy | 四个原臂键均以竖线接 F0。每臂 proof 是独立核过的来源摘要。已明确的 T1 拒动位及 AutoBot 的 S 用 mode=record。新增已证真位用 flag、abstain 或 row，path 为逐层键或下标数组，分别取布尔、反位或非负行号。根为 T1 主视图、AutoBot 单行或 Wayformer 约简元组。确证没有等义原位才可用 mode=absent 且 absence_confirmed 为真。程序只核所给字段和证明格式，无法认证人工作出的无位判断 [C23][C35][C36] |
| 顺序核计数 | counts_reviewed 必须为真。counts 的 total 给路径数组，fold 给以折号字符串为键的路径表，均从本颗行政汇总对象起。Wayformer 从 zv 或 stats 起。没有对应层级则不列，确无才给空对象。AutoBot 另按原出处给 acted_scope 中的 outer 或 chosen 指明 evaluation 或 training。逐折评估项必须核原折号映射，不能仅按数组下标猜。若真实存法不受当前路径提取支持，停在交接前另审 [C04][C08][C26][C36] |

**拟用命令。** 仅供原岗在另准后从审定目录、原解释器与原审计口受理。现场首条仍按原规 nvidia-smi，禁卡、限线程、禁 core、私有目录等由原外层落实。核批准、软件三摘要和无影子导入后才可启动。下行 REVIEW_SHA 代表审定原件的完整摘要，须已由受托外层提供。此处没有生成真实参数或向站点发送命令 [C23][C35][C36][C37][N01]。

`CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -IB -X utf8 run_fb.py "$REVIEW_SHA"` [C37][N01]

核对原件采用同一缓冲验摘要并取所需列。T1 的 JSON 行与 Wayformer 单体约简包在解析时仍会接触同一容器的其他字段，自动化不能保证文件级只读几列。若另批只允许预先抽出的列，则不得直接运行文件入口，须由原受托程序交经证实的内存列。候选不读取任何额外标签、流、轨迹文件、动作身份表、训练件或旧整表结果。程序对自己的摘要检查晚于模块导入，不能替代外层启动前核验 [C23][C25][C35][C36][C37]。

**交付与资源。** 在 /home/thsxw/cl1329_b2_01/fallback01_out 排他新建，umask 077，根和 restricted 要求同属原用户且 0700，文件独占创建，拟按 0600。三格只写 three.json，DenseTNT 只入 restricted/fallback.json，计算失败只在 restricted/hold.json 留固定类别，双流不打印结果、计数或异常片段。旧落点不覆盖。只有两路写入、同步并读回才产生 complete.json。必须另核外层真退、权限与绑定，部分文件或独立标记不代表验收。进程外崩溃、文件系统异常及真实 Linux 权限未演练，不保证任何失败都有留置件。不收回受限文件 [C23][C37][C39][C55][C59][N01]。

按 5858 窗、20000 抽估算，原表整数矩阵 937280000 字节，生成拼接约 1874560000 字节，单块计数数组 23432000 字节，MTR 复用的短整数输入 234320000 字节。按颗串行，另加当颗全文件缓冲、JSON 或约简头、解析对象与数值库工作区。建议先按单 CPU 线程、内存 8 至 16 GiB、持续 5 至 30 分钟、额外盘 16 MiB 和 32 个 inode 预估，文件体量、实余与并发承诺由原岗审定。上述为排期估算，非峰值、现场读数或预算许可，不能以此保证够用 [C04][C19][C25][C35][C36][C37][C58][C59][N01]。

**解释边界。** 四格已看过，属事后补充。MTR 页在 06、07 已启动后提出，原便条写在该项读数前，实交仍须记录时间界限。按格只以全窗判断。首差带全正且第二、三差带也全正才支持本窗替换有不可替代部分。若首差全正但后两者任一不全正，点名能追上的对照。首差含零则没有分出额外好处，全负照报有害。缺带保留未判。第四差及可换窗不改判读，不加端点或逐窗建议。此处未据任何实数作结论 [C01][C07][C11][C23]。

## 四　前提文件与破坏性命令扫描

清单的附表给齐路径和完整摘要。相邻 records/inventory_fb.txt 列出本机二十七件绑定和四件合成落件摘要。读、运行、创建的底单留在 records/scan_delivery.txt，逐行对应本会话调用号，扫描工具为 scan_fb.py。该文件原样随交，未在此改写。无现场命令或 SSH 记录 [C40][C41][C58][C59][C60]。

- 前提。裁定、派发、正文及相邻回执支撑第零步、授权和排期。甲乙程序、既有核对稿、重抽与取整源、公开表及门源摘行支撑第一、二节。MTR 原件、首读代码、低速与补页核收只支撑第三节先后次序与接口。交付程序及其原输出支撑第一至三节。范围见附表 C01 至 C39、C43 至 C57 和清点原输出 [C01][C04][C06][C08][C14][C15][C16][C17][C18][C19][C23][C25][C26][C27][C28][C34][C35][C36][C37][C43][C52][C55][C56][C59]。
- 背景。底单中旧计划格式、交接、速度数组与候选路径定位，仅为读法参照。build_sh_b2_02、handoff_map01、fstat_keys_01、旧工具名或历史源码路径出现，均不代表执行原入口。未打开原日志中引用的实件。原折函数只沿旧绑定识别，独立窗序折摘要待原域交接。门源证明、实际批准包及现场目录状态属于未交或未核，不作不存在断言，未列现场目录 [C04][C23][C26][C34][C60]。
- 工具。底单以本会话从派发起的第 98111 至 98597 行为范围，共 63 次调用。只解析工具调用，变量名、引用的文件名或代码里的路径不等同文件访问。第 98342、98388 行的 del 是未交源码内释放缓冲的草稿及替换补丁，第 98452 行为文稿引用，未发删除命令。其余未命中风险词。手补动态路径为附表所列本目录脚本、records、原计划与回执、r2 和合成子目录，以及原 v6 的 commit_gate.py 与 review_rules.py，由已绑定工具按设计读取。扫描后只生成本交接页、核本页并交相邻回执及 records/handoff_gate.txt，结果以该输出为准。未执行删除、覆盖、移动、发站、推送或取数 [C29][C31][C33][C40][C41][C42][C45][C47][C48][C54][C58][C59][C60]。

SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 主方案与补页合读 [C14][C15][C16]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 沿用可用名单规矩 [C14][C15]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt | 28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C05 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_TRANSFERRAL_20261226.txt | 9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.txt | 1518795cf47d34f98aada56ec77b27dffc449292bb7d2df5c01956178c242f1a
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_AFTER06_20261226.md | 106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_AFTER06_20261226.txt | 687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C14 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847
C15 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C16 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\supp02rows.txt | 54a1eab63a86e2426da5e86fd02b7a36b049f27be108d822055964d65418c803
C22 | sha | T5\cl1329_keyan11\b2_1226\make_b3_tables_03.py | 138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FALLBACK_PC_20261226.md | c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_FALLBACK_PC_20261226.txt | 0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07
C25 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C26 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C27 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C28 | sha | T5\cl1329_keyan11\b2_1226\make_b2_tables_01.py | 502a84f4f0cb609fd9bd585e33925a2b422eec23de59389bd4815ad903157955
C29 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\zero_fb.py | eb40784ffc6a29818911980a943e6d73a5270bbe0f4a880eee74db93331dc455
C30 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\zero_fb.txt | 0850740528b382a26fc21d8a7640d2d321bc1ac21e4329dbaa62c51d2bd423bf
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\pins_fb.py | 072de1607d1779c698ef8109c1d393437f74a5cbc155672488c07e601e6bddd6
C32 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\pins_fb.txt | b300941142579d2db73098760b4e3ffd89f5df4db7feb79a4fcd75d85d5d299d
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\source_map.py | 525e8a57b75e6fec4b8696b73c88e52f1f92eb287a9f76a13b54e8c128bb448a
C34 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\source_map.txt | 3f1ace53a6f4108b241ff47f6be767224a3367191bacfef083290cb12cb63437
C35 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\fallback.py | f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b
C36 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\columns.py | 044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c
C37 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\paper_g.py | 75098c6681e20ef7ecea3a2e5461cde6ed4ac66d3f940983c7ae2036b911c8d7
C39 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\synthetic.py | 55dcdad3affbae7d02cc8361f68dd16acbc0660bf781882df625454db7c6a203
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\scan_fb.py | bdb586b14ec21b80b24fd6b5612fdeb8c12e59af962bdf648daa243270267a1f
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\pre_scan.txt | 2910d73cb8293c4b6c1d6328f57da191ea110230a2ce4c6f5a378a4945e506f7
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\v6_fb.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C43 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RULING_FALLBACK_PLAN_HEADER_20261226.md | 6b92a5ef29465b4fa6a7b6c9ba1d58eef29e863642478c35d98e00680f5fe10f
C44 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RULING_FALLBACK_PLAN_HEADER_20261226.txt | 8be296197f07baf563539f565eb05ecf23bdf9bfea6da88f2a8f03f4ebb7d1c0
C45 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\zero_ruling_fb.py | 666560fc43d84ce5edda5d673be6fc2c53276f7a90dcfcec738ae7da7c579d85
C46 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\zero_ruling_fb.txt | 5261bfd837166cee75edfbf8139da5eaf606678da87af6f451e82236d5d69951
C47 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\header_fb.py | f20f0191869d9b25d858586df9ddd7bf3d96bdc7c780a7d942a3c4d23a22310c
C48 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\header_fb.txt | 95edb88109bbd65b3814324733e7bade0ab809d59d5e12e4c6044e7764086d47
C49 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\PLAN_FALLBACK_PC_20261226.md | 495da21123b9cc55d3c1c191f5a73aa34bdf03752d1a8fa9ca5928981ca63f77
C50 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_PLAN_FALLBACK_PC_20261226.txt | 1061a198438a62d68331b53efa52901f416deedb7ab5ee94d91f636de4f032e0
C51 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\plan_gate.txt | 5a76a78bec47c10bbcc8de2ef08b89228c57ba2cfa8efc0cdea9df092ac2a365
C52 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\PLAN_FALLBACK_PC_20261226_r2.md | 54c49f9eed892c6a112b18d29c9ab6849d741922ed2f69fd9a6518f8659c2481
C53 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_PLAN_FALLBACK_PC_20261226_r2.txt | ce3bb7f59e55449fdd2a200128f5c96e1361cd07a2f25ae09c38f59ff0447ab2
C54 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\plan_gate_r2.txt | 462578996e1e3a8ce89b61053a39d5d8aa54f0d48431caca7ca201a6346a45ef
C55 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\synthetic.txt | f81d9871856492f3b950a8cdde0208c15bbeadb5e1ee7e6ec9a1fa155386e900
C56 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\paper_g.txt | 2c4c1d748967f8da28739ae850069dd78bc2d55431a949d421d8ae2b6e7b4386
C57 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\g_ref.json | 7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2
C58 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\inventory_fb.py | 96ec97db758ef2fad658a8038771a1591059fddf3bcefe4f84cbfedb8f9aef92
C59 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\inventory_fb.txt | 26b2996fcdb8f8da7e8cb607b99ff80fc1bd821e0b831a9822b23054fc1160c7
C60 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\scan_delivery.txt | 5b6a7d0e94e6e7f17847c258e9f6d2b1c82ad655f61d7fb11728ee3870626311
N01 | nocode | 本机工程安排、纯构造手例及需另核的前提，不替代现场批准。
```
