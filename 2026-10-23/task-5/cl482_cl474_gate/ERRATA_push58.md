# Errata for push 58 (written 2026-11-22 11:31, UTC+08:00, clock checked)

## 1. The CL474 timing sentence in README_push58.md is inaccurate

README_push58.md item 5 says that the CL474 dispatch and supplements 01–03 were pushed "all before any of its statistics have been computed". That is not what happened.

- **Readings written first.** The dispatch with its pre-written readings (`PROMPT_CL474_...md`, SHA-256 `929aeb97…`) was written on 2026-11-22 at about 00:27 and recorded in the reviewer's ledger at 00:29. Supplements 01, 02 and 03 followed at about 00:47, 00:50 and 10:35.
- **Two seeds computed before the push.** The approved truth run computed the statistics on the 241 server, one seed after another:
  - seed 20261006, 10:36:20–10:46:06;
  - seed 20261007, 10:46:07–11:09:08;
  - seed 20261008, 11:09:09–11:26:29.

  Push 58 was committed at 11:09:45. So the statistics of the first two seeds already existed on the server when the push was made.
- **No one had seen them.** The results were first delivered at about 11:26, and nobody (the lead, the reviewer or another session) had seen any of them before that.
- **Where the external timestamp stands.** For the readings, push 58 is an external timestamp that comes before the results were reported. It is not a timestamp before the results were computed. The order "readings first, results later" rests on the ledger and the local file times.

## 2. Write-time labels in several of this morning's records were not clock-checked

The reviewer wrote the "written at" times in the following files without checking the clock, against its own working rule. Their modification times on the lead's computer are the reliable record.

| File | Label in the file | File modification time |
|---|---|---|
| `cl478_cl308_wave1_gate/GATE_CL308_WAVE1_FINAL_AND_WAVE2_START.md` (in push 58) | 11:20 | 11:05:59 |
| `cl478_cl308_wave1_gate/PROMPT_CL436_SUPPLEMENT_07.md` (in push 58) | 11:20 | 11:05:29 |
| `cl479_push58/PROMPT_CL479_timestamp_push58.md` | 11:30 | 11:07:09 |
| `cl480_cl447_supplement_09/PROMPT_CL447_SUPPLEMENT_09.md` | 11:40 | 11:13:09 |
| `cl480_cl447_supplement_09/PROMPT_CL447_SUPPLEMENT_10.md` | 11:35 | 11:23:46 |
| `cl481_wayformer_ddp/PROMPT_CL471_SUPPLEMENT_03_ddp_test.md`, `RULINGS_2026-11-22_1120_wayformer_ddp.md` | 11:25 | 11:21:48 |
| `cl477_cl308_wave2/GATE_CL436_SUPPLEMENT_06.md` | 10:45 | 10:41:40 |
| `cl474_.../PROMPT_CL474_SUPPLEMENT_03.md` | 10:37 | 10:34:55 |

No content of these files depends on the mislabelled times.
