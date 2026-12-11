# CL660 consultation packet: accepting MTR training when a custom CUDA attention operator sits on the gradient path

Tier 1 - If this packet is incomplete or slanted, the acceptance rule for MTR training is set on a wrong basis and several days of training are wasted; recovered by the pre-launch check before MTR training starts.
Action: none
Written 2026-11-27 20:39 by the reviewer session of the project. Recipients: two independent reviewers, one reached through an API call and one through the project owner. Inputs: this file alone; the excerpts F01 to F18 in section 6 were read from the named files by the script [C01] and stored as [C02]. Write target: none, the answer goes in the body of your reply. Downstream: the project owner rules on how MTR training is accepted. Possible spend: one model call per reviewer.

## 0 How to answer

Answer the five questions of section 5 in the body of your reply. Do not write files and do not call tools. For every statement say what it rests on: an excerpt (give its F number), general knowledge of PyTorch or CUDA (name the version you assume), or conjecture. Close with a list of facts you needed and did not find in this packet.

## 1 The study and where MTR enters

The paper sentence this serves: "Under a fixed budget the hindsight gain from choosing which surrounding agents a predictor sees is unreliable, and the mechanism behind it (the sign of a gain is set by the projection of the output shift on the error direction; the gain of one replacement is close to additive) holds on five models, two of which do not come from the UniTraj code base."

- Every model is trained by us from scratch with three seeds. Each model works on a fixed roster: the ego vehicle is the prediction target and the K nearest surrounding agents fill the model's slots. Three kinds of action act on the roster (delete one agent, replace one by an agent outside the roster, permute the order), and each action is one more forward pass. The main metric is the top-1 ADE of the ego over +0.1 s to +3.0 s at 10 Hz (F12).
- AutoBot, Wayformer and MTR are to be trained on both nuPlan and WOMD; DenseTNT and NDPNet on WOMD first (F13b).
- MTR is taken from the UniTraj implementation at the commit our AutoBot training loads. The 32 files under its models/mtr directory are byte-identical to those of the public repository of the paper "Beyond Accuracy" (Park et al., NeurIPS 2026) (F18). The MTR configuration in our commit sets 40 epochs (F04); Table 2 of that paper also lists 40 epochs for MTR (the table is not excerpted here).
- The owner proposes 40 epochs per seed on a server with A100 cards (F13).
- All readings on a model are taken from forward passes of one stored checkpoint in evaluation mode: the baseline and every action variant. For Wayformer the registered checkpoint is the final epoch (F03). The same is intended for MTR; nothing is registered for MTR yet.

## 2 The reproducibility rule now in force, and what bit-level comparison has been used for

- The owner's ruling of 2026-10-30 for the training entry (F01, original Chinese). In English: strict deterministic mode is adopted and registered as an explicit deviation; where a deterministic algorithm is not supported the run raises an error and stops; it may not be downgraded to a warning, and nobody may register an exception by themselves and continue; the actual hardware and software versions, precision, random sources, loader and sampler settings and process-level environment variables are bound; the switches are not a guarantee across environments.
- How our training entry enforces it for AutoBot (F02).
- The requirement as we state it to executors: two independent launches of the same configuration give bit-identical checkpoints (F12). The Wayformer plan carries the same test on stand-in labels before the real fit (F03).
- This rule is enforced in the AutoBot training entry (F02) and written into the Wayformer plan (F03). A training entry for MTR has not been written.
- What a bit-level comparison of checkpoints has been used for so far (F10): in the exposure-retraining experiment on AutoBot, one arm was retrained after a change to the entry that adds recording of the initial parameters, and each of its 100 per-epoch checkpoints was compared bit for bit with the earlier run of the same arm; one metadata path was declared in advance as allowed to differ [C03]; no development-set score of either arm was computed before all 100 comparisons had passed.
- Whether MTR will get an exposure-retraining arm of its own is undecided (F14).

