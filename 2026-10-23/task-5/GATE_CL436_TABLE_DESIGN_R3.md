# CL436 r3 空白结果表设计复审与配套读表说明
Tier 1 - 错配主带和旁带会改变论文解释，空表阶段可以校正。
Action: none

统筹接受四份 r3 作为空白结果表设计，与本说明一并使用。关闭本地设计待办。文件身份、空表和文档验收有据 [C01][C02][C03][C04][C05]。设计依据为登记规格、发布裁定和候选静态写出。数值、运行时身份、最终候选及发布资格尚待正式访问前的相应审查。本次未打开保护资料。

登记量 228/229 的取值说明：主表已经区分合并主带和旁带；逐量索引把种子汇总也列入来源，单用该索引可能跨层级错配。按规格限合并范围。以同一运行、比较、合并范围为前提，N6-M1 的 A95 主带取 225，M2-C-eval 的 A95 主带取 222；二者的 A98 旁带分别取 228 和 229 的 pooled/A98 对应比较记录。也可对账 joint/READINGS.json 的 descriptive 下同名比较对象的 A95 与 companion.A98 [C06][C07][C08][C09]。不可从单颗 seed 补合并带。没有可用池时，229 可能出现 pooled/A95 空占位，而 228 可能没有返回行；按完整键和状态识别。缺旁带时保留有依据的主带，旁带状态单列。未来替身验收应同时覆盖两个比较主带来自不同登记行及空占位情形。

登记量 145 沿用此前裁定 [C10]。全体重抽框、可替换支持、排除数分列；审核候选的实际遮蔽发生在哪个写出或发布边界，并以针对最终候选的证据关闭差异。当前聚合代码按全体 n 调用遮蔽 [C11]，文档替身通过不能代替生产行为核验。分散量按字段白名单核候选来源、身份、支持和公开层级。S1 与两波绑定仍服从各自的冻结和访问条件。

扫描限于已记录的会话前缀。首次漏标与修订输出都保留；修订版定位列名及正文越界，不能据此重建历史文件接触范围 [C12]。本次审阅依据来自明确定位的本地文档、登记及代码。未重放该检索、未检查服务器分片或生产运行。本裁定不产生读取、训练、冻结、发布或服务器操作权限。
```claims
C01 | sha | cl436_results_table_design/DESIGN_CL436_RESULTS_TABLES_r3.md | 7df01d2d701b80322b8acd3a58fedfe2f89841f263aa9cf6db8c8d4eb46f351d
C02 | sha | cl436_results_table_design/FIELD_INDEX_CL436_r3.md | ad4abca5867617a0fc68269f4fd83b349460b892aba6c2d0bc711f866de1973c
C03 | sha | cl436_results_table_design/PUBLICATION_FIELD_ALLOWLIST_r3.md | 8a77938f32c2e0196ae57f68486c5382906e3d9d448b29a3e33f99ceba5b55bb
C04 | sha | cl436_results_table_design/records/ACCEPTANCE_PLAN_r3.md | e42228dab5ad7454c02fc97f6f52115f177702ac70ca727269ec125ab9aa9e3c
C05 | sha | cl436_results_table_design/records/DESIGN_CHECK_04.txt | 1a7e6b6d76b141e28edf395196a63e5165bacea715a8d63237dff268bb0ab049
C06 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C07 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/readings.py | 283 | contains "its primary row is 222"
C08 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/readings.py | 284 | contains "'N6-M1': '225'"
C09 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/readings.py | 290 | contains "'M2-C-eval': '229'"
C10 | sha | RULING_CL436_TABLE_REVISION_02.md | 175727fa042c899824a29f71cd284a86715abadeeb11302da4fd5f0d5d06ae15
C11 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348
C12 | sha | cl436_results_table_design/records/SESSION_SCAN_04_r2.txt | 4069b8fbdc02961df97ef94cfdaa2460cdd1885f5e481c2c7811142725827171
```