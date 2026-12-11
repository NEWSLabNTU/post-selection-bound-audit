I take "reported gain" to mean the ledger's gain measured against the controls, so "upward" means the controls look weaker, or N2 looks more stable, than they really are. Nothing here has been run; three points depend on facts the packet does not give, and I flag them.

## 1 and 2. Failure modes and the component that catches each

| # | Failure mode | Bias | Caught by |
|---|---|---|---|
| 1 | Shift misses intended entries (some frames only, wrong slot, or only the auxiliary arrays, which the predictor ignores, giving an inert control) or touches unintended ones (ego, invalid frames, other columns) | Upward if under-applied; otherwise unpredictable | T |
| 2 | Wrong vectors: length not δ, seed or draw order not as written, one shared vector for all objects in N1b, wrong object picked | Unpredictable | U |
| 3 | Shifts accumulate because the cached S0 is edited in place; invisible at amplitude 0 because adding zero changes nothing | Downward, growing with L | T |
| 4 | N2 shift inconsistent across a window's actions (new vector per action, candidate shifted twice or not at all) | Unpredictable; upward if the shift is absent | T extended to N2, plus U |
| 5 | Packed run does not reproduce the ledger's S0: wrong checkpoint, mode, precision or map, or batch noise above the registered bound | Unpredictable | Q⁺ |
| 6 | N2 batch layout or keys differ from the ledger's, so batch noise (up to 1e-3 m) is mixed into the ε = 0.01 m effect | Downward (N2 looks less stable) | W |
| 7 | Row bookkeeping: draws dropped or duplicated at the short last batch, outputs filed under the wrong key | Unpredictable | Q⁺ with a key count; S′ if needed |
| 8 | Shift lost to number format (float32 cannot hold 0.01 m at coordinates above about 1e5 m) | Upward | T |

**Smallest set: T, U, Q⁺, W, and S′ under one condition.**

- **T** runs on every draw and every N2 action, at every non-zero amplitude, on the tensors actually passed to the predictor.
  - The S0 cache it compares against must match the ledger's S0 digest at the start and end of each window; that is what exposes mode 3.
  - Exact equality with the drawn vector cannot hold in floating point. T should require bytes equal off-target and report the realised shift length on-target against a stated bound.
  - For N2 the reference is the amplitude-0 build whose digests W has matched.
- **U** is needed because T takes the production vector and object choice as given.
- **Q⁺** is Q extended to the first and last packed batch of each window, plus a check that every draw key is stored exactly once.
- **W** as in the packet, with the conditions in section 4.
- **S′** is S moved to δ = 3 m: replay a fixed subset of windows in reversed packing order and require per-key agreement within tolerance. It is needed only if the analysis pairs draws with swaps by index (I cannot tell from the packet). For pooled statistics a within-window permutation changes nothing.

Left out:

- **P**: it is T at amplitude 0. Any byte the builder corrupts at zero it also corrupts at δ > 0, where T's "zero elsewhere" clause sees it.
- **R**: beyond Q it only sees faults in later or short batches, and the last batch shows those.
- **S as written**: once inputs equal S0, every draw is the same forward computation, so repeating it tells nothing about the draw.
- **V**: see section 4.
- **X**: it tests the predictor's translation behaviour, which the experiment code cannot break, using shifting code production never runs. A failure would not identify a fault.

## 3. Is a prediction comparison needed at amplitude 0 for N1 and N1b?

Yes, but not per draw. Input equality says nothing about what lies between the arrays and the stored predictions: which of the three checkpoints, evaluation mode, precision, the window's map, output decoding and the window key. Those are properties of the model or the window, so each window needs checking once.

- **Q is nearly enough.** It misses state carried between batches and handling of the short last batch, so add the last batch (Q⁺). That is roughly a third of a pass per model, against a full pass for R.
- **R is not required**, for the reason above.
- **S is not required.** Its bitwise criterion is also stricter than production can honour, since packed rows never share S0's batch composition.
- **One limit:** no amplitude-0 forward check can see within-window row-to-key errors, because all rows are identical. That is why S′ exists.

At amplitude 0, N1 and N1b produce the same tensors, so one run serves both if they share packing and storage code.

## 4. V or W for N2?

W gives the same assurance about the code, on two conditions. Everything V can detect is one of three things:

- **A property of an action's input.** The digests cover this for all windows.
- **A property of the predictor or environment.** This is global, so a bitwise subset covers it.
- **A property of batch layout or keying.** A subset covers this only if layout is also checked everywhere.

The conditions are:

1. The digest covers everything the predictor reads, including masks and the map, and is taken at the predictor boundary. I cannot confirm this from the packet.
2. The ordered action keys per batch are compared with the ledger's for all windows, and the subset is fixed by rule: all three models, L = 0, single-batch windows, largest L, and the first and last windows processed.

If either condition cannot be met, run V. It is feasible, and it is the one part of the registered sentence that is, so replacing it is a choice and should be recorded as a deviation.

## 5. Tolerance

Use the registered 1e-3 m with the same top mode as the pass/fail rule for any comparison under different batch composition.

- **Bitwise** is already known to fail there for benign reasons.
- **A threshold near 1e-5 m** turns one test's observation into a limit whose tail over about 10⁶ rows is unknown, so a failure would be ambiguous.
- **A failure at 1e-3 m** contradicts a registered bound. It means the predictor read something different, was in a different state, or the output was misfiled. Stop and do not run.

Also log the maximum difference, with an advance rule that anything above 1e-4 m is investigated before freezing. Write down beforehand that a top-mode flip with all trajectories within tolerance still counts as a failure, since batching alone would then move a top-mode metric.

Where composition is identical (W's subset), use bitwise.

## 6. What no label-free check catches

Faults on the truth side. This is where predictions meet truth: frame and time alignment, truth validity masks, the sign of the gain, and the pairing of control rows with ledger actions. The label-free checks show the predictions are what the registration says; they do not show the statistic computed from them is right.

Write down in advance:

- **Scoring test on pseudo-truth.** Run the scoring code with the ledger's S0 prediction as truth. The answers are known: S0 has zero error and no action has positive gain.
- **Sealed predictions.** Hash the full prediction store before truth is read, so nothing upstream can change afterwards.
- **Analysis plan.** Fix the headline statistic and amplitude, the exclusion rules including missing truth, and the conclusion attached to each outcome.
- **Expected patterns.** State that control effect should shrink as δ falls and that N2 at ε = 0.01 m should be close to the ledger, with the disposition if either fails.
- **Post-truth changes.** Any code change after truth is read is reported as a deviation, with both results shown.