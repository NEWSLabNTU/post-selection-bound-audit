# NDPNet T1 首读证据清单（草稿 02）

Tier 3 - 若有错，T1 读完才发现登记或论文要的某一项没有留下，而真值读取不能再来；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code。2026-12-23 11:31，台北时间。照统筹派发第四节第 3 条和第五节写 [C01]。**这是草稿，不是放行。** 本版取代草稿 01（f1245aee…）[C02] 中下面列出的各行；**没有列出的行照草稿 01 原文不变**。与走查表草稿 02 配套。

## 一　登记文件逐词过一遍（草稿 01 没做的那一项）

- **范围。** 五份：分析合同 r3 [C03]、读取修订 02 r5 [C04]、投影与符号增补 v0.10 [C05]、首读字段补充件 [C06]、补充件 4（终点误差）[C07]。先核摘要，再用脚本把含“核、确认、相同、一致、记录、保存、写、报、披露、线程”和英文 verify、confirm、check、same、equal、record、report、keep、retain、write、disclose、thread 的行全部抽出 [C08]：五份共 909 行，抽出 243 行 [C09]，我逐行读过，按下表对到证据行。
- **线程数。** 五份文件里没有一行提到线程，任何写法都没有 [C10]。所以没有“写了 8”的情形。读本代码的默认是 8 [C11][C12]；T1 原端在调用入口前把它改成 1，与 S5 相同 [C13]，并写进环境记录 [C14]。这是负责人定的“运行设置照 S5 准备” [C15]，放行件照实披露即可。
- **终点误差（草稿 01 第 20 号要查的）。** 合同 r3 没有 FDE 一项。五个字段的定义出自 AutoBot 已签的读取修订 02 第 1 节，补充件 4 照搬给 MTR [C07]，NDPNet 由派发第五节加上 [C01]；“登记补充由主线总表写，负责人签” [C16]。逐窗、逐动作的 FDE 按补充件 4 不写盘 [C17]。
- **新查出、草稿 01 没有的：** 合同的跨颗迁移（K3a、K3b）不在读的时候算，见下面第 23 号。其余各条都已有对应的行。

## 二　改过的行

| 号 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态 |
|---|---|---|---|---|---|
| 1 | 主表 32 行 | 原端日志的 primary 记录，全文入日志 [C18] | 写入后一直在 | accept30，收件时 | 本次运行会留下。**补做已演示**：三颗已写盘而合并或主表失败时，t1_rejoin2.py [C19] 只用盘上三颗补做，自造数据上产物与原次逐字节相同 [C20] |
| 2 | 补充表 | 原端日志的 supplement 记录 [C21] | 同上 | accept30 | 本次运行会留下。外层出错时读本先收下主表再停 [C22][C23]，外层错误的类型只在内存 [C24]，**拿不到**（同草稿 01） |
| 4、6、7、18 | 首读一次交回的字段：sumx2 清单、丙节 19 项、终点误差五项 | 导出程序 ndpx2.py [C25] | — | 自造数据上收 1 次、拒 11 次 [C26] | **已写好并验收**。主表各值另由日志 primary 记录核到全精度；逐窗标志不出受限端 |
| 13 | 策略对照的训练配置 | seed.json 的 controls.training | 写盘后一直在 | 导出程序 | 本次运行会留下；线程 1，与 S5 相同（第一节） |
| 14 | cfg、pin、会话 | 日志 begin 记录；admin/environment.json [C14] | 写入后一直在 | 统筹核收 | **由原端在启动时记下**（已写进原端代码） |
| 15 | 数值环境 | admin/environment.json：解释器及其摘要、numpy、torch、各线程数、内存上限 [C14][C27] | 同上 | 统筹核收 | 同上 |
| 16 | 用时、CPU、内存峰值 | 子进程 result.json 的 peak_bytes [C28]；外层 exit.json 的起止时刻、用时、峰值、CPU [C29] | 同上 | 估时核对 | 同上 |
| 17 | 标志缺失的原因 | result.json 的 flags_log [C30]；终点误差出错的原因 fde_log [C31] | 同上 | — | 同上（草稿 01 写“拿不到”，现由原端记下） |
| 20 | 终点误差 | 五项聚合，写在 restricted/endpoint_aggregates/ 下（入口第 4 版的 fde33 [C32]） | 写盘后一直在 | 导出程序 | 本次运行会留下聚合值；逐窗 FDE 设计上不写盘 [C17] |
| 22 | 原端确认 | 日志 accepted-<颗> 记录，含该颗私有文件的摘要 [C33] | 写入后一直在 | 原端 | 本次运行会留下；原端代码已核 [C34] |

