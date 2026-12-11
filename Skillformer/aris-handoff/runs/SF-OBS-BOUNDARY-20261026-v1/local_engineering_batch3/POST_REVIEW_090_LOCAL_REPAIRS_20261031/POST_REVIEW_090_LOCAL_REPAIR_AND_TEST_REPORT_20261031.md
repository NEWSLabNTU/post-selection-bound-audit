# 复审 090 后本地修复与合成测试报告

时间：2026-10-31 11:26（北京时间）  
状态：`LOCAL_REPAIR_COMPLETE / SYNTHETIC_TEST_PASS / PENDING_CLAUDE_REVIEW / ALL_OPERATIONAL_SWITCHES_FALSE`

本轮只做用户批准的本地修复、合成测试和代码说明；没有连接服务器，没有读取真实数据或 mini，没有安装依赖，没有使用 GPU，没有运行 loader 或模型，也没有做科学分析或自审。旧版本全部保留，新版本在 Claude cross-family 复审通过前不得用于服务器动作。

## 1. 复审 090 问题的落实

- P1-1：`formal_parent_receipt_v2.py` 对 supervisor v4 回执只核对完整文件 SHA 后解析 JSON，不再要求 canonical JSON；测试用 `proc_io_supervisor_v4.write_receipt` 生成真实 `indent=2` 格式。
- P1-2：`stat_parent_shards_v3.py` 与 `verify_server_parent_map_v4.py` 的请求均 pin `parents.csv` 路径和 SHA。DB 或 ego timeline 读取前核对冻结角色、archive、城市和分片数；地图复查仅接受 D0，拒绝 V0/A/B/表外父日志。
- P2-1：父级回执 pin stat/map 报告路径和 SHA，并核对报告 schema、城市、版本、`aligned_by_precommitted_rule=true`、`shard_bytes` 和 `map_bytes`。
- P2-2：finalizer v2 读取绑定的 `parents.csv`。正式 loader 授权要求角色全集精确相等；标定子集使用 `CALIBRATION_PARTIAL_PLANNING_ONLY`，不生成 summary、manifest 或数值硬链接。
- P2-3：ledger v2 只有 pin 用户批准记录的显式 retry transition 才允许失败后重跑；旧 attempt 保留在 history，新 attempt ID 不得复用。
- P2-4：finalizer 不再要求硬链接数等于 1；用 inode/device/size/mtime 和 SHA provenance 核对，并允许新 request 在保留旧 pending 的情况下重新完成。
- P3：ledger v2 从当前版本逐级验证 `previous_ledger_path` 和 `previous_ledger_sha256` 到 revision 0。

## 2. 新文件和 SHA-256

实现：

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/formal_frozen_parents_v1.py` | `fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377` |
| `aris-handoff/tools/stat_parent_shards_v3.py` | `19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009` |
| `aris-handoff/tools/verify_server_parent_map_v4.py` | `3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368` |
| `aris-handoff/tools/formal_parent_receipt_v2.py` | `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357` |
| `aris-handoff/tools/formal_extraction_ledger_v2.py` | `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5` |
| `aris-handoff/tools/formal_extraction_finalizer_v2.py` | `04c8499f3987e05b2fba62cf4ed4f2da69c97f53eafb180accb892fabe34843e` |

测试：

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/test_stat_parent_shards_v3.py` | `91e844565b1b0e56642a3796d7a0cd39b024b9ac910d769d4890df52a980018c` |
| `aris-handoff/tools/test_verify_server_parent_map_v4.py` | `b8b319e50471b59a48a79f2f13ce082369ac9e80f7c7e0d243fdeaa02f5aebcc` |
| `aris-handoff/tools/test_formal_parent_pipeline_v2.py` | `424719b774cbdd310fb53147ebb2f78b62964bd1a0f180cd98987011b8a3604a` |
| `POST_REVIEW_090_LOCAL_SYNTHETIC_TEST_COMMAND_V1.sh` | `61289521b22d298619b892cce065ef6a40478a68b063596de620f9fb6b2af610` |
| `POST_REVIEW_090_LOCAL_SYNTHETIC_TEST_RUNNER_V1.sh` | `d65efb771691f72bc6e3292a68ae23f3e47ea14a08f828bc65ee391746ebeea9` |

文档：

| 文件 | SHA-256 |
|---|---|
| `MATRIX_32_CHANNEL_CODE_CHECK_20261031.md` | `e3e29515b208ea98ff1778db05337b1f272a49d7b21c89e5177715c0c2879264` |
| `FULL_EXTRACTION_DESIGN_DRAFT_POST090_V5_20261031.md` | `108c8def3f0a9339f4ad4c37d7e64cefe7f6023968c19aadf20eca3af88b26c4` |

## 3. 完整 diff

