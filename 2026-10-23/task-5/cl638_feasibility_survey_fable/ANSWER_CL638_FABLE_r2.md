The report and search log are written. No seed identifier resolved to a different paper; four sources were not reachable, and I handled those per item rather than halting the survey.

**Step 0**
- **Receipt:** I could not open it; I took the `RESULT: PASS` and the digest as stated in your message and did not hash anything.
- **Section 2:** nothing in the local files or public sources contradicts it. The slot counts (AutoBot 14, Wayformer 31) are unverified, because the tool would not open UniTraj's config files.
- **Slot mismatch to note:** the Beyond Accuracy data card says its scores use UniTraj's 32-slot, distance-sorted input for all five models, AutoBot included. Their public AutoBot scores are therefore at 31 surrounding slots, not your 14 (https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores).
- **Seed title:** "Right Results, Wrong Reasons" looks like an earlier title of the Beyond Accuracy paper (same five authors). No page states the rename, so that is my inference.

**A. Selection methods**
- Only Snapshot ships code and weights (Apache-2.0, https://github.com/TUMFTM/Snapshot).
- Beyond Accuracy ships AGPLv3 code built on UniTraj for AV2 and WOMD, with no nuPlan support; its checkpoints are announced but not released (https://github.com/beyond-accuracy/beyond-accuracy).
- I found no code for Super Agents, Selective Social-Interaction, ASPILin, CBP or FutureLift, on one search each.
- The Zenodo record is MIT-licensed with files embargoed to 9 October 2027; its public description reports results on NGSIM, inD and rounD only (https://zenodo.org/records/23266553).
- No method defines a swap from beyond the truncation, so a mapping to your two actions has to be designed for each.
- My effort estimates run from 1–3 days (Snapshot's risk rule, attention-rank deletion) to "more" (CBP, FutureLift). Nothing was tested.

**B. Outside predictors**
- **WOMD:** I found no public non-UniTraj checkpoint. Several repositories say they withhold Waymo-trained weights, although Waymo's current terms permit non-commercial publication with a notice (https://waymo.com/open/terms/).
- **Argoverse 2:** QCNet, Forecast-MAE, DeMo and HPTR have checkpoints, but the scored target there is the focal agent, not the ego.
- **nuPlan:** only planners turned up (PlanTF, PLUTO, Diffusion Planner). The released PlanTF checkpoint takes no ego history.
- Most per-model details on agent caps and deletion behaviour are marked unsourced, because code files could not be read.

**C. Precedents**
- **Corrected hindsight indicator:** none in motion forecasting, and no placebo futures in any field. One new case outside motion is a retrieval-source selection study with a cross-fitted oracle and a random-grouping control (§4.7, Table 5: headroom cut 14% to 0.1067; https://doi.org/10.3390/su182110735).
- **Selection versus output correction on the same information:** none found.

**Not reachable**
- The Park et al. full paper (OpenReview returned a browser check), so its gain figures rest on your CL473 report.
- The Zenodo 23266553 files and the sibling record 23137015.
- GitHub file and commit pages, so no last-commit dates for any repository.

The first 27 minutes of the search log were rebuilt from the transcript after the tool container restarted; the order is right, but individual timestamps are missing.

Files are in the output folder:
- REPORT_CL638.md
- SEARCH_LOG_CL638.json