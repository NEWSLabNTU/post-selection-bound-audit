# Package 2f: batch-E launch fix and recovery from a proven non-start, design V1 (2026-11-16)

中文摘要：
- **起因：** 见 E_B1/INCIDENT_E_B1_LAUNCH_V1.md。冻结的 remote v18 会拒绝所有批次 E 的发射（控制文件里带 gates.json），并且拒绝发生在写入之前；而执行链没有路径消除这种"发射待定"。
- **核实发现第二个缺口（同样在冻结的第 2b 包）：** 即使是设计好的 LAUNCH_REFUSED 加"从未启动"证明那条路，门也只释放占用、不撤回账本里的发射，因为账本禁止撤回已发出 SSH 调用的发射。所以服务器只要在启动前拒绝一次，相关行就会一直卡住。
- **修法（第 2f 包，派生，不改冻结文件）：**
  1. remote v18f：batch_controls 放行 task_spec.json 和 common 的 EXTRA_CONTROLS；launch() 在写入前的任何拒绝，都改为 LAUNCH_REFUSED 并附从未启动的证明（任务根目录不存在，从未启动带标记的子进程），与已有的 preflight 路径相同；
  2. attempt_ledger_v2f：新增"已证明未启动的撤回"。只有附上钉住的证明记录时，才允许撤回已发出 SSH 调用的发射；没有证明的情形一律照旧拒绝；
  3. gate v26f：对 LAUNCH_REFUSED 加证明的发射，在释放占用的同时，用证明逐条撤回待定的发射；
  4. 恢复当前卡住的 b1：一个单独的本地恢复工具，读取钉住的证据（发射的 SUMMARY 与 stdout：写入前拒绝；r1 读回：task_root_absent；一份新的只读探测：没有我们的进程），经过复审的策略写入器把 b1 的占用改为 RELEASED_NEVER_STARTED，并在账本里撤回 6 条待定发射。
- **执行链 s2ef**（由冻结的 s2ec 派生）：remote v18f、gate v26f、common v26f，以及引用它们的 runner、accept、accept_evidence、executor、bindings；supervisor v17 不变。
- **测试：**
  - 在 241 上，用真实生成的批次 E 发射载荷（带 gates.json），跑真实的 remote launch 到 supervisor 启动（后者用桩替代）；
  - 写入前拒绝的证明路径；
  - 账本带证明撤回的正反用例；
  - 恢复工具的正反用例（证据被改、根目录存在、有进程时一律拒绝）；
  - 2b、2e 套件原样复跑。
- **用户确认点：** 恢复工具会改写权威的策略和账本，而且用的是新规则（带证明的撤回）。设计和代码复审通过后，实际运行它是否先等用户确认，在第 6 节提出。

## 1. Defects (frozen 2b, inherited by s2ec)
1. **D1:** remote v18 batch_controls (line 170) exempts only task_spec.json and continuation.json. Every batch-E launch also carries gates.json (and q_lock.json / joint_identity_decision.json in later segments; common v26c EXTRA_CONTROLS), so every batch-E launch is refused at line 248, before base.write_files.
2. **D2:** remote run() turns every exception in launch() into LAUNCH_UNKNOWN (ssh exit 0), even for checks that run before anything is written. Only the proc.supported() failure becomes LAUNCH_REFUSED with the preflight_nonstart proof.
3. **D3:** for LAUNCH_REFUSED with a never-started proof, gate v26 record-result sets the occupancy to RELEASED_NEVER_STARTED but queues no ledger step. attempt_ledger_v2.launch_withdrawn requires launch_ssh_calls == 0, and the runner registers launches before its one SSH call. So the pending launches stay forever, and check_ledger_admission refuses every later launch of those rows.
4. **D4 (the current state):** the b1 launch ended LAUNCH_UNKNOWN; its readbacks return UNRESOLVED (task_root_absent) and change nothing; the active occupancy refuses every further action.

