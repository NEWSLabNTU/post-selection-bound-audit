# Resolution check of consultation packets 25 and 26, v4

## Round 25

| Dispatch item | Status | V4 line | Evidence |
|---|---|---|---|
| 1. Anonymous proposal history | Partly resolved | 70–80, 96–111 | Both proposals retain their search and retest cutoffs, equality rules and reasons. Proposal 1 uses the fraction (R − T)/(1 − T). Proposal 2 compares its small-share cap with ordinary transfer and placebo, uses paired 95% day bands, and gives a wholly negative S band a different interpretation from the frozen rule. The originals support these statements. The two phrases flagged in v3 are gone, and the forecast columns have no proposal key. One new sentence closely follows a different sentence in the first answer. See finding 25.1 below. `response_codex/RESPONSE_ROUND17.md:29–45`, `response_fable52/RESPONSE_ROUND17.md:35–62`, `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93–97`, `GATE_RECORD_AFTER_RESOLUTION_CHECK.md:24–28`. |
| 2. Dated execution status | Resolved | 115 | The four records support the **15:00 (UTC+8), 19 November 2026** cutoff. nuPlan signed its freeze at 14:36 after completing the label-free checks and sealing the positive-amplitude predictions. The first WOMD wave stopped at 14:35:07 during the row-key check, before sealing any predictions. Neither noise-control run had read truth. The paragraph retains the unscored status and describes the first wave in the past tense. A later resumption leaves that dated account true. `REPORT_CL286.md:15–23`, `CODE_FREEZE_CL286.md:3–5`, `REPORT_CL308_WAVE1.md:3,7–19,63`, `RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md:3,23–29,50–62,90–91`. |
| 3. Predictive ranges and resampling bands | Resolved | 96–111 | The new sentences distinguish uncertainty about a future point estimate from uncertainty estimated by resampling the data. The 80% label applies to the two external forecasters. The reviewer’s N1b range still has no specified probability level. The forecast values, scoring populations and 1.3× spread check are intact. `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65–82,86,94`. |
| 9. Verbatim questions and reply instructions | Resolved | 119–126 | Both decision prompts and both standing questions match v2 character for character. The permission to report no missing fact appears in the reply instructions at line 123. The limit remains **900 words**. `PACKET_ROUND25_v2.md:91–98`, `DISPATCH_CODEX_REVISE_REASK_PACKETS_v4.md:43–50`. |

## Round 26

| Dispatch item | Status | V4 line | Evidence |
|---|---|---|---|
| 4. Single-respondent round identifier | Resolved | 152, 156 | Both occurrences are gone. The original request predates CL259 and asked for three-seed point events. The probabilities of 0.65, 0.80 and 0.70 retain their respective targets. `DISPATCH_CODEX_AUDIT_CONSULTATION_PACKETS_R16_R23.md:25`, `PACKET_ROUND16_v1.md:79–82`, `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309–311`. |
| 5. What the P7 respondent claimed | Resolved | 29–36, 152–156 | The answer chose the application gate at 0.5 m/s and used the retained cells’ +13.95 mm sum when assigning 0.80. The original question left the training-fit gate unstated. V4 accurately limits the evidence to the all-speed fit and corrects my earlier use of “measured” for the doubly gated fit. `PACKET_ROUND16_v1.md:56–59,79–82`, `RESPONSE_ROUND16.md:3,13`, `REPORT_CL254.md:22–27,35–43`. |
| 6. Fixed checkpoints | Resolved | 58 | The restored sentence states that scenario resampling holds the trained motion-predictor checkpoints fixed and excludes variation from retraining them. This agrees with the separate account of fixed policy fits and donor selections. `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221,231`. |
| 7. Conditional held-out run | Resolved | 105–109 | The observed control failure belongs to the first round. The earlier second-round draft called for one held-out run of its best development challenger even if none of its designated selectors exceeded Δ on three-seed U. V4 states that provision conditionally. `ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7–10,48–55`, `REPORT_CL231.md:111`. |
| 8. Training inventory, production and embargo | Resolved | 38 | The inventory was complete. Production awaited the third completed checkpoint at the stated cutoff. Once produced, the training-side values must remain sealed until the addendum freezes. The revised wording accurately separates the completed inventory from production and release. `REPORT_CL268_STAGE1.md:3,45–53,185–187`, `SPEC_CL268_v1_1.md:7–16`, `REPORT_CL308_WAVE1.md:103–110`, `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:328,342–343`. |
| 9. Verbatim questions and reply instructions | Resolved | 40–42, 85, 121, 146–148, 164–167 | All four decision prompts and both standing questions match v2 character for character. The new-claim reminder and the original C-eval scope immediately precede Choices 1 and 4. The “none” permission is in the reply instructions. The limit remains **1,200 words**. `PACKET_ROUND26_v2.md:36,69,95,116,126–129`, `GATE_RECORD_AFTER_PRECHECK.md:24`, `GATE_RECORD_AFTER_RESOLUTION_CHECK.md:48–54`. |

## New findings

### Round 25

1. **SHOULD · Proposal 1 wording, line 74.** The first answer explains that scaling by 1 − T “keeps the interpretation consistent across seeds”. Immediately after the same scaling operation, v4 says it gives the cutoffs “the same interpretation across seeds with different T”. Both respondents used this normalization, so the mathematics provides no authorship key. The sentence-level echo is avoidable. Keep the formula and cutoffs. Replace only the second explanatory sentence with “On this scale, matching ordinary transfer gives S = 0 and full retention gives S = 1 wherever S is defined.” This preserves the operational rationale. The revised negative-band explanation at line 78 and the other added sentences contain no comparable echo of either answer. (`response_codex/RESPONSE_ROUND17.md:39–45`, `response_fable52/RESPONSE_ROUND17.md:47–58`, `DISPATCH_CODEX_REVISE_REASK_PACKETS_v4.md:24–27`)

### Round 26

No new finding.

**Full comparison.** No unlisted differences. Round 25 changed only lines 74, 78, 96, 115, 123 and 125. Round 26 changed only the passages now at lines 38, 40–42, 58, 107, 146–148, 152, 156, 164 and 166. The two new standalone reminders account for the four-line increase, including paragraph spacing. The question headings also match v2. (`CHANGES_ROUND25_v3_to_v4.md:5–10`, `CHANGES_ROUND26_v3_to_v4.md:5–12`)

**Cross-packet consistency and attribution.** Both packets use 5,858 as the cached count before future-validity filtering and the same strict 95% upper-bound usability test on the 2,000-row prefix. The 98.75% noise bands and marginal 95% endpoint bands apply to different quantities. Each packet identifies its local use of S and the N arm names. The remaining historical round numbers, 17, 21 and 23, each refer to two respondents. AutoBot names the motion predictor. Neither sendable packet contains a respondent-identifying filename or model-family name. (`PACKET_ROUND25_v4.md:5,15,27,39–49,68–70`, `PACKET_ROUND26_v4.md:7,17,48–58,79–83,140–144,158`, `DISPATCH_CODEX_AUDIT_CONSULTATION_PACKETS_R16_R23.md:26,30,32`)

## What I did not check

The dispatch hash and all 19 specified input hashes matched. I also verified the four status documents against their prior-dispatch hashes. This review covers the v3-to-v4 changes and their consistency in the sendable packets. I did not repeat the full pre-check, establish live run status after the cutoff, run study code, inspect per-window or per-scene files, or read, list or search for WOMD evaluation labels. I did not edit either packet or contact anyone.

Round 25 — No MUST finding  
Round 26 — No MUST finding
