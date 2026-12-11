# Feasibility review: adding a fourth or fifth WOMD trajectory forecaster to AutoBot, Wayformer and conditional NDPNet

## 1. Decision

- **Fourth model: conditional go for MTR, run in its own author codebase (not the UniTraj port), with a third-party baseline checkpoint.** This is the only checkpoint I found that is publicly hosted, trained on WOMD and not access-controlled. It is not an official MTR release, and the data split behind it is only partly documented.
- **Fifth model: not warranted on current evidence.** I found no public, ungated WOMD-trained checkpoint from a clearly different design family. The credible alternatives would all need retraining, which turns the claim from "public frozen checkpoint" into "our own trained model." Keep three or four models unless you accept that change.
- I did not retrieve any weights or data. Every compatibility statement below is either seen on a public page or explicitly marked as inferred.

## 2. Counting designs and codebases separately

- **Designs.** AutoBot, Wayformer and MTR are three different designs, but they are not independent families. An independent ensemble study notes that the three 

have similar transformer-based encoder and decoder architectures and predict a gaussian mixture model (GMM) probability distribution for each future timestep, but differ in size

.
  - What MTR adds is a different way of generating modes. It 

incorporates spatial intention priors by adopting a small set of learnable motion query pairs

. At test time it uses 

NMS with distance threshold 2.5m to select top 6 predictions from 64 predicted trajectories

.
- **Codebases.** The UniTraj Wayformer is a rewrite. The UniTraj authors state: 

We re-implement the model, as the original code has not been released.

 If your AutoBot and Wayformer both run in UniTraj, you currently have one codebase.
  - Running MTR in its author repository adds a second codebase.
  - Using UniTraj's MTR port would add a design but no new codebase, and I saw no public WOMD checkpoint for it. The UniTraj README only tells users to 

set the ckpt_path to the path of the trained model

.
- **Counting summary.** With MTR you would have 3 designs (4 if NDPNet stays) across 2 codebases. NDPNet's design family and codebase were not reviewed here.

## 3. Short matrix

| Candidate | Design family | Codebase | WOMD checkpoint status | Verdict |
|---|---|---|---|---|
| **MTR baseline**, HF `Student-Xiaoji/LLM-Augmented-MTR-models` | MTR (intention queries + NMS) | Author MTR codebase, as modified in a fork | **Download page seen** (files not retrieved) | **Conditional go (4th model)** |
| LLM-Augmented-MTR checkpoint | MTR plus a language-model context add-on | Same fork | Public, but weights don't match released code | Reject |
| HPTR (zhejz) | Relative-pose polyline transformer | Author repository | WOMD weights withheld; only an AV2 checkpoint | Reject (AV2-only) |
| CAT-K SMART-tiny-CLSFT | Token-based next-step simulation model | NVlabs/catk | Released only by email request | Near miss (gated) |
| SMART | Token-based next-step model | Author repository | WOMD weights withheld | Reject |
| BeTopNet | MTR-style descendant | OpenDriveLab | Paper says "model available"; no checkpoint list seen in the README | Near miss (unverified) |
| MF_aWTA | MTR or Wayformer with a different training loss | UniTraj fork | A release named `model_weights` exists; WOMD content unverified | Wrapper on a shared backbone, not a new design |
| DenseTNT / MultiPath++ reimplementation / MotionCNN / GameFormer | Goal-based / context gating / raster CNN / game-theoretic joint | Each has its own codebase | Code only; no checkpoint seen | Retrain only (most diverse designs) |
| KIT-MRT FutureMotion Wayformer | Wayformer | HPTR-derived (a second Wayformer codebase) | None seen | Cross-check of the Wayformer code only |
| EP-Diffuser | Diffusion model | Continental | Checkpoints exist, but trained on AV2 | Reject (AV2 stand-in) |

## 4. Candidate profiles

### Profile A (fourth model): MTR with the public baseline checkpoint

