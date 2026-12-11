## Verdict

**Do not yet approve this as a reservation-bounded writer.** CL104r2 fixes several important verification defects, but its new `Gate` still uses quantities that are **not upper bounds on the next allocation**. The job correctly handles several uncertain ledger outcomes, but that cannot rescue an output exceeding its reservation.

The pilot is also **not automatically a valid cold-cache comparison**: failed eviction/residency criteria and sample-order mismatches are recorded but do not invalidate the result.

I reviewed the supplied code, not an executed checkout. Line numbers below count from the first line of each code block. `tests/test_repack.py`, the training-entry implementations, `runner_common_cl98.py`, and the remote status-reader implementation are not supplied; I cannot independently certify their reported behavior.

---

## 1. [BLOCKER] The preventive gate still does not bound retained allocation

**Sources:** `repack_h5.py:104–140, 184–213`; `job_repack.py:342–347, 453–461`.

Moving the checks before `src.copy()` is a real improvement. But the expressions called bounds are not bounds.

### 1.1 `group_bound()` omits potentially large allocations

At `repack_h5.py:133–136`, it counts:

```python
sum(dataset.id.get_storage_size()) + 65536
```

It does not account for:

- Group attributes.
- Dataset attributes.
- Metadata proportional to the number of objects, links and attributes.
- Variable-length payloads stored in HDF5 heaps: dataset storage size accounts for the stored descriptors, not necessarily the heap payload.
- Rewrite amplification when separately copied source groups share objects through hard links.

These are not all outside the verifier’s accepted profile. In particular, **variable-length strings and ordinary numeric attributes are supported** by `verify_repack.py:86–102, 105–132`.

A group containing a large variable-length string can therefore pass a check charging only its small descriptor storage plus 64 KiB, then allocate hundreds of MiB or more. Similarly, many ordinary attributes can exceed the unexplained 64 KiB allowance.

The source occupancy used to calculate the reservation does not solve this generally: copying source-shared objects separately can duplicate their storage. The code neither rejects such sharing nor bounds that amplification.

### 1.2 `attrs_bound()` has the same variable-length problem

`repack_h5.py:139–140` sums attribute storage sizes plus 64 KiB. This does not establish a bound on heap allocation for variable-length attribute values.

The writer performs no accepted-profile preflight before these operations. Verification happens **after copying and committing**, too late to protect allocation.

### 1.3 Initialization is still outside the limit

`repack_h5.py:187–192` creates the directory, creates the HDF5 file, and flushes it **before the first gate check**.

Thus `--max-allocated-bytes 1` still retains more than one byte before raising. This is not merely theoretical: the supplied job test deliberately exercises a one-byte limit and expects a retained HDF5 file.

Even with accurate subsequent bounds, the literal claim “checked BEFORE each write” is false for initialization.

### 1.4 Close, pickle and directory allowances remain assumptions

- `CLOSE_METADATA_RESERVE = 64 MiB` is an allowance, not an enforced HDF5 close-allocation ceiling.
- `P + 8 KiB` accounts for the pickle’s logical bytes and an assumed allocation/directory allowance. The code establishes no filesystem-specific guarantee that this covers allocation rounding or preallocation.
- `final_used_bytes` is measured at `repack_h5.py:213`, but **is not checked against the limit** before success is returned.
- `dst.flush()` flushes HDF5 buffers; it is not filesystem synchronization. Using rounded logical size improves delayed-allocation accounting, but does not bound every possible subsequent allocated-block change.

The new root directory is included in `used_bytes()`. Its parent directory is not, consistently with the server’s root-tree accounting. For this intended two-file output, the shallow scan itself is not the principal defect.

### Job arithmetic: correct, but insufficient

The production configuration gives:

\[
S = \text{original HDF5 allocation}+\text{original pickle allocation}
\]

\[
R=S+\left\lceil 0.02S\right\rceil_{\mathrm{MiB}}+256\ \mathrm{MiB}
\]

\[
L=R-256\ \mathrm{MiB}
 =S+\left\lceil 0.02S\right\rceil_{\mathrm{MiB}}.
\]

