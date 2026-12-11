# Exact local launch-preparation delta

No candidate file and no `execution_01` file was modified.

- `APPROVAL_ASCII.json`: same parsed JSON object as `execution_01/USER_VALIDATION_APPROVAL.json`; only non-ASCII string bytes are represented as JSON `\\uXXXX` escapes. This retains the same message IDs, quoted user text, scope and authorization fields. It is not a new approval.
- `TRANSPORT_ASCII.json`: same parsed JSON object as `execution_01/TRANSPORT.json`; all bytes are ASCII. Private credentials remain path references and are not read.
- `prepared_wrapper.py`: prepared future wrapper uses the two ASCII files and new `execution_02`. Its summary returns `{state: NOT_REACHED, case_directories: []}` when a pre-entry failure leaves no `cases` directory, rather than calling `iterdir()` on a missing path.
- `local_check.py`: pure-local default-encoding parse and object-equivalence fixture, including Chinese authorization text and a Chinese path. It also reads the existing entry exit/stderr and tests the missing-case summary. It never calls the entry or SSH.
- `PREPARED_COMMAND.json`: records, but does not execute, the future command. A new explicit approval is required.
