# CL436 rehearsal A · r3 local closure

Tier 1 - Correct and review the two local preparation contracts before considering host staging.
Action: none

Prepared by Codex for CL298. The nominated r2 review matched its digest and adjacent PASS receipt. Its two findings matched the predecessor API and fixture evidence [C01][C02][C05][C06][C04]. This preparation overlay preserves the r2 delivery and uses the existing dev34 archive [C02][C03][C11].

## 1. Source inventory before the adapter exists

The extractor now selects a source inventory that accepts the six groups named by the review. It inherits the existing path confinement, unique-leaf and group/digest matching checks. The final release builder still selects the full release inventory by default [C01][C04][C07][C08][C11].

The passing fixture started with 18 original-shaped leaves across those six groups. They were the cache index, stage-0 rows, exception rows and three sets of original ledger headers, indexes, action identities and NPZ shards. The extractor wrote and independently reverified the staged manifest, and the existing generator and checker validated a synthetic adapter with 11 pre-native rows, two cached rows and nine exceptions [C19][C20][C21][C22]. Changing one source leaf's group caused refusal before extraction created an output directory. Swapping only the rows of one staged trajectory array caused the original-payload comparison to refuse [C19][C20]. Supplying only these six groups to the final release inventory still failed its incomplete-inventory guard [C19][C20][C07].

## 2. Refusal bound to its own invocation

The controller now passes root, phase and mode from the launch arguments and PID and exit code from the direct child receipt. The classifier compares the independent arguments with the history and its exit record. A known-empty prior registry result is required for a standalone clean classification. Unknown registry status leaves the otherwise empty invocation uncertain. Confirmed access and occupancy retain their priorities [C01][C09][C10].

The fixture ran the existing reader in local child processes. The valid history and known-empty registry produced a standalone preclaim refusal. Passing the intact valid history with a different controller root and its own empty snapshot produced uncertainty. Keeping the correct root and supplying unknown registry status also produced uncertainty. Changing the recorded step, seed, mode, PID or exit code in separate histories produced the same uncertain result. A known prior claim and a later seed's existing preflight state both retained occupied status [C19][C20][C03].

## 3. Fixture setup and preserved evidence

The initial invocation passed the controller fixture. It stopped in the setup for the source fixture when NumPy tried to write the first fabricated shard into a directory the fixture had not created. The extractor, inventory guard and adapter had yet to run. The exact-path diagnostic confirmed that the fabricated shard's parent was missing [C12][C13][C14][C15][C16].

The CL635 tooling correction added directory creation to the fixture setup and selected a fresh fixture output directory. The checker logic, comparison scope, expected values and three deliverable code files were retained [C17][C18]. The plan recorded the revised fixture digest before the single repeat. Both tests then passed [C17][C18][C19][C20].

## 4. Classified premises and read boundary

| Role | Named record | Dependency |
| --- | --- | --- |
| Premise | r2 review, adjacent receipt and predecessor correction report | Governs the two closure items and the local boundary [C01][C02]. |
| Premise | Original release builder, r2 S0 extractor and controller | Establishes the predecessor behavior used for the Section 1 and 2 delta [C04][C05][C06]. |
| Premise | r3 extractor, inventory and controller, existing dev34 archive | Binds the reader and the new local behavior in Sections 1 and 2 [C08][C07][C09][C03]. |
| Premise | Both pre-run plans, first output, exact-path diagnosis, revised fixture and repeat output | Supports Sections 1–3 and the one local tooling correction [C12][C18][C14][C16][C19][C20]. |
| Context | r2 serial design and accepted resource and coverage evidence, referenced by the governing review | Continues under the previous scope. The r3 binding notes address staging order and invocation arguments [C01][C10]. |
| Tooling | Codex operation scanner, recorded r3 source span and local diff producer | Shows the visible input scan and preparation delta [C24][C23][C25][C11]. |

The operation scan covers the r3 intake through the repeat invocation in the original Codex record. It identified 17 tool input records, 17 shell call sites and eight patch sites, with no candidate command token hits in that slice [C23][C24]. Its path hints and token counts do not trace expanded variables or transitive file opens. The end-of-turn delivery and gate operations follow that slice and use the named local artifacts in this report.

Records absent at the local stop are actual original-ledger extraction receipts, a bound host launcher and registry, and Linux or A result products. The host operator and release reviewer own those under separate authorization [C01][C10]. This revision performed local fabricated checks. It issued no 241 command, actual-scale extraction, A invocation, formal access or shared-log operation [C01][C23].

