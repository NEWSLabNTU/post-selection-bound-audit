# Claude cross-family review request — anchor inventory preparation v1

Contract: `SF-OBS-BOUNDARY-20261026-v1`  
Working directory: `D:\Codex\Skillformer`  
Package: `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_K_PREP_TOOLS_V1`

Please perform a read-only review of the new anchor-inventory design and local preparation tools. Do not modify files. This request does not authorize any real-source adapter, server access, array read, real-exclusion read, real inventory generation, K, A4, filtering on real data, training, or production execution.

Report the actual reviewer identity, model, provider/family, author/reviewer family relationship, whether the session is fresh, and whether it continues the prior Claude session.

## Prior B1-B4 result and archive

Prior response:

- `CLAUDE_CROSS_MODEL_REREVIEW_RESPONSE_B1_B4_ROUND1.md`
- expected SHA-256 `8c68afb204c64c46557587618bd10969bed908a73c3bff6913332589e9586eea`
- reported identity: Claude Opus 5.5, Anthropic, cross-family, not fresh
- verdict: B1-B4 `PASS`, blocking 0

Archive record:

- `CLAUDE_B1_B4_PASS_ARCHIVE_20261102.md`
- expected SHA-256 `8e90edec0be9b415898fffb0eefe450406b07a4a95bed20736019b672d0f4322`

Please confirm the archive's policy-SHA explanation: the earlier Attempt 2 digest `af7c5c7c…` was the same real `aris-handoff/config/execution_policy.json` at 15:10, while the same path was later updated by the parallel mainline to current `e6c2f256…`; it was not a WSL copy or a second policy.

## Primary files

| File | SHA-256 |
|---|---|
| `ANCHOR_INVENTORY_GENERATION_DESIGN_V1_20261102.md` | `35e5a0a87947f4ed751f484bdd4bb220d5afba3c062aa7ba103dfaef15ed371e` |
| `formal_anchor_timeline_certificate_v1.py` | `889319dbbcd081a378a3d3b1001b3c114b00fa03c8a6f3f53742c033a27285cb` |
| `formal_anchor_inventory_assemble_v1.py` | `7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b` |
| `action_anchor_timeline_certificate_v1.sh` | `5ca436f6023c8d5586e2dd6b7e0339462d8069208a7f2b02832798a5327f70ec` |
| `action_anchor_inventory_assemble_v1.sh` | `7b5cd77bd10ccd5c7e25ba52295037ee2988a6bbf6ac9001ad2cbc5987372c05` |
| `anchor_inventory_synthetic_fixture_v1.py` | `cd0b2ee885c621441f1d574f838537543816394912a46cfa610607f01530ae02` |
| `run_anchor_inventory_positive_v1.sh` | `068f0c14716b1ad59a6228aba2dd34c9e96f7ec8a2863527dc80388c3182fa3c` |
| `run_anchor_inventory_fault_injection_v1.sh` | `836d0f98ae269894318f86f5893d3a6b0cff39f225780aff8d430a4404d2d702` |
| `capture_anchor_inventory_tests_v1.py` | `16ef660d7f0284f86b7f9d11f49febd95bf2ab536b9c2230f674578f467684db` |

Existing comparator consumer, unchanged in this task:

| File | SHA-256 |
|---|---|
| `formal_anchor_rule_compare_v2.py` | `cd448164fefa388ea505fae38e59e7a0bc42f54fa73d0644b41b0fb7873704cf` |
| `action_anchor_rule_compare_v2.sh` | `3db298e4a77cb5b3c4fa68ef951984dcec61965ab8c4a3d83dd3df2a8de6a714` |

Report and same-family review:

| File | SHA-256 |
|---|---|
| `ANCHOR_INVENTORY_PREP_REPORT_20261102.md` | `63eca9463d31cabfc6576d09497d0b35a7affbae526a1e2a9682a540c4ed2cdd` |
| `SAME_FAMILY_ANCHOR_INVENTORY_REVIEW_20261102.md` | `4eb6a5eb13bdf4f31a873f29b7e23493f23cf835d268c12b1dad90a4e1be5817` |

Final evidence:

- `ANCHOR_INVENTORY_LOCAL_TEST_ATTEMPT7/summary.json`
- expected SHA-256 `5375e1faa619fc6cf6ef8c6182cfd1ad40580ad87254a711e6d90a5719562d0a`
- status `PASS`; both suites exit 0; both captured stderr streams empty
- real policy before/after `e6c2f256e06bf7f33c66f5830a9bfbceaa89e6cf2ad90f844bc5efeb28bfa1f3`

## Required review checks

### 1. Design/authorization split

