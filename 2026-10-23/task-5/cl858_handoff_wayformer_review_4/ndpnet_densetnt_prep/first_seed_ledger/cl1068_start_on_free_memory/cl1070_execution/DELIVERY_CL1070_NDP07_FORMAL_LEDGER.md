# Delivery: NDPNet WOMD 20261007 formal no-label ledger on 243 [C01]

Tier 1 - Incorrect terminal reporting is reversible by re-reading the stored SSH evidence.
Action: none

The original 07 formal ledger completed on 243: exit 0, 5858 committed windows, 3299254 committed actions, and its formal readback completion marker all present in #7263 [C01]. The exit file mtime was 2026-12-13 06:51:54 on host 243, not a transfer or publication time [C01]. The executor checked the terminal exit text, marker and all five bound receipt fields against the original CL1031 configuration; no label access or ledger rerun [C01][C02].
The exact formal receipt is at /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/receipt.json ; SHA begins 2d76c56a, full SHA is in #7263 stdout [C01]. The read did not copy or modify the SQLite or claim a separate archive [C01].
Invalid exit text, missing marker or a changed single bound receipt field would have failed the observed preflight [C03]. The archived request and host/readback time are independently bound by #7263 metadata [C04].

## Premises and scope

CL1070 release is governing; CL1031 configuration defines the original 07 terminal receipt fields [C02][C05]. #7263 stdout and metadata are observation premises, and its preflight script is the measurement tool [C01][C03][C04]. No terminal evidence is inferred from GPU utilization or from the state of the separate noise job [C01]. Only the receipt, logs and progress fields were read on 243, with no process mutation, dataset label read, or file copy [C03].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\stdout.txt | 3988229ba26855cb1ea1a9a6d68097b31eecd4bb9d1b2970a1e903dc7c1d66a6
C02 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\READ_CL1070_PREFLIGHT_243.sh | 938a1b1febd49e1de939b0dd3540fa78254f45750d9f76a19a0b08e0aa33ff74
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7263_10.4.42.243\meta.json | e4062781516700c9a47a206fae7803dc78a0ded2289c99db51ded7f004d0239f
C05 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\RELEASE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY.md | 1800e7c8b64e00936f9c16a4fa0c2c2c783fe46e13c21393d1cd417585118043
```
