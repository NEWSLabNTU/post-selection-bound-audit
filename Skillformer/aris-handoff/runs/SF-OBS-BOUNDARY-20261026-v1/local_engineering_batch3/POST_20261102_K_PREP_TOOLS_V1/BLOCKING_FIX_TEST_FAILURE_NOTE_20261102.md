# B1-B4 repair test failure note

Date: 2026-11-02 (Asia/Shanghai)

Two pre-final failures are retained in this note rather than erased:

1. The first non-escalated WSL launch failed before test startup with `Wsl/E_ACCESSDENIED`. The same explicitly approved local test was then run through the approved WSL execution boundary.
2. The first fault-injection run reached the real `k_gate` and correctly rejected the synthetic nonzero missing-row report, but the test harness attempted to catch `formal_k_boundary_v6.BoundaryError`. The exception is exported by `formal_data_boundary_v5`, so the harness itself raised `AttributeError`. Only the new test harness was changed to catch `data_boundary.BoundaryError`; no production gate logic changed.

Neither failure contacted a server, opened real data, used a GPU, ran K, or modified the real execution policy. Final passing evidence is stored separately and does not replace this note.
