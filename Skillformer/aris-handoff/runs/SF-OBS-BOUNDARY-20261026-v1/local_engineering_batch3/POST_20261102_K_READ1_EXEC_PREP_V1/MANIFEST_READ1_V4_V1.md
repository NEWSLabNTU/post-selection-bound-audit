# Manifest：读取一执行链v4共存分支

日期2026-11-03。合同SF-OBS-BOUNDARY-20261026-v1。
本manifest不递归列自身；自身SHA另在交付消息给出。

| 相对路径 | 字节 | SHA-256 |
|---|---:|---|
| `k_read1_common_v4.py` | 8038 | `ff320aca2b9b71946311989520b3681387da9dfd70d537bbf228247fdd461a3d` |
| `k_read1_gate_v4.py` | 7778 | `2e0f3c92882622ba2a0dc503d1d25da4010ef9e116f297bdbc46ffe673f26723` |
| `k_read1_runner_v4.py` | 12614 | `862cf4e8636714f195a6d485f3f86b70a9a0b0053123f7bd74eed0dfa3fb3f74` |
| `prepare_read1_v4_bindings_v1.py` | 1272 | `02fe335acde695065b846245b2c5dbd0fc5e4119da3fdfddf0e5d53d083d2741` |
| `test_k_read1_execution_v4.py` | 19871 | `e6c93533ed68bf10b3dac60a8ad49d40fc05e5baccc215d04fe7df9ce233a36f` |
| `run_tests_v4.ps1` | 209 | `196f652797fad40bf11a3c97617721ec2ea9867de5ad3d65a95f6672ca2433d5` |
| `V4_TEST_OUTPUT_V1.txt` | 1260 | `a86cd92a936ed89d5e1ce11389d19d1bc22dc3977617d16a1c8560189e72a770` |
| `V4_MECHANICAL_DIFF_CHECK_V1.json` | 131 | `26497c0cd215db9db612498df332362c8e59c5bdafac2f927ef93f50bb6e7f45` |
| `APPROVAL_TEMPLATE_V4_NOT_AUTHORIZED.json` | 918 | `9250808dc5a6c535446483a328f1173e9d950416d68b8433bcf58b9d21aacac1` |
| `READ1_FULL_V2_EXECUTION_REQUEST_V4.md` | 9221 | `ab9fe1da819716d47eb57989c3ece7876a3aa7e10a2088b8b527e4d4cc8fabbd` |
| `V4_COEXISTENCE_CHANGE_REPORT_V1.md` | 3611 | `4e442a3a0e688f183f2b83285773bb240eed1d8622949d83957771fec7ea60e9` |
| `FULL_V2_V4/full_v2_read_plan_v4.json` | 3342 | `4ab39c64044045e25b9d47237cca0f948f97ea3ef73c5946c01a9e2132829bcc` |
| `FULL_V2_V4/full_v2_upload_plan_v4.json` | 3344 | `9c3291a94f6dfd844db1e3c7286035bb0379a8f81653c4c29bf623dd0b47631c` |
| `CLAUDE_READ1_V4_REVIEW_REQUEST_V1.md` | 4075 | `29c677c9deae9ce92ef1a0b37dc68c6fb2a43e7c91646005d7f922d9dd47de57` |

唯一行为变更：false五字段全null交evidence v1校验；true仍固定T8 JSON。
gate/runner只切换版本引用，common其余门禁未改；机械diff三项通过。
FULL_V2_V4两份plan仅重绑chain SHA，spec/4500秒/certificate/root/条目及全部上传文件不改。
旧源码、旧plans/request均保留；既有验收器v2和remote v1不改。

固定解释器真实run_tests_v4.ps1 exit0、12/12 PASS。
false/null正例及true/T8正例走真实gate/runner，仅替换SSH Popen；
三个指定反例均在gate与runner边界被拒绝，不触及Popen。测试仅使用合成policy副本，记录在test-evidence。

本轮真实policy前后SHA：
`ca95213b32972b7199960d4960dae5a6b937949dce23f14c1d2063b222e13dc4`。
没有真实init/open、服务器连接、DB/数组/排除文件读取或GPU。
**d0b09从init到收尾，K线不得init/open任何真实条目。** v4或未来Claude PASS不解除此用户禁令。

本轮无实际动作授权；状态LOCAL_PREP_ONLY / CLAUDE_REVIEW_PENDING。实际审查身份及结论等待Claude回复。
