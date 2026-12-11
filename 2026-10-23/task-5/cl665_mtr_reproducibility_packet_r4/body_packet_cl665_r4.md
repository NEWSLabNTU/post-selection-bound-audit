# CL665 consultation packet (r4): reproducibility of MTR training, with a custom CUDA attention operator on the gradient path

Tier 1 - If this packet is incomplete or slanted, the answers cannot be used and one consultation round is lost; recovered by the pre-send review of this file and, failing that, by a new round.
Action: none
Written {{NOW}} by a reviewer session of the project. Recipients: two independent reviewers, one reached through an API call and one through the project owner. Inputs: this file alone; every excerpt and scan in section 8 was produced from the named files by the script [C01] and stored as [C02]. Write target: none, your answer goes in the body of your reply. Downstream: the project owner decides how to proceed with MTR. Possible spend: one model call per reviewer.

## 0 How to answer

- Answer the five questions of section 7, one by one, in the body of your reply. Do not write files and do not call tools. Keep the whole answer to about 1,500 words.
- For every judgement say what it rests on: an excerpt or scan (give its F or M number and the line), general knowledge of PyTorch or CUDA (name the version you assume), or conjecture.
- Close with a list of the facts you needed and did not find here.
- How to read section 8: "L" is the line number in the named file; blank lines are omitted; a gap in the numbering means lines that were not excerpted. Chinese excerpts are verbatim. Every English rendering in sections 1 to 6 is the writer's; where a rendering and an excerpt differ, the excerpt governs. Marks made of the letter C and two digits in square brackets, and the block at the very end of the file, are our internal check marks: they are not part of any source and they ask nothing of you.
- Sections 1 to 6 state facts and unknowns and are meant to contain no recommendation. If a sentence there reads like one, treat it as a fault of the writing and say so.

## 1 The study and where MTR enters

- The paper sentence this work serves, as the reviewer gave it to a survey executor (F04 L9). In English: "Under a fixed budget, the room for gain from choosing objects in hindsight is unreliable, and the mechanism behind it (the sign of a gain is decided by the projection of the displacement on the error direction; the gain of one replacement is approximately additive) holds on five models, two of which have code that does not come from UniTraj." [C03]
- Our practice as the reviewer described it to that executor (F04 L15-18). Each model is trained by us on the same training records with three seeds [C04]. Each model works on a fixed roster: the ego is the prediction target, and the surrounding objects are the K nearest, K being the fixed slot count of that model's pipeline. Three kinds of action act on the roster: delete one object; replace one object by an object from outside the roster; change the order inside the roster. Each action is one more forward pass. The main metric is the Top-1 ADE of the ego over +0.1 s to +3.0 s at 10 Hz [C05], Top-1 being the trajectory to which the model itself gives the highest probability.
- The owner's words on training and on the MTR implementation (F04 L11): we train the models ourselves and do not use public weights; MTR goes through UniTraj.
- Which model is trained on which dataset, in the owner's words (F11 L9): AutoBot, Wayformer and MTR are trained on both nuPlan and WOMD; DenseTNT and NDPNet are for now trained on WOMD, and their nuPlan training is considered later if time allows.
- Epochs and server, in the owner's words (F10 L16), a conditional sentence. In English: "If MTR is trained for just 40 epochs per seed, as Beyond Accuracy does, it can be trained on machine 142 with an A100; if the memory is enough, it might even share a card with the Wayformer training." [C06]
- The MTR configuration in our local clone sets max_epochs to 40 (F12 L41) [C07]. The text extracted from the Beyond Accuracy paper lists MTR with batch 256 and 40 epochs [C08], says all five of its models are trained from scratch within UniTraj, and names a single RTX A6000 (F37 L866-868, L879, L884-885).
- Which checkpoint the readings come from. In the ruling of 2026-10-30 the main checkpoint is the last epoch of the formal main chain (F01 L20). The Wayformer plan row says last epoch (F06 L319). Nothing is registered for MTR.
- Whether MTR gets an exposure-retraining arm of its own is recorded as undecided (F10 L25).

## 2 The owner's ruling of 2026-10-30 on repeatability, and one sentence that paraphrased it