That arithmetic is implemented correctly at `job_repack.py:105–108, 287–293, 342–347`.

However, the 256 MiB cushion does not turn an underestimated writing unit into a bounded one. A sufficiently underestimated copy can exceed both \(L\) and \(R\). The job then correctly refuses to hold it, but leaves `stopped_overrun_unbillable` with an ACTIVE reservation.

Also, the gate does **not** cumulatively charge 64 KiB for every previously copied group. Its condition is the maximum of the per-step expressions \(U_i+G_i+C\). Some report statements about needing a cumulative `64 KiB × group_count` allowance do not describe the implemented test.

**Required correction:** establish bounds for the actually permitted source profile—including attributes, variable-length storage and object sharing—or use an allocation mechanism that enforces the ceiling. Another synthetic “final allocation happened to fit” test does not establish this property.

---

## 2. Ledger protocol: the normal single-writer path is substantially correct

These parts do match the supplied server/client:

- **Timeout:** `job_repack.py:620` sets the default before loading/using the client. `ledger_client.py:26–38` creates sockets without overriding it.
- **Reserve reconciliation:** `job_repack.py:418–433` performs one status read, checks task ID and the specified matching fields, and does not retry reserve.
- **Commit reconciliation:** `job_repack.py:435–449` accepts COMMITTED, stops on ACTIVE without holding, and stops on other states.
- **Accounting:** `tree_state()` counts each directory/file allocation once, including the output root itself. Its allocation total agrees with the server’s tree accounting for the intended ordinary-file tree. Its snapshot hash is a different format, but it is not passed off as the server’s hash.
- **Commit path:** the artifact path is the same `out` used for reservation.
- **Ordinary hold:** after this job’s only checkpoint, the server’s previous `actual_written_bytes` is zero. A measured nonnegative value no greater than \(R\) therefore satisfies the server’s monotonicity and reservation checks.
- **Acceptance:** `job_repack.py:402–416` writes a done record only after root verification exits successfully. A failed or never-run verification leaves no done record; `recorded_problem()` then refuses that existing output.

In particular, an ACTIVE row left after an uncertain commit is **intentional under the ruling**, not an accidental retry/double-billing bug.

There are nevertheless additional lifecycle defects.

### 2.1 [MAJOR] Acquired reservations can escape the settlement/error bookkeeping

**Sources:** `job_repack.py:367–374, 432–433, 453–457, 243–245`.

The post-reservation failure handler starts too late:

```python
token = ...
self.log('reserved', ..., token=token, ...)
try:
    ...
```

If writing or fsyncing the `reserved` log raises, the reservation is already ACTIVE, but execution goes directly to the generic job error path. That path records only `where` and the exception—not the token, task ID, reservation or output path.

There is an equivalent hole when the status lookup successfully finds the reserved token but `reserve_reconciled` logging fails at line 432.

Additionally, `write_failure()` performs `close_h5()` and `tree_state()` **outside its own recovery protection**. A close or measurement error escapes without its intended token-bearing terminal detail.

These rows remain visible in the ledger, so they are not absent from server accounting. But they are stranded outside the job’s intended settlement record. The known reservation identity needs to survive these failures independently of successful logging; a failed measurement must stop with that identity rather than fall back to an uninformative generic error.

### 2.2 [MAJOR] Zero-output failures create HELD rows that `close_held` cannot close

**Sources:** `job_repack.py:375–392, 453–468`; `cross_stage_ledger.py:84–87, 476–489, 531–541`.

Concrete path:

1. Reserve succeeds.
2. `authorize_write()` fails, or repack fails before `os.mkdir(out_dir)`.
3. `write_failure()` observes no output directory and chooses `actual = 0`.
4. `hold(token, 0, ...)` succeeds.

The server accepts that hold. But its only supplied retained-residue closure operation calls `_tree_state(output)`, which **rejects a missing root**. Thus the resulting HELD reservation cannot be closed through the ordinary `close_held` procedure without additional out-of-band intervention.