## 3 Code facts about MTR (read from the code; nothing was run by us)

- The encoder and part of the decoder use local attention through a compiled CUDA extension, version v2 by default (F05, F04).
- Forward kernels: the weight kernel writes one output element per thread (F06); the value kernel sums over the local neighbours in loop order inside one thread and writes one element (F07).
- Backward kernels: both add gradients with atomicAdd into buffers that several threads write (F06, F07). In the weight kernel grad_key_features is indexed by key, and one key can be a neighbour of several queries; in the value kernel grad_value_features is indexed by the value token in the same way.
- The extension is built by the repository's setup script. It is not a PyTorch built-in operator.
- Other operators on the MTR path found by a keyword scan (F17): boolean-mask reads and boolean-mask writes of feature tensors, topk, sort, argsort, max pooling over points, BatchNorm1d in the polyline encoders, dropout 0.1 in attention and feed-forward layers, and a second compiled extension for k-nearest-neighbour search that supplies the neighbour indices. Which of these raise an error and which stay silent under strict deterministic mode on the target PyTorch build has not been checked.
- PyTorch on the server that trained AutoBot is 2.11.0+cu128 (F09). The version on the server proposed for MTR has not been read.
- The upstream training script is shown in F08 for reference; our own entry replaces it. Under distributed strategies the sample order has to be established from the bound Lightning version (F11).

## 4 What has not been measured

- We have not run any MTR training step, forward or backward.
- Whether two independent launches give different checkpoints, and how large a difference would be, is unknown.
- Whether repeated evaluation forwards of one checkpoint agree bit for bit is unknown.
- An earlier code survey concluded that MTR training cannot reach bit-identical checkpoints with the present operator. That conclusion is an inference from the kernels in F06 and F07.

## 5 Questions

1. If two independent MTR trainings do not give bit-identical checkpoints, which sentences of the paper or which checks lose their protection, and which are unaffected?
2. Given the facts above, which checkable conditions would be sufficient as a replacement for "bit-identical checkpoints"? What is missing?
3. Is there an implementation that makes the backward pass deterministic without changing the forward values? What are its costs and risks?
4. Which other operators on the MTR path raise an error or are silently non-deterministic under strict deterministic mode? How can this be established before training?
5. What should be measured before training, and how, so that this matter is settled before any evaluation label is read?

## 6 Excerpts (machine-generated by [C01]; "L" is the line number in the named file)

