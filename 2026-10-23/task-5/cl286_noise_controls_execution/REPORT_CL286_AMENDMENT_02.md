# CL286 amendment 02 — 执行回报

Written 2026-11-19T20:27:12.218834+08:00.
**修改、合成测试、241 新目录部署与重新冻结已完成。已按等待点停止；许可区间待定，正式 preflight 未运行。**

开发集 H5 打开 0、get 0、新前向 0、权威访问日志追加 0。未覆盖 amendment01、第二阶段记录或封存预测。旧配置全部字段保持不变（包括 1 TB），分析/构造算例期望值/vendor/研究辅助模块未改。

## Deliverables

| Artifact | Absolute local path | SHA-256 |
|---|---|---|
| CODE_FREEZE_CL286_AMENDMENT_02.md | D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md | 5711e3736cbe2147aa46e6e670109d6908621b516ea49e532d3331efe104b0e3 |
| amendment02_deploy.tar | D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment02_deploy.tar | f61e82dd6ce09d27ed41006232814868a85ce1718b23c2f4a279073e4e3a80c7 |
| BINDINGS_CL286_TRUTH.json | D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_CL286_TRUTH.json | aed3929be452588174ab7cf649d1f7e7296acbde3cbdbe93d82f66086f3f4f51 |
| BINDINGS_SOURCES_CL286.md | D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\BINDINGS_SOURCES_CL286.md | c61a521773db318e461425e775c1e180bbdf2629631620bb3f9436c128f97684 |
| PREFLIGHT_REPORT_CL286.md | D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\PREFLIGHT_REPORT_CL286.md | 4f92603882655c20fff6c0ae3220e304c4606deab664d2f408c725c210e440d6 |

Deployment root: `/home/thsxw/cl131/cl286_noise_controls_execution/amendment02/`. Archive/members/authority copies/metadata list verified against local hashes. The later receipt deployment record also binds the freeze and draft bindings.

## Changes

| File | Old SHA-256 | New SHA-256 |
|---|---|---|
| cl286_controller.py | 8bbd03f3e83c832727b2f0b7a86888579e73d3bc042ec53a7f0c5ee41697f269 | 21bffb2eb35984640aab81aa40ea7bbbf06de63544afdad54cc19c5eabba313e |
| cl286_preflight.py | new | 5ce3b01fec1f45567f748f1bbeefeac6fc9b5b229066975708210fd83d6d1568 |
| cl286_roles.py | cf8d52cb781e619286678fb6c95242cbe22c99d19d9145df2d62c734a78104bb | 98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d |
| cl286_runtime.py | ad5030b6ebfa1e4a4da519363894640582cf14feddb923b7788e4da258f7ddcb | 3a00a2882ffc67a1af9c0df3af91dda0172d5d32b3f50c6134ffb73f5de3b07f |
| cl286_truth.py | 4e9dfcfa26f00f5a0387159b61397e76f6b4466cbab03a584945837b67203bb9 | 195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9 |
| config.json | 486464b1330c01c914155c35fb1473a709abae2ce8135526cb863b00bef231c4 | 539eab015e67ff4c033a20edb3b07ca9f93cac5d36990b000dcb1a708ccd6a1d |
| tests/acceptance.py | ddea1d6e7081f30844e33f0dd75fd9d58c59551af74a0e6fe474082d08328dd7 | 4d0b7b82d7a485b6027d53042b5f707f30918d4e6b5caf7465922a10d240fb45 |
| tests/collect.py | new | 388bee2848ef08ea9bb589abb4b79ed60b0c816b0a90c9c9a639a4bb1fd46a8a |
| tests/fixture.py | 9d1f2afd18481f9539f8ffb0405f0e3fdfa2ce89f3f6814d1157a04b1ebca891 | 6b68514a8919343a8c0c7a8b3211bd98a4a9105b9ab3482511965a6248da7e74 |
| tests/fixture_entry.py | new | b563bf2ad5d4375e2cb674f72f48ff7755b9ed25992498b67cfae28907fab7aa |
| tests/m5_windows.py | new | 16d9ddc7df9959762af13ef5dd5acd7125c44017a613624096dbfa17cdf2814c |
| tests/new_acceptance.py | new | f4d2f83e42cb9e78696e53d46abd73a17f213b01d6395d553de382500affacec |
| tests/prepare_release.py | new | 50e2a74328b5c19911db8fb6b6a0cad13d9dda08b757e54d4f1f1629bfa3d132 |
| tests/probe_guards.py | new | fec6027e1f2274bf550357d9221319727b4424b1e9697ebe1cf936397f5140ae |
| tests/release.py | new | 644405b72a689cf95d77e973fe7fc3c6446f475d76454b09995db5648ca553d2 |
| tests/scope_check.py | new | 3eeed8b2c405843c839491a9c8e19c85ccb15df0c3fff7bd96448921d96fbbcc |
| tests/ssh_stub.py | new | a2a4826ffa07f6b29a471138c83dded4abda26d5be5d1c03d58fbab0e469dd77 |
| tests/test_support.py | new | 72234dc77125f44ee8334e6da7f9175ba43d3a95a75c79ff364f847f8fb0206a |
| tests/verify_stops.py | new | 401f57e05204658576822f14de20be2767990a14233a776f7b35768fa6d61565 |
| tests/windows_journal.py | new | 1de797f8d2f54a803f054b3ad1386e39fa8a492a4ec7feca900f9efee981dbe5 |

