# CL893 · dev35 stand-in rehearsal A on 241

Tier 1 - report of released on-host execution. The preserved evidence can be reviewed again.

Action: none

## Controller status

Interim record. The serial stand-in controller is running under the accepted launch envelope. The reader's state record places seed 20261006 in synthetic access at 20:17:14 Asia/Taipei. The controller's final exit, core-end VmRSS readback and full-path acceptance evidence are pending [C13][C14][C19][C23][C25].

The 21:13 Asia/Taipei administrative readback found the first seed still active, with the same child PID 4055655 and no controller exit. Seeds 20261007 and 20261008 and the joint phase remained queued. Continuous observation ended at the owner's request while the detached controller stayed active. The readback point remains the same task root and fixed launch envelope [C14][C24][N01].

The 23:06:56 Asia/Taipei readback recorded seed 20261006 as complete, with child exit 0 at 22:42:22 after 3 h 7 min 33 s. Its external wait4 peak was 9,991,596 KiB and the sampling error list was empty. The controller passed the next capacity check and started seed 20261007 at 22:43:27. That seed was in preflight at readback. Seed 20261008 and the joint phase remained queued [C25].

The 2026-12-05 00:56:45 Asia/Taipei readback confirmed the same supervisor 4033716 and launch envelope. Seed 20261007 entered synthetic access at 23:26:21 and remained active as PID 729888, about 2 h 13 min after launch. Seed 20261008 and the joint phase remained queued. The controller had no exit receipt [C26].

## Inputs and safeguards

- The owner-forwarded CL893 and its adjacent PASS bound the work to the 241 stand-in rehearsal. CL886, CL887, CL888 and CL889 govern the launch, provider boundary, capacity and two producer pseudo-gate receipts respectively [C01][C02][C03][C04][C05][C06].
- The source staging finish receipt binds the original ledger heads, indexes, action identities and shards for the three seeds, the 5,867-row stage census, 5,858 cached windows, nine producer exceptions, the independent extraction readback and the fabricated adapter [C07]. The typed census view preserves the original nine rows and records the source frame, producer-code digest and enclosing function in the separate provenance file [C09][C21].
- The CL308 root binds the original three seals and three producer manifests. Each manifest lists 51,532 leaf references. All 30 partition heads and indexes passed digest checks. The 30 partition combinations are N1 doses 0–3, N1b doses 0–3 and N2 doses 0–1 per seed. The seed reader authenticates consumed partition leaves via those production manifests [C08][C09].
- The final 29,509-row inventory is at `/mnt/evo/thsxw/cl436_a_dev35_02/bindings/final_binding_r2.json`. It lists the lane-specific original ledgers, cache heads and indexed metadata and arrays, Stage A census and completion receipts, all five history/fold/S0 feature inputs, the CL250 verification receipts, CL429 tables and producer manifest, training records and configurations, CL308 gate receipts and wave files, the three CL308 manifests and the 30-set root, the projection sign materials, deployed code and scorer cores, adapter and stage evidence, and the environment, launcher and release credentials. The full leaf list and all scene-level products stay on 241 [C09][C13][C17][N01].
- Capacity uses available RAM of at least 24 GiB, zero swap devices, 40 GB free EVO before fresh deployment, 30 GB before each phase and a 10 GB cumulative task-write ceiling. The original module's 70 GB reserve becomes 20 GB in the rehearsal process. The launch uses CPU with GPU hidden, nice 19 and idle I/O. CL417 second-pair and MTR WOMD occupancy are unknown [C04][C07][C08][C14][C22].

## Acceptance completed before admission

| Signed amendment r5 check group | Result |
| --- | --- |
| Original FDE, including zero-delete rows | Passed |
| Paired endpoint FDE and standard error | Passed |
| Original ledger action row and fallbacks | Passed |
| Small-cell suppression and retained output scope | Passed |
| Refusal classification and record ordering | Passed |
| Frozen-kernel identity, including negative checks | Passed |

The six-group oracle and the synthetic dev34/dev35 same-input comparison both exited successfully. The comparator checks legacy products, legacy ARM_GAINS columns and row order, the four endpoint file additions, and action and fallback coverage. Admission reused this digest-bound acceptance receipt without repeating the fabricated cases [C10][C14][C18].

## Preserved engineering changes

- The first CL893 release assembly refused the inventory form because the two pinned scorer files were already present under the generic code group. Release r2 assigned those same two paths and digests to the scorer group, used a new release output directory, and passed the independent staging and reader-release checks. The initial refusal and final release receipts remain in the original task root [C11][C12][C13][C17].
- The launcher derivative binds the already passed on-host acceptance receipt and runs the same serial seed and joint phases. Its diff and the separate release-resume request record the orchestration changes. The accepted candidate and both frozen kernels retained their reviewed bytes [C13][C14][C15][C17][C18].

