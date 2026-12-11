# Wayformer 08 — formal completion and next registered GPU stage
Tier 1 - A wrong status could duplicate a completed ledger or confuse the registered queue; recover from the existing controller and terminal records.
Action: none
Written 2026-12-05 21:22

## 08 formal ledger

At the December 5 Taipei observation recorded in the attached source, seed 20261008 has 2915 committed windows and 2563170 actions, formal.step status completed with rc 0, initial terminal completed, and a published S08_FORMAL_READY record [C01][C02].
The formal INDEX digest matches COMPLETE's ledger identity, and the initial process is no longer active [C01].
The formal step finished around 20:48; this does not mean the entire 08 certificate/comparison workflow has finished [C01].

The existing 08 controller remains alive while the 07 certificate is still active [C01].
The observed 07 certificate has 1321 windows and 1800158 actions; its complete marker and scope terminal are absent in this observation [C01].
The existing caller waits for the 07 scope terminal and settled/include delivery before invoking the original 08 certificate route on GPU0 MIG [C03].
Thus the already queued next 08 stage is its certificate, without another submission [C03].

## What “09” means in the checked scope

The current three-seed release names 20261006, 20261007 and 20261008 [C04].
The actual r6 production set contains those same three seeds [C05].
The searched local 20261009 occurrences are the fourth-seed rejection case and its acceptance-plan example; they are not a 09 production dispatch [C06].
A literal seed 20261009 is outside this checked registration/release, so a 09 formal ledger is not an automatic continuation of this queue [C04][C05][C06].
If the user's “09” means the 08 certificate or a different dispatched job, that identity remains to be clarified; this check did not submit it [C03][C04].

## Evidence scope

This was one read-only query of the same run through the existing SSH142 wrapper, followed by parsing stored metadata; no launch, restart, process signal or label access was performed [C02][C07].
Closed: current formal completion/index/exit and controller/queue metadata, the existing continuation code, and the three-seed release/scope [C01][C02][C03][C04][C05].
Unread: prediction payloads and any external, separately dispatched “09” job; no universal claim about other projects is made.

SUPERSEDED-OK run_s08_segmented_20261205.py Exact loaded existing 08 controller, checked against its release by the read-only query.

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/records/S08_STATUS_20261205_03_SUMMARY.json | d574f5ae6177e874d49192c9f2332e53e7d5265332a0654e0039fcd16fb42102
C02 | sha | cl788_wayformer_ledger_stage_b/records/S08_STATUS_20261205_03_RAW.txt | 1a8eb75d2782252776042048f6e5dc4bd01f2d5bfed9a6c5eceb0e10bbb10a1a
C03 | sha | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 15f4d85590909a1cf6a4131f313e6ec72152c3ec8e09c884860987c754fd5e73
C04 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C05 | sha | cl788_wayformer_ledger_stage_b/code/r6_scope.py | f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7
C06 | line | cl788_wayformer_ledger_stage_b/code/test_full_scope_r6.py | 39 | contains "seed=20261009"
C07 | sha | cl788_wayformer_ledger_stage_b/records/parse_s08_status_20261205_03.py | ec2461137a822328a9d0402d44ade7c779b90c089198a4381e8d5b33102051cb
```

