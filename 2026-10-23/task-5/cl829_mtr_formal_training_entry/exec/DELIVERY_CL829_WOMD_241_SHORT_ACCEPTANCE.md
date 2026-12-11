# CL829 WOMD short-run acceptance on host 241

Tier 1 - Attended acceptance on the assigned RTX 5090. The short-run results support review of the 241 entry and its deterministic reference path. [C01][N01]
Action: none

## Scientific results

| Check | Observed result |
|---|---|
| Environment and S6 | The runtime used the approved 241 environment and the existing CL870 sm_120 extensions. The entry checked MTR attention v2 and constructed AdamW and LambdaLR with 32-bit precision and gradient accumulation of 4 on the assigned card. The three version-metadata exceptions were bound by exact file identity. [C02][C03][C04] |
| CPU double precision | The original float64 fixture passed all four gradient checks on 241. [C05] |
| S2 native backward attribution | Five backward passes on the same real training microbatch of 64 each recorded 3,308 nodes. Replicates 1–4 first differed from replicate 0 at native `AttentionValueComputationBackward` node 3,081. Saved forward and incoming gradients matched at that node. The outgoing gradient for the value input differed. Peak allocated and reserved memory were 19,741,496,320 B and 20,696,793,088 B. [C06] |
| Independent reference starts | Strict reference A and B matched for all 16 microbatches, initial model, sample manifest, ordered exposures, and final checkpoint fields covering model, optimizer, scheduler and RNG. [C07][C08][C09] |
| S3 reference resume | C resumed from A’s published epoch-1 checkpoint. Its last eight microbatches, ordered exposures and epoch-2 checkpoint fields matched uninterrupted A exactly [C11]. [C10][C11] |
| S5 native descriptive comparison | Initial model and manifests matched, as did the ordered exposures across 16 microbatches per run. The first unequal step record appeared before recovery, at epoch 1, microbatch 5 (`batch_idx` 4), optimizer global step 1. At epoch 2 and global step 4, 719 parameter tensors gave L2 distance 0.24653483194 and relative L2 0.00087435718. This end-point distance includes B’s registered recovery leg and was computed from the independently hashed 241 checkpoint before the PC receipt. [C38][C51] |
| Strict versus non-strict timing | The two modes each recorded 16 microbatches with identical manifests and ordered exposures. Strict mean/median was 988.17/902.92 ms and non-strict was 1,273.56/1,062.94 ms. Mean including the pre-batch interval was 1,347.89 and 1,586.91 ms, respectively. The first eight uninterrupted microbatches averaged 1,040.93 and 1,375.82 ms. Non-strict epoch 2 started from the verified epoch-1 checkpoint. Full per-step timings and concurrent measurements are retained. [C31][C38][C55] |
| S1 single precision | PASS on the prescribed first real microbatch of 64. All 24 paired forwards were bitwise equal. Native and reference outputs passed every element of the four gradients against the independently enumerated FP64 baseline. The largest budget utilization was 0.4998778361 for both implementations. [C60][C63][C71] |

## Run bindings and recovery

The 241 WOMD training source was `/home/thsxw/cl722_supp06_20261129/products`. The projected membership contained 486,484 accepted physical identities. An initial S2 attempt stopped with exit 143 before native backward after the raw-file scan reached 21.27 GB in 277 s. The short-run entry retained the accepted membership, frozen order and exact full-file SHA-256 of the consumed shard, `training-00008`. The complete raw-file scan remains the formal entry path. [C12][C13][C14][C15]

The registered design uses seed `20261006`, microbatches of 64, accumulation 4 and two epochs of eight microbatches each. The accepted CPU membership, intention-point clustering and frozen orders were reused. S3 started at epoch 2. The assigned device was host `newslab-server-241` GPU 0, UUID `GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f`, PCI `00000000:02:00.0`. GPU 1 was reserved for CL417. The launch guard for these fit runs used 22,528 MiB of free VRAM. [C01][C03][C07][C08][C10][C16][C46]

The executed-configuration inventory records the digest and original source record for each S2, reference, native and recovery configuration. [C58]

The terminal SSH records bind the commands and actual outputs. The executed-binding inventory retains the source bundle and checkpoint digests. The reference short-read staging, timing stage, recovery staging and source diff record the actual entry revisions. [C13][C15][C18][C19][C20][C21][C58]