Confirm that the design explicitly identifies the real source needs but implements no server-array or real-exclusion adapter:

- real `FULL_TIME_RULE` needs authenticated `inputs_manifest.json`, only `record_id.npy` and `anchor_timestamp_us.npy` for accepted rows, and per-parent D0/V0 exclusions for rejected rows;
- no targets, features, maps, agents, poses, or target coordinates are required by the proposed adapter;
- actual anchor timestamps for full-rule-excluded grids remain an unresolved user choice among metadata-only reconstruction, extraction/schema change, or explicit null convention;
- none of those decision-dependent readers is present in v1.

Treat any code path that can directly read `.npy`, a real extraction exclusion, or a server output adapter as blocking.

### 2. Fixed-timeline completeness certificate

Confirm that the certificate:

- accepts compact canonical timeline JSON plus exactly one trailing LF;
- binds the exact reviewed filter v4 SHA;
- rejects missing/duplicate parents and one parent declared in both D0/V0 roles;
- preflights record, segment, and cumulative derived extractor-grid counts before the looping validator;
- recomputes per-parent origin/count/grid SHA and lidar-decision SHA;
- emits only bounded metadata/counts/hashes, not timeline bodies or anchor-row lists;
- asserts exact declared parent-to-entry correspondence.

### 3. Inventory assembler

Confirm that the assembler:

- accepts only the normalized metadata schema and rejects `.npy`, literal `exclusions` path components, incompatible schema, and server/array/exclusion provenance flags;
- requires exact per-parent grid coverage with no missing, extra, or duplicate grid;
- checks cumulative row counts before allocating derived grids;
- for `LIDAR_PROXY`, binds eligibility/reason to the certificate digest;
- for `FULL_TIME_RULE`, requires explicit normalized rows and does not invent real data;
- emits the exact deterministic `skillformer_anchor_rule_inventory_v2` schema accepted by the unchanged comparator.

### 4. Read-only failure/resource behavior

Confirm both action wrappers:

- SHA-verify an absolute, bounded, non-symlink spec before using it;
- derive a hard wall-time cap from bounded `limits.max_seconds`;
- retain finite CPU and memory limits;
- write only stdout/stderr and return nonzero on failure.

Confirm the deadline fault uses the actual action entry and requires exit 124, elapsed time no more than three seconds, and empty stdout.

### 5. Real-entry synthetic tests

Confirm synthetic timeline bytes are generated through the actual `formal_data_boundary_v3.canonical` function. Confirm positive execution runs certificate → both assemblers → unchanged comparator. Confirm fault injection uses actual shell/CLI entries for:

- missing LF;
- missing parent;
- cross-role parent reuse;
- preflight grid overflow;
- hard deadline termination;
- missing grid;
- wrong proxy decision;
- forbidden array path;
- oversized certificate count before allocation.

No self-written substitute entry should be accepted as satisfying these cases.

## Preserved evidence history

Attempts 2 and 4 are retained failures. Attempt 2 exposed missing deadline-parameter wiring in the assembler. Attempt 4 exposed a wrongly scoped synthetic deadline fixture. Attempts 1, 3, 5, and 6 are superseded intermediate passes. Attempt 7 is the sole final-code evidence. Please do not treat preserved failed attempts as current code failure, but confirm the report does not conceal them.

## Known same-family non-blocking list

Do not silently promote these; report your own severity:

1. certificate wrapper exports `PYTHONPATH` and does not run its main Python process in isolated mode;
2. capture summary omits comparator and comparator-wrapper hashes; the delivery manifest binds them separately.

## If rerunning

Only these local synthetic entries are in scope:

```text
bash .../run_anchor_inventory_positive_v1.sh /mnt/d/Codex/Skillformer
bash .../run_anchor_inventory_fault_injection_v1.sh /mnt/d/Codex/Skillformer
```

Do not open real timeline files, connect to a server, or read DB, map, mini, arrays, or real exclusions. Do not use GPU or run K, A4, filtering on real data, or training. Do not modify the real policy, tracker, amendment request, contract, preregistration, K rules, or reviewed old versions.

## Requested response

Return:

1. `VERDICT: PASS` or `VERDICT: BLOCK`;
2. blocking findings with exact file/line evidence;
3. non-blocking findings separately;
4. files and commands actually inspected/exercised;
5. reviewer identity, model/provider/family, cross-family relationship, and freshness/session status;
6. confirmation that no prohibited data/action was used;
7. explicit statement that a PASS, if any, does not authorize the pending real-source reads or real inventory generation.

If this review returns `BLOCK`, the executor must follow the user's three-tier rule; another repair round is not implicitly authorized by this request.
