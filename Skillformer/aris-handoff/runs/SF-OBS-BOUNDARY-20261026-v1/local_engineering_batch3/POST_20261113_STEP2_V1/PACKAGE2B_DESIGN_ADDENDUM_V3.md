# Package 2b: design addendum for batch E, v3 (2026-11-14)

中文摘要（v3）：
- **本版回应设计复审第 2 轮**（CODEX_REVIEW_ATTEMPT19，BLOCK）的唯一阻断：E-det 的"未决"状态曾承诺用原身份重试，但这与成对准入规则、工程决定 13 冲突。
- **现在的规则：**
  - 成对的两条中，任何一条训练没有完成（包括 A 层 OOM、B 层待裁定或已裁定），三元组都判"不完整"，第二段的 Q2 被阻断，按决定 13 换新身份重来（在 2b 之外）。行级的分类和重试资格照实记录，但不能借此补齐原三元组。
  - 只有两条都没开始，才整对重新排入。
  - 单跑那条（决定 13 没有提到）可以单独重新排入或按登记规则重试一次，因为单跑本来就是单独一批。
  - 证据层面的收尾（重新读回、证据读回、重读一次、确认 UNKNOWN）照常等待。
- **吸收的非阻断意见：**
  - E-nf 某类没有可评估目标时，比例记为 null；
  - 第 4.1 节"重读后证据仍不完整"的归属写对了，实现要用 closeout 的结果；
  - "只有一个停止原因会因登记事件改变"限定在 Q1；
  - Q1c 放行记录的含义写清：它不代表覆盖已完成。
- v2（c2330c5d…）原样保留。

中文摘要（v2）：
- **本版回应设计复审第 1 轮**（CODEX_REVIEW_ATTEMPT18，BLOCK）的 4 项阻断，逐项对应见第 12 节：
  1. **E-nf 的计数：** 不能用训练器的评估函数，它遇到第一个非有限批就停。改为 C10 专用的计数循环，遍历全部 V0 记录，只数预测坐标非有限的记录；分母、分类汇总都写明。
  2. **锁定表漏了失败 head 上的停止行：** 任何 head 上的停止行都写进停止原因；只要有停止行，用户裁定就不能产生锁。
  3. **等待用户裁定的 B 层 OOM 行：** 不再算作"已有结果"，而是算未决。锁定要等裁定以及裁定后的登记收尾都完成，所以登记后冻结不会取消任何合法的裁定或重试。
  4. **E-det 不完整：** 放行几条并行，与能否继续往下走，分成两件事。三条都通过两段验收、证据有效，才可能放行 2 条或 1 条；不完整就停下报告，第二段的 Q2 被阻断，按工程决定 13 换新身份重来（在 2b 之外）。
- 复审支持第 4.2 节的宽读法（每种情形都等六条），本版保持。第 4 条非阻断意见（joint 的措辞前后不一）已统一。
- v1（629a21be…）原样保留。

中文摘要（v1）：
- **这是什么：** 第 2b 包的设计，内容是让批次 E（Q 路线）能在 241 上执行，并落实用户 2026-11-14 的三项决定。这里只有设计：不写代码，不改任何已冻结文件，不授权任何服务器动作。
- **用户的三项决定**（第 1 节，原话照录）：
  1. 只有 E-det 那一对并行，其余全部串行；
  2. Q-b 加保护：只有两个主 head 都出现经验收的稳定性失败，才自动走 Q-b；只有一个 head 失败时停下，由用户决定；锁定要等六条都有结果；
  3. 在 E 里补 1e-4 覆盖：q=full × 两个主 head × 种子 1001–1003，共 6 条。
- **怎么落实：**
  - 名单出新版本 e_roster_v2，新增第一段的覆盖段 Q1c（6 条，不进锁定判定）；
  - 锁定工具出新版本 lock_q_grid_v3，打开保护规则，并接受用户对"单 head 失败"的书面裁定（只能选共同 Q-b；分 head 网格要另做修订）；
  - 每份计划只认第一把锁（写一次的登记）；
  - 新增三个本地工具：E 计划生成、Q1 结果汇总、锁登记；
  - E-nf 只读评估入口（C10）；
  - 第 2a 链扩展成 E 用的新版本，与正在使用的 2a 冻结字节并存，校准批次和它的读回继续走 2a。
- **joint 身份：** 仍待用户决定。按现有设计，Q 的 joint 行只在第二段（Q2a/Q2b），入口在没有用户决定记录时拒绝它们。所以第一段（Q1 + Q1c）不必等这项决定；第二段只含主行的批次也可以先跑；含 joint 行的批次批准之前必须定（v2 统一措辞）。
- **待复审确认的解读：** 第 4.2 节"锁定要等六条都有结果"的适用范围。

## 1. Basis
**User decisions, 2026-11-14T10:13:32Z** (Taipei 18:13; application record time). Each is the user's selected option of the AskUserQuestion call; the question and the option text are quoted verbatim.

- **Parallelism.**
  - Question: "How much parallelism should batch E and later batches use on GPU0? The only measured pair on 241 ran at about one third of the combined single-run speed, and time-limit truncation has been the most expensive failure so far."
  - Answer: "只 E-det 并行，其余串行 (Recommended)".
  - Option text: "Only the E-det pair runs 2 at once; batch E (incl. Q stage 1) stays serial; E stage 2 and the formal grid use 2 lanes only if E-det releases them by its registered rule."
- **Q-b protection.**
  - Question: "If the six Q stage-1 runs fail on only one head while the other head's three runs all pass, what should happen? The current rule switches both heads to the lower Q-b grid automatically, which can favour half of the predicted pattern."
  - Answer: "加保护：停下由我决定 (Recommended)".
  - Option text: "Auto Q-b only when both heads have accepted stability failures; one-head failure gives STOP_REPORT, and you choose common Q-b or per-head grids from V0-only evidence; the lock waits for all six runs."
