# APPROVAL NOTE — CL v0.97 G4 本地登记（执行批准）

## 说明

- 本文逐字保存用户 2026-10-31 17:49（UTC+08:00）的批准消息。凡与 G3b_EXECUTION_REQUEST_DRAFT.md 或任何提示不一致之处，以本附言为准。

## 审查方核对

审查方在设备上逐项核对，结果与原文一致：

- `cl75_driver_v4\local_ledgers.py` 的 SHA-256 为 5bbefd80…。该文件第 73–76 行接受子命令 `acceptance`，参数个数为 4。
- `cl75_driver_v4\v4_rules.py` 的 SHA-256 为 a3b31653…。
- `cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl`：SHA-256 为 56457581…，大小 2,412 B，共 1 行。
- G3b 报告的 SHA-256 为 7163c0da…。
- 取回的 ACCEPTANCE（`evidence\g3b\read_01\attempt_01\files\ACCEPTANCE`）的 SHA-256 为 2a3c203d…。

## 用户原文（逐字）

**0001 的验收证据已核，通过条件成立。批准 CL v0.97：G4 本地登记。** 这次不需要新工具或再次验收。

**批准范围与绑定：**

- G3b_REPORT_CL_v0_97.md：7163c0da5f76a515f062c8294b3d36a9a059298b327b741c3ba58d5393a96c0e
- 取回的 ACCEPTANCE：2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85
- 工具 cl75_driver_v4\local_ledgers.py：5bbefd804630fb17317ac8af953d51f242658328df33f39a9a78a9e49fc2ed85
- 依赖 cl75_driver_v4\v4_rules.py：a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b
- 目标 cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl，追加前 SHA：5645758136ac7e27fccc542969e2c5ec5aa616f95615430e93d9d72db5a8c500

以上路径均相对于 D:\Codex\2026-10-23\task-5\。

**执行要求：**
1. 开始前核完整 SHA，登记簿应为 2,412 B、1 行，仅有原 0008 记录；任何不符先停，不覆盖。
2. 用既有工具的 **acceptance 子命令**，输入 cl97_0001_accept_g1_g3\evidence\g3b\read_01\attempt_01\files\ACCEPTANCE。不要手工重建字段；以 -B 禁止写字节码。
3. 只追加第 0001 批这一行。完成后核登记簿为 2 行、原 0008 的字节前缀完全不变、新行解析后与取回的 ACCEPTANCE 对象全等。报告 line_sha256 和新登记簿完整 SHA。
4. 工具遇重复 token 会拒绝，不是可反复调用的成功幂等接口。报错或结果不明时保留现场、报告后停，不盲目再次追加。
5. 全程本地，不连接服务器，不改其他账本、原证据或旧记录，不处置 973eb53b…，不执行 D0。交付登记结果后停。

**登记后的口径：** 可以写“0001 已按既定规则验收并完成本地登记”；服务器计费状态仍是 CLOSED_RESIDUAL，继续计费。它不代表整个训练集已经冻结。

另外两件事可以并行准备：
- **D0 申请可以起草**，引用已审 rev1 迁移方案和这次验收证据；这只是申请准备，不是部署批准。
- **训练前决定裁定单现在起草**，只汇总首训清单第 5、6 项的待定选择、建议值及依据、何时必须决定。已有决定直接引用，不重复审批，不增加研究任务。

G3b 报告漏列了一份本地预检扫描文件，补入本次交付清单即可，不影响验收结论，也不需要重读服务器。