## 三　逐词那一遍新加的行

| 号 | 谁要 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态 |
|---|---|---|---|---|---|---|
| 23 | 合同 K3a、K3b 跨颗迁移 [C35][C36]；跨颗只用已存的键和标量，不再读真值 [C37] | 每颗每窗的动作键和每个动作的 ADE | 私有 actions.jsonl，字段核对含 actions、action_ade [C38] | 写盘后一直在 | 受限端，事后 | 本次运行会留下所需输入；合并一步不算这一项 [C39]。自造数据上两颗同窗的动作键相同 [C40]。**计算程序还没写**。并列时要用进入对象的 ID，行里只有下标，ID 从无标签的名册取。241 受限目录的 actions.jsonl 在算完之前不能删 |
| 24 | 增补：坐标系由各站的放行件确认 [C41] | 放行件里的一句 | 读本用 (p−o)@rot 换到目标坐标 [C42] | 首读前 | 统筹 | **须由放行件写明**，与真值无关 |
| 25 | 增补：界 g−B ≤ D ≤ g 不被违反；空池窗计数并报告 [C43][C44] | 合并投影的站点均值 max_bound_violation_mm 与 donor 项 | projection_sign_joint 第 62 行 [C45] | 写盘后一直在 | t1_judge_r2 与导出 | 本次运行会留下（joint.json 的 extension.projection） |
| 26 | 合同 T1 行：随读数披露偏离 A04 的次序 [C46] | joint.json 的 scope 字段 | main.py 第 303 行 [C47] | 写盘后一直在 | 主线总表 | 本次运行会留下 scope；披露句由主线写 |
| 27 | 合同 T3 行：T3 之前核该颗 T1 已完成、可用性门槛已过 [C48] | 日志 closed-<颗>；seed.json 的 gate | 原端日志；读本 scoring | 写入后一直在 | T3 放行时 | 本次运行会留下 |
| 28 | 读取修订 02 r5 第 1.6 节：第一次查真值之前先落盘独占访问记录，失败也算占用 [C49] | 日志 reserve-<颗> | 原端在建真值来源之前提交 [C50] | 写入后一直在 | 原端 | 本次运行会留下。某颗在花费之前停下，没有该颗的 reserve 记录，不算用过；尝试号第一次启动即用掉 [C51] |
| 29 | 合同 E10：按速度、加速度分层的 CV 与 Top-1 带符号残差，1、2、3 秒 [C52] | seed.json 的 profiles | main.profiles：速度三档 × 加速度三档，第 10、20、30 帧 [C53][C54][C55] | 写盘后一直在 | 导出程序 | 本次运行会留下 |

**读完就拿不到的（更新）：** 第 2 号的外层错误类型，第 19、20（逐窗 FDE，设计如此）、21 号。草稿 01 的第 15、16、17 号现由原端在启动时记下。

