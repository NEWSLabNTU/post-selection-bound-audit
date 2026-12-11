# Answer to consultation r2: S1 pass line

**Recommendation: use candidate B, per element, with m equal to the number of contributing slots.** It is the only candidate that a correct reference passes whatever its summation order. One condition must be made binding: the original kernel has to satisfy the same bound, and if it does not, S1 is void rather than failed. I could not read files; citations are to sections of the packet.

## 1. The line, with parameters fixed

Applied to each of the four gradient outputs, on each card, under the formal settings and through the installed backward:

- **Baseline x:** the float64 result, computed from the same float32 inputs upcast to float64.
- **S:** the same float64 sum with both factors replaced by their absolute values.
- **n:** an integer count from the index inputs only; a slot whose product happens to be zero still counts.
  - grad_query[q,h,i]: the number of slots in row q that are not -1.
  - grad_attn_weight[q,l,h]: D_v if slot (q,l) is not -1, otherwise 0.
  - grad_key[k,h,i] and grad_value[k,h,i]: the number of (q,l) pairs whose global key row is k.
- **Pass:** for every element, |ref − x| ≤ γ_n·S + n·2^-125, with γ_n = n·u/(1 − n·u) and u = 2^-24, compared in float64.
- **Zeros:** no special case is needed. With n = 0 the right side is 0, so -1 slots and unreferenced keys must be exactly zero. Exact-zero products add nothing to S.
- **Non-finite values:** any in the reference output is a failure. Any in the inputs invalidates that input set.
- **Validity condition:** run the original kernel three times on the same inputs; every run must satisfy the same inequality. If one does not, the baseline or the bound is wrong, so S1 is void and the work stops with a report.
- **Reported, not gated:** the maximum of |err| / bound for the reference and for the kernel, and candidate C's 2-norm ratio for both.

**Derivation.**
- Each term is one rounded product, with relative error at most u.
- Accumulation from zero, in any order or tree shape, puts each term through at most n − 1 rounded additions.
- So the computed value is Σ t_j(1 + θ_j) with |θ_j| ≤ (1+u)^n − 1 ≤ γ_n. Fused multiply-add and pairwise summation use fewer roundings and are covered.
- The floor n·2^-125 covers underflow, including a flush-to-zero build.
- The float64 products are exact, because two 24-bit significands fit in 53 bits. The float64 summation error is at most (n−1)·2^-53·S, at least 32 times smaller than the gap between γ_n and (1+u)^n − 1, so no extra slack is needed.

**Detection power.** A fault passes only if every element it touches moves by less than γ_n·S. One mishandled term of typical size S/n exceeds the bound whenever n < about 4096. Section 2 caps n at 800, where the margin is still about 26 times.

**Reading of "the original kernel's error as the yardstick".** B uses the bound that every possible ordering of the kernel obeys, not one observed sample of its error. Whether that reading is acceptable is the reviewer session's decision.

## 2. What each line lets through

The float64 test catches all seven listed faults, because they are logic faults independent of precision. That holds only if the test inputs expose them (question 3) and the float64 baseline is independent of the reference (question 5).

| Fault | B | A (whole-tensor max) | C |
|---|---|---|---|
| Missing or wrong batch offset | Caught when inputs expose it | Same for gross forms | Same for gross forms |
| Index off by one | Caught, including a single dropped boundary slot | Missed if the affected elements are small | Missed if the affected mass is below tau |
| -1 not skipped | Caught in grad_attn_weight (must be exactly 0) | Probably caught there | Probably caught there |
| Sign error | Caught | Caught | Caught |
| Wrong head or dimension mapping | Caught with non-symmetric inputs | Caught | Caught |
| Missing contributions | Caught down to one typical term | Missed in elements below about 10^-6 of the largest | Missed below tau |
| Duplicated contributions | Same as missing | Same as missing | Same as missing |

**Blind spots shared by every line, and by the float64 test, on real batches:**
- **-1 not skipped.** In the other three outputs the extra terms are multiplied by exact zeros. The weights at -1 slots are zero (section 2); I infer the incoming gradient there is zero too, because of the mask. Only synthetic inputs with non-zero values at -1 slots expose it.
- **Offset faults in the decoder.** All key counts are equal, so an offset of "item index × first count" passes.
- **Offset faults in the encoder.** Query and key counts are equal per item, so swapping the two count vectors passes.

**What the single-precision line alone must catch:**
- **TF32 in matmul-family calls.** As I recall the PyTorch documentation, "medium" enables TF32 for CUDA float32 matmul, and both cards support it. If the reference uses `matmul`, `bmm` or `einsum`, its error would be about 10^-3 relative. It would pass the float64 test and should fail B. I cannot verify this for your PyTorch version.
- **Other float32-only paths:** casts, dtype branches, or an installed backward that differs from the tested function.
- **Formal-shape effects,** such as index overflow at full size.

**Correct implementations that could fail:**
- **B:** none, unless the reference loses precision beyond plain float32 multiply-add. That failure is intended.
- **A:** any reference with a different summation order.
  - If kernel orders vary randomly, the chance is about 1/(R+1) per comparison, compounding over outputs, layers, batches and cards.
  - If the kernel's order is nearly fixed in practice, the chance is about one half whatever R is.
  - The per-element variant fails almost surely.
  - A also has no anchor: a wrong baseline inflates the envelope and everything passes.
- **C:** tensors with heavy cancellation, since tau cannot be derived without S.

## 3. Inputs

Run both sets on each card.

**Synthetic set.** Use it for the float64 test first, then for single-precision S1.
- Random values everywhere, including non-zero attn_weight and grad_out at -1 slots.
- At least three batch items, with unequal key counts, unequal query counts, and query count different from key count.
- nhead, head dimension and L all different.
- Index patterns:
  - -1 at first, middle and last slots;
  - one all -1 row;
  - an unreferenced key;
  - a key referenced by every query of its item;
  - the first and last key of each item referenced;
  - one case with a key repeated within a row.
- One case with magnitudes spread over many orders.
- One case with heavy cancellation.
- One case with 10% exact zeros and the rest scaled by 1/0.9.

**Real set.**
- The card's own dataset, in training mode with dropout.
- The first three micro-batches of 64 from the formal seeded loader, at initial weights.
- Operator inputs and grad_out captured to disk at every encoder and decoder call site. The same saved tensors feed the kernel, the reference and the float64 baseline.
- An integer check beforehand that at least one encoder batch has unequal key counts.

**Zero and tiny elements.** No exclusion and no epsilon: the bound scales with S, and S = 0 demands exact zero.

## 4. Measurements before fixing the line

None is needed first, because the line is parametric in n and S.

These can be measured without any single-precision error and are worth recording beside the result:
- the distribution and maximum of n per output type;
- the fraction of -1 slots and of exact-zero weights;
- the count of unreferenced keys and all -1 rows;
- the float64 ratio S/|x|;
- a check for non-finite inputs.

## 5. Missing facts

- How the float64 baseline is built: whether it is independent of the reference, and what ties it to the kernel's semantics before the validity condition runs.
- Which PyTorch operations the reference uses to multiply and accumulate, and the PyTorch version.
- Whether the kernel's gradient buffers start at exact zero, and how the shared-memory results are written back. The count m = n assumes no extra rounded operation.
- The kernel's compile flags (fast-math).
- Whether all -1 rows or non-finite values occur in real inputs.
- The number of encoder and decoder layers.
- Whether a partly trained checkpoint exists, to capture later-training gradient magnitudes.
- Whether S1 runs through the installed backward under the formal settings; the line above assumes it does.