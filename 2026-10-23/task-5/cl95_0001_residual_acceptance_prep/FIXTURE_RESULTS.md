# CL v0.95 夹具结果

`python -B -I tools\fixtures_cl95.py`（Windows Python 3.9.13，numpy 2.0.2）。全部在本地运行，**未调用 `accept_residual`**。
脚本把 `accept_residual`、`launch`、`detach`、`run` 替换成抛异常的函数，只把函数体语句按行号从源码取出单独执行；审计钩子拦截 socket 连接、子进程，以及写到 cl95 之外的文件。
标 SYNTHETIC 的值是合成值，不进草稿配置。回执只在内存中解码。

合计 45/45。

**这些夹具不能说明：** 当前树、当前账本、服务器文件现状、真实 Landlock、真实场景与检查器结果。

| ID | 类别 | 内容 | 结果 |
|---|---|---|---|
| L1 | 实值 | load_config(草稿, 实算 SHA) 通过 | 符合 |
| L2 | 实值 | acceptance 批次与顺序（0008 保留 + 0001）；batch_id 不重复 | 符合 |
| L3 | 实值 | load_config(原配置 0dc9a652) 通过（对照） | 符合 |
| L4 | 实值 | 草稿配原 SHA：拒绝 | 符合 |
| L5 | 实值 | unbound(草稿) 为空 | 符合 |
| A1 | 实值 | 第 1476–1478 行：草稿 + 候选参数 → 不拒绝 | 符合 |
| A2 | 实值 | 第 1476–1478 行：原配置 + 同参数 → 拒绝（即 CL90 缺项 1） | 符合 |
| A3 | 实值 | 0008 条目在草稿中仍可定位（以其登记值代入） | 符合 |
| A4 | SYNTHETIC | 第 1476–1478 行：错 token（合成值）→ 拒绝 | 符合 |
| A5 | SYNTHETIC | 第 1476–1478 行：错 out（合成值）→ 拒绝 | 符合 |
| A6 | SYNTHETIC | 第 1476–1478 行：错 tree（合成值）→ 拒绝 | 符合 |
| A7 | SYNTHETIC | 第 1476–1478 行：错 manifest（合成值）→ 拒绝 | 符合 |
| A8 | SYNTHETIC | 第 1476–1478 行：错 bid（合成值）→ 拒绝 | 符合 |
| A9 | SYNTHETIC | 重复 batch_id（合成配置）：load_config 无重复检查，第 1474 行取第一条——所以唯一性靠本次差分核，不靠驱动 | 符合 |
| R1 | 实值 | 回执内存解码后 SHA = c8a2e2e0… | 符合 |
| R2 | 实值 | 第 1493 行取到 close_held.result；batch_id 与 token | 符合 |
| R3 | 实值 | 第 1503–1508 行（真实回执 + 候选期望值）：problems 为空 | 符合 |
| R4 | SYNTHETIC | 第 1507 行：错期望值（合成）→ 报 tree_state 不等 | 符合 |
| R5 | 实值 | residual 含 C._tree_state 返回的全部 5 键 | 符合 |
| R6 | SYNTHETIC | 第 1509–1510 行：假设当前树等于记录（合成，不是实测）→ 无问题 | 符合 |
| R7 | SYNTHETIC | 第 1509–1510 行：当前树改变（合成）→ 报 files changed | 符合 |
| R8 | 实值 | 第 1518–1525 行（10-31 09:27 历史账本行 + 真实回执）：problems 为空；不代表当前账本 | 符合 |
| R9 | 实值 | 第 1524 行：worker_exit_proof.mode | 符合 |
| R10 | 实值 | WRITE 综合退出证明 false 与 close_held 证明是两份：WRITE 证明的 ok | 符合 |
| R11 | 实值 | 第 1503–1525 行中无任何语句读 exit_proof_WRITE | 符合 |
| P1 | 实值 | batch_cfg：compare False，走批 6 签名参照 | 符合 |
| P2 | 实值 | batch_cfg：identity_binding = start_tokens | 符合 |
| P3 | 实值 | batch_reservation(15772) = 回执 reservation_bytes | 符合 |
| P4 | 实值 | ACCEPT_EXPECT 写域只含验收目录 | 符合 |
| P5 | 实值 | ACCEPT_VERIFY 写域只含验收目录 | 符合 |
| P6 | 实值 | expect 的 product_dir 指向产物（只读） | 符合 |
| P7 | 实值 | 外壳参数（ACCEPT_* 与 WRITE 同一 shell_command；WRITE 回执记 MemoryMax=12884901888 等） | 符合 |
| V1 | SYNTHETIC | make_proof 无样本分支：verification 记 NOT_APPLICABLE → ok（合成报告） | 符合 |
| V2 | SYNTHETIC | make_proof 无样本分支：报告不是 NOT_APPLICABLE → false（合成报告） | 符合 |
| I1 | 实值 | expected_set 第 157、168 行：manifest / cbound 的 batch_id 与 schema | 符合 |
| I2 | 实值 | manifest 场景数 = 配置 anchors；键无重复 | 符合 |
| I3 | 实值 | manifest 键 = cbound 键 = A 行键（classify_d 第 197 行无「A 锚点缺场景」来源） | 符合 |
| I4 | 实值 | A 目标数 = 配置 targets | 符合 |
| I5 | 实值 | 逐锚点 start_token = manifest scenario_id；不符数 | 符合 |
| I6 | 实值 | 逐锚点 expected_timestamps_sha256 = A model_timestamps_sha256；不符数 | 符合 |
| I7 | 实值 | 逐锚点 actual_anchor_token = A；不符数 | 符合 |
| I8 | 实值 | expected_set 第 190–192 行的路径推导（按 posix 文本）与 manifest path；不符数；未验 realpath 与场景 SHA | 符合 |
| I9 | 实值 | 本批 A ego 排除行（登记数量，不预测 D）：全部只因 moving distance | 符合 |
| D1 | SYNTHETIC | classify_d：正向 ego 且仅 moving distance → 类 I 通过（合成） | 符合 |
| D2 | SYNTHETIC | classify_d：start_token 不符 → 类 II 阻断（合成） | 符合 |

## 过程登记

- 第 1 次运行：夹具脚本自身的 `exec` 作用域写错，A1 处退出（NameError）。第 2 次运行 44/45：P1 的期望值是我写错（`h5` 是 `{path, sha256}` 绑定，不是路径字符串）。都只改夹具脚本，未改任何被测源码。第 3 次运行 45/45。
- A9 是如实登记：驱动不查 `acceptance` 的重复 `batch_id`，第 1474 行取第一条。
