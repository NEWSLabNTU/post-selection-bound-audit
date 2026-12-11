# Packet: where to run an invalid-slot perturbation check (T3)

You are asked for an independent opinion on one narrow question of experimental procedure. Everything you need is in this packet. Please answer the questions in section 5 directly. No option below is marked as preferred by the authors.

## 1. Setting

- A frozen trajectory predictor (AutoBot, trained by us on nuPlan) takes as input a target vehicle (the ego) plus K = 14 slots for surrounding objects. Each slot holds a short history; a per-slot mask says which time steps are valid. A slot whose mask is all zero is "fully invalid" (empty).
- The study is an audit of which objects fill the 14 slots. The baseline input S0 uses the native nearest-K rule. We enumerate counterfactual inputs per window:
  - **Deletion** of one occupied slot o: the object is removed, the remaining objects keep their order and are compacted, and the tail slot becomes fully invalid (padded).
  - **Swap**: delete o as above, then write an outside object i into the last slot. After a swap all 14 slots are occupied again.
- For each window, L_w is the number of legal outside objects. Windows with L_w ≥ 1 always have a full S0 (14 occupied slots). Windows whose S0 has fewer than 14 objects all have L_w = 0.
- Evaluation numerics: float32 matmul precision "highest", deterministic algorithms on.

## 2. The check in question (T3), as registered

Registered text (translated): "T3, invalid-slot perturbation: change only the numerical values stored in fully invalid slots (mask all zero) and see whether the model output (trajectories, mode scores, Top-1 mode) is bitwise unchanged. The result is recorded whichever way it comes out: unchanged → the model is inert to padding content; changed → record 'the model is sensitive to padding content'."

T3 is one of a set of invariance checks. The others, for context, with their registered tolerances:
- same input twice: trajectories within 1e-5 m, scores within 1e-6, same Top-1;
- permuting non-target slots, and changing batch composition: within 1e-3 m and same Top-1 (these change floating-point summation order).

## 3. What happened

- The invariance checks for the final checkpoint were specified to run on a fixed list of 100 development windows. That list was drawn, by a registered rule, only from windows with L_w ≥ 1 (stratified by L_w), because it also serves a throughput measurement of swap enumeration.
- Consequence: all 100 windows have a full S0, so no S0 input on the list has a fully invalid slot, and T3 was recorded as "not applicable (0 windows)". The executor did not substitute other windows.
- On those 100 windows the other checks gave: same-input repeat bitwise identical; permutation max difference 2.29e-5 m; batch-composition max difference 2.82e-4 m; no Top-1 change.
- Earlier, on an intermediate checkpoint (epoch 48 of 100, same training run family, not the final model), T3 was run on 16 windows; 1 of them had a fully invalid slot, and the output was bitwise unchanged.
- Facts about the development split (2,915 windows): 423 windows have an S0 with fewer than 14 objects (all with L_w = 0); 2,455 windows have L_w ≥ 1. The label-free action ledger for the final checkpoint (all deletions and swaps, 1,688,922 forward passes) has already been computed; no outcome labels have been joined to it yet.

## 4. Options that have been mentioned (not exhaustive, none preferred)

- (a) Leave T3 as "not applicable" for the final checkpoint and cite the intermediate-checkpoint result with its limits.
- (b) Run T3 on S0 inputs of some or all of the 423 windows whose S0 is not full.
- (c) Run T3 on deletion-state inputs of the 100 listed windows (1,400 inputs; in each, the padded tail slot is fully invalid).
- (d) Something else.

## 5. Questions

1. Does T3 need to be run on the final checkpoint before development-set outcomes are scored, or is "not applicable" with the earlier result adequate? Why?
2. If it should be run: on which inputs (S0 of non-full windows, deletion states, both, other), and on how many? What would make the choice defensible as fixed in advance rather than chosen after the fact?
3. What pass criterion is appropriate: the registered bitwise criterion, a numerical tolerance, or both reported? If a tolerance, which of the existing ones and why?
4. What kind of perturbation of the invalid slot's values is appropriate (e.g. random values, extreme values, copying a real object's values)? Does the answer depend on anything about the model you would want checked first?
5. How would each possible outcome (unchanged / changed within tolerance / changed beyond tolerance) bear on interpreting the deletion and swap results?
6. Anything in this situation you think is being overlooked.
