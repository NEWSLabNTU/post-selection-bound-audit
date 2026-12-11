# 终审：派发 CL958 r2 的交付（审查工具 v6）

级别 1 - 判错的代价是启用一个会挡住正常取号、或给冻结类文本加上大量无效旗标的工具，或放过一个没做到的性质；恢复途径是 v5 原样在位，v6 未启用。
Action: none
写于 2026-12-05 12:20，会话「防错架构」。交付报告 [C01]，执行方为新开的 Codex 会话。

## 0 结论

- 交付按派发做到了 A1 至 A7：v5 与语料一字节未动；A1 两版结果相同；真实文本上的五个应失败点都被拦下；我另写的 18 个用例全部符合预期；范围外文件两版判定相同 [C11][C12]。[N01]
- 不能照原样启用，有一处必须改：取号脚本在 T5 根目录建锁文件、用完再删，而审查会话所用的设备端 shell 不能删文件，删锁失败后锁留在根目录，此后每次取号都报“正在分配”（实测 [C02]）。[N01]
- 另有一处是我写规格的缺口：P3 与 P11 只按字词触发，又没有可用的说明标签。A3 的 26 条归属旗标里，标题、将来时“由负责人裁定”、否定句“负责人没有裁定”、勘误里引述旧错占了多数；我自己的派发 r2 在 v6 下多出 15 条旗标，大多是描述规则的句子 [C03]。[N01]

## 1 核对表（项目｜来源｜结果）

- 交付报告摘要｜报告文件 [C01]｜与执行方所报一致，回执 PASS。
- v5 与另三个工具未改｜各文件摘要 [C04][C05][C06]｜相同；11:00 以后这些目录与语料目录无新增或改动的文件（设备端 find，已核）。
- 语料未改｜r3 [C07]、CL949 派发 [C08]｜相同。
- 验收计划首跑前记下、此后未改｜计划摘要 [C09]｜与停点报告记的首跑前摘要相同。
- A1｜v6 一轮输出 [C10]｜29 个 ok、0 个不符，退出 0；输出抬头为 commit_gate v6（已核）。四个原拒用例多出 P10 旗标，退出码不变。
- A2、A6｜执行方记录｜我用自己的用例独立复做：lower 0.111 拒、0.110 过；“零”拒、−0.019 过；upper 1.780 拒、1.781 过；转述式归属拒、逐字引语过、引语不在原行拒；M2 期望句挂 sha 拒、挂 plan 过；应失败句只挂 nocode 拒；launch 不做 M2 [C11]。
- 范围外不变｜我自己的三份文件 [C12]｜提案、回放结果、补充 02 两版旗标相同。
- 代码通读｜review_rules.py 全文、commit_gate 相对 v5 的差异、gate_all.py、new_folder.py、mutation_probe.py、probe_example.py｜舍入方向、“零”按精确零、归属逐段比对、M2 只对 run、approve、release、冻结件回执写在冻结目录之外，均照性质实现。声明核对通过后才登记供句子级判定用。
- 取号脚本｜第 45 行删锁 [C13]｜设备端实测失败，锁留下 [C02]。
- A3 负担｜逐句处置表 [C14]｜48 项中 22 项标为需改写；我逐条看了，真正把转述写成负责人裁定的约 5 条，其余是标题、将来时、否定句、引述旧错（判断，按处置表原句）。

## 2 要改的（启用前）

1. 必改：取号不建需要删除的锁。例如直接以建目标文件夹本身作为排他动作，建成后再复核编号仍是最大的那个。必须失败的情形：在不能删除的目录里连续取号两次，第二次仍成功且编号递增。[N01]
2. 建议改（我的规格缺口，由负责人定）：P3 跳过 Markdown 标题行，以及“由、待、请、须”引出的将来或请求、“没有、未”否定的负责人句；P11 的“须挂 plan 或 output”这一项允许一条回执逐条打印的说明标签，P11 里“写明、规定、列出须挂管辖原文行”与 P10 保持不许豁免，CL949 两处照样拦下。必须失败的情形：A2、A6 的五个点照样被拒；A3 重跑后报告新旧旗标数。[N01]
3. 两处次要，各一行：统一入口跑访问块检查时，接受同一任务里仍有效的其他文件一并合查；提交检查遇到声明字段里出现反斜杠加引号时报警（我本会话三次犯这一错）。[N01]

## 3 我的错

P8 规格没有写明设备端不能删除文件；P3、P11 规格按字词触发，没有在语料上试过负担就写进派发。[N01]

## 4 没读与未核

没读执行方的会话调用底单全文与 A3 各语料的原始回执，A3 的判断按处置表原句；执行方在沙箱外两次运行的平台核准为执行方读数。受保护名字的自测文件我没有打开，也没有在我的复做里使用。[N01]

```claims
C01 | sha | T5\cl958_reviewer_tools_v6\REPORT_CL958.md | c7fd16acd09ab8e95b624d2a6b1b8a6c7bc0e0e2b94f05e6a01dcc6935fa2575
C02 | output | T5\cl960_gate_cl958_v6\NEW_FOLDER_DEVICE_TEST.txt | regex ^P8: allocation in progress$ | exactly 1
C03 | output | T5\cl960_gate_cl958_v6\RESULTS_INDEPENDENT_OWN_FILES.txt | regex new v6 flags=15$ | exactly 1
C04 | sha | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C05 | sha | T5\cl801_reviewer_tools_v5\selftest\run_selftest.sh | 8988cd438a71552b04f7c0563e352eebea1e77510f886c3e47910a72d84adfba
C06 | sha | T5\cl836_reviewer_superseded_check\superseded_check.py | b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec
C07 | sha | T5\cl908_keyan2_womd_addendum05_candidate_r3\WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE_r3.md | 3087d01e943f7f8071d51feddbc487565277abd29fe58ec5c06114e7d16a8c98
C08 | sha | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f
C09 | sha | T5\cl958_reviewer_tools_v6\ACCEPTANCE_PLAN.md | 5e0a971a18a28eda3ce1375986513cd234053db2bcb33ffac97f5b56cca67606
C10 | output | T5\cl958_reviewer_tools_v6\work\a1\bash_v6.out | regex ^ok  | exactly 29
C11 | output | T5\cl960_gate_cl958_v6\RESULTS_INDEPENDENT_M1_M2.txt | regex ^mismatches: 0$ | exactly 1
C12 | output | T5\cl960_gate_cl958_v6\RESULTS_INDEPENDENT_OWN_FILES.txt | regex new v6 flags=0$ | exactly 3
C13 | line | T5\cl958_reviewer_tools_v6\new_folder.py | 45 | contains "lock.unlink()"
C14 | output | T5\cl958_reviewer_tools_v6\records\a3_dispositions.tsv | regex \t改写\t | exactly 22
N01 | nocode | 终审结论、核对结果与修改建议的说明；涉及代码的事实另有 C 声明
```
