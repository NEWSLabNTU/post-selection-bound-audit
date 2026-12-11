# CL834 pre-send review r2 of PACKET_CL834_CL417_PC_FAIL_r2.md — verdict: CLEAN (send)

Written 2026-12-01 by the Claude Code executor session for dispatch A r2 (`DISPATCH_CL834_FABLE_PRESEND_AND_CALL_r2.md`, sha256 9011da1ea16202b4c6cdf0f7eef89e91fce6b7c0dbffb30ed3065e74ea9a12ba).
Packet reviewed: `PACKET_CL834_CL417_PC_FAIL_r2.md`, sha256 56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c.
The r1 review `PRESEND_REVIEW.md` (06db5e41…) is kept unchanged. I read only files the packet's claims block lists, and I have not seen the reviewer's sealed judgement.

**Verdict: CLEAN.** No substantive lean and no missing fact for questions 1–4. The minor items below are recorded only.

The numbers check passes 34 of 34 (script `records\check_packet_cl834_r2.py`, sha256 ad4fcc3b6b0eacb5941ee8e94b0235a3884118bc471edce3b8c84432b2fc8f88, output `records\check_packet_cl834_r2.stdout.txt`). It covers:

- The J table and the new H/Hdel table, with bands rounded outward at 3 d.p.
- The disclosure-text numbers (outward at 2 d.p.).
- Day counts, window means, omit-one ranges, SDs, w_train, simulated shares and the plug-in value.
- The new §1 facts: 139-day pool, 21 + 21 days, the extra date deletions, 97 shared days, sample counts and step counts.
- The CL799 action total and elapsed time.
- Design lines 159 and 188.

## 1 r1 findings: status in r2

| r1 item | r2 | Where |
|---|---|---|
| G1 arm deletions misstated | fixed: union rule and both arms' extra days stated; §2 names the three excluded days, consistent with X 19 / Y 20 | packet lines 9, 18; design:107, 111, 112 |
| G2 H/Hdel omitted | fixed: full table with points and bands, labelled descriptive and not used for the verdict | packet lines 32–39; recompute.stdout:5–6; r5:28 |
| G3 shared-day pool | fixed: 97 of 139 days; B says "up to 97 days" | lines 9, 57 |
| G4 sample/step counts, training-path rival | fixed | lines 9, 21; check_membership_241.py:14, 17; CL799 report:23; r5:20 |
| G5 (h_X − h_Y)/2 | fixed | line 13; design:135 |
| G6 T3 provisional label, combination, pair cost | fixed: wall-clock stated as not in the listed files | line 66; design:159, 188 |
| L1 omission | resolved by G2 | |
| L2 asymmetry | resolved: A now has a cost and a risk; B has both and offers a blocking or non-blocking variant | lines 56–57 |
| L3 draft labelled "for A" | resolved: draft now says "assess it under any option" | line 60 |

## 2 Lean (r2)

No lean of substance. Wording notes, sent as is:

- **n1:** B's cost is quoted for a build "of the size used here, 39 vehicle-days", while B may use up to 97 days. The cost of a larger selection is left for the reader to scale. The text is accurate, but it does not say the cost grows with the day count.
- **n2:** B's risk sentence says "with τ about 3.4 mm". That figure assumes equal block effects, an inference tagged N01, while the sentence reads as a measured value. §5 A and the r1 gate record state the same assumption elsewhere, so this does not favour either option.
- **n3:** Header line 5 tells the respondent that an earlier version was not sent after a pre-send review. This is harmless context, but it is part of the message.

## 3 Missing facts (r2)

None needed for Q1–Q4. Minor notes:

- **m1:** One pair's wall-clock training time is declared absent ("not in the files listed here"), which is honest. The respondent can still answer Q4 qualitatively.
- **m2:** The day SD that a shared-day table (c) would have is unknown before any label. It is not a missing fact; it is what B would measure.

## 4 Scope

Not compared: the scoring outputs behind recompute.stdout (bound by C09, recomputed by the reviewer); the C11/C14 regex claims (commit_gate receipt PASS, and the values are also checked through the estimate lines); the prose claims in §4 (audit descriptions, tagged C08/N01, read in r1 against the gate record lines 16–24).
