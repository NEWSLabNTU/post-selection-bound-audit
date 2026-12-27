# NDPNet T1 首读证据清单（定稿）

Tier 3 - 若有错，T1 读完才发现登记或论文要的某一项没有留下，而真值读取不能再来；起跑之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 16:23，台北时间。照统筹 12-24 起跑前六件第 5 条 [C125]。**这是定稿。** 负责人已批首读 [C126]。与走查表定稿、放行件定稿（都是 FINAL03）配套。

**本稿取代定稿候选 02（EVIDENCE_NDP_T1_FINAL02_20261224.md，见 [C123]）**；定稿候选 02 是照统筹 12-24 安排第 2、3 条出的 [C101]，取代过定稿候选 01（见 [C102]）；定稿候选 01 是照统筹 12-24 验收第 2 条出的 [C01]，它取代过草稿 03（见 [C02]）、02、01。本稿只加 40–45 号（统筹 16:07 起跑前六件、15:20 第 3 条），其余各行照定稿候选 02，编号和所引行号不变；定稿候选 02 改过 19 号（候选 01 写成“拿不到”是错的，跨家族复核第 06 条也指出了），加过 37–39 号。登记文件的逐词那一遍（五份共 909 行，抽出 243 行逐行读过）见草稿 02 第一节，本稿不重抄 [C03]。

**状态三种：** 本次运行会留下；已在首读前留下；拿不到。R = t1_run.py；S = t1_site.py；M = p01 包 cl1257_main/main.py。