**What the record is.** F01 is the record of the owner's ruling on four executable rules for the implementation of the training entry (F01 L1). He states that these are design rulings for the entry implementation and not authorisation of a GPU trial or of training (F01 L7). Items 1 and 2 are excerpted in full (F01 L8-20). Items 3 and 4, on the sample-identity list and on the checkpoint storage budget, are not excerpted. The record does not name a model. The training-entry module in F03 cites the ruling by line (F03 L4). No ruling specific to MTR is in the files the writer read.

**Item 1, in the writer's English, line by line.**
- F01 L8. Repeatability: he chooses option (a), but does not require re-running two complete 100-epoch trainings for the sake of acceptance [C09]. The options that "(a)" refers to are not reproduced in the record and are not in this packet.
- F01 L9. Strict deterministic mode is adopted and is registered as an explicit deviation. Where a deterministic algorithm is not supported, the run reports an error and stops; it may not be lowered automatically to a warning, and nobody may register an exception by themselves and then continue. Also to be bound: the actual software and hardware versions, precision, random sources, DataLoader and sampler settings, and the process-level environment variables that version needs. A few switches are not a guarantee across environments.
- F01 L10-14. Acceptance uses a small training segment fixed in advance, launched twice independently. The actual sample identities and their order are the same and the initial model state is the same. The step-by-step loss, not rounded by formatting, is the same. At the designated checkpoints the model, optimiser, scheduler and related random states are the same.
- F01 L16. Comparing the epoch-mean loss alone is not acceptable, and the byte SHA of a whole checkpoint file may not be used directly to judge that the numeric state is the same. The test scope and the number of steps are fixed in writing before the run. After a pass the claim is limited to "reproduced within this bound environment and test scope". A separate short resume test checks the resume semantics; a formal training is not used as the trial.
- F01 L17. On "no dependence on the development set": inspection of source and call chain, plus a continuous access record that covers the whole process tree under test or an access-denial mechanism that works. A scan of file references at one moment does not prove zero reads over the whole run; even with strace, the coverage of child processes and what is missing have to be stated.

**Item 2 (F01 L18-20).** The set from which a "development-best" checkpoint is taken is one completed checkpoint for each of epochs 1 to 100 of the complete formal main chain [C10]. After a resume, the checkpoints validly completed before the resume point still belong to the set; when a rollback and rerun leaves several versions of one epoch, one is chosen by a resume main chain written down in advance and the other branches are kept as resume evidence and stay out of the candidate pool (F01 L19). When the 100 epochs are not complete, a checkpoint is missing or the main chain is unclear, a comparison over "all 100" may not be claimed; the main checkpoint remains the last epoch of the formal main chain (F01 L20).

**The reviewer's annotation in the same record (F02).** It is marked there as not the owner's words. It reads the comparison at designated checkpoints as an item-by-item comparison of tensors of the model, optimiser, scheduler and RNG state, without a whole-file SHA; it also spells out the items to be bound, and it contains suggestions of the reviewer that are marked there as awaiting a ruling (F02 L37).

**How our entry code line switches strict mode on (F03 L48-62).** It calls torch.use_deterministic_algorithms(True, warn_only=False), sets the two cuDNN flags, and reads the flags back, raising an error if they were changed.

**The one-sentence paraphrase.** In a dispatch to a survey executor on 2026-11-27 the reviewer wrote (F04 L19), in English: "The training entry has a determinism requirement: two independent launches of the same configuration, checkpoints bit-identical." That sentence is the reviewer's and not the owner's. It differs from F01 in three respects. F01 speaks of a small segment fixed in advance and says two complete trainings are not required. F01 lists what is compared (sample identities and order, initial state, unrounded step losses, the state at designated checkpoints) and excludes the byte SHA of a whole checkpoint file. F01 limits the claim after a pass to the bound environment and test scope. Of the two, F01 is the owner's text. The phrase "bit-identical checkpoints" in question 2 comes from the question as it was set (F10 L28).

**Sample order (F05 L21, L24).** In his ruling of 13:57 the same day the owner states that Lightning may replace the sampler under a distributed strategy, so the final strategy, sampler, shuffle, set_epoch, drop_last and seed have to be checked before the actual order can be described; the numpy seed is set before the dataset is built, and setting a seed once does not replace binding the order of the load calls.