## 5. Local repeat and review artifacts

```powershell
$old = (Resolve-Path 'cl436_womd_reader_implementation/s12/records/cl875_a_prep').Path
$env:PYTHONPATH = "$old;$old/candidate/dev34"
python -B 'cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/closure_fixtures_r2.py'
```

The revised fixture claims its own output directory exclusively. The main diff compares the r3 overlay with the original release builder and r2 extractor and controller. The fixture-only diff records the two local setup changes [C19][C17][C11]. The later fixed caller must bind actual registry evidence and child launch arguments as described in the r3 notes before a host release [C10][C01].

```claims
C01 | sha | cl871_handoff_autobot_womd_access_review/GATE_A_LOCAL_CORRECTION_R2.md | 8b98c8f13c610f682e94a3c3ce2b68da074a1b7323192ee421402395fe36614d
C02 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/DELIVERY_CL436_A_LOCAL_CORRECTION_r2.md | 6c949a9963c71c91df6e49afd74b6c528b2f2bca556d3f55e6c3d3cc8119bf3b
C03 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C04 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/build_a_release.py | 2f4631a0c52a1b12f71783e642d8ae9ed4dedd3337db76437f1a2dcc417f1b52
C05 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/extract_a_s0.py | b4453a50bddc3fdc589df82af6c588e29e0ee8341b3680b4efba4c963f999365
C06 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/a_control.py | 8b8bf18a418d51b227f28dfaf732829f702988163c9c3dfb270bfd085f2c3616
C07 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/build_a_release.py | ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f
C08 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/extract_a_s0.py | e5602c49074d9fecf103eb64882733f623d3f4876ed4d9839dae12595aebebaf
C09 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C10 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/A_SERIAL_BINDING_NOTES_r3.md | 6a2461ce81d3ca13771034766587f9ec1fe73fd254c64cffc4898012b3ed6ae0
C11 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/A_LOCAL_PREPARATION_r3.diff | d1716e28296b2f9fbb7fde01e171a00721a96c9d7d30f3dbf4610d403cf63015
C12 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/ACCEPTANCE_PLAN.md | a38c49f12cbe4c60ca7069875c006ed31c251fd6298e29f9d78cfc00b674a685
C13 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/closure_fixtures.py | 38ec4fb1b58620f83efa5f8ca0f6611bbe84af0e653021504ba9626d645c9ead
C14 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/FIXTURE_RUN_01.txt | e9ba71602b30eaab14f8631048c64a38dd4ecf2aaffa892091f851c41eaa3764
C15 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/fixture_path_diagnostic.py | 0317eac2bb07653bac895b2a82f554c2f29be22197addcc97e63423e6a398587
C16 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/FIXTURE_PATH_DIAGNOSTIC.txt | ef5ab303474218fdb71941b40d653056bb10a6c209e2bbec8a5a8b79e82cb359
C17 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/FIXTURE_SETUP_r2.diff | a0970594be697b468ef925f066e99fadfc60f9cd5999461999f0abbfbc721674
C18 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/ACCEPTANCE_PLAN_FIXTURE_SETUP_r2.md | 9270b5744902ac5187c1d6796c267b37904028faa3b2c85395cf01aea48c4a0a
C19 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/closure_fixtures_r2.py | a8d8f11932a998dd1ad555d8c32758aff52b2c51827918f96894f380154772a5
C20 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/FIXTURE_RUN_02.txt | e4b0ef212db22f784240db365d6e8ceff81019fa88cde10ab6ac0fc45e949f30
C21 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/fixture_02/test_source_inventory_before_adapter/stage/EXTRACTION_RECEIPT.json | 0f2941ddaf9d2e5ce0d2748a3624a53c3bdbc0f25fee7c47a2712338759d7292
C22 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/fixture_02/test_source_inventory_before_adapter/stage/stage.json | ba797869de97bea9ef7aa0afcaab3ed638b64780b19350481c0c26f60f43af14
C23 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/R3_OPERATION_SCAN.jsonl | 708b98f379476856a396033e34adc07cedafab90da7ce6363e6140b4fc949bdf
C24 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/scan_prior_codex_turn.py | 3fdf07ab6e2026405f4c1028aff8827f41dafee019a9045737be606c9e2cbae5
C25 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/make_r3_diff.py | 01ceb60483213ddd08d5851f92530c2559b626490b6675d175a3052a58f06361
```

