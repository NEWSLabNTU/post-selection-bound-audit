## Verdict

**The locality idea is reasonable, but I would not approve the full rewrite with the current acceptance checks.** There is a definite false-pass bug in `file_list.pkl` verification, incomplete equivalence checks, and an unresolved conflict between changing the HDF5 artifact hash and requiring the new manifest to equal the old one.

For the stated simple datasets, `Group.copy` is a sensible copying mechanism. It does **not**, however, establish sequential HDD reads merely because group minimum offsets increase.

Line numbers below count from the first line of each supplied file block. I reviewed the supplied text; I did not execute the tools or inspect the referenced training/ledger implementations.

---

## 1. Correctness and equivalence

### What is sound for the ordinary case

For flat groups containing ordinary numeric arrays and fixed-length or variable-length byte strings:

- Source files are opened read-only.
- `Group.copy` avoids a Python-level read/convert/recreate cycle.
- The verifier compares dataset HDF5 types using `H5Tequal`, shapes, layouts, and hashes of values returned by h5py.
- For ordinary dictionaries, `dict(v, h5_path=...)` preserves existing field order when replacing an existing `h5_path`; the outer comprehension preserves sample-key order.

Sources: `repack_h5.py:106–119`; `verify_repack.py:66–80, 91–105, 127–134`.

These are good foundations, but the following holes remain.

### [BLOCKER] A present key with value `None` bypasses all file-list field checks

At `verify_repack.py:95–98`:

```python
new = new_list.get(k)
if new is None:
    continue
```

A replacement file list with **every original key in the original order, but every value equal to `None`**, passes the key-order and length checks. Every value then skips field names, `h5_path`, and other-field comparisons. With an otherwise valid HDF5 file, the root can report `passed: true`, although training cannot use that file list.

Missing keys are caught by the earlier checks; **present keys containing `None` are not**.

**Required fix:** distinguish missing keys from invalid values, require the expected mapping type/schema, and fail on `None`. Add this exact negative test.

### [BLOCKER for unsupported types] `value_bytes()` is not an injective representation of arbitrary object-valued data

`verify_repack.py:46–55` converts non-byte object elements using:

```python
str(item).encode('utf-8')
```

Concrete failures:

- **Variable-length numeric arrays:** h5py returns object arrays whose elements are NumPy arrays. Large arrays have truncated string representations. Two arrays differing only in an omitted middle element can produce identical strings and hashes.
- **Object/reference values:** different HDF5 reference targets need not have distinct string representations.
- **Object arrays in file-list fields:** `b"a"` and `"a"` serialize identically here, despite being different Python values.
- **Compound arrays with object-valued fields:** their outer dtype kind is generally not `'O'`; `.tobytes()` can serialize object pointers rather than recursively serialize their contents.

Dataset `H5Tequal` does not rescue the first example: both datasets can have the same variable-length integer type and different values.

This is **not** a demonstrated problem for ordinary variable-length byte strings, which the implementation handles reasonably.

**Required resolution:** explicitly restrict and validate the supported type profile, or implement recursive, type-tagged serialization. Do not claim general string/object/compound equivalence from the current function.

### [BLOCKER for the advertised equivalence contract] File-level attributes and several other properties can change without detection

There are separate omissions:

1. **Root-group/file attributes are never copied.** The destination file is newly created, and only sample objects are copied. No `src.attrs → dst.attrs` operation exists. The verifier compares sample-group and dataset attributes, but not file/root-group attributes.  
   Sources: `repack_h5.py:106–110`; `verify_repack.py:108–129`.

2. **Attribute HDF5 types are not compared.** `attrs_view()` hashes the NumPy-converted value and records its displayed dtype and shape. Distinct HDF5 attribute types can collapse to the same representation—for example, string character-set distinctions or enum metadata.  
   Source: `verify_repack.py:58–63`.

3. **Group member iteration order is not checked.** Dataset names are compared as sets and visited in sorted order. A change in group iteration order can pass. Attribute order is also ignored.  
   Sources: `verify_repack.py:58–63, 119–122`.

4. **Unlisted objects in the original file can be dropped silently.** The writer copies only manifest keys; the verifier checks for extras only in the new file, not whether the original top-level object set equals the manifest.  
   Sources: `repack_h5.py:107–110`; `verify_repack.py:109–112`.

For the stated upstream format, some or all of these may be irrelevant to training. But the supplied code does not establish their absence or irrelevance. In particular, the report’s broad claim that attrs come over unchanged is not true for root attributes (`REPORT_CL104.md:45`).

**Required resolution:** copy/check the properties included in the equivalence contract, or establish a narrower, explicit consumer contract and validate that the actual source files satisfy it.

