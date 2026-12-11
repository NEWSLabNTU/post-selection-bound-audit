# Reviewer answer to CL665 r4: reproducibility of MTR training

**Basis tags.** [F../M..] are packet excerpts. [GK] is general knowledge of CUDA semantics and of the PyTorch 2.x determinism documentation as I know it; I cannot confirm the 2.11.0+cu128 list is the same, so each GK claim about a specific operator needs checking on the bound build. [conj] is conjecture. Nothing was run.

**What the excerpts establish, used in every answer below**
- **Unordered float sums in the v2 backward.** Many threads atomicAdd into one shared element and many blocks into one global element [F26 L197-205; F27 L201-210]. The addend counts per block are 7 in the encoder and 384 in the decoder map attention [F12 L7, L30-31]. With three or more float addends, the order changes the rounded sum [GK]. Last-bit gradient differences between runs are therefore expected; whether they appear on the target card is unmeasured.
- **Strict mode cannot see this.** The switch only governs PyTorch's own operators. A custom Function calling a compiled kernel raises nothing unless the extension itself raises the alert, and M3 finds no such line [GK; M3]. For these operators, F01 L9's "unsupported means error and stop" is not enforced by F03 L49.
- **The v2 forward has no such sums.** Each output element is written by one thread in loop order [F26 L66-70; F27 L66-72], and the kNN kernel is sequential per thread [F29 L87-131]. Same binary and same input should give the same forward [GK].
- **Divergence grows.** After the first differing update, I expect same-seed twins to end 40 epochs about as far apart as two seeds [conj].

## Q1 What loses protection, and what does not

**Loses protection**
1. **F01 L13-14 as written.** Step losses after the first update, and checkpoint state, cannot be expected to match with the stock backward. A tolerance in their place is an exception, which F01 L9 says nobody may register by themselves.
2. **Every check that used twin-run equality as a detector.** This covers the recording-only revision checks [F07 L30, L34, L35], an exact resume test [F01 L16], and detection of an unbound seed, sampler, driver or shared-card effect. A difference stops being informative when there is always one.
3. **The seed no longer identifies a model.** A rerun or a restart gives a different model, so "which run is scored" becomes a real choice. Protection then comes only from designating run identities before any score, as CL417 conditions 1 and 3 did [F07 L9, L11].
4. **An MTR exposure arm, if one is decided** [F10 L25]. Arm differences would be mixed with same-configuration rerun noise unless that noise is measured.
5. **Any paper sentence that all five models were trained under verified determinism, or are reproducible from configuration and seed.** The 100-epoch exact match of CL417 [F07 L10; F09 L25, L42] does not transfer to MTR.

**Unaffected**
- **The paper sentence F04 L9.** Its evidence is forward passes on fixed checkpoints. It needs checkpoint identity and a repeatable evaluation forward, not re-derivable training. Rerun noise becomes part of what "three seeds" samples.
- **Checks that stay exact.** These are sample identity and order, initial state, the first-step loss (computed before any backward), scheduler and step counters, the no-dev-dependence check [F01 L17], and the last-epoch rule. RNG states should also stay equal, since the draws depend on shapes and not on float values [conj].

## Q2 Conditions in place of "bit-identical checkpoints"

I judge three layers together to be sufficient.

**A. Exact, with stock code**
- Sample identity and order lists.
- Initial state, tensor by tensor.
- Unrounded loss of step 1, plus hashes of the forward activations.
- RNG, scheduler and optimiser step counters at the designated checkpoints.
- A repeated evaluation forward on fixed weights.

**B. Attribution**
- Repeat the backward from one state and one batch. The first differing autograd node must be one of the two Functions, with identical inputs.
- With a deterministic backward substituted (Q3), the full F01 L12-14 list and the short resume test pass exactly on the fixed segment.
- This certifies the entry and isolates the kernels as the only source. Without B, no tolerance can separate kernel noise from an unbound source.

**C. For formal runs on the stock backward**
- Single-step gradient deviation against a float64 reference, with the bound written beforehand.
- One designated run per model, dataset and seed, named before launch.
- A tensor-wise digest of each checkpoint at publication, timestamped.
- No rerun scored without a ruling.

A tolerance on losses or checkpoints over a long segment is not a meaningful condition, because the divergence grows [conj].

**Missing**
- An owner ruling replacing F01 L13-14 for MTR.
- F01 item 2 speaks of epochs 1 to 100, and MTR has 40 [F12 L41].
- A formal checkpoint cannot be re-derived afterwards, so archiving carries everything.
- A measured rerun-noise floor, if arm comparisons are intended.

## Q3 A deterministic backward with unchanged forward values

Yes. Three implementations are possible.

- **(a) Rewritten backward kernels in gather form.**
  - Block-shared sums: one thread per output element with a fixed loop order, mirroring the forward.
  - Global key and value gradients: build an inverse index by a deterministic integer sort of (key, query-slot) pairs, then one thread per (key, head, component) sums in sorted order.
  - Cost: one sort per distinct index_pair. That is once for the encoder [F14 L187-205] and once per decoder layer [F16 L599-607], about 6.3M entries each (256×64×384, assuming one centre object per sample). The backward is slower by an unmeasured amount.
- **(b) A pure-PyTorch backward inside the same Function.**
  - It uses gather and einsum, with index_add_ for the key gradients, which is deterministic under strict mode on CUDA [GK, to check].
  - It needs no compilation and is easy to audit.
  - Memory: the gathered key tensor for the decoder weight operator is about 256×64×384×8×64 floats, roughly 13 GB transient per layer [F12 L25-31; F23 L50]. It needs chunking.
  - It suits the role of reference and the small-segment test better than production.
- **(c) Fixed-point integer atomicAdd.** It is order-independent with a minimal code change, but it quantises gradients and can overflow.

