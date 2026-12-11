# C 的 R1 与两份执行草案 · Claude 交付复审请求 V1

依据是 Claude Opus 5.5（Anthropic，cross-family，非 fresh）的 C 复审 PASS，0 blocking。原件 `CLAUDE_DETACHED_LAUNCH_DELIVERY_REVIEW_V1.md` 的 SHA-256 为 `90298864fd181369ffbc0bb8454c90133a4597b264f270c98e889e83fc6830d2`。本次仅实现 R1，旧交付 manifest 的 35 个 pin 已逐项复核一致。

## R1

- v9 common/gate/runner 使用 v2 remote 和验收器。readback 必须由本地绑定的 training request 和远端校验同一 SHA 的 training request 同时确认 `diagnostic_observation=true`。legacy 及普通任务不读取这两个文件。
- 仅新增 `progress/progress.jsonl`（≤2 MiB）与 `progress/nonfinite.json`（≤1 MiB）。完成原任务判定后才尝试读取。逐文件回传原字节、大小和 SHA，归档时复验。超限、不稳定、缺失或不可读的可选文件不改变任务结论。传输中出现越权项或 SHA 不符会拒绝传输验收。路径逐级拒绝 symlink。`last_validation_state.pt` 不在许可集合。
- 未来诊断 readback 的单次批准必须写明两文件范围和完整同账号 environ 识别范围。为了容纳两文件的 base64 和原封套，诊断 readback 的总回传编译上限单独为 68 MiB，plan 仍须明确限额。legacy 草案仍是 64 MiB，诊断训练 task 仍是 60 MiB。

## 两份尚未授权的草案

| 动作 | 计划 SHA-256 | 批准文本 SHA-256 |
|---|---|---|
| `R1_DRAFTS_V1/LEGACY_READBACK_PLAN_DRAFT_V1.json`，`a4_raw_legacy_readback_20261106_v1` | `6ed49e5ea9cf29e8d3349ecc91b99bb61e1aef074b08cc52ce2a704c8c403fd1` | `LEGACY_READBACK_APPROVAL_REQUEST_DRAFT_V1.md` · `ab92b15db704c1e36d69cd9000a8f36cbd86dc51e804b34058f2839d65e1b48b` |
| `R1_DRAFTS_V1/DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V1.json`，`a4_raw_diag_task_20261106_v1` | `364b5af2152367d2efc3f7c3d4caf794ac1c0d97f7f5a964029d21df4bf9b410` | `DIAGNOSTIC_RAW_LAUNCH_APPROVAL_REQUEST_DRAFT_V1.md` · `bf4a062317de5066bfbdd266f7f9aba8da38888dd0885891f9d7c85b0e679eee` |

诊断 launch 仍被真实旧 raw 的占用阻挡。它还需要新诊断静态包的 38 项精确 upload PASS。清单与预期 policy 结果见 `R1_DRAFTS_V1/DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json`，没有生成可执行上传批准。训练请求保持旧 raw 的四个数据清单 pin、codec-1 pin、阶段计划、训练参数和限额。诊断结果不参与 U，也不解锁 output_only。

## 测试和复审重点

- Windows `test-evidence/R1_1793979983311784400/SUMMARY.json`，SHA-256 `e1997a9608fdd456da4ea67da56b45da47048ac5ebd5c65b528705d050289b06`。由两份实际草案机械构造测试副本，用真实 v9 gate/runner 各到一次注入的 SSH Popen。旧 raw 合成终态经 close、record-result、reconcile。缺包和旧占用两个反例均在 open 被拒绝。另覆盖 R1 字节和 SHA 归档、篡改、额外文件和 legacy 越权拒绝。
- WSL `test-evidence/R1_WSL_1793979998239493944.json`，SHA-256 `369413b189ac5ae12fd1e780921b8ec0534fe133bf1fe7f63f26dbcad864d70d`。真实 v2 readback handler 读取合成临时文件。两个精确边界、原字节、普通及 legacy 拒绝、超限与 symlink 排除均通过。移除可选证据后任务终态一致。
- 请核对诊断授权和双端白名单、可选证据与终态判断分离、两个草案的前驱和限额。请区分 blocking 和 non-blocking，注明审查者身份、模型家族及会话是否 fresh。

这次仅做本地准备。无服务器连接、远端读取或任务启动。真实 policy SHA-256 仍为 `3906a2b9139df5087bcfedb8b5f81a04d422ea17edede6e4d21a3e05c9364bf7`，旧失败证据、科学参数和 `read2-final-20261105-hold` 保留，U 未冻结。
