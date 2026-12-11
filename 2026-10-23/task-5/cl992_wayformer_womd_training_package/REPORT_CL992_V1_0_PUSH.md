# Push report CL992: Wayformer WOMD training registration v1.0, frozen and timestamped (2026-12-08)

Tier 3 - if this record is wrong, the registration's timestamp would be cited for bytes it does not cover; recovered by: the commit and the sum list are public and can be re-verified from any clone.
Action: none

Written 2026-12-08 09:12 by the session 「Wayformer 装批修订审查（6）」. The push itself was made at the owner side's request of 2026-12-08 to freeze and push for a timestamp [C01].

## What was pushed

- Repository `https://github.com/YatmingLuk/agent-selection-audit-registrations.git`, folder `push_cl992_2026-12-08_wayformer_womd_v1_0/`.
- Commit `2b65bf7603e95f86f300170f3a2d47d97af52c51`, committer time 2026-12-08 09:09:45 +0800; after the push the remote `main` points to it [C02][C03].
- 16 entries in `SHA256SUMS_push_cl992.txt`, whose SHA-256 is cc6cbf4ce20b936bbe391c1a1de16c90c8cab1de7fad87795852fb225d037d45 [C04][C05][C11]: the 15 files copied from T5 by `code\stage_push_cl992_v1_0.py` [C06], each checked against its source by the script, plus `README_push_cl992.md`.
- The frozen registration `WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` has SHA-256 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a in the clone [C07]; the candidate it repeats from line 2 on has 4fd048aead620150e79df31325c52000432694b531a58e45e89a43c8923104ee [C08].

## Verification from a fresh clone

- A clone made with `core.autocrlf=false` checks all 16 entries OK, and its sum list is byte-identical to the staged one [C04][C09].
- The first fresh clone used this PC's system setting `core.autocrlf=true` [C10], and in this session's tool output its `sha256sum -c` could not read any of the 16 listed names, each read with a trailing carriage return [N01]. The committed bytes were not affected, as the second clone shows [C04][C09].

## Errors in this push

- The commit body says "15 files + SHA256SUMS_push_cl992.txt". The sum list has 16 entries: the 15 copied files and the README [C04]. The commit was not amended.

```claims
C01 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 4 | contains "推送取时间戳"
C02 | output | T5\cl992_wayformer_womd_training_package\records\PUSH_CL992_V1_0_VERIFY.txt | regex ^HEAD 2b65bf7603e95f86f300170f3a2d47d97af52c51 2026-12-08 09:09:45 .0800$ | exactly 1
C03 | output | T5\cl992_wayformer_womd_training_package\records\PUSH_CL992_V1_0_VERIFY.txt | regex ^REMOTE_MAIN 2b65bf7603e95f86f300170f3a2d47d97af52c51\s+refs/heads/main$ | exactly 1
C04 | output | T5\cl992_wayformer_womd_training_package\records\PUSH_CL992_V1_0_VERIFY.txt | regex : OK$ | exactly 16
C05 | output | T5\cl992_wayformer_womd_training_package\records\PUSH_CL992_V1_0_VERIFY.txt | regex ^SUMS_SHA256 cc6cbf4ce20b936bbe391c1a1de16c90c8cab1de7fad87795852fb225d037d45$ | exactly 1
C06 | sha | T5\cl992_wayformer_womd_training_package\code\stage_push_cl992_v1_0.py | c51a313e65d658424c266018841b3017b740bb71eaf0b22953318a1432dbee32
C07 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C08 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_CANDIDATE.md | 4fd048aead620150e79df31325c52000432694b531a58e45e89a43c8923104ee
C09 | output | T5\cl992_wayformer_womd_training_package\records\PUSH_CL992_V1_0_VERIFY.txt | regex ^SUMS_EQUAL_LOCAL$ | exactly 1
C10 | output | T5\cl992_wayformer_womd_training_package\records\PUSH_CL992_V1_0_VERIFY.txt | regex ^SYSTEM_AUTOCRLF true | exactly 1
C11 | sha | T5\cl141_timestamp_repo\repo\push_cl992_2026-12-08_wayformer_womd_v1_0\SHA256SUMS_push_cl992.txt | cc6cbf4ce20b936bbe391c1a1de16c90c8cab1de7fad87795852fb225d037d45
N01 | nocode | the reviewer's account of a command output in this session's tool record, not an assertion about project code
```