- **E additions.**
  - Question: "Which optional additions should go into batch E? Under Q there is no evidence at 1e-4 yet (L at 1e-4 without QK failed), and any numeric failure among the 72 formal runs blocks limited_support. Each addition changes the frozen roster (new version, re-review)."
  - Answer: "补 1e-4 覆盖 (Recommended)".
  - Option text: "Add Q runs at 1e-4: full × both main heads × seeds 1001–1003 (6 runs) to E."
- **Joint identity under Q** (the fourth question): not decided. The user asked to survey public platforms before any revision; that survey is separate (PUBLIC_PLATFORM_*.md) and does not bear on this matter.

**Governing texts** (where a summary here differs, the original governs):

| text | SHA-256 (prefix) |
|---|---|
| FORMAL_GRID_CHAIN_DESIGN_V5.md (sections 2, 3: C7, C10) | 64c923b4 |
| DELEGATED_DECISIONS_V5.md (D3 rules 1-7, E-det, E-nf; D6) | ea07d1aa |
| PACKAGE2_DESIGN_ADDENDUM_V2.md (design PASS, CODEX_REVIEW_ATTEMPT14) | a8cec68e |
| ENGINEERING_DECISIONS_V1.md (decisions 7, 8, 13-17) | 2cb26547 |
| e_roster_v1.py (frozen) | dc6f6b58 |
| lock_q_grid_v2.py (frozen; HEAD_DISCORDANT_STOP hook disabled) | 46c08464 |
| P2A_FROZEN_SHAS_20261114.txt (frozen 2a chain) | — |

**Recording.** The three decisions are entered in AMENDMENT_REQUEST.md as one "用户决定（2026-11-14）" entry, in the same form as the 2026-11-13 entries: verbatim words, time, scope, what does not change. They change the delegated D3/D6 text, so they also go into the step-2 preregistration write package, which the user confirms once. The record does not touch the contract, the confirmatory hypotheses, data roles, U, B or the retry rule.

## 2. Scope and coexistence with package 2a
- **2a stays frozen and in use.** The calibration batch a4_s2u_ce286e9e_b1, its readbacks r1-r3, its C7 evidence readbacks and the U bundle all use the frozen 2a bytes (P2A_FROZEN_SHAS_20261114.txt). Nothing in 2b edits a 2a file, the running stage v19 or the 2a ledger plan folder.
- **E uses new versions only.** Every changed module gets a new file name. Old and new modules have distinct names, so both chains can sit on the server and locally without shadowing (stage v19 keeps importing e_roster_v1; stage v20 imports e_roster_v2).
- **One ledger producer per plan.** LEDGER_S2/<plan8>/ is owned by the ledger version that ran register_plan for it; t0 names that version. attempt_ledger_v1 keeps the calibration plan. attempt_ledger_v2 takes E plans and refuses a plan folder that v1 registered, and the reverse. There is still one history producer per row.
- **Docstring fixes carried from 2a** (P2A_CARRY_FORWARD_V1 item 2) apply to the new versions prepare_step2_v2 and runner v26. The frozen 2a bytes keep their wording.

## 3. Roster v2: the 1e-4 coverage segment
**e_roster_v2** is e_roster_v1 with one added segment. Everything else is unchanged, including the calibration roster functions and constants and the readings R17A-C.

- **Segment `Q1c`, branch Q, not lock-gated:** six rows (q full, head ∈ {raw_waypoint, output_only_frozen_D}, lr 1e-4, seed ∈ {1001, 1002, 1003}, updates U, role `main`). The rows follow the user's words exactly, so no reading is needed.
- **Segments and paths:**
  - SEGMENTS["Q"] = (Q1, Q1c, Q2a, Q2b, Edet_Qa, Edet_Qb);
  - PATHS["Q"] = ((Q1, Q1c, Q2a, Edet_Qa), (Q1, Q1c, Q2b, Edet_Qb));
  - EXPECTED_COUNTS["Q1c"] = 6; EXPECTED_ROLE_COUNTS["Q1c"] = {main: 6}.
- **No identity collision** (checked by the import-time self-check):
  - Q-a path: no other full-q row at 1e-4.
  - Q-b path: the full rows of Q2b are at 3e-4 (low_end_reference) and 3e-5 (low_end), so none is at 1e-4.
- **Grid.** GRIDS["Q1c"] = {main: (1e-4,), joint: ()}. Its only learning rate is 1e-4. The registered branch grids Q_A and Q_B, the fallbacks and LOCK_DECISIONS are unchanged.
- **Plan schema.** The plan schema becomes skillformer_e_plan_v3. A v1-roster tool refuses a v3 plan by schema, and a v2-roster tool refuses a v2 plan, so a plan can never be read against the wrong roster.
- **Meaning.** Q1c rows are E engineering evidence like every other E row. They never enter the Q lock, formal learning-rate selection, U or B.

**Gates and handling** (e_attempt_schema_v2 and eng_gates_v3 import roster v2; their rules are unchanged):
- Q1c rows get the numerical and learning gates (D3 rules 2 and 3) and the result classes of rule 5.
- An accepted failure on a Q1c row falls under D3 rule 7: stop and report, no automatic tuning. eng_gates_v3 `outside_q_first_segment` treats Q1c as outside the first segment; only Q1 is the lock's input.
- A Q1c stop does not change the lock.
- **Stage-2 gate (v2, mechanical; generalized from review B4).** prepare_step2_v2 and common v26 admit a stage-2 batch only if every Q1c row is ACCEPTED_PASS, or each other Q1c row is named in a pinned user decision record that lets stage 2 proceed:
  - schema skillformer_user_decision_v1, matter "q1c_stop_proceed";
  - exact keys {schema, matter, e_plan_sha256, run_id, history_sha256, decision "PROCEED_TO_STAGE2", user_words_verbatim, decided_at_utc};
  - bound to that row's current history SHA, so a later ledger event invalidates it.
  A pending or unstarted Q1c row needs either its closeout or such a record. Rule 7's stop and report always happen first. The record only lets stage 2 proceed; it never changes the row's class, the lock or any E result. It must answer an actual user decision about that row. It does not establish that the coverage is complete, does not discharge remaining Q1c work, does not authorize a retry, and never turns missing evidence into a pass; the row stays reported as it is. Removing any of the six coverage runs from E would need an explicit change to that obligation (a new user decision and amendment entry), never an inference from PROCEED_TO_STAGE2.

