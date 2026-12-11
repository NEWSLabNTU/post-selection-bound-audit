# CL804 结果登记表交付报告 r2

Tier 1 - 登记或表述错误可从已交付的输入清单和原始结果重新核对。
Action: read-only

**1. A 段通过。B 段完成本批登记和有效行制表，全表校验有问题行。** 合成检查 40/40 项符合计划。收件 10 个会话，登记 250 行。两份表各收录 134 个单元格。唯一的问题类别为 duplicate_current，共 75 行、9 组；两份表均排除了这些行。[C08][C09][C10][C12][C14]

**2. 收件和问题归属。** 表中为提交行数及其中的冲突行数。会话来源与具体行号在 PROBLEMS.md，九组的组合键和成员在 records/delivery_check_r2.json。[C09][C14][C19]

| 会话 | 文件 | 登记行 | 冲突行 |
| --- | --- | ---: | ---: |
| CL667与NDPNet核查 | NOTES.md | 0 | 0 |
| CL683 模态身份与装批评估 | RESULT_SOURCES.csv、NOTES.md | 3 | 0 |
| CL685 design R8 handoff | RESULT_SOURCES.csv、NOTES.md | 8 | 0 |
| CL715 装批检查 | RESULT_SOURCES.csv、NOTES.md | 195 | 71 |
| CL720 pre-send review | NOTES.md | 0 | 0 |
| CL765 M_Y terminal originals handoff | RESULT_SOURCES.csv、NOTES.md | 4 | 0 |
| Planted signal design review(2) | RESULT_SOURCES.csv、NOTES.md | 23 | 4 |
| Wayformer装批修订审查 | NOTES.md | 0 | 0 |
| 审查CL726 | NOTES.md | 0 | 0 |
| 审查CL739 | RESULT_SOURCES.csv、NOTES.md | 17 | 0 |

**3. 逐行核验。** 209 行标为 current，41 行标为 superseded。按 P6，用记号（缺记号时取中文白话名）、模型、数据集、划分与种子检查重复。验证入口退出 1，原始诊断的 75 个行号与问题清单相符。定位或源摘要问题为零。完整登记表保留原状态、读出的原文和问题标记，历史行不进表。冲突行需要来源会话澄清量的身份或提交修订输入。[C10][C11][C12][C14][C18][C19][C29]

**4. 采用的表。** 使用 tables_r2 下的中文表与英文表。独立检查按单元格行号、列头与表内位置复核：中文 134 格、英文 134 格，原文差异、量名差异和遗漏行号均为零。每份表采用源文件中给出的文本和汇总。第一版范围是 AutoBot、nuPlan、dev。[C14][C18][C20][C21][C30]

**5. 输入身份。** B 段涉及 17 个引用源文件。来源目录文件与这些源文件合计 70 个，前后逐项摘要差异为 0。渲染修订前后又对照了同一批输入及登记表。源文件、登记表和修订版计划的身份见保存的快照。[C09][C11][C17][C23][C24][C32]

## 第 0 步和修订记录

**6.** 使用与原派工回执绑定的派工和第 1 步 r2。原验收计划因第 20 行缺少引用被退回。按负责人本次授权另存修订版，差异为新增的五个 ASCII 字节 [C01]（此处方括号内文字指原派工标签）。逆向移除该标签可按字节还原首版。首版与拒绝回执的摘要核对相符。修订版提交检查通过，首次测试前保存了计划与执行文件的摘要，测试后摘要相符。[C01][C02][C03][C04][C05][C06][C07][C29][C30][C31]

**7.** 首次渲染在同一记号下沿用了第一个来源行的白话名，导致两种语言各有 19 个单元格量名与该行提交的文字有别。保存原始诊断、原表和差异文件，另存渲染入口。修订使两个语言的量名和单位共同决定排版行；P6 仍在排版前按原键排除冲突。使用原验收脚本在新合成目录回放成功，随后复核修订版纸面文字与行号。旧 tables 目录作为首轮证据保留。[C13][C14][C15][C16][C17][C27]

