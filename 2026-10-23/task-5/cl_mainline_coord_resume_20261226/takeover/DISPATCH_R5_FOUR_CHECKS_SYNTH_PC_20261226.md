# 科研（11）第五版　四项独立检查的合成候选

Tier 2 - 由本人已定稿的门位和动作距离口径出发，只测造数检查器。误把零增益当关门、错用赢家距离，会损坏原分组 [C04][C24][C83][C85][N01]。
Action: none
台北 2026-12-26 20:32。原承接科研（11）的 Codex 执行岗办理。原验收计划和两补页已经交到，按工程委托先将其中四条的手算例做成可用的本机检查。以原第五版、设计补充及实际验收计划为准。其余项不在本单。不得增加新研究问题、作出新科学裁定或实读 [C04][C05][C09][C10][C24][C25][C27][C41][C83][C84][C85][C86][N01]。

## 工程范围

只在 T5\cl1329_keyan11\b2_1226\pc_r5_gate_1226 下新建独立目录，保留旧稿与旧路径。只看本文绑定的计划及本岗对应的文证回执，用手写小数组、原例和单项错误例。先做第 0 步。先交四条所用检查程序、样例、独立预期及验收计划的摘要，固定后才运行纯合成自检。通过与拒绝逐项记录。报告附文证回执。检查候选与真实研究程序验收分列 [C09][C10][C27][C41][C83][C85][N01]。

- 性质 2 和 3 分别核两臂的场、门与实加增量。含关门回原基线及门上等号。预期从手例独立给出，不能由被测函数反算 [C04][C09][C10][C83]。
- 性质 4 核到最终消费的每个键和门位。原例能识别零增益仍出手的错位即用原例，计数和总额相等不能覆盖门位错排。真实门位缺据不得从增益恢复 [C04][C09][C83][C85]。
- 性质 15 逐一枚举合法替换，最短距离排除不动和删除。验证赢家与最近项不同、交集、等号、两种支持，按原补页算例核对。分位插值若无已定原文则保留待定，不因合成选法 [C04][C09][C10][C83][C85]。

本单不接站，不用真实、已存或受限研究数据，不改原代码，不实现或启动机制读取、封存或推送，不碰已启动任务。真实程序与逐格使用仍待独立核准。各项如有原文冲突，保留并仅交可核部分。完成、异常及下一节点在本岗交班 [C24][C41][C85][N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版与补充合读 [C04][C24]。
SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 原计划与两份手例补页合读 [C09][C10][C83]。

```claims
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C05 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt | d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b
C09 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226.md | aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP01.md | 1beedaa50bf252fb867d9684e05f31dcbfd88ff22e025abfc08b31c6ba28fad1
C24 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C25 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C84 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
C85 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_SUPP02_20261226.md | 24a1c6b67fcb6ca5c4c0df6e652d002b568ca89222f04c36f821987e58160ac4
C86 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_SUPP02_20261226.txt | 4a910ae5e1b5e9884a47e44c7e1d43b5064ef63bab80db02312dd13695215383
N01 | nocode | 本次工程分工、书面日程、合成材料边界以及对真实工作的禁止事项。
```
