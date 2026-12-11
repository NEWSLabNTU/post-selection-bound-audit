VERDICT: PASS
REVIEWED_REQUEST_SHA256: 26183f62cb33a3fd4fcf2b1462785253f6ac875783b21e3f41e36a66ec1acbf7

## BLOCKING

None. Judged from the supplied files only, the six plans, their request documents, the prepare config and the bindings manifest agree with each other and with the executor, gate and runner shown.

What I checked and found correct:

- **Plan SHAs.** The SHA in each of the six request documents equals the bindings manifest entry and the supplied plan file. The prepare manifest ea3206f2… is the same in the launch request, the launch plan and the bindings manifest.
- **Chain map.** The executor, gate and runner entries in every plan's chain map equal the three supplied files (b39aeaae…, a2f63768…, 616a709e…). Every module the runner injects into the SSH payload has an entry in the chain map.
- **Launch controls.** The config has segment Q1, the six rows in the order o/r × 1001, 1002, 1003, and `max_parallel` 1. Limits are 36,000 s, 8,192 MiB and 46,137,344 bytes; the v6.3 pin is 092461d7… and the expiry is 2026-11-19T17:18:35Z. The launch request states the same rows, order, limits, pin and expiry.
- **Pinned inputs.** The launch plan pins the config at 81b9656c…, which is the supplied file. The four plan-folder files (b99548f5…, 851bea4e…, 4e087d80…, 96ddd879…) are identical in the config, the plan upload and the launch plan.
- **Arithmetic.** 6 × (36,000 + 660) + 14,400 = 234,360 s = 65 h 6 min. The expiry minus 234,935 s is 2026-11-17T00:03:00Z (Taipei 08:03), and the Taipei expiry is 2026-11-20 01:18:35.
- **Bundle.** I counted 56 files. The bundle map in the launch plan equals the upload plan's, and the SHAs shared with the chain map agree. The bundle and plan-folder roots in the launch plan equal the two upload roots.
- **Readbacks.** R1–R3 all target a4_s2e_b99548f5_b1 with plan SHA 5b4fa5c5… and the launch's remote root. The `proc_scope` in each plan equals the request line word for word. Their return cap (67,108,864) is not below the task's (62,914,560).
- **Fail-closed paths in the visible code.**
  - An entry already in the policy is refused.
  - A launch re-checks ledger admission in the executor, at gate init and open, and in the runner.
  - Launches are registered right before the single SSH call, and withdrawn if no call followed.
  - There is one init per entry.
  - A review mismatch refuses before anything is claimed.
- **Scope of the actions.** Nothing in the six actions goes beyond the delegation or the stated amendments. The carry-forward's NB8 and NB9 are met in the launch request: it names chain s2ec, the window, the expiry, the deadline and the 36,000 s limit.
- **Generic checklist.** Loss, metric and ground-truth items do not apply to these actions. Seeds 1001–1003 are in the run ids and D0/V0 are pinned by manifest.

Not visible to me, so not judged: common v26c (cap rule, approval validation, `task_config`), prepare v2c, the task spec, the per-run requests and policies, the E plan, and the approval records.

## NON-BLOCKING

1. **Do not edit the request documents after this review.**
   - Each one says the two review SHAs "are filled in after the per-action review".
   - The executor requires the review record to list the request document's current bytes, so filling them into these files makes it refuse at the review step.
   - That refusal consumes nothing but costs time against the deadline.
   - Put the two SHAs in the per-action approval record.

2. **R1–R3 request documents have no approval summary and no delegation statement.**
   - The requester's description says every request carries both; only the two uploads and the launch do.
   - The readbacks are read-only and their scopes are complete, so this does not stop them.
   - The delegation therefore has to be stated in each readback's approval record.

3. **The launch deadline is tight.**
   - Two uploads and the launch, each with its own probe, VPN record and clock, must finish before 2026-11-17T00:03Z.
   - I could not reproduce the 575 s in `local_hard` from the visible code; the executor's own margin is ceil(round trip) + 330. The gate's window check decides, as the request says.
   - If the deadline is missed, a new expiry means a new config, new plans and a new review.

4. **The v6.3 pin points at a file named `AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md`.** Before the launch, confirm that the user's approval of v6.3 names the bytes 092461d7…. If it names other bytes, stop: that is a "new amendment" case the delegation reserves for the user.

5. **Per-run training output allowance of 46,137,344 bytes at 38,400 updates.**
   - That is about 1,200 bytes per update if the output grows with update count.
   - Nothing here shows the figure was sized for this length.
   - Check one calibration run's training output bytes per update before the launch.
   - An output-cap failure hours into a run would cost the attempt.

6. **Server-side acceptance of these limits is only partly shown.**
   - The carry-forward shows stage v20 `check_batch` accepting 36,000 s requests.
   - It does not say that remote v18 and supervisor v17 were exercised at launch time with a 234,360 s action window.
   - A refusal there would come after the launches are registered in the ledger.
   - If the walk or life2e already ran the launch boot with this window, cite that in the execution record.

7. **Approval record wording under delegation.**
   - The executor hard-codes `vpn_connected_user_confirmed` and `local_awake_user_confirmed` as true.
   - It copies the reply into `user_approval_verbatim`.
   - Under the delegation the user gave none of these live.
   - The record body must say 用户委托代理批准 with the delegation SHA, as the requests promise; the VPN fact rests on the rasdial record.

8. **Three readback slots for a batch of up to 65 hours.** A readback that finds the batch still running uses a slot and returns no per-run result. Keep R1 for an unresolved launch or the expected end.

9. **Time-budget failure behaviour is ambiguous in the summary.**
   - It does not say whether a failure in run 1 stops the remaining five runs or lets them proceed.
   - The delegation leaves a run hitting the time limit to the user.
   - State in the execution record which behaviour supervisor v17 has.

10. **Review independence.**
    - The code review this launch rests on, and this review, are same-family provisional reviews under the user's delegation.
    - Carry that label on the Q1 results until the user or Codex confirms.
    - Several carry-forward closures (work log, p2esupp, W5b) are stated but not shown here.

11. **Cosmetic text in the frozen executor.**
    - The CLI description says "gate and runner v25".
    - The live-input refusal names `CLOCK_GENERIC_V1`, but the code checks `CLOCKS241`.
    - Entry names keep the `a4_s2e_` prefix while chain s2ec generates them; the launch summary says so, which is enough.

REVIEWER_MODEL: Claude (Anthropic); I cannot confirm the identifier claude-fable-5-2 from inside the conversation, so record the serving model from the API response metadata (same-family provisional review)