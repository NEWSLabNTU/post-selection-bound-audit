# 历史首个 D0 元数据入口本地修复报告 v3

日期：2026-11-02（Asia/Shanghai）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`LOCAL_FIX_AND_TEST_COMPLETE / PENDING_CLAUDE_REREVIEW / DO_NOT_EXECUTE`

## 1. 复审结论的核对、归档和分离决定

用户指定的两份 Claude 回复均逐字节核对通过：

- 总重审 BLOCK：SHA-256 `555ffccf1c2d9d058a6d56ada02f1fd383e093fdad7d37f937c37948ca9d1048`，归档为 trace 175；blocking 仅 M1、M2；
- 批量工具范围 PASS：SHA-256 `56a0838d63b53130b64f4901d35c6956c2373b16441757368dad1968fe136827`，归档为 trace 176。

审查者记录为 Claude Opus 5.5（Anthropic，Claude 家族，相对 Codex 作者为 cross-family），会话不是 fresh。按用户决定，范围 PASS 已对批量工具生效；旧 metadata runner v2、请求 v3、init v2 保留但禁用，不得执行。

## 2. M1：gate、runner、request 和记录目录重新对齐

新增且保留旧版：

- `first_d0_metadata_receipt_runner_v3.py`，SHA-256 `16e781e354a5c9bc041a8f569038caff43d178ff0d60c2a580cb7c20cb2e6079`；
- `update_first_d0_metadata_receipt_gate_v2.py`，SHA-256 `4d2342faa3ccfcf6e1d51c34d506b7e477bc8da0ebb7c861cba31531d511b1b2`；
- 请求 v4，SHA-256 `9177a81833067b7ceded72724da536b1b9dc17282c355881834a7004644dc4b1`；
- init v3，SHA-256 `5ccfcf3b453f55da65663d994ade46d595df6d0872cdc9bc2d6586bd1f651ae5`。

runner v3 固定加载 runner v2 的既有字节，只把 package/request/record/gate 绑定到 v3 包。gate v2 固定加载 gate v1 的既有状态机，只把 entry/request/record 指向同一 v3 对象。两者固定记录目录均为 `POST_20261102_FIRST_D0_METADATA_FIX_V3/FIRST_D0_METADATA_RECEIPT_V3_ATTEMPT1`。

正式测试没有替换 runner 或 gate 的 `RECORD`。测试用真实 gate 执行 init/open，真实 runner 在只替换最终 SSH `Popen` 的边界生成固定记录，随后真实 gate 对同一路径执行 `close --execution-started yes` 和 `record-result PASS`；五步均成功，最后全部授权开关关闭、`execution_forbidden=true`。测试后的固定记录被保存在同一测试证据目录的 `REAL_RECORD_ARCHIVE`，生产固定目录保持不存在。

## 3. M2：门禁字段缺失时 fail-closed

runner v3 对 v2 生成脚本做唯一、受断言保护的变更：

```text
read_pressure || fail pressure_gate_timeout
```

改为：

```text
read_pressure
```

这样 `read_pressure_sample` 中的 `test` 和格式检查仍在 `set -e` 语义下。阈值、30 秒采样间隔、1,800 秒总等待、receipt 工具、读取白名单和首次写入位置均未改变；独立命令仍位于首次 `mkdir` 之前。

两个负例直接运行 runner v3 生成的真实脚本，只把远端根和 `/proc` 文件路径映射到本机 WSL 合成夹具：

- PSI `full` 字段缺失：非零退出，未创建工作目录，未写 `STREAM_COMPLETE`；
- `/proc/loadavg` 文件缺失：非零退出，未创建工作目录，未写 `STREAM_COMPLETE`。

没有用自写门禁外壳冒充真实生成脚本。

## 4. 测试结果与边界

测试文件 `test_first_d0_metadata_receipt_v3.py` SHA-256 为 `463a6a9b603eb37fdb3426dc2ec859adeaf0867282adedbf3f6a5571062d154d`。Windows Python 3.9.13、`-I -B` 下运行一次，3/3 PASS，exit 0：

1. real gate + real runner，不替换 RECORD，覆盖 close 和 record-result；
2. 真实生成脚本字段缺失负例；
3. 真实生成脚本 `/proc` 文件缺失负例。

stdout SHA-256 `2295847ae1f373591c76aa61a7389b0e896c6898551694c1454972020c30319d`，stderr SHA-256 `080ca4b77846a4ced8c7560583c8330e33a188e39df5656e43d4aa17201cf175`，exit-code 文件 SHA-256 `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354`。三个新 Python 文件均通过只读语法编译检查。

测试未连接服务器，未读取 DB、地图、mini、数组或另一主线文件，未使用 GPU，也未修改真实 policy。SSH 只在最终 `Popen` 边界替换；receipt 工具结果为本地合成证据，不等于真实服务器验收。

## 5. 15 个 `sf_bv2_*` 残留

项目根仍有以下 15 个历史测试目录，均未删除或修改：

`sf_bv2_2xv1fq8u`、`sf_bv2_3_a138ch`、`sf_bv2_5myjg8r1`、`sf_bv2_64m86fjb`、`sf_bv2_6dzc4f7f`、`sf_bv2_7s_96bng`、`sf_bv2_8r15kdpk`、`sf_bv2_bxoea4zr`、`sf_bv2_eu5r7s3h`、`sf_bv2_fktcmjkj`、`sf_bv2_iw2619ed`、`sf_bv2_l8mswijq`、`sf_bv2_lfa_kekf`、`sf_bv2_mp65x1j9`、`sf_bv2_z3ps80g5`。

本地只读清点显示每个目录有 3 个普通文件、文件总大小 38,295 B，创建时间都在 `2026-11-02 11:31:57+08:00` 附近。Claude 先前按目录项计为每个 6 项；本报告只陈述本次核对到的普通文件数和字节数，不删除、不推断来源。

## 6. 当前授权状态

- 真实 policy SHA-256 仍为 `3344ab2eb10b7a72ffbc3c97688ae04d42848bf84496e0ba49bfbf7c9be07adb`，本轮未修改；
- 未初始化 `first_d0_metadata_receipt_v2_20261102`；
- 请求 v4 仍是 `NOT_APPROVED / POLICY_ENTRY_NOT_INITIALIZED / DO_NOT_EXECUTE`；
- 只有本轮 Claude 重审 PASS、用户后续决定初始化并另行逐项批准，才可考虑执行；
- 首个 D0 元数据、服务器连接、control-upload、batch-extract、时钟重测、K、A4 和训练均未授权。

本报告是本地工程修复记录，不是服务器证据、真实数据验收或科学结论。若这一轮 Claude 重审仍 BLOCK，按用户决定停止并回问，不开启下一轮。
