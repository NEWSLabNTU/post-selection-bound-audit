# Consultation r2: pass line for checking a deterministic reference backward of MTR's two custom attention operators

Tier 1 - if the line is wrong, a correct reference implementation is rejected (one lost round) or a wrong one is accepted and the determinism acceptance of MTR training rests on a faulty tool; recovered by fixing the line before any single-precision comparison is computed.
Action: none
Written 2026-12-01 12:20 by the reviewer session "Wayformer 装批修订审查（3）". It replaces the first version [C01], which failed its pre-send review [C02]. Recipients: Codex (GPT family) and Fable, each answering independently.

## 0 How to answer

- Everything you need is meant to be in this text. The code excerpts in section 3 are copied from the sources listed at the end.
- If you cannot read files, cite sections of this packet. If you can read files, you may also cite file:line.
- If a fact you need is not here, say so under question 5. Do not assume it.

## 1 Context

- We train MTR (UniTraj implementation) three times per dataset, on nuPlan and on WOMD.
  - Training uses the original CUDA kernels of two custom attention operators.
  - Their backward accumulates with floating-point atomic additions, so training is not bit-reproducible.
  - This is registered as a deviation [C03].
- The deviation keeps a determinism acceptance [C03][C04]:
  - the two operators' backward is replaced by a deterministic reference, a slow, simple PyTorch implementation with no new CUDA kernel;
  - the forward kernels stay the original ones, and the forward output must stay bit-identical after the swap;
  - two independent launches must then agree bit for bit on losses and checkpoint states;
  - a resume test is also run.
- Before the reference is used, step "S1" checks its four gradient outputs against a float64 computation [C03]. This consultation is about the pass line for that check.
- Who sets the line:
  - The owner delegated the determinism acceptance requirements to the reviewer session [C05].
  - That session wrote that the S1 line uses "the original kernel's error as the yardstick" [C06], without a numeric form.
- What is allowed before the line is fixed:
  - Testing the reference's correctness with both the reference and the baseline computed in float64, reporting only agreement [C07].
  - Nobody computes or sees any single-precision error of the reference or of the original kernel.
  - After the line is fixed, a single-precision S1 failure stops the work; the line is not relaxed [C08].
- **Hardware and settings:**
  - nuPlan trains on a whole NVIDIA A100-PCIE-40GB (not MIG); WOMD trains on an NVIDIA RTX 4090 [C09]. The determinism acceptance, S1 included, is run separately on each card type [C10].
  - Formal settings: float32 (Lightning `32-true`), `torch.set_float32_matmul_precision("medium")`, strict deterministic algorithms on, cuDNN benchmark off, micro-batch 64 with gradient accumulation 4 [C11][C12].
  - The two operators are hand-written CUDA kernels doing plain float32 multiply-adds (section 3); `matmul_precision` governs PyTorch matmuls around them, not these kernels.

## 2 Where the operators are used, and sizes

- **Encoder local self-attention** [C13][C14]:
  - queries and keys are the valid tokens of one scene (up to 32 agents plus up to 768 map polylines);
  - each query has L = 7 nearest-neighbour keys;
  - 8 heads, head dimension D = 32;
  - the number of keys per scene varies between scenes.
- **Decoder map cross-attention** [C15][C16]:
  - for each centre object, 64 queries (one per intention point);
  - each query has a list of map-polyline keys: a base set of up to 256 plus up to 128 dynamic ones, deduplicated, padded with -1;
  - 8 heads; query/key head dimension 64, value head dimension 32;
  - every centre object has the same number of keys.
- **Terms summed into one output element** (read from the kernels in section 3):
  - grad_query[q, h, i]: L terms;
  - grad_attn_weight[q, l, h]: D_v terms;
  - grad_key[k, h, i] and grad_value[k, h, i]: one term per (query, slot) pair that references key k.
- **Structural bounds:**
  - Decoder: each query lists a key at most once, so a key's element has at most 64 terms.
  - Encoder: a key can be among the 7 neighbours of many queries in its scene, up to the number of tokens in that scene.
  - Neither bound has been measured on real batches.
- **Exact zeros in attn_weight** [C17]:
  - slots marked -1 get -inf before the softmax, so they are 0 after it;
  - in training, dropout (p = 0.1) follows the softmax, setting further weights to 0 and scaling the rest by 1/0.9.

## 3 The kernels (v2, the version the model uses [C18]), copied

**Indexing.** The operators take three integer inputs besides index_pair:
- query_batch_cnt [b] and key_batch_cnt [b]: the number of queries and of keys in each batch item;
- index_pair_batch [Q]: the batch item of each query.

index_pair [Q, L] holds key indices local to the query's batch item, or -1. The global key row is

```
key_start_idx = sum(key_batch_cnt[0 : index_pair_batch[q]]) + index_pair[q, l]
```

[C19]

**Weight backward.** One block per (query, head), one thread per slot l [C20]:

```
if (index_pair[index] != -1){
    int batch_idx = index_pair_batch[query_idx];
    int key_start_idx = 0;
    for (int i = 0; i < batch_idx; i++){ key_start_idx += key_batch_cnt[i]; }
    key_start_idx += index_pair[index];
    key_features += key_start_idx * nhead * hdim + head_idx * hdim;
    grad_key_features += key_start_idx * nhead * hdim + head_idx * hdim;
    float gradient = grad_out[index * nhead + head_idx];
    for (int i = 0; i < hdim; i++){
        atomicAdd(shared_grad_query_features + i, gradient * key_features[i]);
        atomicAdd(grad_key_features + i, gradient * shared_query_features[i]);
    }
}
```

