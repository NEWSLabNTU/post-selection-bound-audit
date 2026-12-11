# Compact-review file-count reconciliation

- The user approval text says “34 private research files.” It is preserved verbatim and is not rewritten.
- The fixed API specification actually contains 33 unique whitelist paths, including the review request and approval record.
- The API caller's input manifest for the completed BLOCK review likewise contains those 33 supplied files; Claude described them as “32 supplied documents plus the request.”
- No thirty-fourth private file was sent. Sending 33 files is a strict subset of the approved maximum/scope, not an expansion.
- The follow-up verifier therefore fail-closes unless the fixed original review specification contains exactly 33 unique paths.