**这一版还没做的：** 第 23 号的计算程序；241 全链走一遍的结果，写进走查表草稿 02。

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | fac015c031ce7d783d1a0f76c1c7dbdfde7067b36fa42f1cf59dc929e797d4c1
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | f1245aee1f73dbd26fba9089e3d434151d1f5f9da878b318e4eae149beeb9a72
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C05 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C06 | sha | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac
C07 | sha | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
C08 | sha | T5\cl1329_keyan11\ndp_t1\r4\regwords\reg_words_01.py | 05c6db3cd909f37ab177e6a944a04008b698c7a86ca86a7fa32297ec5b80e0a3
C09 | line | T5\cl1329_keyan11\ndp_t1\r4\regwords\reg_words_01_run01.txt | 1 | contains "78 hit lines"
C10 | line | T5\cl1329_keyan11\ndp_t1\r4\regwords\thread_count_01_run01.txt | 6 | contains "TOTAL thread_lines=0"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 297 | contains "cfg = core.Config(budgets=(1, 2, 3), threads=1) if short else core.Config()"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 336 | contains "device='cpu', threads=8,"
C13 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 237 | contains "policies.core.Config = functools.partial(policies.core.Config, threads=1)"
C14 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 314 | contains "with open(root / 'admin/environment.json', 'xb') as f:"
C15 | line | T5\cl1329_keyan11\ORDER_OWNER_R7_ACCEPT_TABLES29_20261223.md | 11 | contains "运行设置照 S5 准备"
C16 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 58 | contains "登记补充由主线总表写，负责人签。"
C17 | line | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 30 | contains "逐窗、逐动作的 FDE 都不写盘。"
C18 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 332 | contains "self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))"
C19 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154
C20 | line | T5\cl1329_keyan11\ndp_t1\r4\test_rejoin_03_run01.txt | 15 | contains "RESULT: PASS"
C21 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 339 | contains "self.journal.commit('supplement', dict(tsv=text))"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receive30.py | 32 | contains "need(primary('T1', pin, model, passing, rows) is True)"
C23 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receive30.py | 33 | contains "raise ValueError('NDPNet supplement unavailable after primary acceptance')"
C24 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 426 | contains "receive.side21_error=type(error).__name__"
C25 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx2.py | 32eb94303b49fc8b0c983c26f7261e09b2f0ea8007e8decbcefdd9f4e5b51fd9
C26 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_02_run01.txt | 29 | contains "RESULT: PASS"
C27 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 260 | contains "torch_threads=1, interop_threads=1, policy_threads=1, blas_threads=1,"
C28 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 379 | contains "result['peak_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024"
C29 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_outer.py | 4 | contains "exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU"
C30 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 361 | contains "result['flags_log'] = [list(map(str, x)) for x in flags31.LOG]"
C31 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_run.py | 362 | contains "result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]"
C32 | sha | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4
C33 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C34 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 72 | contains "Apply the identical physical swap on the target and record J0_target−JR_target."
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 73 | contains "K3b R/A three-seed incoming transfer"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "Use only saved, permitted keys and scalars for cross-seed work"
C38 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "id index fold slots outside winner U32 lexical actions top1 mode_ade minADE6 action_ade abstain"
C39 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 289 | contains "def joint(name,products,parts):"
C40 | line | T5\cl1329_keyan11\ndp_t1\r4\regwords\row_keys_01_run01.txt | 7 | contains "same action keys True same slots True same outside True"
C41 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 66 | contains "Each site's release record confirms this."
C42 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 205 | contains "(p-o)@rot"
C43 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 187 | contains "No action violates g − B ≤ D ≤ g"
C44 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 169 | contains "Empty-pool windows are counted and reported."
C45 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_sign_joint.py | 62 | contains "'max_bound_violation_mm': ('max_bound_violation_mm',)}[at[0]]"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "disclose the deviation with these readings"
C47 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 303 | contains "T1 original input only. A04 noise and curves separated under T1-T4. No such reads here."
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "verify the seed's completed T1 and passing usability result before any T3 access"
C49 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "durably commit the exclusive seed access record"
C50 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))"
C51 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_site.py | 14 | contains "is spent by its first start: the root, journal and output folder are created once and never reused."
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 64 | contains "Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s"
C53 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 219 | contains "prof=profiles(history,actions,targets,speeds,M)"
C54 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 170 | contains "(t==i)&(a==k)) for i in range(3) for k in range(3)]"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 174 | contains "for ti in (9,19,29):"
N01 | nocode | 定级理由：真值读取不能重做；本件只是清单草稿，首读批准之前都能改
```
