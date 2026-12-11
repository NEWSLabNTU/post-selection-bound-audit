# Saved trace parser repair

The first local scope parse rejected a failed `unlink("")` call. The retained-wire diagnostic shows that strace aligns the return column with multiple spaces. The parser's empty-unlink recognizer required one space, although the actual disposition is still `-1 ENOENT`. The only other relative mutation calls in all five traces are the already-resolved task-local probe cleanup calls.

Save the parser as r3 and change only this recognizer to accept whitespace between the closing parenthesis and the same failed ENOENT result. Use a new decoded-output directory so the first partial decode remains intact. Rerun once on the same local `wire.jsonl`; do not contact 118 again or change any data-path or successful-write expectation. First stdout, copied first stderr, raw diagnostic and old script are retained.
