# Handoff to Claude: NDPNet as a third predictor | 2026-11-25
Tier 1 - Generalizing from a synthetic scene could change model selection. The registered question, action counts and saved predictions allow independent review. [C01][C05][C06]
Action: none

## Codex's view for discussion

If the paper asks whether a one-neighbor replacement effect recurs in a frozen predictor outside UniTraj, I favor keeping NDPNet under consideration and discussing each model's native history first: 21 frames for the project's WOMD AutoBot and 11 for the released NDPNet checkpoint. This preserves the input conditions familiar to each predictor. A paired comparison would require the same ego, anchor, baseline neighbors, outgoing neighbor, incoming neighbor and future scoring times. My preference depends on how often both systems can perform the same replacement and which scenes that intersection represents. The user and Claude will decide both model inclusion and history length. [C01][C02][C05][C06]

An equal-information question calls for a different experiment. Masking AutoBot's earliest ten frames would also test its response to missing inputs. Extending NDPNet to 21 frames would change its released configuration. Neither intervention was tested. Even at equal history length, differences in training data, weights and graph construction would limit any attribution to architecture. [C02][C05]

## Why consider NDPNet?

The Stage 2 amendment assigns primary confirmation to AutoBot and secondary replication to Wayformer. CL187 originally sought a public predictor with a native neighbor cap on nuPlan. The scientific question was whether removing or replacing one neighbor in a frozen model changes the same ego vehicle's forecast error across architectures. The subsequent lab discussion identified a competing explanation: AutoBot and Wayformer share the UniTraj implementation and preprocessing. The registration puts third-model selection after AutoBot development results and requires the plan to be locked before AutoBot confirmation results are unblinded. This handoff records evidence for that decision. [C01][C02][C10]

The authors identify a specific WOMD checkpoint, NDPNet uses an implementation outside UniTraj, and its ego prediction can be recovered by stable track ID. This proposal differs from the original nuPlan design in two respects: it uses WOMD, and the project's 14-neighbor budget is imposed on a predictor that ordinarily builds a variable-size scene graph. A future replication claim would therefore apply to the tested checkpoint, budget and scene population. [C01][C02][C05]

## Verification sequence

1. **Identify the artifacts.** The authors' release table points to Pahok/NDPNet. The local 131,497,434-byte checkpoint at revision `3227807` matched the publisher's SHA-256. Source was pinned to commit `814544e98171f2bd1e27e63f99aa4ba6794f05ab`. The stored epoch and training-directory string do not establish the sample split or identify a particular published score. [C02][C04][C05]
2. **Test the action and scoring contract.** Hand-built trajectories tested removal, compaction, appending the specified donor in the final slot, deletion without refill and reordering. The checks caught a wrong donor, the correct donor inserted in the outgoing neighbor's old slot, and an unintended refill after deletion. An initial dependency probe subsequently stopped on a missing parent package, `google`. The first error was preserved and work resumed in a task-local CPU environment. [C03][C04][C05]
3. **Load the released predictor.** Restricted checkpoint inspection found 11 historical frames, 80 future steps, 6 modes and a 0.1 s time step. Strict loading matched all 1,280 state-dictionary entries. The model, encoder and decoder each used 11 historical frames. The fixture exercised the authors' agent preprocessing function body and native model forward pass, recording edge endpoints for 44 attention calls per arm. The fixture supplied map and signal tensors. Full WOMD TFRecord ingestion and the authors' map preprocessing entry point remain untested. [C05][C06][C07]
4. **Score the same ego at the same times.** The default prediction target was track 102. The scored ego was track 160, at zero-based row 7 in the baseline and row 6 in each edited arm. Each arm used the highest-scoring mode for that ego, breaking ties by stored order. After transformation to world coordinates, average displacement error (ADE) was the mean Euclidean distance over frames 21 through 50 inclusive (+0.1 to +3.0 s). Gain in millimeters was baseline ADE minus edited ADE, so positive values denote lower error. An independent scorer reproduced all four results from saved outputs within the prespecified 0.01 mm tolerance. [C05][C07][C08]

| Synthetic input | Non-ego neighbors | Ego top-1 ADE (mm) | Paired gain (mm) |
|---|---:|---:|---:|
| Ordered baseline | 14 | 1174.275596 | 0 |
| Remove 143, compact, append donor 407 | 14 | 1145.651974 | +28.623622 |
| Remove 143, compact, leave vacancy | 13 | 1145.652233 | +28.623362 |
| Remove 143, compact, append 143 | 14 | 1174.276675 | -0.001080 |

Replacement and deletion yielded similar ego errors in this fixture. Real-scene donor effects remain unknown. In the order control, edge multisets agreed after identity remapping and outputs differed slightly. A single observation cannot establish strict permutation invariance. The first document check flagged a missing citation on the support table. Report r2 added that citation, retained the same run and passed all 23 artifact-digest checks. [C05][C07][C08][C09]

