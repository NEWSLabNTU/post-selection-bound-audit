# Manifest：读取一 full_v2 本地准备

合同SF-OBS-BOUNDARY-20261026-v1。日期2026-11-02。
本manifest不递归列自身；自身SHA在交付消息给出。

| 路径（相对本目录） | 字节 | SHA-256 |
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
| `CLAUDE_FULL_V2_REVIEW_REQUEST_V1.md` | 5027 | `61d720b6018ce408690c28da8b5b8e91e130df479244a3ea860f53a809c3beb2` |

最终新spec/plan目录为FULL_V2，reader预算4500秒，307父certificate共167476网格。
条目k_read1_fv2up/k_read1_fv2rd；服务器新root k_read1_20261102_full_v2；均未在本轮创建或执行。

复用未改原件：
- reader v2 SHA `4b322da992e6f45cc8558a5c227660decdf030f9ff841258d837773f8096c7dd`。
- remote controller v1 SHA `9b71505980617e87ec643d1446986d9ee00615c5be45c1743e150f2806397f03`。
- certificate v1 SHA `889319dbbcd081a378a3d3b1001b3c114b00fa03c8a6f3f53742c033a27285cb`。
- assembler v1 SHA `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b`。
- 原full_draft spec SHA `e5efdbd9d269f4b56b6dcb0b5dc51ed80eb1ce5d9936f9332a125982b1530982`，原字节保留。
- 原full_draft upload/read plan SHA `143d72966dadcff80f84410aea405841b3a8e9b6ba9503b1a071070ddc6acb65` / `c3519e8d2cf289c71b8cf6354049f945f0cf0063a84e94f3ac643961f0bcd1e0`，原字节保留。

本地验证run_tests_v2.ps1实际exit0、10/10 PASS。真实gate/runner只替换SSH Popen；checker额外跑真实CLI全量几何合成正负例。新测试记录只到test-evidence；旧KR1合成目录原地保留。

真实policy前后均为 `046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5`，新条目不存在。
没有服务器连接或真实DB/数组/排除文件读取，没有GPU、真实policy修改或真实初始化。

本次仅将用户转述Claude试跑核对登记tracker，没有伪造未知的回复SHA/模型/freshness。本轮full_v2的Claude复审仍待实际回复；本地测试及旧PASS都不授权全量upload/read。