| 号 | 谁要 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态；哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | 论文主表 8 项，各通过颗和合并 [C04] | 主表行 | 日志 primary 记录，全文入日志 [C05] | 写入后一直在 | accept30 核加和与合并均值，收件时 [C06] | 本次运行会留下。合并或主表失败时 t1_rejoin2 只用盘上三颗补做，本机产物与原次逐字节相同 [C07][C08] |
| 2 | 论文补充表 33 列 [C09] | 补充表文本 | 日志 supplement 记录 [C10] | 同上 | accept30 | 本次运行会留下。外层出错时读本先收下主表再停，外层错误的类型只在内存 [C11]，**拿不到** |
| 3 | 合并投影与符号（增补 v0.10）[C12] | joint.json 的 extension.projection | M 309 行算，416 行写 [C13][C14] | 写盘后一直在 | t1_judge_r2，收货时 [C15] | 本次运行会留下 |
| 4 | 门槛、通过颗数、逐颗与合并各臂 | joint.json 的 gates、passing、per_seed 等 | M 415–416 行 [C16][C14] | 同上 | 导出程序 ndpx3 [C17] | 本次运行会留下 |
| 5 | 外发最小汇总 | restricted_summary.json | M 417 行，经隐私核对 [C18] | 同上 | 导出与核收 | 本次运行会留下 |
| 6 | 首读字段丙节 19 项，每颗 [C19] | seed.json 的 summary | M 214 行算，239 行放入，338 行写盘 [C20][C21][C22]；窗数不超过 4 的格只留窗数 [C23] | 写盘后一直在 | ndpx3 | 本次运行会留下 |
| 7 | sumx2 清单其余各组 | joint.json 与三份 seed.json | 同 3、4、6 号 | 同上 | ndpx3 | 本次运行会留下 |
| 8 | 出手分解要的逐窗 J(C)、J(S)、J(N6)（X=W1，Y=W4）[C24] | 每颗 actions.jsonl 每行两个视图的 C_eval、S、N6、W1、W4 | M 234 行 [C25]；331–334 行写盘 [C26] | 写盘后一直在 | 受限端，凭负责人的导出令事后算 [C27] | 本次运行会留下。**241 受限目录里的三份 actions.jsonl 在事后算完之前不能删** |
| 9 | 逐窗出手标志：S 用 S_abstain，N6 用 N6_abstain | 同上各行 | S：M 235 行 [C28]；N6：flags31 67 行 [C29] | 同上 | t1_judge_r2 报逐颗逐视图缺标志窗数 | 本次运行会留下；出错时该视图全记 null [C30] |
| 10 | 资格（有无可换对象） | 各行的 S_eligible、outside | flags31 67 行；outside 是场景原有字段 [C29][C31] | 同上 | 同上 | 本次运行会留下 |
| 11 | 登记权重 | 无单列：每窗等权 | 每窗自成一日一录制 [C32]；汇总取均值 [C33] | — | 事后按行数 | 本次运行会留下（隐含） |
| 12 | 支持与普查：完整结果窗、行数、折号、顺序、自助矩阵 | seed.json 的 census、fold_sha、bootstrap 等 | M 199、242 行 [C34][C35] | 写盘后一直在 | main.accepted 与 joint 的对齐核对 [C36] | 本次运行会留下 |
| 13 | 策略对照与其训练配置 | seed.json 的 controls.training | 策略核心的配置写出 [C37] | 写盘后一直在 | ndpx3 | 本次运行会留下；8 个线程，与 DenseTNT T1 相同，与 S5 的 1 不同，放行件披露 [C38][C39] |
| 14 | S5 正控为 T1 作证：同一读本、同一份 S5 回执 | 会话里的 positive_control 和两个投影摘要；proof 的 k6_receipt | R 324 行把正控放进 proof [C40]；bind_pc 108 行、adapter_r3 24 行核相等 [C41][C42] | 会话文件和放行件在 launch/ 一直在 | 原端，花费前 | **已填**：放行件定稿候选第四节〔S5〕三格 |
| 15 | 数值环境（负责人裁定是科学条件） | admin/environment.json：解释器及其摘要、numpy、torch、主表单线程、策略 8 线程、8 个核、32 GiB [C43][C44] | R 写入，只许新建 | 写入后一直在 | 统筹核收 | 本次运行会留下；r03、r04、r07、r08 都写过 |
| 16 | 用时、CPU、内存峰值 | result.json 的 peak_bytes 和每颗峰值 [C45][C46]；外层 exit.json [C47] | R、外层 | 同上 | 估时核对 | 本次运行会留下；r08 外层峰值 16,577,036 KiB [C48] |
| 17 | 标志、终点误差、先封各自出错的原因 | result.json 的 flags_log、fde_log、seal_log [C49][C50][C51] | R | 同上 | — | 本次运行会留下；r08 的 seal_log 三颗都是 sealed、compare equal [C52] |
| 18 | 首读一次交回的字段：sumx2 清单、丙节 19 项、终点误差五项 | 导出件 | ndpx3.py：按主表通过颗数导出，不过的那一颗只出门槛 [C17] | — | 本机自造数据 41 项全过 [C53] | **已写好并验收**；r08 上只开了点名的 10 件输入，四种塞入先封件都被拒 [C54][C55] |
| 19 | 逐窗 N6 门控的投影与阈值（主先验视图 F0-29） | 每行 F0-29 里的 N6_projection（过门槛之前的带符号内积；出手看它的绝对值是否超过阈值）和 N6_threshold [C103][C104] | win35 在 scoring 返回后写进行里 [C105]，随 actions.jsonl 写盘 | 写盘后一直在 | 收货时看 result.json 的 win_log，每颗须是 written 3247 [C108] | **本次运行会留下**；出错时这一颗四栏全空，原因进 win_log [C106]。r08 三颗的正式件和先封件都是 3,247 行有值、2,611 行为空 [C107]。出手标志那一行代码见 [C56] |
| 20 | 终点误差五项 | restricted/endpoint_aggregates/ 下的聚合 | fde33 [C57] | 写盘后一直在 | ndpx3 | 本次运行会留下聚合；逐窗、逐动作的 FDE 按补充件 4 不写盘 [C58] |
| 21 | 策略对照的逐窗决策 | 无 | 只写汇总 [C37] | 进程活着时 | — | **拿不到**；现有要求只用汇总 |
| 22 | 原端确认 | 日志 accepted-<颗>，含该颗私有文件摘要 [C59] | S | 写入后一直在 | 原端 | 本次运行会留下 |
| 23 | 合同 K3a、K3b 跨颗迁移 [C60][C61]；跨颗只用已存的键和标量 [C62] | 每颗每窗的动作键和每个动作的 ADE | actions.jsonl，字段含 actions、action_ade [C63] | 写盘后一直在 | 受限端，事后 | 本次运行会留下所需输入；**计算程序照统筹第 4 条等 T1 跑起来再写，不挡首读** [C64] |
| 24 | 增补：坐标系由各站的放行件确认 [C65] | 放行件一句 | 读本用 (p−o)@rot 换到目标坐标 [C66] | 首读前 | 统筹 | **已写进放行件定稿候选第六节第 6 条**（同 33 号） |
| 25 | 增补：界 g−B ≤ D ≤ g 不被违反；空池窗计数并报告 [C67][C68] | 合并投影的 max_bound_violation_mm 与 donor 项 | projection_sign_joint 62 行 [C69] | 写盘后一直在 | t1_judge_r2 与导出 | 本次运行会留下 |
| 26 | 合同 T1 行：随读数披露偏离 A04 的次序 [C70] | joint.json 的 scope | M 303 行 [C71] | 写盘后一直在 | 主线总表 | 本次运行会留下；披露句由主线写 |
| 27 | 合同 T3 行：T3 前核该颗 T1 已完成、门槛已过 [C72] | 日志 closed-<颗>；seed.json 的 gate | 原端日志；读本 scoring | 写入后一直在 | T3 放行时 | 本次运行会留下 |
| 28 | 读取修订 02 r5 第 1.6 节：第一次查真值之前先落盘独占访问记录 [C73] | 日志 reserve-<颗> | S 在建真值来源之前提交 [C74] | 写入后一直在 | 原端 | 本次运行会留下；花费之前停下的颗没有 reserve 记录 |
| 29 | 合同 E10：按速度、加速度分层的 CV 与 Top-1 带符号残差，1、2、3 秒 [C75] | seed.json 的 profiles | M 219 行 [C76] | 写盘后一直在 | ndpx3 | 本次运行会留下 |
| 30 | 补充二第二节：策略训练开始之前先封存一份 [C77] | early_seal/<颗>/ 下五个文件 | seal37，在 policies.run 入口写，正式写完后比对 [C78][C79] | 写盘后一直在，受限目录 | 每颗 compare.json；r08 验收 E1、E7 | 本次运行会留下；出错只记日志，不挡正式结果 [C80]；r08 三颗都封上、比对相同 [C81]，查不到坐标和逐帧误差 [C82] |
| 31 | 补充三第二节：先封后总峰值不超过 22,372,084 KiB [C83] | exit.json 的 maxrss_kib；result.json 的 peak_bytes | 外层和 R [C47][C45] | 写入后一直在 | r08 验收 E5 | r08 过：16,577,036 KiB [C48] |
| 32 | 补充三第一节：speed 是第 20 帧的速度，读后按窗号补这一列 [C84] | 无标签输入里每窗的 speed | 读本读入时只核有限且不为负 [C85] | 一直在 | 读后，主线 | 不碰标签，私有行不改 |
| 33 | 增补第 2 条：坐标系的确认 [C65] | 放行件第六节第 6 条 | — | 首读前 | 统筹 | **已写进放行件** |
| 34 | T1 原端读 S5 投影回执，核两个摘要，只用 rows、events [C86]；bind_pc 核号、包、授权件、三个标志、107 行 24 事件 [C87] | S5_PROJECTION.json：18,890 字节，一行，摘要 25ddde0a… [C88] | receipt_p01（943b62d9…）经 run_receipt_p01_01.py 写出 [C89][C90] | 本机 restricted_pc 下一直在；起跑时原样放进正式根 launch/ | R 335 行和 bind_pc，正式空跑和正式起跑时各核一次 | **已在首读前留下**；T1 要用的字段本机全过 [C91] |
| 35 | 修正案：先做完能做的无标签检查 [C92]；统筹验收第 2 条 [C93] | 第 10a 步检查的调用记录 #11450 与检查程序 | chk10a_01.py（95003048…）[C94] | ssh 包装器日志和本机调用记录一直在 | 统筹 | **已在首读前留下**：通过，只剩 165、181–185 行 [C95][C96] |
| 36 | 统筹 12-24 批复第 2 条：正式 --dry 须算出同一个数值清单摘要 [C97] | r10 空跑记录 #11447 | kit05 原样的 R --dry [C98] | 同上 | 统筹；正式空跑时再算一次 | **已在首读前留下**：写死的 8 个核、32 GiB，算出 aad37f41…，相同 [C99][C100] |
| 37 | 补充一第三节：N6 的带符号投影连同该折门槛，N6、S 所选拟合的残差 [C109]；负责人答“要” [C110] | 每行 F0-29 的 N6_projection、N6_threshold、N6_fit_mm、S_fit_mm [C111] | win35，同 19 号 [C105] | 写盘后一直在 | 收货时看 win_log | **本次运行会留下**；第 2c 步在 r08 受限件里数过：三颗的正式件和先封件，四栏各 3,247 行有值、2,611 行为空，与有无替换菜单一一对应，不合的 0 行 [C107][C112]；win_log 三颗都是 written 3247 [C108] |
| 38 | 统筹 12-24 安排第 2b 条 [C113] | 调用记录 #11461 与检查程序 chk10b_01.py [C114] | kit05 原样的 FormalTruth.plan，真实的定位文件、名册、缓存 | ssh 包装器日志和本机调用记录一直在 | 统筹 | **已在首读前留下**：通过 [C115]；5,858 窗，顺序摘要、折号摘要与配置相同 [C116][C117]；包外只开了这三份 [C118]；场景根下 0 次 [C119] |
| 39 | 统筹 12-24 安排第 2c 条 [C120] | 调用记录 #11462 与计数程序 count2c_01.py [C121] | 同 37 号 | 同上 | 统筹 | **已在首读前留下**：程序自检通过 [C122]；个数见 37 号 |
| 40 | 统筹 12-24 16:07 第 1 条：M 82 行的上下文覆盖，正式空跑走不到就在包外逐窗核 [C127] | 调用记录 #11466 与检查程序 chk82_01.py [C128] | 包外程序，照 M 56–82 行的次序，用 M 自己的函数 [C129] | ssh 包装器日志和本机调用记录一直在 | 统筹 | **已在首读前留下**：通过 [C130]；5,858 窗都过，三个必须不通过的改动都被拒 [C131] |
| 41 | 同上，我加的一项：M bind 在 82 行之外只在正式起跑才走的分支，从产量核对起 [C132] | 调用记录 #11467 与检查程序 chk82b_01.py [C133] | 真的 M bind，正式配置 | 同上 | 统筹 | **已在首读前留下**：通过 [C134]；5,858 窗、3,299,254 个动作，用时 271.3 秒 [C135][C136] |
| 42 | 统筹 12-24 15:20 第 3 条：G_rank 一步的内存上界 [C137] | 调用记录 #11464、检查程序 chk13_01.py 与报告 [C138][C139] | 包外程序 | 同上 | 统筹 | **已在首读前留下**：每步至多 539,712 行 [C140]；推的峰值 18.24 GiB，是 32 GiB 的 57% [C139] |
| 43 | 跨家族复核第 01 条；统筹 16:07 第 4 条 [C141] | 资格回执的只读核对，241 记录 #11465 | MTR WOMD 会话做的只读核对，不是本会话跑的 | 241 上的调用记录 | 统筹已核 | **已在首读前留下**（统筹转来的结果）：文件在，窗数 5,858 [C141]；读后另报实际跳过的窗数，从 12 号的普查数出 [C142] |
| 44 | 负责人首读批示，含例外那一句 [C143] | 批示原文记录 CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md；会话的 clearance 一格填它的摘要 | 本会话照收到的原文写 | 一直在 | 原端核格式；主线总表 | **已在首读前留下**：摘要 440c056d… [C144] |
| 45 | 统筹 16:07 第 6 条：正式空跑一次，数值清单摘要须是 aad37f41…，其余各项与放行件相同；再只读核 MTR 各进程不在这 8 个核上 [C145] | 正式空跑那一行；MTR 各进程允许用的核 | 起跑前的两段脚本，写在正式根的 launch/ 下和本机调用记录里 | 一直在 | 统筹 | **起跑前会留下** |