### [Conditional BLOCKER] The original `h5_path` is never bound to the file being compared

Both tools assume the original data for every entry resides at:

```text
root["h5_dir"]/0.h5
```

They do not check that each original entry’s `h5_path` actually resolves to that file. The verifier intentionally excludes old `h5_path` from field equality.

Sources: `repack_h5.py:92–98, 114`; `verify_repack.py:86, 101–105, 167–171`.

Consequently, the tools can compare and copy the frozen root file successfully while the original training path referred to something else.

If the frozen consumer-binding code already proves this relationship, that evidence can discharge the issue. It is **not established by these tools**. Require a resolved-file identity check, allowing legitimate symlink aliases rather than merely comparing strings.

### [MINOR] Field equality can reject unchanged data of otherwise valid Python types

`fields_equal()` handles top-level NumPy arrays, but otherwise delegates to ordinary `==` (`verify_repack.py:76–80`).

Examples:

- Identical scalar NaNs compare unequal.
- Lists/dictionaries containing NumPy arrays can raise ambiguous-truth-value exceptions.
- Container subclasses and their semantics are not systematically checked.

This is more likely to cause an expensive verification failure than silent corruption. Inventory the real file-list field types before launching the full job.

---

## 2. Training order and manifest identity

### The order method is sound under the stated runtime conditions

Using the actual manifest as the copying order avoids guessing the original RNG history. Replaying the legacy NumPy shuffle independently is a useful cross-check.

Preserving the **original, pre-shuffle** file-list key order is correct. Writing the file list itself in training order would cause the unchanged dataset builder to shuffle it again.

Sources: `repack_h5.py:56–79, 114`; `verify_repack.py:173–184`; `REPORT_CL104.md:20–25`.

Given:

- the same root list and order,
- the same dataset-building code and RNG state,
- the verified new file-list key order,
- and the same sequential sampler,

physical rearrangement of HDF5 objects does not change sample-index order.

### [BLOCKER] Literal equality of the old and new manifests conflicts with `artifact_sha256`

The manifest includes the **physical HDF5 artifact hash**. The replay inserts the old root-table hash into every row:

```python
replay.extend((r['root_id'], r['artifact_sha256'], H5_NAME, k) ...)
```

Source: `verify_repack.py:173–178`.

Repacking changes HDF5 file bytes and therefore, practically, its SHA-256. The verifier separately reports that new hash (`verify_repack.py:145–147`). The report also says the training entry validates frozen artifact hashes and requires a new frozen equivalence registration (`REPORT_CL104.md:89`).

Thus:

- Using the new physical hash makes the manifest differ from the old manifest.
- Continuing to claim the old physical hash conflicts with hash validation, unless an explicit equivalence mechanism separates logical identity from physical artifact identity.

**Required resolution before execution:** define one of:

1. Equality of `(root_id, h5_name, record_key)` in order, plus an independently validated old-hash → new-hash mapping; or
2. A stable logical identity in the manifest, with the new physical hash recorded and checked separately.

“New equivalent registration” alone does not specify which behavior the unchanged training entry implements.

### [MAJOR] Replay validates the historical construction, not the restarted training construction

The replay operates on **original** file lists, in its own process, immediately after setting the seed. It does not construct the training dataset from the new configuration.

Sources: `verify_repack.py:165–184`; `REPORT_CL104.md:89`.

It can therefore pass while the restarted training:

- selects a different root order,
- resolves a different cache directory,
- regenerates rather than loads the intended cache,
- or reaches dataset construction with a different RNG state.

The preserved key-order check rules out one important source of divergence, but not these others.

**Required gate:** construct the actual restarted dataset and validate its ordered identity sequence **before any optimizer update**, using the resolved manifest-identity policy above. Waiting until the end of an epoch wastes hours and permits unintended training before detection.

---

## 3. Physical layout and expected speed

### [BLOCKER as a sequential-layout acceptance test] Increasing minimum offsets is insufficient

The verifier checks only:

```text
min(offsets(group i)) < min(offsets(group i+1))
```

Sources: `verify_repack.py:121–143`.

For example:

```text
group A datasets: offsets 100, 50,000
group B datasets: offsets 200, 60,000
```

passes, despite reads bouncing between widely separated regions.

It also:

- ignores individual datasets without offsets if some other dataset supplies one;
- does not compare complete raw-data extents;
- does not locate variable-length payload heaps;
- does not examine object headers, group indexes, heaps, or filesystem extents.

