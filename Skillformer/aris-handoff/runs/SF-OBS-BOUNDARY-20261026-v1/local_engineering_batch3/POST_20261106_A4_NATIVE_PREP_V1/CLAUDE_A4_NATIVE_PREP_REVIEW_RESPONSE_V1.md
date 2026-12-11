VERDICT: PASS（第二阶段本地草案，0 个草案阻断项）。执行前还有两处工具改动必须先完成（E1、E2），资源限额由用户决定。

## 已核对

1. manifest 共 83 处 pin，全部通过。真实 policy 当前为 `49a6a18a…`（与之前不同，是 codec-1 两个条目登记后的变化）；预注册 `d9d617a7…` 没有变。
2. codec-1 前驱的五个 SHA 与验收记录（`ce3ba71c…`）完全一致。静态包与 v6 相比只替换了 `phase_plan.json`，其余 30 项不变。raw 和 output_only 各有独立的 task 根目录，output_only 依赖 raw 先 PASS。四个清单、K、H=19,200、U 规则都继承自上一阶段。
3. 走查（Codex 的证据，我核对了索引和 SHA）：真实 gate v4 和 runner v4 在 policy 副本上依次走完 upload → raw → output_only，每一步各触达一次注入的 Popen；真实 v6 preflight 两臂都通过；6 个篡改用例都以 exit 2 被拒。
4. 资源测算：本机 RTX 4050 用的是 torch 2.7.1+cu128，与服务器环境的版本相同。测得 reserved 峰值约 6.06 / 6.07 GiB；训练每步约 0.66 s，验证每批约 0.16 s。

## 执行前必须完成的工具改动（属于第 2 级，修完交 Claude 复审）

**E1 产物上限。** native 的 checkpoint 约 30.7 MB，加上 record IDs 约 9.3 MB，再加逐步日志，合计超过 common v4 编译时写死的 32 MiB 上限。
修改要求：把编译时的 output 上限提高到 48 MiB，return 上限保持 64 MiB 不变；每个任务的实际上限仍由 plan 指定并经用户批准。checkpoint 必须照常回传，不能为了凑上限而不回传，以保证本地验收证据完整。

**E2 stderr。** 本机运行时出现了 PyTorch 的 `UserWarning: The PyTorch API of nested tensors is in prototype stage …`。服务器用的是同一个 torch 版本，大概率也会出现。现在 remote 的规则是只要 stderr 不为空就判失败，结果会是几个小时的训练跑完后才被判为失败。
修改要求：在 remote 的 task 子进程检查里加一个**精确白名单**，只在以下条件全部成立时才放行：
- child 的 exit code 为 0；
- stderr 不超过 4 行，每一对行由两行组成：第一行匹配 `^.+:\d+: UserWarning: The PyTorch API of nested tensors is in prototype stage and will change in the near future\.$`，紧接着的第二行必须是缩进的源码回显，并且包含 `nested`；
- stderr 原样保留，计算 SHA 后放进回传封套，summary 中标记 `stderr_allowlisted`。

其他任何 stderr 内容一律按原规则判失败。不得用 `PYTHONWARNINGS` 或 `warnings.filterwarnings` 修改训练代码（远端使用 `-I`，`PYTHONWARNINGS` 本来也不生效），也不得放宽到其他告警。
测试：上面这种告警加 exit 0 → PASS，并且 stderr 被保留；多出一行任何其他内容 → 失败；告警加 exit 2 → 失败；改动告警措辞 → 失败。

改动版本依次为 common v5、remote v5、runner v5、gate v5（只改导入），stage v6 和训练模块不动。改完后在 policy 副本上走真实入口：upload → raw → output_only，raw 那一步回传合成的 44 MiB 封套。

## 资源限额（Claude 的建议，由用户决定）

| 项 | Codex 建议 | Claude 建议 | 理由 |
|---|---|---|---|
| 显存 cap（每臂） | 8,192 MiB，启动要求空闲 ≥ 10,240 | **7,168 MiB，启动要求空闲 ≥ 9,216** | 实测 reserved 6.07 GiB，7,168 仍留约 1.1 GiB 余量。OOM 通常发生在前几步（FLOPs 计量和首批训练），即使失败，损失也只有几分钟，重开一个新 task 的成本也低。门槛低 1 GiB，在共卡环境下更容易启动。服务器是 Blackwell 架构，cuBLAS 的 workspace 可能比本机大，这一点照实披露。 |
| 时限（每臂） | 36,000 s（10 h） | 同意 | 按本机速度估算单臂约 5.7 h；5090 在共卡条件下的实际速度未知。设长时限不会额外占用资源，但静默窗口需要覆盖约 10.2 h。 |
| output / return | 44 MiB / 60 MiB | 同意 | 依据实测的 checkpoint 大小和 record IDs；需要先完成 E1。 |

今天两次测得的空闲显存分别是 5,813 MiB 和 7,997 MiB，按这两个数值，两种 cap 都启动不了。native 能否启动取决于别人释放显存，可能要等到晚上或夜里。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；会话不是 fresh；本次只读本地文件。
