# CL722 r5 relay recovery proposal

Tier 2 - A revised background controller reads the same certified products and resumes existing range receipts. Source and destination range and whole-file hashes, run bindings and locks protect acceptance.
Action: none

The byte offset 6308233216 identifies the first incomplete range in batch 0017. The last attempts produced short streams, SSH failures and a stale receiver. The sender's source-read process was observed waiting in pipe_write while the receiver waited in pipe_read. These observations establish a stalled relay path. They do not establish packet latency or the cause of that stall. [C01][C02][C03]

The r5 controller fetches source ranges in pieces of up to 8 MiB into a local cache. It retains partial source bytes and resumes at their exact byte position. After caching one complete range of at most 128 MiB, it opens the destination transfer. A destination failure retains that cache for retry. The receiver's range digest must equal the cached source bytes before the cache is released. The receiver command runs under its own 420 second timeout and a five-second termination grace. A local SSH failure waits through that deadline before retry. Other control commands have their own bounds. [C04][C05][C06]

The current 32 MiB/s receiver, source manifest, normal-completion gate, locks and final file-digest comparisons are inputs to this local controller. The candidate needs one new local background launch. The launch entry verifies the existing deployment receipt and exact receiver and controller hashes. [C04][C07][C08]

Seven local send-fixture checks passed for partial-source continuation, caching before destination launch, cache reuse after a destination failure, matching range hashes, local cache release after acceptance and the bounded receiver command. The actual network path and remote timeout behavior are production observations pending that launch. [C04][C05][C06]

The proposed entry is launch_relay_r5.ps1 in this directory. It resumes the first incomplete batch and reuses the existing 47 accepted ranges of batch 0017. The latest cleanup read-back showed zero active receivers and those range receipts intact. [C01][C07]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\142_batch17_post_cleanup_stdout.txt | 19c01f0b24a34305b245381f71f963d2137650f59d983a828730421de47da798
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_batch17_retry_20261202\nuplan_r4.stderr.txt | 71cadea6c82f84c0c1678598cbd70b7e1c421426aff29108b7c4f08b59e124ce
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\243_batch17_range_progress_stdout.txt | b1fd7dc5054984dc0f09e9f55322184ebd8d0eb6bea302e75361e1302ea234fc
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\relay_pc_r5.py | 3025f2da65f01b6cfcf5b85aa141c9391bf56782e419582403ec132b07b3b0bc
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\r4_to_r5.diff | 715af7ec0e5eba6daebeaad5f42d3b2183436c16295622809667511acfb4f1bf
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\local_send_check.json | 3beb6c46ed2462ed3cc2f8f2940ef65bf4666e0400a1d8456079fa0ef03a7b00
C07 | exec | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\launch_relay_r5.ps1 | 7bb5be913d049d1de48dbe2b8f9b55954186dc5e4403239b8107e0b32e7d0a65
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\relay_receipt_142_r4.py | fabce2b24b5bf2fce7158df718a9c36f897c93e4f2b2443b269a382bceae0e93
```