## Scope and evidence

The archived dev35 candidate, signed r5 text and original stage, comparison and release receipts were retained. The operation scope covered exact on-host task paths, synthetic-reader execution and administrative readback. Evaluation labels and annotations, the shared access logs, and the sealed judgement directories remained unopened. No evaluation shard was returned to the PC [C01][C07][C13][C14][N01].

```claims
C01 | sha | cl893_keyan2_supplement_inventory_inputs/SUPPLEMENT_CL893_INVENTORY_INPUTS.md | 12b878031860244bfca57714bcf7a3c81f1516142908dd2d374d004e6611b127
C02 | sha | cl893_keyan2_supplement_inventory_inputs/CLAIMS_SUPPLEMENT_CL893_INVENTORY_INPUTS.txt | f1693fc1d4cf7bcc72ea65a03919fc433fe5fa16e3a75157b045d4387a7c6a06
C03 | sha | cl886_keyan2_release_a_on_241/RELEASE_CL886_A_ON_241_b.md | 16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee
C04 | sha | cl888_keyan2_supplement_a_disk_override/SUPPLEMENT_CL888_A_DISK_OVERRIDE.md | 964f2e796a95dc83dc0923ebbdc9c4075022231632718729708ca70f20876836
C05 | sha | cl887_keyan2_supplement_provider_boundary/SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md | 600b48a93bf8427b413a9c10ac8834cc5c3439ba09193b9a123abe95d95649ba
C06 | sha | cl889_keyan2_supplement_cl308_gate_receipts/SUPPLEMENT_CL889_CL308_GATE_RECEIPTS.md | 51cc2339750398cf9d86fd1359b1bdfa49e06388aeefb957457c847e7f8dbeda
C07 | sha | cl436_womd_reader_implementation/s12/records/CL889_A_SOURCE_STAGE_COMPLETE_r2.md | 5d046e46c60042646dbed046f6750ae321c104175f59b82706f51edbe23c42d4
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5600_10.4.42.241/stdout.txt | 613e48f88d69cc2091cd4b55b72ec15fc89f2844d9c8f4250419b78885fc0924
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5605_10.4.42.241/stdout.txt | 8f591f5e060b98327b3b2474395e453357df246b549735a726341cf3db34aa93
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5606_10.4.42.241/stdout.txt | 4a3e1463f0a579e895a4f7d5f662a75f9c7be95094eb2b6cc81f872584ba2a5c
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5610_10.4.42.241/stdout.txt | ffaae0a0b678f6eaa3b48f3318edeebf45305eeea2d5da8d39b014a33f7d822f
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5611_10.4.42.241/stdout.txt | ddad5fdb6e80a0356326aba75e5e84820148b65d8c88c1e4cd16bc2aa383e7a0
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5616_10.4.42.241/stdout.txt | bd8fc3aeae7c22c97ac98500b4eecff3e5368f6996290763247c4925c2b6a18a
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5617_10.4.42.241/stdout.txt | 42c32fccadf900c6dd5186a43da4d691a8c1c821ec7ac43baeeab335a2bee393
C15 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/SUPPORT_CHANGES_CL893_CONTROLLER.diff | 71501f2d603d408fe6a55c0152654ccf1be0307ec513b18197dfb50a41c1217d
C16 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C17 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/RESUME_CL893_RELEASE_r2.sh | bf60e714da0b8e6fef85e4c21a3771cc7bfc083b6b90093fed8ee08780d0115f
C18 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/dev34_comparator_cl888.py | 7c053bb06d359d20460d59a66cb752b880153adb39907c1f019b2a2585295220
C21 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/BUILD_CL893_STANDIN_CONFIG.sh | 65f8f9c02ec8a1cfde584764c67ddc1f3cd3f016398b0f63ef295ac2ed4ba016
C22 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/cl888_rehearsal_capacity.py | 55d227ae9cd0fbd235706b66ff8a8f589e58b35ef104edfff12d6b969cf37a75
C19 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5638_10.4.42.241/stdout.txt | c56cd239a3b5b9ed10dc4f116e76c821b53b7c53b950a2f7a362f430005c7f23
C23 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5644_10.4.42.241/stdout.txt | bc29ab0384693aea0f04fa1cd711c87c78f2981e2fd18d4d748b8a4e1f65769f
C24 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5651_10.4.42.241/stdout.txt | bc83e9cbe335b648fc4836d69446261fbf68c983669582ece7e13d585e81f291
C25 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5655_10.4.42.241/stdout.txt | e101e3568363d72f1dced2f642fd9181a11fdc12d4b42327b34b146a09808926
C26 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5656_10.4.42.241/stdout.txt | 170e749763a5088d131dd87955c11b776f9073d605cf75a376b548776afcb92c
N01 | nocode | Operator boundaries and on-host data-retention scope of this attempt.
```
