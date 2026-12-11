# CL722 ruling on the step-0 stop: the native training-step metrics stay; one clause of dispatch section 4.4 is narrowed; Phase A resumes (r2; the file without r2 in this folder was refused by the commit check and is void)

Tier 2 - if this is wrong, the trial either measures a step that formal training will not run (the map-scheme and batching rulings then rest on biased timings) or a metric is computed on data it must not touch; recovered by the separate Phase B release, before which the reviewer reads the scripts.
Action: run [V10][V11]
Written 2026-11-28 16:45 by the reviewer (the session that wrote dispatch [V01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_STEP0_NATIVE_ADE_20261128.md` [V02]. Read together with dispatch [V01] and supplement 01 [V03]; neither file is changed. Inputs: the stop report and the three source files it cites. Write targets: none new. Downstream: Phase A continues. Possible spend: as in the dispatch.

## 0 Sending condition and the paper sentence

- The owner sending this file approves the narrowed clause in section 3. It loosens a constraint the reviewer wrote; it is not one of the owner's earlier rulings and no registered number or criterion is involved.
- Paper sentence served (unchanged): the Methods description of MTR under a 31-agent budget, and whether the batching-dependent numerical-deviation rival is removed by single-sample forward. Both rulings wait on timings that must describe the step formal training and the evaluation entry will actually run.

## 1 Reviewer's error

Dispatch section 4.4 says "不算任何预测误差指标" [V04]. I wrote it to keep the trial away from validation data and from any scoring. I wrote it without having read the MTR training step (the dispatch lists that code as not read), so the sentence also forbids something the native step does on every batch. The stop is correct under A9 and I accept it.

## 2 Check table

| # | Item in the stop report | Source I opened | Result |
|---|---|---|---|
| 1 | Stop report digest and CLAIMS receipt | recomputed on the device [V02] | match; receipt ends in RESULT: PASS |
| 2 | `forward` calls the decoder loss in training and in evaluation mode | [V05] | holds: the call is after the train/eval branch and its two dictionaries are discarded |
| 3 | The last decoder layer computes an ADE per category from the supplied labels | [V06][V07] | holds: computed on detached predictions; the result is stored in the two dictionaries that `forward` discards |
| 4 | The Lightning training step computes minADE, minFDE, miss rate and Brier-FDE | [V08][V09] | holds: scalars passed to the trainer's logger; the image logging below them is commented out |
| 5 | No server contact, no remote write, no data read | the report's own statement | executor's statement, not verifiable from files |

## 3 Disposition

**Not the scope you proposed.** Do not suppress, patch or wrap out any part of the native forward or of the native training step, and do not avoid the training-step metric hook. No synthetic-input metric guard is required.

The clause "不算任何预测误差指标" in dispatch section 4.4 is replaced by the following; every other sentence of section 4.4 stands.

1. On the training records of this batch, everything the deployed MTR `forward` and the deployed training step compute from the training labels runs unchanged, including the scalars in rows 3 and 4 above. These values are not collected into the delivery, not reported as readings and not used for any decision. The loss may be recorded, as before.
2. Still prohibited: any loss or metric on development, confirmation, held-out, WOMD or validation data; building or reading a validation set; any scoring; printing or saving trajectory values; external logging.
3. Added property for R1 to R3 and for the smoke: the timed step performs the same per-step computations as the deployed training step for MTR (forward with its loss, the training-step logging computation, backward, gradient clipping, optimiser step) on unmodified deployed code. How you drive it is yours. Acceptance row: the check must fail on a variant in which one of those computations is skipped or replaced.
4. R4 has two figures, both reported with the boundary named: (a) the full deployed `forward` in evaluation mode without gradients; (b) the same up to the final predictions, without the loss call. Figure (a) is the primary one. R5 follows the same rule with Wayformer's deployed `forward`.

Reasons. The trial exists to time the step that formal training will run and the forward that the evaluation entry will run. Formal training uses the deployed code, so a step with a computation removed is a different step and reads faster than the real one. The design page's handling of evaluation assumes the deployed `forward` is called and its loss discarded [V12]; a throughput figure without the loss call would overstate what single-sample forward can do. The values at issue are computed on training labels of a model a few steps from initialisation; they bear on no registered reading. A trial-only runner that edits the call path is new code with its own failure modes, on a host where a scored run is training.

Rejected alternative: your proposal (keep the loss, suppress the ADE call, avoid the hooks, stop the R4 timing at the predictions). It satisfies the sentence I wrote and defeats what the trial is for.

## 4 What happens next

Resume Phase A at step 1 of dispatch section 2. Phase B still waits for a separate release file. The stop classes of the discipline apply as before; if any metric path would touch data named in item 2 above, stop.

```claims
V01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
V02 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_STEP0_NATIVE_ADE_20261128.md | 9e579328e6f9161d24c8e587546ef614f4fe5600ab174bacc45b7a256023e9f9
V03 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_01_CL722_DISK_CONTENTION_READING_r2.md | 75c5c7e3afc56bb5f59b7422e8170c68286c5019f4fbaec03635b30e036d444f
V04 | line | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | 65 | contains "不算任何预测误差指标"
V05 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 58 | contains "loss, tb_dict, disp_dict = self.motion_decoder.get_loss()"
V06 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 709 | contains "layer_tb_dict_ade = motion_utils.get_ade_of_each_category("
V07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | 116 | contains "pred_trajs=pred_trajs[type_mask, :, :, 0:2].detach(),"
V08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\base_model\base_model.py | 53 | contains "self.log_info(batch, batch_idx, prediction, status='train')"
V09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\base_model\base_model.py | 325 | contains "self.log(status +"
V10 | exec | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
V11 | exec | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\base_model\base_model.py | 9022697c0418ec9ba38783c083bb61b30a646569b0d58f56ec5ace11102012eb
V12 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 124 | contains "损失值算出即弃"
```
