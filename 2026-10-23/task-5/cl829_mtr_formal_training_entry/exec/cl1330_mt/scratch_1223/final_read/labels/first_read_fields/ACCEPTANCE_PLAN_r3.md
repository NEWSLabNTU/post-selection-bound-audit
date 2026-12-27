# Acceptance plan r3: supplement 02, projection at site S7 and item 12b (MTR WOMD)

Governing: `SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md` (adc438b6), section 3. PC only, made-up data, no labels, no server.
Program under test: `staged_r4.py`, `mtr_sink32.py`, `projection32.py`, `profile32.py`, `projection_sign/`, `check_extra32.py`.
All input files of the joint step are written by `staged_r4.py` itself (`run_seed32.py`, one process per seed). None is made by hand.
Driver: `drive32.py`. Outputs: `records/r3/`.

| # | Property (supplement 02, section 3) | Must pass | Must be refused | Expected value from |
|---|---|---|---|---|
| 1 | With retained IDs 0..5, the winner inside and no ties: the same numbers as NDPNet's program | `run_ndpnet32.py`, three seeds: point, intervals, replicates, donors, companion cells equal without tolerance | `run_refuse32.py` 5: one deletion returns its six in another order; ours is unchanged, comparing places changes "switched" | output of `projected.py` 5fb6d2b0 on the same data |
| 2 | Windows whose Top-1 is outside the six are counted | `run_reference32.py`: their number, and all windows present | fault `drop_outside`: this analysis fails; a file with one window fewer is refused | independent program |
| 3 | g - B <= D <= g for every deletion | all runs complete | fault `big_D`: this analysis fails with ArithmeticError | addendum v0.10 |
| 4 | The donors are those item 12a drew | digests equal in all runs | fault `other_donor`: `donor_sequence_mismatch`; also a different digest stored by the parent | digest taken from item 12a's own result |
| 5 | Three seeds reach `complete` with the registered wording | `run_joint32.py` | `run_missing32.py`: addendum absent, addendum changed: acceptance refuses and names the wording alone | addendum bytes |
| 6 | A fault in projection or 12b leaves main table, supplement, C status, statistics, F and C journals byte-equal and asks for no second read | `run_joint32.py` | faults `paths_stream`, `paths_compute`, `bias_stream`, `bias_compute`, failed writes in the seed process and in the writer: acceptance refuses and names the part | the run without the fault |
| 7 | 12b: coordinates averaged with all 64 softmax weights, then the error; beside Top-1 and CV, 1, 2, 3 s | `run_reference32.py` (all 117 cells); `run_ndpnet32.py` (Top-1 and CV cells against NDPNet's `profiles`) | distances or absolute errors first, then weighted; retained six only, renormalised or not | independent program; plan v2 line 293 |
| 8 | Statistics code, streams, denominators and main numbers unchanged | `check_code32.py`; `run_joint32.py`: main table, supplement, C status, statistics, journals byte-equal to the original programs | - | delivered digests; original programs on the same data |
| 9 (not listed) | Absent or changed registered files stop a seed before the first label. Loss prevented: a read whose projection cannot be finished | all runs | `run_missing32.py`: nothing taken from any stream | - |
| 10 (not listed) | The general case (own raw IDs, exact ties, entries and exits) is right. Loss prevented: property 1 cannot see it | `run_reference32.py`, three seeds; `run_refuse32.py` 6 (tie rule) | the older tie rule gives other switches on the tie window | `reference32.py`, written from the text by a session that did not see this program |
| 11 (not listed) | Time and memory at 5,858 windows. Loss prevented: a seed process that runs out of memory after the read | `run_scale32.py` completes | - | observed only |

Known before the run: one example the supplement asks to refuse cannot fail. For a signed error along a fixed axis, "each path's error first, then
the weighted mean" equals "coordinates first" whenever the weights sum to one. Property 7 is therefore tested with unsigned errors and with the six-path versions,
and the equality of the signed version is shown and disclosed.