This is a recovery dead end, not an over-reservation hold rejection. It requires an explicit approved zero-output settlement procedure; the current code supplies none.

### 2.3 [MAJOR, conditional on overlapping launches] “One reservation at a time” is not enforced atomically

**Sources:** `job_repack.py:356–371, 424–433`; `cross_stage_ledger.py:270–278, 394–411`.

The busy check is a status/read-then-reserve sequence. Two jobs can both observe no busy reservation and both reserve different roots. Pilot and rest have separate deployment directories, so the runner’s exclusive directory creation is not a shared job lock.

The server still enforces aggregate budget admission, so this race does not itself defeat the stage cap. It does defeat the claimed one-reservation-at-a-time property.

More seriously, overlapping executions with the same task ID can cause the loser of the unique-task insertion to adopt the winner’s ACTIVE token. The matching fields do not establish that the other writer has stopped. One execution can then hold the token while the other is still writing.

The approval procedure may forbid such overlap operationally. If so, that must remain an external prerequisite; the code does not enforce it. A shared exclusive job lock would close this particular gap.

---

## 3. [MAJOR] The deadline does not prevent starting the first root after expiry

**Source:** `job_repack.py:224–231, 254–300, 349–367`.

The deadline is checked only **after** `one_root()` returns.

Consequently, if precheck—including hashing every original root—takes more than 36 hours, the rest phase still starts its first reservation and rewrite. There was no root in progress when the deadline expired.

Likewise, time can expire during the next root’s status/budget work before its reservation, without another deadline check.

The desirable part is implemented: once copying starts, the job completes settlement and verification before the post-root deadline decision. What is missing is the idle-side check before starting another reservation, including the first one.

### [MINOR] Restart support requires a fresh job/deployment directory

**Sources:** `run_repack_start.py:144–145`; `job_repack.py:295, 483–484, 251`.

The supplied start runner refuses its fixed deployment directory once it exists. Relaunching `job_repack.py` in the same job directory also fails because `order_only.jsonl` and `.stderr` are opened with `'xb'`; writing another `terminal.json` is exclusive too.

The skip logic works for a **fresh job directory sharing the existing output and done-record directories**, which is how the restart test operates. It is not an executable same-directory restart procedure supplied by these runners.

Also, `recorded_problem()` checks the verification boolean and ledger identity, but does not check the saved table/manifest pins against the current pins (`job_repack.py:324–339`). The supplied pilot/rest configurations use the same pins, so this is not a present false-acceptance path with those fixed configurations. Reusing this write domain with changed pins would need a stronger check.

---

## 4. [MAJOR] The pilot does not establish that its timed passes are cold

**Sources:** `job_repack.py:491–507, 509–527, 551–580`.

There are three distinct problems.

### 4.1 Reading 90 GiB is not an eviction guarantee

`evict()` can read already-cached pages, and the machine can have enough page-cache capacity to retain both the eviction files and the target. Its `reached` flag means only that enough bytes were read.

### 4.2 Failed residency criteria do not invalidate the result

The code computes:

```python
resident['both_below_limit'] = ...
```

but does not branch on it. Both loader passes run, `throughput.json` is written, and the job reaches `pilot_completed` even when both target files are substantially resident.

The fractions are disclosed, so the JSON is not concealing this condition. Nevertheless, **`pilot_completed` is not evidence of a valid cold comparison**, and the reported rates can favor whichever target retained more useful pages.

Even a whole-file fraction below 10% does not establish equally cold requested data: those resident pages may disproportionately contain the requested samples or heavily reused metadata.

### 4.3 Residency is measured before loader setup, not before timed iteration

After the mincore probe, the code executes:

- runtime loading;
- bound-source checks;
- read-layout checks;
- model-config resolution;
- dataset construction.

Only afterward does it start timing.

Those implementations are not supplied. I cannot assert that they hash or preload HDF5 data, but the present probe cannot certify residency **after** whatever they do. A second probe immediately before iteration is necessary to bind the cold-state claim to the measurement.

The correct disposition for an unsuccessful cold-state check is an explicitly **invalid/inconclusive comparison**, even if the diagnostic passes are allowed to continue.

