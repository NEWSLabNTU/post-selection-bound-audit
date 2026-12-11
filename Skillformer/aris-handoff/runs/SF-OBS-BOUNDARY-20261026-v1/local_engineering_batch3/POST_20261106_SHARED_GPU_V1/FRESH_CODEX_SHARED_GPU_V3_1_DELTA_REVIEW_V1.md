VERDICT: **BLOCK**  
Decision-level blockers: **1**  
Scope: fresh, read-only review of V3.1’s design and its compatibility with existing gates. This is not an implementation review.

Reviewer: fresh Codex agent `/root/shared_gpu_v3_1_delta_fresh_review`, OpenAI family. Requested route: `gpt-6-astra`, reasoning `high`. The served model and effort are not independently exposed in this reviewer session. This review is cross-family relative to the recorded design author, Anthropic Claude Opus 5.5; it is same-family relative to the Codex executor.

Review date: 2026-11-06.

**Independent SHA-256 verification**

Computed from local file bytes using PowerShell `Get-FileHash -Algorithm SHA256`.

| Artifact | Computed SHA-256 | Result |
|---|---|---|
| `CODEX_DISPATCH_SHARED_GPU_V3_DELTA.md` | `394ce55205c88fea1d65f08fd0022b7e919e7ed9879ff033dd40467cc9d5f6e6` | MATCH |
| `SHARED_GPU_DESIGN_V3_DELTA.md` | `f2e7a794f0c4280a0254ec104a7201b2999cea4aa1a84935a414490801c3295e` | MATCH |
| `FRESH_CODEX_SHARED_GPU_V3_DELTA_REVIEW_V1.md` | `1b9d14c985acf47820b82964d49ffea73a54bae4cbbd859b696d9f98ca78e3d9` | MATCH |
| `SHARED_GPU_DESIGN_V3_1_DELTA.md` | `b171e87125c828646902d4216c28b7fa0d8dfc06273a44872648be09467bace0` | MATCH |

The V2 base independently hashes to `af139cac97ec8b42391ed8aa74e22b5895e718d527e3cf14b11c3cec81d058e5`, matching the stated base.

The real `execution_policy.json` was hashed twice during review; both observations returned `a0a66a948e4144391882cc722b42b078e2ebc1f6065bda140c97f7bca89cb26a`. I made no edits, ran no implementation tests, imported no project code, and performed no server connection, GPU query or task execution.

**Exact change assessment**

A direct V3-to-V3.1 diff confirms only:

- Title changed to V3.1.
- A supersession and response-to-review paragraph was added.
- Test 3 was replaced with separate static-package and task-artifact rules.
- Tests 4a and 4b were added.

The cap proposal, reusable-bundle mechanism, version list, entry names and scientific parameters are otherwise unchanged.

V3.1 removes the specific original contradiction that prohibited a spec from containing its own required task path. However, its replacement path rule introduces an incompatible restriction on existing required dependencies. **B1 therefore cannot be recorded as fully closed.**

**B1 — Revised test 3 excludes required active paths**

V3.1 line 51 applies to the current task’s training request, policy projection, spec and task plan, and says they:

> 只能指向本次 task 根目录 `a4_codec1_task_20261106_v4` 和静态包根目录 `a4_codec1_bundle_20261106_v6`

The sole stated exception is fields explicitly identified as historical provenance.

This is incompatible with the frozen D0/V0 input paths actually required by the current implementation:

- `a4_action_common_v3.py:247–254` requires the request’s `data_artifacts` to contain exactly D0 and V0, with input and target manifests at the fixed complete role-store roots.
- `a4_action_common_v3.py:179–188` validates the separate role-store structure.
- `a4_action_common_v3.py:463–467` requires each role store’s accepted aggregate result to match its root and manifest hashes.
- The existing task plan and training request explicitly reference:
  - `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1/D0`
  - `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_v0_20261106_v1/V0`