## 3 What a comparison of the checkpoints of two runs has been used for (CL417)

- CL417 is an experiment with two training arms, M_X and M_Y (F07 L1, L9). Arm M_X was run again as v3 under an entry revision that the record describes as adding recording and nothing else and as used by both arms; the earlier run v2 of the same arm is run to its end and kept as an audit (F07 L14).
- The owner's four conditions are F07 L9-12; our gate record dates them 11-23 (F09 L25). Condition 2 in English: the 100 per-epoch checkpoints of v3 and v2 are compared bit by bit, using label-free content [C11]; the paths where a difference is anticipated are written down beforehand (he names the fields that record the run name and the code digest); on any other difference, stop, score neither, and the owner rules; nobody may pick one by themselves.
- How the comparison is defined, in the reviewer's text of the same record (F07 L18-24). It is made with a registered comparison tool, deep_compare, and a registered list VOLATILE_PATHS. Run name, run ID, branch ID, checkpoint name and resume source are in that list and are skipped (F07 L22). Under it the record allows one difference path, `$.cl89_meta.binding_config_sha256` (F07 L24). The comparison is therefore a field-by-field comparison of checkpoint content with exempt paths, and not a comparison of file bytes. The writer has not read the comparison tool.
- Six supplements, S1 to S6, were proposed by the reviewer under a heading that says they await the owner's confirmation (F07 L26, L28-35). The owner confirmed all six (F08 L5).
- Purposes as stated in the record's table. S1 (F07 L30): each checkpoint of v3 is compared with the checkpoint of v2 of the same epoch as soon as it is published; if the recording code changes training, this is found in the first epochs of v3 and not three days later. S2 (F07 L31): no development-set scoring of either arm before the 100-epoch comparison has passed, so that a difference in v3 is not ruled on after the scores of M_Y have been seen. S5 (F07 L34): beyond the checkpoints, all step records and exposure records of v3 and v2 are compared line by line (413,700 lines, label-free) [C12], which places a first divergence at a step where checkpoints place it at an epoch.
- Outcome as recorded in our gate record of 2026-11-27 (F09). On the executor's read-only readout the comparison has passed (F09 L25), and the cumulative comparison covers epochs 1 to 100 (F09 L42) [C13]. The record states that all server state in it is the executor's readout (F09 L9, L40) and that the original comparison files were still on the server when it was written (F09 L41).
- PyTorch recorded in the run record of the M_X v3 run on server 241: 2.11.0+cu128 (F36) [C14].

## 4 Numeric gates written for the evaluation forward of another model (Wayformer plan)

- The Wayformer replication plan excerpted here describes itself as the second freeze-candidate draft, to be frozen once the owner approves its bytes and its SHA-256 is pushed to an external timestamp repository (F06 L3). Whether that has happened since was not checked by the writer.
- The table in its section 3 (F06 L297, L301-302; the writer read the whole table) has one row on numeric gates (F06 L318). In English [C15]: repeated forward, trajectories within 1e-5 m, score differences within 1e-6, same Top-1; permutation and batch flip, within 1e-3 m and same Top-1; evaluation "highest", deterministic; probability weighting uses the stored probabilities and stops if their sum departs from 1 by more than 1e-6. The right-hand cell: the rule is fixed; this model is accepted anew, and a pass by another model does not stand in for it. The leading "T5" in that row is a label of the plan; the writer did not trace it.
- The row on native output (F06 L308) ends, in English: the pre-label entry uses history tensors and nothing else, and the equivalence check goes around the loss path that contains truth.
- The row on training budget (F06 L319): batch, precision and training host are locked after the label-free trial run of the data build has reported measured memory and before training starts; training precision is kept apart from evaluation "highest".
- The writer did not read the rest of the plan in full and makes no statement about other clauses in it.

## 5 Code facts about MTR (read from the code in a local clone; nothing was run)

**5.1 Provenance.**
- The code read is a local clone of UniTraj at the HEAD printed in M4. The 32 files under unitraj/models/mtr have the same git blob ids as in a local clone of the Beyond Accuracy repository (M4) [C16]. The MTR.yaml files of the two clones differ in the lines printed in M4.
- Whether the MTR files on our servers are the same as this clone has not been compared.

**5.2 Configuration.** F12 is the whole MTR.yaml of the clone.

