# CL822 S3 | Short-root F2 synthetic rehearsal
Tier 1 - Incorrect attribution of the rejection would obscure the continuation boundary. The remote traceback and spawn list identify the observed branch. [C03]
Action: none

The plan and input digests were recorded at 01:55:05 Taipei time on 1 December. Native controller path generation succeeded for first start and continuation with a 72-character local task root. Both single-field negative controls were rejected. [C01][C02]
F2a: A1 stopped with child exit code 1, the job ended failed and the log copy gained one entry. No publication occurred. [C03]
F2b: The continuation request reached remote eligibility checking. The terminal-state guard rejected the failed run. The observed spawn list contained one A1 after the rejection. This evidence identifies the failed-terminal branch. [C03]
F2c: The pre-continuation fault record showed one changed byte. The before digest matched the independently reconstructed receipt digest, and the after digest differed. [C04][C05]
The operator retained the scope record and evidence manifest. The corrected first-stop report passed its document gate. This concludes the authorized synthetic rehearsal for independent review. [C06][C07][C08]

```claims
C01 | sha | cl286_noise_controls_execution/s3cl822/records/PLAN_BEFORE.json | c01a6531a27d6945be6c77574534bb7a82073de831042f1610b93a65225011fb
C02 | sha | cl286_noise_controls_execution/s3cl822/records/path_controls_stdout.txt | 5b46e0286f6813d5b8d295d9778a7f32fbab06c2032ff56e242e48c2f8ad9a99
C03 | sha | cl286_noise_controls_execution/s3cl822/run_records/F2ab_verified.json | f2cc5e4dd1b81d9d69b4b162f7a743a0922af4c0f8dc02c13a9b28295d14c82c
C04 | sha | cl286_noise_controls_execution/s3cl822/run_records/F2c_verified.json | d71b436401205270812054c5e1ce2325d768edddc7b3b0f8489952b19caaf26f
C05 | sha | cl286_noise_controls_execution/s3cl822/run_records/CL822_FAULT_original.json | 04d48414099dddf0d0161a8a4b5defed906b883c871478f435608e17d52afe2b
C06 | sha | cl286_noise_controls_execution/s3cl822/records/S3_TOOL_SCOPE.json | f98c2d217beeb6f502d185d9b9c5577dfa326a6627857b060068cafa93fd402e
C07 | sha | cl286_noise_controls_execution/s3cl822/records/S3_EVIDENCE_SHA256SUMS.txt | b7c5506a643eede8d56cba327a73748bc6af046fc9a2d576a9fe75fa1b6355cd
C08 | sha | cl286_noise_controls_execution/amendment04_revision10_candidate/CLAIMS_REPORT_CL822_REVISION10_FIRST_STOP_r2.txt | 5afb5f3c197feb137a35fd80accbb37868f6efcf3b7b3681145fe3f4ebc37aff
```
