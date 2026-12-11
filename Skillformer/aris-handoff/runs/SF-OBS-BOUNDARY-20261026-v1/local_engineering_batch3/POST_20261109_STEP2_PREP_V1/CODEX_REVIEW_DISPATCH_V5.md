【请发到前四轮复审（gpt-6.1-sol）所在的同一个 Codex 会话，作为第 5 轮复审】

# 第 5 轮复审：第 4 轮 5 个阻断项的修复

合同 `SF-OBS-BOUNDARY-20261026-v1`。作者 Claude Opus 5.5（Anthropic），2026-11-09 晚，由用户转交。请在回复开头写明模型名称和推理强度。

- **范围：** 只读。不运行训练，不连接服务器，不修改任何文件，也不修改合同、预注册或 policy。
- **第 4 轮回执：** 已原样存档于 `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT4/RESPONSE_TEXT.md`（`5ccdeb8a…711b`）。
- **作者的核对结论：** 第 4 轮的 5 项全部成立，没有异议。
- **送审前已自查：** 每一项都先推广成一类问题，再列出反例，写明每个反例在哪里处理，见 `SELF_CHECK_ROUND5.md`。
- **测试：** 全部在实验室服务器上运行，没有任何一项在本机运行。
- **版本：** 所有修复都写成新版本文件，旧版本保留。

## 修复对照

| 第 4 轮 | 修复 | 位置 |
|---|---|---|
| 1 U 裁定与 Q 第一段 | **U 的三条路径：**<br>• 正常（COMPUTED）：用户记录写明预算上限 U_max 和 U，gate 核对 U = min{t ∈ qualifying : t ≤ U_max}，预算内没有合格值就拒绝；<br>• 待裁定：每个未定的 t_k 都要有逐项裁定，按裁定重算合格集合，再走正常路径；<br>• U_UNDETERMINED：E 不能开跑；要继续只能修订预注册，gate 层面的裁定不能代替。<br>**Q 第一段：**<br>• 只有 6 条都 COMPLETE_ACCEPTED 并且都通过门槛，才走 Q-a；<br>• 有一条经验收的稳定性失败（NUMERIC 类的 FAILED_ACCEPTED，或 COMPLETE_ACCEPTED 但没过门槛），就走 Q-b；<br>• 其余情况先按登记规则收尾（重排、确认终态、对有证据的 OOM 或断连重试一次、重新 readback）；收不了尾的停下报告，例如没有 OOM 或断连证据的 OTHER 失败。<br>E 的其他 run 出现这类 OTHER 失败，也停下报告。 | `DELEGATED_DECISIONS_V4.md` D3；`FORMAL_GRID_CHAIN_DESIGN_V5.md` 第二节；`STEP2_AMENDMENT_DRAFT_V5.md` 第五节第 2 条 |
| 2 E-det 的共同计时 | • trainer v7 写入 `training_started_at_utc` 和 `training_finished_at_utc`；<br>• 并行的一对按同一个墙钟窗口计算吞吐：1,920 / (较晚的结束 − 较早的开始)，不再把两条各自的速率相加；<br>• 两条的训练区间重叠要不少于各自时长的 90%；<br>• 放行要同时满足：三条逐位一致、并行吞吐 ≥ 1.2 倍单条、重叠达标；时间戳缺失或重叠不足，就维持单条；<br>• 你给的 100 s / 240 s 反例已写进文档，并列入测试。 | 设计 v5 第二节第 4 条；测试 6c |
| 3 C7 两段之间的状态与早期失败 | • 第二段改为新的动作类型 `task-evidence-readback`：要求目标已释放、终态已登记（与 task-readback 的前提相反）；不做 reconcile，不改变占用；只读取第一段结果中登记的文件清单。<br>• 新增**合法缺档表**（按失败阶段）：失败发生在 step0_evaluation 时，可以没有 step-0 行，因此第 0 步评估出现非有限值也能成为 FAILED_ACCEPTED；应有的文件缺失、被截断或 SHA 不符，判为 EVIDENCE_INCOMPLETE，可以重新取证，但不重跑训练。 | 设计 v5 C7；测试 6b |
| 4 探测单次消费统一 | `warm_stop_v5`：在第一次 SSH 之前，独占创建 `<probe>/USED_BY.json`，与 executor v13 用同一个标记，同时拒绝 v4 的旧标记。两个方向的复用都已测试：执行驱动用过的探测，这里拒绝；这里用过的，执行驱动会拒绝；同一个探测也不能跨目标使用。 | `POST_20261108_DIAG_BATCH_V1/warm_stop_v5.py`、`test_warm_stop_v5.py` |
| 5 信号路径 | `warm_stop_v5` 改为在服务器端运行 Python（我们环境中的 `python -I -B -`）：<br>• 读 /proc 时区分 EXITED 和 UNREADABLE；领头进程或任何一个条目 UNREADABLE，都不发信号，也不宣告清场；<br>• 每个信号都经 pidfd 发出：先打开 pidfd，再复核起始时间、组、会话、uid 和命令行，然后才发；所有成员都绑定并复核通过后才发第一个 TERM，任何一个不通过就一个信号都不发；<br>• 成员的命令行必须属于预热进程的固定集合；<br>• TERM 之后新出现的子进程，只有在父进程是仍然存活的已绑定成员时才会被 KILL；孤儿进程不发信号，等它自行退出。<br>沿用 a4_detached_process_v3 的 syscall 回退（434/424）：**服务器环境的 Python 没有 `os.pidfd_open`。这是在服务器自测 t2121 时发现的：程序在第一次绑定时就报错退出，没有发出任何信号。** | 同上 |