**Value backward.** One block per (query, head), one thread per head-dimension index [C21]:

```
float gradient = grad_out[query_idx * nhead * hdim + head_idx * hdim + hdim_idx];
for (int i = 0; i < local_size; i++){
    if (shared_value_indices[i] == -1) continue;
    atomicAdd(shared_grad_attn_weight + i,
              gradient * value_features[shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx]);
    atomicAdd(grad_value_features + shared_value_indices[i] * nhead * hdim + head_idx * hdim + hdim_idx,
              gradient * shared_attn_weight[i]);
}
```

Here shared_value_indices[i] already holds key_start_idx + index_pair[q, i], or -1. All four gradient outputs are accumulated with atomicAdd, so the summation order of every output element is unspecified [C20][C21].

## 4 Candidate lines (none chosen)

Each candidate is applied to each of the four gradient outputs, on each card type.

- **A. Empirical envelope.**
  - Run the original kernel R times on the same inputs; for each run, take its maximum absolute error against float64.
  - Pass: the reference's maximum absolute error against float64 is at most the largest of those R values.
  - Parameters to fix: R; whether "maximum" is over the whole tensor or per element.
- **B. A-priori summation bound, per element.**
  - Pass: |ref - fp64| <= gamma_m * S, where:
    - S is the sum of absolute values of the products entering that element, computed in float64;
    - m counts the rounded operations along the accumulation;
    - gamma_m = m*u/(1 - m*u), with u = 2^-24.
  - The original kernel's results must satisfy the same bound.
  - Parameters to fix: how m is counted per output type; how exact zeros are handled.
- **C. Normwise relative tolerance.**
  - Pass: ||ref - fp64|| / ||fp64|| <= tau, per output tensor.
  - The original kernel's ratio is reported beside it.
  - Parameters to fix: the norm; tau and its derivation; the treatment of an all-zero or near-zero tensor.

There are two risks to weigh. A correct reference may fail the line because its summation order differs from the original kernel's. A line loose enough may let a reference with a wrong index, a dropped term or a wrong sign pass.

## 5 Questions

1. Which line would you use, with all its parameters fixed now? Give the derivation.
2. For your line and each of the others: which faults of a reference implementation would still pass it? Consider:
   - a missing or wrong batch offset;
   - an index off by one;
   - -1 entries not skipped;
   - a sign error;
   - a wrong head or dimension mapping;
   - missing atomic contributions;
   - duplicated contributions.
   Which correct implementations could fail it? Which of these faults would the float64 correctness test of section 1 catch, and which would the single-precision line have to catch?
3. On what inputs should S1 run?
   - synthetic shapes or real formal-shape batches, and how many batches;
   - which layers' actual inputs (encoder, decoder);
   - batches whose items have unequal key counts;
   - elements whose true value is zero or tiny;
   - training-mode inputs with dropout.
4. What can be measured before fixing the line without computing any single-precision error (for example the distribution of terms per element)? Would you need any such measurement first?
5. List any fact missing from this packet that you needed.

## Sources

```claims
C01 | sha | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD.md | 96c2f5657c56c4c9d14693c5c4a9519f2552f04b1c923ece30e19c91eafd5441
C02 | sha | T5\cl831_s1_line_consultation\PRE_SEND_REVIEW_CL831.md | 5e3da9b4784ab31262d79eef467b12e7ee8a03a0f61542c27d8e8b756b2a31bd
C03 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C04 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 35 | contains "前向核不动，换上之后前向输出逐位不变"
C05 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 12 | contains "确定性验收的要求与是否这样排由本会话定"
C06 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 19 | contains "以原核误差为标尺"
C07 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 84 | contains "参考实现与基准都用双精度算，只报是否一致"
C08 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 86 | contains "不过就停下报告，不放宽"
C09 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 50 | contains "142 的 GPU 1 整卡 A100（非 MIG）"
C10 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 76 | contains "每个卡型各做一套"
C11 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 27 | contains "MTR 的正式配置开严格确定性模式，`benchmark` 为假"
C12 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 24 | contains "微批 64 × 梯度累积 4"
C13 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 7 | contains "NUM_OF_ATTN_NEIGHBORS: 7"
C14 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 185 | contains "batch_cnt = batch_offsets[1:] - batch_offsets[:-1]"
C15 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\transformer\transformer_decoder_layer.py | 50 | contains "self.cross_attn = MultiheadAttentionLocal(d_model * 2, nhead, dropout=dropout, vdim=d_model,"
C16 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 505 | contains "key_batch_cnt = num_kv * torch.ones(batch_size).int().to(kv_feature.device)"
C17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\transformer\multi_head_attention_local.py | 209 | contains "attn_output_weights = F.dropout(attn_output_weights, p=self.dropout, training=self.training)"
C18 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\transformer\multi_head_attention_local.py | 50 | contains "version='v2'"
C19 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_weight_computation_kernel_v2.cu | 192 | contains "key_start_idx += index_pair[index];"
C20 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_weight_computation_kernel_v2.cu | 199 | contains "atomicAdd("
C21 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_value_computation_kernel_v2.cu | 204 | contains "atomicAdd("
```
