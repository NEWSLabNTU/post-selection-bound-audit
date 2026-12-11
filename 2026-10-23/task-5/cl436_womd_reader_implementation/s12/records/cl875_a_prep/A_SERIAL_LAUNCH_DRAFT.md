# CL436 A serial launch design

Use this draft for the later host-specific release review. Configuration and paths below are placeholders awaiting signed binding. The local package has no host launcher with runnable production arguments.

## Signed bindings and order

1. Bind the exact candidate archive and member manifest, interpreter and native files, stage and adapter receipts, A release and digest, one fresh task-owned run root, external audit directory, append-only launch registry and exclusive lock outside the run root, environment record and digest, both import-closure checkpoints, and the T3 r2 script and argument vector. A is stand-in only. Have the staging owner bind the current host's memory and disk with current CL417 and MTR occupancy. Identify who may terminate a capacity wait.
2. Before a host launch, the reviewer checks the launcher digest and the then-current occupancy with the designated process and filesystem receipts. Start through `nvidia-smi` before the launcher action as in r6. The signed fixed launcher runs detached with `setsid nohup nice -n 19 ionice -c2 -n7 PY -I -B FIXED_LAUNCHER`, captures output in a new external file and uses empty stdin. The fixed launcher has no user-supplied mode, root, arguments or retry switch.
3. Fsync an invocation record before checks and acquire the external exclusive lock. Refuse an already admitted rehearsal identity or occupied run root. Keep the lock through all children and their serial checks. Verify the control record, interpreter, environment, deployed members, native libraries and staged inputs by digest. Verify mandatory stages, task containment, budget and single-worker configuration. Wait for declared capacity before creating the run root exclusively. Record capacity waits and recheck capacity before each phase.
4. Before each reader process, run the applicable import walk and T3 r2 in the approved environment, verify staged inputs and recheck the exact allowed accumulated run state. An initial root must be empty. Before a later phase require exactly the earlier complete states, the one bound release record, one synthetic access record per prior seed, rehashed products and the three shared files. Refuse an extra seed state, access, unexpected file, or STOP. Rehash any allowed administrative files outside the manifests. An absent check blocks the phase.
5. Fsync the will-start record and record each child PID. Give each child its own session, empty stdin, a new external output capture and a distinct exclusive `--launch-history` path. Hold the launch lock across the child. Wrap it in the pinned GNU time executable using `-f %M -o NEW_RSS_FILE`. Record the maximum RSS in KiB from the external file and the real process exit or signal. Use no time or address-space limit.
6. Follow `serial_a_policy.py` for ordered start and return. Verify return code 0, complete state, exact access-line count, positive external RSS and zero manifest mismatches before starting the next phase. Stop at the first failed criterion and preserve original evidence. After completion use `check_a_outputs.py` on 241. A later signed control receipt supplies the staged context comparison, per-phase receipts, wording and adapter digest. Report bounded status, coverage, counts, sizes, RSS and recorded checks. Keep all window rows, generated coordinates, effect values and readings on 241.

## Child command shapes

Use the package root as the working directory and the signed environment as the entire child environment. Include the three numerical thread variables set to 1, an empty CUDA visibility filter, task-owned TMPDIR, PYTHONPATH in reviewed order, PYTHONNOUSERSITE=1 and PYTHONDONTWRITEBYTECODE=1. Disallow PYTHONOPTIMIZE. Match probe and reader flags and interpreter. The launch controller uses isolated mode while the child commands below preserve the reviewed module resolution.

```text
PY -B IMPORT_WALK seed IMPORT_PLAN IMPORT_SHA
PY -B IMPORT_WALK joint IMPORT_PLAN IMPORT_SHA
PY -B T3_R2 SIGNED_T3_ARGUMENTS
TIME -f %M -o RSS_06 PY -B -m womdr.entry --config CFG --mode standin --root RUN --release REL --release-sha REL_SHA --launch-history HISTORY_06 seed 20261006
TIME -f %M -o RSS_07 PY -B -m womdr.entry --config CFG --mode standin --root RUN --release REL --release-sha REL_SHA --launch-history HISTORY_07 seed 20261007
TIME -f %M -o RSS_08 PY -B -m womdr.entry --config CFG --mode standin --root RUN --release REL --release-sha REL_SHA --launch-history HISTORY_08 seed 20261008
TIME -f %M -o RSS_JOINT PY -B -m womdr.entry --config CFG --mode standin --root RUN --launch-history HISTORY_JOINT joint
PY -B CHECK_A_OUTPUTS RUN CONTROL_RECEIPT CONTROL_SHA
```

The joint command's release linkage is the fixed launch record and the earlier seed products. The real-run rule goes further than this rehearsal draft. A later formal launcher must key its exclusive registry to evaluation identity across all roots and refuse any resumed seed or joint following first access. Before first access a clean refusal may be considered separately under the signed release and only if durable records establish both no state claim and no access.
