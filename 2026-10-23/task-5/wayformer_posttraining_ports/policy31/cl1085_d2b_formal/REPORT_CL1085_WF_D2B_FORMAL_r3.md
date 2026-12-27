# CL1085 | Wayformer nuPlan D2-B formal development read

Tier 3 - the single development-table access is consumed; immutable run receipts disclose the outcome.
Action: read-only

## Outcome

One released CPU attempt on 241. Process exit 0, D2 day table DONE, F1 DONE; single open marker and a successful real development-table open in the formal logs [C01][C04][C06][C07][C08][C09][C10]. No additional start, GPU allocation by this task, confirmation or held-out access; reporting stops here [C01][N01].

## Gate, deployment and readback

The forwarded r2 bytes and adjacent v6 PASS matched; the four release inputs were transferred unchanged and independently hashed on 241. Fit provenance and duplicate-rejection evidence from CL1083 were verified again locally. The snapshot has one byte beyond the bound reservation interval; the released interval and complete snapshot digests matched exactly [C01][C03]. The first local validation had incorrectly required the reserved record to consume the final byte of the snapshot; it stopped before making any remote call. The second local preflight used the released byte interval rather than end-of-file equality [C01][C17]. The released and frozen bytes stayed identical [C01][C02][C03].

- Host at preflight: load 4.56 / 6.85 / 8.64; available memory 102,711,033,856 bytes; available /home 1,862,052,487,168 bytes. The three output directories and this authority's claim did not exist [C03].
- Launch output and configuration/deployment checks: records/PRECHECK_DEPLOY_LAUNCH_7285.txt. Exact launch environment and exit code: records/environment.txt and records/exit_code.txt. Execution evidence: selected outputs from the separate 7286 readback [C03][C04][C05][C06][C17][C18].
- Day table and point file were not copied; their full server digests, also cross-checked against the day-table digest in the D2 and F1 records, are in records/SERVER_SHA256_READBACK.txt. Internal and comparison checks, run record and F1 outputs were copied byte for byte against their server digests [C04][C10][C11][C12][C13][C14][C15].

Report revision history: preflight paragraph lines 12 and 18 were revised to disambiguate evidence citations. Both prior receipts are retained [C19][C20].

## P7 point comparison

16/16 passed; maximum absolute difference 0.0 mm; the registered tolerance remained 1e-9 mm. Both value columns below are rendered from the unchanged comparator output. Internal checks also passed 16/16 [C11][C12].

| Statistic | Scope | P7 reference | D2-B | Absolute difference | Result |
|---|---|---:|---:|---:|---|
| theta1 | 20261006 | -0.12076917278399575 | -0.12076917278399575 | 0.0 | PASS |
| theta1 | 20261007 | -0.3020947872832461 | -0.3020947872832461 | 0.0 | PASS |
| theta1 | 20261008 | 0.45581827237446665 | 0.45581827237446665 | 0.0 | PASS |
| theta1 | mean | 0.010984770769074925 | 0.010984770769074925 | 0.0 | PASS |
| theta2 | 20261006 | -0.26273886586327844 | -0.26273886586327844 | 0.0 | PASS |
| theta2 | 20261007 | -0.29796112200951674 | -0.29796112200951674 | 0.0 | PASS |
| theta2 | 20261008 | 0.6024372816551204 | 0.6024372816551204 | 0.0 | PASS |
| theta2 | mean | 0.01391243126077509 | 0.01391243126077509 | 0.0 | PASS |
| theta3 | 20261006 | 0.04258716706853097 | 0.04258716706853097 | 0.0 | PASS |
| theta3 | 20261007 | 0.009296760520741104 | 0.009296760520741104 | 0.0 | PASS |
| theta3 | 20261008 | 0.38122362543197247 | 0.38122362543197247 | 0.0 | PASS |
| theta3 | mean | 0.14436918434041485 | 0.14436918434041485 | 0.0 | PASS |
| theta4 | 20261006 | 0.029783667007250186 | 0.029783667007250186 | 0.0 | PASS |
| theta4 | 20261007 | -0.0033139255639676344 | -0.0033139255639676344 | 0.0 | PASS |
| theta4 | 20261008 | 0.6025255327118116 | 0.6025255327118116 | 0.0 | PASS |
| theta4 | mean | 0.2096650913850314 | 0.2096650913850314 | 0.0 | PASS |

