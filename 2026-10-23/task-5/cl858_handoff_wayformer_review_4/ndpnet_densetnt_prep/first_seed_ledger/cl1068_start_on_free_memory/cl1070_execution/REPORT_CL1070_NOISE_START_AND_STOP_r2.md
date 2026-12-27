# CL1070 / CL1071: 243 NDPNet noise start and zero-amplitude stop [C01][C02]

Tier 1 - This is a readback of a completed attempt, not a restart authorization.
Action: none

## Observed

- Submission #7264 created tmux ndp_noise_cl1070_243 with pane PID 623368, on host 243 at 11:11:38. Server-side hashes of the approved supervisor, CL1070 JSON and preexisting CL1031 config all matched [C03].
- Five-minute read #7266 was performed at PC 11:20:18 / host 11:16:58. Shared STARTED names the CL1070 release; the candidate logged ARMED at host 11:11:41 and slot-1 ADMIT at 11:11:52, free 11805 MiB [C04][C05].
- The first admitted segment was seed 20261006, zero, 0001, one window. Its producer finished N0_RESULT with rows 962 for N2_0 and 899 each for N1_0 and N1b_0. The zero validator exited 1 after an exact V assertion on window 637f20cafde22ff8, action D:1, comparing top index, xy bytes and score against the original ledger. The traceback does not identify which field differed [C04].
- Console reason at host 11:16:29: NDP_NOISE_STOP, segment failed, slot 1. The worker did not publish NDP_NOISE_SEGMENT_PASS. No peak result or first-hour measurements exist in the observed console [C04]. The reproducible failure here is the observed zero-check refusal, not a diagnosis of memory pressure, numeric magnitude, or interference [C04].
- At host 11:16:58 GPU0 free 21047 MiB, used 11063 MiB. Compute entries: PID 1015678 with 5104 MiB (the original 08 writer, bound by #7263); PID 1031381 at 5837 MiB (not identified by this read). The candidate session/PID was not listed. No restart or process action after stop [C02][C04].
- Console: /home/thsxw/ndpnet_noise_CL1017_33_a01/wait_cl1070_start_on_free_memory.log [C04]. Segment tail: /home/thsxw/ndpnet_noise_CL1017_33_a01/runtime/seed20261006_zero_0001.log [C04]. Both originals and the shared marker were left in place [C04].

## Step 0 and evidence scope

Report r2 adds three claim tags on the original report line 17; its REFUSE receipt is retained. No observation or bound source changed [C02][C03][C04].

CL1070 release and CL1071 ruling are bound; #7263 verified the original 07 exit/marker/receipt and exactly one 08 process before launch [C02]. #7264 rechecked and wrote only the approved two files, then submitted once [C03]. #7266 only read GPU, own process, console, marker and the bound segment log tail [C04]. No labels, raw predictions, or other users' arguments were read [C01][C02][C03][C04][C06]. The separate 07 formal ledger acceptance remains as in its delivered artifact [C07].

```claims
C01 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\RELEASE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY.md | 1800e7c8b64e00936f9c16a4fa0c2c2c783fe46e13c21393d1cd417585118043
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 3988229ba26855cb1ea1a9a6d68097b31eecd4bb9d1b2970a1e903dc7c1d66a6
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7264_10.4.42.243\stdout.txt | 757710104bc014adebfa3d5227fb730ed81bca159a7ce698920989b928ef1d6c
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7266_10.4.42.243\stdout.txt | bdcd671b5634e4b1d73a0545c3c56b75bcf419bdb9e4b7505da972867e4d9890
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7266_10.4.42.243\meta.json | 8203554dc5f69e7feced397030e062de95eda8176f722b7fac750c2df2b8b46f
C06 | sha | T5\cl1071_gate_cl1070_ndp07_formal_ledger_243\GATE_CL1071_NDP07_FORMAL_LEDGER_243.md | 231b266772f713392d5d15f848b27cee4ef45363e2a45224a5fe1c4b97de89f4
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\DELIVERY_CL1070_NDP07_FORMAL_LEDGER.md | bd5c74cde32e85c2d94a90530fce3e422427c1a7ebb58a67c5d2274bf3c8d4b5
```
