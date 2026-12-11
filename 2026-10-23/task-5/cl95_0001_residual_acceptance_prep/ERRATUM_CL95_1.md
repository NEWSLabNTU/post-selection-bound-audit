# CL v0.95 勘误 1

依据：`APPROVAL_NOTE_CL_v0_95_erratum_plan_rev.md`（2c0ebf8d…）。日期 2026-10-31。

**旧文件不改。** `REPORT.md`（2e6d65b0…）、`ACCEPTANCE_FEASIBILITY_0001.md`（b24f2118…）、`SERVER_PLAN_ACCEPT_0001.md`（ab83cfb0…）、配置草稿（629c3473…）和原件都保留原样。凡与本勘误冲突的表述，以本勘误为准；服务器计划以 `SERVER_PLAN_ACCEPT_0001_v2.md` 为准。

行号：`SD` = `cl83_driver_v4_1\serial_driver.py`（4ef75682…）；`VF` = `verify_full_h5.py`（a379a0df…）；`DP` = `d_parent.py`（1f6d777b…）；`SV` = `supervisor.py`（4c741ed7…）；`CK` = `corrected_target_gate.py`（dee55254…）；`W` = `run_dynamic_autobot_sample.py`（74afc0e0…）；`RF` = `run_full_autobot_h5.py`（e7f999e0…）。

## 附言第 1 点：`compare=false` 的含义与「首次实跑」

### E1. `compare=false` 不是跳过 VERIFY

**涉及的旧表述：**
- `REPORT.md` 第 33 行：第二项「只有逻辑夹具」。
- `ACCEPTANCE_FEASIBILITY_0001.md` 第 88 行（#34）、第 161 行：只列 NOT_APPLICABLE 与夹具，没写该分支要核什么。

这些文字没说错 `compare=false` 的取值，但会让人读成该分支没有实质验收要求。

**更正：** `compare=false` 只跳过「本批样本与完整产物的逐值对比」。其余都照做：

| 要求 | 源码 |
|---|---|
| 读取第 6 批样本 H5 与 `file_list`，核全 SHA，不符即抛错、worker 退出 2 | VF 182–185、203–204、281–282 |
| 用样本第 0 条记录建立 dtype / shape 参照 | VF 205–207 |
| 对 0001 **全部**记录走原生读取并 collate | VF 209–220；VF 101–112 |
| `(scenario_id, center_objects_id)` 多重集等于 `provenance.jsonl` | VF 200–201、124 |
| 无重复对；collate 全成功；签名全部落在允许集；记录数 > 0 | VF 127–128 |
| `checks = [census.ok]`，不通过则 `status` FAIL、退出 1 | VF 230、262、272 |
| 报告 `sample_comparison` 与 `section_1_1` 都必须是 NOT_APPLICABLE | SD 446–449；VF 228–229 |
| 外层要求 rc 0、退出证明 ok、`status` PASS、`version` v2.2 | SD 1564 |

样本自身的统计（VF 223–225）只记入报告，不进 `checks`。

### E2. 「首次实跑」收窄

**涉及的旧表述：**
- `SERVER_PLAN_ACCEPT_0001.md` 第 143 行：「上述分支在服务器上是首次真实运行」。
- `ACCEPTANCE_FEASIBILITY_0001.md` 第 160 行：「训练批走 `start_tokens` 进 `expected_set` 是首次」。

**更正：** 只能写：**已审材料中未见实跑记录，按尚未实证的分支处理。** 查过的范围只有 cl75、cl81、cl82 的报告和本批配置，没有全盘搜索，不能断言历史上从未执行。`start_tokens` 与 `compare=false` 两项同此。

B-3（第 0008 批）没走这两个分支，这一点仍成立，依据是 B-3 配置与报告。

## 附言第 2 点：EXPECT 失败后继续 VERIFY 的适用范围

### E3

**涉及的旧表述：**
- `REPORT.md` 第 34 行：「ACCEPT_EXPECT 失败后，第 1552 行仍运行 ACCEPT_VERIFY」。
- `ACCEPTANCE_FEASIBILITY_0001.md` 第 175 行：「若 ACCEPT_EXPECT 被杀……第 1552 行仍会运行……最后 REFUSED、退出码 1、无 ACCEPTANCE」。
- `SERVER_PLAN_ACCEPT_0001.md` 第 93 行：「ACCEPT_VERIFY 不论 EXPECT 结果都运行」。

