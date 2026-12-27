# CL1075 D2-B: 241 dry-run and synthetic rehearsal passed
Tier 1 - CPU rehearsal with generated labels.
Action: none

The CL1075 authorization and its adjacent PASS were verified before execution [C01]. The frozen runtime, B entry, scientific code, criteria, and real-label scope were unchanged. All prior directories were retained. The rehearsal-only import alias was in the rehearsal preparer's process: import policy31.features_v1 from the parent namespace, bind it to the frozen manifest's digest, check 111 and 43 names against the two feature shapes, then register the same module under the child alias expected by the synthetic generator. The reported relative-import defect is specific to the synthetic generator and was not repaired in the frozen runtime [C01][C04][C09].

## Attempts and exact changes

1. CL1075 r1, host record 7274, exited 1 before synthetic execution. Import, two feature widths and module bindings succeeded. My outer dry-run wrongly expected 59,365 evaluation windows from the action-feature matrix's first dimension [C02]; the Dev loader reported 2,915. This was an outer check using the wrong unit, not a failed scientific criterion [C02][C03][C08].
2. CL1075 r2, host record 7275, took the window count from the already-read eval CSV rows and verified 2,915 against Dev.n. The new package and synthetic root used fresh suffix 02. The old and new outer scripts and their diffs are retained [C07][C08][C09][C10][C11][C12][C13].
3. Dry run passed before any synthetic or real target table opened. It verified the manifest/module inventory, imports, statistics module, six action files, six selection files, both grouping columns, a fresh output root, and six complete action reconstructions of 2,915 rows each [C04].
4. The approved synthetic chain ran next. Its explicit stage record says the opened table was synthetic, the day-series comparator path returned 0 and F1 returned 0. Whole SSH run 11:54:19–11:54:54 Taipei, host rc 0. There was no GPU or real label access. This is the full-sized synthetic rehearsal, not real-scoring authorization [C04][C05][C06][C01].

## Measured seconds from the inner run
| Stage | Seconds |
|---|---:|
| Feature verification [C04] | 1.172735 |
| Six action reconstructions [C04] | 2.745072 |
| Synthetic label open and validation [C04] | 0.420679 |
| Reporter [C04] | 0.509133 |
| Comparator [C04] | 0.000010321 |
| F1, including startup [C04] | 0.137769 |

The stage timer omits other setup, synthesis and reference construction; neither the inner table nor the 35-second total is a guaranteed real-label runtime [C04][C06].

The raw stdout preserves the literal CL1044_LOADED_MODULE_SHA256 receipt, which is also checked against its complete exact line [C04][C14].

Read CL1075, its receipt and prior CL1044 requirements, the two wrapper revisions and outer prep, and host records 7274 and 7275. No real labels or unrelated output read for this delivery [N01].

```claims
C01 | sha | T5\cl1075_release_d2b_241_closure_and_dryrun\GATE_CL1075_D2B_241_CLOSURE_AND_DRYRUN.md | d9c0e70235aee1eb22c802f857f49c83618042396fab22366cadcbaac6895cd6
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7274_10.4.42.241\stdout.txt | 40c105d2a7e975b424b3c7bf967e3f5e381f20b637c7e5aedaa42fb23c229936
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7274_10.4.42.241\stderr.txt | e7608f6c733d69bf1998313e5dbfab5f1c83bfc6487b4203665b6e98835869ae
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 0483ffdc2ea260aba7f66d8afd0c169af11a614a17c0b9196e64d467bf164cf9
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | 87fee643b4152f2d9217c61b247785335326ab0d24f25e114b360fdc31b945f3
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\meta.json | d8bd3d755bf6ea33dce9e3804d8a526f01f5cc0d2ad128800c6145758b871907
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1075_HOST_CPU_STAGE_r2.sh | dd8a78a8443782d8e087215383c077039ba53a70e2e814de06b6e8b8abbb4aeb
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DIFF_CL1075_OUTER_PREP_r1_TO_r2.diff | f39641e4fd181a8ea4ad7baa407946e5ea30484cb908dfe3e9696a2c3a453cdc
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DIFF_CL1075_OUTER_PREP.diff | 62da3e36f5433231396068f7ba9b49b3e97a53c15843040063a1b5b0153e32e8
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1044_r3.py | bd3eb18ad5d3237ae9cfe56a1c4064f606d34b3943f43c69cba09879e6c1aa06
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075.py | e5f8331def4976bb0e6aa4112ea13a57e98f9407cebda4304747afd87901bd57
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 11fc0e2e28e55df62f752335f113787b4a3fe679e30054c0999629ae7ace67f3
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1075_HOST_CPU_STAGE.sh | 476e106e2eadc2ed2e599466877c6fce62c8c14d9c347f003a121669854bae00
C14 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | regex ^CL1044_LOADED_MODULE_SHA256 \{"policy31\.cl1012_r1\.labels_r4": "e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be", "policy31\.cl1012_r1\.report_r4": "09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78", "policy31\.variants_v12\.core": "7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b"}$ | exactly 1
N01 | nocode | Reading statement
```
