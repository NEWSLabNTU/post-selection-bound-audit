# Package 2f: carry-forward after code review PASS (2026-11-16)

中文摘要：
- 第 2f 包代码复审 PASS（CODEX_REVIEW_ATTEMPT43，GPT-6，无阻断项）。Codex 用提交的派生脚本独立重建了 10 个文件，逐字节一致。
- 已按用户批准冻结（"Yes, proceed with 2f"：代码复审通过后冻结）：P2F_FROZEN_SHAS_20261116.txt，26 个文件，逐个核对通过。复审时的 15 个文件在复审之后都没有改动。
- 非阻断意见的处理见下表。都不改冻结文件：第 5 条只影响恢复工具最后打印的摘要，策略和账本的写入都是对的，所以记录下来，在恢复时人工核对。

| item | handling |
|---|---|
| NB1 reconstruction and hashes verified | none needed |
| NB2 remote boundary; shim proves launch/preflight integration, not training | stated as such in every later record |
| NB3 ledger and recovery close the gap | none needed |
| NB4 the b2 helpers in p2fgate and the walk do not run gate open; the executor walk does | later reports describe the helpers as init/conflict/admission/registration checks only; a future regression may route the post-finisher batch through the executor |
| NB5 recover_nonstart_v1 reports resume=null on an R2/R3 continuation even when the policy keeps a resume record | reporting only (policy and evidence correct). Operator rule: after any recovery run, read the policy entry's nonstart_recovery.resume directly instead of the CLI summary's resume field. If the tool is ever revised, return the validated existing pin and add a resumed-after-stale-probe case |
| NB6 t241p2fa also contains the earlier 2f test-code failures | t241p2fa is cited only for the unchanged 2b/2e suites |

Frozen chain for batch E from now on: CHAIN_S2EF (executor v16f, gate/runner/common v26f, remote v18f, supervisor v17, ledger v2f writer for proven withdrawals; prepare v2c and stage v20 unchanged). Chains s2e and s2ec stay frozen and are no longer used for new batch-E launches.

Next (user decision "Yes, proceed with 2f"):
1. dry run of recover_nonstart_v1 on copies of the live b1 records, policy and ledger, with a real read-only probe as input;
2. Codex per-action review of the dry run and of the exact real command;
3. the real recovery run (local; fresh probe at most 30 min old);
4. a new Q1 batch b2 through chain s2ef, its Codex per-action review, delegated approvals, actions.
