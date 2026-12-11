# CL v0.97 G4 本地登记报告

结论：**第 0001 批已按既定规则验收并完成本地登记。** 服务器计费状态仍是 CLOSED_RESIDUAL，继续计费（最后一次读取是 G3b）。这不代表整个训练集已经冻结。

全程本地：没有连接服务器，没有改动其他账本、原证据或旧记录，没有处置 973eb53b…，没有执行 D0。

## 1. 依据与开始前核对

批准附言 `APPROVAL_NOTE_CL_v0_97_G4_local_ledger.md` c41908a1ed14feffa7a266a7e569b7e04188134bbb997e47d1a35f7fca46f8b6。以下全部相符：

| 项 | SHA-256 |
|---|---|
| G3b 报告 | 7163c0da5f76a515f062c8294b3d36a9a059298b327b741c3ba58d5393a96c0e |
| 取回的 ACCEPTANCE | 2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85 |
| `cl75_driver_v4\local_ledgers.py` | 5bbefd804630fb17317ac8af953d51f242658328df33f39a9a78a9e49fc2ed85 |
| `cl75_driver_v4\v4_rules.py` | a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b |
| 登记簿（追加前） | 5645758136ac7e27fccc542969e2c5ec5aa616f95615430e93d9d72db5a8c500，2,412 B，1 行，只有 0008 记录 |

记录的 `rule_version` 和 `approved_contract_sha256` 与 `v4_rules.py` 相符。

## 2. 执行

```text
python -B cl75_driver_v4\local_ledgers.py acceptance cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl cl97_0001_accept_g1_g3\evidence\g3b\read_01\attempt_01\files\ACCEPTANCE
```

只运行一次（本机 2026-10-31 17:54:45–17:54:47），退出 0，stderr 为空。没有手工重建字段；`cl75_driver_v4\__pycache__` 不存在。工具输出保存在 `evidence\g4\tool_stdout.txt`：

```json
{"line_sha256": "303f4c59ffe3cec16717926471f9868ff9a9563273bbe77e35fcae01e9467f32", "lines": 2, "register": "D:\\Codex\\2026-10-23\\task-5\\cl74_contract_revision\\ACCEPTANCE_LEDGER.jsonl"}
```

## 3. 结果

- **line_sha256：** `303f4c59ffe3cec16717926471f9868ff9a9563273bbe77e35fcae01e9467f32`
- **新登记簿完整 SHA：** `25fb8a08d4c2a681d2e08f1492a242346c33579e0ac74b7fa04e97d463d00bff`（4,824 B）

## 4. 独立回读核对（与工具自身的检查分开做）

| 核对项 | 结果 |
|---|---|
| 行数 | 2，末尾有换行 |
| 第 1 行（0008） | 前 2,412 字节与追加前的副本完全相同，其 SHA 仍是 56457581… |
| 第 2 行字节 | SHA 等于 `line_sha256`，且正好是追加前内容之后的全部字节 |
| 第 2 行对象 | 与取回的 ACCEPTANCE 解析后全等（25 个键） |
| 第 2 行身份 | `train-s02-batch-0001`，token 675f6a5dba724b13a7c382cb01884083，PASS |
| 取回的 ACCEPTANCE | 登记后 SHA 不变 |
| `SUPPLEMENT_LEDGER.jsonl` | 修改时间仍是 10-29，未被触碰 |

**一个巧合：** 两行恰好都是 2,412 字节。这是字段结构相同造成的，内容不同（token、批次、SHA 都不同），不是重复写入。

## 5. 补入本次交付清单的扫描文件

G3b 报告漏列的是 runner 带 `--confirmed` 时那次列示（17:36:52，时刻与 `PAYLOAD.json` 的 `local_scan_clock` 一致，问题列表为空）：

`evidence\local_scan\g3b_scan_20261031T093652.767384.json` b81c58a59e06bc170c42af5b8766cde18fcf25b4c07f79da2ed3f5d82500c5fc

**同类遗漏：** G1 和 G3a 的报告也只列了确认前那份，确认时的列示同样没列；工具本地交付时那次 G1 空跑的列示也没有登记。一并补进 `DELIVERY_MANIFEST_G4.sha256`：

| 文件 | SHA-256 |
|---|---|
| `g1_scan_20261031T071834.062141.json`（工具交付时的空跑） | 4ba9ade10d34d7f9ebc8a7a5ff2811ae24eedaf6e88872e6daaa6de4ac4ab99c |
| `g1_scan_20261031T081207.116956.json`（G1 确认时） | d2976fc2f5f9a10ff307c5ec0eb1cee86136457fef046a75aa76d3440088b22f |
| `g3a_scan_20261031T083103.351156.json`（G3a 确认时） | 64dcbb0c81bd4942aa577782b3bd8d9629daa1f87b5ca074f6e98c46ec20e01d |

这些遗漏不影响验收结论，也不需要重读服务器。原报告和原 `DELIVERY_MANIFEST.sha256` 的 SHA 已被绑定，都没有改。

## 6. 这份登记不能说明的

- **服务器状态：** 登记只写本机。服务器上的 ACCEPTANCE 记录和账本行没有因此改变；账本行的最后读数来自 G3b（服务器时钟 17:33），之后没有再读。
- **证据层级：** 不变，见 G3b 报告 §6。登记没有增加新的验证。
- **未决事项：** 973eb53b… 的 HELD 行、CL94 D0、external 总量都未处理。附言提到可并行准备的 D0 申请和训练前决定裁定单，本次也没有做。

## 7. 重复调用

工具遇重复 token 会拒绝，不是幂等接口。本次已成功，**不得再次追加**。