Native B’s first attempt stopped with exit 124 when the old 1,200 s wall deadline expired during PC receipt handling. Logs show epoch 1 complete, eight microbatches and global optimizer step 2. The Windows transfer had received all 783,998,301 bytes. The independently rehashed 241 original and PC copy had identical file and canonical per-tensor digests recorded in the archive sidecar. [C22][C24][C58] A receipt was sent and the original checkpoint-publication procedure reconciled the lineage. The 1200 s failure record remains. An initial CPU-only reconciliation failed before updating lineage due to tuple versus JSON-array comparison. The successful reconciliation uses the same canonical JSON as the receiver. [C17][C22][C23][C24][C25]

The initial separate receipt allowance was 1,800 s per checkpoint. The first link sample was 171,966,464 B in 220 s, about 0.745 MiB/s. One 783,998,301 B checkpoint projected to 1,003 s at that rate. The non-strict run later finished its first eight microbatches and exited 1 after 1,803.62 s in the archive call. On the degraded Wi-Fi link the PC receiver obtained 371,228,672 B in 1,800 s, about 0.197 MiB/s. A whole checkpoint then projected to 3,802 s, so the later receipt allowance was set to 5,400 s per checkpoint. The remainder covers connection variation, hashing, per-tensor verification and acknowledgement. The first suffix connection ended with SSH 255 after another 91,717,632 B. The final request verified the combined 462,946,304 B prefix against 241 and transferred the remaining 321,051,997 B in 1,971 s. The reassembled file SHA-256 and per-tensor readback matched, the PC sent a real acknowledgement, and 241 reconciled the epoch-1 publication. [C26][C32][C33][C34][C35][C39][C40][C41]

Of the original 1,200 s active budget per run, 73 s were conservatively charged to native B before its first archive request, leaving 1,127 s. On resume it consumed 72.98 s of the remaining active allowance through the next archive call. Its last eight microbatches finished and the attached process exited 1 after 5,401.72 s waiting for the second receipt. The PC transfer continued from the original epoch-2 file. The non-strict run had 1,113.11 s remaining at its first archive call and recovery used a 1,113 s cap. Its last receipt wait budget used 12,600 s based on the 80,019,456 B in 820 s link sample, expected checkpoint size, residual B transfer and verification margin [C53][C54]. The final non-strict recovery used 123.71 s of its 1,113 s active remainder through the archive call and waited 2,329.53 s for the PC receipt. That process finished with exit 0. Native B’s late second-epoch receipt was reconciled through the original publication and accounting procedure after its wait expiry. The S5 distance was re-read from the published lineage with the same result [C59][C60][C68]. [C19][C26][C32][C34][C47][C48][C49][C52][C53][C54]

## Load, replicas and review boundary

Near the first strict timing checkpoint at 13:43:44 Taipei time, GPU 0 recorded 20,324 MiB for the task and 1,746 MiB for another compute process. Host `vmstat` reported 47% user, 9% system, 40% idle and 4% I/O wait, with `bi/bo` 27,528/6,764. Near the first non-strict timing checkpoint at 14:22:53, GPU 0 recorded 20,324 MiB for the task and 2,190 and 3,556 MiB for two other processes. CPU was 43% user, 17% system, 33% idle and 7% I/O wait, with `bi/bo` 63,204/0. At the end of native B's second epoch, the task used 20,464 MiB alongside two processes at 1,336 and 3,756 MiB. CPU was 68% user, 14% system, 18% idle and 0% I/O wait, with `bi/bo` 10,500/1,288. At 17:28:35, after the non-strict recovery’s final microbatch, the task used 20,464 MiB and another process used 1,788 MiB. CPU was 62% user, 23% system, 12% idle and 3% I/O wait, with `bi/bo` 1,361,440/40,552. These shared-host timings reflect different concurrent loads. [C27][C28][C43][C55]

Strict peak allocated/reserved memory was 19,988,399,616/20,694,695,936 B. The non-strict first leg recorded 19,819,729,920/20,547,895,296 B. The final non-strict recovery peak was 19,958,035,968/20,694,695,936 B, also the maximum across its two legs [C60]. [C31][C55]