**更正：** 只对**正常返回**的路径成立。`SD` 1547–1553 确实在 EXPECT 正常返回非零、退出证明不通过或判定不通过后继续 VERIFY。但 `accept_residual` 没有任何 `try`，下列位置抛异常时控制流到不了 VERIFY，也到不了第 1574 行的最终报告：

| 位置 | 例子 |
|---|---|
| SD 1547 `launcher` | SD 402 plan 排他创建失败；DP 96–97 打开 stderr 或 `Popen` 失败；DP 110 `systemctl kill` 超时 |
| SD 1548 `proof` | DP 140–141 `systemctl show` 的 `timeout=30` 超时；SD 431 进程扫描抛错 |
| SD 1549 `judge_expected` | SD 781 绑定文件 SHA 不符（`bound_bytes` 抛 ValueError）；SD 644、658 读 A 列表或排除表失败 |

另外，SD 1556、1562 的 `receipt_clean`（SD 330）在回执 `memory.events` 不是键值行时会抛 ValueError。这发生在 VERIFY 之后、最终报告之前。

被信号杀死或机器重启同样不会有 VERIFY 和最终报告。

外壳 worker 被 -9 杀死，是 `launch_shell` 正常返回 rc -9（DP 126），属于「正常返回」；只有后续退出证明或判定再抛异常，才转入异常路径。

**预算与证据：** 预算仍须覆盖两个外壳都运行的分支；证据清单不能承诺任何失败都有两个外壳的产物或最终报告。

## G2 的表述

### E4. 当前 `0.h5` 的完整 SHA

**涉及的旧表述：**
- `SERVER_PLAN_ACCEPT_0001.md` 第 44 行：「`0.h5`、`provenance.jsonl` | 只 stat，不哈希（驱动自算）」。
- `ACCEPTANCE_FEASIBILITY_0001.md` 第 67 行：「驱动自算，预检不必重复」。

**更正（计划内容，不授权现在读取）：** 未来只读预检加入当前 `0.h5` 的完整 SHA，与 `checker_plan.json` 的 `target_artifact.sha256`（0f6540fe…）比较，不一致即停。

- 该绑定值来自 writer 的历史计算（RF 279 → W 60–61），不是已独立验收的内容结论。
- ACCEPT_EXPECT 仍须按原代码复核（CK 119 `read_bound`），驱动也仍在 SD 1500、1568 自算。预检不能代替它们。
- `provenance.jsonl` 没有写入 `checker_plan.json` 的绑定值，预检仍只 stat。

## 同一附言第 3、4 点带出的其他更正

### E5. 写入预算

**涉及的旧表述：**
- `SERVER_PLAN_ACCEPT_0001.md` 第 102 行：「驱动强制的只有 worker 单文件 `rlimit_fsize` 14,026,940,416 B 和 `max_files` 16」。
- 第 103 行：「`acceptance/TOKEN/` 总量 ≤ 256 MiB」的建议判据。
- `ACCEPTANCE_FEASIBILITY_0001.md` 第 116 行把 `max_files` 与资源参数并列，未说明它不强制。

**更正：**
- `max_files` 不强制：SV 47–51 只查它是非负整数，SV 312–313 只统计文件数。计数比较在 DP 257，属于 SD 905 的正常路径，`accept_residual` 不调用。
- 运行中强制的是单文件 RLIMIT_FSIZE（SV 254，约 14.03 GB），不限制控制目录总写入，也不作用于驱动本身写的文件。
- 256 MiB 只能是事后验收线，不是运行中的预算保护，也从未获批。

完整分析与缺口见 v2 计划 §1。

### E6. 启动方式

`SERVER_PLAN_ACCEPT_0001.md` 第 69–70 行的「G3 审批时定一种」作废：采用 A，不采用 B，不加扫描豁免。

### E7. 结论与本地检查的范围（重申）

- `REPORT.md` 第 33 行、`ACCEPTANCE_FEASIBILITY_0001.md` 第 85 行与夹具 I3–I8：1,416 个锚点的本地检查只证明绑定输入一致，不证明真实场景内容已经核过。
- `REPORT.md` §0：37 行没有「不满足」，也不等于 37 项已经通过。当前树、进程引用、账本及 S / H / D、VERIFY 都仍待服务器步骤。
- 「原样路径可行（待服务器步骤）」只针对本地代码路径。写入预算缺口不推翻它，但阻塞验收执行批准。