**非阻断项：** 估算工具中"两条并行按 /2 折算"的假设，等 E-det 实测之后再更新并写明，这次不改版本。字节预算、字段名和时间戳的序列化方式，按你的意见留到实现和代码复审阶段处理。

## 关于 t2121 留下的 dummy 进程

第一次自测 t2121 失败后，三个 dummy 进程组还留在服务器上，作者用修好的 v5 把它们停掉了，三组都是 STOPPED_AND_RESCAN_EMPTY。

这次清理有一处偏离流程，如实说明：
- 清理前做过一次新鲜探测，但自动检查把 3 行 dummy 的子进程（`tail -f /dev/null`、两个 `sleep 2`）判为未知，因此没有写出 INSPECTION；
- 作者人工核对，这 3 行的父进程分别是 dummy c、a、b 的 shell；
- 清理是直接调用 `stop_or_check` 完成的，没有经过"探测 CLEAR"这一关；每个进程组都核对了身份，信号全部经 pidfd 发出；
- 记录：`warmstop5_selftest_t2121_cleanup/METHOD_RECORD.json`，其中写有 `process_note`。

## 文件与 SHA-256（路径相对于 `.../local_engineering_batch3/`）

| 文件 | SHA-256 |
|---|---|
| `POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V4.md` | `41a25487e8560d2de602bb47969aa722427d5b46073da00f1ca52539a808b1b6` |
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V5.md` | `94ab50721a98b36aac1a983984aa64748b1e86aea0c3efca992e67dba69203b5` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V5.md` | `64c923b42f43c12e5c05c994706c764fbe948734471612c8a211a685735672d3` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V5.md` | `b0d82697920562dff61bb1b5241da1ad9ac61c78e5bfc16aa125d7b6f843c938` |
| `POST_20261109_STEP2_PREP_V1/SELF_CHECK_ROUND5.md` | `76d9b6ef3225f1af4892e46a0917ca4e2864c942d765e1a56392fca747198781` |
| `POST_20261108_DIAG_BATCH_V1/warm_stop_v5.py` | `a8fcde332f1ba286c38ead7144e9003537b83700ba4941d654c964c8fb3662a1` |
| `POST_20261108_DIAG_BATCH_V1/test_warm_stop_v5.py` | `e7e0ea4f7967f60d9551c69037039b6d86d9c5abe1c4e3b5662acff68b75e1e0` |
| 服务器单元测试，第一次，10 项（回退加入之前）：`.../SERVER_TESTS/v52121/METHOD_RECORD.json` | `a957b2c602bf12b875fe2f20abb82fdb6e89e86a9188c51a5b2419c8a3c6109d` |
| 服务器单元测试，11 项，含 pidfd 回退：`.../SERVER_TESTS/v5c2123/METHOD_RECORD.json` | `d9fd2b9aea1c878a1b3492755721f513378faa5a4f6b4ff996fe426c698fea38` |
| 第一次自测 t2121 失败（缺少 pidfd_open，未发信号）：`.../SERVER_SANITY/warmstop5_selftest_t2121_ws5_20261109T212126/METHOD_RECORD.json` | `3f6f7b0f3c2687eaa659bde81a8f6032b438bf21512b0592fa79f8ce57a664bf` |
| t2121 dummy 清理记录：`.../SERVER_SANITY/warmstop5_selftest_t2121_cleanup/METHOD_RECORD.json` | `7897fc5d0b5db5036ba5d956d36586123b1985a9ae1d9f123979bf32d7901f64` |
| 自测 t2123，13 项全部符合预期：`.../SERVER_SANITY/warmstop5_selftest_t2123_ws5c_20261109T212336/METHOD_RECORD.json` | `ab2479057aba4e39e94c83d6c65c1b47b30c0ef1573bb02774999549d902cb0b` |
| 真实 D0 预热进程的只读核对，check 模式，未发信号（组内只有 timeout、warm.sh、`sleep 120`）：`.../SERVER_SANITY/warmstop5_check_w0658_chk5_20261109T212441/METHOD_RECORD.json` | `5e522d79f1562eef3a5ef9e7036706c8a6ecefdbc35ef1b83a96c674dbeb99c6` |
| 参考：`aris-handoff/AMENDMENT_REQUEST.md`（新增了决定记录 v4 的指针） | `3933fc5762899d2579b8a1061e65103616d07a2fad73f27572b8140a4f5f53e5` |
| 参考：`aris-handoff/config/preregistration.json`（未改动） | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

## 请复审

1. 第 4 轮的 5 项是否都已修好？修复本身有没有引入新的问题？
2. `SELF_CHECK_ROUND5.md` 的反例有没有遗漏，或者处理位置写错的？
3. 你认为 `warm_stop_v5.py` 能否用于停止真实的 D0 预热进程？
4. 设计层面是否还有会让实现失败的缺口？只属于实现细节的，请标为非阻断，留到代码复审阶段。

请在回复末尾给出 `VERDICT: PASS` 或 `VERDICT: BLOCK`；如有阻断项，逐条写明文件、行号或章节、原因和修正方法。
