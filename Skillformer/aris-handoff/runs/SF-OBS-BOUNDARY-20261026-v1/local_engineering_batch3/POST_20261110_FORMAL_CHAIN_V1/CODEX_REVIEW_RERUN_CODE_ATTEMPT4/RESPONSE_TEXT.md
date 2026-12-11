Model: Codex / GPT-6 (OpenAI) · Reasoning effort: high
Known cross-family review of Claude Opus 5.5 / Anthropic; ongoing, non-fresh session.
REVIEWED_REQUEST_SHA256: d7529432c01d240f39c0a620b48c406021f209af0c0e8acf05f985f940efdeda
The supplied full SHA-256 values match the inspected files. I inspected source and saved evidence only: no reviewed programs or tests were executed, no server was contacted, and no files were modified.
Round-3 items 1, 3 and 5 are addressed. Items 2 and 4 remain incomplete, for the reasons below. Both affect authorization boundaries, rather than merely evidence labels.

1. Process ancestry can override a descendant’s explicitly different job identity.
Location: [241 coexistence module, lines 65–96 (line 65)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/coexistence_evidence_v2.py:65).
`attribute()` extracts a process’s own job key only when its command line contains `OTHER_ROOT`. Otherwise, an attributed descendant inherits its parent’s key without checking its own command line.
On 241, the environment root and job-code root differ. This gives a concrete failure path:
   * Parent PID 50 belongs to listed, reply-backed `task_X_formal`.
   * Child PID 62 has PPID 50 and command:

```
python /home/thsxw/unitraj_formal/code/task_Y_formal/train_entry.py --mode train
```

   * The child explicitly names `task_Y_formal`, but lacks `/mnt/evo/thsxw/unitraj_av2_v1`.
   * `attribute()` assigns it `task_X_formal`.
   * `classify()` correctly detects GPU-work evidence, but `check_coverage()` accepts it using X’s authorization.
Thus an explicitly unlisted job can pass under its parent’s reply. Sharing the function across executor, gate and runner propagates the same incorrect attribution to all three boundaries. This contradicts design §5.3: a reply for one job never authorizes another job key.
The converse is also incomplete: a child using the other-mainline environment executable but having no own job key is initially assigned `None`, preventing inheritance from its listed parent. A legitimate GPU descendant can therefore be refused despite the stated positive case.
Required fix: separate other-mainline membership from job identity. Examine every attributed process’s own job key; an explicit key must never be silently replaced by an ancestor’s key. Inherit only where the child lacks an explicit key, with ambiguity handled conservatively.
Required tests: extend the existing P1→P2 cases with an X parent/Y child, both with and without `OTHER_ROOT` in the child’s command; Y must require its own coverage. Also cover an environment-root child with no key inheriting X. Existing descendant tests do not exercise these distinctions.
2. The real-transport monitor test entry still accepts stale production authority without separate test approval.
Location: [monitor, lines 148–179 (line 148)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/monitor_rerun_v1.py:148), identically copied into the 241 profile.
The production CLI and post-r3 check are fixed. However, `test_main()` defaults to real transport. Its purported separate test authorization checks only a mutable `TEST_WALK_SYNTHETIC` flag, different policy/ledger paths, and absence of active live occupancy. It verifies no separate user authorization for the test target.
A remaining failure path is:
   * Retain a valid production binding and approval within the seven-day monitor window.
   * Use a stale policy copy showing that launch active, without the final readback.
   * Mark its target `TEST_WALK_SYNTHETIC=true`.
   * The live target is now `RELEASED`.
   * Call `test_main()` with a fresh ledger outside the production ledger.
The live-policy check passes precisely because occupancy was released. `authorize()` then trusts the stale copy, and the default transport can contact the released production task. Different ledger roots also permit repeated calls inside 30 minutes.
This requires no change to the reviewed implementation or previously approved plan. The newly added test checks live active occupancy, but omits this released-production-target case.
Required fix: either restrict all policy/ledger overrides to injected transport, or require an independently approved test authorization binding the exact test target, endpoint, scope and test ledger. An inactive production target must not become a test target merely through a copied boolean. Real test monitoring also needs one cadence ledger per authorized target.
Required tests: stale active copy versus live `RELEASED`; final readback omitted from the copy; and two different ledger roots for the same target. Without separately validated test authority, all must stop before transport.

Non-blocking observations:

* Original-site subprocess isolation addresses the identified namespace contamination. The actual original-readback → 241 `amended_state` check remains unperformed and must remain a prerequisite before first preparation, as disclosed.
* The response-to-request SHA association and site-specific transport diagnostic matching address their prior findings.
* The saved logs support the reported aggregate totals of 77/77 and 60/60, including the disclosed fixture correction. Some server test methods report “local-only”; these totals should not imply that every check executed on both servers.
* The k7 saved summaries and registered pins support `UNRESOLVED → RUNNING_BY_READBACK → COMPLETE`, launch-SHA recovery and occupancy release. They do not establish eligibility from the real original batch, whose classification remains mocked in the walk.

VERDICT: BLOCK