F1 completed on the same day table; all mapping checks passed. The unmodified JSON and CSV outcomes are in records/f1_results.json and records/f1_summary.csv [C04][C14][C15].

## Access entry 91

DRAFT_ACCESS_CLOSEOUT_91_CL1085.json is a draft for the coordinator to review and append. The PC access ledger and snapshot were not edited [C01][C16][N01].

```claims
C01 | sha | T5\cl1085_wf_d2b_formal_release\RELEASE_CL1085_WF_D2B_FORMAL_r2.md | 07511f538938e297ac9277940e77721c606a0f3d4f092c2ed93d3573ca957e5d
C02 | sha | T5\cl1085_wf_d2b_formal_release\CLAIMS_RELEASE_CL1085_WF_D2B_FORMAL_r2.txt | a0147823dee826d19b39edd007cbeee1c5cbf09ebfadbbb5bb57e3382bd7e072
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\PRECHECK_DEPLOY_LAUNCH_7285.txt | 8fdd0fc4254e354445c724d9f084aef233a1132e6aa3f87e0cad30605b13ebec
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7286_10.4.42.241\stdout.txt | 487b4e57db587da893ba40d44dad3c0e32e735e7b163509a935cdf2d29277f93
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\environment.txt | a6679a4063c724c7cfef2ea81415c216cce4264037e11480aaf6af9b7885dc19
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\exit_code.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\stdout.txt | 4a1b93de70fed09e5b9b0067b317f9da253a755ce473ebb4b21042bc428b1405
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\stderr.txt | a191ab18ec623be934021fa1e63e9cd1039cbf2394edd5414d23389e7793f3c4
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\OPEN_BOUNDARY.json | 56b641478c727332ed588e1021fab7dbbd3c1a1411e9c90ddb9c59c360982d0c
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\run_record.json | 69d72dacf74b01b21d0e69903b221fd2e904768f45ed710f430390a575bf9693
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\internal_check.json | f68ee8b0b7b1ec1b9bd0846e101f305a26327c7c01db0ea4aa3796ea9a40f980
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\compare.json | 6d8a8a6b6cc457befc42ff160bf6e1d4cc511a00ce26c186aee8f09eb8156b4d
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\SERVER_SHA256_READBACK.txt | 4a7b1f18809812860d7274f25462303e982fe0527e78346d30b3d47200ea32ae
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_results.json | cc0753119d1b5555c29553e07e1b4aaea575fd6ffca7e561df28a0873fdf586b
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_summary.csv | 6b45a50e1e30da0ed7adeaba76f34f61af09791d7390d894b22e864121082bfd
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\DRAFT_ACCESS_CLOSEOUT_91_CL1085.json | df1a693e17d128026935a9f3e347afa4e23a73b87f44dcc697c476eb0f4253ad
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\DEPLOY_AND_START_CL1085_241.sh | d6037ce7b10a3c545fac9be87070e5d951ca29206e33d5d95d0fc1aef1f99962
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\READ_CL1085_RESULT_241.sh | 9d8b25b452cf68bd8ac36da1a374ddc86995495e84c5ca44f6c52a0eb0385c42
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\CLAIMS_REPORT_CL1085_WF_D2B_FORMAL.txt | 81cb6f910c78fab74ae0146d7a770ffd647529801f86867b2920e46ef1bc6203
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\CLAIMS_REPORT_CL1085_WF_D2B_FORMAL_r2.txt | 8c75d83fed72ba67d38fe58ea4a0b4cb0ff8a8d71dec96827a8429e7fc2d9f0f
N01 | nocode | Executor scope and own local validation correction.
```