---

## 5. [MAJOR] Same requested keys are selected, but actual sample completion/order is not enforced

**Sources:** `job_repack.py:515–525, 529–538, 568–595`.

The intended comparison is sound in one important respect: both passes receive the same manifest-derived key list, and each resolves those keys into that dataset’s indices.

But:

- `manifest_keys()` does not require obtaining the requested 20,000 keys.
- Loader iteration merely records `seen`.
- `in_request_order = seen == indices` is returned as a boolean.
- Neither a false boolean nor a short sample count invalidates the pass or pilot.
- The aggregate pilot does not enforce equal completed sample sets/counts between passes.

For example, if `build_loader()` drops an incomplete final batch, 20,000 samples at batch size 128 become 19,968. The flag becomes false, but the pilot still completes. Other subset/wrapper mistakes can likewise produce a reported rate without a valid comparison.

The supplied tests replace `loader_pass()` with a stub, so they do not exercise these contracts.

**Needed assertion:** each pass must complete exactly the requested indices in the expected order—or explicitly define and validate a common truncated sample sequence.

### [MINOR] The rates are loader-only and have two specific comparability caveats

**Source:** `job_repack.py:580–595`.

- Timing starts before iterator creation, so worker startup and initial prefetch are included, but imports/dataset setup are excluded. With new always first and only one pass per layout, process/cache warm-up and startup amortization can obscure a steady-state improvement.
- `mb_s_estimated` uses each file’s own size. If repacking enlarges the file, the new MB/s estimate increases even at identical samples/s. **Samples/s is the comparable work metric here**, not the ratio of these estimated MB/s values.

This measures the loader path without model execution, device transfer or training overlap. A loader speed-up can therefore be real without producing the same training-step speed-up. Conversely, startup cost in a 20,000-sample test can hide a steady-state loader benefit.

---

## 6. CL104r2 disposition of the v2 findings

| v2 issue | Code disposition |
|---|---|
| After-the-fact allocation checking | **Partially fixed, still [BLOCKER].** Checks precede attrs/groups/pickle, but their bounds are incomplete and initialization precedes checking. See §1. |
| New-file external-link substitution | **Fixed for the accepted flat group/dataset profile.** New top-level links and group members must be hard links, and rejected links are not dereferenced: `verify_repack.py:259–268, 283–287`. |
| VDS/external raw storage | **Fixed for inspected datasets.** Both original and new datasets must use contiguous/compact internal storage: `verify_repack.py:206–213, 292–296`. |
| Structured/object NumPy scalar and dtype-metadata field comparisons | **Fixed.** The scalar and array whitelist now rejects those cases: `verify_repack.py:134–151`. |
| Root-mode manifest schema, artifact, filename, count and key-set checks | **Fixed:** `verify_repack.py:223–236, 249`. |
| Relative new `h5_path` | **Fixed:** `verify_repack.py:175–178`. |
| Root-ID escape/direct-call path validation | **Fixed for the stated trusted-table model:** `repack_h5.py:143–155, 169–171`. |
| Pickle bytes hashed separately from bytes decoded | **Fixed:** one byte buffer is hashed and decoded at `verify_repack.py:244–248`. |
| Ordinary new-HDF5 mutation during verification | **Improved:** hashes before and after at `verify_repack.py:244, 316–318`. This is appropriate under the stated private/stable-output model, not a hostile concurrent-mutation proof. |
| Creation-order preservation | **Changed to a profile restriction**, not general preservation: original root/sample groups with tracked link/attribute order fail at `verify_repack.py:216–220, 262–264, 276–278`. Member-order equivalence is still not checked. This is sufficient only under the stated name-based-consumer contract. |
| Unbounded mismatch-index lists | **Fixed:** `verify_repack.py:338–343`; `compare_manifest_identity.py:31–36`. |
| Full-manifest memory | **Still [MAJOR] outstanding.** Root verification retains all row dictionaries and an additional tuple list at `verify_repack.py:360–361`; replay constructs another full sequence at `331–337`. The comparator also loads both full manifests. No production memory budget is established. |
| Two-large-dataset regression test | The interval implementation remains correct at `verify_repack.py:298–314`. The reported new test cannot be checked because `tests/test_repack.py` is absent. |
| Actual restarted training manifest and verified-artifact binding | **Still [MAJOR] as a pre-training gate.** No supplied job code invokes `compare_manifest_identity.py` against a manifest emitted by the actual restarted full dataset builder. The pilot’s one-root subset is not that gate. |

