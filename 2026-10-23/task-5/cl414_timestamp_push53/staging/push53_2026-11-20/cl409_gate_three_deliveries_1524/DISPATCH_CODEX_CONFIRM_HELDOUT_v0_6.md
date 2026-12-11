# Dispatch: confirmation of the edits in the nuPlan held-out registration v0.6 (to the session that checked v0.5)

Written 2026-11-20 15:30 (UTC+08:00) by the reviewer. Send to the same Codex session that wrote `RESOLUTION_HELDOUT_REGISTRATION_v0_5.md`. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafter applied your five MUST and two SHOULD findings and the lead's rulings of 12:19, 12:42 and 12:54. Confirm the edits. After your confirmation the lead decides on the freeze; the held-out recordings are then read once under this text.

## Rules

As before: an offline document review; no study code run, no server, no restricted data or results. You may read the frozen `stat_inference.py`. Write only your output file. Check each SHA-256 first and stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your resolution check `cl404_gate_exposure_resolution\RESOLUTION_HELDOUT_REGISTRATION_v0_5.md` — `4e847850ce5fb404fdacb96d1dc8f8b1a94a558563316b63293797ac13424e3f`
- The revise dispatch `cl408_gate_exposure_v0_6_heldout_resolution\DISPATCH_CODEX_REVISE_HELDOUT_REGISTRATION_v0_6.md` — `025a1ac526678b7e0c6a039717110f022f2d718049350b88837dacae15a6ea42`
- The rulings: `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` — `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15`; `cl402_gate_womd_v0_13\RULINGS_2026-11-20_1242_two_items.md` — `27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a`; `cl405_rulings_1254\RULINGS_2026-11-20_1254_Q4_Q10_Q11.md` — `1e4c682d551bdaaaa7d33992f8e3e5922276bb5a457b62e517ce77d170f546f3`
- The frozen day-band code `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py` — `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`

In `cl365_draft_heldout_registration_v0_2\out\`:
- `HELDOUT_ROUND2_REGISTRATION_v0_6_DRAFT.md` — `984a0d35c3da2377975a8d626cd366bcd09a6957cdecd078b46bf91ed2984808`
- `HELDOUT_ROUND2_REGISTRATION_v0_5_DRAFT.md` — `9480c45f3110dc32ce0a0234a9d61a5d2e31caf98ac3da820890b5fcd1637977`
- `CHANGES_v0_5_to_v0_6.md` — `b69ef9d6bff488e07d64117a3a85f2034263be8b9308a4b9c8468fb08b5de2a2`
- `BINDINGS_HELDOUT_ROUND2_v0_6.md` — `5c46cd7803baff02736eca410b5b9364c22774fd8d41c797ba0315646c8c8c0e`
- `PENDING_CONFIRMATIONS_v0_6.md` — `a37242094fb5eeeb396264f2b01ebaa389594bc21beffb770a6145f34f3aac18`
- `REPORT_CL408_HELDOUT.md` — `6004d9bfb75ae0c653d3044f1ebe4db2c6e57812df0d8fd0f4483ef87207a20e`

## What to check

1. **Your seven findings.** For each: resolved or not, with the v0.6 line.
2. **Nothing else changed.** Diff v0.5 against v0.6 yourself (the reviewer and the drafter both count 47 blocks). Confirm that every changed line belongs to one of the twelve items of the revise dispatch, and name any that does not.
3. **The call into the frozen code (v0.6 lines 101–107).**
   - Line 101 says that the day-level call for θ1–θ4 and its random stream stay as before. The frozen file offers two paths with different resampling indices: `analyze_family`, which shares one stream across signatures, and a direct `analyze_effect` call without a bundle, which starts a fresh PCG64(20261021) per effect. Does v0.6 identify, by file and line or by a bound call site, which path θ uses? If not, state the smallest wording that does.
   - Line 103 builds a separate catalogue for the new contrasts. Would two careful implementers obtain identical index bundles for every effect? Check in particular: which effects enter the catalogue when N6-1se is undefined or an effect has no rows; whether an effect that is statistically unusable (a missing expected stratum, a stratum with one day) still consumes the stream, as it does in the frozen `analyze_family`; and whether "missing effects take no index" can be read in two ways.
   - Confirm the five strata, B ≡ 1, and the split between integrity errors (lines 107) and statistical unavailability (line 105) against the code.
4. **Q4 and the four cases (lines 111, 113, 115 and section 11.15).**
   - Is the 12:54 ruling stated without change for both families?
   - Line 113 contains "回退标记本身不足以作双带判读". A flagged fallback with a positive maximum component is an available band under line 111. Say whether the sentence can be read as blocking the two-band reading in that case, and give the smallest rewording if it can.
   - The constant-zero example in section 11.15: is every printed element consistent with lines 105, 111 and 115?
5. **The undefined N6-1se, the stop conditions before labels are joined, and the per-system M2 maps** (dispatch items 5, 7 and 8): confirm each against your findings and the 12:19 and 12:42 rulings. The drafter chose, without instruction, a shared D/R table header and a count of 0 for distinct donors and maximum uses when no assignment exists; say whether either choice is unsafe.
6. **Fixed English.** Three fixed sentences changed (the O9 endpoint placeholders, the last sentence of the M2 table note, the O15 single-band sentence) and one is new (the θ zero-width note, line 308). For each, say whether it claims more than the registered procedure supports. Do not polish wording that is already correct.
7. **The three items awaiting the lead** (`PENDING_CONFIRMATIONS_v0_6.md`, first section). Give your recommendation on each in two sentences at most. The lead decides.
8. **Exposure-design references.** Confirm that lines 17, 161, 175 and 193 cite the exposure design by section name with version and SHA-256 left to 7b, and that no held-out rule depends on an exposure rule that neither document states.
9. **New faults**, limited to the changed lines and their immediate consequences.

## Output

Write `D:\Codex\2026-10-23\task-5\cl409_gate_three_deliveries_1524\CONFIRMATION_HELDOUT_REGISTRATION_v0_6.md`, then print it in your reply with its SHA-256. A seven-row table for item 1; one short paragraph or list for each of items 2–9; what you did not check; and a last line: "Ready to freeze: yes", "Ready to freeze after the listed edits: N MUST", or "Not ready: N MUST".
