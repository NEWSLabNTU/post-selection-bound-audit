# Manifest：读取一执行链本地准备 V1

合同 SF-OBS-BOUNDARY-20261026-v1。日期2026-11-02。
表中SHA-256为原文件字节哈希；本manifest自身另在交付消息给SHA。

| 相对路径 | 字节 | SHA-256 |
|---|---:|---|
| `APPROVAL_TEMPLATE_NOT_AUTHORIZED_V1.json` | 1633 | `195ad77ab1c854b2f9f93762316bde8adafeb26125995e7e37520a6f40289b51` |
| `CLAUDE_READ1_EXECUTION_CHAIN_REVIEW_REQUEST_V1.md` | 5052 | `4cc5f0617b9eea0784bb8edf62cc9ab44a2c957f204300587f85f0c1696f046b` |
| `k_read1_common_v1.py` | 7848 | `dfdd9b93a66e017cb1fbe71adfe650c39c3e78310837c00b27ae3948cc0bc8d0` |
| `k_read1_gate_v1.py` | 7295 | `c3c98b18e866f649d51a8fede7ff75f592fec8eea51964b04bd94ece7d4d5a28` |
| `k_read1_remote_v1.py` | 6236 | `9b71505980617e87ec643d1446986d9ee00615c5be45c1743e150f2806397f03` |
| `k_read1_runner_v1.py` | 11994 | `94e86130cc429e0f5072a11c5b200661a2cd945d6b8671bb03c1175fc3bf3776` |
| `prepare_read1_bundles_v1.py` | 4335 | `60ee058192d12938aaae487b06ba8300181fd7fdcc649617c931c5d47bc66b52` |
| `READ1_EXECUTION_CHAIN_REPORT_V1.md` | 5996 | `1179722eb1559236c9fa216bb4fe8eb9173aca219b1f6d29de227ac7f15ff0eb` |
| `READ1_FULL_EXECUTION_REQUEST_DRAFT_V1.md` | 2474 | `37d72dfe5cb536df062af54ea77427c246000ca6fb368c408cc4b9abe54f1e44` |
| `READ1_SANITY_EXECUTION_REQUEST_V1.md` | 7771 | `cf89b05c2997b2611aa2e823b905dcd5fab9932448f174454fcea073c7e4c031` |
| `run_tests_v1.ps1` | 231 | `3a297e774e6e47195e5908eba16f2f45c67857e122a754d2b950f452acf0413d` |
| `test_k_read1_execution_v1.py` | 13083 | `b9abb94c1cdb6ad4dcb01708f199e1579c02b7e2bbc105c410ce4fe2098e8dc8` |
| `TEST_OUTPUT_FINAL_V1.txt` | 672 | `68df8ccd3293654219ad0e88caca0eca12599f838b5af9c98c545e2cf9247d04` |
| `TEST_OUTPUT_V1.txt` | 588 | `14184b73a30730822e3504328e5e13dcd28d46a519112e14eb1e19a908d5b577` |
| `BUNDLES_V3/full_draft_read_plan.json` | 2974 | `c3519e8d2cf289c71b8cf6354049f945f0cf0063a84e94f3ac643961f0bcd1e0` |
| `BUNDLES_V3/full_draft_scope.json` | 37343 | `75afe7ea7f79ef553cbe41bfb89d005b9672bde6402530802702678eb8d1013f` |
| `BUNDLES_V3/full_draft_spec.json` | 857196 | `e5efdbd9d269f4b56b6dcb0b5dc51ed80eb1ce5d9936f9332a125982b1530982` |
| `BUNDLES_V3/full_draft_upload_plan.json` | 2976 | `143d72966dadcff80f84410aea405841b3a8e9b6ba9503b1a071070ddc6acb65` |
| `BUNDLES_V3/sanity_read_plan.json` | 2961 | `87db335e7cbc6b4ea8b7aa88ff9476c0c86b5b0fc2456eeda151ae0f7243d8db` |
| `BUNDLES_V3/sanity_scope.json` | 1552 | `6c558555f673f33d3f83c9eb8fe32f597f4497ee02c06999b640f4279b1d43c0` |
| `BUNDLES_V3/sanity_spec.json` | 4929 | `838034e0461c01ade7ae9bd3f8ad4c0151445aacb6330db6071cd951abb79449` |
| `BUNDLES_V3/sanity_upload_plan.json` | 2963 | `816e5126f2dfabe417fd022d778c63ab17ce05839cf5ef1b1d64500e0f9f84aa` |

最终bundle为BUNDLES_V3；BUNDLES_V1/V2保留开发历史，不用于执行。TEST_OUTPUT_FINAL_V1为最终7/7测试；TEST_OUTPUT_V1为较早4测试记录。本轮没有覆盖任何已复审reader/adapter/bridge原件。

原PASS回复：../POST_20261102_K_READ_TOOLS_V1/CLAUDE_B1_B2_REREVIEW_RESPONSE_V2.md，
SHA `c618e04ea1e7ed02a818ed43c4f63216a5b42f065b9079720f29fa275ac27329`。
原审查者Claude Opus5.5 / Anthropic / Claude，cross-family，非fresh。本执行链的Claude复审待实际回复，不继承原工具PASS。

获准登记的tracker：aris-handoff/refine-logs/EXPERIMENT_TRACKER.md，
交付时SHA `77f8000dc1ecd4aff8eea70d2865dd13eedad151fbe958bbde3d7249974c4e55`。

真实policy前后核对一致：
`d80e087eb43a505f4c73f81633299f492151fb8876994dfc1ab28ca45df34265`。
没有真实条目初始化。测试只操作合成policy副本，真实Popen唯一被替换；无真实SSH进程、服务器连接、真实数据读取或GPU使用。

所有上传文件的最终SHA在spec/plan内固定：reader v2 `4b322da992e6f45cc8558a5c227660decdf030f9ff841258d837773f8096c7dd`、8生产模块、spec，共10文件。T8 evidence v1 JSON固定SHA `7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`。

最终验证：固定Python3.9.13 -I -B，真实run_tests_v1.ps1 exit0、7/7 PASS。
当前状态LOCAL_PREP_ONLY / CLAUDE_REVIEW_PENDING；试跑上传、试跑读取、全量动作均需用户另批。
