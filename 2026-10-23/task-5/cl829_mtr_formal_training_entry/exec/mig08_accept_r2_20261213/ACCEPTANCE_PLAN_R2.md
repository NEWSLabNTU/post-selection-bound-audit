# 验收计划：08 的 MIG 验收第二次（修 ref_c 路径）

判据不变：accept_mig08.py 的各项判定与第一次逐字相同，只删掉改副本目录的一行、换目录名。

| 行 | 性质 | 检查 | 必须通过的例 | 必须失败的例 |
|---|---|---|---|---|
| R1 | 续跑配置能被入口接受 | tools/test_prepare_c.py（本机替身；142 上用第一次 ref_a 的真实检查点） | 新程序：PREPARE_C PASS | 旧程序：REFUSED，原因 binding_config_sha256 differs |
| R2 | 与第一次的树只差目录名和那一行 | tools/build_r2.py | 差异恰为 7 份配置和验收程序 | 任何其他差异即退出 |
| R3 | 七份配置在 142 上能解析 | parse_142.py | 七个 PARSE_RC 0 | 摘要不符即报错 |
| R4 | 验收判定能判失败 | accept_mig08.py --mode rehearsal | none、s2_no_divergence 判 PASS | 五种注入错各停在该项 |
| R5 | 链：没放行不训，验收不过不训，只启动一次 | rehearse_chain.py（去掉 07 的 I 例） | 14 例全过 | B、A4、G 等例 |
| R6 | 旧目录未动 | 部署末尾重核第一次的 SUMS | FIRST_TREE_UNCHANGED | 摘要不符即不打印 |