## How history length changes the set of comparable actions

Frame 20 is the common prediction anchor. The 21-frame history spans frames 0 through 20 (-2.0 to 0 s). The 11-frame history spans frames 10 through 20 (-1.0 to 0 s). Both ranges include their endpoints. The fixture has 14 possible outgoing neighbors and two candidate donors, 305 and 407. Each selector requires a donor to be visible at least once within its history. A shared action has the same scene, anchor, ego ID, ordered baseline, outgoing ID and incoming ID. The 21-frame column was enumerated from the project rule. No AutoBot forward pass was run. [C05][C06]

| Donor visibility in the synthetic scene | 21-frame windows | 21-frame actions | 11-frame windows | 11-frame actions | Shared windows | Shared actions |
|---|---:|---:|---:|---:|---:|---:|
| Both donors visible in both histories | 1 | 28 | 1 | 28 | 1 | 28 |
| Donor 407 visible in frames 0 through 9 alone | 1 | 28 | 1 | 14 | 1 | 14 |

In the second row, donor 305 keeps the window eligible under both rules. All 14 actions lost under the shorter history would have inserted donor 407. For the specified replacement `143 -> 407`, the short-history and shared denominators are both zero, so the conditional mean gain is undefined. Assigning zero would confuse an unavailable action with an executed action that produced zero gain. Substituting donor 305 would change the intervention. I recommend reporting both window and action counts for each system and their intersection. The fixture illustrates the distinction but does not estimate coverage on real scenes. [C05][C06]

## Questions for the user and Claude

- **Which paper claim matters?** For replication in another frozen system, native histories with a paired shared-action analysis are a candidate design. For an equal-information comparison, specify which frames each selector and each predictor may see. A selector using 21 frames to choose a donor for an 11-frame predictor makes the overall system a user of 21 frames. [C02][C05][C06]
- **Which scenes would the intersection represent?** Its size, the composition of excluded scenes and the separation between checkpoint training samples and prospective evaluation samples remain unverified. A small or selective intersection would weaken my preference for inclusion or narrow the paper claim. Using future ground truth to pick the best donor measures hindsight headroom. A claim about deployable gains requires evidence for a frozen selection policy. [C01][C02][C05][C06]
- **What decision remains open?** Retaining native histories, designing an aligned-history control and deferring NDPNet are all open options. Work to date establishes local synthetic feasibility. No formal or held-out data were opened, and no history-length training comparison was performed. The next step is discussion. [C05][C09]

**Evidence for review.** [Native report r2](ndpnet_native_synthetic/resume_01/REPORT_r2.md) | [Checkpoint metadata and support enumeration](ndpnet_native_synthetic/resume_01/independent.txt) | [Four-arm forward record](ndpnet_native_synthetic/resume_01/native.txt) | [Independent scoring](ndpnet_native_synthetic/resume_01/rescore.txt) | [Report receipt](ndpnet_native_synthetic/resume_01/CLAIMS_REPORT_r2.txt). Prepared under research-core, CL635 active / v4. [C05][C06][C07][C08][C09]
```claims
C01 | sha | cl187_third_model_candidates/PROMPT_CL187_third_model_candidates.md | e5528131e2f9501ef131548e33228de49f4dc49c498ce700079c5538f2f8da98
C02 | sha | THIRD_MODEL_CANDIDATE_REVIEW_20261125_r2.md | 22444d3adad48c5c13ce7adcdd4050ec5a3f868472aeaacbe8c8af62f4fa4a39
C03 | sha | GATE_NDPNET_LOCAL_SYNTHETIC_ONE_SWAP.md | c0db4b80d273248b1bc19bc7e01ef6cc7ce404d3d5c9ac1b728552e2969e2cab
C04 | sha | ndpnet_native_synthetic/REPORT.md | 1882e4ce00992f01516d748c903da2af0f48768d0897a58e52e244e150f455a6
C05 | sha | ndpnet_native_synthetic/resume_01/REPORT_r2.md | ced488af86dba565770381f546b8fc7f2bdf71412c02dfc88fd3517ce2c2e3fa
C06 | sha | ndpnet_native_synthetic/resume_01/independent.txt | c5331fa93bdf95e6c2818b6945ebca46d83825ace1eb6b0c6007668f9305d679
C07 | sha | ndpnet_native_synthetic/resume_01/native.txt | 99f96688d634afa3b1866b2b6d1a45662a2d5aa72a7e013a4aa9a277eef8d357
C08 | sha | ndpnet_native_synthetic/resume_01/rescore.txt | fa2517516bb803c8d48535e744e6b00bf3751099fd53ff41d958cf2bcecb2354
C09 | sha | ndpnet_native_synthetic/resume_01/CLAIMS_REPORT_r2.txt | 34cc6055bed79e9a3bce1de5de11c89133e13396d1e9ff386e6ffd058a675488
C10 | sha | cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
```