The 241 originals remain in the run subdirectories under `/home/thsxw/mtr_formal_241/womd_accept_20261202_01`. The second physical host was `LAPTOP-70AEVA30`. Its approved WOMD directory was `D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\checkpoint_archive\womd_241\accept_20261202_01`, with 121,470,349,312 B free at setup. The receipt route was corrected from `acks` to the configured `archive_acks` after the initial reference receipt routing error. All 11 short-run checkpoints completed the second-host file and per-tensor verification. The publication inventory binds the original paths, checkpoint and component digests, run identities, epochs and steps. After final verification, the user-authorized PC cleanup removed 11 checkpoint links and the binary-transfer payloads, 31 paths total, freeing 10,191,986,688 B, about 9.49 GiB. The original 241 files and the small receipts, digests, source records and failure logs are retained [C62][C66][C67][C79][C80]. [C29][C30]

Final closeout found 11 requests, 11 acknowledgements, zero pending requests and zero own task processes. The assigned GPU is released from this acceptance work. The three formal seeds proceed through the existing final launch gate [C62][N01].

The three held WOMD launch drafts under `formal_drafts_womd_241_r2` bind the 241 GPU 0 identity, certified training roots, 486,484 common members, three accepted orders, new intention anchors and observed software stack. They also name the already approved PC host and independent WOMD formal-seed replica subdirectories, with a proposed 12,600 s receipt allowance. The manifest preserves the preceding draft digests. Registration receipts, receiver readiness, final capacity and formal launch application remain for the final gate. These drafts have received a local literal scientific-setting check during generation. Their final target-entry parse remains open [C46][C77][N01].

## S1 input, implementation and result

The S1 supplement and its existing PASS receipt were checked at the supplied digest before any FP32 S1 comparison. The existing float64 positive and changed-index negative records were reused. The prescribed comparison ran once with the original native microbatch configuration, seed 20261006, the first 64 frozen physical identities, initial model construction, training-mode dropout, FP32 and the existing strict settings. The real sample manifest and initial-model tensor-digest inventory were recorded. Each reference call reused that native call’s realized tensors, indices and upstream gradient. No optimizer step was taken [C60][C63][C64][C65][C71][C75][C76][C78].

The derived checker uses independent CPU FP64 slot enumeration for Y and S64, with local-to-global sample offsets and repeated references included at their full multiplicity. It applies the supplement’s actual per-element structural n and bound 2*gamma_n*S64 + 8*n*2^-126, including its exact numerical-zero and finite-value requirements. It retains the existing reference gradient implementation and pairs each unchanged native forward with that forward under the reference autograd wrapper. Per-call temporary products are streamed. The actual plan, source, adaptation diff, launch command and runtime digests are bound [C60][C71][C72][C73][C74].

| Actual path | Weight calls | Value calls | Query/key head width | Value head width |
|---|---|---|---|---|
| Encoder | 6 | 6 | 32 | 32 |
| Decoder | 6 | 6 | 64 | 32 |

The encoder input contained 50,315 queries/keys with 7 slots. The decoder used 4,096 queries, 49,152 keys and 384 structural slots. Its unequal 64-coordinate query/key and 32-coordinate value heads were compared using their own captured tensors [C63].

| Gradient | Maximum native budget utilization | Maximum reference budget utilization | Result |
|---|---|---|---|
| Query | 0.3164247143 | 0.2859916474 | PASS |
| Key | 0.4993443522 | 0.4993443522 | PASS |
| Weight | 0.0955716900 | 0.0359064771 | PASS |
| Value | 0.4998778361 | 0.4998778361 | PASS |

The result inventory records every call and both implementations’ maximum position, n, S64, baseline, output, absolute error and bound. The global maximum occurred in decoder value call 13, at [17406, 3, 29], with n=1, S64=7.63098933019e-6, absolute error 4.54731304694e-13 and bound 9.09684870843e-13. The largest observed structural n was 384. All 24 paired forwards were bitwise equal, and all compared gradient elements passed. The comparison after input preparation took 260.69 s. GPU allocated/reserved peaks were 16,859,905,024/17,104,371,712 B [C60][C63].

During S1 at 18:18:25 Taipei time, the task used 17,036 MiB on GPU 0 alongside another process at 4,032 MiB. Host CPU was 52% user, 17% system, 26% idle and 4% I/O wait, with bi/bo 308,572/172. Final closeout confirmed the task process exited [C61][C62].

## Scope and handoff