**读完就拿不到的：** 2 号的外层错误类型；21 号（现有要求不用）；20 号的逐窗 FDE（设计如此）；19、37 号在某颗 win35 出错时，那一颗的四栏读后补不回来（跨家族复核第 06 条）。

**仍开着的：** 23 号的计算程序（统筹第 4 条，不挡首读）；45 号由起跑前的两段脚本留下。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "走查表、证据清单、放行件各出定稿候选（新文件）"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT03_20261224.md | 833b0115cb9cc50d53873c051c54b9422f1ff229e70bca75bb0c96db9fb81473
C03 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT02_20261223.md | 10 | contains "五份共 909 行，抽出 243 行"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 6 | contains "FIELDS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')"
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 332 | contains "self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))"
C06 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 48 | contains "for k,v in values.items():close(math.fsum(points[str(s)][k] for s in members)/len(members),v)"
C07 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154
C08 | line | T5\cl1329_keyan11\ndp_t1\r4\test_rejoin_03_run01.txt | 15 | contains "RESULT: PASS"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 54 | contains "need(len(header)==len(set(header))==33 and tuple(next(rows))==header)"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 339 | contains "self.journal.commit('supplement', dict(tsv=text))"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 426 | contains "receive.side21_error=type(error).__name__"
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C13 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "out["extension"]=projected.joint(name,products,matrix=M)"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains "(out/"joint.json").write_bytes(encode(j))"
C15 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_judge_r2.py | 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484
C16 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 415 | contains "j["receipts"]=receipts"
C17 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx3.py | 0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f
C18 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 417 | contains "(out/"restricted_summary.json").write_bytes(encode(disclosure(j)))"
C19 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 81 | contains "`alignment_raw_` 和 `alignment_abstain_` 两组，各七项"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 214 | contains "stats=r.items18.cl197_bootstrap(bases,M[:common.PREFIX_ROWS])"
C21 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 239 | contains "summary=stats"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 338 | contains "meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))"
C23 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 217 | contains "stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}"
C24 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 20 | contains "令 $X=J(C)-J(S)$、$Y=J(C)-J(N6)$"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 234 | contains "row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c"
C26 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 334 | contains "f.write(encode(s)+b"\n")"
C27 | line | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | 28 | contains "汇总以后凭负责人的导出令在受限端算"
C28 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 235 | contains "S_action=swaps[j] if j>=0 else None,S_abstain=j<0,"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 67 | contains "d['N6_abstain'], d['S_eligible'] = vals[i]"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 65 | contains "d['N6_abstain'] = d['S_eligible'] = None"
C31 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "id index fold slots outside winner U32"
C32 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 218 | contains "day=idx,rec=idx"
C33 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 270 | contains "point=float(x.mean())"
C34 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 199 | contains "census.append([w,bool(valid.all())])"
C35 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 242 | contains "fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=dict(seed=common.MATRIX_SEED,"
C36 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 249 | contains "("census","fold_sha","ordered_ids_sha256","bootstrap","binding")"
C37 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 299 | contains "training=cfg.as_dict()"
C38 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 22 | contains "策略训练改回代码默认的 8 个线程"
C39 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 324 | contains "k6_receipt=links['positive_control']"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 108 | contains "need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')"
C42 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 24 | contains "need(digest(e['k6_receipt'])==config['positive_control'])"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 304 | contains "torch_threads=1, interop_threads=1, policy_threads=POLICY_THREADS, blas_threads=1,"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 359 | contains "with open(root / 'admin/environment.json', 'xb') as f:"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 430 | contains "result['peak_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 413 | contains "result['seed_peaks'] = progress.peaks"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 4 | contains "exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 407 | contains "result['flags_log'] = [list(map(str, x)) for x in flags31.LOG]"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 408 | contains "result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 410 | contains "result['seal_log'] = [list(map(str, x)) for x in seal37.LOG]"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 27 | contains "["20261006", "sealed"], ["20261006", "compare equal"], ["20261007", "sealed"], ["20261007", "compare equal"], ["20261008", "sealed"], ["20261008", "compare equal"]"
C53 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_03_run01.txt | 43 | contains "RESULT: PASS"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C55 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl248_core.py | 50 | contains "act = np.isfinite(score) & (np.asarray(score) > tau)"
C57 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4
C58 | line | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 30 | contains "逐窗、逐动作的 FDE 都不写盘。"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 72 | contains "Apply the identical physical swap on the target and record J0_target−JR_target."
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 73 | contains "K3b R/A three-seed incoming transfer"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "Use only saved, permitted keys and scalars for cross-seed work"
C63 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "mode_ade minADE6 action_ade"
C64 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 7 | contains "K3a、K3b 的程序等 T1 跑起来再写，不挡首读。"
C65 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this."
C66 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 205 | contains "(p-o)@rot"
C67 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 187 | contains "No action violates g − B ≤ D ≤ g"
C68 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 169 | contains "Empty-pool windows are counted and reported."
C69 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 62 | contains "'max_bound_violation_mm': ('max_bound_violation_mm',)}[at[0]]"
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "disclose the deviation with these readings"
C71 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 303 | contains "T1 original input only. A04 noise and curves separated under T1-T4. No such reads here."
C72 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "verify the seed's completed T1 and passing usability result before any T3 access"
C73 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "durably commit the exclusive seed access record"
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))"
C75 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 64 | contains "Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s"
C76 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 219 | contains "prof=profiles(history,actions,targets,speeds,M)"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 3 | contains "策略训练开始之前，把这一颗除策略对照"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 16 | contains "<out>/early_seal/<seed>/: actions.jsonl, components.npz, seed.json"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 20 | contains "writes <out>/early_seal/<seed>/compare.json"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 25 | contains "Every step is in try/except: a failure is logged in LOG"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 51 | contains "ROW E7 PASS"
C83 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 28 | contains "总峰值不超过 22,372,084 KiB"
C84 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 16 | contains "读后按窗号补这一列就行，私有行不用改"
C85 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 79 | contains "x["speed"]>=0 and math.isfinite(x["speed"])"
C86 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 335 | contains "need(p['closed'] == s['projection']['closed'] and p['restricted'] == s['projection']['restricted'], 'S5 receipt')"
C87 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 103 | contains "need(len(projection['rows'])==107 and len(projection['events'])==24,'scope')"
C88 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 2 | contains "S5_PROJECTION.json bytes 18890 sha256 25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471 lines 1"
C89 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\receipt_p01.py | 943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa
C90 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01.py | ff2e0fef9dfa33c5ca168c6acd8ee974248fcf1bf852c48c204bb0d8791d2ac6
C91 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C92 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "Exhaust established label-free checks first."
C93 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "写明 10a 只剩 t1_site.py 165、181–185 行没走过"
C94 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 2 | contains "CHK_FILE 9500304855db007f4a517346cec06437e8aa8dda6f20b3a4e62fcff7093497da"
C95 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C96 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 5 | contains "t1_site's module-level bound_bytes is wrapped so that the locator file is never opened"
C97 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 5 | contains "正式起跑前的 --dry 必须算出同一个摘要，不同就停。"
C98 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "DRY rc=0 seconds=2"
C99 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C100 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22]"
C101 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 13 | contains "三件有一件不符就停下报我。都过了，出放行件定稿候选，只留〔批〕的空格"
C102 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL01_20261224.md | fa976e1f8c9ac97987576e6c1a472cf187f5a3f9de06c180c1e8cefb93d8f036
C103 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 6 | contains "N6_projection  the signed inner product <rhat, v_k> of N6's chosen fit in the window's outer fold, taken before the"
C104 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 9 | contains "N6_threshold   that outer fold's N6 threshold tau;"
C105 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 122 | contains "row[VIEW].update(zip(FIELDS, x if x is not None else (None,) * len(FIELDS)))"
C106 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 29 | contains "On any exception or mismatch all four fields are None for every row of that seed"
C107 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 8 | contains "COUNT final 20261006 rows=5858 empty_menu=2611 N6_projection:value=3247 N6_projection:none=2611"
C108 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 15 | contains "WIN_LOG 20261006 F0-29 written 3247"
C109 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 36 | contains "N6 的带符号投影，取过门槛之前的值，连同该折的门槛。"
C110 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 3 | contains "agreed by the owner at 20:50"
C111 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 41 | contains "FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')"
C112 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 13 | contains "COUNT early_seal 20261008 rows=5858 empty_menu=2611 N6_projection:value=3247"
C113 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 11 | contains "5,858 窗走完，顺序和折号摘要与配置相同；包外打开的文件只有这三份"
C114 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10b_01.py | bec6e49b31a6085487d262f140b585f8ce7b1ba012a7263161d3d89e2ea43274
C115 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 35 | contains "CHK10B_RESULT PASS probes True base True mustfail 2 of 2 guard_outside True locator_opens 3"
C116 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 18 | contains "equals_cfg True"
C117 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 19 | contains "equals_cfg True"
C118 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 26 | contains "BASE outside_set_equals_locator_roster_cache True"
C119 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 27 | contains "BASE opens_under_truth_root 0"
C120 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 12 | contains "从 r08 受限件里数每颗四栏逐窗量的非空行数和空行数，只报个数。"
C121 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\count2c_01.py | 51d35400b6c67017b6abc09b271e3751a1c3f689a50a3b9ad9a5cc02eadc3606
C122 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 7 | contains "SELFTEST PASS"
C123 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL02_20261224.md | 5291beab82e2e4ae12981b17c49ca63911fdb940d52e30dac53d0467cdaef299
C125 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 16 | contains "出走查表、证据清单、放行件定稿，填〔批〕各格，过闸。"
C126 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"
C127 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 12 | contains "确认正式空跑会不会走到它；走不到，就用包外小程序在真实无标签输入上对 5,858 窗逐窗核同一个条件"
C128 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\chk82_01.py | 2699a2c9950ddc4014e99225a18bfc5add83f636350f0fb0684ad4a1b925222e
C129 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 82 | contains "context coverage"
C130 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"
C131 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"
C132 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 104 | contains "production counts"
C133 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\chk82b_01.py | dafc22b81a1e1c1effadd0ff956982efcdaae81345821cd126c817d78f900fbd
C134 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"
C135 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 29 | contains "BIND returned windows 5858 actions 3299254 seeds [20261006, 20261007, 20261008]"
C136 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"
C137 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 6 | contains "第 13 条现在算，不碰标签。"
C138 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\chk13_01.py | 44f580436a312b7fcc52f1fc973c5bb616562fdede16c6e6be09a22e93cf80cb
C139 | sha | T5\cl1329_keyan11\REPORT_GRANK_BOUND_20261224.md | 0484b56d4a6ec527e1e58842fa50be033c93a69d98fafed6b4095054079d79f3
C140 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 11 | contains "A_BOUND rows_max 539712 = 65536 + 64*31* 239"
C141 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 15 | contains "资格回执已核：文件在，窗数 5858（241 记录 #11465）。"
C142 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 43 | contains "第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数"
C143 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 4 | contains "批准 NDPNet WOMD 这一次首读的限定例外：S5 正控照登记口径未通过"
C144 | sha | T5\cl1329_keyan11\CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md | 440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915
C145 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 17 | contains "正式空跑一次：摘要须是 aad37f41…，其余各项与放行件相同；再只读核 MTR 各进程不在这 8 个核上。"
N01 | nocode | 分级说明，不断言代码
```