**F01 owner ruling 2026-10-30 14:03 (verbatim, item 1)**
source `T5/cl86_training_gate_prep/RULINGS_2026-10-30_1403_entrypoint_rules.md` sha256 d516e78159d0d75a
- L9 | 采用严格确定性模式，作为显式偏离登记；确定性算法不支持就报错停止，不能自动降为 warning 或自行登记例外后继续。还要绑定实际软硬件版本、精度、随机源、DataLoader／sampler 设置及该版本所需的进程级环境变量。几个开关并不是跨环境保证。[PyTorch 官方说明](https://docs.pytorch.org/docs/main/generated/torch.use_deterministic_algorithms.html)

**F02 our training entry (AutoBot line): how strict mode is enforced**
source `T5/cl117_port_entry/rev11/src/entry_determinism.py` sha256 62a54dc1960694a6
- L49 | torch.use_deterministic_algorithms(True, warn_only=False)
- L50 | torch.backends.cudnn.deterministic = True
- L51 | torch.backends.cudnn.benchmark = False
- L59 | if torch.is_deterministic_algorithms_warn_only_enabled():
- L60 | raise DeterminismRefused('deterministic algorithms were downgraded to warn_only')
- L61 | if torch.backends.cudnn.benchmark or not torch.backends.cudnn.deterministic:

**F03 Wayformer replication plan v1.0: numeric gates, training budget, double launch**
source `T5/cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md` sha256 405f50ad76e8516c
- L3 | **范围与签署。** AutoBot（K=14）承担主确认研究。Wayformer（K=31）本次只登记 nuPlan，覆盖同一批录制的两轮清单，暴露重训按 §2.3 的明确裁定除外。两模型逐项并列，差异只收窄结论。负责人裁定“现在只登记 nuPlan；WOMD 以后单独登记，并标明登记时已经知道哪些结果”。〔A:88；V:16–32；Late:12,19；R0049:13,24〕 本文件为第二份冻结候选稿。负责人批准本文件的确切字节，并将其 SHA-256 推送至外部时间戳仓库后，计划方告冻结。
- L318 | | 数值门与名义带 | T5 重复前向轨迹≤1e−5 m、分差≤1e−6、Top-1 相同；置换／批次翻转≤1e−3 m 且 Top-1 相同。评估 highest、确定性。概率加权用存储概率，和偏离 1 超过 1e−6 即停。nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0。各读数保留其登记水平与单位。 | 规则固定；本模型重新验收，不以另一模型通过替代。A:79–81,133–143；A1:27；X:122。 |
- L319 | | 训练预算、运行身份 | nuPlan 100→150 epoch，最后一轮，原生 AdamW eps=1e−4、OneCycleLR max_lr=2e−4，按 epoch 步进，pct_start=.02，div_factor=100，final_div_factor=10。换本模型 checkpoint、配置／缓存／工具／列／账本摘要。数据构建的无标签试跑报告实测显存后、训练启动前锁定 batch、精度及训练主机；workers 等设置见 Open 5；训练精度与评估 highest 分开。 | G2:7–9；V:55–58；RD:48–66；OUT:187–193。 |
- L365 | > 真实拟合之前，先在替身标签上启动两次，两次的输出摘要须逐位相同。

**F04 MTR config in the UniTraj commit we use**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/configs/method/MTR.yaml` sha256 f16b755b1880588a
- L7 | NUM_OF_ATTN_NEIGHBORS: 7
- L18 | DROPOUT_OF_ATTN: 0.1
- L19 | USE_LOCAL_ATTN: True
- L41 | max_epochs: 40
- L42 | learning_rate: 0.0001
- L43 | learning_rate_sched: [ 22, 24, 26, 28 ]
- L51 | train_batch_size: 256 #32 #128
- L55 | max_num_agents: 64

**F05 local attention uses the v2 CUDA op by default**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/transformer/multi_head_attention_local.py` sha256 ef89127d05cce1be
- L50 | version='v2',

**F06 v2 attention-weight kernel: forward write and backward accumulation**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu` sha256 75fb2f6c4c34d16b
- L70 | output[0] = attn_weight;
- L197 | float gradient = grad_out[index * nhead + head_idx];
- L198 | for (int i = 0; i < hdim; i++){
- L199 | atomicAdd(
- L200 | shared_grad_query_features + i,
- L201 | gradient * key_features[i]);
- L202 | atomicAdd(
- L203 | grad_key_features + i,
- L204 | gradient * shared_query_features[i]);
- L205 | }

**F07 v2 attention-value kernel: forward sum and backward accumulation**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu` sha256 4c83a86e73b615a6
- L66 | float attn_result = 0;
- L67 | for (int i = 0; i < local_size; i++){
- L68 | if (shared_value_indices[i] == -1) continue;
- L69 | attn_result += shared_attn_weight[i] * value_features[
- L70 | shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx];
- L71 | }
- L72 | output[0] = attn_result;
- L201 | float gradient = grad_out[query_idx * nhead * hdim + head_idx * hdim + hdim_idx];
- L202 | for (int i = 0; i < local_size; i++){
- L203 | if (shared_value_indices[i] == -1) continue;
- L204 | atomicAdd(
- L205 | shared_grad_attn_weight + i,
- L206 | gradient * value_features[shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx]);
- L207 | atomicAdd(
- L208 | grad_value_features + shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx,
- L209 | gradient * shared_attn_weight[i]);
- L210 | }

**F08 upstream UniTraj train.py (seed, loader, strategy, precision, checkpoint monitor)**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/train.py` sha256 1e1cdb74b5c1899f
- L4 | torch.set_float32_matmul_precision('medium')
- L18 | set_seed(cfg.seed)
- L32 | checkpoint_callback = ModelCheckpoint(
- L33 | monitor='val/brier_fde',  # Replace with your validation metric
- L34 | filename='{epoch}-{val/brier_fde:.2f}',
- L35 | save_top_k=1,
- L36 | mode='min',  # 'min' for loss/error, 'max' for accuracy
- L42 | train_loader = DataLoader(
- L43 | train_set, batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False,
- L44 | collate_fn=train_set.collate_fn)
- L58 | strategy="auto" if cfg.debug else "ddp",

**F09 torch version recorded by our AutoBot run on server 241 (server 142 not read)**
source `T5/cl645_cl417_mx_v3_terminal/originals_3030/run_record.json` sha256 2d2390111e51a1c1
- L511 | "metadata_version": "2.11.0+cu128",

**F10 owner ruling 2026-11-23 on CL417 (v3 vs v2 checkpoint comparison) and the registered sequence**
source `T5/cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md` sha256 c94b227dda02c612
- L10 | 2. "v3 与 v2 的 100 个 epoch 检查点逐位比较，只用无标签的内容。[C04]预期的差异路径事先写定（记录运行名和代码摘要的那几个字段）。出现任何别的差异就停下，两个都不评分，由你裁定，不允许自行选一个。"
- L24 | 因此事先写定：**v3 与 v2 的每个检查点，`deep_compare`（登记版本、登记的 `VOLATILE_PATHS`）下[C05]唯一允许的差异路径是 `$.cl89_meta.binding_config_sha256`**，与 CL589 的 E5′ 相同。它被允许的前提，是脚本生成的 v2→v3 配置差异清单只含名字与目录（与 CL587 的 v1→v2 同类）；若修订需要在配置里加字段，该字段必须出现在这份清单里，并由审查方在起动前逐条确认。`$.cl89_meta.source_sha256` 不在允许之列：它若不同，说明模型源码不同，按第 2 条停下。
- L30 | | S1 | 先跑 v3，再跑 M_Y；v3 每发布一个检查点，就与 v2 的同 epoch 检查点比较一次（只读）。出现第二节以外的差异，立即报告，由用户决定是否停 v3 | 记录代码若改变训练，最早在 v3 的头几个 epoch 就能发现，而不是三天后，也不在发现之前先花掉 M_Y 的三天 | 否：先跑 M_Y。M_Y 没有可对照的孪生运行，记录代码的影响要等 v3 跑完才能看出 |
- L31 | | S2 | v3 对 v2 的 100 个 epoch 比较通过之前，两臂都不做任何 dev 评分 | 防止在看过 M_Y 分数之后再裁定 v3 的差异，避免按结果挑选 | 否：M_Y 跑完就评分。若随后 v3 出现差异，裁定时已经见过 M_Y 的分数 |
- L34 | | S5 | 除检查点外，v3 与 v2 的全部步记录与曝光记录逐行比较（413,700 行，无标签；口径同 CL587 的 E3、E4） | 比 100 个检查点更细：能定位到第一处分歧发生在哪一步 | 否：只比检查点。分歧只能定位到 epoch |

**F11 owner ruling 2026-10-30 13:57 on sample order under distributed strategies**
source `T5/cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md` sha256 23f4994a9b0f4316
- L21 | 但你另一句"DataLoader 没传 shuffle，所以每个 epoch 顺序相同"仍不能成立。Lightning 在分布式策略下可能替换 sampler；须核最终 strategy、sampler、shuffle、set_epoch、drop_last 和种子，才能描述实际顺序。服务器版本尚未核出，先不作结论。[Lightning 官方说明](https://lightning.ai/docs/pytorch/2.0.5/api/lightning.pytorch.trainer.trainer.Trainer)

**F12 our practice as given to the survey executor (roster, actions, metric, determinism requirement)**
source `T5/cl649_three_model_tech_survey/DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md` sha256 77404f5f2ee6085c
- L15 | - 每个模型由我们自己训练，同一批训练记录，三颗种子；每个模型在一份固定名单上工作：以 ego 为预测目标，周围对象按距离取最近的 K 个，K 是该模型流水线的固定槽数（AutoBot 为 14，Wayformer 为 31）。
- L16 | - 实验动作有三种，都作用在这份名单上：删除名单里的一个对象；用名单之外的一个对象替换名单里的一个；调换名单内的次序。每做一次动作重跑一次前向。
- L17 | - 主指标：ego 在 +0.1 至 +3.0 秒的 Top-1 ADE（模型自己给概率最高的那条轨迹），10 Hz。
- L18 | - 数据集：nuPlan（主）与 WOMD（跨数据集）。我们现有流水线建在 UniTraj 之上。
- L19 | - 训练入口有确定性要求：同配置两次独立启动，检查点逐位相同。

**F13 owner 2026-11-27 20:20 (server, epochs) and 20:29 (which models on which dataset)**
source `T5/cl656_third_model_line_handoff/HANDOFF_THIRD_MODEL_LINE_20261127.md` sha256 351fe393a0b004dd
- L16 | - “MTR如果只像Beyond Accuracy那样每个种子只训练40个epoch的话，可以在142那台，用A100训练，显存够的情况下，说不定还能和wayformer的训练共卡。”

**F13b**
source `T5/cl659_supplement_to_cl656/SUPPLEMENT_01_TO_CL656_HANDOFF.md` sha256 b4869794a7d147ee
- L9 | “我确认：AutoBot、Wayformer、MTR 在 nuPlan 和 WOMD 上都训；DenseTNT 和 NDPNet 先只在 WOMD 上训，有时间再考虑它们的 nuPlan 训练。”

**F14 exposure retraining for MTR: recorded as undecided**
source `T5/cl656_third_model_line_handoff/HANDOFF_THIRD_MODEL_LINE_20261127.md` sha256 351fe393a0b004dd
- L25 | - 包要自足。每个事实带原始出处（文件与行，由脚本从原文件读出，不手抄）。至少包含：负责人 10-30 的裁定原话与它的出处；AutoBot 与 Wayformer 现行的确定性登记条款；MTR 两个自编核前向与反向的代码事实；MTR 路径上其余可能不受确定性开关管辖或会在严格模式下报错的算子清单（读代码列出，标明未实测）；我们在 MTR 上取读数的方式；CL417 用过的逐轮检查点逐位比对是什么、用来证明什么；暴露重训是否计划纳入 MTR（未定，照实写未定）；不对称方案。

**F15 MTR forward: token filtering, KNN, write-back, valid mask, eval output**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py` sha256 260a16e5fd8a9cb6
- L52 | output['predicted_probability'] = mode_probs  # #[B, c]
- L53 | output['predicted_trajectory'] = out_dists  # [B, c, T, 5] to be able to parallelize code
- L54 | else:
- L55 | output['predicted_probability'] = out_dict['pred_scores']  # #[B, c]
- L179 | x_stack = x_stack_full[x_mask_stack]
- L187 | index_pair = knn_utils.knn_batch_mlogk(
- L188 | x_pos_stack, x_pos_stack, batch_idxs, batch_offsets, num_of_neighbors
- L189 | )  # (num_valid_elems, K)
- L208 | ret_full_feature[x_mask_stack] = output
- L240 | obj_valid_mask = (obj_trajs_mask.sum(dim=-1) > 0)  # (num_center_objects, num_objects)
- L783 | pred_scores = torch.softmax(pred_scores, dim=-1)  # (num_center_objects, num_query)

**F16 MTR polyline encoder MLP uses BatchNorm; pooling**
source `T5/cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR_utils.py` sha256 226dbcf627123185
- L36 | [nn.Linear(c_in, mlp_channels[k], bias=False), nn.BatchNorm1d(mlp_channels[k]), nn.ReLU()])
- L93 | feature_buffers = feature_buffers.max(dim=2)[0]  # (batch_size, num_polylines, C)

