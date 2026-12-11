# F4main witness construction: advisory analysis

Labels: **[O]** observed in the packet, **[I]** source-order inference, **[H]** hypothesis. Nothing was executed. The CPython internals below are recalled from memory, not checked against the remote build.

## 1. Mechanism

**Established**
- [O] The candidate ran as `__main__` to line 1197; `--help` raised `SystemExit: 0`, printed as a traceback rather than ending the process. A `>>>` prompt then executed the piped line, and `parent()` line 73 raised `AttributeError` on `main.__file__`. The suggestion "Did you mean: '__name__'?" shows the object was a module with `__name__`.
- [O] The driver failed at line 39, not line 37, so the `-i` subprocess returned 0 despite the exception.
- [I] Lines 81 and 83 never ran, so this invocation created no `main_witness` directory and no child. No listing or process query confirms this.

**Hypothesis (strong, unverified on the target build)**
- [H] CPython's script runner sets `__main__.__file__` and `__cached__` itself, then deletes both when the script finishes. Under `-i`, SystemExit is printed instead of exiting, the deletion happens, and only then does the REPL read stdin.
- [H] If so, the failure is deterministic for this construction: independent of `--help`, the fixture, the candidate and the OS. The same driver would fail identically on retry.
- [H] The REPL's return code overwrites the script's, which explains the rc 0. In this construction rc 0 carries no information.

**Secondary consequence (source knowledge)**
- [H] `multiprocessing.spawn.get_preparation_data` reads `__main__.__file__` to tell the child what to load as `__mp_main__`. With `__spec__` None and `__file__` absent, the child gets no main fix-up.
- Deleting the line-73 assertion would therefore only move the failure to `main.run_role` in `child_target` (line 64). The witness needs `__file__` for the spawn itself, not just for the check.

**Minimal diagnostic (local, raw values only)**
- A throwaway `probe.py` defines one function, prints `'__file__' in globals()`, and optionally raises `SystemExit(0)`.
- Run `python -B -i probe.py` with piped stdin that prints: `sys.version`, dunder keys of `sys.modules['__main__']`, presence of `__file__` and `__cached__`, `__spec__`, `probe_fn.__code__.co_filename`, and the keys of `get_preparation_data('x')`.
- Run two cells: with and without SystemExit.
- Prediction under H: `__file__` present during the script, absent in the REPL in both cells; the function is retained; no `init_main_from_path` key.
- If absent only after SystemExit, or the function is missing, look for a different mechanism (for example a replaced module).

**Limitations**
- A local build is not the remote miniforge 3.10 build. I believe the behaviour is stable across CPython 3.x, but I have not verified 3.13+ (new REPL) and other implementations may differ.
- `get_preparation_data` is semi-private, and Windows takes different spawn branches.
- The real helper cannot run on Windows unmodified: `p14_common` hard-codes a POSIX `REMOTE`.
- Discipline F requires one read-only server confirmation of any local conclusion. That belongs to the separately authorized task.

## 2. Construction alternatives

The checker requires `parent_main` to come from `main.__file__`, the child module to be `__mp_main__`, `auth_returns==1`, and a scope log showing the manifest open with no forbidden suffixes. The native code requires the child's `sys.modules['__main__'].__file__` to hash to the manifest pin and resolve beside `cl286_runtime.py` (lines 99–104).

**B (preferred): run `parent()` while the script is still alive**
- Drop `-i` and stdin. A parent-only harness hook (for example a `sitecustomize` on a harness path) wraps `argparse.ArgumentParser.exit` or `sys.exit`. When the candidate's `--help` path exits, the hook calls `f4_main_auth.parent(root)` first.
- At that moment `__file__` is interpreter-assigned, all top-level definitions exist, and spawn happens from inside `main()` under the `__main__` guard. That is closer to the production `child_role` than the REPL state was.
- Candidate bytes, `authenticated()`, `f4_main_auth.py` and `check_main.py` can stay byte-identical. Rc becomes meaningful: an exception in `parent()` propagates and gives rc 1.
- Harness changes: driver lines 33–35, one new hook file, and the hook must be provably inert in the spawn child (which inherits the environment).
- All four properties are preserved. It is a harness revision, reportable under S6 line 41 as "what it exercised", not a criterion change.
- Conditions: the unsupplied `cl286_analysis` and `cl286_roles` must not react to the added path, and the hook must fire only for the candidate's parser.

