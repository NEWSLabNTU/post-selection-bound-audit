# v1.5 requirement matrix

| Requirement | Implementation | Evidence |
|---|---|---|
| Independent no-PID mode | `close-held-uncreated-sync-evidence` | sync-mode PASS |
| Not a caller boolean | manifest plus five scheduler-read files | missing modes reject |
| Exact source binding | reviewed controller/gate SHA-256 constants | tampered controller rejects |
| Synchronous return | parsed state and uncaught controller traceback | success event proof |
| Pre-write failure | exact gate hash and EXTENSION_REQUIRED traceback | root remains absent |
| Complete same-user live scan | cmdline/cwd/fd scanner with permission accounting | two scans PASS |
| Found process reference rejects | scan references fail closed | explicit counterexample PASS |
| Incomplete/permission scan rejects | `complete=false` or unreadable list | explicit counterexample PASS |
| Other close rules unchanged | reuses v1.4 event/zero/artifact/root checks | PID regression PASS |
| Future PID recording | D integration instructions | no historical value fabricated |
