# CL436 结果表设计：统筹交接与派发
Tier 1 - 结果表遗漏对照会影响论文解释，读取前可改稿。
Action: read-only

统筹待办：CL308 第二波移入已验收；CL286、CL417 与 Wayformer 各归原会话。CL641 接受第三颗种子的封存和最终报告，原裁定列明逐项证据、例外和重新核对的条件 [C01]。CL308 是噪声对照输入准备；该裁定不授权读取 WOMD 真值。

执行范围：在本地起草 CL436 的空白结果表与字段说明，供统筹审阅。优先读 research-core [C02]、ENVIRONMENT、假设与推理台账和 research journal 中 CL436 的最新安排。从 cl436_womd_reader_implementation 的设计说明、读取器规格、修订、补充派发、当前候选与裁定追溯有效版本。先列清科学问题、注册条款与已有输出字段的对应关系；再设计。CL308 最终报告第 6 节与 CL641 第 3 节是两波绑定的入口。先检查已有结果表设计，若有则逐项核对后补缺。对与本派发相矛盾的原文先回报出处。

验收属性：每张表说明要回答的论文问题；每行可追到有效条款与读取器字段；数据集划分、种子、对照、单位、方向、分母及汇总层级可辨；登记项与探索项分开标识；缺失或样本不足有明确呈现方式。每项列出错配会造成的解释错误。用空格位表达结果，不预填数值。无依据的阈值或汇总方法列为待裁定。附正反例核对计划、证据来源、阅读范围和未决问题。
权限限于文档草稿及本地非保护证据。不要打开真值、封存判断或留出结果，不做 SSH、运行读取器、冻结或放行。交付到独立目录 cl436_results_table_design，以中文报告路径、SHA 和待统筹裁定事项。统筹会话负责复核。核对纪律见随附文本 [C03]。

附件原文按 [C03] 路径与摘要读取，全文适用。

```claims
C01 | sha | cl641_cl308_wave2_final_gate/GATE_CL308_WAVE2_FINAL_AND_SEED08.md | 10df092afd6ad60fd9ee7bd6d2784a70ac0c76d0d985d9b045d325c3a235ac01
C02 | sha | cl635_skills_release_active/research-core_SKILL.md | 38c2257afa27b8af501b8be46c57c6f5d4231c02651ffffcce971695f1eae0b6
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```