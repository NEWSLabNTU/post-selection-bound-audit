# 补充 04（派发 CL958 r2）：P2 改为按数检查

级别 1 - 写错的代价是冻结类文本里没有出处的数仍能通过检查；恢复途径是修订版放在新子目录，r2、原 v6 与现行 v5 都不动，修订版交付后由审查方复核。
Action: run commit_gate.py [C11]
写于 2026-12-05 12:54，会话「防错架构」。接收会话：交付 `T5\cl958_reviewer_tools_v6\r2\REPORT_CL958_R2.md` 的那个 Codex 会话 [C01]。

## 0 依据与审查方的错

- 负责人原话：“请出补充：范围内句子里每个触发的数都须对上该句某条 value 声明的写出值，或由 nonvalue 点名豁免。”[C02] 以及“只改这一处；你加用例复核后再来请启用。”[C03]
- 统筹在 r2 上重现：一句里只绑下端，错的上端 1.780 与无出处的 0.95 都能通过 [C04][C05]；审查方原样复现，两份回执都是 PASS [C06][C07]。[N01]
- 审查方的错：CL958 的 P2 写成按句触发；r2 规则模块里，句中挂了任一条 value 声明或任一条 nonvalue 说明，整句的数字检查就算通过 [C08][C09]，之后只核每条声明的写出值在句中出现 [C10]。我复核时的用例每句只有一个数，没有覆盖到。[N01]

## 1 交付形式

r2 与原 v6 已交付的文件一字节不改。修订版完整放进新子目录 `T5\cl958_reviewer_tools_v6\r3\`，以 r2 为底，只改本件这一处及其直接需要的说明。[N01]

## 2 要改的性质（只此一处）

- F4 按数检查。范围内文件里，逐句找出所有触发的数：去掉豁免写法之后含小数点或百分号的数，以及每一处“为零、等于零、是零”（记作“零”）。每个触发的数，须等于该句所挂某条 value 声明的写出值（按正文写法比较，负号与全角百分号先统一），或在该句所挂某条 nonvalue 说明里被点名。[N01]
- nonvalue 的写法改为四段：`Nnn | nonvalue | <被豁免的数，照正文写法，逗号分隔> | <理由>`，两段都不能空。点名的数须在所挂的句子里出现，点了句中没有的数即拒绝；只有三段的旧写法即拒绝。[N01]
- 其余检查一律不变：value 声明的比对方向与写出值须在句中出现、P3、P4、P5、M2、M4。[N01]

## 3 验收（A1 至 A7、B1 至 B4 照原判据重跑；另加 C1 至 C3；测试只做这些）

- C1 用例：统筹的 u8、u9 复制件，修订版须拒绝（u8 的上端没有声明；u9 的上端与 0.95 都没有出处）。应通过：u8 加一条上端 value 声明，写出值 1.781、方向 upper、源值取原报告第 29 行 [C12]；u9 在此基础上再用 nonvalue 点名 0.95。应失败：上端声明写 1.780（向内取整）；nonvalue 点名 0.96 而句中是 0.95；旧的三段 nonvalue；同一句两个数只给一条 value、另一个数既无声明也无点名。“为零”用 nonvalue 点名“零”时通过。[N01]
- C2：A3 语料重跑，逐份报告 P2 旗标的新旧数（描述，不设通过线）。[N01]
- C3：r2 已有用例中用了旧三段 nonvalue 的，列出并改成四段写法后再跑，改动逐条列入报告，不改判据。[N01]

## 4 不变的

派发 r2 第 3 节的约束、补充 01 至 03 的例外与规定照旧；r2 第 7 节停下问的情形照旧。A2、A6 的应失败点照样要被拒，做不到就停下问。[N01]

## 5 交付

`r3\` 子目录、修订说明（逐文件差异与理由）、验收计划（首跑前记下摘要）、报告 REPORT_CL958_R3.md，带声明块，过现行 v5 提交检查。交付后停下，不启用。[N01]

```access
READ   | pc | T5\cl958_reviewer_tools_v6
READ   | pc | T5\cl960_gate_cl958_v6
READ   | pc | T5\cl961_keyan2_v6_r2_probe
READ   | pc | T5\cl958_dispatch_reviewer_tools_v6
READ   | pc | T5\cl801_reviewer_tools_v5
READ   | pc | T5\cl836_reviewer_superseded_check
READ   | pc | T5\cl834_reviewer_dispatch_conflict_check
READ   | pc | T5\cl908_keyan2_womd_addendum05_candidate_r3
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze
READ   | pc | T5\cl910_keyan2_known_defect_addendum05_receipt
READ   | pc | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md
READ   | pc | T5\cl940_keyan2_heldout_v1_1_candidates_r11
READ   | pc | T5\cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md
READ   | pc | T5\cl943_keyan2_heldout_v1_1_freeze\RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md
READ   | pc | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md
WRITE  | pc | T5\cl958_reviewer_tools_v6\r3
RUN    | pc | T5\cl801_reviewer_tools_v5\commit_gate.py
RUN    | pc | T5\cl836_reviewer_superseded_check\superseded_check.py
RUN    | pc | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py
RUN    | pc | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

```claims
C01 | sha | T5\cl958_reviewer_tools_v6\r2\REPORT_CL958_R2.md | 5670f332b53c5a9d547cf9ffd46c65e66a93911b60511d2c576bf2500307d9e4
C02 | ruling | T5\cl960_gate_cl958_v6\RULINGS_2026-12-05_1251_v6_r2_number_coverage.md | 13 | contains "范围内句子里每个触发的数都须对上该句某条 value 声明的写出值，或由 nonvalue 点名豁免。"
C03 | ruling | T5\cl960_gate_cl958_v6\RULINGS_2026-12-05_1251_v6_r2_number_coverage.md | 14 | contains "只改这一处；你加用例复核后再来请启用。"
C04 | sha | T5\cl961_keyan2_v6_r2_probe\u8.md | 9f9f365a65a1819d83d28b3f8de4df24905b6736d13938cdf366b325d7de62b3
C05 | sha | T5\cl961_keyan2_v6_r2_probe\u9.md | d21f85764ecf4a2667a6c606b61bc72cc758887eeddc5e45a1144419581dcfe6
C06 | output | T5\cl960_gate_cl958_v6\probe_u8u9\CLAIMS_u8.txt | regex ^RESULT: PASS$ | exactly 1
C07 | output | T5\cl960_gate_cl958_v6\probe_u8u9\CLAIMS_u9.txt | regex ^RESULT: PASS$ | exactly 1
C08 | line | T5\cl958_reviewer_tools_v6\r2\review_rules.py | 148 | contains "if (re.search("
C09 | line | T5\cl958_reviewer_tools_v6\r2\review_rules.py | 149 | contains "tags or any(self.claims.get(t, ("",""))[1] == "nonvalue" for t in nt)"
C10 | line | T5\cl958_reviewer_tools_v6\r2\review_rules.py | 155 | contains "literal.replace("−", "-") in tokens"
C11 | exec | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C12 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "1.78063847"
N01 | nocode | 修订范围、性质、验收情形与交付形式的说明；涉及代码的事实另有 C 声明
```
