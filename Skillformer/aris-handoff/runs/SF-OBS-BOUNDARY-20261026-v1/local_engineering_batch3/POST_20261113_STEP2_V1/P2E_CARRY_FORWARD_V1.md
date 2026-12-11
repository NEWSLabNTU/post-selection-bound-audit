# Package 2e: carry-forward after code review PASS (2026-11-16, Taipei)

中文摘要：
- 第 2e 包代码复审 PASS（API_REVIEW_ATTEMPT14）。
  - 复审方是 claude-fable-5-2，由用户委托代替 Codex，记为同家族的临时复审，实际提供服务的模型已核对。
  - 没有阻断项。
- 冻结清单 P2E_FROZEN_SHAS_20261116.txt，21 个文件，逐个核对 OK（用户 2026-11-16 预先批准冻结）。
- 非阻断意见 1–11 的处理见下表：
  - 补充测试 p2esupp（t241p2e4）全部通过；
  - 本地 W5b 已跑；
  - 其余各项写入操作流程，不改冻结文件。

| item | closed by |
|---|---|
| NB1 no 36,000 s request through the server-side validators | p2esupp test 1 (t241p2e4): Q1 and Q1c batches at 36,000 s and an E-det pair at 16,200 s, assembled with the real stage v20 closure, are accepted by the REAL stage v20 check_batch in its own process (run_scope runs the entry and boundary checks). formal_eng_coverage_run_v3 (entry v3) contains no time references at all, by local search |
| NB2 W5 did not isolate the 7-day bound | CHAIN_S2EC/w5b_approval_windows_v1.py (local, real validate_approval): 21 rows with expiry 219 h refused by the 7-day bound alone; 16 rows with expiry 167.6 h ADMITTED; the same with the reply 2 days old refused. Record: CHAIN_S2EC/test-evidence/w5b_v1/W5B_RESULT.json |
| NB3 reference and joint-last checks unexercised | p2esupp test 2: 4 Q2b rows carry reference_run_id; a forward reference on a copied plan is refused by the dedicated check; the joint split [main + joint[:1], joint[1:]] is refused by the dedicated joint-last check |
| NB4 split_check omits the lock/gates comparison | operator procedure: before each Q2b batch's per-action review, compare the two batches' gates.json and q_lock.json pins (as life2e test_4 does); this is written into every Q2b batch's review package |
| NB5 Q1c lifecycle | p2esupp test 1: the Q1c batch at 36,000 s is generated and accepted by stage v20 |
| NB6 vacuous sources comparison | p2esupp test 3: exactly 2 entries in both chains |
| NB7 prepare CLI untested | p2esupp test 3: the CLI starts in a fresh process and prints its usage. The usage text still names prepare_step2_v2.py (predecessor docstring; cosmetic) |
| NB8 frozen s2e can still generate U-length batches at <= 21,600 s | every batch-E launch request states that chain s2ec is used (E_B1 LAUNCH_REQUEST.md summary) |
| NB9 launch request must state window, expiry, deadline, 36,000 s | E_B1 request documents carry an approval summary (old bytes in E_B1/PRE_EDIT/) |
| NB10 claims not in the supplied files | the frozen-list and re-derivation checks are recorded in the work log; the 2b suites ran in t241p2e1 on unchanged derived bytes |
| NB11 second Q2b batch from the post-A ledger | its per-action review looks at it, when it happens |