**F17 keyword scan of every .py/.cu/.cpp file under models/mtr (machine-generated; code reading, nothing was run)**
pattern: (see the script [C01])
- models/mtr/MTR.py L110 | dropout=self.model_cfg.get('DROPOUT_OF_ATTN', 0.1),
- models/mtr/MTR.py L128 | def build_transformer_encoder_layer(self, d_model, nhead, dropout=0.1, normalize_before=False,
- models/mtr/MTR.py L131 | d_model=d_model, nhead=nhead, dim_feedforward=d_model * 4, dropout=dropout,
- models/mtr/MTR.py L208 | ret_full_feature[x_mask_stack] = output
- models/mtr/MTR.py L267 | batch_dict['obj_mask'] = obj_valid_mask
- models/mtr/MTR.py L268 | batch_dict['map_mask'] = map_valid_mask
- models/mtr/MTR.py L296 | dropout=self.model_cfg.get('DROPOUT_OF_ATTN', 0.1),
- models/mtr/MTR.py L306 | dropout=self.model_cfg.get('DROPOUT_OF_ATTN', 0.1),
- models/mtr/MTR.py L358 | def build_transformer_decoder(self, in_channels, d_model, nhead, dropout=0.1, num_decoder_layers=1,
- models/mtr/MTR.py L367 | d_model=d_model, nhead=nhead, dim_feedforward=d_model * 4, dropout=dropout,
- models/mtr/MTR.py L434 | ret_obj_feature[obj_mask] = obj_feature_valid
- models/mtr/MTR.py L437 | ret_pred_dense_future_trajs[obj_mask] = pred_dense_trajs_valid
- models/mtr/MTR.py L530 | map_pos[~map_mask] = 10000000.0
- models/mtr/MTR.py L537 | base_topk_dist, base_map_idxs = base_dist.topk(k=min(num_polylines, num_base_polylines), dim=-1,
- models/mtr/MTR.py L550 | dynamic_topk_dist, dynamic_map_idxs = dynamic_dist.topk(k=min(num_polylines, num_waypoint_polylines), dim=-1,
- models/mtr/MTR.py L561 | sorted_idxs = collected_idxs.sort(dim=-1)[0]
- models/mtr/MTR.py L566 | sorted_idxs[~duplicate_mask] = -1
- models/mtr/MTR.py L811 | obj_feature[obj_mask] = obj_feature_valid
- models/mtr/MTR.py L815 | map_feature[map_mask] = map_feature_valid
- models/mtr/MTR.py L833 | self.forward_ret_dict['center_gt_trajs_mask'] = input_dict['center_gt_trajs_mask']
- models/mtr/MTR.py L836 | self.forward_ret_dict['obj_trajs_future_mask'] = input_dict['obj_trajs_future_mask']
- models/mtr/MTR_utils.py L36 | [nn.Linear(c_in, mlp_channels[k], bias=False), nn.BatchNorm1d(mlp_channels[k]), nn.ReLU()])
- models/mtr/MTR_utils.py L78 | polylines_feature[polylines_mask] = polylines_feature_valid
- models/mtr/MTR_utils.py L81 | pooled_feature = polylines_feature.max(dim=2)[0]
- models/mtr/MTR_utils.py L89 | feature_buffers[polylines_mask] = polylines_feature_valid
- models/mtr/MTR_utils.py L93 | feature_buffers = feature_buffers.max(dim=2)[0]  # (batch_size, num_polylines, C)
- models/mtr/MTR_utils.py L97 | feature_buffers[valid_mask] = feature_buffers_valid
- models/mtr/motion_utils.py L28 | sorted_idxs = pred_scores.argsort(dim=-1, descending=True)
- models/mtr/ops/attention/src/attention_value_computation_kernel.cu L59 | atomicAdd(
- models/mtr/ops/attention/src/attention_value_computation_kernel.cu L137 | atomicAdd(
- models/mtr/ops/attention/src/attention_value_computation_kernel.cu L140 | atomicAdd(
- models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu L204 | atomicAdd(
- models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu L207 | atomicAdd(
- models/mtr/ops/attention/src/attention_weight_computation_kernel.cu L59 | atomicAdd(
- models/mtr/ops/attention/src/attention_weight_computation_kernel.cu L136 | atomicAdd(
- models/mtr/ops/attention/src/attention_weight_computation_kernel.cu L139 | atomicAdd(
- models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu L199 | atomicAdd(
- models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu L202 | atomicAdd(
- models/mtr/transformer/multi_head_attention.py L42 | dropout: Dropout probability on ``attn_output_weights``. Default: ``0.0`` (no dropout).
- models/mtr/transformer/multi_head_attention.py L61 | def __init__(self, embed_dim, num_heads, dropout=0., bias=True, add_bias_kv=False, add_zero_attn=False,
- models/mtr/transformer/multi_head_attention.py L71 | self.dropout = dropout
- models/mtr/transformer/multi_head_attention.py L178 | self.dropout, self.out_proj.weight, self.out_proj.bias,
- models/mtr/transformer/multi_head_attention.py L189 | self.dropout, self.out_proj.weight, self.out_proj.bias,
- models/mtr/transformer/multi_head_attention.py L317 | dropout_p: float = 0.0,
- models/mtr/transformer/multi_head_attention.py L321 | an optional attention mask if passed, and applying dropout if a probability
- models/mtr/transformer/multi_head_attention.py L329 | dropout_p: dropout probability. If greater than 0.0, dropout is applied.
- models/mtr/transformer/multi_head_attention.py L351 | if dropout_p > 0.0:
- models/mtr/transformer/multi_head_attention.py L352 | attn = F.dropout(attn, p=dropout_p)
- models/mtr/transformer/multi_head_attention.py L369 | dropout_p: float,
- models/mtr/transformer/multi_head_attention.py L394 | dropout_p: probability of an element to be zeroed.
- models/mtr/transformer/multi_head_attention.py L396 | training: apply dropout if is ``True``.
- models/mtr/transformer/multi_head_attention.py L582 | dropout_p = 0.0
- models/mtr/transformer/multi_head_attention.py L587 | attn_output, attn_output_weights = _scaled_dot_product_attention(q, k, v, attn_mask, dropout_p)
- models/mtr/transformer/multi_head_attention_local.py L32 | dropout: a Dropout layer on attn_output_weights. Default: 0.0.
- models/mtr/transformer/multi_head_attention_local.py L48 | dropout=0.0,
- models/mtr/transformer/multi_head_attention_local.py L57 | self.dropout = dropout
- models/mtr/transformer/multi_head_attention_local.py L209 | attn_output_weights = F.dropout(attn_output_weights, p=self.dropout, training=self.training)
- models/mtr/transformer/transformer_decoder_layer.py L23 | def __init__(self, d_model, nhead, dim_feedforward=2048, dropout=0.1,
- models/mtr/transformer/transformer_decoder_layer.py L34 | self.self_attn = MultiheadAttention(d_model, nhead, dropout=dropout, vdim=d_model, without_weight=True)
- models/mtr/transformer/transformer_decoder_layer.py L37 | self.dropout1 = nn.Dropout(dropout)
- models/mtr/transformer/transformer_decoder_layer.py L50 | self.cross_attn = MultiheadAttentionLocal(d_model * 2, nhead, dropout=dropout, vdim=d_model,
- models/mtr/transformer/transformer_decoder_layer.py L53 | self.cross_attn = MultiheadAttention(d_model * 2, nhead, dropout=dropout, vdim=d_model, without_weight=True)
- models/mtr/transformer/transformer_decoder_layer.py L60 | self.dropout = nn.Dropout(dropout)
- models/mtr/transformer/transformer_decoder_layer.py L65 | self.dropout2 = nn.Dropout(dropout)
- models/mtr/transformer/transformer_decoder_layer.py L66 | self.dropout3 = nn.Dropout(dropout)
- models/mtr/transformer/transformer_decoder_layer.py L123 | tgt = tgt + self.dropout1(tgt2)
- models/mtr/transformer/transformer_decoder_layer.py L145 | k_content[memory_valid_mask] = k_content_valid
- models/mtr/transformer/transformer_decoder_layer.py L149 | v[memory_valid_mask] = v_valid
- models/mtr/transformer/transformer_decoder_layer.py L154 | k_pos[memory_valid_mask] = k_pos_valid
- models/mtr/transformer/transformer_decoder_layer.py L210 | tgt = tgt + self.dropout2(tgt2)
- models/mtr/transformer/transformer_decoder_layer.py L212 | tgt2 = self.linear2(self.dropout(self.activation(self.linear1(tgt))))
- models/mtr/transformer/transformer_decoder_layer.py L213 | tgt = tgt + self.dropout3(tgt2)
- models/mtr/transformer/transformer_encoder_layer.py L33 | def __init__(self, d_model, nhead, dim_feedforward=2048, dropout=0.1,
- models/mtr/transformer/transformer_encoder_layer.py L39 | self.self_attn = MultiheadAttentionLocal(d_model, nhead, dropout=dropout)
- models/mtr/transformer/transformer_encoder_layer.py L41 | self.self_attn = MultiheadAttention(d_model, nhead, dropout=dropout)
- models/mtr/transformer/transformer_encoder_layer.py L45 | self.dropout = nn.Dropout(dropout)
- models/mtr/transformer/transformer_encoder_layer.py L50 | self.dropout1 = nn.Dropout(dropout)
- models/mtr/transformer/transformer_encoder_layer.py L51 | self.dropout2 = nn.Dropout(dropout)
- models/mtr/transformer/transformer_encoder_layer.py L73 | src = src + self.dropout1(src2)
- models/mtr/transformer/transformer_encoder_layer.py L75 | src2 = self.linear2(self.dropout(self.activation(self.linear1(src))))
- models/mtr/transformer/transformer_encoder_layer.py L76 | src = src + self.dropout2(src2)
- models/mtr/transformer/transformer_encoder_layer.py L94 | src = src + self.dropout1(src2)
- models/mtr/transformer/transformer_encoder_layer.py L96 | src2 = self.linear2(self.dropout(self.activation(self.linear1(src2))))
- models/mtr/transformer/transformer_encoder_layer.py L97 | src = src + self.dropout2(src2)
- scan total: files=30 hits=84

**F18 models/mtr in our UniTraj commit vs the Beyond Accuracy repository (git blob ids at each HEAD)**
- files ours=32 theirs=32 identical_blobs=32 only_ours=0 only_theirs=0 differing=0

```claims
C01 | sha | T5\cl660_mtr_determinism_consultation\build_excerpts_cl660.py | 30649475b22a79a2d357caefa91d24a406cae9adff82dbb88990fb6340d5b5da
C02 | sha | T5\cl660_mtr_determinism_consultation\EXCERPTS_run1.md | ba02debff0a2ea272283c01fc29fb65bf4b9db63b40255c2cf05e089c2fa939a
C03 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 24 | contains "$.cl89_meta.binding_config_sha256"
C04 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 10 | contains "v3 与 v2 的 100 个 epoch 检查"
C05 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 24 | contains "**，与 CL589 的 E5′ 相同。它被允许"
```
