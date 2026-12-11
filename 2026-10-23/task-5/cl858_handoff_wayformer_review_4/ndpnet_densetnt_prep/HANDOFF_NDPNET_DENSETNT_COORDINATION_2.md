# NDPNet and DenseTNT WOMD — coordination handoff 2

Tier 1 - Misstating a snapshot or a pending release could change the first-seed analysis. Use the dated evidence and exact scope below [N01].
Action: none

## Start here

Coordinate and review work for the owner. Use research-core, communicate in Chinese, and issue forwardable executor materials when requested. The immediate open item is the DenseTNT 20261006 four-action terminal sample on 133. One conditional retry is authorized by C05. The executor owns it. Check for a newer delivery before a status request; keep checks on demand. Do not start a duplicate job or a watcher. On handover, acknowledge scope and wait for owner steering or an executor delivery [C05][C06][C07][N01].

## Recorded state (Asia/Taipei)

- 118 GPU0, 6 December 11:27 snapshot: NDPNet 20261006 had completed 28/32 epochs and 339,416 updates at epoch end. Logged training peaks allocated/reserved 20.21/22.92 GiB are interim. Seed 20261007 follows successful completion on this card [C08].
- 118 GPU1: DenseTNT 20261006 completed epoch 30, 727,320 Adam updates, exit 0, 387,903 centers. Its terminal last.pt was verified against the supervisor receipt; training peaks 6.821/12.223 GiB. DenseTNT 20261007 was at 11/30 epochs in the 6 December 11:27 record, without a completion receipt. Report final per-seed peaks from each completed run [C08][C09].
- 133 project root: /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203. Use local ext4 for native_v1 and active SQLite; thsxw's SSHFS lab drive supplies the accepted archive and is the proposed eventual destination for the closed, verified ledger. Both branch imports passed. The 118 production wrapper embeds 118 paths; use the reviewed 133 entry. Shared disk capacity changes substantially; use a fresh observation for any later release [C03][C04][C05].
- DenseTNT terminal checkpoint and completion receipt already match between hosts. First sample stopped in CPU deserialization on missing numpy._core before any rows. Private NumPy 1.26.4 subsequently loaded the exact original weight successfully on CPU. Preserve this process-local overlay and the original empty failure directory. On 6 December at 10:24 the 5090 had 5,883 MiB free, another process used 26,206 MiB and the r2 sample directory was absent. No GPU success is evidenced by that snapshot [C05][C06][C07][C09].
- When capacity is available, the executor may use C05 for exactly one foreground retry in sample_densetnt_20261006_terminal_r2, window 637f20cafde22ff8, SDC 2406 [C05]. Review the closed SQLite for S0/D:1/R:1:0/O:1, physical IDs 1584/1691, consumed order, six 60-step world trajectories, scores, native Top-1 and the terminal checkpoint digest. A deferred GPU check consumes no invocation. Preserve a failed invocation and its actual row count. Both hosts' full ledgers remain paused pending coordinator review and separate release; formal truth access and scoring are separate decisions [C03][C05][C06][C07].

## Scientific contract and ownership

Test whether hindsight opportunity versus realizable signed benefit extends beyond UniTraj. Both models share the raw80-valid training cohort, raw20 anchor, 21 history frames, 60 forecast frames and up to 31 neighbors; interpret differences against the older models with the cohort limitation. Eval inputs comprise 5,858 registered windows (3,247 replacement-eligible); score the first 30 frames only at authorized evaluation [C01]. Full ledger estimate per seed: 3,299,254 predictions and 40.54 GB [C01][C02][C03].

r2 is the governing analysis document: F0-29 primary, one F0-36-weight6 sensitivity. NDPNet normalizes the six sigmoid scores by their sum; DenseTNT softmaxes its six retained log scores. W4=N6−C-eval is primary, W2=S−N6 key secondary. Ledger H4 concerns hindsight versus realized gains; H10 concerns execution with an S0-informed prior. H1 needs a fixed executor comparing the prior with versus without additional menu information. W2 does not answer H1. Preserve matched-order decomposition, ordinary pairwise transfer and the explicitly deferred research questions [C01].

Live hypothesis ledger: https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit . Find “2026-12-06｜NDPNet / DenseTNT · WOMD｜AutoBot 登记读数打开前的分析规则状态核对”. Its freeze paragraph was read back for this handoff. No owner-signed freeze or verifiable timestamp push/commit/time for this exact r2 is recorded. This coordination line owns the specification and freeze materials, the owner signs, and a timestamp-push executor has not been assigned in the cited entry. The two-seed adaptation awaits model-specific signoff; third seed, K31 noise/count bindings and projection–sign site bindings remain open. C-train and retest/noise products are dependencies. Do not open AutoBot readouts or treat this handoff as a freeze. CL417's separate four-purpose signoff is outside these two models' authority [C01][N01]. Journal: https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit .

## Source files (workspace-relative)

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 8876f0af1a80b22f644030f31d1249b8bbcf24f470a792ffcf6927dca91dd374
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\DELIVERY_133_PREPARATION.md | f47066a9413f4e2577899cf89e0eb5f9bffb0cc2616ce02a19b313dfa0332b60
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\SUPPLEMENT_DENSE06_NUMPY1264_SAMPLE_RETRY.md | dfc6900612a63cdf0230e08784a27d5b70559caba11b95c834c5db2b749f183c
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\DELIVERY_CPU_PASS_GPU_DEFERRED.md | c7e8ffae00a9a939d525bac04e0fbca75080b0c3ed3ca7a0b4fca3dd0e1a8ebc
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\capacity_20261206.txt | 39ab1fa501e5b23c2619e83c287cd82f521293010837193f5c5d431d13d5af54
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | de9f07496a5e9d3004a22c576bc7ad2a614a66a8667d683cdd8d282d95ba0a8b
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\dense_terminal_readonly.txt | 1bb3cdf8b326848377de769ac1b9454de884c00733f929f522287a25f2661d3e
N01 | nocode | Coordination boundaries, live-ledger readback and handoff instructions. Snapshot timestamps describe recorded observations, not fresh server polling.
```