M1–M5 implementations, review items 1–13, exact functions/lines, the unchanged statistics and all preflight/production differences are in the signed freeze.

## Test results

Final assertions: **1155 passed**, zero final exceptions. **17/17 inherited scenarios passed.**

| Case | Passed assertions |
|---|---:|
| Windows full M5 | 285 |
| boundary four | 20 |
| config | 13 |
| constructed | 246 |
| controller preflight | 7 |
| controller stop | 4 |
| controller success255 | 5 |
| cross barred | 20 |
| cross unknown | 13 |
| early T1 invalid | 4 |
| early U32 mismatch | 4 |
| early authority absent | 4 |
| early pair missing column | 4 |
| early permit missing | 4 |
| early range length | 4 |
| early range reverse | 4 |
| early range type | 4 |
| four | 20 |
| guard probes | 16 |
| h5 identity | 14 |
| hard kill marker | 6 |
| import | 13 |
| m mismatch | 20 |
| manifest | 13 |
| permit boundaries | 4 |
| preflight a | 6 |
| preflight b | 6 |
| preflight c | 6 |
| preflight complete | 10 |
| preflight d | 6 |
| preflight e | 6 |
| preflight f | 6 |
| preflight g | 6 |
| preflight input a | 6 |
| preflight input b | 6 |
| preflight input c | 6 |
| preflight input d | 6 |
| preflight input e | 6 |
| preflight input f | 6 |
| preflight input g | 6 |
| reconcile | 22 |
| scope preservation | 88 |
| shadow import | 13 |
| success | 89 |
| three | 20 |
| transport and environment | 11 |
| windows journal | 47 |
| wrapper rc | 20 |

Complete expected/observed ledger: `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment02_checks\ACCEPTANCE.json` — `20785bbbd32808e14c585f696db69e246de7e2e004db0cd607e5d8abeaa198f1`.
Executed/unexecuted lines and reasons: `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment02_checks\COVERAGE.md` — `fd182d8a2d363aeaffa29dee9a7d32e5625ef23255e91efdb3734fc8971155a3`.
Per-case executable lines/transitions: `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment02_checks\LINE_AND_BRANCH_EVIDENCE.json` — `a386442a3742825799636422ff7272217fddcabab0365517e323a51e97b1330a`.

Authoritative journal read-only snapshots before/after deployment: last entry 46, identical SHA-256 `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`.
## Explicit differences from the dispatch wording and limits

- Formal preflight a–j and full-size rehearsal are deferred by the explicit waiting point, not represented as passes. No production duration/resource estimate is fabricated.
- cross unknown must now stop before A1 under M3. This changes that old case’s expected timing/open counts despite the test paragraph’s text/new-fields-only wording. All numerical oracles remain unchanged.
- Controller end-to-end tests use an actual subprocess SSH stub on local Linux and a test-only flock substitute; native Windows exclusive handles, full success/failure M5 entries and duplicate publication are tested separately. Real Windows→241 preflight remains pending.
- Linux fixture CLI uses -S to exclude the distro system sitecustomize. Local numerical tests use Python 3.10.12 with numpy/h5py versions matching 241; production is fixed to the recorded Python 3.10.22 path. Production accepts none of the test PYTHONPATH/sitecustomize/CL286_TRACE mechanisms.
- The opened marker follows the requested classification rule; constructor→fsync is not atomic. Hard exit after the marker is tested; hardware failure inside that gap remains a limitation.
- The training epoch check is bounded at five-second polls. Physical file identity, real historical J_S0 reproduction and observed CL168 supports remain runtime checks, not claims inferred from fixture line coverage.
- Earlier development attempts and superseded traces are retained; final acceptance uses only listed passing runs, with controller/preflight version filtering documented in COVERAGE.md. No formal preflight failed or was retried.

## Waiting point

需要后续提供许可依据文件及三组区间；当前 cross_permitted 为 null。收到后先核 SHA、原样复制依据、补入 files 与许可键、重新给绑定摘要，再以同一冻结包执行正式 --preflight。正式预检任何失败按派发停止报告；不自行改代码重跑。仅有据的操作性问题可说明后重跑一次。不能删除 truth_run_01 或自动重读真值。
