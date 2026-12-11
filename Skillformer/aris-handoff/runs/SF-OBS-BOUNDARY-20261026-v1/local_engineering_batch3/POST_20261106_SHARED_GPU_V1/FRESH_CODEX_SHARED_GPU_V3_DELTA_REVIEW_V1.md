VERDICT: **BLOCK**  
Decision-level blockers: **1**  
Scope: read-only review of the V3 delta design; no implementation approval.

Reviewer: fresh Codex agent `/root/shared_gpu_v3_delta_fresh_review`, OpenAI family. Requested route: `gpt-6-astra`, reasoning `high`. The served model/effort is not independently exposed in this reviewer session. This is a fresh review, cross-family relative to the recorded design author, Anthropic Claude Opus 5.5. It is same-family relative to the Codex executor.

Review date: 2026-11-06.

**Independent SHA-256 checks**

Hashes were computed from local file bytes with PowerShell `Get-FileHash -Algorithm SHA256`.

| Artifact | Independently computed SHA-256 | Result |
|---|---|---|
| `CODEX_DISPATCH_SHARED_GPU_V3_DELTA.md` | `394ce55205c88fea1d65f08fd0022b7e919e7ed9879ff033dd40467cc9d5f6e6` | Matches supplied value |
| `SHARED_GPU_DESIGN_V3_DELTA.md` | `f2e7a794f0c4280a0254ec104a7201b2999cea4aa1a84935a414490801c3295e` | Matches supplied value |
| `SHARED_GPU_START_RULE_DESIGN_V2.md` | `af139cac97ec8b42391ed8aa74e22b5895e718d527e3cf14b11c3cec81d058e5` | Matches V3’s stated V2 base |

I also independently hashed the current common/gate/remote/runner v3, remote stage v5, plan gate v3, calibration v4, boundary v5 and training run v5. Their hashes match the corresponding current policy chain or uploaded bundle records.

The review covered both requested documents, V2, the relevant current source, existing task-plan structure, the saved startup observation, current authorization records, and the project’s contract, experiment plan, tracker, preregistration and security constraints. No code was imported or executed; no synthetic training, GPU query, server connection or remote action was performed.

**B1 — Test 3 contradicts the required task layout**

V3 line 25 explicitly requires:

> spec 的 `controls.request` 指向 task 根目录下的这个文件。

V3 line 48 simultaneously requires:

> 静态包、spec、两份 plan 全文中，不能残留任何 task 路径或旧条目名。

These requirements cannot both be satisfied literally. A valid spec must contain the newly approved task path in `controls.request`. The unchanged output binding also requires that task path:

- `a4_action_common_v3.py:210–219` requires `spec.output_dir == task_root + "/training"` and a task-root `controls.policy`.
- `a4_action_common_v3.py:233` binds the request output to that spec output.
- The existing task action plan contains its task root in `remote_root`.
- `formal_training_boundary_v5.py:73–75` requires an absolute, exactly authorized output path.

Changing these bindings to eliminate every task path would contradict the intended task-specific authorization and layout. Leaving them intact would fail the stated test.

This is a decision-document contradiction, rather than an unspecified implementation choice. I cannot silently reinterpret “任何 task 路径” as “旧 task 路径” and issue PASS on the pinned document.

A minimal correction for Claude to consider is:

- The static bundle’s contents and phase plan must contain no task-specific paths.
- The current task request, policy projection, spec and task plan must contain the appropriate new task paths.
- Generated current-action artifacts must contain no stale task paths or superseded bundle/task entry references, subject to any expressly retained provenance references.

The corrected test should define which “two plans” it means and apply the path prohibition to the appropriate fields/artifacts. This review does not adopt that replacement wording on Claude’s behalf.

**Nonblocking findings**

1. **The proposed cap binding is coherent.**  
   The two hard-coded codec checks are in plan gate v3 `_stage_limits` and common v3 `task_config`. Removing only their `cap == 4096` requirement leaves strict integer/range checks and the existing equality chain. Common binds phase-stage limits, request limits and projected authorization; stage takes its startup cap from the validated request; worker checks the startup cap against its request, performs the post-load check, then applies the fraction before model CUDA allocation. Calibration v4, boundary v5 and run v5 can remain unchanged. Boolean rejection must remain strict through `type(cap) is int`.

2. **One immutable upload can support separately approved replacement tasks.**  
   Moving the request into the task package removes the current bundle’s dependence on `request.output_dir`. Existing `dependencies()` already requires upload `PASS`, `completed_action == "upload"`, matching bundle root and an exact file-SHA mapping. Preserve those checks and the complete D0/V0 role-store dependencies. No weakening of predecessor validation is needed. A failed task is not the predecessor of the replacement task; the accepted static upload remains its dependency.

3. **Request relocation requires ordinary path and binding updates already within the stated layout change.**  
   Update `BUNDLE_CONTROLS`, `TASK_INPUTS`, request loading, spec control pins and remote package validation consistently. Preserve the projected authorization’s request SHA binding. The current native predecessor reference at common v3 lines 273–274 points to the producer’s bundle request; after relocation it must point to the producer task’s request. This is a consequence of the authorized layout change, not a new scientific decision or permission to start native work.

4. **Version wiring must follow the named new versions throughout.**  
   The stage’s import of plan gate v3 must follow its new v4 closure; common and runner/remote references must follow the new common/stage versions. These are necessary implementation details of creating the specified versions. Retaining an old executable/import target while changing only `REVIEWED` would fail delivery review.

5. **The retry scenario preserves one-shot authorization.**  
   Gate v3 permits open only from a locked, unstarted entry with zero attempts, then records one attempt. A new task entry after closing task A is compatible with that rule. Test 2 should preserve task A’s refusal evidence and demonstrate separate approval for task B. “Cheap retry” does not authorize reopening task A, polling, automatic retries or concurrent tasks.

6. **The old observation supports the stated historical refusal, not current availability.**  
   The saved observation reports total `32607`, used `26794`, free `5813`, cap `4096`, required free `6144`, three compute processes and utilization zero. Those values match V3’s background. Under the proposed cap, the threshold is arithmetically `4096 MiB`. No fresh GPU observation was obtained. The memory sizing rationale remains an engineering estimate; the review does not certify that the workload fits or that the margin guarantees completion.

7. **Authorization and scientific restrictions remain intact at the design level.**  
   The delta preserves per-action approval, single execution, no polling/preemption, post-load capacity checking, refusal and OOM evidence, unchanged data roles/manifests, K, U rule, H, training parameters and time/storage limits. It grants no B access, formal-test unlock, hold release or server permission. Current policy still records the historical `4096` cap; this read-only/local design review does not authorize changing it or executing a `2048` task against unreconciled authorization. That later registration/execution question is outside this review.

No additional decision-level blocker was identified. The cap change and reusable-bundle approach are implementable, but the pinned test specification is internally unsatisfiable.

**Required disposition:** stop before local implementation and return the contradiction to Claude, as the dispatch requires for BLOCK. Do not proceed under a conditional PASS.