**Artifact and producer (seen)**
- Download page: https://huggingface.co/Student-Xiaoji/LLM-Augmented-MTR-models
- The model card says: 

Here we provide the baseline model (MTR) and our models' checkpoint.

 It describes 

three types of models based on how much training data they had used

. I saw the 5% and 20% sections; a full-data model was not confirmed.
- The producer is the LLM-Augmented-MTR group (github.com/SEU-zxj/LLM-Augmented-MTR). That repository 

is based on the code from Waymo Open Dataset, MTR

, and its folder tree includes a directory that 

stores WOMD dataset and cluster file for MTR

.

**WOMD link and data split (partly seen)**
- The card reports Waymo metrics by agent type.
- Public issue #7 (github.com/SEU-zxj/LLM-Augmented-MTR/issues/7) reports two problems:
  - It names `checkpoints/20_percent/LLM-Augmented-MTR/checkpoint_epoch_29.pth` and says the checkpoint contains add-on modules that 

do not exist in the current GitHub source code

.
  - It says the training log covers only 5,864 validation scenarios, against 44,097 in the full set, while the 20% config row reads 

`SAMPLE_INTERVAL: train: 5 valid: 1 test: 1`

.
- That issue is about the LLM-augmented checkpoint. Whether the **baseline** checkpoint loads cleanly into the original MTR code is my inference, not something I observed.

**Terms**
- I did not see any license on the model card.
- The original MTR code is Apache-2.0.
- WOMD data is licensed 

for Non-commercial Purposes only

 and requires attribution in any derived model.
- Other authors read the WOMD terms as forbidding the sharing of trained weights. HPTR says 

We cannot share pre-trained models according to the terms of the Waymo Open Motion Dataset.

 **Treat redistribution status as an open compliance question.** I can't determine whether this checkpoint is permitted.

**Inputs relevant to your protocol**
- The paper says MTR predicts for 

each of our interested agents (up to 8) and also predicts a single future trajectory for all other agents (up to 128)

. That means the encoder sees every agent in the scene unless you filter them out **before** preprocessing, which is a hidden-actor risk.
- The MTR-A report says 

We do not use any traffic light data in our model.

 If the base MTR configuration also ignores signals (inferred, not checked), "identical signals" is satisfied trivially, and MTR cannot show any signal-mediated effect.

**From my memory of the repository, not observed in this review — verify each:**
- History: 11 frames (current plus 10 past); future: 80 steps.
- Data functions in `mtr/datasets/waymo/waymo_dataset.py`: `create_agent_data_for_center_objects` and `create_map_data_for_center_objects`.
- Attention uses k-nearest neighbours, so swapping one actor rebuilds the neighbour graph for nearby tokens.
- The 64 intention points come from a cluster `.pkl` file that must match the checkpoint.
- Custom CUDA operations must be compiled. The UniTraj port has the same requirement: users 

make sure to have the compiled knn_cuda.cpython-39-x86_64-linux-gnu.so

.

**Mode ranking**
- Take top-1 as the argmax of the score over all 64 modes.
- If MTR's NMS is greedy and score-sorted (inferred), the top-scoring mode always survives NMS, so top-1 doesn't depend on the NMS step. Test T6 checks this.

**Limits**
- *Engineering:* injecting the ego as a prediction target, filtering actors before preprocessing, the cluster file, compiling the CUDA operations, and converting outputs back to the world frame.
- *Scientific:* trained on a fraction of the data, unofficial weights, one seed, no traffic-signal input, and the same transformer + Gaussian-mixture family as the other two models.

### Profile B: no qualified fifth model; explicit near misses

- **HPTR.** Only the AV2 checkpoint is public: 

The model checkpoint for Argoverse 2 is available at this wandb artifact zhejun/hptr_av2_ckpt/av2_ckpt:v0

. That makes it AV2-only, which is excluded.
- **CAT-K.** Weights are available only on request. The README says 

You can obtain the checkpoints for our WOSAC submission (SMART-tiny-CLSFT) by sending an email

 and 

