# Gate F rev4 Linux synthetic validation

Date: 2026-10-22 UTC

## Scope and identity

- Account: `thsxw`, uid 1000090.
- Host: `newslab-server243`.
- Exact project root: `/mnt/disk1/thsxw/unitraj_av2_v1`, owner uid 1000090,
  gid 1000001, mode 755, device 2049, not a symlink.
- Exact temporary directory:
  `/mnt/disk1/thsxw/unitraj_av2_v1/.gate_f_rev4_test_20261022T131051Z`.
- Mount observed as ext4 `rw,relatime`; `f_frsize=4096`, block size 4096.

Before execution, load average was 11.13/10.53/8.32 on 32 CPUs and available
memory was 27,662,872,576 bytes. No other-user command lines or data were read.

## Resource controls

- One CPU process; no multiprocessing or subprocess workload.
- `timeout 30s`, `nice -n 10`, `ionice -c 3`.
- Virtual-memory limit 256 MiB.
- No GPU initialization.
- Largest synthetic payload 2 MiB; total live allocation 1,130,496 bytes,
  below the authorized 16 MiB plus metadata.
- No DB, confirmation/sealed data, conversion, pilot, training or project repo
  modification.

## Hash binding

Remote SHA-256 values were checked before import:

- `bounded_writer.py`: `d73631305a1584f81f85f553464ba5d1d6b58492719d6894ffc30b7fc0681e19`
- `format_adapters.py`: `274819c248c83785db8ca256e17b3c4f168e083b58ce04a1e91d7d7b636ba0b9`
- `index_loader.py`: `6dd2a564cd1f0956cfceba71fa2ecc2bffc0c8a23a22bca803715c5694e6e126`
- `adapter/__init__.py`: `87d93fea4c54269c94280a4c2e9a48c4fc5192ba390dab907103f3ade8f13f6e`
- test script: `2bf6da0f23711f9e7d4f6e272d115d1b4ec6663eb511e2c9f9f6b632e7caa03f`

## Results

Process exit code: 0.

- Over-cap ordinary artifact: rejected before creation; allocation remained
  20,480 bytes before/after and artifact was absent.
- Many-small-file case: 256 files, observed writer-root allocation 1,085,440 bytes.
- State replace failure: exactly one `budget_state.next.tmp`, zero UUID temps,
  observed root allocation 20,480 bytes.
- Total live allocation: 1,130,496 bytes.
- Returned result JSON SHA-256:
  `646c9cb3f8a0f113f9e89cf29c062410b3029cf35db0c7d24efefa2c1b3e99c1`.

## Cleanup

The result was first copied back and validated locally. Cleanup then required the
temporary directory realpath to equal the exact expected path and its dirname to
equal the project root. `find <exact-dir> -xdev -depth -delete` was limited to that
directory. Postcondition `test ! -e <exact-dir>` passed. No existing project or
other-user path was modified.

## Evidence boundary

This run confirms the rev4 implementation behavior for the tested mutations on the
target host/filesystem. It does **not** establish a worst-case ext4 directory,
extent-metadata, xattr/ACL, bigalloc or transient-allocation bound. The production
config correctly retains a null directory allocation proof input and fails closed.

## Current-hash follow-up

After adding manifest-derived artifact-count and explicit path-layout bounds, the
current adapter hashes became:

- `bounded_writer.py`: `8692d423cb797c44a8856aadb3fb9a5925940ad9c5f9867cefecd0565c687766`
- `format_adapters.py`: `77a359f98c4f6561cb97feeb202824292868cdf6ca0941d56b3a8a908203747f`

The first follow-up run failed safely because its obsolete synthetic fixture used
three relative components (`nested/scenarios/file`), while the new reviewed layout
allows at most two. The failed `run/` was retained. A corrected real-layout fixture
(`scenarios/file`) ran separately as `run2/` and passed with exit 0: 256 files,
1,081,344 allocated bytes, total live allocation 1,126,400 bytes, over-cap artifact
absent and one fixed state residue. Returned result SHA-256:
`34b6b561b962ef3b0a79da76bebb90ae9932bfc7e2c117dc82f2c1960e9b147a`.

Only after the successful result was locally validated were both retained `run/`
and successful `run2/` removed as part of the exact test-directory cleanup. The
postcondition that `.gate_f_rev4_test_20261022T131719Z` is absent passed.
