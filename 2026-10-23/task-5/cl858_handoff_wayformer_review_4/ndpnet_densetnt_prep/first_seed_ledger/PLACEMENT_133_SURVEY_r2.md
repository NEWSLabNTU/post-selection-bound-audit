# 133 placement survey — r2

Tier 1 - Incorrect placement risks storage exhaustion; recover before production [N01].
Action: none

This revision incorporates the user-confirmed mount and archive readability, without a new remote check [C10]. It supersedes the original survey's current-access disposition while retaining its historical measurements [C10][N01].

## Decision

Use a new project child under `/mnt/p5plus/thsxw` on 133 for the active SQLite database, then publish the closed, verified database to the project NAS after separate authorization [N01]. Inference on both hosts remains paused [C06]. This assistant performed no mounting, copying, extraction, test write, checkpoint loading or inference in the survey or this document update [N01]. Evidence files contain their remote observation timestamps [C01][C02][C03][C04][C05].

## Reference and authentication

118 mounts `thsxw@140.112.28.100:/home` at `/home/thsxw/labdrive_home` using `/usr/bin/sshfs`, filesystem `fuse.sshfs`, options `rw,nosuid,nodev,relatime,user_id=1000090,group_id=1000001` [C01]. The live process command is `sshfs thsxw@140.112.28.100:/home /home/thsxw/labdrive_home` [C01]. No matching fstab entry or user-systemd directory was found in these scoped checks [C01][C02]. The live mount works, but its original authentication event is not recorded by these metadata [C01][N01]. A named NAS private-key file exists on 118, but a strict, noninteractive connection explicitly using it failed with `Permission denied (publickey,password)` [C02][C05]. Thus password-based interactive establishment is plausible, not proven; do not treat that key as a working reusable route [N01]. No credential contents were read or copied [N01].

**Current status: 133 mounted, archive readable** [C10]. The user confirms the project mount and archive file-size/open-read checks [C10]. Full SHA-256 verification on 133 remains deferred to actual local placement [C10]. The earlier missing-mount and host-key failure observations are historical, superseded for current NAS access [C03][C04][C10]. The new confirmation does not specify the authentication mechanism or establish write/SQLite locking behavior [C10][N01].

## Source to working to durable path

Let P=`ndpnet_densetnt_evalprep_20261203`, W=`/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203` on 133, and L=`/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203` on the user-confirmed existing 133 mount [C10] [N01].

| Item | Source | 133 path and status | Durable path / disposition |
|---|---|---|---|
| NDPNet terminal weight | 118 `/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/SEED/epoch32.ckpt` [C07] | Proposed W/checkpoints/ndpnet/SEED/epoch32.ckpt, pending completion selection and placement [N01] | Publish selected checkpoint with measured SHA and supervisor evidence to project NAS, then obtain it on 133 with SHA readback; not performed [N01] |
| DenseTNT terminal weight | 118 `/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_SEED/last.pt` [C07] | Proposed W/checkpoints/densetnt/SEED/last.pt, pending completion selection and placement [N01] | Same route; rolling last.pt alone is not terminal success [C07] |
| Accepted archive | 118 L/native_history_complete_v1.tar, observed size 2,661,324,800 bytes; NAS namespace `/home/P/native_history_complete_v1.tar` [C01] | L/native_history_complete_v1.tar: **133 mounted, archive readable**; mount, file size and open-read confirmed by user, full SHA-256 pending local placement [C10] | Existing NAS archive, no transfer needed to establish durable source [C01] |
| 5,858 native windows | 118 `/mnt/renegade/thsxw/P/recovery_v1/native_v1`, observed index and relative `payloads/*.pb.gz` layout; NAS L/native_v1/windows.jsonl also exists [C02][C05] | Proposed W/native_v1, pending authorized local extraction; shared extracted native_v1 readability on 133 has not been established by the archive-only confirmation [C10] [N01] | Reuse accepted archive/readback; stream archive from NAS and extract locally after separate placement authorization, with full archive SHA-256 verification at placement [C10] [C08][N01] |
| Active SQLite | New output directory required [C07] | Proposed W/ledger_MODEL_SEED/predictions.sqlite; parent project W absent, placement pending [C04][N01] | Local ext4 working database, not direct SSHFS writing [N01] |
| Final ledger | Closed local database, receipt, SHA and readback [C07] | Publish later from W/ledger_MODEL_SEED [N01] | NAS project mount is now available on 133 and the input archive is readable [C10]; final ledger remains unproduced and proposed at L/ledger_MODEL_SEED; NAS namespace `/home/P/ledger_MODEL_SEED`; no such ledger entry observed in 118 project listing [C02] |

