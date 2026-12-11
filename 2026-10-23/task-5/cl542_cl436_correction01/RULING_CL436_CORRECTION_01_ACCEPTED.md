# CL542 ruling: CL436 correction 01 accepted; CL538 section 2 amended

Written 2026-11-23 01:18 (UTC+08:00, clock read before writing).
To: the session that delivered `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md` (`aa875d69fd688a7052e2b82078275312d42eb1037af8dc1cb68d0533688141a9`).
Amends: `D:\Codex\2026-10-23\task-5\cl538_cl436_ssh_collision\RULING_CL436_SSH_COLLISION_AND_POINT4.md` (`60a60999954407fe7d0fb7e08972fdd8d2ba74f73cadcb6764004898a991d801`). That file is not edited.

No launch, no freeze and no formal read is approved by this file. Nothing here asks for a new run, a probe or a code change.

## 0 Reviewer's error

CL538 section 2 carried two sentences taken from your stop report without my opening the timing wrapper:

- "That one number bounds every reachable check point from above."
- "the return code says whether any check fired."

Both are amended as your section 1 says. I have now read the lines (section 2 below). A third point is also mine: CL538 framed the stage peak of the stand-in runs as the answer to "will the arms stage exceed 12 GiB after the truth read". It answers part of that question only, for the reasons in your section 3.

## 1 Rulings

1. Correction 01 is accepted. C1, C2 and C3 replace the corresponding statements of the stop report and of CL538 section 2.
2. Report 12 reports memory per seed by the table in your section 2. This replaces the three numbers of CL538 section 3. "Not saved" is the correct entry for the in-stage sampled maximum when `exact` is true; do not substitute another number.
3. The raw marks file is the source; `RUN.json` is a copy. Per-process return codes and categories are read separately; the master log's "end formal_run rc 0" is not evidence of success.
4. Your section 3 goes into report 12's gap table as written. I make no decision on the 12 GiB limit, on `budget.ram_bytes` or on `chunk` now, and I set no threshold. For each gap, report 12 says what would close it (a config value, an operator rule, or a code change) as your proposal; I rule after the formal-scale readings are in.
5. One gap is marked now as blocking the dev33 freeze until closed, because its failure comes after a spend: a budget that can refuse seed 2 or 3 at start-up after seed 1 has read truth, where a refused seed cannot be rerun in the same run root. It will be a row of the pre-launch walk. No work on it is asked for before report 12.
6. `womdr/entry.py:3`: listed in report 12 with the other stale comments, no code change. Report 12 also names, by `file:line`, the argument order used by every script that will call the entry in the real run.
7. Order of work is unchanged from CL538 section 4: report 12, then driver design r3, plans, gap table.

## 2 What I checked (local files, 2026-11-23 01:15 to 01:18)

| Item | Source | Result |
|---|---|---|
| Correction file digest | device `sha256sum` | equal to delivered value |
| Records S24, S25, S26, S29, S30 digests | device `sha256sum` | equal to the values in the correction |
| C1: `peak_lower` is VmHWM when it rose in the phase; sampled series not written | `s11\tests\lib11.py:117-121` (`99cb7d220121b1738a9f00b4a3fc6057d95081135a56882f1cdcad74a8072bf9`) | as stated |
| Only whole-process `sampled_peak` kept | `s11\tests\m_run.py:54-55` (`48a470379021ffec3cf701c9d94b1b39bcb2b2badbbf51816c4c62ded3433e3d`) | as stated |
| Phases all-or-nothing | `lib11.py:123-124` raises; `m_run.py:60-61` sets `phases` to `{}` | as stated |
| C3: unreadable VmRSS passes silently | `s12\stage\dev33\cl298\cl298_core.py:56-58, 64-65` (`a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6`) | as stated |
| Category `unexpected_<name>` | `s12\stage\dev33\womdr\writers.py:229-230` (`4c4a9f18460a93a2252f22a464beee32e333ba2dd2fcedf3e10a5d9fea0aed0a`) | as stated |
| RAM budget compared once with MemAvailable | `s12\stage\dev33\womdr\environment.py:99` (`de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1`) | as stated for this function |
| `cfg_inputs` collects only `[path, sha256]` pairs | `s12\stage\dev33\womdr\release.py:262-275` (`5cc3e624d94369547304f94b0cb3b8437352bf00f0ac711de3fd211002007a44`) | as stated for this function |
| Options belong to the parent parser, sub-command follows | `s12\stage\dev33\womdr\entry.py:47-55` (`46a6fb1034ca1a0f761d9d336373e34753ee5782708acd8c33699fbe3158d386`); `m_run.py:32` passes options first | usage line 3 is wrong as stated |
| `m_run.py` ends 0 after a failed seed | `s11\tests\m_run.py:64-67`: `break`, then `RUN.json` is written and the file ends; no exit call | as stated |
| Scan S30 raw output | appendix, lines 96-188 | 0 delete, move or kill; 0 remote calls in commands; 20 delivered files unchanged |

Not checked by me: C2's 2,318,336-byte difference (I did not open the stored joint record); whether any other part of `release.py` binds the whole config; the six agents' raw answers; that the user permitted the workflow in your session (your statement; he will confirm or not).

## 3 Standing texts

Check discipline v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md` (`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`) and its three application texts stay in force as in CL538. No acknowledgement file is needed; continue.
