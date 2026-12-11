# CL807 seed 20261008: read-only MTR end check before the 08 start (acceptance plan)

**Tier 1.** This step is read-only on 142. If it goes wrong:
- 08 could start on an end-aware preflight that was never seen to skip on the real end record;
- or the check could disturb 142.

The step guards against both. It writes nothing on 142, does not read the 07 production folders, and runs only after the end record exists.

**Action:** none; this plan records the checks.

**Written:** 2026-12-07 21:44 (clock read 21:43:32), session 「CL462 接续」 (executor).

**Basis:**
- the owner's choice and order [C01];
- the end-aware start script [C02], under the launch plan [C03];
- the 08 MTR binding [C04].

## Scope

**In scope:**
- PC checks of three scripts:
  - a poll that stats the end record and reads /proc;
  - the one-time check;
  - a local watch that runs them.
- Polls through ssh142, at least 15 minutes apart, until `run_end_record.json` of run bb2dada5 exists.
- 60 s later, one run of the check.
- The outputs, saved in records/.

**Not in scope:** anything that writes on 142, the 07 production folders, the 08 start itself.

## 0 Run order

1. **V1** `verify_s08_mtr_end_check_local.py` [C08] runs in the session scratchpad. It checks:
   - `bash -n` on the three scripts;
   - that the check's three working lines equal lines 44, 45 and 51 of the end-aware script;
   - the poll's end path, pid and ticks against the binding;
   - the watch's two extraction lines on sample poll outputs, including a reused pid.
2. **W1** `watch_s08_mtr_end_r1.sh` [C07] runs in a local background shell, starting at poll 01 now.
   - Each poll runs `poll_s08_mtr_end_142.sh` [C06] into `CL807_S08_MTR_END_POLL_NN_RAW.txt`.
   - When a poll shows the end record present, the watch waits 60 s and runs `check_s08_mtr_end_142.sh` [C05] once into `CL807_S08_MTR_END_CHECK_RAW.txt`.
3. **R1** The result goes into the 08 launch run log. The 08 start (launch plan L1) waits for a PASS here.

## 1 Property rows

| Row | Property | Check | Pass / must fail |
| --- | --- | --- | --- |
| M1 | The check runs the end-aware preflight MTR line itself, under the preflight's interpreter flags | V1 compares the lines byte for byte. The check script uses `/usr/bin/python3 -I -S -B` and runs `sha256sum -c` on the module, the binding and the approved release | equal / any difference stops V1 |
| M2 | With the real end record, `unless_ended` returns it and identity_checked is false | the check prints `CL807_S08_PREFLIGHT_MTR`, then `CL807_S08_MTR_END_CHECK` with result PASS. PASS also needs a terminal state in END_STATES and a path equal to the module's `end_record_path` | PASS / FAIL: report, no 08 start, no retry without the owner |
| M3 | Nothing is written on 142 | the check compares the s08 folder listing before and after in shell variables and prints `S08_FOLDER_LISTING_UNCHANGED`. The 08 destination must still be absent. The poll only stats the record and reads `/proc` | unchanged, absent / changed: report |
| M4 | 07 production is not touched | no script names a 07 production path; V1 and the diffs show the paths | as written |
| M5 | The check runs only after the record exists | the watch runs the check only on "MTR_END_RECORD present", and only once (exclusive output name) | as written |
| M6 | A crash is not mistaken for an end | a poll showing pid 632320 gone, or reused by another process, with no end record makes the watch exit 5 without running the check | exit 5: report to the owner |

## 2 Coverage boundary

- The check runs the preflight line on the real end record. The rest of the preflight is not run: MIG admission, the reserve check, the destination check and the no-other-parent scan.
- If the MTR process exits between polls, there are up to about 15 minutes between its end and the check.

```claims
C01 | sha | cl807_wayformer_noise_production/records/OWNER_CHOICE_S08_START_SCRIPT_20261207_2142.txt | 60b8bd38ab50c7b4612d731fc5c4442e48bae61c1824a2813e2aa4bbf9d90ddf
C02 | sha | cl807_wayformer_noise_production/records/start_s08_production_r1_endaware_142.sh | 29fa404d329d8515047e59ee42d42bb3b4b368e1f1c3e100d8a3869ffb2fb766
C03 | sha | cl807_wayformer_noise_production/ACCEPTANCE_PLAN_CL807_S08_PRODUCTION_LAUNCH_r1.md | 3c52a00049b4a5204b4fce34ace84c71d7589a891e60b83030d42ce7cca01167
C04 | sha | cl807_wayformer_noise_production/records/s08_production_prep_r1/MTR_WATCH_BINDING_S08_RECORD_r1.json | 9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788
C05 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/check_s08_mtr_end_142.sh | 288a96234673a4b09bc8ac05b3e08a438f2e3b43fe5c7ab81ed2e1645fac07e4
C06 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/poll_s08_mtr_end_142.sh | fb2c85228d1215fbb1328f7269379092768b4c3d26c216c5980ea2f63b28597d
C07 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/watch_s08_mtr_end_r1.sh | 36a323728038b1737f8b0f2f5b94d7aa20ce866eb3d37313833751b22c720ced
C08 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/verify_s08_mtr_end_check_local.py | 3986d9395e1fbdba78729d712116b8ef3d3885813b15c0211c4bc84f99f510aa
```