**5.3 Where the compiled operators are used.**
- Encoder. A layer uses MultiheadAttentionLocal when use_local_attn is true and the global MultiheadAttention otherwise (F22 L38-41). The code default of USE_LOCAL_ATTN is False (F14 L104) and the YAML sets it to True (F12 L19). In the local path the tokens of all samples of the batch are stacked and invalid ones are removed with a boolean mask (F14 L173-181); the neighbour indices come from the compiled k-nearest-neighbour extension with k = NUM_OF_ATTN_NEIGHBORS = 7 (F14 L187-189, F12 L7) [C17]; the result is written back through the mask (F14 L207-208).
- Decoder. The object cross-attention layers are built with use_local_attn=False and the map cross-attention layers with use_local_attn=True (F15 L292-309, F16 L609-619, F23 L49-53).
- MultiheadAttentionLocal (F21). The version argument defaults to 'v2' (F21 L50), and both v1 and v2 are importable (F33). The forward calls the weight operator (F21 L187-189), fills masked pairs with -inf in place, applies softmax over the neighbour dimension and then dropout (F21 L206-209), and calls the value operator (F21 L216-218).

**5.4 The two attention operators, v2.**
- Python side (F24). Both are subclasses of torch.autograd.Function (F24 L19, L109). The forward allocates the output and calls the compiled wrapper (F24 L64-70, L154-160). The backward allocates zero-filled gradient buffers and calls the compiled gradient wrapper (F24 L92-103, L182-193).
- C++ side (F25). The wrapper checks that each tensor is a CUDA tensor and contiguous, takes raw int and float pointers and calls the launcher (F25 L6-18, L33-56).
- M3 counts the lines under unitraj/models/mtr that contain the token "deterministic"; the count is 0 [C18].
- Weight operator (F26). Forward: a grid of (total_query_num, nhead) blocks with local_size threads (F26 L92-93); each thread sums hdim products in loop order and writes one output element (F26 L66-70). Backward: the same grid (F26 L236-237); for each of the hdim components a thread makes one atomicAdd into a block-shared buffer, shared_grad_query_features, and one atomicAdd into the global buffer grad_key_features at the position of its key (F26 L197-205); after a barrier the shared buffer is copied to grad_query_features (F26 L207-212).
- Value operator (F27). Forward: a grid of (total_query_num, nhead) blocks with hdim threads (F27 L90-91); each thread sums over the local_size neighbours in loop order and writes one element (F27 L66-72). Backward: the same grid (F27 L235-236); a thread loops over the neighbours and for each makes one atomicAdd into a block-shared buffer, shared_grad_attn_weight, and one atomicAdd into the global buffer grad_value_features at the position of that neighbour (F27 L201-210); after a barrier the shared buffer is copied to grad_attn_weight (F27 L211-215).
- M2 lists every atomicAdd line in the .cu files together with the kernel function it sits in. In the v2 files all of them are in the two backward kernels. In the v1 files, which the default does not select, the forward kernels contain atomicAdd as well (F31 L59-61, F32 L59-61).

**5.5 The key list of the decoder's map attention (F16).**
- Base part. On the first decoder layer: topk, smallest first, of the distance from the map polylines to a fixed offset point, with k = min(number of polylines, NUM_BASE_MAP_POLYLINES) (F16 L533-538); the config value is 256 (F12 L30) [C19]. The same list is repeated for all num_query queries of one centre object (F16 L540) and is passed on to the later layers (F16 L583, L599-607).
- Dynamic part. For each query: topk of the map polylines by the minimum distance to that query's predicted waypoints, with k = min(number of polylines, NUM_WAYPOINT_MAP_POLYLINES) (F16 L546-551); the config value is 128 (F12 L31) [C20]. The waypoints are the intention points on the first layer (F16 L584) and the trajectory predicted by the previous layer afterwards (F16 L642).
- The two lists are concatenated, sorted, and repeated indices are set to -1 (F16 L557-566). The result is the index_pair given to the local cross-attention (F16 L616).
- The intention-point file named in the config is cluster_64_center_dict_6s.pkl (F12 L24) [C21]. The writer did not load it. The Beyond Accuracy text says that MTR uses a precomputed file of 64 cluster centres as intention queries (F37 L882-883).