The earlier trusted-pickle caveat is **not an approval blocker under the trust model now specified**. I would not repeat it as an adversarial-tampering finding.

### Additional [MAJOR, profile-dependent] gap: original external links remain allowed

**Sources:** `verify_repack.py:254–272, 283–288, 370–373`.

The new-file link checks do not apply to the original file.

An original top-level external link can resolve to an ordinary group in another HDF5 file. Its datasets can be contiguous/internal **in that auxiliary file**, satisfy `layout_problem()`, and be copied into self-contained new datasets.

Verification then compares against those auxiliary bytes, but the pinned original `artifact_sha256` hashes only the link-container file. Changing the auxiliary file need not change that pinned hash.

Thus the new-file dependency hole is fixed, but **the original artifact hash still does not necessarily bind the source sample bytes**. If originals are required to be self-contained, enforce hard links on the original side too, before dereferencing them. This is not evidence that the actual originals contain such links; the current code simply does not establish that they do not.

---

## 7. Runners and original-data safety

### Visible project-file operations

For ordinary self-contained source files and the supplied trusted roots:

- Repack opens originals with `'r'` and creates outputs exclusively.
- The visible start script creates new deployment/job files, the write domain and output base; it contains no delete/rename operation.
- The start script checks symlink components for its three principal destination paths before creation.
- The writer independently checks the root output’s containment.

I found **no visible intentional write-open or deletion of an original project data file** in those paths.

Taken literally, writes are not confined to the output tree and `JOB_DIR`: deployment files and `write_domain/{done,verify,pilot}` are also written. Those are explicitly declared destinations, not discovered escapes.

### [MINOR, scope] The multiprocessing pilot is not literally “writes/deletes only these project files”

**Sources:** `job_repack.py:561–575, 581–587`.

With ordinary PyTorch multiprocessing and two workers, DataLoader operation uses multiprocessing/shared-memory resources. On Linux that ordinarily includes `/dev/shm` objects and can include multiprocessing temporary sockets/directories under the default temporary directory, with cleanup/unlink operations.

`-B` prevents Python bytecode writes; it does not suppress those operations.

These are not original-data modifications, but the absolute “deletes nothing / writes only…” descriptions do not cover the pilot’s normal runtime footprint. If that restriction is literal, the allowed ephemeral resources must be specified, and temporary-directory placement configured accordingly.

### Unreviewed transitive code

The actual implementations of:

- `train_entry.load_runtime`;
- `check_read_layout`;
- `rt.build_dataset`;
- `train_entry.build_loader`;
- the remote status reader selected at `run_repack_status.py:32–38`;

are absent.

Their hashes bind versions, but do not let this review establish that they avoid dataset cache writes, resolve the overridden paths as intended, or implement the claimed read-only status behavior. I therefore cannot certify the complete pilot/status execution footprint from this packet.

---

## Approval-critical changes

1. **Replace the incomplete allocation “bounds” with defensible, enforced bounds for the permitted source/storage profile.** Include initialization and exceptional close.
2. Preserve reservation identity through logging, close and measurement failures; provide a valid zero-output settlement procedure.
3. Check the deadline before starting a reservation.
4. Make pilot validity explicit: cold-state criteria at the timing boundary and exact completed sample identity/count must determine whether a comparison is usable.
5. Supply/review the actual loader and remote-status implementations before claiming complete training-path and write-scope verification.

**Bottom line:** the verification improvements are substantial, and the intended single-writer reserve/commit reconciliation is mostly correct. The allocation guarantee remains unproven in code, and the current pilot can complete successfully without having produced a valid cold, same-work comparison.