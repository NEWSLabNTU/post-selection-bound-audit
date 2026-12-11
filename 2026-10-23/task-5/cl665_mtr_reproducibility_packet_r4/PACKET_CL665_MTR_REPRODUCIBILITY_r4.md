# CL665 consultation packet (r4): reproducibility of MTR training, with a custom CUDA attention operator on the gradient path

Tier 1 - If this packet is incomplete or slanted, the answers cannot be used and one consultation round is lost; recovered by the pre-send review of this file and, failing that, by a new round.
Action: none
Written 2026-11-27 21:18 by a reviewer session of the project. Recipients: two independent reviewers, one reached through an API call and one through the project owner. Inputs: this file alone; every excerpt and scan in section 8 was produced from the named files by the script [C01] and stored as [C02]. Write target: none, your answer goes in the body of your reply. Downstream: the project owner decides how to proceed with MTR. Possible spend: one model call per reviewer.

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

**F01 owner ruling 2026-10-30 14:03, record title and items 1 and 2 (items 3 and 4 not excerpted)**
source `T5/cl86_training_gate_prep/RULINGS_2026-10-30_1403_entrypoint_rules.md` sha256 d516e78159d0d75a file_lines=41
- L1 | # 用户裁定记录：训练入口实现的四项可执行规则（2026-10-30 14:03，UTC+08:00）
- L5 | ## 用户原文（逐字）
- L7 | 原文已重新贴在上一条，未写入你电脑。下面把四项定成可执行规则；这些是入口实现的设计裁定，不是 GPU 试跑或训练授权。
- L8 | 1. 重复性：选 (a)，但不要求为了验收重跑两遍完整 100 epoch。
- L9 | 采用严格确定性模式，作为显式偏离登记；确定性算法不支持就报错停止，不能自动降为 warning 或自行登记例外后继续。还要绑定实际软硬件版本、精度、随机源、DataLoader／sampler 设置及该版本所需的进程级环境变量。几个开关并不是跨环境保证。[PyTorch 官方说明](https://docs.pytorch.org/docs/main/generated/torch.use_deterministic_algorithms.html)
- L10 | 验收用预先固定的小规模训练段，两次独立启动：
- L12 | * 实际样本身份与顺序一致，初始模型状态一致；
- L13 | * 未经格式化舍入的逐步损失一致；
- L14 | * 指定检查点的模型、优化器、调度器及相关随机状态一致。
- L16 | 不能只比较 epoch 平均损失，也不能直接用整个 checkpoint 文件字节 SHA 判断数值状态一致。测试范围与步数在运行前写定，通过后只宣称"该绑定环境与测试范围内复现"。另用短程恢复测试核恢复语义，不拿正式训练充当试验。
- L17 | "无 dev 依赖"采用源码／调用链检查，加覆盖整个受测进程树的连续访问记录或有效的访问拒绝机制。某一时刻的文件引用扫描不能证明全程零读取；即使使用 strace，也须说明子进程覆盖与缺失范围。
- L18 | 2. dev 最优的集合：完整正式训练主链中，epoch 1–100 各一个已完成的 checkpoint。
- L19 | 同意不留事后挑选空间。但恢复后不能只算"恢复之后的 epoch"：恢复点之前有效完成的 checkpoint 仍属于集合。回滚重跑导致同一 epoch 有多个版本时，按预先写定的恢复主链选定一个，其他分支留作恢复证据，不能混入候选池挑优。
- L20 | 未完成 100 epoch、缺失 checkpoint 或主链不清楚时，不得声称完成了"全部 100 个"的 dev 最优比较。主检查点仍是正式主链最后 epoch。

**F02 same record, the reviewer's annotation (marked in the record as not the owner's words), rows for items 1 and 2**
source `T5/cl86_training_gate_prep/RULINGS_2026-10-30_1403_entrypoint_rules.md` sha256 d516e78159d0d75a file_lines=41
- L35 | ## 审查方附注（非用户原文；只作定位与落实；与上文冲突以上文为准）
- L37 | - 第 1 条：严格确定性模式作为显式偏离登记（`use_deterministic_algorithms(True)` 报错即停，不降级、不自登记例外；`cudnn.deterministic=True`、`benchmark=False`；该版本所需进程级环境变量如 `CUBLAS_WORKSPACE_CONFIG` 按绑定 torch / CUDA 版本核定并写入入口）；绑定项：软硬件版本（torch、CUDA、cuDNN、驱动、GPU 型号）、精度（`precision` 与 AMP 开关）、随机源（torch / numpy / python 种子与 DataLoader worker 种子派生）、DataLoader / sampler 设置、环境变量。验收：预先写定的小规模训练段（步数、批数、种子、数据子集的来源与 SHA）两次独立启动，比对样本身份与顺序清单、初始模型状态、未舍入逐步损失、指定检查点的 model / optimizer / scheduler / RNG 状态（按张量逐项比较，不用整文件 SHA）；通过后只写「该绑定环境与测试范围内复现」；短程恢复测试另做。「无 dev 依赖」：源码 / 调用链检查 + 覆盖整个受测进程树的连续访问记录或有效的访问拒绝机制；审查方建议用生产外壳已有的 Landlock（`supervisor.py` 的 `landlock()`，记录 ABI）对训练进程树只授予训练根、代码与环境的读权限、不授予 dev 根，使「零读取」由内核强制并有拒绝记录，而非事后扫描；若 ABI 不支持读限制则退回 strace 并说明子进程覆盖与缺失范围——此为建议，待裁定。
- L38 | - 第 2 条：dev 最优候选集 = 正式训练主链 epoch 1–100 各一个已完成 checkpoint；恢复点之前有效完成的仍属集合；回滚重跑的同一 epoch 多版本按预先写定的恢复主链选定、其余留作恢复证据；未完成 100、缺失或主链不清 → 不得声称「全部 100 个」；主检查点 = 正式主链最后 epoch。审查方建议入口维护 `RUN_LINEAGE.json`（每次保存追加：运行身份、epoch、global_step、checkpoint 路径与 SHA、是否主链），dev 最优与主检查点都从它取，不从目录列表推断——建议，待裁定。

**F03 our training-entry code line, module entry_determinism.py (revision 11): how strict mode is switched on and read back**
source `T5/cl117_port_entry/rev11/src/entry_determinism.py` sha256 62a54dc1960694a6 file_lines=136
- L2 | """CL v0.94 strict determinism, seeding, whitelisted environment record and the shuffle-order trace.
- L4 | Nothing here falls back to a warning: an unsupported operation is the user's stop rule (1403 line 9, 1409 line 22).
- L5 | torch / numpy are passed in by the caller, so importing this module loads neither.  No function here touches
- L6 | torch.cuda; [C35]CUDA RNG handling sits in entry_checkpoint and only runs when the trainer's device really is cuda."""
- L48 | def enable_strict_determinism(torch):
- L49 |     torch.use_deterministic_algorithms(True, warn_only=False)
- L50 |     torch.backends.cudnn.deterministic = True
- L51 |     torch.backends.cudnn.benchmark = False
- L52 |     assert_strict(torch)
- L55 | def assert_strict(torch):
- L56 |     """Read the flags back; Lightning or a later import must not have downgraded them."""
- L57 |     if not torch.are_deterministic_algorithms_enabled():
- L58 |         raise DeterminismRefused('deterministic algorithms are not enabled')
- L59 |     if torch.is_deterministic_algorithms_warn_only_enabled():
- L60 |         raise DeterminismRefused('deterministic algorithms were downgraded to warn_only')
- L61 |     if torch.backends.cudnn.benchmark or not torch.backends.cudnn.deterministic:
- L62 |         raise DeterminismRefused('cudnn flags are not deterministic')

**F04 reviewer's dispatch of 2026-11-27 to a survey executor: paper sentence, owner's words, our practice, the one-sentence paraphrase**
source `T5/cl649_three_model_tech_survey/DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md` sha256 77404f5f2ee6085c file_lines=67
- L9 | “固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制（收益符号由位移在误差方向上的投影决定、一次替换的收益近似可加），在五个模型上成立，其中两个模型的代码不来自 UniTraj。”
- L11 | 负责人已裁定的两点（2026-11-27 11:19，原话）：“我同意我们自己训练，不用公开权重”；“我同意MTR走Unitraj”。所以本任务不评估公开权重，MTR 只看 UniTraj 里的实现。
- L15 | - 每个模型由我们自己训练，同一批训练记录，三颗种子；每个模型在一份固定名单上工作：以 ego 为预测目标，周围对象按距离取最近的 K 个，K 是该模型流水线的固定槽数（AutoBot 为 14，Wayformer 为 31）。
- L16 | - 实验动作有三种，都作用在这份名单上：删除名单里的一个对象；用名单之外的一个对象替换名单里的一个；调换名单内的次序。每做一次动作重跑一次前向。
- L17 | - 主指标：ego 在 +0.1 至 +3.0 秒的 Top-1 ADE（模型自己给概率最高的那条轨迹），10 Hz。
- L18 | - 数据集：nuPlan（主）与 WOMD（跨数据集）。我们现有流水线建在 UniTraj 之上。
- L19 | - 训练入口有确定性要求：同配置两次独立启动，检查点逐位相同。

