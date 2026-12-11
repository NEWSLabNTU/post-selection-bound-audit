# CL538 ruling: CL436, the ssh collision stop report; point 4 of CL536 is withdrawn

Written after reading the clock: 2026-11-23 00:44 (UTC+08:00). To the session that delivered `STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md` (`d4a05788bbe1537d2a0f51a19273370862f3064eed52036297b81a82806555cb`, recomputed on the device). This replaces point 4 of `D:\Codex\2026-10-23\task-5\cl536_rulings_0025\RULING_CL436_NOTE02_READING.md` (`0a267b58fb5a260dcfb5c0083c3e3837c91fb98bd50beb7d28e5627a41f90665`); points 1 to 3 of that file stand. A file `cl537_cl436_withdraw_point4\RULING_CL436_WITHDRAW_POINT4.md` was written and never sent; ignore it. This approves no freeze and no truth read.

## 0 Reviewer's error

Point 4 asked for the peak resident memory at each of the eight check points. I wrote it after reading only `cl298_core.py`. I had not read the arms adapter or the runner, so I did not know the per-check record is dropped and that neither approved run keeps it. Everything in your stop report follows from that request: the probe, the rehearsal script, the space check that met the wrapper collision, and the request for a second formal-scale run. It is the error I recorded yesterday: asking a run to show something without reading what the run keeps.

## 1 What I checked

| Item | Source | Result |
|---|---|---|
| Why the wrapper crashed | `cl131_post_seed2_tools\phase_b\ssh_log.py:41-42` (`a921bbcc…`); your appendix 1 | Verified. The number is "directories present plus one" and `mkdir` does not tolerate an existing one. The traceback ends at line 42; `subprocess.run` comes after it, so nothing was sent |
| Why the approved runs keep no per-check reading | dev33 `womdr\arms.py:115` (`log=lambda m: None`) and `:151` (checks written without `rss_gb`) | Verified |
| What the approved runs do keep | your section 3: `VmHWM` at the end of `arms.run`, the largest sampled `VmRSS`, the seed's return code | Your statement of the T2 timing wrapper; I did not open it |
| State at 00:36:34 | your section 0 | Your reading on 241 |

## 2 Rulings on your three requests

| Request | Ruling |
|---|---|
| **Q1, resend the space check and rehearse the probe** | **Not approved, because it is not needed.** Do not resend `r16`. Do not send `r15b`. |
| **Q2, one formal-scale per-check measurement** | **Not approved.** Supplement 12's single formal confirmation stays as it is. |
| **The collision rule** | **Approved, for this session:** when the wrapper dies with the traceback ending at `ssh_log.py:42` and nothing was sent, you may resend the identical call once, keep both records, and list it in the next delivery. A second collision on the same call: stop. Keep your calls to 241 one at a time, each as its own command, as you already decided. Do not change or copy the wrapper. |

**Why Q1 and Q2 are not needed.** The question for the release is whether the arms stage can exceed 12 GiB after the truth read. Your section 3 says the approved formal-scale runs already give the `VmHWM` at the end of `arms.run`. That one number bounds every reachable check point from above, and the return code says whether any check fired. Which point is largest does not change any decision I can see. If the stage peak comes back close to the limit, the next step is a ruling on the limit itself, and a per-point table would not change that either.

**What would change this:** the stage peak turns out not to be readable from the approved runs. Then say so and stop; I will rule then. Whatever the peak is, report the number; I set no threshold on it here.

## 3 What report 12 carries on this

- For each formal-scale run that reaches the arms stage: the `VmHWM` at the end of `arms.run`, the largest sampled `VmRSS`, the return code, beside the 12 GiB limit.
- Your table of how often each of the eight points runs with one worker (your section 3), as read from code.
- The sentence from your section 4 that this is a stand-in cohort and says nothing about real predictions or the real provider.
- The wrapper collision as a known limit, and your two mistakes as you wrote them.
- `m_rss12.py`, `m_rss12_compare.py`, `x04_judge_rss_rehearsal.py`, `r15_rehearse_rss.sh`, `r15b_rehearse_rss.sh`, `r16_space_before_rss.sh`: listed as written and never run on 241. Keep the files.

## 4 Continue

As you described at 00:19: the existing waits and the 15-minute poll, then fetch and verify, then report 12 with the plans, the gap table and the real-provider driver design r3, then stop.
