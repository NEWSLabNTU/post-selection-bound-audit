# S7 local sending conditions, journal and path portion

Governing origin: S7 r2 properties 1 and 2, inheriting S6 preparation 4 and 5. These checks do not invoke SSH.

Script desktop_controls.py SHA-256 2c145b5665df2a809659d03fc5fe94ce9f4daa6363c6ade5155f171cebe3314a.
Input SYNTHETIC_BASELINE.md SHA-256 b44ad76d5248a1af9dbd6519b2305ce5072465a4060defeef58c032a8d334024.
Negative input MALFORMED_BASELINE.md SHA-256 51165082ac1ab3267a0e528395472ce418f9ff5acfd2f45f5324db7534d3d307.
Guard f4_guard.py SHA-256 b4b53e0b459b1f9b1a3b9c3c7bd5b643f882251ab79a73f19962d614286abc07.

| Property | Positive and expected origin | Negative |
|---|---|---|
| Actual protected root is blocked before open | Generated synthetic baseline remains readable, S6 guard requirement | Actual operational journal open raises the guard's exact message, before filesystem access |
| Two numbered entries and trailing unnumbered headings are consumable | Both unchanged controller copies return 2, then append returns 3, S7 property 1 | Preserved malformed baseline raises original no-numbered-entries error |
| Producer, append and existing receipt agree | Actual native append bytes equal native receipt_entry output, existing_receipt returns the append acknowledgement, idempotent second append changes no bytes | Same receipt key with changed seed raises authoritative-content mismatch |
| Candidate source identity | Copies of controller/runtime equal owning revision11/revision12 bytes | Any mismatch raises before native journal methods |
| Root and bounded-path prerequisites | All seven named case roots absent; original bounded_evidence accepts initial and continuation paths <=240 characters | Original bounded_evidence retains its rejecting branch; neither threshold nor path algorithm is changed |
| Real local capacity | Actual free bytes >=80,000,000,000, S6 retained threshold | Below threshold rejects |

Invocation uses native Python 3.9.13, -B. Save stdout, stderr and Python exit code independently. A new unexpected rejection stops before any sending. No acceptance predicate or baseline is changed after observing this run.

Generator note: prepare_desktop.py's console field named producer_sha256 accidentally refers to the adapted native-driver source variable after variable reuse. It is not used as an identity input. The checks above compute each actual owning controller/runtime hash directly; the mislabeled console metadata is retained without rerunning generation.