These roots are neither the new task root nor the new bundle root. They are active training/selection dependencies, not historical-provenance fields.

There is a second concrete manifestation of the same overbroad rule: the task plan’s file pins contain local project source paths. `verify_files()` at common v3 lines 167–176 requires those project-local paths so their bytes can be verified before packaging. They also cannot all point under either remote root.

Retaining these required references fails revised test 3 literally. Removing or relocating them to satisfy test 3 would alter the established source and data-store bindings, beyond the specified request relocation. Calling active data dependencies “historical provenance” would misdescribe their role.

Test 4a also needs a compatible scope: native stages must reference the accepted codec producer’s task request and output artifacts. Common v3 lines 260–276 explicitly represent those distinct producer roots. Such references are active dependencies, not stale references merely because they are outside the consuming task’s roots.

This finding does not require any hypothetical attacker or unusual path. It follows directly from the current codec request and task plan.

A minimal clarification for the design author to consider is to limit the new-root rule to fields identifying the **current task and its static bundle**, while explicitly preserving:

- The frozen D0/V0 role-store roots and manifest bindings.
- Approved local source-file pins used to construct and verify packages.
- Accepted producer dependencies where applicable.

The static bundle can still prohibit task-specific content, and current task/bundle references can still reject superseded entries. Historical-provenance exceptions should remain separately enumerated. This review does not adopt replacement wording on the author’s behalf or issue a conditional PASS.

**Nonblocking findings**

1. **Request relocation and test 4a are coherent.**  
   Moving `training_request.json` into the task package removes the request’s task-specific output path from the static bundle. The spec’s request pin and projected authorization’s request SHA must follow that relocated file. The native producer request must point to the producer task root, while its accepted producer identity and evidence bindings remain intact. The named versioned implementation can make these changes without revising the scientific contract.

2. **The reusable-bundle dependency rule fits the existing gate.**  
   Common v3 lines 454–467 already require the referenced upload to be `PASS`, to have completed the upload action, and to match the bundle root and exact file-SHA mapping. They also require accepted complete D0/V0 stores. Reuse must preserve all these checks. A failed task A is not a successful prerequisite for task B; the accepted static upload is their shared dependency.

3. **Test 4b correctly preserves one-shot execution.**  
   The existing gate opens only a locked, unstarted entry with zero attempts, then records one attempt. A separate task B with independent approval can coexist with closed refusal evidence for A. Reopening A, automatically retrying A or treating A’s refusal as successful completion remains prohibited. Synthetic A/B fixtures should each have their own current-task binding while sharing the same static bundle.

4. **Policy-copy testing remains appropriate.**  
   The retry test can simulate upload acceptance and task A’s exit-3 refusal, close A, then exercise separately approved B to an injected SSH `Popen` boundary. The negative cases for missing upload PASS and mismatched bundle SHA mapping are necessary. These tests must remain local and must not modify the real policy or start SSH.

5. **The cap change remains coherent at design level.**  
   Removing only the codec-specific `4096` checks while retaining strict integer/range validation and the five-way cap agreement is compatible with the unchanged boundary v5 and run v5. The 2048 MiB capacity estimate is not measured workload evidence or a completion guarantee. Full runtime and regression verification belongs to the later implementation review.

6. **The current authorization boundary remains unchanged.**  
   The live policy still records the historical codec cap of 4096 MiB. The reviewed task entries are locked with execution forbidden. The present authorization permits only local dispatch steps 2–3 after a design PASS, preserves the real policy, and grants no server/GPU action, task execution, preregistration or contract change, or hold release. A later real 2048 MiB task would require its separately reconciled authorization.

**Disposition**

**Stop before dispatch step 2 and return revised test 3 to Claude.** The original own-task-path prohibition has been corrected, but the replacement two-root restriction still conflicts with mandatory active paths. Tests 4a and 4b are sound individually; they do not cure that contradiction.

No additional decision-level blocker was identified. This BLOCK concerns the pinned design specification, not a failed implementation or a research result.