## 2. Fixes
### 2.1 remote v18f (from remote v18; server payload file, supervisor v17 unchanged)
- batch_controls: `names = set(files) - ({"task_spec.json"} | EXTRA)`, where EXTRA = {"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"} (equal to common's EXTRA_CONTROLS; asserted in the tests). The remaining names must be exactly one policy and one request per run, as before.
- launch() is split at base.write_files:
  - every check before it (root and bundle checks, the cutoff, verify_files, package and batch_controls, role and codec roots) raises a PreWriteRefusal;
  - run() catches PreWriteRefusal and returns LAUNCH_REFUSED with the error and, when preflight_nonstart proves the task root absent, the never_started proof, with exit 2. This is the existing LAUNCH_REFUSED shape.
  - Exceptions after the first write keep LAUNCH_UNKNOWN, as now.

### 2.2 attempt_ledger_v2f (from attempt_ledger_v2)
- New event `launch_refused_withdrawn(row, attempt_id, action_entry, action_record_sha256, proof_sha256)`:
  - allowed only when the row's pending launch is this attempt;
  - proof_sha256 is the SHA of the pinned never-started proof (the launch summary pins it);
  - writes a transition with event "launch_refused_withdrawn" and the proof SHA, and clears the pending launch;
  - no attempt enters the history, and the attempt id is never reused (the next batch uses a new entry and a new request).
- launch_withdrawn (ssh_calls == 0) is unchanged.
- Allowed-event tables updated; the frozen ledger v2 stays as it is.

### 2.3 gate v26f, common v26f, accept v17f
- On record-result of a launch with LAUNCH_REFUSED and a validated never_started proof (accept v17's existing check), the gate also queues ("refused_withdraw", plan, summary_pin, proof_sha). ledger_step then calls launch_refused_withdrawn for each row whose pending launch is this launch's attempt.
- common v26f names the f files and remote v18f; the runner's SOURCES name remote v18f. This is a cascade as in 2e: runner, accept, accept_evidence, executor and bindings get name swaps only.

### 2.4 Recovery tool recover_refused_launch_v1 (local; for b1 only, and for any launch with the same evidence)
Inputs:
- the launch plan;
- its runner SUMMARY.json and stdout.bin (pinned by the policy's result_summary_sha256): transport_started true, outcome LAUNCH_UNKNOWN, and an error string that the frozen remote v18 raises only before write_files (an explicit list: "step-2 batch control names differ", "step-2 batch controls are not one policy and one request per run", "detached batch control size differs");
- the readback record(s) of that launch: READBACK_PASS with outcome UNRESOLVED, and the runner stdout reason "task_root_absent";
- a fresh read-only probe (CLEAR, at most 30 min old) with no process carrying the launch marker.

The tool checks every input. Then:
- policy, through the reviewed policy writer path: the launch entry's remote_occupancy becomes RELEASED_NEVER_STARTED, with a recovery record pinned;
- ledger: launch_refused_withdrawn for each pending row, with the recovery record's SHA as the proof.

It refuses on any mismatch, an error string outside the list, a readback outcome other than UNRESOLVED/task_root_absent, or a process with the marker. No SSH call except the read-only probe.

## 3. Then
A new Q1 batch b2 (new entry, new expiry and window) is generated by chain s2ef. Its per-action review (API) runs, and the actions follow under the delegation.

## 4. Tests (241, CPU; local walk)
1. **Real remote launch with a real batch-E payload.** A generated Q1 batch (prepare v2c; control set with gates.json) is assembled in a test task root under WORK. remote v18f launch() runs up to the supervisor Popen (stubbed) and returns LAUNCHED once a stub writes state RUNNING. The frozen v18 refuses the same payload with "batch control names differ" (regression proof of D1).
2. **Pre-write refusals.** Corrupting one control name, the bundle SHA or the cutoff gives LAUNCH_REFUSED with the never_started proof (task root absent) and exit 2. A failure after write_files keeps LAUNCH_UNKNOWN.
3. **Ledger v2f:**
   - withdrawal with proof clears the pending launch, and the row is launchable with a new attempt;
   - refused: no pending launch, another attempt, a malformed proof SHA, a row with a stage-1 result;
   - launch_withdrawn with ssh_calls 1 is still refused.
4. **Gate v26f record-result:** LAUNCH_REFUSED with a proof gives RELEASED_NEVER_STARTED plus the withdrawals; without a proof, neither happens.
5. **Recovery tool, on copies of the real b1 records:**
   - accepted on the real evidence;
   - refused for an edited summary, an error outside the list, a readback outcome other than UNRESOLVED, a reason other than task_root_absent, a probe with the marker, and a stale probe.
6. **Fresh-process isolation and bundle-map equality** for s2ef, as in 2e.
7. **Unchanged suites:** 2b and 2e; frozen lists.

## 5. Decisions proposed here (engineering)
- The suffix "f" marks the fix line.
- The withdrawal-with-proof rule is narrow: proof of non-start only. It never applies to UNKNOWN without proof.

## 6. For the user
The recovery tool changes the authoritative policy and ledger under a new rule (withdrawal of an SSH-called launch on proof of non-start). The delegation covers server actions and API reviews. This design proposes that the tool's real run on b1 waits for the user's explicit confirmation, after the design and code reviews pass, because it changes registered bookkeeping rules.
