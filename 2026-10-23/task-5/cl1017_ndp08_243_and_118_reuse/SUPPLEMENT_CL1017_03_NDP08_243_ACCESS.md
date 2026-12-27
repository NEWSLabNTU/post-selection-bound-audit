# Supplement CL1017-03 to the NDPNet 08 ledger dispatch: the 118 access route, and resume [C01]

Tier 1 - if this is wrong the executor reaches 118 by an unrecorded route or stops again before the launch; recovered by: the route below is the one the 118 line already uses and records every call [N01].
Action: run [C02]

Written 2026-12-11 20:13, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RELEASE_NDP07_243_FORMAL_20261210_READBACK.md` [C03], answering its stop before launch on dispatch CL1017 [C01].

## Reviewer's error

Step 1 of CL1017 asks you to read the NDPNet 08 completion record on 118 and to copy two weight files from 118 [C01]. Its access block names the 118 folder but no route to 118: no wrapper, no script, no PC path for either [C01]. You went looking for one and read three scripts in the 118 line's folder that the block did not name. The gap was in my dispatch, not in your conduct. Your stop was correct, and so was your report of what you read. Those reads were read-only, on the PC; nothing was run on any host [N01].

## Disposition

- Resume from step 0 of CL1017. The one-run authority of CL1017 is unchanged [C01].
- The files you already read may be used; they are now named below [N01].
- The 118 route is the 118 line's own wrapper `tools\remote118.py` [C02]. It runs one saved script on 118 through the pinned transport in `T5\cl820_labdrive_loader\exec`, and it keeps a record in `seed08_prep\records\` that is never overwritten [C04].
- For step 1 item 1, write your own read-only script: `nvidia-smi`, `ls`, `sha256sum`, and reading the completion record. Do not reuse that line's status scripts, which read more than you need [N01].
- For the copy of the two weight files from 118 to 243, use the route by which the 06 and 07 weights reached 243 before. If that route differs from the wrapper above, name it in the delivery [N01].

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\*
READ   | pc  | T5\cl820_labdrive_loader\exec
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202/formal_08
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_NDP08_243_FORMAL_LEDGER.md | 663d358e1d6ad697a6aee217ceadeea5739012d4437634f0908a211bdb18e561
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\tools\remote118.py | bd1d9ca289de9a6aa561f1dffe71c3b47a7bcaa3a4c3d41ee3636f896587d2e1
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RELEASE_NDP07_243_FORMAL_20261210_READBACK.md | 1b7d9759abc833d2077eeaa75968c8ab62c9dc3ed75907fb346882f8a917c0d2
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\tools\remote118.py | 1 | contains "Run one saved script on 118 through the pinned transport of cl820_labdrive_loader and keep the record."
N01 | nocode | coordinator's supplement naming the 118 access route that dispatch CL1017 omitted
```