Archive accepted SHA is bound in C08, reused from the earlier actual NAS readback, not recomputed in this survey [C08]. Observed local input-index SHA is bound in C09 [C09]. First seed remains conditional in this storage survey; no terminal checkpoint was loaded [N01].

## Capacity and SQLite disposition

| Volume | Measured available bytes | Permissions / conclusion |
|---|---:|---|
| 118 project NAS | 19,899,748,900,864 | Project owned by thsxw, mode 777, read/write/search access flags true; actual archive readable, account quota unknown [C01][C02] |
| 133 /home, ext4 HDD | 38,125,621,248 | thsxw home mode 700; less than the 40,540,000,000-byte ledger estimate even before journal/input staging; unsuitable [C03][C07][N01] |
| 133 /mnt/p5plus, ext4 NVMe | 167,636,897,792 | Mount root mode 1777, existing thsxw parent owned by thsxw mode 755; project child absent; recommended local route [C03][C04][N01] |
| 133 root ext4 NVMe | 465,938,632,704 | /mnt/nas and /mnt/newslab_nas are root-owned mode 755 directories backed by root, not NAS mounts; no approved thsxw project root identified there [C03][C04] |

One estimated ledger plus the archive leaves approximately 124.44 GB of the observed p5plus availability before extraction, journal and other users' changes [C01][C03][C07][N01]. Allow another full ledger-sized journal reserve as a conservative planning allowance, leaving approximately 83.90 GB for extracted inputs and remaining overhead; this is not a measured journal maximum or quota guarantee [N01]. Recheck usable bytes and actual extracted size before any future launch [N01]. The quota utility was not exposed by the checked command paths; no account quota can be certified from df [C02][C03].

No SQLite write, locking or durability test was permitted or performed [C06][N01]. A writable SSHFS mount and an accepted archive copy do not establish SQLite lock correctness [N01]. There is no evidence here to recommend direct active SQLite on NAS; local ext4 avoids dependence on SSHFS database locking, while actual write behavior remains unverified [C01][C03][N01].

## Smallest outstanding actions

Mount establishment is no longer an outstanding action [C10]. Under later authorization, create W under the existing owned p5plus parent, stage and verify accepted inputs (including full archive SHA-256) plus the selected terminal checkpoint [C10][N01]. Local inputs remain pending placement and active SQLite remains planned under W on local ext4 [C10]. Final ledger publication and write suitability are separate from the confirmed input archive readability [C10][N01]. Formal inference on both 118 and 133 remains paused [C10]. Current conclusion: 133 NAS mounted and archive readable, local inputs not yet placed, no new inference authorization [C10]. Initial 118 metadata command ended on an absent systemd directory; the 133 supplemental fstab command encountered a trailing-CR shell error, so that supplemental fstab absence is not claimed [C01][C04].

```claims
C01 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/survey118.txt | 8545cc4bcf976081be8ce9718dff07a9b7d178c0c1826f907034bc940241fd72
C02 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/survey118_more.txt | eecc1229df9f56271ddce2806b9683019958b9c6ee769a58301acbb8adb603b5
C03 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/survey133.txt | f818e02369ce01b5dc091bd94f2f396b375eb2fdeef66abfcce3045864759f42
C04 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/survey133_more.txt | e032720a997cf96d7e0fbca3f454afa73b5f6af794cb8902f6ebc862234eaf3d
C05 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/survey118_auth.txt | 6f28c5df6653117e0412a1e8338a42b2b74b3759628d5403866195fc0747c962
C06 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/DISPATCH_133_LABDRIVE_INPUT_OUTPUT_SURVEY.md | cb1d7618b187388af8dcfb248eccfdeeff731b1ace09b697ffe0fd72f990aaeb
C07 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/DISPATCH_FIRST_COMPLETED_SEED_LABEL_FREE_LEDGER.md | 5866428788adc007811b4e583db688d3b4789ace6d8c90151ef951c26f81b05f
C08 | line | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/records/finish_recovery_118_r4.txt | 2 | contains "83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794"
C09 | line | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/survey118_more.txt | 22 | contains "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C10 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/USER_133_MOUNT_UPDATE.txt | 1368e0430bfe9976ec2cf136eef2fbce614287d402283bb8c53305bb4d8cd5aa
N01 | nocode | Placement recommendation, conditional routes, arithmetic and unmeasured limitations, not launch authorization.
```