# CL1268 | NDPNet per-seed receipt correction [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:42 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## Correction of the existing PC review inputs [N01]

The owner requests a per-seed correction to line 64 and reissue of the NDPNet review input [C01][C02][C03]. Preserve the original bytes and original refusal records. Work in the new cl1268_fix directory with the same output basenames. Change readback_sha to the SHA of each seed's own A1–A5 receipt and refresh identifiers derived from it [C01][C02][C04][C05][C08][C09][C10][N01]. If the sole receipt is combined, export the exact seed block from BEGIN through SEED_EXIT inclusive of its original newlines, recording byte range, line span, parent hash and extracted hash. Name this a seed excerpt and distinguish it from any upstream producer readback [C10][N01]. Bind to the original seed, checkpoint, inputs and order. Report exactly which fields changed [C01][C02][C03][N01]. Preserve DenseTNT and all scientific settings [C01][C02][C03][C13][N01].

In your return identify any written rationale for the sign distribution in P0 versus the earlier uniform distribution, and whether the lateral z driving P2 longitudinal direction is intentional. Distinguish code, contemporaneous text and recollection. Mark absent evidence explicitly [C01][C06][C07][C11][C12][N01]. This supersedes unfinished work under the previous dispatch [C01][C14]. No server, study inputs, evaluation, calibration, operation tickets or additional tests [C01][N01].

Use research-core and research-analysis. The owner's latest message supersedes earlier unexecuted instructions. Any checker refusal, safety interception or scientific mismatch stops that step immediately. Preserve and report it. No encoding change, splitting, alternate route, retries past a refusal, edits to prior evidence, unrelated tests or deletion. Return the report and adjacent PASS receipt with paths and SHA256 together to 科研（9）. No direct upload [C01][C91][C92][N01].

```access
READ | pc | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt
READ | pc | T5\cl1268_k6_calibration_and_corrections
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\run03_DenseTNT\DenseTNT.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt
READ | pc | T5\cl1262_k6_threshold_provenance
READ | pc | T5\cl1257_womd_first_read_inputs
WRITE | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\*
```

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\review_inputs.py | d5425ad8b3ff12673f53eb706bb0d5ce96c3db75408fc9c5de3240643fd8890d
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\NDPNet_E9_REVIEW.json | 59c2c623672813821629b598a6f37b75b2f764a9a90b7a0c19b796b727bc753a
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_REPORT_CL1257_r3.txt | e0228612fd5950ae98fbb554e66ed69fb6143dcb979545783a4f8ac1394b394f
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\inventory_r2.tsv | c24b7548e709fb9fbee776de21c19178d992fff368625c1148c69f76fe8b49ed
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\start.sh | 50d5c4616ead7a96c75072e1d3ce131ccffe0c1b626ccc94954b0e2ea266904a
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C11 | sha | T5\cl1262_k6_threshold_provenance\REVIEW_CL1262_K6_THRESHOLDS.md | 84e69517ee229cd7df3e5a1efdb79792c2cc0b64569105c04992492ee5b58825
C12 | sha | T5\cl1262_k6_threshold_provenance\CLAIMS_REVIEW_CL1262_K6_THRESHOLDS.txt | e3739e30b80aa65624589dbcbc9b21c280df44b22c8271bf64eec51a0d229c48
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\run03_DenseTNT\DenseTNT.json | 9ca052758b6c10cec012b075377b5ee28adf02043631f5bff51c5df3a942ba19
C14 | sha | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md | bdf1120f0a1ae37e36361fc1df1c5c77eeb59080d11b597201e9bbedf2a0050e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