**F05 owner ruling 2026-10-30 13:57 (training configuration): lines on validation, checkpoints, sample order, seeds**
source `T5/cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md` sha256 23f4994a9b0f4316 file_lines=42
- L1 | # 用户裁定记录：训练配置五项（2026-10-30 13:57，UTC+08:00）
- L10 | 冻结的实现要求改为：训练期不构建或读取 dev loader，sanity validation 为 0，无依赖验证指标的训练调度、早停或模型选择；测试本方案自身的重复性与无 dev 依赖即可。不需要证明它复现上游带验证的训练轨迹。
- L11 | dev 最优登记为"训练结束后，在预先规定的 checkpoint 集合上，用冻结评分器和冻结 dev 名单计算的补充结果"，不称为上游 monitor 会选中的 checkpoint。主检查点仍是最后 epoch。这不取消四道门或提前批准训练。
- L14 | * 每个完成的 epoch 保存 checkpoint，不按 dev 指标淘汰；monitor=None。具体保存参数须按绑定 Lightning 版本核实，不能只改 monitor 就认为实现完成。
- L15 | * 禁止按 mtime 自动找文件续训。新训练显式 ckpt_path=None；恢复必须指定路径、SHA 和对应运行身份。
- L21 | 但你另一句"DataLoader 没传 shuffle，所以每个 epoch 顺序相同"仍不能成立。Lightning 在分布式策略下可能替换 sampler；须核最终 strategy、sampler、shuffle、set_epoch、drop_last 和种子，才能描述实际顺序。服务器版本尚未核出，先不作结论。[Lightning 官方说明](https://lightning.ai/docs/pytorch/2.0.5/api/lightning.pytorch.trainer.trainer.Trainer)
- L24 | 数据集成员和每 epoch 实际采样是两层：sampler、drop_last、分布式补齐造成的曝光变化另外登记。numpy 种子应在构建数据集前设定；只设一次种子也不能替代对加载调用次序的绑定。

**F06 Wayformer replication plan, second freeze-candidate draft: title, scope line, three rows of the table in its section 3**
source `T5/cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md` sha256 405f50ad76e8516c file_lines=503
- L1 | # Wayformer 次要复现计划 v1.0 · nuPlan（冻结候选）第二稿
- L3 | **范围与签署。** AutoBot（K=14）承担主确认研究。Wayformer（K=31）本次只登记 nuPlan，覆盖同一批录制的两轮清单，暴露重训按 §2.3 的明确裁定除外。两模型逐项并列，差异只收窄结论。负责人裁定“现在只登记 nuPlan；WOMD 以后单独登记，并标明登记时已经知道哪些结果”。〔A:88；V:16–32；Late:12,19；R0049:13,24〕 本文件为第二份冻结候选稿。负责人批准本文件的确切字节，并将其 SHA-256 推送至外部时间戳仓库后，计划方告冻结。
- L297 | ## 3　模型取值、无标签来源与重拟合
- L301 | | 常数或拟合物 | AutoBot → Wayformer 及执行规则 | 取值来源（标签状态） |
- L302 | |---|---|---|
- L308 | | 原生输出与六模式 | 配置 num_modes=6，仍为 minADE@6。ego 账本留存完整六模态输出（每动作 6×60×5、六模态概率及 Top-1 身份）。原生轨迹 [B,6,T,5]，取前 30 帧 xy，模式概率用原生 logits 经一次 softmax 后的 [B,6]；取首个最高，保留原序，不把 logits 当概率、不二次 softmax。标签前入口只用历史张量，等价核对绕开含真值的 loss 路径。 | CFG:7；OUT:34–35,145–155,160–185；F2:23,28；A1:27；R0121:10,14,18。 |
- L318 | | 数值门与名义带 | T5 重复前向轨迹≤1e−5 m、分差≤1e−6、Top-1 相同；置换／批次翻转≤1e−3 m 且 Top-1 相同。评估 highest、确定性。概率加权用存储概率，和偏离 1 超过 1e−6 即停。nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0。各读数保留其登记水平与单位。 | 规则固定；本模型重新验收，不以另一模型通过替代。A:79–81,133–143；A1:27；X:122。 |
- L319 | | 训练预算、运行身份 | nuPlan 100→150 epoch，最后一轮，原生 AdamW eps=1e−4、OneCycleLR max_lr=2e−4，按 epoch 步进，pct_start=.02，div_factor=100，final_div_factor=10。换本模型 checkpoint、配置／缓存／工具／列／账本摘要。数据构建的无标签试跑报告实测显存后、训练启动前锁定 batch、精度及训练主机；workers 等设置见 Open 5；训练精度与评估 highest 分开。 | G2:7–9；V:55–58；RD:48–66；OUT:187–193。 |

**F07 ruling record 2026-11-23 on CL417 (M_X v3 against v2)**
source `T5/cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md` sha256 c94b227dda02c612 file_lines=39
- L1 | # 裁定记录：CL417 两臂在各自正式运行里实测初始参数；以 v3 替换 v2
- L5 | ## 一 已裁定（逐条对应用户原话；用户发出本目录的派发 `DISPATCH_CL417_MEASURED_INIT_REFIT.md` 即为批准）
- L7 | 用户 20:10 原话：
- L9 | 1. "在任何 M_X 的 dev 分数产生之前，书面指定分析对为（v3, M_Y）。v2 永不评分、永不进入分析，无论结果如何。"
- L10 | 2. [C36]"v3 与 v2 的 100 个 epoch 检查点逐位比较，只用无标签的内容。预期的差异路径事先写定（记录运行名和代码摘要的那几个字段）。出现任何别的差异就停下，两个都不评分，由你裁定，不允许自行选一个。"
- L11 | 3. "若 v3 中途失败：照 v1→v2 的做法换新身份重起，仍须在任何分数之前；不允许悄悄退回 v2。"
- L12 | 4. "若以后触发第二对种子（20261008），用同一个入口修订，同样记录初始权重。"
- L14 | 连同审查方在 cl611 第 4 节提出的做法（只加记录的入口修订、两臂同用、M_Y 与 v3 依次实跑、v2 跑完作审计、v3 对 v2 逐 epoch 比较）一起，由用户发出派发生效。"两个都不评分"按原句指 v3 与 v2；v2 按第 1 条本来不评分，所以实际含义是：分析对 (v3, M_Y) 不进入评分，等用户裁定。
- L16 | [C37]## 二 对第 2 条"预期差异路径"的核对（事先写定）
- L18 | 用户原话里"代码摘要的那几个字段"，按代码核对后，**在检查点里不会出现**：
- L19 | [C38]- 检查点的 `cl89_meta` 含 `binding_config_sha256`、`manifest_sha256`、`source_sha256`、`seed`，以及运行身份字段（`entry_checkpoint.py:248-254`；`train_entry.py:706-707`）。
- L20 | [C39]- `binding_config_sha256` 计算时去掉了 `BINDING_OUT` 里的键，其中包括 `entry_code_sha256`（`entry_checkpoint.py:34-38, 336-343`）。所以入口修订本身不进这个摘要。
- L21 | [C40]- `source_sha256` 是模型源码（unitraj 的 base_dataset 及配置绑定的源文件）的摘要（`train_entry.py:261-274, 647, 707`），与入口代码无关；v3 与 v2 绑定相同的模型源码时，它应当相同。
- L22 | [C41]- 运行名、运行 ID、分支 ID、检查点名、续训来源在登记比较工具的 `VOLATILE_PATHS` 里，比较时本来就跳过（`compare_runs.py:23`）。
- L24 | [C42]因此事先写定：**v3 与 v2 的每个检查点，`deep_compare`（登记版本、登记的 `VOLATILE_PATHS`）下唯一允许的差异路径是 `$.cl89_meta.binding_config_sha256`**，与 CL589 的 E5′ 相同。它被允许的前提，是脚本生成的 v2→v3 配置差异清单只含名字与目录（与 CL587 的 v1→v2 同类）；若修订需要在配置里加字段，该字段必须出现在这份清单里，并由审查方在起动前逐条确认。`$.cl89_meta.source_sha256` 不在允许之列：它若不同，说明模型源码不同，按第 2 条停下。
- L26 | ## 三 审查方补充（待用户确认；未确认前不写进任何派发作为规则）
- L28 | | # | 补充 | 它对研究问题做什么 | 理由与被否的替代 |
- L29 | |---|---|---|---|
- L30 | | S1 | 先跑 v3，再跑 M_Y；v3 每发布一个检查点，就与 v2 的同 epoch 检查点比较一次（只读）。出现第二节以外的差异，立即报告，由用户决定是否停 v3 | 记录代码若改变训练，最早在 v3 的头几个 epoch 就能发现，而不是三天后，也不在发现之前先花掉 M_Y 的三天 | 否：先跑 M_Y。M_Y 没有可对照的孪生运行，记录代码的影响要等 v3 跑完才能看出 |
- L31 | | S2 | v3 对 v2 的 100 个 epoch 比较通过之前，两臂都不做任何 dev 评分 | 防止在看过 M_Y 分数之后再裁定 v3 的差异，避免按结果挑选 | 否：M_Y 跑完就评分。若随后 v3 出现差异，裁定时已经见过 M_Y 的分数 |
- L32 | | S3 | 第 3 条同样适用于 M_Y（中途失败则换新身份从头重起、重新记录初始参数，仍须在任何分数之前） | 两臂规则对称 | 否：M_Y 失败后续训。续训流程不记录初始参数，起点就测不到了 |
- L33 | [C43]| S4 | 两臂记录到的初始参数直接互相比较：逐参数摘要与状态文件，预期相同（依据：11-22 三份配置的 CPU 重建逐参数相同，`verdict_AB.txt:52-57`）。若不同，停下，两臂都不评分，由用户裁定 | 这正是论文句子要测的那件事（"两臂起点相同"）；四个条件里没有写出这一步 | 否：只与 CPU 重建比较。那测的是两臂各自与重建相同，不是两臂互相直接比较 |
- L34 | | S5 | 除检查点外，v3 与 v2 的全部步记录与曝光记录逐行比较（413,700 行，无标签；口径同 CL587 的 E3、E4） | 比 100 个检查点更细：能定位到第一处分歧发生在哪一步 | 否：只比检查点。分歧只能定位到 epoch |
- L35 | | S6 | M_Y 的起动冒烟（b2/b3）用未修订的入口，与 M_Y 正式运行（修订入口）比前 64 行步记录 | 在 Y 的配置上直接检验记录代码不改变数值；v3 对 v2 只在 X 的配置上检验 | 否：不检验，靠"两臂记录代码相同"推断。那是跨配置的推断 |

**F08 addendum 01 to that record: the owner's confirmation of S1 to S6**
source `T5/cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md` sha256 7caabbe24641469d file_lines=14
- L1 | # 补充 01：S1–S6 已由用户确认
- L5 | 用户 20:16 原话："都确认。"，针对该记录第三节 S1–S6。自此 S1–S6 移入"已裁定"，内容照第三节原文：
- L7 | - S1 先跑 v3，再跑 M_Y；v3 每发布一个检查点即与 v2 同 epoch 检查点比较（只读），出现第二节以外的差异立即报告，由用户决定是否停 v3。
- L8 | - S2 v3 对 v2 的 100 个 epoch 比较通过之前，两臂都不做任何 dev 评分。
- L9 | - S3 原第 3 条同样适用于 M_Y：中途失败则换新身份从头重起、重新记录初始参数，仍须在任何分数之前。
- L10 | [C44]- S4 两臂记录到的初始参数直接互相比较（逐参数摘要与状态文件），预期相同；不同则停，两臂都不评分，由用户裁定。
- L11 | - S5 除检查点外，v3 与 v2 的全部步记录与曝光记录逐行比较（口径同 CL587 的 E3、E4）。
- L12 | - S6 M_Y 的起动冒烟（b2/b3）用未修订的入口，与 M_Y 正式运行的前 64 行步记录比较。

**F09 our gate record of 2026-11-27 on the final v3-against-v2 comparison readout**
source `T5/cl645_cl417_mx_v3_terminal/GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md` sha256 529c0609dd054aaa file_lines=58
- L1 | # CL645 把关记录（r2，取代同目录被拒收的未带 r2 的草稿）：CL417 M_X v3 训练终态与 S1（v3 对 v2）最终比对的读数
- L7 | ## 1 结论
- L9 | 以下全部是执行方读数（我没有连服务器），我核的是原始输出里的字段，并用自己的脚本重算。
- L25 | 负责人 11-23 的条件“v3 与 v2 的 100 个检查点无标签逐位比对通过之前不做 dev 打分”：比对一项按读数已通过。打分本身仍需 M_Y 训完并且是另一项决定，本文件不放行任何打分。
- L38 | ## 4 我没有核的
- L40 | - 服务器上的一切状态都是执行方读数。
- L41 | - `after_099` 的比对原件与判定器原始输出还在服务器上，我读到的是读数里的摘要行；这就是第 3 节要取回的原因。
- L42 | - 读数展示了首末两份回执；中间各份我没有看到，累计比对已覆盖 1 到 100 轮，所以不影响第 1 节的结论。

**F10 handoff of 2026-11-27 for the third-model line: the owner's words of 20:20, the required content of this packet, the five questions as set**
source `T5/cl656_third_model_line_handoff/HANDOFF_THIRD_MODEL_LINE_20261127.md` sha256 351fe393a0b004dd file_lines=59
- L13 | ## 1 负责人 2026-11-27 20:20 的原话（勿改写）
- L16 | - “MTR如果只像Beyond Accuracy那样每个种子只训练40个epoch的话，可以在142那台，用A100训练，显存够的情况下，说不定还能和wayformer的训练共卡。”
- L25 | - 包要自足。每个事实带原始出处（文件与行，由脚本从原文件读出，不手抄）。至少包含：负责人 10-30 的裁定原话与它的出处；AutoBot 与 Wayformer 现行的确定性登记条款；MTR 两个自编核前向与反向的代码事实；MTR 路径上其余可能不受确定性开关管辖或会在严格模式下报错的算子清单（读代码列出，标明未实测）；我们在 MTR 上取读数的方式；CL417 用过的逐轮检查点逐位比对是什么、用来证明什么；暴露重训是否计划纳入 MTR（未定，照实写未定）；不对称方案。
- L26 | - 问题照下列五条，不加引导性的小问：
- L27 |   1. 若 MTR 两次独立训练的检查点不逐位相同，论文里哪些句子或哪些检查失去保护，哪些不受影响？
- L28 |   2. 给定上面的事实，用哪些可检查的条件替代“检查点逐位相同”才算充分？缺什么？
- L29 |   3. 有没有不改前向数值而让反向确定的实现？代价与风险各是什么？
- L30 |   4. MTR 路径上还有哪些算子在严格确定性模式下会报错或静默不确定？如何在训练前查清？
- L31 |   5. 训练前应实测什么、怎么测，才能让这件事在读到任何评估标签之前定下来？

**F11 supplement to that handoff: the owner's words of 20:29 on which model is trained on which dataset**
source `T5/cl659_supplement_to_cl656/SUPPLEMENT_01_TO_CL656_HANDOFF.md` sha256 b4869794a7d147ee file_lines=43
- L7 | ## 1 不对称方案的含义，负责人 20:29 已确认（原话）
- L9 | “我确认：AutoBot、Wayformer、MTR 在 nuPlan 和 WOMD 上都训；DenseTNT 和 NDPNet 先只在 WOMD 上训，有时间再考虑它们的 nuPlan 训练。”

**F12 MTR configuration in the local UniTraj clone (whole file)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/configs/method/MTR.yaml` sha256 f16b755b1880588a file_lines=70
- L1 | # common
- L2 | model_name: MTR
- L4 | # model
- L5 | CONTEXT_ENCODER:
- L6 |   NAME: MTREncoder
- L7 |   NUM_OF_ATTN_NEIGHBORS: 7
- L8 |   NUM_INPUT_ATTR_AGENT: 39
- L9 |   NUM_INPUT_ATTR_MAP: 29
- L10 |   NUM_CHANNEL_IN_MLP_AGENT: 256
- L11 |   NUM_CHANNEL_IN_MLP_MAP: 64
- L12 |   NUM_LAYER_IN_MLP_AGENT: 3
- L13 |   NUM_LAYER_IN_MLP_MAP: 5
- L14 |   NUM_LAYER_IN_PRE_MLP_MAP: 3
- L15 |   D_MODEL: 256
- L16 |   NUM_ATTN_LAYERS: 6
- L17 |   NUM_ATTN_HEAD: 8
- L18 |   DROPOUT_OF_ATTN: 0.1
- L19 |   USE_LOCAL_ATTN: True
- L21 | MOTION_DECODER:
- L22 |   NAME: MTRDecoder
- L23 |   NUM_MOTION_MODES: 6
- L24 |   INTENTION_POINTS_FILE: 'models/mtr/cluster_64_center_dict_6s.pkl'
- L25 |   D_MODEL: 512
- L26 |   NUM_DECODER_LAYERS: 6
- L27 |   NUM_ATTN_HEAD: 8
- L28 |   MAP_D_MODEL: 256
- L29 |   DROPOUT_OF_ATTN: 0.1
- L30 |   NUM_BASE_MAP_POLYLINES: 256
- L31 |   NUM_WAYPOINT_MAP_POLYLINES: 128
- L32 |   LOSS_WEIGHTS: {
- L33 |     'cls': 1.0,
- L34 |     'reg': 1.0,
- L35 |     'vel': 0.5
- L36 |   }
- L38 |   NMS_DIST_THRESH: 2.5
- L40 | # train
- L41 | max_epochs: 40
- L42 | learning_rate: 0.0001
- L43 | learning_rate_sched: [ 22, 24, 26, 28 ]
- L44 | optimizer: AdamW
- L45 | scheduler: lambdaLR
- L46 | grad_clip_norm: 1000.0
- L47 | weight_decay: 0.01
- L48 | lr_decay: 0.5
- L49 | lr_clip: 0.000001
- L50 | WEIGHT_DECAY: 0.01
- L51 | train_batch_size: 256 #32 #128
- L52 | eval_batch_size: 512 #32 #128
- L54 | # data related
- L55 | max_num_agents: 64
- L56 | map_range: 100
- L57 | max_num_roads: 768
- L59 | # will be overwritten if manually_split_lane is True
- L60 | max_points_per_lane: 20
- L62 | manually_split_lane: True
- L63 | point_sampled_interval: 1
- L64 | num_points_each_polyline: 20
- L65 | vector_break_dist_thresh: 1.0

**F13 MTR.py: MotionTransformer.forward**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py` sha256 260a16e5fd8a9cb6 file_lines=845
- L44 |     def forward(self, batch):
- L45 |         enc_dict = self.context_encoder(batch)
- L46 |         out_dict = self.motion_decoder(enc_dict)
- L48 |         mode_probs, out_dists = out_dict['pred_list'][-1]
- L49 |         output = {}
- L51 |         if self.training:
- L52 |             output['predicted_probability'] = mode_probs  # #[B, c]
- L53 |             output['predicted_trajectory'] = out_dists  # [B, c, T, 5] to be able to parallelize code
- L54 |         else:
- L55 |             output['predicted_probability'] = out_dict['pred_scores']  # #[B, c]
- L56 |             output['predicted_trajectory'] = out_dict['pred_trajs']  # [B, c, T, 5] to be able to parallelize code
- L58 |         loss, tb_dict, disp_dict = self.motion_decoder.get_loss()
- L59 |         return output, loss

**F14 MTR.py: encoder, local-attention path and the choice between local and global**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py` sha256 260a16e5fd8a9cb6 file_lines=845
- L104 |         self.use_local_attn = self.model_cfg.get('USE_LOCAL_ATTN', False)
- L162 |     def apply_local_attn(self, x, x_mask, x_pos, num_of_neighbors):
- L163 |         """
- L165 |         Args:
- L166 |             x (batch_size, N, d_model):
- L167 |             x_mask (batch_size, N):
- L168 |             x_pos (batch_size, N, 3):
- L169 |         """
- L170 |         assert torch.all(x_mask.sum(dim=-1) > 0)
- L171 |         batch_size, N, d_model = x.shape
- L173 |         x_stack_full = x.view(-1, d_model)  # (batch_size * N, d_model)
- L174 |         x_mask_stack = x_mask.view(-1)
- L175 |         x_pos_stack_full = x_pos.view(-1, 3)
- L176 |         batch_idxs_full = torch.arange(batch_size).type_as(x)[:, None].repeat(1, N).view(-1).int()  # (batch_size * N)
- L178 |         # filter invalid elements
- L179 |         x_stack = x_stack_full[x_mask_stack]
- L180 |         x_pos_stack = x_pos_stack_full[x_mask_stack]
- L181 |         batch_idxs = batch_idxs_full[x_mask_stack]
- L183 |         # knn
- L184 |         batch_offsets = get_batch_offsets(batch_idxs=batch_idxs, bs=batch_size).int()  # (batch_size + 1)
- L185 |         batch_cnt = batch_offsets[1:] - batch_offsets[:-1]
- L187 |         index_pair = knn_utils.knn_batch_mlogk(
- L188 |             x_pos_stack, x_pos_stack, batch_idxs, batch_offsets, num_of_neighbors
- L189 |         )  # (num_valid_elems, K)
- L191 |         # positional encoding
- L192 |         pos_embedding = \
- L193 |             position_encoding_utils.gen_sineembed_for_position(x_pos_stack[None, :, 0:2], hidden_dim=d_model)[0]
- L195 |         # local attn
- L196 |         output = x_stack
- L197 |         for k in range(len(self.self_attn_layers)):
- L198 |             output = self.self_attn_layers[k](
- L199 |                 src=output,
- L200 |                 pos=pos_embedding,
- L201 |                 index_pair=index_pair,
- L202 |                 query_batch_cnt=batch_cnt,
- L203 |                 key_batch_cnt=batch_cnt,
- L204 |                 index_pair_batch=batch_idxs
- L205 |             )
- L207 |         ret_full_feature = torch.zeros_like(x_stack_full)  # (batch_size * N, d_model)
- L208 |         ret_full_feature[x_mask_stack] = output
- L210 |         ret_full_feature = ret_full_feature.view(batch_size, N, d_model)
- L211 |         return ret_full_feature
- L247 |         if self.use_local_attn:
- L248 |             global_token_feature = self.apply_local_attn(
- L249 |                 x=global_token_feature, x_mask=global_token_mask, x_pos=global_token_pos,
- L250 |                 num_of_neighbors=self.model_cfg.NUM_OF_ATTN_NEIGHBORS
- L251 |             )
- L252 |         else:
- L253 |             global_token_feature = self.apply_global_attn(
- L254 |                 x=global_token_feature, x_mask=global_token_mask, x_pos=global_token_pos
- L255 |             )
- L257 |         obj_polylines_feature = global_token_feature[:, :num_objects]
- L258 |         map_polylines_feature = global_token_feature[:, num_objects:]
- L259 |         assert map_polylines_feature.shape[1] == num_polylines
- L261 |         # organize return features
- L262 |         center_objects_feature = obj_polylines_feature[torch.arange(num_center_objects), track_index_to_predict]

**F15 MTR.py: decoder construction (cross-attention layers, MLP heads)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py` sha256 260a16e5fd8a9cb6 file_lines=845
- L286 |         # define the cross-attn layers
- L287 |         self.in_proj_center_obj = nn.Sequential(
- L288 |             nn.Linear(in_channels, self.d_model),
- L289 |             nn.ReLU(),
- L290 |             nn.Linear(self.d_model, self.d_model),
- L291 |         )
- L292 |         self.in_proj_obj, self.obj_decoder_layers = self.build_transformer_decoder(
- L293 |             in_channels=in_channels,
- L294 |             d_model=self.d_model,
- L295 |             nhead=self.model_cfg.NUM_ATTN_HEAD,
- L296 |             dropout=self.model_cfg.get('DROPOUT_OF_ATTN', 0.1),
- L297 |             num_decoder_layers=self.num_decoder_layers,
- L298 |             use_local_attn=False
- L299 |         )
- L301 |         map_d_model = self.model_cfg.get('MAP_D_MODEL', self.d_model)
- L302 |         self.in_proj_map, self.map_decoder_layers = self.build_transformer_decoder(
- L303 |             in_channels=in_channels,
- L304 |             d_model=map_d_model,
- L305 |             nhead=self.model_cfg.NUM_ATTN_HEAD,
- L306 |             dropout=self.model_cfg.get('DROPOUT_OF_ATTN', 0.1),
- L307 |             num_decoder_layers=self.num_decoder_layers,
- L308 |             use_local_attn=True
- L309 |         )
- L318 |         # define the dense future prediction layers
- L319 |         self.build_dense_future_prediction_layers(
- L320 |             hidden_dim=self.d_model, num_future_frames=self.num_future_frames
- L321 |         )
- L323 |         # define the motion query
- L324 |         self.intention_points, self.intention_query, self.intention_query_mlps = self.build_motion_query(
- L325 |             self.d_model, use_place_holder=self.use_place_holder
- L326 |         )
- L328 |         # define the motion head
- L329 |         temp_layer = build_mlps(c_in=self.d_model * 2 + map_d_model, mlp_channels=[self.d_model, self.d_model],
- L330 |                                 ret_before_act=True)
- L331 |         self.query_feature_fusion_layers = nn.ModuleList(
- L332 |             [copy.deepcopy(temp_layer) for _ in range(self.num_decoder_layers)])
- L334 |         self.motion_reg_heads, self.motion_cls_heads, self.motion_vel_heads = self.build_motion_head(
- L335 |             in_channels=self.d_model, hidden_size=self.d_model, num_decoder_layers=self.num_decoder_layers
- L336 |         )
- L340 |     def build_dense_future_prediction_layers(self, hidden_dim, num_future_frames):
- L341 |         self.obj_pos_encoding_layer = build_mlps(
- L342 |             c_in=2, mlp_channels=[hidden_dim, hidden_dim, hidden_dim], ret_before_act=True, without_norm=True
- L343 |         )
- L344 |         self.dense_future_head = build_mlps(
- L345 |             c_in=hidden_dim * 2,
- L346 |             mlp_channels=[hidden_dim, hidden_dim, num_future_frames * 7], ret_before_act=True
- L347 |         )
- L349 |         self.future_traj_mlps = build_mlps(
- L350 |             c_in=4 * self.num_future_frames, mlp_channels=[hidden_dim, hidden_dim, hidden_dim], ret_before_act=True,
- L351 |             without_norm=True
- L352 |         )
- L353 |         self.traj_fusion_mlps = build_mlps(
- L354 |             c_in=hidden_dim * 2, mlp_channels=[hidden_dim, hidden_dim, hidden_dim], ret_before_act=True,
- L355 |             without_norm=True
- L356 |         )
- L390 |             intention_query_mlps = build_mlps(
- L391 |                 c_in=d_model, mlp_channels=[d_model, d_model], ret_before_act=True
- L392 |             )
- L393 |         return intention_points, intention_query, intention_query_mlps
- L395 |     def build_motion_head(self, in_channels, hidden_size, num_decoder_layers):
- L396 |         motion_reg_head = build_mlps(
- L397 |             c_in=in_channels,
- L398 |             mlp_channels=[hidden_size, hidden_size, self.num_future_frames * 7], ret_before_act=True
- L399 |         )
- L400 |         motion_cls_head = build_mlps(
- L401 |             c_in=in_channels,
- L402 |             mlp_channels=[hidden_size, hidden_size, 1], ret_before_act=True
- L403 |         )
- L405 |         motion_reg_heads = nn.ModuleList([copy.deepcopy(motion_reg_head) for _ in range(num_decoder_layers)])
- L406 |         motion_cls_heads = nn.ModuleList([copy.deepcopy(motion_cls_head) for _ in range(num_decoder_layers)])
- L407 |         motion_vel_heads = None
- L408 |         return motion_reg_heads, motion_cls_heads, motion_vel_heads

**F16 MTR.py: dynamic map collection and the decoder layer loop**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py` sha256 260a16e5fd8a9cb6 file_lines=845
- L527 |     def apply_dynamic_map_collection(self, map_pos, map_mask, pred_waypoints, base_region_offset, num_query,
- L528 |                                      num_waypoint_polylines=128, num_base_polylines=256, base_map_idxs=None):
- L529 |         map_pos = map_pos.clone()
- L530 |         map_pos[~map_mask] = 10000000.0
- L531 |         num_polylines = map_pos.shape[1]
- L533 |         if base_map_idxs is None:
- L534 |             base_points = torch.tensor(base_region_offset).type_as(map_pos)
- L535 |             base_dist = (map_pos[:, :, 0:2] - base_points[None, None, :]).norm(
- L536 |                 dim=-1)  # (num_center_objects, num_polylines)
- L537 |             base_topk_dist, base_map_idxs = base_dist.topk(k=min(num_polylines, num_base_polylines), dim=-1,
- L538 |                                                            largest=False)  # (num_center_objects, topk)
- L539 |             base_map_idxs[base_topk_dist > 10000000] = -1
- L540 |             base_map_idxs = base_map_idxs[:, None, :].repeat(1, num_query,
- L541 |                                                              1)  # (num_center_objects, num_query, num_base_polylines)
- L542 |             if base_map_idxs.shape[-1] < num_base_polylines:
- L543 |                 base_map_idxs = F.pad(base_map_idxs, pad=(0, num_base_polylines - base_map_idxs.shape[-1]),
- L544 |                                       mode='constant', value=-1)
- L546 |         dynamic_dist = (pred_waypoints[:, :, None, :, 0:2] - map_pos[:, None, :, None, 0:2]).norm(
- L547 |             dim=-1)  # (num_center_objects, num_query, num_polylines, num_timestamps)
- L548 |         dynamic_dist = dynamic_dist.min(dim=-1)[0]  # (num_center_objects, num_query, num_polylines)
- L550 |         dynamic_topk_dist, dynamic_map_idxs = dynamic_dist.topk(k=min(num_polylines, num_waypoint_polylines), dim=-1,
- L551 |                                                                 largest=False)
- L552 |         dynamic_map_idxs[dynamic_topk_dist > 10000000] = -1
- L553 |         if dynamic_map_idxs.shape[-1] < num_waypoint_polylines:
- L554 |             dynamic_map_idxs = F.pad(dynamic_map_idxs, pad=(0, num_waypoint_polylines - dynamic_map_idxs.shape[-1]),
- L555 |                                      mode='constant', value=-1)
- L557 |         collected_idxs = torch.cat((base_map_idxs, dynamic_map_idxs),
- L558 |                                    dim=-1)  # (num_center_objects, num_query, num_collected_polylines)
- L560 |         # remove duplicate indices
- L561 |         sorted_idxs = collected_idxs.sort(dim=-1)[0]
- L562 |         duplicate_mask_slice = (sorted_idxs[..., 1:] - sorted_idxs[...,
- L563 |                                                        :-1] != 0)  # (num_center_objects, num_query, num_collected_polylines - 1)
- L564 |         duplicate_mask = torch.ones_like(collected_idxs).bool()
- L565 |         duplicate_mask[..., 1:] = duplicate_mask_slice
- L566 |         sorted_idxs[~duplicate_mask] = -1
- L568 |         return sorted_idxs.int(), base_map_idxs
- L570 |     def apply_transformer_decoder(self, center_objects_feature, center_objects_type, obj_feature, obj_mask, obj_pos,
- L571 |                                   map_feature, map_mask, map_pos):
- L572 |         intention_query, intention_points = self.get_motion_query(center_objects_type)
- L573 |         query_content = torch.zeros_like(intention_query)
- L574 |         self.forward_ret_dict['intention_points'] = intention_points.permute(1, 0,
- L575 |                                                                              2)  # (num_center_objects, num_query, 2)
- L577 |         num_center_objects = query_content.shape[1]
- L578 |         num_query = query_content.shape[0]
- L580 |         center_objects_feature = center_objects_feature[None, :, :].repeat(num_query, 1,
- L581 |                                                                            1)  # (num_query, num_center_objects, C)
- L583 |         base_map_idxs = None
- L584 |         pred_waypoints = intention_points.permute(1, 0, 2)[:, :, None, :]  # (num_center_objects, num_query, 1, 2)
- L585 |         dynamic_query_center = intention_points
- L587 |         pred_list = []
- L588 |         for layer_idx in range(self.num_decoder_layers):
- L589 |             # query object feature
- L590 |             obj_query_feature = self.apply_cross_attention(
- L591 |                 kv_feature=obj_feature, kv_mask=obj_mask, kv_pos=obj_pos,
- L592 |                 query_content=query_content, query_embed=intention_query,
- L593 |                 attention_layer=self.obj_decoder_layers[layer_idx],
- L594 |                 dynamic_query_center=dynamic_query_center,
- L595 |                 layer_idx=layer_idx
- L596 |             )
- L598 |             # query map feature
- L599 |             collected_idxs, base_map_idxs = self.apply_dynamic_map_collection(
- L600 |                 map_pos=map_pos, map_mask=map_mask,
- L601 |                 pred_waypoints=pred_waypoints,
- L602 |                 base_region_offset=self.model_cfg.CENTER_OFFSET_OF_MAP,
- L603 |                 num_waypoint_polylines=self.model_cfg.NUM_WAYPOINT_MAP_POLYLINES,
- L604 |                 num_base_polylines=self.model_cfg.NUM_BASE_MAP_POLYLINES,
- L605 |                 base_map_idxs=base_map_idxs,
- L606 |                 num_query=num_query
- L607 |             )
- L609 |             map_query_feature = self.apply_cross_attention(
- L610 |                 kv_feature=map_feature, kv_mask=map_mask, kv_pos=map_pos,
- L611 |                 query_content=query_content, query_embed=intention_query,
- L612 |                 attention_layer=self.map_decoder_layers[layer_idx],
- L613 |                 layer_idx=layer_idx,
- L614 |                 dynamic_query_center=dynamic_query_center,
- L615 |                 use_local_attn=True,
- L616 |                 query_index_pair=collected_idxs,
- L617 |                 query_content_pre_mlp=self.map_query_content_mlps[layer_idx],
- L618 |                 query_embed_pre_mlp=self.map_query_embed_mlps
- L619 |             )
- L621 |             query_feature = torch.cat([center_objects_feature, obj_query_feature, map_query_feature], dim=-1)
- L622 |             query_content = self.query_feature_fusion_layers[layer_idx](
- L623 |                 query_feature.flatten(start_dim=0, end_dim=1)
- L624 |             ).view(num_query, num_center_objects, -1)
- L626 |             # motion prediction
- L627 |             query_content_t = query_content.permute(1, 0, 2).contiguous().view(num_center_objects * num_query, -1)
- L628 |             pred_scores = self.motion_cls_heads[layer_idx](query_content_t).view(num_center_objects, num_query)
- L629 |             if self.motion_vel_heads is not None:
- L630 |                 pred_trajs = self.motion_reg_heads[layer_idx](query_content_t).view(num_center_objects, num_query,
- L631 |                                                                                     self.num_future_frames, 5)
- L632 |                 pred_vel = self.motion_vel_heads[layer_idx](query_content_t).view(num_center_objects, num_query,
- L633 |                                                                                   self.num_future_frames, 2)
- L634 |                 pred_trajs = torch.cat((pred_trajs, pred_vel), dim=-1)
- L635 |             else:
- L636 |                 pred_trajs = self.motion_reg_heads[layer_idx](query_content_t).view(num_center_objects, num_query,
- L637 |                                                                                     self.num_future_frames, 7)
- L639 |             pred_list.append([pred_scores, pred_trajs])
- L641 |             # update
- L642 |             pred_waypoints = pred_trajs[:, :, :, 0:2]
- L643 |             dynamic_query_center = pred_trajs[:, :, -1, 0:2].contiguous().permute(1, 0,
- L644 |                                                                                   2)  # (num_query, num_center_objects, 2)
- L646 |         if self.use_place_holder:
- L647 |             raise NotImplementedError
- L649 |         assert len(pred_list) == self.num_decoder_layers
- L650 |         return pred_list

**F17 MTR.py: decoder loss, dense-prediction loss (first lines), get_loss, final prediction, tail of decoder forward**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py` sha256 260a16e5fd8a9cb6 file_lines=845
- L652 |     def get_decoder_loss(self, tb_pre_tag=''):
- L653 |         center_gt_trajs = self.forward_ret_dict['center_gt_trajs']
- L654 |         center_gt_trajs_mask = self.forward_ret_dict['center_gt_trajs_mask']
- L655 |         center_gt_final_valid_idx = self.forward_ret_dict['center_gt_final_valid_idx'].long()
- L656 |         assert center_gt_trajs.shape[-1] == 4
- L658 |         pred_list = self.forward_ret_dict['pred_list']
- L659 |         intention_points = self.forward_ret_dict['intention_points']  # (num_center_objects, num_query, 2)
- L661 |         num_center_objects = center_gt_trajs.shape[0]
- L662 |         center_gt_goals = center_gt_trajs[torch.arange(num_center_objects), center_gt_final_valid_idx,
- L663 |                           0:2]  # (num_center_objects, 2)
- L665 |         if not self.use_place_holder:
- L666 |             dist = (center_gt_goals[:, None, :] - intention_points).norm(dim=-1)  # (num_center_objects, num_query)
- L667 |             center_gt_positive_idx = dist.argmin(dim=-1)  # (num_center_objects)
- L674 |         for layer_idx in range(self.num_decoder_layers):
- L675 |             if self.use_place_holder:
- L676 |                 raise NotImplementedError
- L678 |             pred_scores, pred_trajs = pred_list[layer_idx]
- L679 |             assert pred_trajs.shape[-1] == 7
- L680 |             pred_trajs_gmm, pred_vel = pred_trajs[:, :, :, 0:5], pred_trajs[:, :, :, 5:7]
- L682 |             loss_reg_gmm, center_gt_positive_idx = loss_utils.nll_loss_gmm_direct(
- L683 |                 pred_scores=pred_scores, pred_trajs=pred_trajs_gmm,
- L684 |                 gt_trajs=center_gt_trajs[:, :, 0:2], gt_valid_mask=center_gt_trajs_mask,
- L685 |                 pre_nearest_mode_idxs=center_gt_positive_idx,
- L686 |                 timestamp_loss_weight=None, use_square_gmm=False,
- L687 |             )
- L689 |             pred_vel = pred_vel[torch.arange(num_center_objects), center_gt_positive_idx]
- L690 |             loss_reg_vel = F.l1_loss(pred_vel, center_gt_trajs[:, :, 2:4], reduction='none')
- L691 |             loss_reg_vel = (loss_reg_vel * center_gt_trajs_mask[:, :, None]).sum(dim=-1).sum(dim=-1)
- L693 |             loss_cls = F.cross_entropy(input=pred_scores, target=center_gt_positive_idx, reduction='none')
- L723 |     def get_dense_future_prediction_loss(self, tb_pre_tag='', tb_dict=None, disp_dict=None):
- L724 |         obj_trajs_future_state = self.forward_ret_dict['obj_trajs_future_state']
- L725 |         obj_trajs_future_mask = self.forward_ret_dict['obj_trajs_future_mask']
- L769 |     def get_loss(self, tb_pre_tag=''):
- L770 |         loss_decoder, tb_dict, disp_dict = self.get_decoder_loss(tb_pre_tag=tb_pre_tag)
- L771 |         loss_dense_prediction, tb_dict, disp_dict = self.get_dense_future_prediction_loss(tb_pre_tag=tb_pre_tag,
- L772 |                                                                                           tb_dict=tb_dict,
- L773 |                                                                                           disp_dict=disp_dict)
- L775 |         total_loss = loss_decoder + loss_dense_prediction
- L776 |         tb_dict[f'{tb_pre_tag}loss'] = total_loss.item()
- L777 |         disp_dict[f'{tb_pre_tag}loss'] = total_loss.item()
- L779 |         return total_loss, tb_dict, disp_dict
- L781 |     def generate_final_prediction(self, pred_list, batch_dict):
- L782 |         pred_scores, pred_trajs = pred_list[-1]
- L783 |         pred_scores = torch.softmax(pred_scores, dim=-1)  # (num_center_objects, num_query)
- L785 |         num_center_objects, num_query, num_future_timestamps, num_feat = pred_trajs.shape
- L786 |         if self.num_motion_modes != num_query:
- L787 |             assert num_query > self.num_motion_modes
- L788 |             pred_trajs_final, pred_scores_final, selected_idxs = motion_utils.batch_nms(
- L789 |                 pred_trajs=pred_trajs, pred_scores=pred_scores,
- L790 |                 dist_thresh=self.model_cfg.NMS_DIST_THRESH,
- L791 |                 num_ret_modes=self.num_motion_modes
- L792 |             )
- L793 |         else:
- L794 |             pred_trajs_final = pred_trajs
- L795 |             pred_scores_final = pred_scores
- L797 |         return pred_scores_final, pred_trajs_final
- L829 |         self.forward_ret_dict['pred_list'] = pred_list
- L830 |         batch_dict['pred_list'] = pred_list
- L832 |         self.forward_ret_dict['center_gt_trajs'] = input_dict['center_gt_trajs']
- L833 |         self.forward_ret_dict['center_gt_trajs_mask'] = input_dict['center_gt_trajs_mask']
- L834 |         self.forward_ret_dict['center_gt_final_valid_idx'] = input_dict['center_gt_final_valid_idx']
- L835 |         self.forward_ret_dict['obj_trajs_future_state'] = input_dict['obj_trajs_future_state']
- L836 |         self.forward_ret_dict['obj_trajs_future_mask'] = input_dict['obj_trajs_future_mask']
- L838 |         self.forward_ret_dict['center_objects_type'] = input_dict['center_objects_type']
- L840 |         if not self.training:
- L841 |             pred_scores, pred_trajs = self.generate_final_prediction(pred_list=pred_list, batch_dict=batch_dict)
- L842 |             batch_dict['pred_scores'] = pred_scores
- L843 |             batch_dict['pred_trajs'] = pred_trajs
- L845 |         return batch_dict

**F18 MTR_utils.py: build_mlps and the polyline encoder**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR_utils.py` sha256 226dbcf627123185 file_lines=99
- L24 | def build_mlps(c_in, mlp_channels=None, ret_before_act=False, without_norm=False):
- L25 |     layers = []
- L26 |     num_layers = len(mlp_channels)
- L28 |     for k in range(num_layers):
- L29 |         if k + 1 == num_layers and ret_before_act:
- L30 |             layers.append(nn.Linear(c_in, mlp_channels[k], bias=True))
- L31 |         else:
- L32 |             if without_norm:
- L33 |                 layers.extend([nn.Linear(c_in, mlp_channels[k], bias=True), nn.ReLU()])
- L34 |             else:
- L35 |                 layers.extend(
- L36 |                     [nn.Linear(c_in, mlp_channels[k], bias=False), nn.BatchNorm1d(mlp_channels[k]), nn.ReLU()])
- L37 |             c_in = mlp_channels[k]
- L39 |     return nn.Sequential(*layers)
- L42 | class PointNetPolylineEncoder(nn.Module):
- L43 |     def __init__(self, in_channels, hidden_dim, num_layers=3, num_pre_layers=1, out_channels=None):
- L44 |         super().__init__()
- L45 |         self.pre_mlps = build_mlps(
- L46 |             c_in=in_channels,
- L47 |             mlp_channels=[hidden_dim] * num_pre_layers,
- L48 |             ret_before_act=False
- L49 |         )
- L50 |         self.mlps = build_mlps(
- L51 |             c_in=hidden_dim * 2,
- L52 |             mlp_channels=[hidden_dim] * (num_layers - num_pre_layers),
- L53 |             ret_before_act=False
- L54 |         )
- L56 |         if out_channels is not None:
- L57 |             self.out_mlps = build_mlps(
- L58 |                 c_in=hidden_dim, mlp_channels=[hidden_dim, out_channels],
- L59 |                 ret_before_act=True, without_norm=True
- L60 |             )
- L61 |         else:
- L62 |             self.out_mlps = None
- L64 |     def forward(self, polylines, polylines_mask):
- L65 |         """
- L66 |         Args:
- L67 |             polylines (batch_size, num_polylines, num_points_each_polylines, C):
- L68 |             polylines_mask (batch_size, num_polylines, num_points_each_polylines):
- L70 |         Returns:
- L71 |         """
- L72 |         batch_size, num_polylines, num_points_each_polylines, C = polylines.shape
- L74 |         # pre-mlp
- L75 |         polylines_feature_valid = self.pre_mlps(polylines[polylines_mask])  # (N, C)
- L76 |         polylines_feature = polylines.new_zeros(batch_size, num_polylines, num_points_each_polylines,
- L77 |                                                 polylines_feature_valid.shape[-1])
- L78 |         polylines_feature[polylines_mask] = polylines_feature_valid
- L80 |         # get global feature
- L81 |         pooled_feature = polylines_feature.max(dim=2)[0]
- L82 |         polylines_feature = torch.cat(
- L83 |             (polylines_feature, pooled_feature[:, :, None, :].repeat(1, 1, num_points_each_polylines, 1)), dim=-1)
- L85 |         # mlp
- L86 |         polylines_feature_valid = self.mlps(polylines_feature[polylines_mask])
- L87 |         feature_buffers = polylines_feature.new_zeros(batch_size, num_polylines, num_points_each_polylines,
- L88 |                                                       polylines_feature_valid.shape[-1])
- L89 |         feature_buffers[polylines_mask] = polylines_feature_valid
- L91 |         if self.out_mlps is not None:
- L92 |             # max-pooling
- L93 |             feature_buffers = feature_buffers.max(dim=2)[0]  # (batch_size, num_polylines, C)
- L94 |             valid_mask = (polylines_mask.sum(dim=-1) > 0)
- L95 |             feature_buffers_valid = self.out_mlps(feature_buffers[valid_mask])  # (N, C)
- L96 |             feature_buffers = feature_buffers.new_zeros(batch_size, num_polylines, feature_buffers_valid.shape[-1])
- L97 |             feature_buffers[valid_mask] = feature_buffers_valid
- L99 |         return feature_buffers

**F19 motion_utils.py: batch_nms**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py` sha256 bc09a049815e5338 file_lines=120
- L12 | def batch_nms(pred_trajs, pred_scores, dist_thresh, num_ret_modes=6):
- L26 |     batch_size, num_modes, num_timestamps, num_feat_dim = pred_trajs.shape
- L28 |     sorted_idxs = pred_scores.argsort(dim=-1, descending=True)
- L29 |     bs_idxs_full = torch.arange(batch_size).type_as(sorted_idxs)[:, None].repeat(1, num_modes)
- L30 |     sorted_pred_scores = pred_scores[bs_idxs_full, sorted_idxs]
- L31 |     sorted_pred_trajs = pred_trajs[bs_idxs_full, sorted_idxs]  # (batch_size, num_modes, num_timestamps, 7)
- L32 |     sorted_pred_goals = sorted_pred_trajs[:, :, -1, :]  # (batch_size, num_modes, 7)
- L34 |     dist = (sorted_pred_goals[:, :, None, 0:2] - sorted_pred_goals[:, None, :, 0:2]).norm(dim=-1)
- L35 |     point_cover_mask = (dist < dist_thresh)
- L37 |     point_val = sorted_pred_scores.clone()  # (batch_size, N)
- L38 |     point_val_selected = torch.zeros_like(point_val)  # (batch_size, N)
- L40 |     ret_idxs = sorted_idxs.new_zeros(batch_size, num_ret_modes).long()
- L41 |     ret_trajs = sorted_pred_trajs.new_zeros(batch_size, num_ret_modes, num_timestamps, num_feat_dim)
- L42 |     ret_scores = sorted_pred_trajs.new_zeros(batch_size, num_ret_modes)
- L43 |     bs_idxs = torch.arange(batch_size).type_as(ret_idxs)
- L45 |     for k in range(num_ret_modes):
- L46 |         cur_idx = point_val.argmax(dim=-1)  # (batch_size)
- L47 |         ret_idxs[:, k] = cur_idx
- L49 |         new_cover_mask = point_cover_mask[bs_idxs, cur_idx]  # (batch_size, N)
- L50 |         point_val = point_val * (~new_cover_mask).float()  # (batch_size, N)
- L51 |         point_val_selected[bs_idxs, cur_idx] = -1
- L52 |         point_val += point_val_selected
- L54 |         ret_trajs[:, k] = sorted_pred_trajs[bs_idxs, cur_idx]
- L55 |         ret_scores[:, k] = sorted_pred_scores[bs_idxs, cur_idx]
- L57 |     bs_idxs = torch.arange(batch_size).type_as(sorted_idxs)[:, None].repeat(1, num_ret_modes)
- L59 |     ret_idxs = sorted_idxs[bs_idxs, ret_idxs]
- L60 |     return ret_trajs, ret_scores, ret_idxs

**F20 loss_utils.py: nearest-mode selection in the GMM loss**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/loss_utils.py` sha256 219ba3211cb22272 file_lines=67
- L28 |     batch_size = pred_scores.shape[0]
- L30 |     if pre_nearest_mode_idxs is not None:
- L31 |         nearest_mode_idxs = pre_nearest_mode_idxs
- L32 |     else:
- L33 |         distance = (pred_trajs[:, :, :, 0:2] - gt_trajs[:, None, :, :]).norm(dim=-1)
- L34 |         distance = (distance * gt_valid_mask[:, None, :]).sum(dim=-1)
- L36 |         nearest_mode_idxs = distance.argmin(dim=-1)
- L37 |     nearest_mode_bs_idxs = torch.arange(batch_size).type_as(nearest_mode_idxs)  # (batch_size, 2)
- L39 |     nearest_trajs = pred_trajs[nearest_mode_bs_idxs, nearest_mode_idxs]  # (batch_size, num_timestamps, 5)
- L40 |     res_trajs = gt_trajs - nearest_trajs[:, :, 0:2]  # (batch_size, num_timestamps, 2)

**F21 transformer/multi_head_attention_local.py: constructor and forward (docstring omitted)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/transformer/multi_head_attention_local.py` sha256 ef89127d05cce1be file_lines=226
- L44 |     def __init__(
- L45 |             self,
- L46 |             embed_dim,
- L47 |             num_heads,
- L48 |             dropout=0.0,
- L49 |             without_weight=False,
- L50 |             version='v2',
- L51 |             vdim=None
- L52 |     ):
- L53 |         super(MultiheadAttentionLocal, self).__init__()
- L54 |         self.embed_dim = embed_dim
- L55 |         self.vdim = vdim if vdim is not None else embed_dim
- L56 |         self.num_heads = num_heads
- L57 |         self.dropout = dropout
- L58 |         self.head_dim = embed_dim // num_heads
- L59 |         assert (
- L60 |                 self.head_dim * num_heads == self.embed_dim
- L61 |         ), "embed_dim must be divisible by num_heads"
- L63 | [C45]        assert version in ['v1', 'v2'], 'only attention_utils_v1 and attention_utils_v2 are available.'
- L64 |         # self.attention_utils = attention.__all__[version]
- L65 |         self.attention_version = version
- L152 |         total_query_len, embed_dim = query.size()
- L153 |         max_memory_len = index_pair.shape[1]
- L155 |         if vdim is None:
- L156 |             assert key.size() == value.size()
- L157 |             vdim = embed_dim
- L158 |             v_head_dim = self.head_dim
- L159 |         else:
- L160 |             v_head_dim = vdim // self.num_heads
- L161 |             assert v_head_dim * self.num_heads == vdim
- L163 |         scaling = float(self.head_dim) ** -0.5
- L165 |         # generate qkv features.
- L166 |         if not self.without_weight:
- L167 |             q = self._proj_qkv(query, 0, embed_dim)
- L168 |             q = q * scaling
- L169 |             k = self._proj_qkv(key, embed_dim, embed_dim * 2)
- L170 |             v = self._proj_qkv(value, embed_dim * 2, embed_dim * 3)
- L171 |         else:
- L172 |             q = query * scaling
- L173 |             k, v = key, value
- L175 |             # -1 in index_pair means this key not joining attention computation.
- L176 |         used_attn_mask = (index_pair == -1)  # Ignore the -1 pair.
- L177 |         if attn_mask is not None:
- L178 |             # attn_mask should have a shape as [total_query_size, max_memory_size]
- L179 |             attn_mask = attn_mask.to(torch.bool)
- L180 |             used_attn_mask = torch.logical_or(used_attn_mask, attn_mask)
- L182 |         q = q.contiguous().view(total_query_len, self.num_heads, self.head_dim)
- L183 |         k = k.contiguous().view(-1, self.num_heads, self.head_dim)
- L184 |         v = v.contiguous().view(-1, self.num_heads, v_head_dim)
- L186 |         # compute attention weight.
- L187 |         attn_output_weights = attention.__all__[self.attention_version].attention_weight_computation(
- L188 |             query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair,
- L189 |             q, k)  # total_query_len, max_memory_len, num_heads
- L190 |         assert list(attn_output_weights.size()) == [total_query_len, max_memory_len, self.num_heads]
- L192 |         if ctx_rpe_key is not None:
- L193 |             rpe_attn_weight = ctx_rpe_key(rpe_distance, k, scaling,
- L194 |                                           query_batch_cnt, key_batch_cnt,
- L195 |                                           index_pair_batch, index_pair)
- L196 |             attn_output_weights = attn_output_weights + rpe_attn_weight
- L197 |         if ctx_rpe_query is not None:
- L198 |             rpe_attn_weight = ctx_rpe_query(rpe_distance, q, 1.0, query_batch_cnt)
- L199 |             attn_output_weights = attn_output_weights + rpe_attn_weight
- L201 |         if relative_atten_weights is not None:
- L202 |             # relative_atten_weights: A float tensor with shape [total_query_num, max_memory_num, nhead]
- L203 |             attn_output_weights = attn_output_weights + relative_atten_weights
- L205 |         # attn_output_weights: [total_query_num, max_memory_num, nhead]
- L206 |         used_attn_mask = used_attn_mask.unsqueeze(-1).repeat(1, 1, self.num_heads).contiguous()
- L207 |         attn_output_weights.masked_fill_(used_attn_mask, float("-inf"))
- L208 |         attn_output_weights = F.softmax(attn_output_weights, dim=1)
- L209 |         attn_output_weights = F.dropout(attn_output_weights, p=self.dropout, training=self.training)
- L211 |         if ctx_rpe_value is not None:
- L212 |             attn_output = ctx_rpe_value(rpe_distance, attn_output_weights, v,
- L213 |                                         query_batch_cnt, key_batch_cnt,
- L214 |                                         index_pair_batch, index_pair)
- L215 |         else:
- L216 |             attn_output = attention.__all__[self.attention_version].attention_value_computation(
- L217 |                 query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair,
- L218 |                 attn_output_weights, v)
- L219 |         assert list(attn_output.size()) == [total_query_len, self.num_heads, v_head_dim]
- L221 |         attn_output = attn_output.view(total_query_len, vdim)
- L223 |         if self.out_proj is not None:
- L224 |             attn_output = F.linear(attn_output, self.out_proj.weight, self.out_proj.bias)
- L226 |         return attn_output, attn_output_weights.sum(dim=-1) / self.num_heads

**F22 transformer/transformer_encoder_layer.py: attention choice and forward_post**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/transformer/transformer_encoder_layer.py` sha256 d79f96d07568c456 file_lines=115
- L38 |         if self.use_local_attn:
- L39 |             self.self_attn = MultiheadAttentionLocal(d_model, nhead, dropout=dropout)
- L40 |         else:
- L41 |             self.self_attn = MultiheadAttention(d_model, nhead, dropout=dropout)
- L59 |     def forward_post(self,
- L60 |                      src,
- L61 |                      src_mask: Optional[Tensor] = None,
- L62 |                      src_key_padding_mask: Optional[Tensor] = None,
- L63 |                      pos: Optional[Tensor] = None,
- L64 |                      index_pair=None,
- L65 |                      query_batch_cnt=None,
- L66 |                      key_batch_cnt=None,
- L67 |                      index_pair_batch=None):
- L68 |         q = k = self.with_pos_embed(src, pos)
- L69 |         src2 = self.self_attn(q, k, value=src, attn_mask=src_mask,
- L70 |                               key_padding_mask=src_key_padding_mask,
- L71 |                               index_pair=index_pair, query_batch_cnt=query_batch_cnt,
- L72 |                               key_batch_cnt=key_batch_cnt, index_pair_batch=index_pair_batch)[0]
- L73 |         src = src + self.dropout1(src2)
- L74 |         src = self.norm1(src)
- L75 |         src2 = self.linear2(self.dropout(self.activation(self.linear1(src))))
- L76 |         src = src + self.dropout2(src2)
- L77 |         src = self.norm2(src)
- L78 |         return src

**F23 transformer/transformer_decoder_layer.py: attention choice and forward**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/transformer/transformer_decoder_layer.py` sha256 faa39a5bf83cd21d file_lines=215
- L26 |         super().__init__()
- L27 |         # Decoder Self-Attention
- L28 |         if not rm_self_attn_decoder:
- L29 |             self.sa_qcontent_proj = nn.Linear(d_model, d_model)
- L30 |             self.sa_qpos_proj = nn.Linear(d_model, d_model)
- L31 |             self.sa_kcontent_proj = nn.Linear(d_model, d_model)
- L32 |             self.sa_kpos_proj = nn.Linear(d_model, d_model)
- L33 |             self.sa_v_proj = nn.Linear(d_model, d_model)
- L34 |             self.self_attn = MultiheadAttention(d_model, nhead, dropout=dropout, vdim=d_model, without_weight=True)
- L36 |             self.norm1 = nn.LayerNorm(d_model)
- L37 |             self.dropout1 = nn.Dropout(dropout)
- L39 |         # Decoder Cross-Attention
- L40 |         self.ca_qcontent_proj = nn.Linear(d_model, d_model)
- L41 |         self.ca_qpos_proj = nn.Linear(d_model, d_model)
- L42 |         self.ca_kcontent_proj = nn.Linear(d_model, d_model)
- L43 |         self.ca_kpos_proj = nn.Linear(d_model, d_model)
- L44 |         self.ca_v_proj = nn.Linear(d_model, d_model)
- L45 |         self.ca_qpos_sine_proj = nn.Linear(d_model, d_model)
- L47 |         self.use_local_attn = use_local_attn
- L49 |         if self.use_local_attn:
- L50 |             self.cross_attn = MultiheadAttentionLocal(d_model * 2, nhead, dropout=dropout, vdim=d_model,
- L51 |                                                       without_weight=True)
- L52 |         else:
- L53 |             self.cross_attn = MultiheadAttention(d_model * 2, nhead, dropout=dropout, vdim=d_model, without_weight=True)
- L102 |         num_queries, bs, n_model = tgt.shape
- L103 |         # ========== Begin of Self-Attention =============
- L104 |         if not self.rm_self_attn_decoder:
- L105 |             # Apply projections here
- L106 |             # shape: num_queries x batch_size x 256
- L107 |             q_content = self.sa_qcontent_proj(tgt)  # target is the input of the first decoder layer. zero by default.
- L108 |             q_pos = self.sa_qpos_proj(query_pos)
- L109 |             k_content = self.sa_kcontent_proj(tgt)
- L110 |             k_pos = self.sa_kpos_proj(query_pos)
- L111 |             v = self.sa_v_proj(tgt)
- L113 |             num_queries, bs, n_model = q_content.shape
- L114 |             hw, _, _ = k_content.shape
- L116 |             q = q_content + q_pos
- L117 |             k = k_content + k_pos
- L119 |             tgt2 = self.self_attn(q, k, value=v, attn_mask=tgt_mask,
- L120 |                                   key_padding_mask=None)[0]
- L121 |             # ========== End of Self-Attention =============
- L123 |             tgt = tgt + self.dropout1(tgt2)
- L124 |             tgt = self.norm1(tgt)
- L126 |         if self.use_local_attn:
- L127 |             # Transform the queries to stack format
- L128 |             query_batch_cnt = torch.zeros_like(key_batch_cnt)
- L129 |             query_batch_cnt.fill_(num_queries)
- L131 |             query_pos = query_pos.permute(1, 0, 2).contiguous().view(-1, n_model)  # (B * num_q, C)
- L132 |             query_sine_embed = query_sine_embed.permute(1, 0, 2).contiguous().view(-1, n_model)  # (B * num_q, C)
- L133 |             tgt = tgt.permute(1, 0, 2).contiguous().view(-1, n_model)  # (B * num_q, C)
- L135 |         # ========== Begin of Cross-Attention =============
- L136 |         # Apply projections here
- L137 |         # shape: num_queries x batch_size x 256
- L138 |         q_content = self.ca_qcontent_proj(tgt)
- L140 |         if self.use_local_attn and memory_valid_mask is not None:
- L141 |             valid_memory = memory[memory_valid_mask]
- L143 |             k_content_valid = self.ca_kcontent_proj(valid_memory)
- L144 |             k_content = memory.new_zeros(memory.shape[0], k_content_valid.shape[-1])
- L145 |             k_content[memory_valid_mask] = k_content_valid
- L147 |             v_valid = self.ca_v_proj(valid_memory)
- L148 |             v = memory.new_zeros(memory.shape[0], v_valid.shape[-1])
- L149 |             v[memory_valid_mask] = v_valid
- L151 |             valid_pos = pos[memory_valid_mask]
- L152 |             k_pos_valid = self.ca_kpos_proj(valid_pos)
- L153 |             k_pos = pos.new_zeros(memory.shape[0], k_pos_valid.shape[-1])
- L154 |             k_pos[memory_valid_mask] = k_pos_valid
- L155 |         else:
- L156 |             k_content = self.ca_kcontent_proj(memory)
- L157 |             v = self.ca_v_proj(memory)
- L158 |             k_pos = self.ca_kpos_proj(pos)
- L160 |         # For the first decoder layer, we concatenate the positional embedding predicted from
- L161 |         # the object query (the positional embedding) into the original query (key) in DETR.
- L162 |         if is_first or self.keep_query_pos:
- L163 |             q_pos = self.ca_qpos_proj(query_pos)
- L164 |             q = q_content + q_pos
- L165 |             k = k_content + k_pos
- L166 |         else:
- L167 |             q = q_content
- L168 |             k = k_content
- L170 |         query_sine_embed = self.ca_qpos_sine_proj(query_sine_embed)
- L172 |         if self.use_local_attn:
- L173 |             num_q_all, n_model = q_content.shape
- L174 |             num_k_all, _ = k_content.shape
- L176 |             q = q.view(num_q_all, self.nhead, n_model // self.nhead)
- L177 |             query_sine_embed = query_sine_embed.view(num_q_all, self.nhead, n_model // self.nhead)
- L178 |             q = torch.cat([q, query_sine_embed], dim=-1).view(num_q_all, n_model * 2)
- L180 |             k = k.view(num_k_all, self.nhead, n_model // self.nhead)
- L181 |             k_pos = k_pos.view(num_k_all, self.nhead, n_model // self.nhead)
- L182 |             k = torch.cat([k, k_pos], dim=-1).view(num_k_all, n_model * 2)
- L184 |             assert num_q_all == len(index_pair)
- L186 |             tgt2 = self.cross_attn(
- L187 |                 query=q, key=k, value=v,
- L188 |                 index_pair=index_pair, query_batch_cnt=query_batch_cnt, key_batch_cnt=key_batch_cnt,
- L189 |                 index_pair_batch=index_pair_batch,
- L190 |                 attn_mask=None, vdim=n_model
- L191 |             )[0]
- L208 |         # ========== End of Cross-Attention =============
- L210 |         tgt = tgt + self.dropout2(tgt2)
- L211 |         tgt = self.norm2(tgt)
- L212 |         tgt2 = self.linear2(self.dropout(self.activation(self.linear1(tgt))))
- L213 |         tgt = tgt + self.dropout3(tgt2)
- L214 |         tgt = self.norm3(tgt)
- L215 |         return tgt

**F24 ops/attention/attention_utils_v2.py: the two autograd Functions (docstrings omitted)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/attention_utils_v2.py` sha256 e61e23b38f3d92f4 file_lines=196
- L5 | import torch
- L6 | from torch.autograd import Function, Variable
- L8 | try:
- L9 |     from unitraj.models.mtr.ops.attention import attention_cuda
- L10 | except ImportError:
- L11 |     try:
- L12 |         from attention import attention_cuda
- L13 |     except ImportError:
- L14 |         print("Cannot import attention_cuda for MTR. Please check the cuda compilation.")
- L15 |         pass
- L19 | class AttentionWeightComputation(Function):
- L29 |     @staticmethod
- L30 |     def forward(ctx,
- L31 |                 query_batch_cnt: torch.Tensor,
- L32 |                 key_batch_cnt: torch.Tensor,
- L33 |                 index_pair_batch: torch.Tensor,
- L34 |                 index_pair: torch.Tensor,
- L35 |                 query_features: torch.Tensor,
- L36 |                 key_features: torch.Tensor):
- L50 |         assert query_batch_cnt.is_contiguous()
- L51 |         assert key_batch_cnt.is_contiguous()
- L52 |         assert index_pair_batch.is_contiguous()
- L53 |         assert index_pair.is_contiguous()
- L54 |         assert query_features.is_contiguous()
- L55 |         assert key_features.is_contiguous()
- L57 |         b = query_batch_cnt.shape[0]
- L58 |         total_query_num, local_size = index_pair.size()
- L59 |         total_key_num, nhead, hdim = key_features.size()
- L61 |         # Need to ensure that every tensor in query features have an output.
- L62 |         assert total_query_num == query_features.shape[0]
- L64 |         output = torch.cuda.FloatTensor(total_query_num, local_size, nhead).zero_()
- L66 |         attention_cuda.attention_weight_computation_wrapper_v2(
- L67 |             b, total_query_num, local_size, total_key_num, nhead, hdim,
- L68 |             query_batch_cnt, key_batch_cnt, index_pair_batch,
- L69 |             index_pair, query_features, key_features,
- L70 |             output)
- L71 |         ctx.for_backwards = (
- L72 |             b, total_query_num, local_size, total_key_num, nhead, hdim,
- L73 |             query_batch_cnt, key_batch_cnt, index_pair_batch,
- L74 |             index_pair, query_features, key_features
- L75 |         )
- L76 |         return output
- L78 |     @staticmethod
- L79 |     def backward(ctx, grad_out: torch.Tensor):
- L88 |         (b, total_query_num, local_size, total_key_num, nhead, hdim,
- L89 |          query_batch_cnt, key_batch_cnt, index_pair_batch,
- L90 |          index_pair, query_features, key_features) = ctx.for_backwards
- L92 |         grad_query_features = Variable(torch.cuda.FloatTensor(
- L93 |             total_query_num, nhead, hdim).zero_())
- L94 |         grad_key_features = Variable(torch.cuda.FloatTensor(
- L95 |             total_key_num, nhead, hdim).zero_())
- L97 |         grad_out_data = grad_out.data.contiguous()
- L98 |         attention_cuda.attention_weight_computation_grad_wrapper_v2(
- L99 |             b, total_query_num, local_size, total_key_num, nhead, hdim,
- L100 |             query_batch_cnt, key_batch_cnt, index_pair_batch,
- L101 |             index_pair, query_features, key_features,
- L102 |             grad_out_data, grad_query_features.data, grad_key_features.data)
- L103 |         return None, None, None, None, grad_query_features, grad_key_features
- L106 | attention_weight_computation = AttentionWeightComputation.apply
- L109 | class AttentionValueComputation(Function):
- L119 |     @staticmethod
- L120 |     def forward(ctx,
- L121 |                 query_batch_cnt: torch.Tensor,
- L122 |                 key_batch_cnt: torch.Tensor,
- L123 |                 index_pair_batch: torch.Tensor,
- L124 |                 index_pair: torch.Tensor,
- L125 |                 attn_weight: torch.Tensor,
- L126 |                 value_features: torch.Tensor):
- L140 |         assert query_batch_cnt.is_contiguous()
- L141 |         assert key_batch_cnt.is_contiguous()
- L142 |         assert index_pair_batch.is_contiguous()
- L143 |         assert index_pair.is_contiguous()
- L144 |         assert attn_weight.is_contiguous()
- L145 |         assert value_features.is_contiguous()
- L147 |         b = query_batch_cnt.shape[0]
- L148 |         total_query_num, local_size = index_pair.size()
- L149 |         total_key_num, nhead, hdim = value_features.size()
- L151 |         # Need to ensure that every tensor in query features have an output.
- L152 |         assert total_query_num == attn_weight.shape[0]
- L154 |         output = torch.cuda.FloatTensor(total_query_num, nhead, hdim).zero_()
- L156 |         attention_cuda.attention_value_computation_wrapper_v2(
- L157 |             b, total_query_num, local_size, total_key_num, nhead, hdim,
- L158 |             query_batch_cnt, key_batch_cnt, index_pair_batch,
- L159 |             index_pair, attn_weight, value_features,
- L160 |             output)
- L161 |         ctx.for_backwards = (
- L162 |             b, total_query_num, local_size, total_key_num, nhead, hdim,
- L163 |             query_batch_cnt, key_batch_cnt, index_pair_batch,
- L164 |             index_pair, attn_weight, value_features
- L165 |         )
- L166 |         return output
- L168 |     @staticmethod
- L169 |     def backward(ctx, grad_out: torch.Tensor):
- L178 |         (b, total_query_num, local_size, total_key_num, nhead, hdim,
- L179 |          query_batch_cnt, key_batch_cnt, index_pair_batch,
- L180 |          index_pair, attn_weight, value_features) = ctx.for_backwards
- L182 |         grad_attn_weight = Variable(torch.cuda.FloatTensor(
- L183 |             total_query_num, local_size, nhead).zero_())
- L184 |         grad_value_features = Variable(torch.cuda.FloatTensor(
- L185 |             total_key_num, nhead, hdim).zero_())
- L187 |         grad_out_data = grad_out.data.contiguous()
- L188 |         attention_cuda.attention_value_computation_grad_wrapper_v2(
- L189 |             b, total_query_num, local_size, total_key_num, nhead, hdim,
- L190 |             query_batch_cnt, key_batch_cnt, index_pair_batch,
- L191 |             index_pair, attn_weight, value_features,
- L192 |             grad_out_data, grad_attn_weight.data, grad_value_features.data)
- L193 |         return None, None, None, None, grad_attn_weight, grad_value_features
- L196 | attention_value_computation = AttentionValueComputation.apply

**F25 ops/attention/src/attention_func_v2.cpp: input checks and the two weight wrappers**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_func_v2.cpp` sha256 98ab89d42e598953 file_lines=194
- L6 | #define CHECK_CUDA(x) do { \
- L7 |   if (!x.type().is_cuda()) { \
- L8 |     fprintf(stderr, "%s must be CUDA tensor at %s:%d\n", #x, __FILE__, __LINE__); \
- L9 |     exit(-1); \
- L10 |   } \
- L11 | } while (0)
- L12 | #define CHECK_CONTIGUOUS(x) do { \
- L13 |   if (!x.is_contiguous()) { \
- L14 |     fprintf(stderr, "%s must be contiguous tensor at %s:%d\n", #x, __FILE__, __LINE__); \
- L15 |     exit(-1); \
- L16 |   } \
- L17 | } while (0)
- L18 | #define CHECK_INPUT(x) CHECK_CUDA(x);CHECK_CONTIGUOUS(x)
- L21 | int attention_weight_computation_wrapper_v2(
- L22 |     int b, int total_query_num, int local_size, int total_key_num, int nhead, int hdim,
- L23 |     at::Tensor query_batch_cnt, at::Tensor key_batch_cnt, at::Tensor index_pair_batch,
- L24 |     at::Tensor index_pair, at::Tensor query_features, at::Tensor key_features,
- L25 |     at::Tensor output){
- L33 |     CHECK_INPUT(query_batch_cnt);
- L34 |     CHECK_INPUT(key_batch_cnt);
- L35 |     CHECK_INPUT(index_pair_batch);
- L36 |     CHECK_INPUT(index_pair);
- L37 |     CHECK_INPUT(query_features);
- L38 |     CHECK_INPUT(key_features);
- L40 |     CHECK_INPUT(output);
- L42 |     const int *query_batch_cnt_data = query_batch_cnt.data<int>();
- L43 |     const int *key_batch_cnt_data = key_batch_cnt.data<int>();
- L44 |     const int *index_pair_batch_data = index_pair_batch.data<int>();
- L45 |     const int *index_pair_data = index_pair.data<int>();
- L47 |     const float *query_features_data = query_features.data<float>();
- L48 |     const float *key_features_data = key_features.data<float>();
- L50 |     float *output_data = output.data<float>();
- L52 |     attention_weight_computation_launcher_v2(
- L53 |         b, total_query_num, local_size, total_key_num, nhead, hdim,
- L54 |         query_batch_cnt_data, key_batch_cnt_data, index_pair_batch_data,
- L55 |         index_pair_data, query_features_data, key_features_data,
- L56 |         output_data);
- L58 |     return 1;
- L62 | int attention_weight_computation_grad_wrapper_v2(
- L63 |     int b, int total_query_num, int local_size, int total_key_num, int nhead, int hdim,
- L64 |     at::Tensor query_batch_cnt, at::Tensor key_batch_cnt, at::Tensor index_pair_batch,
- L65 |     at::Tensor index_pair, at::Tensor query_features, at::Tensor key_features,
- L66 |     at::Tensor grad_out, at::Tensor grad_query_features, at::Tensor grad_key_features){
- L76 |     CHECK_INPUT(query_batch_cnt);
- L77 |     CHECK_INPUT(key_batch_cnt);
- L78 |     CHECK_INPUT(index_pair_batch);
- L79 |     CHECK_INPUT(index_pair);
- L80 |     CHECK_INPUT(query_features);
- L81 |     CHECK_INPUT(key_features);
- L83 |     CHECK_INPUT(grad_out);
- L84 |     CHECK_INPUT(grad_query_features);
- L85 |     CHECK_INPUT(grad_key_features);
- L87 |     const int *query_batch_cnt_data = query_batch_cnt.data<int>();
- L88 |     const int *key_batch_cnt_data = key_batch_cnt.data<int>();
- L89 |     const int *index_pair_batch_data = index_pair_batch.data<int>();
- L90 |     const int *index_pair_data = index_pair.data<int>();
- L92 |     const float *query_features_data = query_features.data<float>();
- L93 |     const float *key_features_data = key_features.data<float>();
- L95 |     float *grad_out_data = grad_out.data<float>();
- L96 |     float *grad_query_features_data = grad_query_features.data<float>();
- L97 |     float *grad_key_features_data = grad_key_features.data<float>();
- L99 |     attention_weight_computation_grad_launcher_v2(
- L100 |         b, total_query_num, local_size, total_key_num, nhead, hdim,
- L101 |         query_batch_cnt_data, key_batch_cnt_data, index_pair_batch_data,
- L102 |         index_pair_data, query_features_data, key_features_data,
- L103 |         grad_out_data, grad_query_features_data, grad_key_features_data);
- L105 |     return 1;

**F26 ops/attention/src/attention_weight_computation_kernel_v2.cu: forward kernel, backward kernel, launch lines**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu` sha256 75fb2f6c4c34d16b file_lines=290
- L10 | #define THREADS_PER_BLOCK 256
- L11 | #define DIVUP(m,n) ((m) / (n) + ((m) % (n) > 0))
- L15 | template <unsigned int d>
- L16 | __global__ void attention_weight_computation_forward_v2(
- L17 |     int b, int total_query_num, int local_size,
- L18 |     int total_key_num, int nhead, int hdim,
- L19 |     const int *query_batch_cnt, const int *key_batch_cnt, const int* index_pair_batch,
- L20 |     const int *index_pair,
- L21 |     const float *query_features, const float* key_features,
- L22 |     float *output) {
- L23 |     // dim3 blocks(total_query_num, nhead); dim3 threads(local_size);
- L32 |     int query_idx = blockIdx.x;
- L33 |     int head_idx = blockIdx.y;
- L34 |     int local_key_idx = threadIdx.x;
- L36 |     int index = query_idx * local_size + local_key_idx;
- L37 |     if (query_idx >= total_query_num ||
- L38 |         head_idx >= nhead ||
- L39 |         local_key_idx >= local_size) return;
- L41 |     // build shared query features.
- L42 |     __shared__ float shared_query_features[d];
- L43 |     for (int i = local_key_idx; i < hdim; i += blockDim.x){
- L44 |         shared_query_features[i] = query_features[
- L45 |             query_idx * nhead * hdim + head_idx * hdim + i];
- L46 |     }
- L47 |     __syncthreads();
- L49 |     if (index_pair[index] == -1){
- L50 |         // Ignore index.
- L51 |         return;
- L52 |     }
- L54 |     // get real key_idx.
- L55 |     int batch_idx = index_pair_batch[query_idx];
- L56 |     int key_start_idx = 0;
- L57 |     for (int i = 0; i < batch_idx; i++){
- L58 |         key_start_idx += key_batch_cnt[i];
- L59 |     }
- L60 |     key_start_idx += index_pair[index];
- L62 |     // get key features.
- L63 |     key_features += key_start_idx * nhead * hdim + head_idx * hdim;
- L64 |     output += index * nhead + head_idx;
- L66 |     float attn_weight = 0;
- L67 |     for (int i = 0; i < hdim; i++){
- L68 |         attn_weight += key_features[i] * shared_query_features[i];
- L69 |     }
- L70 |     output[0] = attn_weight;
- L71 | }
- L88 |     if (hdim > 100){
- L89 |         throw "hdim should be <= 150.";
- L90 |     }
- L92 |     dim3 blocks(total_query_num, nhead);
- L93 |     dim3 threads(local_size);
- L94 |     switch(hdim){  // switch hdim for utilizing different shared vectors.
- L95 |         case 16:
- L96 |             attention_weight_computation_forward_v2<16><<<blocks, threads>>>(
- L97 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L98 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L99 |                 index_pair, query_features, key_features,
- L100 |                 output);
- L101 |             break;
- L137 |         default:
- L138 |             attention_weight_computation_forward_v2<150><<<blocks, threads>>>(
- L139 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L140 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L141 |                 index_pair, query_features, key_features,
- L142 |                 output);
- L143 |             break;
- L144 |     }
- L145 | }
- L148 | template <unsigned int d>
- L149 | __global__ void attention_weight_computation_backward_v2(
- L150 |     int b, int total_query_num, int local_size,
- L151 |     int total_key_num, int nhead, int hdim,
- L152 |     const int *query_batch_cnt, const int *key_batch_cnt, const int* index_pair_batch,
- L153 |     const int *index_pair,
- L154 |     const float *query_features, const float* key_features,
- L155 |     float *grad_out, float * grad_query_features, float * grad_key_features) {
- L156 |     // dim3 blocks(total_query_num, nhead); dim3 threads(local_size);
- L167 |     int query_idx = blockIdx.x;
- L168 |     int head_idx = blockIdx.y;
- L169 |     int local_key_idx = threadIdx.x;
- L170 |     int index = query_idx * local_size + local_key_idx;
- L172 |     if (query_idx >= total_query_num ||
- L173 |         head_idx >= nhead ||
- L174 |         local_key_idx >= local_size) return;
- L176 |     // build shared query features.
- L177 |     __shared__ float shared_query_features[d];
- L178 |     __shared__ float shared_grad_query_features[d];
- L179 |     for (int i = local_key_idx; i < hdim; i += blockDim.x){
- L180 |         shared_query_features[i] = query_features[
- L181 |             query_idx * nhead * hdim + head_idx * hdim + i];
- L182 |         shared_grad_query_features[i] = 0;
- L183 |     }
- L184 |     __syncthreads();
- L186 |     if (index_pair[index] != -1){
- L187 |         int batch_idx = index_pair_batch[query_idx];
- L188 |         int key_start_idx = 0;
- L189 |         for (int i = 0; i < batch_idx; i++){
- L190 |             key_start_idx += key_batch_cnt[i];
- L191 |         }
- L192 |         key_start_idx += index_pair[index];
- L194 |         key_features += key_start_idx * nhead * hdim + head_idx * hdim;
- L195 |         grad_key_features += key_start_idx * nhead * hdim + head_idx * hdim;
- L197 |         float gradient = grad_out[index * nhead + head_idx];
- L198 |         for (int i = 0; i < hdim; i++){
- L199 |             atomicAdd(
- L200 |                 shared_grad_query_features + i,
- L201 |                 gradient * key_features[i]);
- L202 |             atomicAdd(
- L203 |                 grad_key_features + i,
- L204 |                 gradient * shared_query_features[i]);
- L205 |         }
- L206 |     }
- L207 |     __syncthreads();
- L209 |     grad_query_features += query_idx * nhead * hdim + head_idx * hdim;
- L210 |     for (int i = local_key_idx; i < hdim; i += blockDim.x){
- L211 |         grad_query_features[i] = shared_grad_query_features[i];
- L212 |     }
- L213 | }
- L232 |     if (hdim > 150){
- L233 |         throw "hdim should be <= 150.";
- L234 |     }
- L236 |     dim3 blocks(total_query_num, nhead);
- L237 |     dim3 threads(local_size);
- L239 |     switch(hdim){
- L240 |         case 16:
- L241 |             attention_weight_computation_backward_v2<16><<<blocks, threads>>>(
- L242 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L243 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L244 |                 index_pair, query_features, key_features,
- L245 |                 grad_out, grad_query_features, grad_key_features);
- L246 |             break;
- L282 |         default:
- L283 |             attention_weight_computation_backward_v2<150><<<blocks, threads>>>(
- L284 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L285 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L286 |                 index_pair, query_features, key_features,
- L287 |                 grad_out, grad_query_features, grad_key_features);
- L288 |             break;
- L289 |     }
- L290 | }

**F27 ops/attention/src/attention_value_computation_kernel_v2.cu: forward kernel, backward kernel, launch lines**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu` sha256 4c83a86e73b615a6 file_lines=292
- L15 | template <unsigned int d>
- L16 | __global__ void attention_value_computation_forward_v2(
- L17 |     int b, int total_query_num, int local_size,
- L18 |     int total_key_num, int nhead, int hdim,
- L19 |     const int *query_batch_cnt, const int *key_batch_cnt, const int* index_pair_batch,
- L20 |     const int *index_pair,
- L21 |     const float *attn_weight, const float* value_features,
- L22 |     float *output) {
- L23 |     // dim3 blocks(total_query_num, nhead); dim3 threads(hdim);
- L32 |     int query_idx = blockIdx.x;
- L33 |     int head_idx = blockIdx.y;
- L34 |     int hdim_idx = threadIdx.x;
- L35 |     if (query_idx >= total_query_num ||
- L36 |         head_idx >= nhead ||
- L37 |         hdim_idx >= hdim) return;
- L39 |     // get key_start_idx.
- L40 |     int batch_idx = index_pair_batch[query_idx];
- L41 |     int key_start_idx = 0;
- L42 |     for (int i = 0; i < batch_idx; i++){
- L43 |         key_start_idx += key_batch_cnt[i];
- L44 |     }
- L45 |     int cur_key_idx;
- L47 |     // get shared variables.
- L48 |     __shared__ float shared_attn_weight[d];  // d == local_size
- L49 |     __shared__ int shared_value_indices[d];
- L50 |     for (int i = hdim_idx; i < local_size; i += blockDim.x){
- L51 |         shared_attn_weight[i] = attn_weight[
- L52 |             query_idx * local_size * nhead + i * nhead + head_idx];
- L54 |         cur_key_idx = index_pair[query_idx * local_size + i];
- L55 |         if (cur_key_idx == -1){
- L56 |             shared_value_indices[i] = -1;
- L57 |             continue;
- L58 |         }
- L59 |         cur_key_idx += key_start_idx;
- L60 |         shared_value_indices[i] = cur_key_idx;
- L61 |     }
- L62 |     __syncthreads();
- L64 |     output += query_idx * nhead * hdim + head_idx * hdim + hdim_idx;
- L66 |     float attn_result = 0;
- L67 |     for (int i = 0; i < local_size; i++){
- L68 |         if (shared_value_indices[i] == -1) continue;
- L69 |         attn_result += shared_attn_weight[i] * value_features[
- L70 |             shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx];
- L71 |     }
- L72 |     output[0] = attn_result;
- L73 | }
- L90 |     dim3 blocks(total_query_num, nhead);
- L91 |     dim3 threads(hdim);
- L92 |     if (local_size > 512){
- L93 |         throw "local_size should be <= 512.";
- L94 |     }
- L96 |     switch (local_size){
- L97 |         case 16:
- L98 |             attention_value_computation_forward_v2<16><<<blocks, threads>>>(
- L99 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L100 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L101 |                 index_pair, attn_weight, value_features,
- L102 |                 output);
- L103 |             break;
- L139 |         default:
- L140 |             attention_value_computation_forward_v2<512><<<blocks, threads>>>(
- L141 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L142 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L143 |                 index_pair, attn_weight, value_features,
- L144 |                 output);
- L145 |             break;
- L146 |     }
- L147 | }
- L150 | template <unsigned int d> // d == local_size
- L151 | __global__ void attention_value_computation_backward_v2(
- L152 |     int b, int total_query_num, int local_size,
- L153 |     int total_key_num, int nhead, int hdim,
- L154 |     const int *query_batch_cnt, const int *key_batch_cnt, const int* index_pair_batch,
- L155 |     const int *index_pair,
- L156 |     const float *attn_weight, const float* value_features,
- L157 |     float *grad_out, float * grad_attn_weight, float * grad_value_features) {
- L158 |     // dim3 blocks(total_query_num, nhead); dim3 threads(hdim);
- L168 |     int query_idx = blockIdx.x;
- L169 |     int head_idx = blockIdx.y;
- L170 |     int hdim_idx = threadIdx.x;
- L171 |     if (query_idx >= total_query_num ||
- L172 |         head_idx >= nhead ||
- L173 |         hdim_idx >= hdim) return;
- L175 |     // get key_start_idx.
- L176 |     int batch_idx = index_pair_batch[query_idx];
- L177 |     int key_start_idx = 0;
- L178 |     for (int i = 0; i < batch_idx; i++){
- L179 |         key_start_idx += key_batch_cnt[i];
- L180 |     }
- L181 |     int cur_key_idx;
- L183 |     // get shared variables.
- L184 |     __shared__ float shared_attn_weight[d], shared_grad_attn_weight[d];  // d == local_size
- L185 |     __shared__ int shared_value_indices[d];
- L186 |     for (int i = hdim_idx; i < local_size; i += blockDim.x){
- L187 |         shared_attn_weight[i] = attn_weight[
- L188 |             query_idx * local_size * nhead + i * nhead + head_idx];
- L189 |         shared_grad_attn_weight[i] = 0;
- L191 |         cur_key_idx = index_pair[query_idx * local_size + i];
- L192 |         if (cur_key_idx == -1){
- L193 |             shared_value_indices[i] = -1;
- L194 |             continue;
- L195 |         }
- L196 |         cur_key_idx += key_start_idx;
- L197 |         shared_value_indices[i] = cur_key_idx;
- L198 |     }
- L199 |     __syncthreads();
- L201 |     float gradient = grad_out[query_idx * nhead * hdim + head_idx * hdim + hdim_idx];
- L202 |     for (int i = 0; i < local_size; i++){
- L203 |         if (shared_value_indices[i] == -1) continue;
- L204 |         atomicAdd(
- L205 |             shared_grad_attn_weight + i,
- L206 |             gradient * value_features[shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx]);
- L207 |         atomicAdd(
- L208 |             grad_value_features + shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx,
- L209 |             gradient * shared_attn_weight[i]);
- L210 |     }
- L211 |     __syncthreads();
- L213 |     for (int i = hdim_idx; i < local_size; i+=blockDim.x){
- L214 |         grad_attn_weight[query_idx * local_size * nhead + i * nhead + head_idx] = shared_grad_attn_weight[i];
- L215 |     }
- L216 | }
- L235 |     dim3 blocks(total_query_num, nhead);
- L236 |     dim3 threads(hdim);
- L237 |     if (local_size > 512){
- L238 |         throw "local_size should be <= 512.";
- L239 |     }
- L241 |     switch(local_size){
- L242 |         case 16:
- L243 |             attention_value_computation_backward_v2<16><<<blocks, threads>>>(
- L244 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L245 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L246 |                 index_pair, attn_weight, value_features,
- L247 |                 grad_out, grad_attn_weight, grad_value_features);
- L248 |             break;
- L284 |         default:
- L285 |            attention_value_computation_backward_v2<512><<<blocks, threads>>>(
- L286 |                 b, total_query_num, local_size, total_key_num, nhead, hdim,
- L287 |                 query_batch_cnt, key_batch_cnt, index_pair_batch,
- L288 |                 index_pair, attn_weight, value_features,
- L289 |                 grad_out, grad_attn_weight, grad_value_features);
- L290 |            break;
- L291 |     }
- L292 | }

**F28 ops/knn/knn_utils.py: the k-nearest-neighbour Functions**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/knn/knn_utils.py` sha256 16e07ded07a6e509 file_lines=87
- L7 | import torch
- L8 | from torch.autograd import Function
- L10 | try:
- L11 |     from unitraj.models.mtr.ops.knn import knn_cuda
- L12 | except ImportError:
- L13 |     try:
- L14 |         from knn import knn_cuda
- L15 |     except ImportError:
- L16 |         print("Cannot import knn_cuda for MTR. Please check the cuda compilation.")
- L17 |         pass
- L20 | class KNNBatch(Function):
- L21 |     @staticmethod
- L22 |     def forward(ctx, xyz, query_xyz, batch_idxs, query_batch_offsets, k):
- L55 | class KNNBatchMlogK(Function):
- L56 |     @staticmethod
- L57 |     def forward(ctx, xyz, query_xyz, batch_idxs, query_batch_offsets, k):
- L68 |         n = xyz.size(0)
- L69 |         m = query_xyz.size(0)
- L70 |         # assert k <= m
- L71 |         assert xyz.is_contiguous() and xyz.is_cuda
- L72 |         assert query_xyz.is_contiguous() and query_xyz.is_cuda
- L73 |         assert batch_idxs.is_contiguous() and batch_idxs.is_cuda
- L74 |         assert query_batch_offsets.is_contiguous() and query_batch_offsets.is_cuda
- L75 |         assert k <= 128
- L76 |         idx = torch.cuda.IntTensor(n, k).zero_()
- L78 |         knn_cuda.knn_batch_mlogk(xyz, query_xyz, batch_idxs, query_batch_offsets, idx, n, m, k)
- L80 |         return idx
- L82 |     @staticmethod
- L83 |     def backward(ctx, a=None):
- L84 |         return None, None, None, None, None
- L87 | knn_batch_mlogk = KNNBatchMlogK.apply

**F29 ops/knn/src/knn_gpu.cu: the mlogk kernel and its launcher**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/knn/src/knn_gpu.cu` sha256 9a71a879a785ef13 file_lines=183
- L11 | #define THREADS_PER_BLOCK 256
- L12 | #define DIVUP(m,n) ((m) / (n) + ((m) % (n) > 0))
- L60 | __global__ void knn_batch_mlogk_cuda_(int n, int m, int k, const float *__restrict__ xyz, const float *__restrict__ query_xyz, const int *__restrict__ batch_idxs, const int *__restrict__ query_batch_offsets, int *__restrict__ idx) {
- L61 |     int pt_idx = blockIdx.x * blockDim.x + threadIdx.x;
- L62 |     if (pt_idx >= n) return;
- L64 |     xyz += pt_idx * 3;
- L65 |     idx += pt_idx * k;
- L67 |     float ox = xyz[0];
- L68 |     float oy = xyz[1];
- L69 |     float oz = xyz[2];
- L71 |     float best[150];
- L72 |     int besti[150];
- L74 |     int heap_len = 0;
- L76 |     for(int i = 0; i <= k; i++){
- L77 |         best[i] = 1e20;
- L78 |         besti[i] = -1;
- L79 |     }
- L81 |     int batch_idx = batch_idxs[pt_idx];
- L82 |     int start = query_batch_offsets[batch_idx];
- L83 |     int end = query_batch_offsets[batch_idx + 1];
- L84 |     int temp_i;
- L85 |     float temp_f;
- L87 |     for (int i = start; i < end; ++i) {
- L88 |         float x = query_xyz[i * 3 + 0];
- L89 |         float y = query_xyz[i * 3 + 1];
- L90 |         float z = query_xyz[i * 3 + 2];
- L91 |         float d2 = (ox - x) * (ox - x) + (oy - y) * (oy - y) + (oz - z) * (oz - z);
- L93 |         if (heap_len < k){
- L94 |             heap_len++;
- L95 |             best[heap_len] = d2;
- L96 |             besti[heap_len] = i - start;
- L97 |             int cur_idx = heap_len, fa_idx = cur_idx >> 1;
- L99 |             while (fa_idx > 0){
- L100 |                 if (best[cur_idx] < best[fa_idx]) break;
- L102 |                 temp_i = besti[cur_idx]; besti[cur_idx] = besti[fa_idx]; besti[fa_idx] = temp_i;
- L103 |                 temp_f = best[cur_idx]; best[cur_idx] = best[fa_idx]; best[fa_idx] = temp_f;
- L104 |                 cur_idx = fa_idx;
- L105 |                 fa_idx = cur_idx >> 1;
- L106 |             }
- L107 |         }
- L108 |         else{
- L109 |             if (d2 > best[1]) continue;
- L110 |             best[1] = d2; besti[1] = i - start;
- L112 |             int cur_idx = 1, son_idx;
- L113 |             while (cur_idx <= k){
- L114 |                 son_idx = cur_idx << 1;
- L115 |                 if (son_idx > k) break;
- L116 |                 if (son_idx + 1 <= k && best[son_idx] < best[son_idx + 1]){
- L117 |                     son_idx++;
- L118 |                 }
- L120 |                 if (son_idx <= k && best[cur_idx] < best[son_idx]){
- L121 |                     temp_i = besti[cur_idx]; besti[cur_idx] = besti[son_idx]; besti[son_idx] = temp_i;
- L122 |                     temp_f = best[cur_idx]; best[cur_idx] = best[son_idx]; best[son_idx] = temp_f;
- L123 |                 }
- L124 |                 else break;
- L125 |                 cur_idx = son_idx;
- L126 |             }
- L127 |         }
- L128 |     }
- L130 |     for(int i = 1; i <= k; i++){
- L131 |         idx[i - 1] = besti[i];
- L132 |     }
- L133 |     // delete [] best;
- L134 |     // delete [] besti;
- L135 | }
- L163 | void knn_batch_mlogk_cuda(int n, int m, int k, const float *xyz, const float *query_xyz, const int *batch_idxs, const int *query_batch_offsets, int *idx, cudaStream_t stream) {
- L164 |     // param xyz: (n, 3), float
- L165 |     // param query_xyz: (m, 3), float
- L166 |     // param batch_idxs: (n), int
- L167 |     // param query_batch_offsets: (B + 1), int, offsets[-1] = m
- L168 |     // param idx: (n, k), int
- L170 |     cudaError_t err;
- L172 |     dim3 blocks(DIVUP(n, THREADS_PER_BLOCK));  // blockIdx.x(col), blockIdx.y(row)
- L173 |     dim3 threads(THREADS_PER_BLOCK);
- L175 |     knn_batch_mlogk_cuda_<<<blocks, threads, 0, stream>>>(n, m, k, xyz, query_xyz, batch_idxs, query_batch_offsets, idx);
- L176 |     // cudaDeviceSynchronize();  // for using printf in kernel function
- L178 |     err = cudaGetLastError();
- L179 |     if (cudaSuccess != err) {
- L180 |         fprintf(stderr, "CUDA kernel failed : %s\n", cudaGetErrorString(err));
- L181 |         exit(-1);
- L182 |     }
- L183 | }

**F30 ops/knn/src/knn.cpp: the mlogk wrapper**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/knn/src/knn.cpp` sha256 dcc7301828d1783a file_lines=39
- L28 | void knn_batch_mlogk(at::Tensor xyz_tensor, at::Tensor query_xyz_tensor, at::Tensor batch_idxs_tensor, at::Tensor query_batch_offsets_tensor, at::Tensor idx_tensor, int n, int m, int k){
- L30 |     const float *query_xyz = query_xyz_tensor.data<float>();
- L31 |     const float *xyz = xyz_tensor.data<float>();
- L32 |     const int *batch_idxs = batch_idxs_tensor.data<int>();
- L33 |     const int *query_batch_offsets = query_batch_offsets_tensor.data<int>();
- L34 |     int *idx = idx_tensor.data<int>();
- L36 |     cudaStream_t stream = at::cuda::getCurrentCUDAStream();
- L38 |     knn_batch_mlogk_cuda(n, m, k, xyz, query_xyz, batch_idxs, query_batch_offsets, idx, stream);
- L39 | }

**F31 ops/attention/src/attention_value_computation_kernel.cu (v1): forward kernel**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel.cu` sha256 6aee4304c452fde8 file_lines=170
- L17 | __global__ void attention_value_computation_forward(
- L18 |     int b, int total_query_num, int local_size,
- L19 |     int total_key_num, int nhead, int hdim,
- L20 |     const int *query_batch_cnt, const int *key_batch_cnt, const int* index_pair_batch,
- L21 |     const int *index_pair,
- L22 |     const float *attn_weight, const float* value_features,
- L23 |     float *output) {
- L33 |     int index = blockIdx.x * blockDim.x + threadIdx.x;
- L34 |     int head_idx = blockIdx.y;
- L35 |     int hdim_idx = blockIdx.z;
- L36 |     if (index >= total_query_num * local_size ||
- L37 |         head_idx >= nhead ||
- L38 |         hdim_idx >= hdim) return;
- L40 |     if (index_pair[index] == -1){
- L41 |         // Ignore index.
- L42 |         return;
- L43 |     }
- L45 |     int query_idx = index / local_size;
- L46 |     int batch_idx = index_pair_batch[query_idx];
- L47 |     int key_start_idx = 0;
- L48 |     for (int i = 0; i < batch_idx; i++){
- L49 |         key_start_idx += key_batch_cnt[i];
- L50 |     }
- L52 |     // 1. Obtain value features.
- L53 |     key_start_idx += index_pair[index];
- L54 |     value_features += key_start_idx * nhead * hdim + head_idx * hdim + hdim_idx;
- L55 |     // 2. Obtain attention weight.
- L56 |     attn_weight += index * nhead + head_idx;
- L57 |     // 3. Do dot product.
- L58 |     output += query_idx * nhead * hdim + head_idx * hdim + hdim_idx;
- L59 |     atomicAdd(
- L60 |         output,
- L61 |         attn_weight[0] * value_features[0]);
- L62 | }

**F32 ops/attention/src/attention_weight_computation_kernel.cu (v1): forward kernel**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel.cu` sha256 3872e85bc35c8b82 file_lines=169
- L17 | __global__ void attention_weight_computation_forward(
- L18 |     int b, int total_query_num, int local_size,
- L19 |     int total_key_num, int nhead, int hdim,
- L20 |     const int *query_batch_cnt, const int *key_batch_cnt, const int* index_pair_batch,
- L21 |     const int *index_pair,
- L22 |     const float *query_features, const float* key_features,
- L23 |     float *output) {
- L33 |     int index = blockIdx.x * blockDim.x + threadIdx.x;
- L34 |     int head_idx = blockIdx.y;
- L35 |     int hdim_idx = blockIdx.z;
- L36 |     if (index >= total_query_num * local_size ||
- L37 |         head_idx >= nhead ||
- L38 |         hdim_idx >= hdim) return;
- L40 |     if (index_pair[index] == -1){
- L41 |         // Ignore index.
- L42 |         return;
- L43 |     }
- L45 |     int query_idx = index / local_size;
- L46 |     int batch_idx = index_pair_batch[query_idx];
- L47 |     int key_start_idx = 0;
- L48 |     for (int i = 0; i < batch_idx; i++){
- L49 |         key_start_idx += key_batch_cnt[i];
- L50 |     }
- L52 |     // 1. Obtain key features.
- L53 |     key_start_idx += index_pair[index];
- L54 |     key_features += key_start_idx * nhead * hdim + head_idx * hdim + hdim_idx;
- L55 |     // 2. Obtain query features.
- L56 |     query_features += query_idx * nhead * hdim + head_idx * hdim + hdim_idx;
- L57 |     // 3. Obtain output position.
- L58 |     output += index * nhead + head_idx;
- L59 |     atomicAdd(
- L60 |         output,
- L61 |         query_features[0] * key_features[0]);
- L62 | }

**F33 ops/attention/__init__.py (whole file)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/__init__.py` sha256 02374bc6caa6b78f file_lines=11
- L1 | """
- L2 | Mostly copy-paste from https://github.com/dvlab-research/DeepVision3D/blob/master/EQNet/eqnet/ops/attention
- L3 | """
- L5 | from . import attention_utils
- L6 | from . import attention_utils_v2
- L8 | __all__ = {
- L9 |     'v1': attention_utils,
- L10 |     'v2': attention_utils_v2,
- L11 | }

**F34 upstream UniTraj train.py (whole file)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/train.py` sha256 1e1cdb74b5c1899f file_lines=72
- L1 | import pytorch_lightning as pl
- L2 | import torch
- L4 | torch.set_float32_matmul_precision('medium')
- L5 | from pytorch_lightning.loggers import WandbLogger
- L6 | from torch.utils.data import DataLoader
- L7 | from models import build_model
- L8 | from datasets import build_dataset
- L9 | from utils.utils import set_seed, find_latest_checkpoint
- L10 | from pytorch_lightning.callbacks import ModelCheckpoint  # Import ModelCheckpoint
- L11 | import hydra
- L12 | from omegaconf import OmegaConf
- L13 | import os
- L16 | @hydra.main(version_base=None, config_path="configs", config_name="config")
- L17 | def train(cfg):
- L18 |     set_seed(cfg.seed)
- L19 |     OmegaConf.set_struct(cfg, False)  # Open the struct
- L20 |     cfg = OmegaConf.merge(cfg, cfg.method)
- L22 |     model = build_model(cfg)
- L24 |     train_set = build_dataset(cfg)
- L25 |     val_set = build_dataset(cfg, val=True)
- L27 |     train_batch_size = max(cfg.method['train_batch_size'] // len(cfg.devices),  1)
- L28 |     eval_batch_size = max(cfg.method['eval_batch_size'] // len(cfg.devices), 1)
- L30 |     call_backs = []
- L32 |     checkpoint_callback = ModelCheckpoint(
- L33 |         monitor='val/brier_fde',  # Replace with your validation metric
- L34 |         filename='{epoch}-{val/brier_fde:.2f}',
- L35 |         save_top_k=1,
- L36 |         mode='min',  # 'min' for loss/error, 'max' for accuracy
- L37 |         dirpath=f'./unitraj_ckpt/{cfg.exp_name}'
- L38 |     )
- L40 |     call_backs.append(checkpoint_callback)
- L42 |     train_loader = DataLoader(
- L43 |         train_set, batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False,
- L44 |         collate_fn=train_set.collate_fn)
- L46 |     val_loader = DataLoader(
- L47 |         val_set, batch_size=eval_batch_size, num_workers=cfg.load_num_workers, shuffle=False, drop_last=False,
- L48 |         collate_fn=train_set.collate_fn)
- L50 |     trainer = pl.Trainer(
- L51 |         max_epochs=cfg.method.max_epochs,
- L52 |         logger=None if cfg.debug else WandbLogger(project="unitraj", name=cfg.exp_name, id=cfg.exp_name),
- L53 |         devices=1 if cfg.debug else cfg.devices,
- L54 |         gradient_clip_val=cfg.method.grad_clip_norm,
- L55 |         # accumulate_grad_batches=cfg.method.Trainer.accumulate_grad_batches,
- L56 |         accelerator="cpu" if cfg.debug else "gpu",
- L57 |         profiler="simple",
- L58 |         strategy="auto" if cfg.debug else "ddp",
- L59 |         callbacks=call_backs
- L60 |     )
- L62 |     # automatically resume training
- L63 |     if cfg.ckpt_path is None and not cfg.debug:
- L64 |         # Pattern to match all .ckpt files in the base_path recursively
- L65 |         search_pattern = os.path.join('./unitraj', cfg.exp_name, '**', '*.ckpt')
- L66 |         cfg.ckpt_path = find_latest_checkpoint(search_pattern)
- L68 |     trainer.fit(model=model, train_dataloaders=train_loader, val_dataloaders=val_loader, ckpt_path=cfg.ckpt_path)
- L71 | if __name__ == '__main__':
- L72 |     train()

**F35 UniTraj setup.py at the repository root (whole file)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/setup.py` sha256 ea727787ce461883 file_lines=52
- L1 | import os
- L3 | from setuptools import find_packages, setup
- L4 | from torch.utils.cpp_extension import BuildExtension, CUDAExtension
- L7 | def make_cuda_ext(name, module, sources):
- L8 |     cuda_ext = CUDAExtension(
- L9 |         name='%s.%s' % (module, name),
- L10 |         sources=[os.path.join(*module.split('.'), src) for src in sources]
- L11 |     )
- L12 |     return cuda_ext
- L15 | if __name__ == '__main__':
- L16 |     setup(
- L17 |         name='UniTraj',
- L18 |         version=1.0,
- L19 |         description='A Unified Framework for Scalable Vehicle Trajectory Prediction',
- L20 |         author='Lan Feng',
- L21 |         author_email='fenglan18@outlook.com',
- L22 |         license='Apache License 2.0',
- L23 |         packages=find_packages(exclude=['tools', 'data', 'output']),
- L24 |         cmdclass={
- L25 |             'build_ext': BuildExtension,
- L26 |         },
- L28 |         ext_modules=[
- L29 |             make_cuda_ext(
- L30 |                 name='knn_cuda',
- L31 |                 module='unitraj.models.mtr.ops.knn',
- L32 |                 sources=[
- L33 |                     'src/knn.cpp',
- L34 |                     'src/knn_gpu.cu',
- L35 |                     'src/knn_api.cpp',
- L36 |                 ],
- L37 |             ),
- L38 |             make_cuda_ext(
- L39 |                 name='attention_cuda',
- L40 |                 module='unitraj.models.mtr.ops.attention',
- L41 |                 sources=[
- L42 |                     'src/attention_api.cpp',
- L43 |                     'src/attention_func_v2.cpp',
- L44 |                     'src/attention_func.cpp',
- L45 |                     'src/attention_value_computation_kernel_v2.cu',
- L46 |                     'src/attention_value_computation_kernel.cu',
- L47 |                     'src/attention_weight_computation_kernel_v2.cu',
- L48 |                     'src/attention_weight_computation_kernel.cu',
- L49 |                 ],
- L50 |             ),
- L51 |         ],
- L52 |     )

**F36 run record of the CL417 M_X v3 run fetched from server 241: the torch entry (path and digest lines not excerpted)**
source `T5/cl645_cl417_mx_v3_terminal/originals_3030/run_record.json` sha256 2d2390111e51a1c1 file_lines=1154
- L509 |    "torch": {
- L511 |     "metadata_version": "2.11.0+cu128",
- L514 |     "version_attribute": "2.11.0+cu128"

**F37 text extracted with pdftotext from the Beyond Accuracy paper PDF kept in our refs folder: appendix A.1**
source `T5/cl649_three_model_tech_survey/refs/ba_pdftotext_layout.txt` sha256 a95c6ab2e5cf773a file_lines=2141
- L862 | A     Experimental Settings and Reproducibility
- L864 | A.1   Models and training
- L866 | All five models are trained from scratch within the UniTraj framework [11]; key hyperparameters
- L867 | are listed in Table 2. All models share a common data interface with max_num_agents = 32,
- L868 | map_range = 150 (100 on AV2), and max_num_roads = 256.
- L871 | Table 2: Key training hyperparameters for the five evaluated models. The Layers column denotes
- L872 | encoder/decoder depth (DeMo is a Mamba–Transformer hybrid, marked “hybrid”).
- L873 |                Model             Hidden   Layers   Heads        LR           Batch   Epochs
- L874 |                                                                    −3
- L875 |                DeMo               128     hybrid      8      3×10            128       60
- L876 |                ForecastMAE        128      4/4        8      1×10−3          128      100
- L877 |                Wayformer          256      2/8        4      1×10−4          128      150
- L878 |                AutoBot            128      2/2       16     7.5×10−4         128      100
- L879 |                MTR                256      6/6        8      1×10−4          256       40
- L882 | ForecastMAE first runs MAE pretraining and then fine-tunes the forecasting head. MTR uses a
- L883 | precomputed file of 64 cluster centers as intention queries. The remaining three models are trained
- L884 | [C46]with the trajectory loss only, without any pretraining. Training and LOO inference are performed on
- L885 | a single NVIDIA RTX A6000 GPU (48 GB). LOO scores and all analysis code are available from
- L886 | our project page: https://beyond-accuracy.github.io/; per-model checkpoints will be added
- L887 | there.

**M1 operator keyword scan of every .py/.cu/.cpp/.h file under unitraj/models/mtr (machine-generated; code reading, nothing was run; comment lines skipped; dropout and atomicAdd are counted in M3 and M2)**
pattern: `cumsum|scatter|index_add|index_put|\.gather\(|bincount|interpolate|grid_sample|\.topk\(|argsort|\.sort\(|kthvalue|median|unique|repeat_interleave|embedding_bag|put_\(|masked_scatter|masked_fill|nonzero|\[[^\]]*mask[^\]]*\]|Upsample|max_pool|histc|searchsorted|cdist|BatchNorm|nn\.GRU|nn\.LSTM|\.max\(dim|\.min\(dim|torch\.max\(|argmax|argmin|\[torch\.arange|cross_entropy|F\.pad`
- models/mtr/MTR.py L179 | x_stack = x_stack_full[x_mask_stack]
- models/mtr/MTR.py L180 | x_pos_stack = x_pos_stack_full[x_mask_stack]
- models/mtr/MTR.py L181 | batch_idxs = batch_idxs_full[x_mask_stack]
- models/mtr/MTR.py L208 | ret_full_feature[x_mask_stack] = output
- models/mtr/MTR.py L220 | obj_trajs, obj_trajs_mask = input_dict['obj_trajs'], input_dict['obj_trajs_mask']
- models/mtr/MTR.py L221 | map_polylines, map_polylines_mask = input_dict['map_polylines'], input_dict['map_polylines_mask']
- models/mtr/MTR.py L262 | center_objects_feature = obj_polylines_feature[torch.arange(num_center_objects), track_index_to_predict]
- models/mtr/MTR.py L267 | batch_dict['obj_mask'] = obj_valid_mask
- models/mtr/MTR.py L268 | batch_dict['map_mask'] = map_valid_mask
- models/mtr/MTR.py L414 | obj_pos_valid = obj_pos[obj_mask][..., 0:2]
- models/mtr/MTR.py L415 | obj_feature_valid = obj_feature[obj_mask]
- models/mtr/MTR.py L434 | ret_obj_feature[obj_mask] = obj_feature_valid
- models/mtr/MTR.py L437 | ret_pred_dense_future_trajs[obj_mask] = pred_dense_trajs_valid
- models/mtr/MTR.py L530 | map_pos[~map_mask] = 10000000.0
- models/mtr/MTR.py L537 | base_topk_dist, base_map_idxs = base_dist.topk(k=min(num_polylines, num_base_polylines), dim=-1,
- models/mtr/MTR.py L543 | base_map_idxs = F.pad(base_map_idxs, pad=(0, num_base_polylines - base_map_idxs.shape[-1]),
- models/mtr/MTR.py L548 | dynamic_dist = dynamic_dist.min(dim=-1)[0]  # (num_center_objects, num_query, num_polylines)
- models/mtr/MTR.py L550 | dynamic_topk_dist, dynamic_map_idxs = dynamic_dist.topk(k=min(num_polylines, num_waypoint_polylines), dim=-1,
- models/mtr/MTR.py L554 | dynamic_map_idxs = F.pad(dynamic_map_idxs, pad=(0, num_waypoint_polylines - dynamic_map_idxs.shape[-1]),
- models/mtr/MTR.py L561 | sorted_idxs = collected_idxs.sort(dim=-1)[0]
- models/mtr/MTR.py L566 | sorted_idxs[~duplicate_mask] = -1
- models/mtr/MTR.py L654 | center_gt_trajs_mask = self.forward_ret_dict['center_gt_trajs_mask']
- models/mtr/MTR.py L662 | center_gt_goals = center_gt_trajs[torch.arange(num_center_objects), center_gt_final_valid_idx,
- models/mtr/MTR.py L667 | center_gt_positive_idx = dist.argmin(dim=-1)  # (num_center_objects)
- models/mtr/MTR.py L689 | pred_vel = pred_vel[torch.arange(num_center_objects), center_gt_positive_idx]
- models/mtr/MTR.py L693 | loss_cls = F.cross_entropy(input=pred_scores, target=center_gt_positive_idx, reduction='none')
- models/mtr/MTR.py L725 | obj_trajs_future_mask = self.forward_ret_dict['obj_trajs_future_mask']
- models/mtr/MTR.py L801 | obj_feature, obj_mask, obj_pos = batch_dict['obj_feature'], batch_dict['obj_mask'], batch_dict['obj_pos']
- models/mtr/MTR.py L802 | map_feature, map_mask, map_pos = batch_dict['map_feature'], batch_dict['map_mask'], batch_dict['map_pos']
- models/mtr/MTR.py L809 | obj_feature_valid = self.in_proj_obj(obj_feature[obj_mask])
- models/mtr/MTR.py L811 | obj_feature[obj_mask] = obj_feature_valid
- models/mtr/MTR.py L813 | map_feature_valid = self.in_proj_map(map_feature[map_mask])
- models/mtr/MTR.py L815 | map_feature[map_mask] = map_feature_valid
- models/mtr/MTR.py L833 | self.forward_ret_dict['center_gt_trajs_mask'] = input_dict['center_gt_trajs_mask']
- models/mtr/MTR.py L836 | self.forward_ret_dict['obj_trajs_future_mask'] = input_dict['obj_trajs_future_mask']
- models/mtr/MTR_utils.py L36 | [nn.Linear(c_in, mlp_channels[k], bias=False), nn.BatchNorm1d(mlp_channels[k]), nn.ReLU()])
- models/mtr/MTR_utils.py L75 | polylines_feature_valid = self.pre_mlps(polylines[polylines_mask])  # (N, C)
- models/mtr/MTR_utils.py L78 | polylines_feature[polylines_mask] = polylines_feature_valid
- models/mtr/MTR_utils.py L81 | pooled_feature = polylines_feature.max(dim=2)[0]
- models/mtr/MTR_utils.py L86 | polylines_feature_valid = self.mlps(polylines_feature[polylines_mask])
- models/mtr/MTR_utils.py L89 | feature_buffers[polylines_mask] = polylines_feature_valid
- models/mtr/MTR_utils.py L93 | feature_buffers = feature_buffers.max(dim=2)[0]  # (batch_size, num_polylines, C)
- models/mtr/MTR_utils.py L95 | feature_buffers_valid = self.out_mlps(feature_buffers[valid_mask])  # (N, C)
- models/mtr/MTR_utils.py L97 | feature_buffers[valid_mask] = feature_buffers_valid
- models/mtr/loss_utils.py L36 | nearest_mode_idxs = distance.argmin(dim=-1)
- models/mtr/motion_utils.py L28 | sorted_idxs = pred_scores.argsort(dim=-1, descending=True)
- models/mtr/motion_utils.py L46 | cur_idx = point_val.argmax(dim=-1)  # (batch_size)
- models/mtr/motion_utils.py L86 | cur_ade = dist_error.min(dim=-1)[0].mean().item()
- models/mtr/motion_utils.py L116 | pred_trajs=pred_trajs[type_mask, :, :, 0:2].detach(),
- models/mtr/motion_utils.py L117 | gt_trajs=gt_trajs[type_mask], gt_valid_mask=gt_trajs_mask[type_mask]
- models/mtr/transformer/multi_head_attention.py L518 | attn_mask = F.pad(attn_mask, (0, 1))
- models/mtr/transformer/multi_head_attention.py L520 | key_padding_mask = F.pad(key_padding_mask, (0, 1))
- models/mtr/transformer/multi_head_attention.py L554 | attn_mask = F.pad(attn_mask, (0, 1))
- models/mtr/transformer/multi_head_attention.py L556 | key_padding_mask = F.pad(key_padding_mask, (0, 1))
- models/mtr/transformer/multi_head_attention.py L572 | attn_mask = attn_mask.masked_fill(key_padding_mask, float("-inf"))
- models/mtr/transformer/multi_head_attention.py L577 | new_attn_mask.masked_fill_(attn_mask, float("-inf"))
- models/mtr/transformer/multi_head_attention_local.py L207 | attn_output_weights.masked_fill_(used_attn_mask, float("-inf"))
- models/mtr/transformer/transformer_decoder_layer.py L141 | valid_memory = memory[memory_valid_mask]
- models/mtr/transformer/transformer_decoder_layer.py L145 | k_content[memory_valid_mask] = k_content_valid
- models/mtr/transformer/transformer_decoder_layer.py L149 | v[memory_valid_mask] = v_valid
- models/mtr/transformer/transformer_decoder_layer.py L151 | valid_pos = pos[memory_valid_mask]
- models/mtr/transformer/transformer_decoder_layer.py L154 | k_pos[memory_valid_mask] = k_pos_valid
- M1 total: files_scanned=30 hit_lines=62

**M2 every line containing atomicAdd in the .cu files under unitraj/models/mtr, with the kernel function it sits in (machine-generated)**
- models/mtr/ops/attention/src/attention_value_computation_kernel.cu L59 | in kernel attention_value_computation_forward
- models/mtr/ops/attention/src/attention_value_computation_kernel.cu L137 | in kernel attention_value_computation_backward
- models/mtr/ops/attention/src/attention_value_computation_kernel.cu L140 | in kernel attention_value_computation_backward
- models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu L204 | in kernel attention_value_computation_backward_v2
- models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu L207 | in kernel attention_value_computation_backward_v2
- models/mtr/ops/attention/src/attention_weight_computation_kernel.cu L59 | in kernel attention_weight_computation_forward
- models/mtr/ops/attention/src/attention_weight_computation_kernel.cu L136 | in kernel attention_weight_computation_backward
- models/mtr/ops/attention/src/attention_weight_computation_kernel.cu L139 | in kernel attention_weight_computation_backward
- models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu L199 | in kernel attention_weight_computation_backward_v2
- models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu L202 | in kernel attention_weight_computation_backward_v2
- M2 count: models/mtr/ops/attention/src/attention_value_computation_kernel.cu atomicAdd_lines=3
- M2 count: models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu atomicAdd_lines=2
- M2 count: models/mtr/ops/attention/src/attention_weight_computation_kernel.cu atomicAdd_lines=3
- M2 count: models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu atomicAdd_lines=2
- M2 count: models/mtr/ops/knn/src/knn_gpu.cu atomicAdd_lines=0

**M3 autograd Function subclasses; lines containing the token "deterministic" (any case); lines containing "dropout" (any case); same file set as M1 (machine-generated)**
- models/mtr/ops/attention/attention_utils.py L20 | class AttentionWeightComputation(Function):
- models/mtr/ops/attention/attention_utils.py L110 | class AttentionValueComputation(Function):
- models/mtr/ops/attention/attention_utils_v2.py L19 | class AttentionWeightComputation(Function):
- models/mtr/ops/attention/attention_utils_v2.py L109 | class AttentionValueComputation(Function):
- models/mtr/ops/knn/knn_utils.py L20 | class KNNBatch(Function):
- models/mtr/ops/knn/knn_utils.py L55 | class KNNBatchMlogK(Function):
- M3 total: files_scanned=30 lines_with_deterministic=0 lines_with_dropout=51 in_files=5

**M4 the two local clones: git HEAD, blob ids under unitraj/models/mtr, and a line diff of unitraj/configs/method/MTR.yaml (machine-generated)**
- UniTraj clone HEAD dea7c7447bb5ea68d907ef7e6f50cbcad80e7476
- Beyond Accuracy clone HEAD 6432c5996e7700051f8b2b62020d8bfa0a38d363
- models/mtr files: unitraj_clone=32 beyond_accuracy_clone=32 same_blob=32 missing_in_beyond_accuracy=0 missing_in_unitraj=0 different_blob=0
- yaml diff | --- UniTraj/MTR.yaml
- yaml diff | +++ beyond_accuracy/MTR.yaml
- yaml diff | @@ -24 +24 @@
- yaml diff | -  INTENTION_POINTS_FILE: 'models/mtr/cluster_64_center_dict_6s.pkl'
- yaml diff | +  INTENTION_POINTS_FILE: 'unitraj/models/mtr/cluster_64_center_dict_6s.pkl'
- yaml diff | @@ -55,3 +55,3 @@
- yaml diff | -max_num_agents: 64
- yaml diff | -map_range: 100
- yaml diff | -max_num_roads: 768
- yaml diff | +max_num_agents: 32
- yaml diff | +map_range: 150
- yaml diff | +max_num_roads: 256
- yaml diff | @@ -70,2 +69,0 @@

```claims
C01 | sha | T5\cl665_mtr_reproducibility_packet_r4\build_excerpts_cl665.py | c7f2f47bedab63b7f6fa47d126be4bb66319d95c7c7a7628206dfb885114c048
C02 | sha | T5\cl665_mtr_reproducibility_packet_r4\EXCERPTS_CL665_run2.md | b67f5598fa7a0016c5b1618f4cdd7681929eadda1c3c53bf9053e2bdfeffc225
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
C16 | output | T5\cl665_mtr_reproducibility_packet_r4\EXCERPTS_CL665_run2.md | regex unitraj_clone=32 beyond_accuracy_clone=32 same_blob=32 missing_in_beyond_accuracy=0 missing_in_unitraj=0 different_blob=0 | exactly 1
C17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 7 | contains "NUM_OF_ATTN_NEIGHBORS: 7"
C18 | output | T5\cl665_mtr_reproducibility_packet_r4\EXCERPTS_CL665_run2.md | regex M3 total: files_scanned=30 lines_with_deterministic=0 | exactly 1
C19 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 30 | contains "NUM_BASE_MAP_POLYLINES: 256"
C20 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 31 | contains "NUM_WAYPOINT_MAP_POLYLINES: 128"
C21 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 24 | contains "cluster_64_center_dict_6s.pkl"
C22 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 23 | contains "NUM_MOTION_MODES: 6"
C23 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 38 | contains "NMS_DIST_THRESH: 2.5"
C24 | output | T5\cl665_mtr_reproducibility_packet_r4\EXCERPTS_CL665_run2.md | regex M1 total: files_scanned=30 | exactly 1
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
C35 | line | T5\cl117_port_entry\rev11\src\entry_determinism.py | 6 | contains "torch.cuda; CUDA RNG handlin"
C36 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 10 | contains "v3 与 v2 的 100 个 epoch 检查点逐位比"
C37 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 16 | contains "## 二 对第 2 条"
C38 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 19 | contains "entry_checkpoint.py:248-254"
C39 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 20 | contains "entry_checkpoint.py:34-38, 3"
C40 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 21 | contains "是模型源码（unitraj 的 base_dataset"
C41 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 22 | contains "- 运行名、运行 ID、分支 ID、检查点名、续训来源在"
C42 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 24 | contains "**，与 CL589 的 E5′ 相同。它被允许的前提，"
C43 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 33 | contains "两臂记录到的初始参数直接互相比较：逐参数摘要与状态文件，"
C44 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 10 | contains "- S4 两臂记录到的初始参数直接互相比较（逐参数摘要与"
C45 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\transformer\multi_head_attention_local.py | 63 | contains "assert version in ['v1', 'v2"
C46 | line | T5\cl649_three_model_tech_survey\refs\ba_pdftotext_layout.txt | 884 | contains "with the trajectory loss onl"
```