A stronger raw-data check would require every supported, allocated dataset extent in one sample to precede every such extent in the next sample. Even that would establish only a limited **file-address locality property**, not HDD sequential behavior.

### [MAJOR] `Group.copy` is a plausible locality improvement, not a contiguous-allocation guarantee

The writer calls `H5Ocopy` once per sample in manifest order (`repack_h5.py:106–110`). For these simple datasets, this should usually improve destination locality substantially.

Nevertheless:

- Each dataset is contiguous; an entire sample is not one allocation.
- HDF5 allocates metadata and raw data separately.
- Top-level name indexes are updated across the file’s lifetime.
- Variable-length strings can involve separate heaps.
- Logical file offsets do not prove contiguous filesystem allocation.

Metadata scattering is a genuine possibility, but it does **not automatically imply failure**: cached metadata can make it inexpensive. Conversely, metadata-cache churn or repeated file opening can preserve considerable seek/lookup overhead.

The present offset test cannot decide which case applies.

### [MAJOR] Two workers mean ordered samples do not imply one sequential disk stream

The report explicitly says whole batches are assigned alternately to the two workers (`REPORT_CL104.md:23–24`).

With batch 128, each active batch represents roughly:

```text
128 × 684 KB ≈ 88 MB
```

Two workers can read two separated regions concurrently. Ordered delivery to the trainer does not order the underlying read requests. Readahead and caching may handle this well, but “SequentialSampler” is not evidence of sequential device I/O.

**Required performance gate:** benchmark a completed pilot root using the actual training access path, batch size, worker count, and file-handle behavior. Do not accept a tiny or recently verified, cache-hot fixture as proof of HDD throughput.

### Speed-up: plausible, but the best case is already bounded

At 240.9 MB/s, reading 483 GB takes approximately **33.4 minutes**, before metadata and per-dataset overhead.

The old epoch’s non-waiting portion is approximately:

```text
5 h × 9.1% ≈ 27 minutes
```

On optimistic assumptions, this suggests roughly:

- **~61 minutes** if those costs add;
- **~34 minutes** if they overlap almost perfectly.

That is an optimistic **~5–9× envelope**, not a prediction. CPU-side loading overhead, metadata reads, worker interleaving, and actual sustained mixed access can lower it substantially.

---

## 4. Failure handling, originals, and ledger safety

### Normal execution does not delete or overwrite originals

For trusted paths and no concurrent directory changes, the supplied writer opens originals read-only, creates a new root directory with `mkdir`, and contains no deletion operation.

Sources: `repack_h5.py:103–120, 147–155`.

The normal-path safety design is substantially better than an in-place repack.

### [MINOR] Output creation is not exclusively protected at the HDF5-file level

The output directory is exclusive, but the HDF5 file is opened with `'w'`, not `'x'` (`repack_h5.py:103–106`).

A concurrent process able to insert `0.h5` or a symlink into that directory before the open can cause truncation of an existing file. This is a race-dependent issue, not an unconditional original-write path.

Also:

- No canonical-path containment check prohibits output under an original-data directory.
- Relative `OUT_BASE` produces relative stored `h5_path` values, which can resolve differently during training.
- The code fsyncs the new root directory, but not its parent after creating the root directory.

Sources: `repack_h5.py:103–120, 147–149`.

Use exclusive HDF5 creation, absolute validated output paths, private output directories, and parent-directory fsync if crash durability is part of acceptance.

### [MINOR] `E + M` is not the whole-job worst-case allocation bound

CL106 reserves `old_size + M` for each root, but admits the job using only `E + M`.

Sources: `PROMPT_CL106_repack_job_local.md:24–25, 28–32`.

Serial reservations avoid simultaneous unused margins. They do **not** eliminate accumulated output growth.

If completed root \(j\) grew by \(\delta_j\), the next reservation must coexist with all those committed deltas. A conservative bound when every root can grow by \(M\) is `E + 20M`, not `E + M`.

With the nominal numbers, the approximately 38 GB surplus over expected output may well cover all twenty margins. Therefore this is **not evidence the actual job will exhaust its stage**. It is an incorrect completion guarantee; calculate the actual bound or recheck remaining headroom after every commit.

### [BLOCKER until protocol behavior is established] HELD alone does not explain accounting for an overrun

The prompt says that actual allocation exceeding the reservation causes HELD and a stop (`PROMPT_CL106_repack_job_local.md:31`).

Suppose:

```text
reserved = 25 GB
actual retained output = 27 GB
```

If HELD merely preserves the original 25 GB reservation, the ledger undercounts retained data by 2 GB. Stopping the job does not repair that discrepancy.