**A (fallback, needs explicit ruling): restore `__file__` in the stdin line**
- This is a one-line driver change and the checker would pass.
- But `parent main path` and `parent native file` become harness-supplied tautologies, and the path the spawn child loads is chosen by the harness rather than the interpreter.
- The child's authentication is still genuine. The parent-identity half of the S6 row ("actual loaded main-module identity") is weakened while appearing to pass.
- If chosen, it must be declared as a change in the meaning of those rows. It should add independent parent evidence (`run_role.__code__.co_filename`, code-object identity), which is itself an explicit checker addition.

**Rejected**
- **Removing or relaxing line 73:** fails later, as shown in section 1.
- **`-m cl286_truth`:** spawn then initialises main by name, unlike production's path launch (`detached_argv`).
- **`runpy.run_path` from a wrapper:** the interpreter's real main is then the wrapper.
- **Named import:** explicitly excluded by S6.
- **`atexit` trigger:** spawning during finalization is version-fragile.
- **Shadowing `cl286_preflight`:** a production-module substitution that `authenticated()` would inspect, and the help path never reaches it.
- **Background-thread trigger:** racy.

**Checker observations (not change requests)**
- `negative()` mutates a record field and confirms `eq` rejects it. That is a checker-level control, which S6's "authentication/check control" wording literally admits, but it does not show `authenticated()` rejecting a substituted main.
- `named_truth_import`, `passed_auth_return` and `access_object` are literals backed by in-process assertions. Their weight rests on the helper's pinned bytes.
- Strengthening either point is an explicit criterion addition.

## 3. Conditional use of the six-case premises

**Why the six are independent of the F4main failure**
- F4main ran last, in its own case root, through a separate driver.
- [I] The failure occurred before any candidate authentication code, any witness directory and any child.
- If section 1 holds, the cause is specific to `-i`. It says nothing about candidate behaviour except that the candidate imported and reached argparse.

