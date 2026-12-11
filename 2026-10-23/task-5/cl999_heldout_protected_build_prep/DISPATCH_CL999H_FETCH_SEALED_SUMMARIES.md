# CL999H 派发：核对 R2 登记清单与补充分析清单后，把登记汇总与补充分析汇总取回本机；只读，不重跑，不再开标签 [C01][C02]

Tier 1 - 判错的代价是取回的汇总与封存的字节不一致，或把留出窗口键、时间戳带回本机；恢复途径：只读 241 私有根，按清单逐个核摘要，可重做。
Action: read-only
写于 2026-12-11 12:21，会话「留出线7b」。收件方：跑 R2 的执行会话（「留出套用连接」），其 R2 记录在 `exec_glue\cl999g\s04\formal_join_review_20261209` [C03]。科研（6）12-11 已同意打开 7b 封存汇总、逐项对照登记解读，不重跑、不再开标签 [C04]。[N01]

## 1 要做的

1. 在 241 上只读 R2 的私有根 `/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once`。先算 `registered_manifest.json` 与 `supplementary_manifest.json` 的摘要并打印；再按清单逐个核每个列出文件的摘要，任一不符就停。登记清单应列 22 个文件 [C05]。[N01]
2. 取回之前，用脚本扫这些 JSON：是否含 16 位数字的时间戳、录制名样式的字符串、窗口键。只打印各文件的命中计数，不打印内容。任一命中不为 0，就停下报告，不取回该文件。[N01]
3. 扫描为 0 的文件，连同两份清单，按原字节取回到 PC 的 `exec_glue\cl999h\sealed_summaries\`，到本机后再核一次摘要。不取回 `mask_reconciliation.json`、`events.jsonl`、`failure.json` 或私有根里的其他文件。[N01]
4. 交回：两份清单的摘要与条目数、每个文件的摘要与扫描计数、取回文件的本机摘要清单。不写任何读数或解读，交回后停下。解读由我来做。[N01]

## 2 不做的

- 不重跑任何程序，不读 H5，不碰访问记录，不改私有根里的任何字节。[N01]
- 不懂的地方停下问，不猜。[N01]

```access
READ   | 241 | /home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\request.txt | 8847ca9433ffbba897ebe6edac2418e0ff35886dacb184603d56ef9421d908e3
C02 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 13136af33eab9c2005087f5bbcc08b74c91e3bbf7e434b8988e1efd581b828b7
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\FORMAL_7B_COVERAGE_R2_ONCE_EXIT_20261209.json | c4587c0d3f83f8553e8059e026d2ac544e195ad50f60cddb2b3ace869185cfd0
C04 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^EVENT registered_output | exactly 22
N01 | nocode | read-only fetch of the sealed registered and supplementary summaries for interpretation
```
