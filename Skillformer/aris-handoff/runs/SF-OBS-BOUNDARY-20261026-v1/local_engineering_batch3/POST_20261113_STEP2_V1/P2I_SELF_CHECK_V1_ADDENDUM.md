# Package 2i self-check addendum: executor v16i probe regression (2026-11-17)

中文摘要：
- **起因：** 代码复审 ATTEMPT58 通过，非阻断第 4 条指出：设计里写了"用新链重跑 p2gprobe"，但提交的测试记录里没有。现在补上这项测试，而不是只记成偏差。
- **新测试 p2iprobe（241）：** 在 2g 的 7 份真实探测和 4 种对抗性改动上，比较执行器 v16i 与冻结的 v16g，每份真实探测都比 4 种组合：coexist 开/关 × 带/不带 own_root。第二轮 t241p2i4 3/3 通过。
- **第一轮 t241p2i3 发现一个真实差异（如实说明）：**
  - 判定"自己的进程树"时，规则会认 supervisor 的文件名。v16i 只认 v17i 的树，不认链 s2ef（v17）的树，例如 b2 运行时的探测。
  - 对 s2ei 的批次，这是正确的行为。它带来的实际后果是：只要还有链 s2ef 的批次在跑，s2ei 的动作就会被拒绝。
  - 现在没有链 s2ef 的批次在跑（b2 已结束、已释放）。以后若两条链的批次并行，要先停下报告。
- **测试据此改为：** 把树里的 supervisor 改名为 v17i 后，v16i 的结果应与 v16g 在原树上的结果相同；v16i 遇到原来的 s2ef 树时应拒绝。产品代码没有任何改动。

## Files
| file | SHA-256 |
|---|---|
| P2I/test_p2i_probe_v1.py | dd0b489dcc7c6497c52c5349027af4849dc88c4267e986ab349b620dd8508d69 |
| ../POST_20261110_FORMAL_CHAIN_V1/run_server_tests_241p2i2_v1.py (thin layer over the unchanged p2i layer; adds p2iprobe) | 8f0d4ce4debeacba795394bcae52cc6c2a48f7e3fe83485373bda0c9389e4bd9 |
| SERVER_TESTS_t241p2i3.log (first run: 1 failure, the finding above) | 857a46cb13afe6d4dca2c66801f7a56fa7eabd60be9b0277096ba48d7500c1db |
| SERVER_TESTS_t241p2i4.log (3/3 OK) | d5b2bd4e3b0ea5e58d9095b70615bb5079fed9a689523bba956ea4c5e5b533c6 |

Probe for both runs: s241p_2i_171548 (241, CLEAR).

## Results (t241p2i4)
- **Constants:** PROBE_CHAIN and OWN_WORK are equal.
- **Fixtures without a running tree** (e2r1_p, e2r1_p2, e2ub_p, e2la_p, e2m_171322): v16i equals v16g in all 4 variants.
- **Tree fixtures** (e2m_170622, e2m_170722; b2 running under supervisor v17):
  - v16i on the tree with the supervisor file renamed to v17i equals v16g on the original, in all 4 variants;
  - v16i on the original s2ef tree with own_root refuses with "could be ours".
- **Adversarial edits of e2r1_p2:** equal refusals:
  - a second chain under another sshd → found 2 heads;
  - a missing head → found 0;
  - a non-thsxw parent sshd → refused;
  - another session's child naming WORK → "could be ours".

## Operational consequence (to carry into the Q1c batch request)
- An s2ei executor action refuses while a process tree of an s2ef batch carries our marker on 241.
- No s2ef batch is active: b2 has ended and is RELEASED, and b1 is released.
- The Q1c batch request must state this. If an s2ef tree were ever found, stop and report.
