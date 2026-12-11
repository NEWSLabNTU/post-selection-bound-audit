VERDICT: PASS
REVIEWED_REQUEST_SHA256: 2c7e377dcd767a84f142cdbae61573c4ebb9a3ea84c712149a689aadde28875d

Both derivation swaps are correct as written, and BATCH_LIVE3 is internally consistent with the two plans supplied. I ran nothing and recomputed no SHA. The 241 common v24, gate v24, executor, `batch_call_v1`, `a4_action_remote_v7.py`, the three readback plans and the BATCH_LIVE2 spec were not supplied, so anything resting on them is listed as a check rather than confirmed.

## BLOCKING

None.

**Why the upload fix is correct**
- **Root cause matches the code.** Runner v7's `make_payload` reads `HERE / "a4_action_wire_v3.py"` from its own (243) folder, and the old 241 runner called `sync.make_payload` for uploads. The failed envelope fits this: it carries the 241 `remote_root`, the error is the work-root check, and the server interval is 0.135 ms, so it failed at the first check.
- **`upload_payload` is v7's `make_payload` with one change.** Only the wire now comes from the 241 folder. The remote module is still read from v7's folder, and the config, `canonical`, ASCII encoding and `SCRIPT_CAP` check are unchanged.
- **The generated runner matches the derivation.** Both new swaps appear in the supplied `a4_action_runner_v24.py`, and the raw string keeps the `\n` escapes as source text.
- **The rest of the upload path has no other own-folder file read.** `sync.make_config`, `sync.command` and `sync.validate_result` use only module-level names. `sync.command` takes `WORK` from the already-imported wire module, which is the 241 one because common v24 imports it first and asserts `WORK == _site_wire.WORK`.
- **Payload and pins now agree.** The upload plan's `chain_sha256` names the 241 wire (`b1286507…`), and the payload now embeds that same file. The failed attempt embedded the 243 wire (`c793d9f3…`) under a plan that pinned the 241 one.

**Why the bundle entry and spec are consistent**
- The upload plan has entry `a4_dr_bundle2` and root `/home/thsxw/skillformer_obs_boundary_v1/a4_dr_bundle2`. The launch plan's `payload.bundle` has the same entry and root.
- The spec's `chain_sha256` equals both plans' `chain_sha256`. Runner v24 is `bc66c6e4…` (the supplied file), common v24 is `e430375b…`, and the wire is `b1286507…` in the chain, the bundle files and the code inventory.
- `bundle_files` has 43 entries and matches the upload plan's file list.
- The upload and launch limits in the spec equal the limits in the two plans.
- The request record's `first_upload` and `first_launch` SHAs match the labels on the supplied plans.

The generic checklist items on hyperparameters, loss, data split, metrics and seeds do not apply to this change.

## NON-BLOCKING

1. **No evidence the new upload was walked on the current live ledger.** The live policy now holds a `FAILED_NO_RETRY` row `a4_dr_bundle`, which the earlier walks never saw. Two things about that row are untested in what I was given:
   - Its name starts with `a4_dr_` but no longer equals `BUNDLE`. Any code that lists `a4_dr_*` rows and skips only `BUNDLE` would now treat it as a run row.
   - Its root is a string prefix of the new root. A root-overlap test in the v7/v23 `conflict` without a `/` separator would refuse the new entry.
   
   Please rerun the upload stub walk on a copy of the current live policy with the LIVE3 plan and confirm it reaches the runner with one action SSH. If the "7/7" in the addendum already is that walk on that ledger state, say so in the record. A refusal here costs no SSH, only a round.

2. **Check for hard-coded `a4_dr_bundle` outside common v24.** The derivation changes the literal only there. The gate, executor, `batch_call_v1`, `amended_state_v1`, monitor and classifier are byte copies. Search `RERUN_V1_241` for the literal `a4_dr_bundle`; the only code hit should be the `BUNDLE` line.

3. **First real upload on 241 is still the first real run past the work-root check.** I could not read `a4_action_remote_v7.py`, so I rely on the addendum's diagnosis that the wire's `WORK` was the only site-dependent input. If the upload fails after SSH, `a4_dr_bundle2` is consumed and another entry is needed. Two free checks reduce this risk:
   - Read `ATTEMPT1/METHOD.json` of the failed attempt. Its `ssh_argv` should show `HOME=/home/thsxw/skillformer_obs_boundary_v1` and the 241 host, confirming the command side was already on the 241 wire.
   - Add one assertion to `test_site241_v1.py`: build the upload payload and command from the LIVE3 upload plan and assert `/mnt/disk1/thsxw/skillformer_obs_boundary_v1` is absent and the 241 `WORK` is present. Doing the same for launch and readback payloads guards against another inherited own-folder read.

4. **Readback plans not reviewed.** The request record lists three readback SHAs, but the plans were not supplied. They should have been regenerated, since the launch plan changed.

5. **LIVE3 versus LIVE2 not verified.** I could not confirm that the two specs differ only in the code inventory, bundle entry and root, and item-1 artifacts, because LIVE2 was not supplied.

6. **Timing (carried, now tighter after a lost round).** `auth_expires_at` is 2026-11-13T15:42:50Z and a launch is 72,660 s. If the rule is that a full-length launch must end before expiry, item 1's launch must start by about 2026-11-12T19:30Z. I cannot see `validate_approval`, so check the actual rule just before going live. The v5.3 `requested_at_utc` limit of 2026-11-12T16:13:00Z from the previous round still applies if the approval rests on it.

7. **Live slot state (carried).** The addendum says the new entry's slots are fresh. Confirm on the live `BATCH_CALLS` ledger that the LIVE3 upload probe and clock slots are unused before starting.

8. **Cosmetic.** The derivation's module docstring still says the only added logic is `site_rebase` and the clock check; `upload_payload` is now a third addition. The runner v24 docstring has no note of the 241 upload change.