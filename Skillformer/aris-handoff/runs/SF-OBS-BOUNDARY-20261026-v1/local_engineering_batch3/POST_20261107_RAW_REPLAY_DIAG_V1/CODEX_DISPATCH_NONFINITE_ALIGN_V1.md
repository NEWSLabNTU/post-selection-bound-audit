# 派发：非有限步处理向原版对齐（AMENDMENT 起草与本地实现），以及 occupancy 收尾

日期：2026-11-07。本派发只涉及本地工作，不包含任何服务器动作。

## 依据

| 文件 | 说明 | SHA-256 |
|---|---|---|
| `USER_NONFINITE_DECISION_VERBATIM_20261107_V1.md` | 用户决定"向原版对齐"的原文摘录 | `72f02e6f…` |
| `CLAUDE_SOURCE_AUDIT_REVIEW_V1.md` | 源码审计复审，PASS，含 A1：原版 Lightning 第 166 行调用 `clip_grad_norm_(parameters, clip_val)`，默认不报错 | `48fcbd1c…` |
| `CLAUDE_CLEANUP_SCAN_REVIEW_V1.md` | 清理扫描复审，PASS，含 N11–N13 | `a9573c81…` |
| `CLAUDE_RAW_REPLAY_DIAGNOSIS_V1.md` | raw 重放诊断 | `8d8b9393…` |

## 任务一：AMENDMENT 起草（只写文本，不写预注册）

在 `AMENDMENT_REQUEST.md` 中把 2026-11-07 条目更新为"用户已选方向 A，待批准具体文本"，补入 A1 的证据（文件路径与行号），并给出预注册的**精确 diff 草案**。语义如下：

1. **元素级检查。** 每步 backward 后，先检查全部梯度元素。任一元素为 NaN 或 ±inf，按现行规则判 FAILED 并停止。这比原版更严格，予以保留。
2. **总范数溢出。** 若全部元素有限，就调用 `torch.nn.utils.clip_grad_norm_(params, 5.0, error_if_nonfinite=False)`，与 Lightning 原样一致。总范数因溢出变成 inf 时，系数为 0，该步梯度被清零，**照常**执行 `optimizer.step()` 和 `scheduler.step()`，与原版相同。
3. **loss 非有限。** 若 loss 为非有限值，仍判 FAILED。
4. **逐次记录。** 每一个清零步都要记录：步数、总范数，以及每个参数张量的范数中排前 10 的。运行结束时报告清零步的总数。**不得**另加阈值式停止规则，那会构成新的协议。
5. **适用范围。** 适用于 S6 网格的全部臂，以及此后所有登记训练，包括 A4 的 raw 重跑和 output_only。codec-1 已在旧规则下验收，且未遇到非有限步，其验收保持有效，并在 AMENDMENT 中如实说明。
6. **合同版本。** 参照此前 K freeze 写入预注册的流程（用户批准的写入步骤），说明这次修改是在 v1 内写入预注册，还是需要新合同版本。依据 AGENTS.md 与 contract 原文给出判断，交用户决定。我此前对用户说的是"形成新版本合同"，以原文依据为准，如有出入请指明。
7. **其他差异不在本次范围。** OneCycle、batch、TF32 等其他登记差异，本次不改动。

## 任务二：本地实现（准备好即可，不部署）

- 新建训练器版本，例如 `formal_s6_train_v4.py`，以及对应的 run 和 boundary 新版本，实现上述语义。旧版本全部保留。
- 用 CPU 合成测试证明以下几点：
  - 无溢出时，结果与 v2 逐位一致；
  - 人为构造"元素有限、总范数溢出"的梯度，结果与 Lightning 相同：梯度变为 0，AdamW 照常更新，且与直接调用 `clip_grad_norm_(error_if_nonfinite=False)` 逐位一致；
  - 元素出现 NaN 或 inf 时判 FAILED；
  - 清零步被记录。
- WSL 测试用服务器同款 conda Python。

## 任务三：occupancy 收尾（N11、N13）

- **N13：** 交付 reconcile 的真实应用工具（或 apply 模式）。工具须绑定用户批准原文、`CLAUDE_CLEANUP_SCAN_REVIEW_V1.md` 的 SHA 和当前 policy 的 SHA；独占地保存修改前快照并写审计；用原子替换写入，写入后核对只改了那两个字段、且全锁未被破坏。附上批准文本草案。只在本地执行，不联网。
- **N11：** 在 WSL 上用真实 `/proc` 和真实子进程跑 supervisor v6 的扫描生命周期，覆盖三种情形：正常退出；出现 unknown 后又清掉；unknown 持续到 TERM。

## 交付

提交 `NONFINITE_ALIGN_DELIVERY_REQUEST_V1.md`，内含：AMENDMENT 条目的 diff、预注册 diff 草案、实现与测试证据、reconcile 应用工具与批准草案、N11 证据。交 Claude 复审。

## 禁止

- 写入预注册或合同；
- 连接服务器；
- 运行任何新训练；
- 释放 `read2-final-20261105-hold`；
- 在用户批准前修改真实 policy。