**Conditions on reusing the six case outcomes**
- The independent audit confirms the retained per-generation evidence, including the 13 unclassified pending records, the S9 credit for F4a generation 1, and the absent aggregate marker.
- The six cases do not themselves depend on `-i`. The native driver is not supplied.
- The F4main subprocess wrote nothing outside its root before `parent()` installed the guard. With `-B` and the help path this is plausible; it is unverified for the import-time behaviour of unsupplied modules.
- Candidate member digests are unchanged (the report's 41-member claim).

**Newly required evidence**
- The whole F4main row: positive witness, child exit, scope log, parent and child identities, the negative control.
- Process and directory disposition for the stopped invocation.
- A binding showing the new witness used the same candidate bytes (TRUTH and RUNTIME pins, the non-path manifest members) as the six cases. Fixture, package and freeze identities are path-specific and will differ; I cannot confirm how without the generation sources.

**Three separate levels**
- **Case acceptance:** six cases conditionally retained pending audit; F4main not accepted, authentication UNKNOWN.
- **Full F4 acceptance:** INCOMPLETE. It also needs the preservation row extended over the new witness and a report that passes its own document gate.
- **Production release:** nothing here supports it. S6 line 46 requires separate overall and cross-family review, and the witness covers authentication under main identity, not the production loop.

## 4. Bounded local preparation

**Required, in order**
1. Run the section 1 probe and record interpreter identities.
2. Choose B or A. Write the change record before any run: every changed byte, its purpose, and an explicit harness-versus-criterion classification. Keep the old driver, helper, stderr and stdout untouched as the first failure.
3. Run the complete construction end-to-end on a Linux stand-in with a synthetic fixture. This is the discipline's full dry run before a one-time step. It tests logic, not bound bytes, because `REMOTE` must be adapted.
   - Positive: exactly one PASS line, every checker row passes, the child is `__mp_main__` with a distinct PID.
   - Negative: the single-field record control; `-i` without `__file__` reproduces the original failure; a named-import variant trips line 26; the Access and forbidden-suffix tripwires fire; the hook is inert in the child.
4. Close or disclose the unsafe paths below.
5. Prepare fresh identities.
   - Use a new root; do not reuse `cases/F4main`.
   - `p14_common` pins `REMOTE`, `CASES`, `AUTHORITY` and `GOVERNING` (the S6 r3 digest). `approval()` pins the payload manifest.
   - Any harness change therefore needs a new manifest, plan, approval and governing digest. That is new authority, not a repair under the lapsed window.

**Actual unsafe failure paths (from source)**
- **Side-effect writes after authentication.**
  - `run_role` catches `BaseException`, so any exception after `authenticated()` returns (an `approved_factory` assertion, a tripwire) is swallowed.
  - Its `finally` then calls `persist_role_result` with `synthetic_root=None`. That creates `cfg['paths']['data']/continuation/<token>/` and writes `A1.result.json` and `A1.actual.json`.
  - The driver validates `dependencies` and `documents` but not `paths.data`.
  - The guard audits only `open` events. `mkdir`, `link`, `rename` and `unlink` are unguarded, so directories could be created outside the root before any open is refused.
  - The forbidden-suffix hook misses `.actual.json` because it is written through a `.tmp` file and `os.link`.
  - The child then exits 0. Acceptance still fails closed (lines 86–87), but the run is not side-effect-free.
  - Prep: prove from the fixture sources that every config path resolves under the case root, and add that as a pre-send check.
- **Orphaned child on timeout.**
  - If the child outlives `join(50)`, the parent's assertion fails, but multiprocessing's exit handler joins non-daemon children without a timeout.
  - The driver's 100 s timeout then kills only the parent, leaving the child running. That is contrary to S6's "no job left running".
  - Prep: explicit terminate/kill plus a disposition record in the helper, and a post-run process check.
- **Stale witness.** `mkdir()` without `exist_ok`, the `'x'` open and the PID checks are protective. Keep them.

**Optional**
- Authentication-level substitution negative.
- Parent code-object evidence.
- Guard coverage of additional audit events.

## 5. Missing facts, rejections, limits and framing

**Missing or unresolved**
- Exact interpreter build.
- Fixture `config.json`, `PREPARED.json` and the generation sources.
- `cl286_preflight`, `cl286_roles`, `cl286_analysis`, and the native driver.
- The S7–S10 dispatches and the evidence JSONs the report cites.
- **Driver identity.** The packet copy hashes `af68ef38…`, `F4main.before.json` records `driver_sha256 21b41559…`, and the S6 template is `b14eddcf…`. Traceback line numbers match the packet copy, but byte identity of what ran is not established here. It could be line endings, a different referent, or a different file. Resolve this from saved records before relying on source-order inferences.
- Whether this scaffold ever passed anywhere before.

**Cannot establish from these files**
- The six outcomes.
- Remote state after the stop.
- Absence of `main_witness` or of stray processes.
- That any revised witness will pass.
- Any authentication verdict.

**Framing challenges**
- The original construction did not have the main-module property at spawn time. If the section 1 hypothesis holds, the post-script REPL is a state production never spawns from, and it carries no interpreter-set file identity. "Preserving the original" should mean preserving the S6 row, not the `-i` scaffold.
- The report's "does not establish why" is fair on evidence. The likely cause is ordinary interpreter behaviour that a local dry run should have exposed, so the process gap deserves a line in the disposition.
- A checker pass is not the same as a preserved property: alternative A passes with two rows emptied of meaning.
- The F4a–F4e role children may already authenticate under `__mp_main__` if the native driver launches by path. Even if so, their records (`driver_path`, `driver_sha256`) do not show the module alias, and substituting them for the S6 row would be a criterion change.