## 1. Failure modes, most damaging first

| Rank | Failure | Direction of bias in reported gain |
|---|---|---|
| 1 | A correct prediction is stored under the wrong model, window, draw or action key, or one record overwrites another. | Unpredictable. The comparison can pair unrelated predictions. |
| 2 | With correct inputs, the production inference or storage path changes the prediction. For example, a later batch uses the wrong precision. | Unpredictable. The affected rows can gain or lose against their references. |
| 3 | The constructed intervention differs from the specified one. Examples include shifting invalid frames, moving the ego, or inserting an unshifted candidate into an N2 swap. | Unpredictable. A complete no-op erases the shift’s contribution, biasing gain downward if that contribution was positive and upward if it was negative. |
| 4 | The code applies valid-looking vectors from the wrong seed or draw order, or redraws an N2 object’s vector on each appearance. | Unpredictable for the registered finite set of draws. |
| 5 | Amplitude zero changes input bytes, potentially in a field the predictor ignores. | Unpredictable if the predictor uses the change. An ignored-field change alone has zero effect on gain. |

## 2. Smallest set I would register

- **Failure 1 — one keyed round trip.** Give each planned input row a unique tag, pass tagged rows through the production packer, use a stand-in predictor that returns the tag from each row, and read back the normal stored records. Compare the complete key-to-tag mapping against an independently enumerated manifest, including later and short batches. This costs no model forwards. It catches a within-window permutation even when every zero-amplitude prediction is identical.
- **Failure 2 — R for N1 and N1b, V for N2.** Compare the stored predictions by key for each model. R exercises every packed draw. V exercises every ledger action in its original batch context.
- **Failure 3 — T, extended to N2.** At each registered nonzero amplitude, check every constructed row against the expected edits to its unperturbed input. Check the intended slots, valid frames and auxiliary positions, and require untouched entries to retain their bytes. Form expected shifted values using the specified storage arithmetic so rounding an addition does not cause a false failure. For N2, build the expected action from the original object identities and their once-per-window shifts, including the candidate actually inserted by each swap.
- **Failure 4 — U.** Independently replay the written seed and draw order at each amplitude. Compare the intended object identities and vectors with production. T alone can certify faithful application of the wrong vector.
- **Failure 5 — P for every N1 and N1b draw, plus the all-action input-digest comparison from W for N2.** Match each N2 digest to its ledger action key. This checks input identity even where a changed input produces the same output.

I would omit X. The packet establishes no translation-equivariance requirement for this predictor.

## 3. Zero-amplitude N1 and N1b

**Yes. Choose R.** P establishes input identity. It cannot establish that the packed forward and storage path reproduces S0 within tolerance. Q can pass even if a window’s second batch alone is mishandled, and a short first batch in another window does not exercise that offset. S tests stricter equality for selected rows in S0’s batch context. It leaves the production packing path untested. R covers the numerical comparison for every draw, while the tag check covers draw identity.

## 4. Zero-amplitude N2

**Choose V.** W can pass if every input digest matches but a stored prediction in an unsampled window differs from its ledger prediction. The ledger supplies an exact reference for every action under the same batching and storage precision. V checks that reference for every key. Its coverage includes W’s subset forward check.

## 5. Tolerance under different batching

**Use the registered 1e-3 m bound across all trajectory outputs and require the same top-scored mode.** Exceeding the bound anywhere or changing the top mode fails the packed replay. It means the pipeline failed to reproduce S0 to the registered standard. That observation alone does not locate the fault. The earlier differences near 1e-5 m describe the earlier runs. Bitwise equality applies to V’s matched ledger replay.

## 6. One failure that requires truth

The scorer could pair each forecast step with ground truth one frame late. Before unblinding, freeze the rule mapping each forecast step to its target timestamp relative to the last history frame. Require exact timestamp agreement for baseline and perturbed scoring, and specify that a mismatch halts scoring before any gain is reported.
