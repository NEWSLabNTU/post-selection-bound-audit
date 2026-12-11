# 补充 03（派发 CL958 r2）：v6 修订一轮（取号锁、P3、P11）

级别 1 - 写错的代价是修订后的工具漏拦已知错误或仍挡住正常取号；恢复途径是修订版放在新子目录，原 v6 与现行 v5 都不动，修订版交付后由审查方复核。
Action: run commit_gate.py [C14]
写于 2026-12-05 12:23，会话「防错架构」。接收会话：交付 `T5\cl958_reviewer_tools_v6\REPORT_CL958.md` 的那个 Codex 会话 [C15]。

## 0 依据与审查方的错

- 负责人原话：“可以改。”[C02]（裁定记录 [C16]）。所改的是终审记录 [C01] 第 2 节第 2 条（P3、P11）。第 1 条取号锁是明显的低级缺陷，审查方一并要求修。第 3 条两处次要这次不做。[N01]
- 审查方的错：r2 的 P8 没写明设备端不能删除文件；P3、P11 按字词触发、没有说明标签，是规格的缺口，不是实现的错。[N01]

## 1 交付形式

已交付的文件一字节不改。修订版完整放进新子目录 `T5\cl958_reviewer_tools_v6\r2\`（提交检查、规则模块、统一入口、取号、探针、README），原目录里的 v6 留作对照。[N01]

## 2 要改的性质

- F1 取号。不再建任何事后需要删除的文件；排他由建目标文件夹这一步完成，建成后复核编号；只取号的模式只打印号码，这一点不变；P8 的其余性质不变。审查方在设备端实测的旧版失败见 [C04][C05]。[N01]
- F2 P3。跳过 Markdown 标题行；“负责人”前面紧挨着“由、待、请、须”的句子，以及“负责人”后面跟着“没有、未”的句子，不触发 P3。其余照旧。[N01]
- F3 P11。新增说明标签 `Nnn | nonacceptance | <理由>`，理由非空，回执逐条打印。它满足 P11 的“须挂 plan 或 output”这一项，此外什么都不满足：不满足 P10，不满足 P11 里“写明、规定、列出须挂管辖原文行”那一项，也不满足别的检查。[N01]

## 3 验收（A1 至 A7 照原判据重跑；另加 B1 至 B4；测试只做这些）

- B1：在 v6 目录里造的合成根目录上，让删除调用一律报错，然后连续取号两次。两次都成功且编号递增，根目录里除新建的文件夹外没有新增条目。应失败的情形：任一次报“正在分配”，或根目录留下额外条目。[N01]
- B2：A3 语料重跑，逐份、逐规则报告新旧旗标数。不再触发 P3 的：处置表里两处“## 负责人原话”[C06]、三处“由负责人裁定”[C07]、一处“负责人没有裁定”[C08]。仍须触发 P3 的：r3 第 72 行的转述 [C09]，以及“负责人随后决定论文英文句子待定”[C10]。[N01]
- B3：CL949 复制件第 41 行改挂 nonacceptance 后仍被 P10 拒绝 [C11]；第 42 行改挂 nonacceptance 后仍因“写明”缺管辖原文行被拒 [C12]；一句只描述规则、含“应失败”的句子挂 nonacceptance 后通过。[N01]
- B4（描述，不设通过线）：用修订版跑审查方派发 r2 的复制件，报告新增旗标数；终审时原 v6 多出 15 条 [C13]。[N01]

## 4 不变的

派发 r2 第 3 节的约束、补充 01 与 02 的例外照旧；r2 第 7 节停下问的情形照旧。A2、A6 的应失败点在修订版上照样要被拒，做不到就停下问，不放宽。[N01]

## 5 交付

`r2\` 子目录、修订说明（逐文件差异与理由）、验收计划（首跑前记下摘要）、报告 REPORT_CL958_R2.md。报告带声明块，过现行 v5 提交检查。交付后停下，不启用。[N01]

```access
READ   | pc | T5\cl958_reviewer_tools_v6
READ   | pc | T5\cl960_gate_cl958_v6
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
WRITE  | pc | T5\cl958_reviewer_tools_v6\r2
RUN    | pc | T5\cl801_reviewer_tools_v5\commit_gate.py
RUN    | pc | T5\cl836_reviewer_superseded_check\superseded_check.py
RUN    | pc | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py
RUN    | pc | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

```claims
C01 | sha | T5\cl960_gate_cl958_v6\GATE_CL960_CL958_V6_FINAL_REVIEW.md | 317c0a9bb66521fcc2f0d91193e44129100ba97af8252684f808b6993bc3a9dc
C02 | ruling | T5\cl960_gate_cl958_v6\RULINGS_2026-12-05_1221_v6_revision.md | 9 | contains "可以改。"
C04 | line | T5\cl958_reviewer_tools_v6\new_folder.py | 45 | contains "lock.unlink()"
C05 | output | T5\cl960_gate_cl958_v6\NEW_FOLDER_DEVICE_TEST.txt | regex ^P8: allocation in progress$ | exactly 1
C06 | output | T5\cl958_reviewer_tools_v6\records\a3_dispositions.tsv | regex ## 负责人原话 | exactly 2
C07 | output | T5\cl958_reviewer_tools_v6\records\a3_dispositions.tsv | regex 由负责人裁定 | exactly 3
C08 | output | T5\cl958_reviewer_tools_v6\records\a3_dispositions.tsv | regex 负责人没有裁定 | exactly 1
C09 | line | T5\cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md | 72 | contains "负责人已裁定不为它改读取器"
C10 | output | T5\cl958_reviewer_tools_v6\records\a3_dispositions.tsv | regex 负责人随后决定论文英文句子待定 | exactly 1
C11 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 41 | contains "等于 CL900 结果文件 [C05] 里的对应值"
C12 | line | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 42 | contains "后者是补充文本在该项下写明的应失败情形"
C13 | output | T5\cl960_gate_cl958_v6\RESULTS_INDEPENDENT_OWN_FILES.txt | regex new v6 flags=15$ | exactly 1
C14 | exec | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C15 | sha | T5\cl958_reviewer_tools_v6\REPORT_CL958.md | c7fd16acd09ab8e95b624d2a6b1b8a6c7bc0e0e2b94f05e6a01dcc6935fa2575
C16 | sha | T5\cl960_gate_cl958_v6\RULINGS_2026-12-05_1221_v6_revision.md | c2ccf4a8c5f0584b9935fb71bde7f2a0f88f871241ccd406af6712fcc70219dd
N01 | nocode | 修订范围、性质、验收情形与交付形式的说明；涉及代码的事实另有 C 声明
```
