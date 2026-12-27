# HP07-a01 FD r2 differential review [N01]
Tier 3 - Incomplete receipts must stay locked. Preserve the unspent attempt.
Action: none

This revision addresses both findings in revhp4. It is a PC candidate awaiting independent review. No server contact, namespace creation, activation, runtime invocation, scoring or Q6 occurred during the revision [C01][N01].

Compared with the preceding FD candidate, 50 of 51 members are byte-identical. The five diffs cover the bridge, files.json, CODE.tsv, operator bindings and PC receipt check. The 52-entry archive has no admission. The outer operator changes four digests. The fourth review reference must identify the actual acceptance of this revision. The earlier REVISE cannot supply acceptance [C01][C02][C03][C04][C05][C06][C07][C08][C09][N01].

- The bridge recognizes individual standard mounts at /dev/null, /dev/zero, /dev/full, /dev/random, /dev/urandom and /dev/tty. Both ends check the exact name, character type and major/minor using lstat. HELLO binds raw mountinfo and each node's device, inode and rdev across the two views. The private bound event still records the original mountinfo digest. No directory prefix exception is added [C05][C06][C09].
- The authenticated PC envelope carries the actual invoke fields pid, wrapper, status, exit and proof alongside the original signal, provenance and timing evidence. Supply outer.bound as the decoded authenticated event [run, admission SHA, timestamp, [host parent PID, namespace parent PID, birth, mountinfo SHA]]. The accepted admission digest is pre.admission_sha256. Compare outer.pid with the host parent and heldout.pid with the namespace parent. The wrapper is distinct [C05][C06][C07].
- Require PENDING_PC, a successful original exit and matching nonzero lowercase SHA-256 values for outer.proof, heldout.pending_sha and original_readback.pending_sha. Each is the digest of pending.pc. The internal controller proof for closed.json has different semantics. A legacy outer.pending_sha, if present, must agree. Missing or conflicting evidence keeps LOCK. The successful PC state remains ACCOUNTED_ONLY [C05][C07][C10][C11].

Static checks cover archive equality, administrative references, AST order, device selection, receipt field order and guards. They do not demonstrate live behavior [C08][C09][C12][N01].

```claims
C01 | sha | T5\cl1307_keyan10\work\revhp4.txt | 852f6b1991699c89638dbc350be103759ed190cdb74b8a033cc4dbbe949bff0a
C02 | sha | T5\cl1307_hp_fd_r2\files.json | 8a7fa1274abef0406fffbcb0432f4df2cbb97202b5f3b13f5e78b3da43c8b341
C03 | sha | T5\cl1307_hp_fd_r2\CODE.tsv | 3f1ebf66144429816758a95cbbff06db471b2236d219f93203328f5098e96c91
C04 | sha | T5\cl1307_hp_fd_r2\code_only.zip | 47280697e39af7d2a7dbd430b5ee4c554fd0b7511fddc6576eca5d17bd5e8da4
C05 | sha | T5\cl1307_hp_fd_r2\origin_outer.py | 417213896714f186f2e28a0bdcb1cc697b0ebe4096a9b4b34cd4ed686080c77c
C06 | sha | T5\cl1307_hp_fd_r2\patches\hp07_fd.py | da43f2e62904d57f36c7a55158b4997ff266e0a704ec6be625e0c022ef123597
C07 | sha | T5\cl1307_hp_fd_r2\pc_reconcile.py | 92e0ebe2aa9966009a14893bfc0bb3452fe2317feafd902b40e60498987cb11e
C08 | sha | T5\cl1307_hp_fd_r2\build_pc.py | 31fd4fdccb7db953f3b1f03d58a7906716e37d6fe88b0b4d0872cbab0bd375f4
C09 | sha | T5\cl1307_hp_fd_r2\SHA256SUMS.txt | 8fe9c77f04cd4f62077838acaf5a7d045407d7fae144aa4c12e7679ae2d57775
C10 | sha | T5\cl1307_hp_fd\patches\cl1307_keyan10\hp\controller.py | 0ebe3c9b79c12172f1d285108bdab9eda102347186d2179710d09dde2fe5fedd
C11 | sha | T5\cl1307_hp_fd\patches\entry.py | 0cf2430588be1a40a142447a7bd572da3b954388d8ec6c6c28a4879d54bcf773
C12 | sha | T5\cl1307_hp_fd_r2\static.txt | 1de55679da525b771d59f18e71549145885242bd94612514aebd635c4a934218
N01 | nocode | Scope and review status of local revision
```
