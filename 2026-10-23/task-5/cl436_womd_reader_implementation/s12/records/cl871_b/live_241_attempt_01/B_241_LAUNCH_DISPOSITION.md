# CL436 item B · first launch request disposition

Tier 2 - The released job would read three scoped ledgers on the shared host. Keep the original connection evidence and the exact attempted payload attached to this disposition.

Action: none. Failure report under the owner-approved B release and CL635 discipline.

## 1. Result

The connection for wrapper request #5555 to 241 timed out at TCP port 22. The wrapper metadata records 2026-12-04 13:37:48 to 13:38:03 Taipei time, SSH rc 255, zero stdout bytes and the original connection timeout on stderr. The wrapper's Python process itself returned 0 by design. The recorded SSH rc governs here [C06][C07][C08][C09][C10][C12].

The first request has no remote execution evidence. The client failed at connection establishment, before a remote response. There are no preflight results, install receipt, original PID, per-seed aggregates or administrative completion records from this request. Current host occupancy and the network cause remain unknown. No reissue or observation request followed. The release's path/environment continuation requires a diagnosed seed failure, an approved byte difference and a rebound continuation command. The connection failure supplied none of those triggers [C01][C06][C07][C08][C10][N01].

## 2. Preparation and raw evidence

The release digest matched the adjacent final PASS record. The source matched C01 of the release. The local fixture plan and original 25-comparison result remained in place. The launch payload prepends the step-1 mount, interpreter, destination and exact-byte installation checks to the released invocation. The detached serial block was copied with line-ending normalization, and the local Bash syntax check passed. The prepared monitor remained local and unsent. The original release-pinned counter stays byte-identical [C01][C02][C03][C04][C05][C09][C11][C13].

The log lives at `cl131_post_seed2_tools/phase_b/ssh_log/5555_10.4.42.241/`. Its request digest matches the local launch payload. The invocation and wrapper stdout/stderr capture are also preserved in this report directory [C05][C06][C07][C08][C09][C10].

| Intended seed | First progress or exit | Four count totals and administrative receipt |
|---|---|---|
| 20261006 | Unobserved | Unavailable |
| 20261007 | Unobserved | Unavailable |
| 20261008 | Unobserved | Unavailable |

## 3. Scope and audit

The governing premises were the release and its receipt, gate CL874, the r3 rulings, the manifest and retained local delivery. The exact source, wrapper and normalized invocation were the operational inputs. One logged wrapper invocation was made. The local audit found zero reruns, directory enumerations of the ledger trees, protected-input operations, remote write evidence or received window data. Rehearsal A and formal access remained outside this action. Scope ends at this failure disposition [C01][C02][C03][C04][C05][C06][C09][C10][C12][N01].

```claims
C01 | sha | cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C02 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/count_tie_exposure.py | 8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936
C03 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/ACCEPTANCE_PLAN.md | 5e25c3e884fc1631203f44f31c4993603dd10a004d4d5d3aeb96c67831edf693
C04 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/FIXTURE_RESULTS.txt | e4b50c381a6d37ad0743507aa01d640e63a770b5a7dda08a409ee5446e6731ac
C05 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/launch_241.sh | 5848062caeff3669b7e0bd90feb0f7f77fb8fc0d0886e6f903be55d1f560e71a
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5555_10.4.42.241/meta.json | a0037a5ec634c27e6708fbebecfe6a73debf04aab83f2906ab51bd10b48120f7
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5555_10.4.42.241/stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5555_10.4.42.241/stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C09 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/LAUNCH_INVOCATION.txt | 60f85729134bb8d3789d239008dbc12c83e032d4234a82c1c46cb68c7a8e21d3
C10 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/LAUNCH_WRAPPER.txt | e2e2d1ad34b2e7f0873b0a700f88a068601188421901a1c2aee5b58c741e9368
C11 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/LOCAL_PREPARATION.txt | 1bddb23dfb4cd2337f54afa4eabaf10e23ddb45367da752922c5b725b481e735
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | sha | cl436_womd_reader_implementation/s12/records/cl871_b/live_241_attempt_01/observe_241.sh | 95c4a1bbe840781fb2e929aa598f6dc44696fd053058db23003d7b0b3c9782dc
N01 | nocode | Executor's observed tool scope and absent receipts are stated from the original connection failure.
```
