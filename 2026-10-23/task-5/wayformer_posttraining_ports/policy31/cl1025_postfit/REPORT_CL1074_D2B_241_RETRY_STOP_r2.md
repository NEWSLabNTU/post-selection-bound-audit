# CL1074 D2-B 241 CPU rehearsal retry: stopped
Tier 1 - Synthetic rehearsal only [C01]; recover by resolving the rehearsal dependency in a fresh authorized attempt.
Action: none

The CL1074 ruling and its adjacent PASS match the supplied digest [C01]. The only script change before the authorized retry was inserting the following line immediately before the existing package-directory mkdir [C02][C03]:

```sh
if [ ! -d "$O" ]; then mkdir -- "$O"; fi
```

The old and new scripts are retained with their digests below. No embedded payload, criterion or scientific input changed [C02][C03].

Host record 7272 shows that the parent creation obstacle was cleared, the fit return code was 0, all 11 staged files passed SHA-256 verification, and 1862254800896 available bytes exceeded the 1725017600-byte estimate [C04][C06].

The retry then stopped with remote return code 1. The host rehearsal entered prepare_d2_b_host_synthetic_cl1044_r3.py:48 and called the synthetic generator [C05]; labels_r4.py:192 could not import policy31.cl1012_r1.features_v1 [C05]. This is an import failure in the frozen runtime path exercised by the synthetic generator, not proof of a numerical or real-label failure. The task package and fresh rehearsal root were already created. No real labels were opened and this CPU-only attempt did not allocate a GPU. No second-stage timing or loaded-module receipt was produced [C03][C04][C05][C06].

No further retry. Preserve both failure records and the current directories; do not delete or modify the frozen runtime. To resolve the blocker, first bind the intended 31-slot feature module for this synthetic generator and verify its provenance without real labels; a fresh retry requires a new disposition [C01][C05].

Read: CL1074 and its gate receipt, CL1044, old and amended wrappers, and host record 7272. Unread: real label data and unrelated run outputs [N01].

```claims
C01 | sha | T5\cl1074_gate_d2b_241_parent_dir_retry\GATE_CL1074_D2B_241_PARENT_DIR_RETRY.md | 0a302197a4711f3ac1d0b0ac1f80d9192a0bfc29dfc991203d4ece7035186309
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1044_HOST_CPU_STAGE_R3.sh | ad5ab832ee1e05a3e8362b431dfb27eb369ae427d99a886a0ad0c3dac1a6bb59
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1044_HOST_CPU_STAGE_CL1074_R4.sh | ccd07d74a10fbc456724f6db57aaef2a9cf73e6d1c07c9adf31f59cd3ebd2555
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7272_10.4.42.241\stdout.txt | 0ebd9949cc9627d4ad5a009ddf2f9e6a7e2ae85ef9815366d431d0c081f9b699
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7272_10.4.42.241\stderr.txt | 7ef6689ed3de7b81eafaaf4afc63d7534d8fd8822362c20b9e744b58d7310332
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7272_10.4.42.241\meta.json | 346753b24703d9bd94994533359b4cb747144d01b070fadb31382574ec728997
N01 | nocode | Reading scope only
```
