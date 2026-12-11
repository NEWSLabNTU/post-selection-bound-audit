# CL436 引用更正与验收
Tier 1 - 文档验收有误可在正式访问前修订。
Action: read-only

按既有范围恢复本地文档工作。两个拒绝回执各列三项 [C01][C02]。保留原文和全部回执。分别另存新版白名单和验收计划，从规格原文件自动提取摘要 [C03]，按写出调用绑定 seed 汇总 [C04]。白名单标题明确 145 是登记量编号。给计划中 A2 的适用规格与反例、重测见证的规则和反例逐项绑定原文；断言缺依据则留待核，不能只为通过检查加标签。

已通过的 r2 主稿和索引保持其身份；检查其中对旧白名单或旧计划的引用，以及检查脚本的输入路径。交付清单明确取代关系。若文件写死旧版，另存受影响文件，逐一核对引用、内容差异与摘要；禁止在旧路径放入新版字节。先把修订后的验收计划与实际受检文档、脚本绑定，记录摘要并取得通过回执，再按既有计划完成获准的本地文档正反例和会话扫描。未获准的未来候选测试仍列为待做。交付时逐项列原始输出、异常和未核事项。若检查揭示口径或代码行为矛盾，保留证据按原纪律处置。登记量 145 的正式访问前差异继续保留；本裁定不授权正式数据访问、读取器变更或放行。
```claims
C01 | sha | cl436_results_table_design/CLAIMS_PUBLICATION_FIELD_ALLOWLIST_r2.txt | 67313502871190d90d14799fa170a5d53866b1d2bd20acd42b38034abc532953
C02 | sha | cl436_results_table_design/records/CLAIMS_ACCEPTANCE_PLAN_r2.txt | 8d7b6073d1dcf6d4992ca73726b9c71cee4ce890dda986e2cebc7c666aebcf5d
C03 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C04 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py | 319 | contains "SEED_AGGREGATES.json"
```