**What does not work.** Double accumulators only reduce the effect. CUDA_LAUNCH_BLOCKING does not order threads inside a kernel. v1 puts atomicAdd in the forward too [F31, F32 L59-61]. Global attention changes the forward.

**Risks common to all three**
- Gradients differ from stock at rounding level. That is no loss, since stock does not match itself.
- The code leaves blob identity with Beyond Accuracy [M4] and plain "MTR through UniTraj" [F04 L11]. That is a registered deviation and the owner's decision.
- New code can have bugs, so it needs validation against a float64 reference.
- The forward is unchanged only if the forward kernels and build flags are untouched. Put the new backward in a separate source file and compare forward hashes between the old and new builds.

## Q4 Other operators under strict mode

**Silent**
- **The two backward kernels,** as above.
- **v1, if anyone passes that version** [F21 L50, L63]. Assert v2 at the entry.
- **Discrete selections amplify differences without creating them.** These are the dynamic topk on predicted waypoints at every layer [F16 L546-551, L642], the NMS threshold [F19 L35] and argmin/argmax.
  - The sort at F16 L561 canonicalises key order, so topk tie order matters only at the k-th boundary.
  - In evaluation, rounding differences from batch composition can flip a boundary. That could exceed a smooth tolerance such as F06 L318 on rare samples [conj].
- **The roster-reorder action** changes the kNN heap output order and so the forward summation order [F29 L87-131; F27 L66-72]. Exact invariance is not expected.
- **Probabilities.** The six returned scores are a softmax over 64 queries followed by selection [F17 L783; F19 L55]. They do not sum to 1, so the "sum within 1e-6 of 1" stop cannot be transplanted. Training-mode output is raw logits [F13 L52; F16 L628]. Top-1 is the first NMS pick, which is the argmax over all queries [F19 L46].
- **Matmul precision 'medium'** [F34 L4], if copied, gives TF32 on an A100. It is repeatable but hardware-bound [GK].

**Raising**
- cuBLAS without CUBLAS_WORKSPACE_CONFIG [GK; F02 L37].
- I expect none of the M1 hits to raise [GK, to check]. Masked reads and writes, unique integer indexing, topk, sort, max(dim), 2-D cross_entropy, constant pad and BatchNorm1d are deterministic or covered.
- M1 covers only models/mtr. The Lightning base module (training step, metric logging), dataset and collate, and our entry are unscanned. Operators such as cumsum, bincount, kthvalue or median on CUDA raise even off the gradient path [GK].

**How to establish this before training**
1. Scan the whole call chain against the determinism page of the bound build.
2. Run a strict-mode smoke of N training steps at the real batch on the target build, which surfaces everything that raises.
3. Run repeat tests in one process and across two processes, hashing every module output and every autograd node's gradients. Use 20 to 50 repeats, alone and with a co-tenant job on the card [F10 L16]. A race that fails to show once proves nothing.

## Q5 Measurements before training

All use training records or synthetic tensors, run under dev-root access denial [F01 L17], with scope, steps, repeats and bounds written first [F01 L16].

1. **Bind server 142.** Record GPU model and memory, driver, CUDA, torch, compiler flags and extension binary digests. Compare the server's MTR blobs with the clone.
2. **Forward repeat.** Fixed weights, evaluation mode, the same batch R times in one process and in two processes. Hash scores, trajectories and per-layer key sets. Then put the same sample in different batch compositions and sizes. Record maximum trajectory and score differences, Top-1 changes and key-set flips.
3. **Label independence.** Fill the five label keys [F17 L832-836] with two different synthetic contents. The output hashes must be equal. This also supports a label-free evaluation entry.
4. **Backward repeat.** Fixed state and batch at 256, R passes. Record per-parameter gradient hashes, maximum relative deviation and the first differing node.
5. **Reference backward.** Check it against float64 on small shapes, and check forward-hash equality across builds.
6. **F01 acceptance and resume test** with the deterministic backward on the fixed segment.
7. **Stock twins on the same segment.** Record the step of first loss divergence (expected at the second step) and the parameter distance at designated steps. If stock is to be used formally, also compare same-seed twins with different-seed pairs by Top-1 trajectory distance on unlabeled inputs.
8. **Step time and peak memory** per variant, alone and on a shared card.

The owner then rules between (a) and stock-plus-conditions with items 1 to 8 on the table, before any dev scoring, in the same order as S2 [F07 L31].

## On the writing of sections 1 to 6

- I found no sentence that reads as a recommendation.
- One framing point in section 2. It presents "bit-identical" as the reviewer's paraphrase. That is true of F04 L19, but the owner himself required a bitwise 100-epoch comparison in CL417 [F07 L10]. Section 3 carries this; section 2's contrast underplays it.
- F10 L25 required the current determinism terms for AutoBot and Wayformer. Only Wayformer's evaluation gates are in the packet.

## Facts needed and not found

- Which model and server CL417 concerned, and whether AutoBot or Wayformer passed the F01 acceptance.
- The options behind "(a)" in F01 L8.
- Centre objects per sample, and typical valid token and polyline counts.
- The effective sampler and shuffle for a one-card run (F34 L42-44 passes no shuffle; F05 L21).
- Code on the path outside models/mtr, and MTR.py L410-440 and L800-828 (whether anything label-derived enters forward features).
- The 142 environment, A100 memory size and co-tenancy.
- Our MTR entry, training precision and AMP. The wrappers take float pointers [F25 L47-50].
- The template switch cases between the excerpted lines, for local sizes 7 and 384.
- How Top-1 and probabilities will be read from MTR, and K.
- Time per epoch, and so whether twin trainings are affordable.
- The content of deep_compare.
- Whether the paper intends any sentence about training reproducibility.