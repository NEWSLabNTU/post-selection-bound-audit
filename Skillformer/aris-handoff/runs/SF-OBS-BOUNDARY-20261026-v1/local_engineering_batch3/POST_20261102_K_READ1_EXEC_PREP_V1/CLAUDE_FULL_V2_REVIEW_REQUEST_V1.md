# Claude full_v2 交付复审请求

请对本轮第2级本地准备给出一次独立PASS/BLOCK。记录实际审查者身份、provider/family、是否fresh、是否cross-family；本轮代码作者Codex/OpenAI。不要继承旧reader/试跑执行链PASS为本轮结论。

本轮仅本地准备；允许复跑合成policy与Popen替身测试、读取已存本地元数据。不得连接服务器、读取真实DB/数组/排除文件、修改真实policy或初始化真实条目，不用GPU，不运行K/A4/训练或读取二。

## 本轮原件

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `k_read1_common_v2.py` | 8038 | `6b4b37ed9d831d5c0457de8f98ab047a7fd0ed1a0c0f195225c54e271e8d7558` |
| `k_read1_gate_v2.py` | 7778 | `a08c3337cfe2ae04b71e5570a6013ba47c60d43972172ffc727056dedacd4061` |
| `k_read1_runner_v2.py` | 12614 | `f973923f681590bab4d2faa812fd6e966a9be704b1403ba0a7bc66a6aa94d532` |
| `verify_read1_d2_certificate_v1.py` | 4299 | `7835418ad5923276a3bb205316773642263a2216e60ca7160773347855cc6d98` |
| `prepare_read1_full_v2.py` | 5657 | `857ca8bece09bcef9c7f74073ddbd9df32a3b59da744041106fc9e11d61e7cfb` |
| `test_k_read1_execution_v2.py` | 17184 | `a97dced11856ea481b38de58df2108a2ba6bbe4d64ba7462bb2f3c9d401c367e` |
| `run_tests_v2.ps1` | 231 | `1f4aa6f0f3746071f30dfa6ce44739f1b85c2380459c1048087f64c3e2b32b6b` |
| `FULL_V2_TEST_OUTPUT_V1.txt` | 938 | `a384ca116be0b5bc58a2dddae927fc7aa86c9cca0359743fce5615be916b0f00` |
| `READ1_FULL_V2_EXECUTION_REQUEST_V1.md` | 7034 | `c7245fcd18bccda0142fed94902ebf1d284557c146339d888edd2d17e2728394` |
| `READ1_FULL_V2_PREPARATION_REPORT_V1.md` | 4472 | `87edb1053965c7155e97abf16c6c3d131f8bb34c9fa560c57ce2f0202f0af80e` |
| `FULL_V2/full_v2_certificate_action.json` | 18623 | `be5868a71acf3922f6f8fe0c44b93d648e63b1a79951a4f742d21175d67afaa5` |
| `FULL_V2/full_v2_certificate.json` | 114329 | `ab4916bd9c8c79dd5bccf4dd4715e6978b9aeea550ce0c12b8087854466176cd` |
| `FULL_V2/full_v2_read_plan.json` | 3342 | `ff585145868415c6987d5cc30811ee26fe6b0b347592e618313d20494363fad8` |
| `FULL_V2/full_v2_scope.json` | 37431 | `2fe4eb721cf17d788118d49db0be588b29c0a7b850e6472da39a533e6b565dad` |
| `FULL_V2/full_v2_spec.json` | 857187 | `4ac7aea344a386de37d7df8e1b1a51c960b79b4944f94e7daa271e54d58dffe2` |
| `FULL_V2/full_v2_upload_plan.json` | 3344 | `ab1a2f8cd3bbff0af9e176f872a574e6b8a0b2c11741cb57863f62b95465bfac` |

## 必审项

1. 用户已经决定reader4500秒。预算是否忠实列出0.338×3295≈1114、0.244×6168≈1505、67.2µs×14173470≈952，取最大约1505并用约3倍量级余量；是否坦诚精确3倍≈4514而最终4500是用户指定近似，不冒充完成保证。未授权实际全量。
2. FULL_V2 spec/上传plan/读取plan/请求均另存。新root `k_read1_20261102_full_v2`、条目fv2up/fv2rd不与旧fup/fur冲突；原BUNDLES_V3草案和已审源码保持不变。
3. checker是否对307个D0/V0父逐个比较真实D2网格与certificate.extractor_grid_count，并保留原网格/原比较；certificate是否由固定原timeline与固定certificate v1生成并被plan绑定。runner/gate是否强制调用，不能靠文档说验收而遗漏入口。
4. 计数/身份不符时是否exit4 / D2_GRID_MISMATCH_REQUIRES_USER并停止交用户、不能PASS；缺行非0是否仍exit3 / MISSING_POSE_REQUIRES_USER。两者同时出现时是否保留独立D2验收不符并交用户，而没有忽略任一问题。
5. 新测试是否只写test-evidence，生产记录仍KR1；已有KR1合成目录是否原地保留，不删除搬迁。真实gate/runner测试是否仍只有Popen替身。
6. 复跑 `run_tests_v2.ps1`，当前10/10 PASS。核查全量307父certificate构造的合成D2报告真实checker CLI正例exit0和少一行负例exit4，且原report SHA不变；另外真实runner/gate的计数不符、缺行+计数不符及旧超时/超限/一次性门禁负例是否成立。
7. 除本轮必要certificate验收/测试路径路由/新bundle外，旧门禁是否都保持：每动作独立init/open/close/record-result、单次SSH、无重试/清理/重连；evidence v1五项固定T8 JSON、原PSI阈值/1800秒等待/30秒/连续两次、上传10文件且逐个SHA、extracted只读、CUDA空值、128MiB/180MiB回传限额、两边时刻。
8. 4500秒read预算对应6360秒远端/6390秒SSH/至少6660秒有效及共存窗口是否说明清楚；是否只对runner单条命令申请require_escalated并记录方法。
9. 真实policy仍为 `046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5`，无新真实条目。原reader及8生产模块不变，合同/预注册/K规则/统计方法不变。用户转述的试跑独立核对已登记但没伪造未知模型/freshness/回复SHA。

请输出唯一PASS/BLOCK、blocking、non-blocking、逐项证据、实际测试命令/退出码、实际身份及禁止动作未执行声明。若BLOCK，给可复现步骤；按用户三级规则只修一轮再交回，仍BLOCK则停问用户。PASS仅为交付复审，未来upload/read仍各自另需用户批准。
