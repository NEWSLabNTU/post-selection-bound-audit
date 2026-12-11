## Verdict

**Do not approve this version as a reservation-safe writer.** `--max-allocated-bytes` is an **after-the-fact overrun detector**, not a limit that the writer stays below. The 256 MiB margin is plausible engineering headroom for the nominal data, but the code does not establish that it is sufficient.

Several v1 problems are genuinely fixed. However, there are also remaining verification gaps, including a reproducible way to pass verification using datasets located in another HDF5 file.

I reviewed the supplied text, not an executed checkout. Line numbers count from the first line of each supplied code block.

---

## 1. [BLOCKER] The allocation guard cannot satisfy “stop before exceeding the passed limit”

**Sources:** `repack_h5.py:100–112, 139–162`; `tests/test_repack.py:325–331`.

Every check has this structure:

1. Allocate/write something.
2. Measure allocated bytes.
3. Raise only if the measurement is already **greater than** the limit.

In particular:

- The directory is created before any allocation check: `repack_h5.py:139`.
- All root attributes are copied before any allocation check: `repack_h5.py:144`.
- Each group is copied before checking, and checks occur only every 50 groups: `repack_h5.py:145–150`.
- Closing and fsyncing the HDF5 file happen before the post-copy check: `repack_h5.py:143–153`.
- The entire pickle is written and fsynced before its check: `repack_h5.py:155–162`.

This is not merely an unusually large-input edge case. Suppose a check observes allocation just below the limit. An ordinary subsequent group can cross it, and copying continues until the next checkpoint.

The existing test demonstrates the opposite of the requested guarantee: with `--max-allocated-bytes 1`, it expects an exception **after an allocated, nonempty output has been retained**. The default fixture has only seven groups in the first root, so that test never reaches a periodic 50-group check.

### Additional allocation can occur while handling `OverrunStop`

The periodic check runs inside the HDF5 context manager. If it raises, unwinding still closes `dst`:

```python
with ... h5py.File(new_h5, 'w-') as dst:
    ...
    check_overrun(...)
```

There is no preceding `dst.flush()` or filesystem synchronization at these checkpoints. Consequently:

- The measurement can omit HDF5-buffered writes.
- Filesystem delayed allocation can complicate interpretation of a contemporaneous `st_blocks` measurement.
- Closing the file after `OverrunStop` can flush additional metadata/data.
- The allocation reported in the exception is not necessarily the allocation retained after context-manager unwinding.

The normal post-copy check follows close and fsync, which improves that measurement—but it cannot undo an overshoot.

### Directory accounting: partly correct, not a preallocation guarantee

`allocated_bytes()` **does include the new root directory itself**, so it does not simply forget the directory blocks containing `0.h5` and `file_list.pkl` entries.

However:

- Those directory blocks are counted only at checkpoints.
- Growth of the parent `OUT_BASE` directory is outside this function’s accounting.
- It is a one-level scan, not a recursive allocation measurement.
- Whether parent-directory growth belongs to the reservation depends on the ledger’s accounting definition, which is not supplied.

For the intended two ordinary files, the one-level scan is otherwise appropriate.

### Is 256 MiB sufficient?

Let the reservation be \(R\), and the passed limit be:

\[
L = R - 256\ \text{MiB}.
\]

The nominal raw-data growth over 50 samples is approximately:

\[
50 \times 684\ \text{KB} \approx 34.2\ \text{MB} \approx 32.6\ \text{MiB}.
\]

Thus 256 MiB is roughly eight nominal intervals. **That is encouraging, but not a bound.**

To prove that retained allocation remains within \(R\), the margin must cover all of:

- growth between checkpoints;
- allocation not reflected at the last checkpoint;
- growth during exceptional close;
- filesystem allocation rounding/preallocation;
- root attributes and initialization before the first checkpoint;
- the complete, unchecked `file_list.pkl` write;
- relevant directory allocation.

The code bounds none of those quantities. It does not enforce a maximum group size, attribute size, or pickle size.

**Answer to the two distinct questions:**

- **Can allocation exceed the passed limit \(L\)? Yes, by construction.**
- **Can it exceed the reservation \(R\)? The code does not rule that out.** The nominal dimensions make 256 MiB look plausible, but the supplied tests and code do not certify it.

Adding a flush before the existing check would improve measurement, **not make it preventive**. A preventive implementation needs an enforced allocation ceiling, or defensible upper bounds used **before** each writing unit, including space required to close safely. The initial directory/attribute phase and final pickle phase need the same treatment.