you must attach a screenshot showing that you are registered and logged into the My Submissions page of the Waymo Open Dataset.

 It is also a simulation-rollout model rather than a scored multi-mode predictor.
- **SMART.** The authors 

will release the model parameters of a medium-sized model not trained on Waymo data.


- **BeTopNet.** The paper says 

Code and model is available

. The README I saw lists the WOMD prediction implementation but no checkpoint list. It is also an MTR-style descendant, so it adds little independence.
- **Best retraining options for design diversity.**
  - DenseTNT (github.com/Tsinghua-MARS-Lab/DenseTNT) is 

an anchor-free model... which performs dense goal probability estimation

.
  - The MultiPath++ reimplementation (github.com/stepankonev/waymo-motion-prediction-challenge-2022-multipath-plus-plus) has public code but no checkpoint seen.
  - These would add the most scientific coverage, but only as models you train yourselves.

## 5. Protocol requirements that apply across models

- **Actor set.** Keep the ego by stable ID plus 14 surrounding tracks. Filter at the raw-scenario level so no model's preprocessing can see extra actors.
- **Swap.** Remove one outgoing track, compact the actor list, then append one eligible incoming observed track at the end.
- **Controls.**
  - Deletion-only: 13 tracks, no refill.
  - Reorder-only: the same 14 tracks, permuted.
- **Reject a run if:** the incoming track's ID doesn't match the donor track, any padding slot is marked valid, or the model input contains an actor ID outside the allowed set.
- **History length (11 vs 21 frames).**
  - The UniTraj models appear to use 21 history frames and 60 future frames; one downstream repository describes 

6 modes of 60 steps each

.
  - At WOMD's standard current frame (index 10), only 11 history frames exist.
  - Either move the shared prediction start to frame ≥20 for all models (MTR would then need its current frame overridden), or accept that the 21-frame models get padded history. In both cases, count a window/swap pair as eligible only if the outgoing track, the incoming track and the ego are fully observed over the longest native history, and the ego has all 30 future steps valid.
- **Scoring.** Convert every model's top-1 prediction to the world xy frame, take steps 1–30 (3 s at 10 Hz), and use the same validity mask and denominator for all models.

## 6. Smallest decisive go/no-go tests (synthetic scenes only)

| Test | Pass criterion | What it rules out |
|---|---|---|
| T0 Strict load | Zero missing or unexpected weight keys | The issue-#7 mismatch problem |
| T1 Repeat | Identical top-1 on repeated runs within tolerance | Nondeterminism in the CUDA k-NN step |
| T2 Reorder-only | Ego top-1 unchanged | Results depending on list order |
| T3 Hidden actor | Adding a raw actor outside the allowed set doesn't change the output | Hidden actors reaching the encoder |
| T4 Deletion-only | Tensor contains exactly 13 valid actors | Automatic slot refill |
| T5 Donor check | Incoming track's tensor history matches its source track by ID | Wrong donor |
| T6 Ego injection and ranking | Ego output is the same whether other targets are included or not; top-1 equals the argmax over all 64 modes | Target-list and NMS artefacts |
| T7 Frame | A constant-velocity ego, rotated and translated, gives a correctly transformed world-frame xy at step 30 | Coordinate-frame or time-origin bugs |
| T8 Signals and history | Changing signal states, or frames older than 11, leaves MTR unchanged | Confirms the native inputs |
| T9 Positive control | Moving a lead actor changes the output | Confirms the model responds to neighbours at all |

**What passing T0–T9 would let you claim:** MTR's swap-induced change in its 3 s top-1 prediction comes from the actor substitution, not from order, hidden actors, refill or frame errors, *for this one subset-trained, unofficial checkpoint*.

**What it would not let you claim:**
- Parity with the published or leaderboard MTR.
- Conclusions about MTR as a design.
- Independence from the other models' shared transformer + Gaussian-mixture family.
- Any traffic-signal effect.

If T0 fails, drop the fourth model and stay at three (or two without NDPNet).

END OF REVIEW