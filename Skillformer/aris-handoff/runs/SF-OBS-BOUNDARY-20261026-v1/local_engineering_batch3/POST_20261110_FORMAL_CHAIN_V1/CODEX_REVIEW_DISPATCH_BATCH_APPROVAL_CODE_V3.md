# Code review request: batch approval (amendment v5.2, design v4), round 3

> 中文摘要：
> - 第 2 轮代码复审的 1 项阻断已修复：
>   - 监控在 claim 之后、`capture()` 之前重新取时间，按完整的 120 s 余量核对；
>   - 余量不足就写 REFUSED_BEFORE_SSH.json，不发 SSH；
>   - 授权时间与实际调用时间分开记录。
> - 受控时钟回归：核对期间越过有效期，Popen 0 次；剩余不足 120 s，0 次；时间充足，1 次。
> - 非阻断意见也已处理：截止时间回归现在还断言拒绝阶段和拒绝原因。
> - 代码一变，旧规格就因代码清单不一致而失效，所以走查都在新代码下重做；本地测试和两台服务器回归全部通过。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only code review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. `F/` is `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/`; `S/` is `…/local_engineering_batch3/POST_20261110_SITE241_V1/`.

**Input.** Your round-2 response, archived verbatim: `F/CODEX_REVIEW_BATCH_APPROVAL_CODE_ATTEMPT2/RESPONSE_TEXT.md` (`040f78715b1d24400857482eb4997315b8e59f93aecb4ca94484c8440f25b129`). Self-checks V1 and V2 still describe everything else; V2 is `142a84d4…cb7b`.

## Changes since round 2

**1. B1, the monitor (`F/RERUN_V1/monitor_rerun_v1.py`; the `F/RERUN_V1_241/` copy is byte-identical; `a29fed0e23ffa4e5be0923f7930485e6b20b0383239ca7e537133be737849a4d`).**
- `authorize` also returns the normalized record.
- In `run`, after `authorize` (with `amended.decide`) and after `claim`, `call_at = utcnow()` is sampled immediately before `capture()`. For a member, `c.batch_call_window(record, call_at, SSH_TIMEOUT + 30)` must then pass.
- On failure, `REFUSED_BEFORE_SSH.json` records `authorized_at_utc`, `checked_at_utc`, the derived validity and the reason. The exception propagates and `capture` is never called. The claim stays, for cadence.
- `MONITOR.json` gains `call_started_at_utc`. `started_at_utc` remains the authorization start, which the cadence ledger uses.

**2. Note, the deadline harness (`S/walk_batch241_v1.py`, test only; `96b80cc70da413094afb4a1aec07958c21d054c19398a61a89403e9e31ff3655`).**
- `deadline` now asserts the stage and the reason as well as zero SSH:
  - case E: the last executor step is `("batch_validity", "REFUSED")`;
  - case R: the runner step ran, and its stderr says "approval expiry is after the batch validity".
- The new mode `monclock` is the controlled-clock regression. The real `amended.decide` runs, wrapped so that the monitor's clock moves while it runs:

| Case | Clock before `decide` | Clock after `decide` | Popen | Refusal record |
|---|---|---|---|---|
| `past_validity` | validity − 125 s (the entry check passes) | validity + 5 s | 0 | yes |
| `inside_reserve` | validity − 125 s | validity − 60 s | 0 | yes |
| `enough_time` | validity − 125 s | validity − 1 h | 1 | no; `MONITOR.json` holds both times |

**Unchanged since round 2** (same SHAs as in the round-2 request): common v24 `F/RERUN_V1/a4_action_common_v24.py` `cd6f8b99…62ea3`, the executor `827b1018…9928`, `S/batch_call_v1.py` `3976a6cf…b156`, `F/RERUN_V1/test_batch_calls_v1.py` `ec01bc0a…2823`, prepare, derive scripts; 241 profile common `95969a5d…85fe` and executor `7844262b…1097`.

## Evidence (all under the code above; `F/RERUN_V1_241/test-evidence/`)

Specs prepared under older code are refused because their code inventory no longer matches. The walks were therefore redone as wb6 (progression, sequence, monitor clock), wb7 (deadline, launch) and wb8 (deadline, readback). Each had real VPN checks (wbv6, wdv5–wdv8).

| File | SHA-256 |
|---|---|
| `wb_wb6/MONCLOCK.json` | `adb312e7ebd6ffef96fed9bffccca55caead7b530595a0f1d975750475f52991` |
| `wb_wb6/SEQ.json` | `6c61d71e36a381ee87ab453ba65afda492eb37ff4e0f5a17cb5b463937c15cd7` |
| `wb_wb6/PREPARE.json` | `392e109bcb28c4a5d497afe98e41cb08d9f95152f1b20dc5dcdb42cfff841c7c` |
| `wb_wb6/LAUNCH2.json` | `3060bef5e86a015c4f625b56b941f5e8e7053bfed038282ba87dae9a1ee893b7` |
| `wb_wb6/LFAIL.json` | `344f568ad88c98613192fcd2a27f2ef4f84cca9e702f347699713f4baef87089` |
| `wb_wb7/DEADLINE_L_E.json` | `af31c9d1b5d4d196f5cab560b04e52aa86c44cd2be0d98b7e523205c1bb47d75` |
| `wb_wb7/DEADLINE_L_R.json` | `66734a58f5a385d70d0ffbb30d112ba4b502dee73e18ad1569b6832a61baadc3` |
| `wb_wb8/DEADLINE_R1_E.json` | `6e77bd77d0f9404e2caa673c70eb8616a5089bee261c4c00b18ace63581fc3ae` |
| `wb_wb8/DEADLINE_R1_R.json` | `acce90b23c53386ee2c9ac5ccb69fb61a7275fc303079b277573ba51de450a4c` |

**Note on identical hashes.** The `DEADLINE_*`, `SEQ` and `LFAIL` records hold no timestamps or paths, so identical outcomes give the same bytes as in wb3/wb4/wb5. The runs themselves are distinct, as their `EXECUTION_*` folders, slot ledgers and VPN labels show.

**Local:** `test_batch_calls_v1` 13/13 and `test_batch_approval_v1` 6/6.

**Servers** (fresh read-only probes s243p_b4t1 and s241p_b4t1, both inspected CLEAR):
- `F/SERVER_TESTS_b4reg.log` (243, 75/75): `f043fae4e5cf7cd12c399c7ab772ff184af290be0abff4e7613ce49f045e2550`
- `F/SERVER_TESTS_t241b4.log` (241, 62/62): `fe84d4b5db286215d0dba4085e646e4fbad1cfce911f74c0614e925a88389722`

**Disclosures.** All unchanged:
- the turn check goes beyond the design text;
- the walk fixtures and test patches are declared in the walk header;
- the batch suites run locally;
- the real mixed-site verification is required before the first preparation;
- a concrete batch needs its own review and the user's reply.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