后续批次可在 out 下选择同一个新目录，依次运行 build_register.py、validate_register.py 和 make_tables_r2.py，各传入同一个 --output 路径。保留输入前后快照与验证输出。负责人本次授权允许仅涉引用标签、措辞或格式的退回另存修订版、记入交付后继续；需要更改判据、容差或输入时停下报告。[C25][C26][C27][C28][C29]

## 前提文件、产物与调用范围

| 角色 | 文件与用途 | 支撑 |
| --- | --- | --- |
| 前提 | 原派工与回执，第 1 步说明，原计划与拒绝回执，r2 计划和回执，plan_revision.json | 1、6 |
| 前提 | A_before.json、A_first.txt、A_after.json、A_render_r2.txt | 1、6、7 |
| 前提 | B_admission.json、B_counts.json、B_run.json、B_before.json、B_after.json、B_validate_register.txt，以及快照列出的来源文件和原始数值文件 | 1、2、3、5 |
| 前提 | 登记表、问题清单、首轮和修订表、两次 delivery_check 记录、renderer.diff、render_before.json 和 render_after.json | 1、3、4、5、7 |
| 工具 | 三个生产入口、合成测试、快照与复核脚本、phase_b.py、v5 提交检查；工具调用原文与生成关系见 records/tool_scope_r2.json | 1–7 |
| 背景与未读 | NOTES 的范围说明用于识别本批材料。未沿注册和把关引用打开其他研究材料。受保护路径不作结果输入，模拟负例的打开次数记录在 A_first.txt | 1–5 |

索引从此次会话自己的记录提取，含首次停止后续段及本次恢复段。写入集中在 CL804 的 out，包括自建样例、运行记录、程序、报告、清单和表格。未删除或移动文件，未调用子代理或服务器。未生成的正式项目为发生冲突的行对应的表格单元；排除原因已逐行交付。[C08][C12][C19][C22]

