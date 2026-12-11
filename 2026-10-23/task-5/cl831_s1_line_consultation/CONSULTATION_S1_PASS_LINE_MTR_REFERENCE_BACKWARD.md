# Consultation: pass line for checking a deterministic reference backward of MTR's two custom attention operators

Tier 1 - if the line is wrong, a correct reference implementation is rejected (one lost round) or a wrong one is accepted and the determinism acceptance of MTR training rests on a faulty tool; recovered by fixing the line before any single-precision comparison is computed.
Action: none
Written 2026-12-01 11:57 by the reviewer session "Wayformer 装批修订审查（3）". Recipients: Codex (GPT family) and Fable, each answering independently. Read the sources listed at the end; quote file:line for any fact you use.

## 1 Context

- We train MTR (UniTraj implementation) three times per dataset on nuPlan and WOMD. Training uses the original CUDA kernels. Two custom attention operators accumulate their backward with floating-point atomic additions, so training is not bit-reproducible. This is registered as a deviation [C01].
- The deviation keeps a determinism acceptance in which the two operators' backward is replaced by a deterministic reference. The reference is a slow, simple PyTorch implementation, with no new CUDA kernel. The acceptance then requires two independent launches to agree bit for bit on losses and checkpoints, and a resume test [C01][C02].
- Before the reference is used, it must be checked against a float64 reference (step "S1") [C01]:
  - the forward output must be bit-identical with the reference swapped in;
  - the four gradient outputs are compared against float64.
- A reviewer decision says the S1 pass line should use "the original kernel's error as the yardstick" [C03]. This is a reviewer decision, not an owner ruling. The numeric line is not fixed yet. No single-precision error of either implementation has been computed or seen by anyone.

## 2 The operators (v2, the version the model uses [C04])

- `attention_weight_computation`: inputs query_features [Q, H, D] and key_features [K, H, D]; index_pair [Q, L] with -1 for absent; output [Q, L, H] dot products. Gradients: grad_query [Q, H, D] and grad_key [K, H, D] [C05].
- `attention_value_computation`: inputs attn_weight [Q, L, H] and value_features [K, H, D]; output [Q, H, D] weighted sums. Gradients: grad_attn_weight [Q, L, H] and grad_value [K, H, D] [C05].
- In the v2 backward kernels, all four gradient outputs are accumulated with `atomicAdd`: [C06][C07]
  - grad_query and grad_attn_weight into shared memory;
  - grad_key and grad_value into global memory [C06][C07].
  So the summation order of each output element is unspecified.
- Where used:
  - encoder local attention, L = number of k-nearest neighbours (configured 7) [C08][C09];
  - decoder map cross-attention with collected polyline indices (a base set of up to 256 plus up to 128 dynamic, deduplicated) [C10].
  The number of terms summed into one grad_key / grad_value element depends on how many queries reference that key and is data dependent; it can be in the hundreds or more (not measured).
- Precision: float32 throughout, matmul precision "medium"; formal micro-batch 64 [C02].

## 3 Candidate lines (none chosen)

- **A. Empirical envelope.** For each gradient output, the maximum absolute error of the reference against float64 must not exceed the maximum, over R repeated runs of the original kernel on the same inputs, of the original kernel's maximum absolute error against float64 (R to be fixed, e.g. 10).
- **B. A-priori summation bound, per element.** |ref - fp64| <= gamma_m * S, where S is the sum of absolute values of the terms entering that element (computed in float64), m counts the rounded operations along the accumulation, and gamma_m = m*u/(1 - m*u) with u = 2^-24. The original kernel's results must satisfy the same bound.
- **C. Normwise relative tolerance.** ||ref - fp64|| / ||fp64|| <= tau per output tensor, tau to be fixed.

The owner named one risk to weigh: a correct reference may fail the line merely because its summation order differs from the original kernel's. The other risk is the reverse: a line loose enough that a reference with a wrong index, a dropped term or a wrong sign still passes.

## 4 Questions

1. Which line would you use, with all its parameters fixed now (R, tau, how m is counted, any per-element versus whole-tensor reduction)? Give the derivation.
2. For your line and each of the others: which faults of a reference implementation would still pass it (index off by one, -1 entries not skipped, sign error, wrong head or dimension mapping, missing atomic contributions, duplicated contributions), and which correct implementations could fail it?
3. On what inputs should S1 run: synthetic shapes, real formal-shape batches from each dataset, how many batches, which network layers' actual inputs? Should the check also include elements whose true value is zero or tiny?
4. Is there anything in Section 2 you would need to see measured before fixing the line? If so, can it be measured without computing single-precision errors?
5. List any fact missing from this packet that you needed.

## Sources

```claims
C01 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C02 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C03 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 19 | contains "S1：确定反向参考实现与双精度对照，以原核误差为标尺"
C04 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\transformer\multi_head_attention_local.py | 50 | contains "version='v2'"
C05 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\attention_utils_v2.py | e61e23b38f3d92f44fe42fdda49ab63b4fc47e1cbb55a47dda4602e61a56cc12
C06 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_weight_computation_kernel_v2.cu | 199 | contains "atomicAdd("
C07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\ops\attention\src\attention_value_computation_kernel_v2.cu | 204 | contains "atomicAdd("
C08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 7 | contains "NUM_OF_ATTN_NEIGHBORS: 7"
C09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 187 | contains "index_pair = knn_utils.knn_batch_mlogk("
C10 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 615 | contains "use_local_attn=True,"
```