**Order inside stage 1** (D6, high to low, the two heads of a seed adjacent): the six Q1 rows at 1e-3, then the six Q1c rows at 1e-4.
- They may share one batch or use two batches, chosen at batch approval. Execution is serial either way (section 5).
- Stage v20 pauses after any verified failure (as v19). A Q1 failure therefore leaves the later rows NOT_STARTED_PAUSED. A continuation batch requeues them under their original identities (design 2a section 3.7).

## 4. Q lock v3 with the user's protection
### 4.1 Rule (lock_q_grid_v3)
- HEAD_DISCORDANT_STOP becomes a registered constant `True`, citing the user decision record. It is no longer a hook that a caller could switch.
- The six Q1 classes are recomputed exactly as in v2: eng_gates_v3.classify_segment from the approved plan, the U approval, the ledger histories and the rulings. Q1c rows are not inputs.
- **Row sets** (v2 changes the definitions; review B3):
  - F = rows with ACCEPTED_STABILITY_FAILURE;
  - P = rows with ACCEPTED_PASS;
  - W (awaiting an authorized ruling) = rows whose class is OTHER_STOP_REPORT with stop_reason MEMORY_LIKE_USER_RULING, i.e. a tier-B memory-like failure without a registered ruling. For Q1's main rows, it is the only approved stop reason that a later registered event (the user's ruling) can change (this claim is limited to Q1; a low-end row can also change when its reference resolves): REGISTERED_OOM makes the row INFRA_RETRY_ONCE within the registered single retry, and NOT_OOM makes it MEMORY_LIKE_RULED_NOT_OOM;
  - H (closed stops) = all other rows in a stop class that are not in F: OTHER_STOP_REPORT with any other stop_reason (INFRA_RETRY_SPENT, MEMORY_LIKE_RULED_NOT_OOM, TIME_LIMIT, CONFIGURATION, OTHER_FAILURE), and class EVIDENCE_INCOMPLETE whose reread is used (stop_reason EVIDENCE_INCOMPLETE_AFTER_REREAD; v3 correction: this reason belongs to class EVIDENCE_INCOMPLETE, not OTHER_STOP_REPORT). The implementation takes membership from eng_gates `closeout(class, rereads)` == STOP, never from the STOPS constant alone, so EVIDENCE_INCOMPLETE with rereads 0 is O and with the reread used is H. Q1 rows are all main rows, so the low-end classes cannot occur. No registered event remains for an H row; only a separate user decision outside this tool could address it;
  - O = all other rows (PENDING classes, and EVIDENCE_INCOMPLETE with its reread unused);
  - U = O ∪ W (not yet resolved).
- **Decision** (rows are taken in order; every case lists ALL H rows, on either head, under the reasons; review B2):

| case | decision |
|---|---|
| U non-empty | UNRESOLVED. O rows close out by the registered means (requeue NOT_STARTED, settle UNKNOWN, the one registered OOM or disconnect retry, readback again); W rows wait for the user's tier-B ruling and then for whatever registered closeout that ruling opens. Then recompute |
| U empty, F has rows on both main heads | Q-b; every H row is listed under `reported_stops` |
| U empty, F on one head only, H empty | STOP_REPORT, reasons exactly [`head_discordant` (head named)]. With U and H empty, the other head's three rows are necessarily in P |
| U empty, F on one head only, H non-empty | STOP_REPORT, reasons `head_discordant` plus every H row with its head and stop_reason, whether the H row is on the failing head or on the other head |
| U empty, F empty, all six in P | Q-a |
| U empty, F empty, H non-empty | STOP_REPORT with every H row (as v2) |

- **Non-stability outcomes never switch the grid** (unchanged).
- **Tier-B OOM:** rulings stay inputs bound by SHA. Neither OOM tier is a stability failure (unchanged).

### 4.2 Reading to confirm: "the lock waits for all six runs"
- **What this design does.** It applies the user's words to every case. No lock, decided or STOP, is built while any Q1 row is unresolved (U = O ∪ W), so the first row of the table governs before the others. The reviewer supported this broad reading in round 1 (non-blocking item 2); the user's confirmation is still asked. It never delays an operational stop or its report: a W or H row is reported when it appears, and only the lock waits.
- **What changes against the frozen v2 hook.** The hook returned Q-b at once when both heads had failures, even with unresolved rows. That followed the registered sentence "the other runs need not be waited for".
- **Why the change.** It is conservative, and it matches the text the user chose. The decision itself cannot change once both heads have failures: more failures keep Q-b. Waiting only completes the evidence.
- **Costs:**
  - after a pause, a continuation batch must finish the remaining Q1 rows before stage 2 can start;
  - an UNKNOWN or an unevidenced pending launch on a Q1 row, which 2a never clears (P2_DESIGN_CARRY_FORWARD_V1 item 6), keeps the lock UNRESOLVED even when both heads have already failed. It is reported, and any recovery is the user's matter.
- **Alternative** (narrower reading): apply the wait only to the one-head case, where the other head's results decide between Q-b and STOP_REPORT. The reviewer and the user are asked to confirm one reading. This design implements the broad one until then.

