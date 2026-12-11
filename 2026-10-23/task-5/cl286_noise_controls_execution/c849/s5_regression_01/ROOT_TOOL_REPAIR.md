# Root checker encoding correction before retry

The first root-check invocation terminated before a verdict while generating its textual difference. The saved original traceback and ENCODING_DIAGNOSIS.json establish that both truth-source files round-trip UTF-8, while the Windows default cp936 cannot decode them. This is the executor's text-rendering tool error, not a candidate comparison mismatch.

Under discipline v4 E, use a new audit_candidate_utf8.py and new output root root_review_utf8. Changes specify UTF-8 at the existing text reads and change only the output destination to retain the failed root. All hash comparisons, expected members, changed-file allowlist, original parity helper, missing-file classification and assertion predicates remain unchanged. Retry this checker once; stop on any remaining error or comparison mismatch. No source or previous output is modified. The original output and both scripts are retained.