This delivery supersedes the intermediate scientific-results report for current status. The underlying original logs, initial 1,200 s timeout, later receipt expiries and SSH failures are retained. Native B and non-strict timing continued from the actual completed first-epoch checkpoints. The S5 endpoint includes B’s recovery leg, and the timing pair reflects shared-host load and a resumed second non-strict epoch. S1 covers the prescribed single real microbatch [C17][C32][C52][C60][C63][C71].

The work used WOMD training data and task-scoped runtime resources on GPU 0. The final checkpoint-publication inventory and PC deletion receipt close the checkpoint work. The formal-seed drafts, source/configuration inventories, S1 per-call results and sample identities are ready for review (4), which owns the existing final launch gate [C01][C62][C64][C66][C67][C69][C70][C77][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\SUPPLEMENT_CL829_241_ENV_ACCEPT_CONTINUE.md | 6afd78bd2475431746f5d29179100108e878530959b79712874ee81001eba9cc
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\ENV241_CANDIDATE_EXACT_EXCEPTIONS.json | fe32c86efa815d4ee6d98da1c28bcd114f6a511cd2cc40fe7a2923ca8c80923b
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5264_10.4.42.241\stdout.txt | a07036fc49765dbf3487e9852c55fd758b085b6369d06ada325650458c962eab
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5278_10.4.42.241\stdout.txt | 8b3d54f769cc7b2fc6f3537b1826682aded475c16abeab566944d780e8cabf50
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5260_10.4.42.241\stdout.txt | 9e49ee3aa5b22032ad4b09b9b1fc93af744ef16b1b0925cef5a7a904a070208e
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5279_10.4.42.241\stdout.txt | e3512e3bc1ac7c269e58a2daa8b88130239bdf2f5a3f5c337f1ffbf2497c5b8a
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5288_10.4.42.241\stdout.txt | 97958732c4e976b2bd9b122302efdeff9b02d33168d6e08d89e44d80b3455cf2
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5310_10.4.42.241\stdout.txt | 2eb905be43c352971ba2cd78266c44557a50605624e93dba20ccb18932d37632
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5335_10.4.42.241\stdout.txt | e8e95537842093908e42460bd5991f1c227e0226652d84038af510ce23542c6f
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5336_10.4.42.241\stdout.txt | 70a8fbfb0da9cb0cfea0f7e4fa4d5a9dd0f6614c4ae64fad6d39ccc3db6f2d41
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5344_10.4.42.241\stdout.txt | dd86919be7768293966fc5892ea8ae4b37157c5d7afaa23afc0cee2286971301
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5263_10.4.42.241\stdout.txt | 4516b61e55f391442f2c4dce4b362dfb4cc65b6c2bf0552f245876d0aa2fb478
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5277_10.4.42.241\stdout.txt | 1ed98cb709ca9cd2ebd38c04a95ca1908569747722fff9e2f820274927e04e29
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5266_10.4.42.241\meta.json | 5cc23afbbde40cbafe56f4bfe052f018f4bf67361cfdf25ee4e7dc0a2a0b6851
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_segment_read_binding.diff | 41d660a839cbd4424dda6f7ae31f636c2819e9522d7b12be674525497ee0a53f
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5345_10.4.42.241\stdout.txt | 516fc19fb4f10f9aab0c7448b0da91612a3bfbe1f49934e4e5d96f1bd27e547e
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5352_10.4.42.241\meta.json | f9cf1bddcd20357f077977fc14c558bbb6246ca3172332ad024e4e00deda69cc
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5374_10.4.42.241\stdout.txt | 7f834104cbe62ed852655540a4aa5ac4eaa0646d3e860438e12fc366bac2f66d
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5385_10.4.42.241\stdout.txt | a632183a9b82919cdcc7a51b79fd5d97b2a2a377680da2dfe200ae3c6f326f44
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_resume_mtr_runtime.py | ee737db88f1cefd2a5c4fcabd49336ba3db9d9022e0143cbda1f7aeaec9fa9dd
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_b_remaining_train_entry.py | c5eca839f0905f989f1ba7a5fe462df911012dd769179a63c9b95dc67b4425f8
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5371_10.4.42.241\stdout.txt | 8d5dc14b45dce432ea11b8e5de748c5e86618c15c8fe709890650c31bc7a3f98
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5380_10.4.42.241\stdout.txt | 23cac2fdb1e515360483a70a4688cd24fe4c09a043d9cba996af3de9a4133023
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\checkpoint_archive\womd_241\accept_20261202_01\epoch=001-b404001be48384834.ckpt.tensor_digests.json | 5acf6533eacf7e3646a83ad17d7fa9217fefdf564a91e2d942309df3c3584023
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_2d159cb4322b781173b11e35534909dac5d2cc0545bfd1654edd2ad44da84d91\ssh_log\0002_10.4.42.241\meta.json | 773da851fcc6c0338ffb281f641571e02f244d91b36ac9be5c2f7aaa6f723cc1
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_native_b_compute_budget.json | 057c835dd9e4e39d09397953210b46f61e73813a47f6e2e7a60e8c8b37eb8f4d
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5349_10.4.42.241\stdout.txt | c799ddf6838d366932b7f26a442d5ac4ab88ff63787841840bbc6a7fb1645a03
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5384_10.4.42.241\stdout.txt | 8a06c70d7cdf0091f1b955cc88fb006bbfbe921c127f14cf68e1f40dd9f2e74f
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_pc_archive_space.json | 7514195aeb0f79eb7fe43a9973f15a1876d6e92728d1fa2915b5aedde48d496e
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5304_10.4.42.241\stdout.txt | 37ec1840d58d65c94239cf136938c7c2888cafcbb2688f8b10d0ef175e37a0bb
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5399_10.4.42.241\stdout.txt | 7b8397cf84c3017680001ad818a5ec87356e01fe97aa3eddac3e443ed5be0eec
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5375_10.4.42.241\stdout.txt | a8bf78d6febf95a846af8ae51b678ddafe86bff5c692137459a5e7ec21f392f2
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5396_10.4.42.241\stdout.txt | bbe98f18b542ef4cfdf8c61f6604b0d26d47920f9bf3bf5045f135c03bfe5e22
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_archive_wait_link.json | 0a00d43320c859bab043d5647f100df660299c590473b1cbdc3ca0b22377fff7
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_342266467d4abbf307c341454e965d77651f916f252b399ff8dc1f86ac76af2e\ssh_log\0002_10.4.42.241\meta.json | 59af108c7ac1ed11558aa1171fcc35f5ddb4de73a9cc2eeeef55426af0b17fcf
C38 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5413_10.4.42.241\stdout.txt | 681499aee8e24b01775f042474ab03fffb96c7ea1511fc16cbfc9059cc4e6128
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_342266467d4abbf307c341454e965d77651f916f252b399ff8dc1f86ac76af2e\ssh_log\0003_10.4.42.241\meta.json | 29d99472313c55da93e017e975bc4d6a1df816ad0c6a76d72ca7b5e814baef90
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_342266467d4abbf307c341454e965d77651f916f252b399ff8dc1f86ac76af2e\reassembled_checkpoint\reassembly.json | a18081c39ff41666a0fd4d7764898c058bcfd2c1297c1f6d1362d7154757a097
C41 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5419_10.4.42.241\stdout.txt | 68360ef4fd77fdd4e5cc9139f229182aa1e197be8139f14535eb91ad2ad6e804
C43 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5425_10.4.42.241\stdout.txt | 4b02294afa3b3e0878fcd31182f873926e60e81c3912a4b7925b31f600e19753
C46 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_6e34999b8df1eca6ebfa5e61ec0ef24c5c649192d44d3cdbce676c939c01160c\ssh_log\0002_10.4.42.241\meta.json | d2e21c1a07d93d98a0bdad23da46b91c3708a5a01687bcc0a92f9e9f51d39477
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_6e34999b8df1eca6ebfa5e61ec0ef24c5c649192d44d3cdbce676c939c01160c\ssh_log\0003_10.4.42.241\meta.json | 3aba73636a97c2245879f5b8db4a930968494f2fd5d26234ec024f47a8dec57d
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_6e34999b8df1eca6ebfa5e61ec0ef24c5c649192d44d3cdbce676c939c01160c\ssh_log\0004_10.4.42.241\meta.json | 3a7635934d40555f5944007680a181e556488ce6c1dc0db870ef1cfff5e661df
C51 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5432_10.4.42.241\stdout.txt | 01becfa64f85d2c16106c57e7aae003ffe572b033d5d58bce0fb12100cb1dd58
C52 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5418_10.4.42.241\stdout.txt | 203b6a7dec119406e17a2b788853c4d092715b43b9fd8dc309f0c915d6304d8e
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_non_strict_final_wait_basis.json | f9335e2942a3c18b65500a4bb1bde76804c68915146854415d31adb085a2ca50
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_non_strict_recovery_wifi_wait.sh | a6a9b872872fa025007b5179507ceec42cd5944f9402c29d9a01e734812c0f10
C55 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5447_10.4.42.241\stdout.txt | 4830c67a4094dad9589750afa2969a746bde097e51281f29a78fb034aadb1ba5
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_executed_bindings.json | 600cbefc7970613c9dfb769570f167210364232eae58e43092c787554c6757c5
C59 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5451_10.4.42.241\stdout.txt | 9b82149472ad9659e701bbf222a071cf7ec34438375fc5fbb7dc0456b5ba3322
C60 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5452_10.4.42.241\stdout.txt | 63e1837478cdf335be9b3c70216ef992a11c43d7b7bf41ebd2124c51505c7431
C61 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5453_10.4.42.241\stdout.txt | e9f6cb7eed78595174f2a6fe995d91d19ff6f3bc9ae7f90cd18ae0aa9bdf462c
C62 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5454_10.4.42.241\stdout.txt | ab0c058d14ac22aca3c51fe1701006084510badce62ae7cdf6d19c9603512ac7
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_s1_result.json | c39ad85eaf398eb3a1f55e1d7ed4dc85ec07dd63e376879891e2801bc5c7f396
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_s1_sample_manifest.jsonl | b9c40713063807c7f613e3661e2c4bbea25db54cd4d2908efbdc376c79c99143
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_s1_artifact_digests.json | 4d1b1f9a168ffa0e635311cef2cb706ca04b10d993240a4b74c6c2e8b71fd521
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_pc_archive_cleanup.json | 12f1a7e7597107d26415f65cc6e3d3a0bde24722ef600860e32c8db99478a53b
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_11_publications.json | 0baca8e0b8f8d9a85b70ac63624e3e96fc713dae2d4cd0ca0222bdb010952eac
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_separate_compute_and_wait.json | ed8a1735b36d3e1325395437bef0777b6351b58e67118208dd737a4480b99cd2
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_actual_source_readback.json | c3319962e0fd8a4cf1d274b7417dca7548fa9abf474972b9b23747a548480138
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_actual_config_readback.json | 5852159442f096039f720fcfb5cec2eae66580f23311183aebaac40429b6112d
C71 | sha | T5\cl858_handoff_wayformer_review_4\s1_review\SUPPLEMENT_CL829_S1_MINIMAL_FINAL.md | 1f33e645dd174ebed3a61c1f61c3c52bd299d494a4f3986cfad94e9bf715d04f
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_s1_plan.md | 6bdfcb3af44ab6db9783d499ed36b6f3abd665f3ff5d6d2c7c0ea3f1426c19ee
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\check_attention_s1_real.py | 199f1977391b175547145fc540181d2125c06a9e0bc641dfa0c99d4ea8f2fa6d
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_s1_runtime.diff | 8abefbdf4c0d891786d0bdff6327e3d105716b972fe8537676b844b31a8317d6
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\records\attention_double_positive.txt | a7c0e804a8c8fe7127975fcbbba9e3d20720afd73249d3638bcd42449b98ebba
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\records\attention_double_negative.txt | f2eb0ef8df31ed2a2e13c586d147e83dfd8388b235e9a79448a8273c7119ad8f
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_drafts_womd_241_r2\DRAFT_MANIFEST.json | e592a831a4ed1f645e8f56dc130e766304d6d9f1ae0b3b1217b1e6c382457562
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\records\s1_supplement_step0_claims.txt | f288ccab26731953ddd71dcaabf3685dcf6e1ef6db1f9bbf9ad7c89bc3983182
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_6e34999b8df1eca6ebfa5e61ec0ef24c5c649192d44d3cdbce676c939c01160c\reassembled_checkpoint\reassembly.json | 14dbfb8c020ab47e1019b396a9e2e01e4389c748167e7a8983807a7935ba584a
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pc_archive_one_be2c43c10bc499d8962420e5768608da08ccdbb58a1bc8a9940b0e81be38bd70\archive_acknowledgement.json | 654651f03f37f9d365f7eee8cd31ec8f13f1dc353136206f400865095bef433a
N01 | nocode | Current user authorizations, final handoff responsibility and held formal-launch fields
```