**5.6 Output in training mode and in evaluation mode.**
- In training mode the model returns the scores and trajectories of the last decoder layer for all queries; in evaluation mode it returns pred_scores and pred_trajs (F13 L48-56), which the decoder fills from generate_final_prediction when it is not training (F17 L840-843).
- generate_final_prediction (F17 L781-797): softmax over the queries; when NUM_MOTION_MODES differs from the number of queries, batch_nms with NMS_DIST_THRESH. The config values are 6 and 2.5 (F12 L23, L38) [C22] [C23].
- batch_nms (F19): argsort of the scores, descending (F19 L28); a cover mask from the distance between trajectory end points being below the threshold (F19 L34-35); then num_ret_modes rounds, each taking the argmax of the remaining values and then zeroing the values that the taken mode covers (F19 L45-55).
- How our pipeline will take the Top-1 trajectory from MTR's output is not written down in any file the writer read.

**5.7 The loss call.** MotionTransformer.forward calls self.motion_decoder.get_loss() on every call, in both modes (F13 L58). The decoder's forward stores center_gt_trajs, center_gt_trajs_mask, center_gt_final_valid_idx, obj_trajs_future_state and obj_trajs_future_mask from the input dictionary (F17 L832-836), and the loss functions read them (F17 L653-655, L724-725).

**5.8 Other operators on the path.**
- M1 is a keyword scan of the 30 .py, .cu, .cpp and .h files under unitraj/models/mtr [C24]; its pattern is printed with it.
- Boolean-mask reads and writes (M1). Reads with integer index tensors (F14 L262; F17 L662, L689; F20 L37-39). topk, sort, argsort, argmin and argmax (M1). A max over the points of each polyline in the polyline encoder (F18 L81, L93).
- build_mlps puts a BatchNorm1d after each Linear that is not the returned last layer, unless without_norm is set (F18 L24-39). It builds the MLPs of the polyline encoders (F18 L45-60), the intention-query MLP (F15 L390-392), the query fusion layers and the motion heads (F15 L329-336, L395-408) and the dense future head (F15 L344-347).
- Dropout 0.1 in the encoder and decoder layers (F12 L18, L29) [C25] [C26]; M3 counts the lines that mention dropout.
- The k-nearest-neighbour extension (F28, F29, F30). The Python side is a Function subclass whose forward returns an integer index tensor and whose backward returns None for every input (F28 L55-57, L76-84). The kernel runs one thread per point, loops over the candidate points of the same sample in index order while maintaining a heap, and writes the k indices of that point (F29 L60-135). M2 reports no atomicAdd in that file.
- Which of the operators in 5.3 to 5.8 raise an error, and which run without any message, under strict deterministic mode on the target build has not been run.

**5.9 Training settings and environment.**
- F12 L41-52: 40 epochs, learning rate 1e-4 [C27], decay steps [22, 24, 26, 28] [C28] with factor 0.5 [C29], AdamW [C30], weight decay 0.01 [C31], grad_clip_norm 1000.0 [C32], training batch 256 [C33], evaluation batch 512 [C34].
- Upstream train.py (F34, whole file): float32 matmul precision 'medium' (L4); both batch sizes divided by the number of devices (L27-28); strategy "ddp" unless debug (L58); gradient clipping taken from the config (L54); a validation loader and a checkpoint callback that monitors a validation metric (L32-38, L46-48); automatic resume from the latest checkpoint found (L62-66). Our entry code line (F03) is a different entry. An MTR entry of ours is not among the files the writer read.
- The two extensions are built by the setup.py at the repository root through CUDAExtension (F35).
- PyTorch recorded on server 241 by one of our runs is 2.11.0+cu128 (F36) [C14].

## 6 Not measured, or not known to the writer

