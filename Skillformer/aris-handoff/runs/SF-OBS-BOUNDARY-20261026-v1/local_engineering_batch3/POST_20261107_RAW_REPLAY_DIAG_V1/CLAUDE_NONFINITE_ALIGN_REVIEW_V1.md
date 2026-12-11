# Claude 复审：非有限步方案 A 与历史 occupancy 收尾 V1

- 审查对象：`NONFINITE_ALIGN_DELIVERY_REQUEST_V1.md`（`78405e10…`）、manifest（`10a02de5…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS（无 blocking）

## 已复核

1. **文件与基线。** manifest 列出的 35 个文件 SHA 全部一致。真实 policy 为 `1479ef79…`，真实预注册为 `d9d617a7…`，两者均未改动。
2. **预注册 diff。** 草案只在 `gradient_clip` 之后插入 `nonfinite_step_handling` 一个对象，语义与派发一致。我用 Python 逐字节插入，保留原文件的 CRLF 行尾，得到 SHA `b321a1e4…`，与 Codex 给出的候选 SHA 一致，JSON 解析正常。
   - 注意：patch 文件是 LF 行尾。如果直接用 GNU `patch` 应用，得到的是 `7635c3e5…`，与候选不符。正式写入时必须按字节插入，并核对候选 SHA（见 N14）。
3. **合同版本。** 现行预注册**从来没有登记过** `error_if_nonfinite`，它只出现在 `formal_s6_train_v2.py` 第 106 行的实现里。也就是说，登记文本对非有限步本来就没有规定，这次是补上一条明确规则。确证性核心、预算公平、选择规则、失败记账都不变。所以我同意 Codex 的建议：在 v1 内修订预注册，按 K freeze 的先例走"用户批准后写入"的流程。我此前对用户说的"形成新版本合同"不准确，在此更正。最终由用户决定。
4. **训练器 v4。** 与 v2 对比，只有梯度处理这一处改动，其余沿用 v2：
   - 每步先拒绝非有限 loss（这一检查原本就有），再在裁剪前拒绝任何非有限的梯度元素；
   - 元素全有限时，调用与 Lightning 相同的 `clip_grad_norm_(…, 5.0, error_if_nonfinite=False)`；
   - 只有总范数为 +inf 时，才记录清零事件，并以 fp64 计算 top-10 参数范数；
   - optimizer 和 scheduler 照常推进。
5. **本地复跑。**
   - WSL 中用服务器同款 conda Python 3.9.25 加 `-I -B`、仅 CPU，运行 `test_nonfinite_align_wsl_v1.py`：7 项全部 OK。其中包括无溢出时与 v2 逐位一致，以及溢出时与 Lightning `clip_grad_by_norm` 原方法逐位一致（源码 SHA `9651372f…`，第 163 行）。
   - 本机运行 `test_raw_replay_cleanup_apply_v1.py`：OK，真实 policy 前后不变。
6. **N11。** 我没有复跑，依据交付的证据 `WSL_N11_FINAL.txt` 认可：
   - 真实 `/proc`、真实子进程：正常退出为 1 轮；短暂 unknown 为 8 轮后清掉；持续 unknown 为 45 轮，末轮距 TERM 1.23 s，留出了写入余量。watchdog 均为 `CLEARED` 或 `NOT_NEEDED`。
   - 测试中的 pid 很小，说明运行在 PID namespace 里。这不影响扫描逻辑的验证。
7. **N13 应用工具。**
   - 审批必须是 `AUTHORIZED`，且 `test_only` 与目标一致；本复审中须有独立的 PASS 行；`user_approval_verbatim` 须与模板逐字一致。
   - 执行流程：先取独占锁，写入前快照和准备审计；原子替换前再次核对 SHA；替换后核对只改了两个字段、目标以外的字节不变、全锁仍在。

## Non-blocking

- **N14　预注册写入工具必须按字节操作。** 正式写入预注册时，使用按字节插入、保留 CRLF 的工具，写入前后都核对 SHA：写入前为 `d9d617a7…`，写入后必须为 `b321a1e4…`。不要用 GNU `patch`。
- **N15　清零事件在 provenance 中重复存放。** 清零事件已经逐条写入 `gradient_norm_zeroed.jsonl`，provenance 里又存了一份完整列表。在 lr 1e-3 这类极端格子里，如果清零步很多，provenance 可能接近产物上限。建议下个版本的 provenance 只保留计数、首末步和日志 SHA。本次 raw 和 output_only 预计清零步很少，不阻塞。
- **N16　尚未在 GPU 上验证。** 新训练器还没在 GPU 上跑过。部署进新 bundle 时，需要另行交付绑定，包括清零日志的回传约定，并沿用 N12 的 unknown 措辞。
