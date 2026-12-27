# CL1201 section 3 | NDPNet 20261008 | 133 and 139
Tier 1 - A mistaken equivalence claim could contaminate the formal run. Hold production and retain the diagnostic evidence.
Action: read-only

Scope and instructions [C24][C25][C26]. The 133 terminal log and exact JSON outputs are retained [C01][C03][C04][C05][C32]. See [MEASUREMENTS_133.tsv](MEASUREMENTS_133.tsv) for full precision [C02][C29].

## Measurements and scope

Each full pass used 5858 windows. For the two full passes against the original 243 S0 reference, and for the second pass against the first, the counts below are independent of the tolerance decision [C01][C02][C20][C21].

| Comparison | Rows | Equal rows | Changed first choice | Rows over 1e-3 m in 60 frames | Evidence |
|---|---|---|---|---|---|
| two vs formal S0 | 2 | 0 | 0 | 0 | [C02] |
| two N1 vs own S0 | 589 | 0 | 0 | 0 | [C02] |
| two N2 S0 vs own S0 | 2 | 0 | 0 | 0 | [C02] |
| p1 vs formal S0 | 5858 | 0 | 0 | 0 | [C02] |
| p2 vs formal S0 | 5858 | 0 | 0 | 0 | [C02] |
| p2 vs p1 | 5858 | 0 | 0 | 0 | [C02] |

The original cross-host equality counter compared index bytes of different widths. Disregard that counter in the original JSON [C06][N01]. The corrected S0 count requires equal integer indices, identical little-endian float64 coordinates for all six modes and 60 frames, and identical bytes for all six float64 scores [C36][C37]. A separate read-only pass on the stored outputs and staged reference reproduced the coordinate maxima, score maxima and index-change counts [C36][C38][C39][C40]. The two N1 and N2 diagnostic rows use the original same-host counters [C03][C06].

N1 and N2 were confined to the two windows. The N2 comparison covers the S0 key only, with key and value checks on the other actions [C06]. There is no cross-host D or R comparison here [C03][C06]. Historical same-host pairs for 08 on 118 and 243 cover the first 30 frames only. Their maximum coordinate differences were 26070 and 22820 nanometres respectively [C30][C31]. No production authorization or use of these outputs [N01].

The first local reporting manifest selected the two-window digest for all three outputs from repeated log snippets. It was retained unused. The corrected manifest uses each terminal record before its DONE line [C01][C39][N01]. The first document gate lacked a tag on the N2 scope sentence. Its receipt is retained [N01].

## Deployment evidence

133 numerical stage only. The executor verified 5926 listed files with 5926 matches, zero missing, zero conflicts and zero unverified within the list [C07][C08][C10][C11][C12][C33][C34]. The manifest includes the installed interpreter as observed on 133, not a byte match to the 243 environment. Verification time with offset and the tmux start are in the start record [C11][C18][C19]. CL1220 inventory was assembled from the original observations [C28].