- We have not run any MTR step, forward or backward.
- Whether two independent launches of an MTR training segment give the same step losses and the same checkpoint state, and how large any difference is: not measured.
- Whether the float atomicAdd accumulation in these kernels gives different results from run to run on the target card: not measured.
- Whether repeated evaluation forwards of one checkpoint give the same output, and how the output responds to the composition of the batch: not measured.
- Server 142: the GPU model beyond the owner's word "A100", the driver, the CUDA and PyTorch versions, and the compiler and nvcc options for the two extensions: not read.
- The MTR training strategy (one card or DDP, shared card or not), the number of cards and the training precision: not decided.
- The time per MTR epoch and the peak memory on that card: not measured.
- The slot count K for MTR: not decided.
- Whether MTR gets an exposure-retraining arm: undecided (F10 L25).
- The number of training samples and of steps per epoch for MTR on either dataset: not computed.
- How an MTR evaluation entry of ours will obtain forward outputs without being handed labels, given 5.7: not designed in any file the writer read.

## 7 Questions

The five questions as set are F10 L27-31 (Chinese). The English below is the writer's translation.

1. If the checkpoints of two independent MTR trainings are not bit-identical, which sentences of the paper or which checks lose their protection, and which are unaffected?
2. Given the facts above, which checkable conditions, put in place of "bit-identical checkpoints", would be sufficient? What is missing?
3. Is there an implementation that makes the backward pass deterministic without changing the forward values? What are its costs and risks?
4. Which other operators on the MTR path raise an error or are silently non-deterministic under strict deterministic mode? How can this be established before training?
5. What should be measured before training, and how, so that this matter is settled before any evaluation label is read?

## 8 Excerpts and scans (machine-generated by [C01])

```bodyclaims
C03 | line | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 9 | contains "在五个模型上成立，其中两个模型的代码不来自 UniTraj"
C04 | line | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 15 | contains "三颗种子"
C05 | line | T5\cl649_three_model_tech_survey\DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md | 17 | contains "+0.1 至 +3.0 秒的 Top-1 ADE"
C06 | ruling | T5\cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md | 16 | contains "每个种子只训练40个epoch的话，可以在142那台，用A100训练"
C07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 41 | contains "max_epochs: 40"
C08 | output | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | regex ^\s*MTR\s+256\s+6/6\s+8\s+\S+\s+256\s+40\s*$ | exactly 1
C09 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 8 | contains "不要求为了验收重跑两遍完整 100 epoch"
C10 | ruling | T5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md | 18 | contains "epoch 1–100 各一个已完成的 checkpoint"
C11 | ruling | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 10 | contains "v3 与 v2 的 100 个 epoch 检查点逐位比较，只用无标签的内容"
C12 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 34 | contains "413,700 行"
C13 | line | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 42 | contains "累计比对已覆盖 1 到 100 轮"
C14 | line | T5\cl645_cl417_mx_v3_terminal\originals_3030\run_record.json | 511 | contains "2.11.0+cu128"
C15 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "重复前向轨迹≤1e−5 m、分差≤1e−6、Top-1 相同；置换／批次翻转≤1e−3 m 且 Top-1 相同"
C16 | output | {EXC} | regex unitraj_clone=32 beyond_accuracy_clone=32 same_blob=32 missing_in_beyond_accuracy=0 missing_in_unitraj=0 different_blob=0 | exactly 1
C17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 7 | contains "NUM_OF_ATTN_NEIGHBORS: 7"
C18 | output | {EXC} | regex M3 total: files_scanned=30 lines_with_deterministic=0 | exactly 1
C19 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 30 | contains "NUM_BASE_MAP_POLYLINES: 256"
C20 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 31 | contains "NUM_WAYPOINT_MAP_POLYLINES: 128"
C21 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 24 | contains "cluster_64_center_dict_6s.pkl"
C22 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 23 | contains "NUM_MOTION_MODES: 6"
C23 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 38 | contains "NMS_DIST_THRESH: 2.5"
C24 | output | {EXC} | regex M1 total: files_scanned=30 | exactly 1
C25 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 18 | contains "DROPOUT_OF_ATTN: 0.1"
C26 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 29 | contains "DROPOUT_OF_ATTN: 0.1"
C27 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 42 | contains "learning_rate: 0.0001"
C28 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 43 | contains "learning_rate_sched: [ 22, 24, 26, 28 ]"
C29 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 48 | contains "lr_decay: 0.5"
C30 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 44 | contains "optimizer: AdamW"
C31 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 47 | contains "weight_decay: 0.01"
C32 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 46 | contains "grad_clip_norm: 1000.0"
C33 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 51 | contains "train_batch_size: 256"
C34 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 52 | contains "eval_batch_size: 512"
```