### 4.3 User ruling after a head-discordant STOP_REPORT
- **The pending record.** A head-discordant STOP_REPORT is written as a pending record (schema skillformer_q_grid_lock_pending_v3). No gate accepts it.
- **Evidence shown to the user** (V0-only, as the option text says): q1_results_collect_v1's report (section 6.2), with the six Q1 classes, their V0 curves and gate values, and the six Q1c results when they exist. Nothing from B, A or any test split is read.
- **The ruling record** (schema skillformer_q_lock_ruling_v1) has exact keys:
  {schema, contract_id, matter "q_head_discordant", e_plan_sha256, pending_lock_sha256, decision, user_words_verbatim, decided_at_utc}.
  - decision "COMMON_Q_B": lock v3 builds a decided lock with decision Q-b. The lock binds the ruling SHA in `user_ruling_sha256` (null for machine decisions). verify_lock recomputes the pending record, requires its SHA to equal the ruling's pending_lock_sha256, and then requires byte equality of the lock.
  - decision "PER_HEAD_GRIDS_AMENDMENT": no lock is built. Per-head grids are not in any roster. They need an amendment entry, roster v3 and a new review, all outside 2b. The plan stays blocked at the lock.
- **Limits.** A ruling is accepted only with these two decisions, and only for a pending record that satisfies all of:
  - its reasons are exactly [`head_discordant`];
  - its H set is empty (lock v3 recomputes H from the bound histories and rulings, and does not take the pending record's word for it);
  - its U set is empty.
  A ruling never produces Q-a and never overrides an H row; H rows stay separate stop matters for the user. A pending record with `head_discordant` plus any H row is refused for every decision.
- **LOCK_KEYS v3** = v2's keys plus `reported_stops` and `user_ruling_sha256`.

### 4.4 One lock per plan: q_lock_registry_v1 (engineering decision 7)
- **Storage:** LEDGER_S2/<plan8>/QLOCK/. `lock.json` is written exclusively (create-new) with its record `lock_registration.json`: plan SHA, lock SHA, lock tool SHA, ruling SHA or null, and the time.
- **Rules:**
  - pending records are kept write-once as p<n>.json and never registered as a lock;
  - registering a byte-identical lock again is a no-op that returns the same SHA;
  - a byte-different lock is refused (stop and report);
  - a lock whose plan SHA differs from the folder's plan is refused.
- **Frozen inputs after registration:** the lock binds each Q1 row's history SHA and rulings SHA. Once a lock is registered:
  - verification uses those bound inputs, never later live state, as the 2a continuation snapshot does;
  - a later tier-B ruling or any other new ledger event on a Q1 row is refused by q1_results_collect_v1 and by attempt_ledger_v2, and is reported.
  - **Why this removes no lawful path** (review B3): a decided lock exists only when U is empty, so no Q1 row is in O or W at registration. Every tier-B ruling, and the retry or other closeout a REGISTERED_OOM ruling opens, completes before registration. The remaining rows are P, F or H, and none of these has a registered event left. The one-lock rule and the registered single retry are unchanged.
- **Consumers:** prepare_step2_v2 reads the registered lock for every lock-gated segment. bindings_s2_v2 and common v26 require the pinned lock SHA to equal the registered one before a stage-2 launch is admitted. On the server, stage v20 checks the binding (lock_q_grid_v3.check_lock_binding, as v2 does). The full recomputation stays local.

## 5. Parallelism (user decision)
**Batches E-det releases** (E stage-2 Q2 batches; the formal grid later): max_parallel 2 is admitted only when the authorization pins a DETERMINISM_REPORT with release 2 for the same plan.
- **Producing the report:** edet_report_v3 (edet_report_v2 with roster v2 and the new plan schema; rule unchanged) computes the report locally from accepted C7 evidence. prepare_step2_v2 recomputes it and refuses a mismatch; stage v20 checks the pin consistency only.
- **Same path:** the report's E-det segment must be the E-det segment of the registered lock's decision (Edet_Qa for Q-a, Edet_Qb for Q-b). A report from the other path is refused.
- **The formal grid** is outside 2b. Its package must apply the same rule.

**Batch kinds and their limits** (enforced by prepare_step2_v2, common v26 and stage v20):

| batch | max_parallel |
|---|---|
| Q1, Q1c, any continuation of them | 1 |
| E-det pair (edet_pair_a, edet_pair_b) | 2, with `edet_pair_parallel_authorized: true` from the approval; the approval cites the user decision record |
| E-det solo | 1 |
| E stage 2, Q2a or Q2b rows (lock-gated) | admitted only with an E-det triple state COMPLETE_VALID (below); then 1, or 2 if E-det released two lanes |
| E-nf (C10) | 1 (one job) |

**Stage-2 order:** E-det pair batch, then E-det solo batch, then C7 for all three, then the triple state and edet_report_v3, then (only if COMPLETE_VALID) the Q2 batches. Q E-det is lock-gated (reading R17A), so it runs after the lock and before the Q2 rows.
**Progression is separate from concurrency** (review B4). Q2 admission needs two independent results:

1. **E-det triple state**, computed by prepare_step2_v2 from the ledger (current versions) through eng_gates_v3.classify_segment on the locked path's E-det segment, together with the report's evidence validity:
   - **COMPLETE_VALID:** all three rows are ACCEPTED_PASS (both acceptance stages; D3 rules 2 and 3 at the 960-update horizon), and edet_report_v3's evidence stages 1-3 pass, i.e. reproducibility is evaluated and not `not_established`.
   - **Evidence closeout versus training recovery (v3; review round 2 B1).** The triple state separates two things:
     - **evidence closeouts,** which complete the evidence of an attempt that already ran: a transport reread, an awaiting evidence readback, EVIDENCE_INCOMPLETE with its reread unused, an UNKNOWN to settle;
     - **training recovery,** which would need a new training attempt.
     A training recovery can keep the existing triple only where the frozen composition rule (e_roster_v1.check_edet_batch: the pair together at max_parallel 2, or the solo run alone at max_parallel 1) and decision 13 ("a pair member fails, is not started, or its recorder close fails: E-det restarts under a new user-approved identity; a decided row is never re-admitted") both allow it.
   - **Pair members** (edet_pair_a, edet_pair_b). The pair is one unit:
     - **Both members never started** (the pair batch admitted neither: NOT_STARTED with no training attempt on either): requeue the pair together under its existing identities. This is PENDING. No row is decided, and the composition rule holds.
     - **Otherwise,** any pair member whose last training attempt did not complete gives INCOMPLETE, whatever its class: NUMERIC, a gate failure, a closed stop, a tier-A OOM (INFRA_RETRY_ONCE), a tier-B memory-like failure awaiting a ruling or ruled either way, or never started while its partner ran. Retrying that member alone breaks the pair composition, and re-running the completed partner would re-admit a decided row.
     - **Row facts are unchanged.** The classifier's row classes and retry eligibility stay as computed and are reported; a tier-B ruling is still requested and recorded for the row's classification and disclosure. None of them makes the existing triple recoverable. Recovery is decision 13's separately approved new-identity procedure, outside 2b.
   - **The solo member** (edet_solo; decision 13 names only pair members). The solo batch is the solo run alone at max_parallel 1, and a solo retry or requeue under its existing identity is composition-valid and re-admits no decided row. So:
     - never started: requeue alone (PENDING);
     - tier-A OOM within the registered single retry (INFRA_RETRY_ONCE): retry alone through a continuation (PENDING);
     - tier-B awaiting a ruling: PENDING until the ruling. REGISTERED_OOM leads to a retry alone within the single retry (PENDING); NOT_OOM is a closed stop (INCOMPLETE);
     - NUMERIC, a gate failure, any closed stop, INFRA_RETRY_SPENT, or recorder evidence missing after its reread: INCOMPLETE.
     The solo window must still be disjoint from the pair window, which a later solo attempt satisfies by construction. edet_report_v3 checks it as v2 does, so a violation is caught.
   - **COMPLETE_VALID / PENDING / INCOMPLETE:** COMPLETE_VALID as above. PENDING when no member is INCOMPLETE and at least one evidence closeout or permitted solo or whole-pair recovery remains. INCOMPLETE otherwise, including report evidence that does not validate once all three rows are ACCEPTED_PASS. The state is recomputed after each closeout.
2. **Concurrency release:** for COMPLETE_VALID only, edet_report_v3's rule (a)-(c) gives release 2 or release 1. A COMPLETE_VALID triple that misses bitwise identity, throughput or overlap gives release 1: Q2 proceeds serially, and the reproducibility label is recorded (e.g. "seed-level reproducible").

**Handling by state:**
- **COMPLETE_VALID:** the Q2 batches may be prepared, with max_parallel equal to the release (still capped by the user's decision: 2 at most).
- **PENDING:** no Q2 batch.
- **INCOMPLETE:** no Q2 batch. Accepted failures are stopped and reported (D3 rule 7, which applies to E-det rows). Decision 13's restart under a new user-approved identity is the only way forward; it is outside 2b, so the E stage-2 path stays blocked until the user decides and a reviewed restart procedure exists.
- **Release 1 never means permission to proceed.** prepare_step2_v2 and common v26 require a pinned triple-state record showing COMPLETE_VALID before any Q2 batch, whatever max_parallel it asks for.

## 6. New local tools
### 6.1 make_e_plan_v1
- **Inputs:**
  - the U approval: u_approval_check_v2 on the compute_u_v4 output, the user's U confirmation and the amendment v6.1 excerpt (all pinned);
  - the roster v2 tool SHA.
- **Output:** the whole-branch plan, skillformer_e_plan_v3, branch Q, attention qk_rms. It carries the rows of every Q segment from e_roster_v2.expected_rows, including both stage-2 lists and both E-det segments, generated in code and never hand-filled.
- **Run ids** (^[a-z0-9_]{1,24}$, plan-wide distinct): `<seg>_<h>_<q>_<lr>_<seed>`.
  - seg ∈ {q1, q1c, q2a, q2b, edqa, edqb};
  - h ∈ {r, o, j};
  - q ∈ {f, eo, em};
  - lr ∈ {1e3, 3e4, 1e4, 3e5};
  - seed ∈ {1001, 1002, 1003};
  - E-det rows use `<seg>_pa`, `<seg>_pb`, `<seg>_so`;
  - low-end rows add the suffix `_lo`; low-end references add `_lr`.
  - The longest id (q2b_o_eo_3e5_1001_lo) is 20 characters.
- **Registration:** the plan is registered once with attempt_ledger_v2.register_plan. Every row of every segment gets an explicit empty history, including the path not taken. Rows of the path not taken stay empty and are reported as "not on the locked path".
- **Checks:** the plan must pass e_roster_v2.check_plan_roster and formal_eng_coverage_run_v3's plan checks.
- **Before use:** the plan is approved by the user (DD5 D3) before any E batch.

### 6.2 q1_results_collect_v1
- **Reads:** the ledger's current versions (chain verified) of the six Q1 rows and the six Q1c rows, and the registered tier-B rulings.
- **Runs:** lock_q_grid_v3.build_lock, plus the user's ruling when one exists.
- **Writes, write-once, under Q1_RESULTS/<n>/:**
  - the canonical lock or pending record;
  - a canonical results record: per row, class, history SHA, gate values, and the verified V0 curve points taken from the accepted C7 evidence;
  - a Chinese report for the user.
- **Registers** a decided lock through q_lock_registry_v1.
- **Never reads** B, A, test splits or snapshots (D7).

### 6.3 q_lock_registry_v1
As in section 4.4.

## 7. E profile of the chain (package 2a extended)
New versions, each derived from its 2a predecessor. A derive script reproduces each derived file byte for byte, as in P2A_BUILD_PARTS, and the diff is limited to the changes listed here.

| role | 2a (frozen, stays for calibration) | 2b (E) |
|---|---|---|
| roster / schema / gates / lock | e_roster_v1, e_attempt_schema_v1, eng_gates_v2, lock_q_grid_v2 | e_roster_v2, e_attempt_schema_v2, eng_gates_v3, lock_q_grid_v3 |
| E entry | formal_eng_coverage_run_v2 | formal_eng_coverage_run_v3 (imports the v2/v3 modules; Q1c not lock-gated; joint gating unchanged) |
| E-det report | edet_report_v2 | edet_report_v3 |
| stage | a4_remote_stage_v19 | a4_remote_stage_v20: closure pins the new modules and the C10 entry; purposes engineering_coverage_E (plan v3) and enf_readonly_eval; calibration purpose removed; max_parallel per section 5 |
| ledger / prepare | attempt_ledger_v1, prepare_step2_v1 | attempt_ledger_v2 (E identities through schema v2; plan-folder ownership), prepare_step2_v2 (E batches: Q1/Q1c, continuation, E-det, Q2 with lock and registry, release report, E-nf plan) |
| chain | common/gate/runner v25, supervisor v16, accept v16, remote v17, executor v15, accept_evidence_v1, bindings_s2_v1, walk_s2_v1 | common/gate/runner v26, supervisor v17, accept v17, remote v18, executor v16, accept_evidence_v2, bindings_s2_v2, walk_s2_v2 (only the pin cascade, the E profile and the E-nf kind change) |
| U path | compute_u_v4, build_u_inputs_v1, u_approval_check_v2 | unchanged (E reads the approval; nothing in 2b touches U) |

**common v26 profile `stage2_e`:**
- **Names:** entry a4_s2e_<plan8>_b<n>; plan folder a4_s2e_plan; bundle <entry>_bundle; readbacks _r1..r3; evidence readbacks _e1..e4; attempt ids s2_k<k>_<run_id> as in 2a.
- **Admission:** 2a's ledger rules unchanged (no pending launch, requeue-eligible, fresh attempt id, frozen continuation snapshot). In addition:
  - lock-gated segments need the registered lock (section 4.4);
  - joint rows need a pinned joint decision record (entry v3 refuses them otherwise; prepare_step2_v2 refuses earlier). Joint rows go last in D6 order, so the Q2 main-row batches can run before the decision; the joint rows wait for it;
  - max_parallel follows section 5;
  - the batch storage cap is re-derived per engineering decision 14; if a Q2b batch would exceed it, Q2b splits into two separately approved batches.
- **Bundle:** the 2a bundle with stage v19 and supervisor v16 replaced by stage v20 and supervisor v17, plus stage v20's closure and the C10 files.

**C7 for E** (accept_evidence_v2, logic unchanged):
- It returns only RETURNED_PATHS. For COMPLETE rows that includes the recorder files, which E-det's bitwise comparison and D3 rule 3 need.
- The ledger stage-2 transitions are 2a's.
- E classes are computed only after both stages, by eng_gates_v3.

## 8. C10: E-nf read-only evaluation entry
**Plan.** prepare_step2_v2 writes an E-nf plan from the ledger (current versions only) after the last E batch's C7. Its targets come from FORMAL_GRID_CHAIN_DESIGN_V5 section 2.5 and DD5 D3:
- COMPLETE_ACCEPTED rows: the product checkpoint training/checkpoint.pt. Its SHA is the stage-1 observed SHA, which C7 bound to the completion receipt and the provenance. Category PRODUCT.
- FAILED_ACCEPTED rows with a valid prefix product: training/prefix/prefix_best_checkpoint_u<N>.pt. Its name, size and SHA come from the accepted prefix curve returned by C7 (artifacts v8 validates {name, sha256, bytes, best_update}). Category CALIBRATION_PREFIX_ONLY, diagnostic only.
- Rows with neither, or never started: listed as unevaluable with the reason (failed before the first evaluation, or not started). Rows on the path not taken are not E rows and are not listed.

**Entry** formal_enf_eval_v1 (a gate, executing nothing itself) and stage v20 purpose enf_readonly_eval run one job.
- **For each target:**
  - verify the file's size and SHA before loading; a mismatch makes that target UNEVALUABLE_PIN_MISMATCH, and the job continues;
  - load it with the model configuration of the run's request;
  - count non-finite records with the C10 counting loop below.
- **C10 counting loop** (review B1). trainer v8's `evaluate` is not used: it raises at the first batch with a non-finite prediction or a non-finite running ADE, so it cannot give a full-V0 count. The frozen trainer and its fail-stop stay unchanged.
  - **Reused unchanged from trainer v8** (imported, not copied): model construction and checkpoint loading as the run's request specifies, `pack_inputs`, `model.eval()`, `torch.no_grad()`, EVAL_BATCH, and the V0 record order and inputs of the training data path.
  - **Loop:** for every batch start in range(0, N, EVAL_BATCH), including the final partial batch:
    - predict with `model.predict(pack_inputs(batch, device))`;
    - per record, compute `bad_r = any(~isfinite(prediction_r))` over all of that record's predicted coordinates;
    - add the batch's bad records to the count, and continue to the next batch whatever the count.
  - **Time limit:** trainer v8's `check()` budget hook is not used. The action's time limit is enforced by stage v20's supervised deadline and process timeouts, as for every job; a job stopped by it returns no report and is a failed action, never a partial count.
  - **No ADE:** there is no ADE and no running total, so arithmetic overflow cannot stop the loop or count a record. A record whose coordinates are all finite is finite, even if its error to the truth would overflow.
  - **Completeness:** the loop must visit exactly N records, with N = the number of V0 records in the pinned V0 role. It verifies records_examined == N at the end; otherwise the target is UNEVALUABLE_INCOMPLETE_PASS. A per-target exception (load or predict) makes that target UNEVALUABLE_ERROR with the exception type and message; the job continues with the next target.
  - **Per target:** {numerator = the bad record count, denominator = N, proportion = numerator / N as an exact fraction string plus a float}.
  - **Per category** (PRODUCT, CALIBRATION_PREFIX_ONLY): number of evaluated targets, the sum of numerators, the sum of denominators (= evaluated targets × N), and the pooled proportion = sum of numerators / sum of denominators, or null when the category has no evaluated target (never 0, and no division by zero). A per-target proportion exists only for evaluated targets. Targets with any non-zero numerator are listed by run id. Unevaluable targets are counted and listed separately and never enter a denominator.
- **What it never writes:** training outputs, checkpoints or the ledger. It writes only its own output directory: NONFINITE_V0_REPORT.json, the counts and proportions per category plus the unevaluable list, and a provenance record.
- **Access:** it reads V0 and the pinned checkpoints only. No D0 beyond what model construction needs (the codec asset), and no B, A or test data.
- **Execution:** one job, max_parallel 1, with a GPU cap from the approval. It returns through a stage-1-style readback of its two output files; no C7 step is needed.
- **Outcome:** any proportion above 0 is reported to the user (D3). For COMPLETE rows the trainer already fail-stopped on non-finite V0 predictions at every scheduled evaluation, so a non-zero product count would itself be a reproducibility finding and is reported as such.

## 9. Tests (all on 241, CPU, nice 10, four threads; probe first)
1. **Roster v2:** the self-check; the Q1c rows; no collision in either path; v1 and v2 refuse each other's plan schema; calibration constants identical to v1.
2. **Lock v3, one case per table row,** each through classify_segment from real ledger histories:
   - failures on both heads with U empty give Q-b;
   - failures on both heads with U non-empty give UNRESOLVED (the reading of section 4.2);
   - a one-head failure with the other head all passing gives STOP_REPORT head_discordant;
   - a one-head failure with an H row on the other head gives STOP_REPORT with both reasons;
   - **same-head H** (review B2): raw = [stability failure, OTHER_STOP_REPORT (OTHER_FAILURE), pass], output = three passes. Expected: STOP_REPORT whose reasons are head_discordant plus the raw H row. The test checks the full reason list and the H set, not only the decision;
   - **opposite-head H:** raw = [failure, pass, pass], output = [OTHER_STOP_REPORT (TIME_LIMIT), pass, pass]. Same checks;
   - all six passing give Q-a;
   - H rows only give STOP_REPORT;
   - a Q1c failure does not change the lock.
   - a Q1 row with EVIDENCE_INCOMPLETE and rereads 0 is in O (UNRESOLVED); after the used reread it is in H.
3. **Rulings:**
   - COMMON_Q_B on a pure head-discordant pending record (reasons exactly [head_discordant], H and U empty) gives a decided Q-b lock bound to the ruling; verify_lock recomputes it.
   - Refused: a ruling on another pending record; COMMON_Q_B on both the same-head-H and the opposite-head-H records of test 2 (the ruling refusal is checked, not just the decision); the decision PER_HEAD_GRIDS_AMENDMENT (no lock); any attempt to reach Q-a by ruling.
3b. **Tier-B rows before registration** (review B3): failures on both heads, and a third Q1 row with a tier-B memory-like failure and no ruling (W).
   - The lock is UNRESOLVED, nothing is registered, and the W row is reported.
   - With a REGISTERED_OOM ruling, the row becomes INFRA_RETRY_ONCE; the continuation retry is admitted within the registered single retry; after it closes, the lock decides and registers.
   - With a NOT_OOM ruling instead, the row becomes H (MEMORY_LIKE_RULED_NOT_OOM), and the lock decides Q-b with it under reported_stops.
   - After registration, a further ruling or ledger event on a Q1 row is refused.
   - A second retry after REGISTERED_OOM is refused (registered limit).
4. **Registry:** first registration; identical re-registration; a byte-different lock refused; a pending record never registered; a lock for another plan refused; a stage-2 launch with an unregistered or different lock refused by common v26.
5. **Parallelism:**
   - refused: Q1 or Q1c at 2; the E-det pair without authorization; a Q2 batch at 2 without a release-2 report, or with a release-1 report or another plan's report;
   - admitted: the E-det pair at 2 with authorization; a Q2 batch at 2 with a matching release-2 report and a COMPLETE_VALID triple state.
5b. **E-det progression** (review B4), each case separately:
   - a failed pair member (accepted NUMERIC failure);
   - an unstarted pair member (NOT_STARTED_PAUSED);
   - missing recorder evidence (EVIDENCE_INCOMPLETE after its reread, and a recorder close failure).
   Each gives INCOMPLETE: no Q2 batch is admitted at either 1 or 2 lanes, and the stop is reported. A pending evidence readback gives PENDING, with no Q2 batch.
   Round-2 cases (v3):
   - pair_a with an accepted tier-A OOM (INFRA_RETRY_ONCE) and pair_b completed: INCOMPLETE. Q2 is refused at 1 and 2 lanes. No continuation listing pair_a alone, or pair_a with pair_b, is generated, and a hand-made one is refused by prepare v2 and by stage v20's composition and continuation checks. pair_a's row class INFRA_RETRY_ONCE is still reported;
   - pair_a with a tier-B memory-like failure, pair_b completed: INCOMPLETE before the ruling. After a REGISTERED_OOM ruling it stays INCOMPLETE, with the same refusals; the ruling is recorded on the row;
   - both pair members never started (pair batch refused for GPU): PENDING; a pair continuation at max_parallel 2 under the existing identities is admitted;
   - solo with a tier-A OOM: PENDING. A solo-alone continuation retry is admitted, and after it completes and its C7 is accepted the triple is COMPLETE_VALID (report windows still disjoint). A second solo OOM gives INFRA_RETRY_SPENT and INCOMPLETE;
   - solo tier-B ruled NOT_OOM: INCOMPLETE. Contrast: a valid, complete triple with throughput 1.1× (or overlap 83 %) gives COMPLETE_VALID with release 1, and Q2 batches are admitted at 1 lane only.
6. **make_e_plan_v1:** the plan passes check_plan_roster; run ids within limits and distinct; every row registered with an explicit empty history; a hand-edited plan is refused.
7. **Stage 1 end to end** (real producer synthetic outputs, as life1): Q1 and Q1c in one batch; a Q1 NUMERIC failure pauses the batch; the continuation requeues the rest; the lock waits; then it decides.
   Q1c stage-2 gate: a Q1c NUMERIC failure blocks every stage-2 batch; a pinned q1c_stop_proceed record bound to that row's history admits it; the same record after a new ledger event on the row is refused.
8. **C10:**
   - the three categories; a pin mismatch; nothing written outside the output directory (directory listing before and after);
   - **counting loop** (review B1), with a synthetic model:
     - non-finite predictions in several separated batches (the first, a middle and the last batch) are all counted, and the loop never stops early;
     - a final partial batch is visited, and records_examined equals N;
     - finite predictions far from the truth (an error whose sum overflows float64) count as zero non-finite records;
     - a single NaN coordinate in one record counts that record once;
     - an exception in one target leaves the other targets evaluated;
   - the per-category pooled numerator and denominator.
9. **Walk:** the real executor on a policy copy, through upload, launch, readback, evidence readback, E-nf launch and readback, to the SSH boundary. Probe, clock and action calls are counted separately.
10. **2a untouched:** the frozen 2a SHAs still verify (sha256sum -c), and the 2a suites ledger1, prep1, ubuild1, chain1 and life1 pass unchanged.

## 10. Engineering decisions proposed here (for review)
1. A new Q1c segment, rather than more Q1 rows, so the lock's six-row input and its roster SHA stay as registered.
2. Q1c rows use role `main`; the segment carries the purpose, which avoids a new role in the schema.
3. Plan schema v3 separates v1-roster and v2-roster plans.
4. Plan-folder ownership by ledger version, so each plan keeps one history producer.
5. The broad reading of "the lock waits for all six runs" (section 4.2), until the reviewer and the user confirm one reading.
6. A ruling can only turn a pure head-discordant stop into common Q-b. Per-head grids are an amendment matter.
7. E-nf returns through a stage-1-style readback, without C7: its outputs are two small files written by the job, not training evidence.
8. For Q1's main rows, only stop_reason MEMORY_LIKE_USER_RULING counts as awaiting a ruling (W). Every other OTHER_STOP_REPORT reason is a closed stop (H) with no registered event left. A future stop reason that a registered event can change must be added to W by a reviewed version.
9. The E-det triple state (COMPLETE_VALID / PENDING / INCOMPLETE) is a separate pinned record. The release count never stands in for it.

## 11. Still the user's
- Joint identity under Q: before any stage-2 batch with joint rows (Q2a and Q2b both have them).
- The reading of section 4.2.
- After a head-discordant stop: the ruling.
- The E plan; each batch's windows, storage and approval; every server action; the write package; anything about B.

## 12. Review round 1 (CODEX_REVIEW_ATTEMPT18): finding to fix
| finding | fix |
|---|---|
| B1 full-V0 non-finite count | section 8: C10 counting loop (no ADE, every record, completeness check, numerator, denominator, pooling); test 8 |
| B2 H rows on the failing head dropped | section 4.1: every H row on either head is listed in the reasons; section 4.3: a ruling needs reasons exactly [head_discordant] with H and U empty; tests 2 and 3 (same-head and opposite-head H, ruling refusal checked) |
| B3 pending tier-B ruling frozen as final | section 4.1: W (MEMORY_LIKE_USER_RULING without a ruling) is unresolved with O; section 4.4: registration only with U empty, so no lawful event is removed; engineering decision 8; test 3b (REGISTERED_OOM and NOT_OOM) |
| B4 incomplete E-det used as permission | section 5: triple state separate from the release; INCOMPLETE blocks Q2 and keeps rule 7 and decision 13; engineering decision 9; test 5b |
| B4 generalized: stops never pass silently | section 3: a mechanical stage-2 gate on Q1c stops (ACCEPTED_PASS or a pinned, history-bound user record per row); section 8: a time-limited E-nf job returns no partial count; test 7 |
| NB2 broad reading | kept; operational stops are still reported at once (4.2) |
| NB4 joint wording | Chinese summary aligned with section 7 (main-row Q2 batches may run before the decision) |

## 13. Review round 2 (CODEX_REVIEW_ATTEMPT19): finding to fix
| finding | fix |
|---|---|
| B1 E-det PENDING promised a same-triple training retry | section 5: evidence closeout separated from training recovery; any pair member that ran without completing gives INCOMPLETE (decision 13 route, outside 2b), with row facts kept; whole-pair never-started requeue; solo requeue and retry alone under the composition rule; test 5b round-2 cases |
| NB1 zero evaluated targets | section 8: pooled proportion null |
| NB3 EVIDENCE_INCOMPLETE_AFTER_REREAD placement; scope of the W claim | section 4.1 corrected; membership from closeout(); claim limited to Q1; engineering decision 8; test 2 adds rereads 0 (O) and reread used (H) |
| NB5 meaning of the Q1c proceed record | section 3: it does not establish coverage completion, discharge work, authorize a retry or convert missing evidence; removing coverage runs needs an explicit change |