```claims
C01 | sha | T5\cl804_results_register\out\ACCEPTANCE_PLAN.md | 6f8f909af7861eeca3f132ee816d5cb81dae3e89810af4d77d8f8ba1d9200520
C02 | sha | T5\cl804_results_register\out\CLAIMS_ACCEPTANCE_PLAN.txt | 74ae71f0dabf4fafdb77a092df8791404663dd438f0c04931949e6ebb93c8f4d
C03 | sha | T5\cl804_results_register\out\records\plan_revision.json | 203b53c88e041fd4de1906864a055471a4b13f4b135b32fd20caab5d8569c108
C04 | sha | T5\cl804_results_register\out\ACCEPTANCE_PLAN_r2.md | 5459ba77f40e5b41dcac45d3ab896525f8a956342f2890ac7bacb3ab7eb72646
C05 | sha | T5\cl804_results_register\out\CLAIMS_ACCEPTANCE_PLAN_r2.txt | 80942de225e0d04bb4e3094432cdeed3398c8efb2b7300e39fd75d8bdf16232b
C06 | sha | T5\cl804_results_register\out\records\A_before.json | 5c078a2d2d2f8b896a540b16207799e67da06fb2d0ab63454c62013c0f472d83
C07 | sha | T5\cl804_results_register\out\records\A_after.json | aa23cf06c13d495696329a66b02a77496fa5205d00b54d0a4c78e98174dfb401
C08 | sha | T5\cl804_results_register\out\records\A_first.txt | 1e0a5e93dafcb034862f95f3746c893fd2a179fd0b14a2a23ee5d3abb9e9ea03
C09 | sha | T5\cl804_results_register\out\records\B_admission.json | c2560ac66f3ebbace3d8398bfb4d516743c1c4107d878b34728cd4b1a50af7b1
C10 | sha | T5\cl804_results_register\out\records\B_counts.json | dd01cffc1e0b48daaaf6b19603eb0abaccc10d12eabdaa3a449482f5dab01541
C11 | sha | T5\cl804_results_register\out\records\B_run.json | 938a0d8e58380e1dd8d9e211a496055aeb79ba73287d101049f91c66a40bf6b9
C12 | sha | T5\cl804_results_register\out\records\B_validate_register.txt | 0e0981a1976a5cb43325fe1ed2f1ddbe57c557c5aa487bde79b4a12276c2a019
C13 | sha | T5\cl804_results_register\out\records\delivery_check.json | ec806a6f3f7933ab32ea9493a740916c02b0bee60ce64f57074d3d5c3f4576fd
C14 | sha | T5\cl804_results_register\out\records\delivery_check_r2.json | 6d7588df31af6e69447b838e2c4b7ff0bb23a73fae35e936626c33586e89696b
C15 | sha | T5\cl804_results_register\out\records\renderer.diff | 9f033b8a77eedf60514610ce7255c025e92a49638d454758d568324b4f42a921
C16 | sha | T5\cl804_results_register\out\records\A_render_r2.txt | 1e0a5e93dafcb034862f95f3746c893fd2a179fd0b14a2a23ee5d3abb9e9ea03
C17 | sha | T5\cl804_results_register\out\records\render_after.json | 4837696740921f1a55df092b9434cc86510c0ed4a69bad71c9d621c8e7a70367
C18 | sha | T5\cl804_results_register\out\RESULTS_REGISTER.csv | 24d04ef285f89e6073791877d4110d0aefdb2d0fe27d37c73bc6fdac6dab0493
C19 | sha | T5\cl804_results_register\out\PROBLEMS.md | cdce1fe6d8ba4bd7974c0763cbd96283aae56e8587d7d1365931cad3b45ec225
C20 | sha | T5\cl804_results_register\out\tables_r2\AutoBot_nuPlan_dev_zh.md | c112f73f12b059c35d6505de71b1ec395434b31be2264627f3ceab2ca56cb630
C21 | sha | T5\cl804_results_register\out\tables_r2\AutoBot_nuPlan_dev_en.md | 2d9c54e28eb7a887f1b49c007d42c8917466260328ee5338be1f12687b825a50
C22 | sha | T5\cl804_results_register\out\records\tool_scope_r2.json | 83cf9f1fef8d96dd316a7ed61f6bdb8f01b8046f455448cc2ca2256f5bc34e7b
C23 | sha | T5\cl804_results_register\out\records\B_before.json | 4ac6d81671e0ac1c3b6cc4ec9bcf09bfbf028d987858efe03732fd0bb148231f
C24 | sha | T5\cl804_results_register\out\records\B_after.json | 4ac6d81671e0ac1c3b6cc4ec9bcf09bfbf028d987858efe03732fd0bb148231f
C25 | sha | T5\cl804_results_register\out\build_register.py | 5d345059e840261c10310c464f4137c52b65eff5afb8074950f2dae66a869125
C26 | sha | T5\cl804_results_register\out\validate_register.py | d50bdddef20df5f9bf2a73ddab394c42bc6b691ae8a0b190e774d4cfe947b9f9
C27 | sha | T5\cl804_results_register\out\make_tables_r2.py | 7e100d4b7b0e64780725979c3208e24808f0303e74c93f1c6fd55c9eda62b99a
C28 | sha | T5\cl804_results_register\out\records\phase_b.py | 6be05fbc472cdddd59d37c8c6b71b15953ad6cb8b817a91bd8e6c43bdb56cfaf
C29 | sha | T5\cl804_results_register\DISPATCH_CL804_CODEX_RESULTS_REGISTER.md | 0003ed429143b5acbeff56a8c3d645a986b038b35dbe3449943ecdcfe84cb1e3
C30 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C31 | sha | T5\cl804_results_register\CLAIMS_DISPATCH_CL804_CODEX_RESULTS_REGISTER.txt | 59ca2ee67c8b44fa51f56144b83ce6e45000861e78d6dcf73febe785f730ac22
C32 | sha | T5\cl804_results_register\out\records\render_before.json | cb0f662797d2772c0ab7b8c6233938345ff8e98c2e43516581d673fade0aa0ba
```