这些是机械生成的旧版到新版完整 diff；新 helper 以 `/dev/null` 为旧端：

| diff | SHA-256 |
|---|---|
| `FORMAL_FROZEN_PARENTS_V1_NEW_FULL.diff` | `f70c11c8f828375806f39b897a25ecdb81cf8dfb5d7bba4c10fe90826724b49a` |
| `STAT_PARENT_SHARDS_V2_TO_V3_FULL.diff` | `393ab7d98be692c83033b3291111a6e9bd3b7363f4e064b4914ed1fd15145185` |
| `VERIFY_SERVER_PARENT_MAP_V3_TO_V4_FULL.diff` | `e691d4f2e14bb3345107014b3ff3522cdc8584dff2ca869d536985ca8ddc6dda` |
| `FORMAL_PARENT_RECEIPT_V1_TO_V2_FULL.diff` | `7e43a94b2612bf0d98e18f3c828aba59c2f40dfd5bc3136e6c06381cdf1aa4d3` |
| `FORMAL_EXTRACTION_LEDGER_V1_TO_V2_FULL.diff` | `5fc86987f7f2c49fd331d46538d92072684935ee075afe6e1e7573f19ead7f32` |
| `FORMAL_EXTRACTION_FINALIZER_V1_TO_V2_FULL.diff` | `9f62fa97a716cc9f3fb5c0efea4345e88f79a7490a84a7a66097b889fbe85da8` |
| `TEST_STAT_PARENT_SHARDS_V2_TO_V3_FULL.diff` | `3f6d65cfe0426816e47dc5ebbdc01d199ebff422fbeef85169845bf082432aaa` |
| `TEST_VERIFY_SERVER_PARENT_MAP_V3_TO_V4_FULL.diff` | `0fe382e8e386b8059585ba726a8afebe5f3770626cbbe79034b9ac3f7af6035c` |
| `TEST_FORMAL_PARENT_PIPELINE_V1_TO_V2_FULL.diff` | `1737d4d021659443fdbf92424f353a46f471a44a685e236390fc987c38300767` |

## 4. 合成测试

解释器和环境：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`；Python 3.9.25、NumPy 2.0.2、PyTorch 2.7.1+cu128、nuplan-devkit 1.2.2；`CUDA_VISIBLE_DEVICES` 为空。命令只使用合成临时目录和首个 D0 已回读的非数组 JSON 回执。

### attempt 1：保留为不可作为 PASS 的失败证据

- `stderr.log`：13,948 B，SHA `9b026972ef69a786a27af3fc32db89ec31c6cbfa08fddf26bd20f0ec91c2e863`；显示 16 项测试进入 runner，结果 1 failure、15 errors。
- `stdout.log`：0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- 外层包装的 quoting 缺陷导致没有落盘 `exit_code.txt`，因此封套本身不可判定。测试失败来自 Python 3.9 不支持 `Path.write_text(..., newline=...)` 的夹具写法，以及一项表外父日志夹具先触发排序门禁；没有据此修改实现代码。

### attempt 2：有效合成测试 PASS

- 只修复测试夹具和落盘包装，不修改实现；运行一次。
- 16/16 PASS，0 skip，3.600 s；exit code 0。
- 覆盖所有用户指定的负向角色/表外/archive/城市/分片检查、真实 supervisor writer 格式、stat/map 证据绑定、全角色与部分标定隔离、批准 pin 的 retry、ledger SHA 链和多硬链接 pending 后的新 request。
- `test_real_supervisor_readback_format_is_accepted_without_arrays` 使用 `FIRST_D0_READONLY_ACCEPTANCE_V1_ATTEMPT1/readback/supervisor_receipt.json`，只读 JSON，不读任何数组。
- `stderr.log`：1,968 B，SHA `ec8a1b28123b7d349aabf834873953a84deeb3351b30296775f9c061a96d1070`；`stdout.log`：0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；`exit_code.txt`：SHA `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。
- Python AST 静态解析与两份 shell 文件的 `bash -n` 均通过。

## 5. matrix 代码核查结论

32 个通道的逐项表、坐标通道和源代码依据见 `MATRIX_32_CHANNEL_CODE_CHECK_20261031.md`。简要结论：坐标通道为 `{14,15,17,18,19,20,28,29,30,31}`；100 米是 lane/lane_connector 对象查询半径，入选对象的完整 baseline 和边界会被插值，代码没有再把采样点裁剪到 100 米内，因此车道点允许超过 100 米。该结论只来自代码，不涉及数组或科学解释。

## 6. 后续门槛

当前只可交给 Claude 做 cross-family 复审。复审 PASS 前不得部署这些新版本，也不得生成或执行服务器请求。所有服务器、真实数据、mini、安装、GPU、提取、loader、模型、科学分析和自审开关保持 false。
