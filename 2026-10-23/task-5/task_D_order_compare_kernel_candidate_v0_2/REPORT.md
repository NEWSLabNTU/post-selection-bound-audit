# v0_2 local correction result

Final local tests: 68, exit0; implementation hashes before and after equal. Raw argv/time/exit/hashes are in local_tests_final_02/RUN.json; stdout/stderr retained unchanged. ACTUAL_LOCAL_TRACES.json mechanically extracts printed real pipe and mocked entry records.

Initial local_tests_final run retained: 68 tests, one failing test expected POSIX string literals when the Windows Path fixture produced backslashes. Only that test expectation was corrected to the supplied Path representation; server/runtime implementation files were unchanged between the two runs. The finalizer was updated to reference the new retained test directory. The initial real short-frame pipe test already passed.

The short-frame test invokes actual _transport with a real local standard-library Python child. Its flushed readiness is observed while child.poll is None and before final/EOF. The real validation entry's nine-case sequencing and first-failure stop use explicit transport/systemctl stubs. V2 local tests cover the actual mkdir function on a local temporary fixture and mocked exec/shell return boundaries; no actual /bin/sh, fork, Landlock or Linux namespace is run locally. V7 tests use synthetic marker/wait/counter/query records and actual validators, not real SIGKILL/OOM/SSH faults.

V8 parent decision is recorded in DECISIONS.md. The wire protocol is byte-identical to v0_1. Resources, stages and lifecycle remain unchanged. Added memory.events reads serve only to exclude OOM as V7a's intended signal outcome. A deployed unshare behavior different from the bound expected -9 convention is UNKNOWN/failure.

All V1–V8 Linux effects remain NOT_RUN. Server authorization is false. Real comparison stays BLOCKED_NOT_RUN because exact deployed Trainer/DataLoader/Lightning device/precision path is absent. No code/config/identity/starting_frame change in the comparison subtree. No SSH, SDK, actual scientific data, H5 or training operation this turn.

Original v0_1 was checked against its existing FILES manifest. FINAL.diff is the complete selected source/test/document delta; it contains no expanded embedded bundle repr. KEY_FUNCTIONS.md contains the actual changed boundary functions with hashes and ranges. Pending approval binds FILES.json and does not approve execution.
