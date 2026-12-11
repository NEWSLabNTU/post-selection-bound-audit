# CL822 revision 10 | Partial acceptance and first stop
Tier 1 - A false acceptance could hide the failure to resume a spent access. The synthetic evidence and first exception are retained. [C09][C10]
Action: none

The candidate manifest and scope check identify one modified production function and one added parent protocol test. Per-file unified diffs are stored beside this report. [C01][C13]
The parent tests exercised receipt identity, disk byte equality, EOF, missing disk evidence and the zero-exit comparison with revision 09. The nonzero case with one changed whitespace byte stopped and restoring that byte completed. [C02][C03]
The eight matrix rows satisfied their original or inherited criteria, including the designed old negative case. Fifteen reduced payloads matched the reference bytes. The completed-run continuation, writer fault checks and receipt text checks passed. [C04][C05]
The hardware rehearsal used fresh synthetic roots and the prior comparator. F1 published the A1 completed receipt with exit code 1, acknowledged fifteen roles and completed six CL168 comparisons. Its final report and publication were observed. All fifteen reduced payloads matched their stored references. [C06][C07][C08][C09][C18]
F2 published one acknowledged A1 stopped receipt with exit code 1. The initial job stopped. Its continuation request failed on the Windows controller path-length check before reaching remote continuation eligibility. The wrapper then failed its error-reason assertion. Keep the first traceback. The remote rejection and post-continuation no-reopen criterion remain unverified. No second attempt was made. [C09][C10][C18]
The three table bindings matched their configured window digests. Each seed contained 2915 windows and 2455 replaceable windows, with all rows scorable, zero parse failures and both requested header checks passing. Per-item observed and expected values appear in the raw stdout. [C11][C12][C13]
Scope evidence covers coordinator calls, matrix calls and observed opens, the rehearsal wrapper scan, and the structural table read. The records distinguish observed paths from lexical scans. [C14][C15][C16][C17]
Disposition: return the synthetic evidence and the Windows continuation-path gap to the reviewer. Formal release remains pending. [C09][C10]

```claims
C01 | sha | cl286_noise_controls_execution/amendment04_revision10_candidate/CANDIDATE_SHA256SUMS.txt | df711d0eac84a1cb6965a6c0c8d5db5927dbfa3bef73d4b6e2c55c56f9b294b6
C02 | sha | cl286_noise_controls_execution/amendment04_revision10_candidate/UNIT_PLAN_RECEIPT.txt | f4778221bb08340b63af52d164a2233bf558c0a55646d2e208e0d9513be35f31
C03 | sha | cl286_noise_controls_execution/amendment04_revision10_candidate/unit_stdout.txt | 0536ba39dbc11a5dd29f1d152318b3f798887d6551ea53484430f52ad255b889
C04 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_checks/records/REGRESSION_SUMMARY.json | d0f1540ba5e836e7272fb03e28512b495ef8cf2721d0f845ffec265ceeacde30
C05 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_checks/records/PLAN_BEFORE.json | fd3a4db615c33437a9cefb0ef2b870a67ca6d9e72740bd943586d5304151a8b3
C06 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/records/PRE_RUN_PLAN.json | a1e48e8f145f7286b11e4f7a916de913a784d5e31edf5fc6114bf5bdf5ea5a87
C07 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/local_F1/records/NATIVE_RESULT.json | e16468afb7dd2354999193aaa257fc7da82e1e744d2d5da6529f7899ea789ba7
C08 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/local_F1/records/CL822_RESULT.json | 1a6871bab15545a59b98d597cf526e5d70e45ff9f139e45c86d51e01c019b802
C09 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/records/FIRST_DISPOSITION.json | 4a5c3fc255b79f6417f2df0fe9fc4e6f5a54065839ed40b72ae5b4c5e30b178e
C10 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/small_run_records/F2.stderr.txt | 168ed7e6ba4df24238bf70a804fd5985656bb95759c16a99f902780c9632edf1
C11 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_tables/plan_receipt.txt | f549a8ebfaa87a7642309fed6d4b523ec87d4f7dc891efcb1e699db43710d216
C12 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_tables/stdout.txt | 4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57
C13 | sha | cl286_noise_controls_execution/amendment04_revision10_candidate/reconcile_local.txt | 1ca9a1207b2fa15dcc78d9cd0f6655245ac7f3af932abfc4d014a96b4bb99a41
C14 | sha | cl286_noise_controls_execution/amendment04_revision10_candidate/HQ_CALL_SCAN.json | 61afe89824afafe7f07f1d61d28bfa4f74558bc9012010977c1c93c7b480b5cf
C15 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_checks/records/MATRIX_TOOL_CALLS.json | 9a8c4decc3486df86bd09f7e47ddbe72035c2b8621f37f5230a6c5dbd1239e77
C16 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/records/REMOTE_WRAPPER_DESTRUCTIVE_SCAN.json | a5974f205e50c0c05d50c196bc262be1b807c5153d8bf0782733b8134ba0fa2d
C17 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_tables/scope.json | a8cda38de5095eccb732949939f2ce4a4ddab83e0837bb0fc7839a4ec2e82bd5
C18 | sha | cl286_noise_controls_execution/amendment04_revision10_cl822_small/ACCEPTANCE.md | 0fb1d4b78e9c3da8e3a8f3e6ff8522f7bb6866302233591dc6494d59e12b29a1
```