The protocol investigation must explicitly establish how **actual overrun bytes** become accounted for, including when the stage has insufficient remaining quota. The supplied packet contains no ledger implementation with which to confirm this.

Also, checking only after completion means the reservation is not a write limit: allocation can exceed it substantially before detection.

### [MAJOR] “Any exception → HELD” is insufficient for uncertain RPC outcomes

CL106’s generic exception rule does not specify these cases:

- Reserve succeeds server-side, but the reply is lost.
- Commit succeeds server-side, but the reply is lost.
- Progress-file writing fails after commit.
- The process dies after output fsync but before settlement.

Sources: `PROMPT_CL106_repack_job_local.md:29–33, 49–53`.

Blindly converting to HELD after an uncertain commit can conflict with an already-COMMITTED transaction. Reserve uncertainty can leave an untracked reservation.

Require stable task identities, status reconciliation, idempotent settlement behavior, and explicit post-COMMITTED error handling. The five prescribed substitute-ledger tests do not exercise these cases.

### [MAJOR] Deadline and restart behavior are incomplete

The 86,400-second rule stops starting new “steps” but does not terminate an active step (`PROMPT_CL106_repack_job_local.md:42–43`).

It must not prevent measuring and settling a root whose copy just finished. Nor is a terminal state specified for “all outputs committed, verification not started because the deadline expired.”

Further, any partial run leaves directories that make the next ordinary precheck fail (`PROMPT_CL106_repack_job_local.md:26`; `repack_h5.py:149–152`). That is safely fail-closed, but there is no specified recovery procedure to adopt completed outputs and reconcile a partial/HELD root without deleting anything.

These are execution-design gaps; the actual job and ledger client are not supplied, so their correctness cannot yet be certified.

---

## 5. Missing operational evidence and likely time losses

### [MAJOR] The 12–15-hour estimate is not conservative

CL106 estimates roughly one epoch-equivalent random traversal for copying and another for comparison (`PROMPT_CL106_repack_job_local.md:45–46`).

But the supplied single-worker measurement gives:

```text
705,832 / 22.6 ≈ 31,232 seconds ≈ 8.7 hours
```

per traversal. Two such traversals already exceed 17 hours, before additional hashing and writes.

This is not a prediction that `H5Ocopy` must take that long—it may be faster, and source hashing may warm cache. It does show that 12–15 hours is not a supported upper estimate.

Verification also alternates old and new dataset reads (`verify_repack.py:123–129`) on the same HDD, unlike a single-file sequential scan. Precheck hashing, repacker hashing, verifier hashing, and any commit-required hashing must all be included.

### [MAJOR] One-root disk processing does not imply one-root RAM usage

The verifier retains:

- parsed dictionaries for the entire manifest;
- a second tuple representation;
- every original file list;
- the complete replay sequence.

Sources: `verify_repack.py:162–178`.

That can consume substantial memory across 705,832 samples. In addition, `MAX_LISTED` limits only reported problems; the complete problem list is accumulated (`verify_repack.py:84–85, 147`). Widespread corruption can therefore cause very large error-memory growth.

Measure or budget peak memory before the full job. An OOM is particularly problematic because normal HELD/terminal-file exception handling may never execute.

A related operational trap: `--root` still hashes **all original HDF5 files** before selecting roots (`verify_repack.py:165–171, 191–196`). CL106’s single full verification avoids multiplying that cost; per-root verification would not.

### [MINOR, but required execution gate] The server compatibility test remains outstanding

The report correctly acknowledges the version gap (`REPORT_CL104.md:61–69`).

The NumPy replay on the server is a good fail-closed test of the required permutation; a matching RNG-state hash alone is not sufficient evidence.

For h5py, record the **linked HDF5 version**, not just h5py 3.16.0, and run the synthetic tests plus the new negative cases on that exact stack. A real-root pilot is still necessary for allocation behavior and throughput; tiny synthetic tests cannot establish either.

---

## Minimum approval conditions

1. Fix the `None` false pass and bound the verifier’s supported data/schema contract.
2. Resolve physical-artifact hashes versus stable manifest identity.
3. Validate the actual restarted dataset’s order before training updates.
4. Replace the minimum-offset inference with stronger extent checks **and a real-path performance pilot**.
5. Establish ledger overrun accounting, uncertain-RPC reconciliation, deadline settlement, and no-deletion recovery behavior.
6. Run the revised checks on the server’s actual NumPy/h5py/HDF5 stack.

CL106 currently prohibits changing either tool (`PROMPT_CL106_repack_job_local.md:6`). That restriction must be revised if the acceptance checker is to be repaired; a wrapper should not silently compensate while continuing to present the current verifier as sufficient.