Also, none of the supplied tests exercises the periodic guard with a non-`None` limit: the 400-sample test calls the repacker without a limit (`tests/test_repack.py:349–353`).

---

## 2. [MAJOR] Verification can PASS while “new-file offsets” actually belong to another HDF5 file

**Sources:** `verify_repack.py:203–244`; `repack_h5.py:148`.

The verifier checks object names, then dereferences them:

```python
og, ng = old_f[key], new_f[key]
...
od, nd = og[name], ng[name]
```

It never checks the link type or establishes that the resolved dataset belongs to `new_f`. HDF5 external links can resolve to ordinary `Group` and `Dataset` objects, so the `isinstance` checks do not protect this.

### Concrete false-PASS construction

Starting with a valid rewritten file:

1. Move that valid file to an auxiliary path.
2. Create a new `0.h5`.
3. Copy the original root attributes into it.
4. For every manifest key, create an external link to the corresponding group in the auxiliary rewritten file.
5. Leave `file_list.pkl` pointing to the new `0.h5`.

Then:

- Top-level name sets match.
- Root/group/dataset attributes match.
- Dataset types, shapes, layouts, and read-value hashes match.
- `file_list.pkl` resolves to the expected new `0.h5`.
- Large-dataset offsets retain the valid rewritten order.

But those offsets are offsets **in the auxiliary file**, not in the new artifact being hashed and registered. `new_h5_sha256` binds the link container, not the referenced sample bytes.

This defeats both the single-artifact equivalence claim and the interpretation of the locality check. The auxiliary dependency can also sit outside the accounted output directory.

### Related zero-storage hole: virtual datasets

`compare_dataset()` compares layouts but does not require an allowed layout such as contiguous storage (`verify_repack.py:179–188`). A virtual dataset can be numeric, unchunked and uncompressed, while reporting zero allocated storage. It then reaches the unconditional zero-storage skip at `verify_repack.py:228–231`.

With another ordinary large dataset in the sample, the sample can pass while the virtual dataset continues reading external backing files.

**Required profile checks:** validate link kinds/resolved owning files, reject virtual datasets and external raw storage unless explicitly supported, and validate the allowed dataset layout. Checking only dtype, `chunks`, and `compression` is not a storage-dependency whitelist.

---

## 3. [MAJOR] The file-list whitelist still admits comparisons that are not exact field equivalence

**Source:** `verify_repack.py:124–138`.

The HDF5 dataset/attribute whitelist is much better. The file-list whitelist is weaker:

```python
isinstance(x, np.generic)
```

admits every NumPy scalar subtype, including structured `np.void` scalars containing object fields. Those reach `.tobytes()`, which can contain object pointers rather than a serialization of the referenced values.

Thus the v1 object/compound serialization problem is **fixed for the supported HDF5 profile, but not fully fixed for file-list fields**.

For example, an unchanged structured scalar containing an array-valued object field can fail after independent unpickling because its object pointers differ.

There is also a definite false-equality case for accepted numeric arrays: NumPy dtype equality ignores dtype metadata.

Conceptually:

```python
a = np.array([1], dtype=np.dtype('i4', metadata={'unit': 'm'}))
b = np.array([1], dtype=np.dtype('i4', metadata={'unit': 's'}))
```

Both satisfy this whitelist. Their types, shapes, `dtype ==` comparison, and data bytes match, so `field_problem(a, b)` reports equality despite changed dtype metadata.

This does not establish that the actual `kalman_difficulty` arrays contain metadata. It establishes that the advertised accepted field profile is broader than what the comparison correctly verifies.

**Specific repair:** reject object-containing/structured scalar dtypes unless deliberately serialized; also reject dtype metadata or compare it under an explicit supported schema. Apply these rules to the scalar branch as well as the ndarray branch.

---

## 4. [MINOR] `--root` has additional local validation gaps beyond intentionally omitting replay

**Sources:** `verify_repack.py:199–200, 279–294`.

The split is real and mostly implemented as described:

- `--order-only` does not open HDF5 files.
- `--root ID` hashes only that root’s original HDF5 file and checks that root.

However, root mode obtains keys using only:

```python
keys = [m[3] for m in manifest if m[0] == r['root_id']]
```

It does not validate the selected rows’:

- `artifact_sha256` against the root table;
- `h5_name == '0.h5'`;
- exact row schema;
- per-root count against `h_count`.

It also checks only the **length** of `keys` against the original file list, not their key-set equality.

Two concrete root-only PASS cases are therefore possible:

1. Keep valid keys but change the manifest’s artifact hash or HDF5 filename, supplying the corresponding manifest-file checksum. Root verification ignores those changed fields.
2. Supply an original file list whose keys differ from the manifest/HDF5 keys but have the same count, and a new list preserving those wrong keys. The HDF5 and file-list comparisons can independently pass.

A successful `--order-only` run against the **same pinned inputs** catches these particular inconsistencies. Therefore I am **not** claiming they defeat the intended conjunction of both modes.

Nevertheless, root mode can cheaply validate its own selected rows and key set without replaying all roots. Its exit status must not be treated as a replay or complete manifest-binding certificate.

Additionally, both modes discard extra manifest fields through `r.get(...)` at `verify_repack.py:281–282`; unlike the writer and identity comparator, they do not enforce the four-field schema.

---

## 5. [MAJOR, contract-dependent] Group/member and attribute iteration order remain unchecked

**Sources:** `verify_repack.py:99–103, 219–222`; `repack_h5.py:115–123, 143`.

This v1 finding was not fixed:

- Attribute names are sorted before comparison.
- Group members are compared as sets and visited in sorted order.
- Creation-order tracking properties are not compared.

There is also a writer-side example involving root attributes: a source file with tracked attribute creation order can enumerate attributes in insertion order, while the destination file is created without preserving the source root’s creation-order settings. Copying the attributes’ types, dataspaces and values does not preserve those settings. Verification still passes.

For a consumer that accesses every field strictly by name, this may be irrelevant. But no consumer contract supplied here discharges that part of the previous “unchanged” claim.

The actual fixes to root attribute **values and HDF5 types** should not be mistaken for a fix to ordering or creation properties.

---

## 6. Remaining path and original-file safety boundaries

### [MINOR] Absolute `OUT_BASE` is enforced, but containment is not

**Sources:** `repack_h5.py:185–199`.

`root_id` is inserted directly into:

```python
os.path.join(a.out_base, r['root_id'])
```

There is no validation that it is a single safe path component. An absolute root ID discards `out_base`; a root ID containing `..` can escape it. Nor is a canonical containment check made against original-data directories.

This does **not** demonstrate an overwrite of an existing original `0.h5`: the exclusive creation changes materially improve that protection. It does permit creation of new directories/files outside the intended output tree, including under an original-data tree.

The check of absolute `OUT_BASE` is also only in `main()`, not `repack_root()`. An in-process caller invoking the latter directly does not receive that validation.

### [MINOR] `h5_path` binding permits cwd-dependent replacement paths

**Source:** `verify_repack.py:142–164`.

Realpath binding fixes the old “points somewhere else” omission at verification time. But it does not require the new stored path to be absolute.

For example, from `/stage`, replacing:

```text
/stage/out/root/0.h5
```

with:

```text
out/root/0.h5
```

passes the new-path realpath check. A trainer launched from another working directory can then fail or resolve another file.

The normal CLI writer generates absolute paths, so this is a verifier acceptance gap, not a normal writer-output defect.

### [MAJOR, conditional on untrusted pickle input] Verification is not a read-only security boundary

**Sources:** `verify_repack.py:196–197, 252–254`; `repack_h5.py:134`.

`pickle.load()` executes pickle reduction callables. In particular, the new pickle is loaded before its fields are validated or its reported SHA is calculated.

A crafted replacement `file_list.pkl` can execute a callable that modifies/deletes an original file, then return an otherwise plausible dictionary. It can also alter verifier state. Opening the HDF5 files with `'r'` does not constrain that Python code.

The original pickles are checksum-pinned, which helps if those hashes identify trusted inputs. The new pickle has no equivalent trust check before execution.

This is conditional on the trust model: ordinary pickles produced by this writer do not spontaneously execute arbitrary attacker code. But if adversarial output tampering is in scope, the current verifier cannot promise either read-only behavior or trustworthy verdicts. Verification should run without write permission to originals, or use a genuinely constrained decoding boundary.

### [MAJOR, conditional on concurrent mutation] Reported hashes are not bound to the bytes actually compared

**Sources:** `verify_repack.py:196–198, 203–249, 291–294`; `repack_h5.py:131–143`.

For example:

1. The verifier loads and validates the new pickle.
2. Another process replaces it.
3. `file_sha(new_fl)` hashes the replacement.
4. The result can report `passed: true` with a hash of a pickle that was never validated.

Likewise, the new HDF5 file can change after the comparison closes it and before the final SHA calculation. The source is also hashed before subsequently being reopened.

This requires mutation during verification; it is not a normal-path failure with immutable inputs and private outputs. But those stability conditions need to be established by the job. For the pickle, reading once and hashing the same loaded byte buffer directly closes the simple mismatch.