139 initial inventory before CL1246A only. All 5926 proposed rows remain unverified for activation. At that snapshot there had been no deployment or run [C09][C35][N01]. Existing packages and storage [C13][C14][C15][C27]. Missing torch_cluster and torch_scatter, with differing PyTorch, torchvision, Triton, cuDNN and NCCL versions [C14][C15][C16]. The measured compressed component set on 133 was 2089788036 bytes before inputs, source and job files [C17]. A PC transfer in two legs plus the 2656825634 input bytes, 131253759 weight and config bytes and 34405695 S0 bytes would total 7002061160 bytes before source and job files. This is a route-specific estimate, not a minimum over all compression methods [C08][C10][C17][N01].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_status133_15104022 | 162e9ebf88e095166342591fa2291e340001da06ce96b602ed93504eb5568278
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\MEASUREMENTS_133.tsv | 3651bc0fd5d4cb68a82e56c65db9ea802faada087b5efb52d486145732f8659b
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\two.json | 986b28265f042cc661942341b895fec14d558e46343157a70a2571a5862354c4
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\p1.json | 3d285a5b0824114528c8e05c6535411c9afc0a049c512658a7d4475ef50e1891
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\p2.json | 6a9dca727f2654a051bf31b22c3c204c32e3b56f16f805f4a10c2b77dddbf501
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\read1201.py | 5cd801a09c54f1cd01394cbea395d49d49b3ad05cbd830042ddfda8f55f76d2f
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\sums133 | 08580bc56ee1c0d0771c32097f3692f64f8079078fe06e1c1ed504ac2d975e4c
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CL1220_133.tsv | 4228677ecf64bbba7b66a254523a3daa1029d9181a92f7e8cffd0839ce03e00d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CL1220_139.tsv | 2d38dc6c93f16d1c3d4895a5178b1dcfa3ab08de4fa0e8bfe02a5f34cac19975
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_put133_01 | badf4a5cae9fb8a4895a5d3e4bf0971d85258e9f8e8eae78d2e10805ad93e5b5
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_start133_15102117 | c35f67c0b9478bd66a668adf1a6eca134004c3dba8e38caea530a2264d00d416
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_deps133_15101705 | 141477aad804d65a6c1375622ebd079f2a7e5e7f3050f0e91f7bc72960b6079a
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\env139_02.txt | 1ad060a58e2809ac2ef3be65d025261f726e5ba7dcd7f116fcd2d4955e77c268
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\env139_03.txt | 7cae3a69cad21c1493999b08c8babee0e6efe71d7bead10630315e9829bf60bb
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\cuda139_02.txt | 58f6f63d8f08343960a4cf0fc5a7c0697b278ccb2b7f5064d67ea367b670729f
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_envsize_15102435 | e5e904447dd3618c22bc52160d421025f59d8efc41502771a614d965cddf60f7
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_sizes133_15102520 | 981c14715cd51c77174a7bba5c3b2f417d04b4a82d22a84b9e66e4b01d6e3044
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\numerical133.sh | f18bf95dbc7afe188014a888c3b012208c9673a9023d92a02d7b9fca307490f6
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\start133.sh | a3112510b8443ecf202dccce6c615ec25e8bb4324dd8cfe9387712294a70b5b8
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\formal_s0_20261008.json | 841b0e986310801165733ca7a582ae49cfda47a63c0a21daf01fca159c6dd216
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\formal_s0_20261008.npz | bb4d1bf85239659bd888c494e50cd0d344f6537a6bd2a0c7149e3c8c1e81894b
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 39850bd5e8406f2dddc1e731b91d02373fd875594ba2f03533701e9b4b51d9c0
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C24 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C25 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246_CL1201_FORMAL_S0_r3.md | c87f062c0d726d17254c48ce7263e17e0d15db1b025df3b948938651d32cf872
C26 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\facts139_01.txt | 70108bdb8b3ac4e5825d0405587c37ed01bbd454ef700a4fd63c2e8b1e530afe
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\inventory_pc.py | 901e239875fbde463f55dd33f607309f31c5b89f089d4f5fb62580ec52abdadd
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\delivery_pc.py | 8c036d70f7c15f375bb1fae71e17019d4833133c1534c9baadd88d4e817d7b58
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | 5fba3f84cfc5ae5a68eade88ceb84634ce64774189743928587ce5b3eed59e1e
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_243_01.txt | 6cad0451590037e7429e40e309d445d441f2e32ca51cb93c0ebe06b68fabfcdd
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_status133_15104022 | regex ^JOB_END rc=0  | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_start133_15102117 | regex ^MATCH 5926$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CL1220_133.tsv | regex MATCH | exactly 5926
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CL1220_139.tsv | regex UNVERIFIED | exactly 5926
N01 | nocode | Disposition and limits of the requested diagnostic only
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_exact133_15104048 | b0bf33cb1af2a6ff0ad6f61297456cc16c5a6265875d747f883ac1e89f221975
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\exact_s0.py | fbac5dadddf06c6766f148bd46c0a81f52b5d06534c798b2b2429072f243e537
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\exact133.sh | 44c8e04aaac79523edac6b23a431f0ea89b02eafe9a72ca3932b797676c0bce9
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\identity133.sha256 | 61cef1ed29b0cb4a5286c5db6013be7b6c48d09d4e3ed0388aa3458630ecf1bd
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_exact133_15104048 | regex ^ORIGINAL_MAXIMA_AND_INDEX_COUNTS_MATCH$ | exactly 1
```

