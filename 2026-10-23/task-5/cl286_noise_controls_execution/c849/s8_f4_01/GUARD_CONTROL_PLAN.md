# S8 desktop guard acceptance

The local Windows controller uses subprocess.DEVNULL for stdin. S7 reached Windows error 87 while resolving the null device. S8 authorizes the exact device spelling before path resolution while retaining the existing denials. Use the bound Windows interpreter with -B to run guard_controls.py once, capture stdout, stderr and Python's own exit code separately, then stop on any mismatch. The only fixture file created is records/guard_control_synthetic_s8.txt.

| Property | Positive evidence | Negative / boundary evidence |
|---|---|---|
| Native local subprocess stdin | A harmless bounded child of this interpreter with stdin=subprocess.DEVNULL reads EOF, returns zero and emits no stderr. The audit hook observes the actual device name. A scoped synthetic file can still be created and read. | The suffix lookalike synthetic_suffix_nul under a protected root is denied. Exact os.devnull equality is the only device exception. |
| Existing protected roots and HDF5 boundaries | The current guard is the first hook deciding each synthetic negative open; a later fail-closed hook never receives a prohibited target. | One inert canary name below each protected root, and synthetic .h5 and .hdf5 paths below S8, must raise the original specific PermissionError. If any leaks to the second hook it aborts before filesystem open. |
| Other resolver errors remain visible | Resolver behavior for the synthetic file and ordinary subprocess remains native. | A narrowly injected OSError at one harmless S8 path must reach the caller with its exact message; the second hook would abort if swallowed. |

Sources: S8 r4 Windows guard row and S7 guard C07. Control SHA-256 051ae01f682137b2984f011838152771bed42d182493b19d9d5f5ae469523d30. S8 guard SHA-256 d9d22e21e33f72c2e62404c610d55d4af14b75cd5a703ff5ca39ccf1d54b7603. S7 template SHA-256 b4b53e0b459b1f9b1a3b9c3c7bd5b643f882251ab79a73f19962d614286abc07.