**Normal-path conclusion:** with trusted pickles, stable directories, and ordinary self-contained HDF5 files, I see no production-code deletion operation or intentional write-open of an original file. The exclusive creation fixes are real.

---

## 7. Audit of every previous finding

The table distinguishes actual fixes from policy decisions and unavailable execution evidence.

| Previous finding | Current disposition |
|---|---|
| Present file-list value `None` silently passes | **Fixed.** Missing keys, `None`, and non-dicts are separately rejected at `verify_repack.py:150–159`. The exact negative case is tested at `tests/test_repack.py:256–268`. |
| Non-injective serialization of unsupported HDF5 object/compound/reference types | **Fixed for the declared HDF5 profile.** `supported_dtype()` rejects structured, subarray, enum and non-string object types before hashing (`verify_repack.py:79–96, 108–110, 173–178`). **Partly unresolved for file-list NumPy scalars**, finding 3 above. |
| Root attributes not copied/verified | **Fixed for supported attribute values.** Exact source HDF5 type and dataspace are used for creation (`repack_h5.py:115–123`); root attrs are compared (`verify_repack.py:209`). |
| Attribute HDF5 types not compared | **Fixed.** Explicit `H5Tequal` comparison at `verify_repack.py:104–110`. Null dataspaces also receive an explicit check. |
| Group member/attribute iteration order unchecked | **Still unresolved**, finding 5. |
| Unlisted original top-level objects can disappear silently | **Fixed at the name-set level.** Both original and new top-level name sets must match manifest keys (`verify_repack.py:203–208`). Link/dependency validation remains missing, finding 2. |
| Original `h5_path` not bound to the compared original | **Fixed at current-cwd realpath level** in root verification (`verify_repack.py:142–147`). Writer itself still does not preflight this, so an invalid source can be copied before verification rejects it. |
| NaNs and container equality cause inappropriate failures | **NaNs fixed:** Python floats and NumPy values use bitwise comparison (`verify_repack.py:133–137`). Unsupported containers now fail explicitly rather than entering ambiguous equality. This is a supported-profile restriction, not support for all unchanged Python values. Scalar dtype holes remain in finding 3. |
| Literal old/new manifest equality conflicts with changed artifact SHA | **Policy conflict resolved.** The new comparator excludes artifact SHA from identity and enforces one old/new pair per root (`compare_manifest_identity.py:30–36`). Artifact-to-file binding remains an integration responsibility; see below. |
| Historical replay does not validate actual restarted dataset construction | **[MAJOR] Still an execution gate.** Replay still reads original lists (`verify_repack.py:257–268`). The comparator can check a manifest from the real restarted builder, but no supplied code shows that construction/check occurring before optimizer updates. |
| Minimum-offset physical-order test permits interleaving | **Fixed for the newly agreed large-dataset rule**, assuming datasets belong to the new file. Full large extents and adjacent sample interval boundaries are used (`verify_repack.py:228–243`). Small-data exclusion is the stated policy, not an implementation omission. |
| `Group.copy` does not guarantee sequential HDD allocation | **Not a code property that has been fixed.** The narrowed locality-proxy interpretation is appropriate. File-address order still does not establish filesystem or device ordering. |
| Two workers do not imply a single sequential disk stream | **Addressed by the proposed acceptance policy, not demonstrated.** The real-path, cache-evicted pilot is the correct test. No such result is supplied. |
| Nonexclusive HDF5 output creation | **Fixed:** `'w-'` at `repack_h5.py:143`; pickle uses `'xb'` at line 157. |
| Relative output base and missing parent fsync | **Fixed in CLI use:** absolute-base check at `repack_h5.py:185–186`, parent fsync immediately after mkdir at lines 139–140. Containment remains unresolved, finding 6. |
| `E + M` is not a whole-job worst-case bound | **Unresolved/not re-reviewable.** No revised admission or ledger-job implementation is supplied. Per-root reporting at `repack_h5.py:166–172` does not establish whole-job headroom. |
| HELD does not account for allocation beyond the reservation | **Protocol behavior is now clarified, but the operational blocker remains.** Rejecting over-reservation settlement makes a preventive bound necessary; the current guard does not supply it. Finding 1. |
| Uncertain reserve/commit RPC outcomes | **[MAJOR] Not re-reviewable.** No ledger client/job reconciliation implementation is supplied. In-process copying does not resolve uncertain RPC outcomes. |
| Deadline settlement and restart/recovery behavior | **[MAJOR] Not re-reviewable.** Existing outputs are still refused (`repack_h5.py:197–199`); no adoption/reconciliation path is shown. That refusal is safe, but is not a recovery procedure. |
| Unsupported 12–15-hour completion estimate | **Still unsupported by new operational evidence.** Full source/output hashes and read comparisons remain (`repack_h5.py:131, 167`; `verify_repack.py:181, 248, 291`). The new split avoids an important redundant all-root hashing cost, but supplies no real-root timing. |
| Excessive verifier RAM and unbounded problems | **Partly fixed.** `Problems` retains only 20 messages (`verify_repack.py:53–60`), and original file lists are no longer all retained together. **[MAJOR] Full-manifest memory remains unbudgeted:** both row dictionaries and tuple lists are retained (`verify_repack.py:281–282`). Replay mismatches also accumulate in full at line 264; the identity comparator repeats that pattern at `compare_manifest_identity.py:31`. |
| `--root` hashes all original HDF5 files | **Fixed.** Selection precedes the original-HDF5 SHA calculation (`verify_repack.py:286–294`). |
| Server compatibility test outstanding | **Still outstanding.** Reporting `hdf5_version` is useful (`repack_h5.py:168`; `verify_repack.py:248`), but the supplied synthetic tests do not establish behavior on the server stack. |

