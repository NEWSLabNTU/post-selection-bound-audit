VERDICT: **PASS**  
Decision-level blockers: **0**  
B1 status: **CLOSED at design level**

Reviewer: fresh Codex agent `/root/shared_gpu_v3_2_delta_fresh_review`, OpenAI family. Requested route: `gpt-6-astra`, reasoning `high`. The served model and effort are not independently exposed in this reviewer session. This review is cross-family relative to the recorded design author, Anthropic Claude Opus 5.5; it is same-family/provisional relative to the Codex executor.

Review date: 2026-11-06.

Scope: fresh, read-only review of the pinned V3.2 delta, its exact changes from V3.1, closure of the preceding B1, and compatibility with existing gate obligations. This is a design review, not an implementation acceptance or execution authorization.

**Independent SHA-256 verification**

Computed directly from local bytes with PowerShell `Get-FileHash -Algorithm SHA256`.

| Artifact | Computed SHA-256 | Result |
|---|---|---|
| `CODEX_DISPATCH_SHARED_GPU_V3_DELTA.md` | `394ce55205c88fea1d65f08fd0022b7e919e7ed9879ff033dd40467cc9d5f6e6` | MATCH |
| `FRESH_CODEX_SHARED_GPU_V3_1_DELTA_REVIEW_V1.md` | `56c5c6961be16812c220646de4c6a804b6b0222a094b45a5dabf15d238336869` | MATCH |
| `SHARED_GPU_DESIGN_V3_2_DELTA.md` | `ea545030307327aa51149183a08099df5f6d803ad6e17d46cbf617abb650aaf6` | MATCH |
| `SHARED_GPU_DESIGN_V3_1_DELTA.md` | `b171e87125c828646902d4216c28b7fa0d8dfc06273a44872648be09467bace0` | MATCH |

The V2 base, `SHARED_GPU_START_RULE_DESIGN_V2.md`, independently hashes to `af139cac97ec8b42391ed8aa74e22b5895e718d527e3cf14b11c3cec81d058e5`, matching the stated base.

The real execution policy hashed to `a0a66a948e4144391882cc722b42b078e2ebc1f6065bda140c97f7bca89cb26a` both before and after review. I made no file edits, imported no project modules, ran no implementation tests, and performed no server connection, GPU query or task execution.

**Exact change assessment**

A direct V3.1→V3.2 diff contains only:

- The title changes from V3.1 to V3.2.
- The supersession paragraph now retains and identifies both earlier designs and their reviews.
- Test 3 is replaced by rules (i), (ii), (iii), followed by the superseded-entry restriction.

Tests 4a and 4b are unchanged from V3.1. The cap proposal, request relocation, version list, new entry names and scientific parameters are unchanged.

**Why B1 is closed**

V3.1 imposed a two-root restriction on whole task artifacts. It thereby excluded active D0/V0 data stores and required local source paths. V3.2 applies the current-root rule specifically to fields identifying the current task and bundle. Rule (iii) explicitly preserves the other bindings.

That separation matches the current implementation:

- `a4_action_common_v3.py:167–176` verifies project-local source paths and their pins. Rule (iii) permits those local paths.
- Lines 179–188 validate distinct D0/V0 role stores; lines 247–254 require request manifests to match those stores. Rule (iii) explicitly preserves the role roots and four manifest hashes.
- Lines 260–276 represent native stages’ distinct producer dependencies. Rule (iii) preserves accepted producer binding, and 4a expressly moves the producer-request reference to its producer task.
- Lines 454–481 require accepted upload, aggregate and producer evidence. V3.2 does not replace these checks with a generic path exception.

I checked the existing task plan. Its D0/V0 roots are indeed outside both the task and static-bundle roots, and therefore demonstrate why the former rule failed. They are now explicitly allowed without reclassifying active inputs as historical provenance.

The static-package prohibition remains coherent: removing the task-specific request allows static files and the upload plan to contain no concrete task identity. The existing codec phase plan has no task root or task entry and can retain that property when its cap is regenerated.

No current mandatory dependency was found that remains incompatible with revised test 3. The superseded-entry rule should reject obsolete current-task/bundle references; it does not turn the separately named role-store `v1` entries into obsolete codec entries. No accepted codec producer from the prohibited old task versions was identified that this design requires a new native task to consume.

**Nonblocking implementation obligations**

1. **Preserve binding semantics while updating mechanically changed pins.**  
   Rule (iii) protects frozen data, unchanged source assets and accepted producer identity. It does not require new versioned modules to retain their predecessors’ SHA values. The explicitly authorized module versions, relocated request and regenerated phase plan necessarily acquire corresponding new pins. Those changes must remain traceable in delivery diffs. This is implementation bookkeeping required by the design, not permission to change data, model assets or scientific settings.

2. **Read 4a together with request validation.**  
   The projected authorization must continue to bind the exact current request bytes. Its request-SHA value must therefore follow the regenerated request; “binding unchanged” preserves the check, not an obsolete digest. For native stages, move the producer-request path from the producer bundle to the producer task while retaining the accepted producer request digest and checkpoint/provenance/completion evidence. Common v3 lines 473–481 establish that existing obligation.

3. **Keep accepted dependencies when reusing the static bundle.**  
   Common v3 lines 459–467 already require upload `PASS`, completed action `upload`, matching root, exact file-SHA mapping and accepted complete role stores. Reuse must preserve all of these checks. A failed task A supplies no successful training dependency; the accepted static upload is the shared prerequisite for independently approved A and B.

4. **Keep one-shot execution and refusal evidence.**  
   Gate v3 requires a locked, unstarted entry with zero attempts, then records one attempt at open. Test 4b correctly requires A’s refusal evidence to remain, prevents reopening A, and requires B’s own approval. Synthetic A/B fixtures should bind each task to its own identity while sharing the same static bundle. Their injected SSH boundary must not start an actual connection.

5. **Retain cap and runtime checks.**  
   Removing the codec-specific `4096` equality is compatible with the existing integer/range checks and five-way cap agreement. Startup and post-load checks, strict approval fields, time limits, OOM failure handling and completion validation remain required. The 2048 MiB capacity justification is an engineering estimate, not measured feasibility or a guarantee of completing the workload.

6. **Preserve scientific and authorization scope.**  
   The four D0/V0 manifest hashes, K freeze, U rule, H, training settings, time/output limits and role restrictions remain unchanged. Current policy still records the historical codec cap of 4096 MiB and closed execution permissions. This local design PASS does not update that policy or authorize a real 2048 MiB run. Native cap decisions, formal-test access and hold release remain outside this review.

**Disposition**

V3.2 resolves the actual contradictory obligation in V3.1. No additional design blocker was found.

The executor may proceed with the already authorized local dispatch steps 2–3: versioned implementation, regenerated drafts, local synthetic/regression verification, permitted records and delivery for Claude review. Implementation acceptance still requires that evidence. Server access, GPU queries, task execution, preregistration/contract changes and release of `read2-final-20261105-hold` remain unauthorized by this review.