---

## 8. Large/small rule: implementation is correct within its stated scope, but its key regression test is missing

**Sources:** `verify_repack.py:228–244`; `tests/test_repack.py:301–323, 349–358`.

For ordinary datasets in the same file, the implementation correctly enforces:

\[
\max(\text{large ends of sample }i)
\le
\min(\text{large starts of sample }i+1).
\]

It also correctly:

- fails a sample without a usable large dataset;
- fails positive storage without an offset;
- counts zero-storage datasets separately;
- reports rather than rejects small-data drift;
- implements nearest-rank P99 and median as described (`verify_repack.py:44–50`).

I do not find an arithmetic or boundary error in that rule.

**[MINOR] The tests no longer distinguish this interval rule from a large-minimum-only rule.** The ordinary fixture has one large dataset per sample (`tests/test_repack.py:77–78`). Test 14 reverses those large datasets. Test 17 also has only one large dataset per sample.

Add a two-large-dataset case with:

```text
A1 < B1 < A2 < B2
```

where sample minima increase but large intervals interleave. That is the specific regression the revised rule is supposed to prevent.

The disclosed exclusions—small-data pooling, variable-length heaps, metadata, filesystem extents—remain real limitations, but are not defects relative to the changed acceptance policy.

---

## 9. `compare_manifest_identity.py`: the narrow comparison is implemented correctly

**Sources:** `compare_manifest_identity.py:15–24, 30–40`.

For well-formed manifests:

- Both input-file checksums are verified.
- The four-field set is required.
- Identity sequences are compared row by row.
- Length differences fail.
- A root containing more than one old/new hash pair fails.

On a passing identity comparison, `len(pairs[root]) == 1` does establish one old hash and one new hash for that root. I do not find a row-order or per-root-uniqueness bug here.

But **PASS does not mean that the new artifact hash identifies the verified output**. The helper never opens an artifact or reads a verifier report. A constant arbitrary new hash per root can pass, as intended by its narrow comparison logic.

The operational gate therefore still needs to connect:

1. the actual restarted dataset’s emitted manifest;
2. this identity comparison;
3. each root verifier’s `new_h5_sha256`;
4. the artifact the trainer will actually open.

That connection must happen before training updates. The helper’s docstring saying “before it starts” is not evidence that the training entry invokes it there.

---

## Bottom line

The genuine improvements are substantial: `None` handling, supported HDF5 types, root attribute copying/type checking, original top-level name checks, realpath binding, exclusive creation, bounded root diagnostics, and root-scoped hashing are implemented.

The immediate approval blocker remains **the allocation ceiling**. Before claiming reservation safety, test and enforce final retained allocation—including exceptional close and pickle/directory allocation—not merely that `OverrunStop` eventually occurs.

For verification, the highest-priority additional fixes are:

1. Bind every checked dataset/extent to the intended HDF5 artifact and reject unsupported external/VDS dependencies.
2. Close the file-list scalar/dtype-metadata comparison holes.
3. Establish the matching order-only/root/real-training-manifest gates and stable-artifact conditions.
4. Run the cap tests and real-root pilot on the actual server stack.

**A 256 MiB cushion may work in practice. This code and these tests do not prove it, and they certainly do not keep allocation below `--max-allocated-bytes`.**