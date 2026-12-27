# Acceptance plan r6: supplement 02, reply 03 and supplement 04 (MTR WOMD)

Governing: `SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md` (adc438b6) section 3; `REPLY03_MTR_WOMD_FIRST_READ_20261222.md` (86210f04) sections 2 to 4;
`SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md` (20ccf52c) section 3, which withdraws the per-window FDE number of reply 03.
Replaces r4 (kept), run once at 22:21 and superseded by supplement 04 at 22:23. Two of its checks failed, both by a wrong expectation in
the test: a C journal names the digest of its F journal, which changes with the removed columns; and a made-up window with a missing
frame had no acceleration, so the two constant velocities were equal there. Both were corrected in r5 (kept), run at 22:30: every check
passed but one, in two seeds: the made-up data could not tell the deletion best by ADE from the one best by FDE. `made35.py` adds paths that
bend in time. No program under test and no acceptance program has changed since r5. PC only, made-up data, no labels, no server.
Under test: `staged_r6.py`, `mtr_sink34.py`, `projection33.py` and `profile33.py` (unchanged since r4), `endpoint34.py`, `projection_sign/`,
`check_extra34.py`, `check_records34.py`.
Every input of the joint step is written by `staged_r6.py` itself, one process per seed. Driver: `drive35.py`. Outputs: `records/r6/`.
A line that starts with `!!` in `SUMMARY.txt` did not end as expected.

| # | Property | Must pass | Must be refused | Expected value from |
|---|---|---|---|---|
| 1 | Retained IDs 0..5, winner inside, no ties: the same numbers as NDPNet's program | `run_ndpnet35.py`, three seeds, no tolerance | `run_refuse35.py` 5: comparing places instead of raw IDs | `projected.py` 5fb6d2b0 |
| 2 | Windows whose Top-1 is outside the six are counted | `run_reference35.py` | fault `drop_outside` | independent program |
| 3 | g - B <= D <= g for every deletion, both versions, both sides | all runs complete | faults `big_D`, `small_D`, `big_D_top1` | addendum v0.10 |
| 4 | The donors are those item 12a drew | digests equal | fault `other_donor`; another digest stored by the parent | item 12a's own result |
| 5 | Three seeds reach `complete` with the registered wording | `run_joint35.py` | `run_missing35.py`: addendum absent or changed: the wording is named alone | addendum bytes |
| 6 | A fault in projection, 12b or the endpoint aggregates, wherever it arises, leaves all other files byte-equal, asks for no second read, and tells the parent what exists only in memory | `run_joint35.py` | fourteen faults: in the stream, in the computation, in the call itself, in the donor digest; failed writes in the seed process and in the writer; changed records; a fault in the joint step | the run without the fault |
| 7 | 12b: coordinates averaged with all 64 stored weights, then the error; Top-1 and registered CV beside it | `run_reference35.py`, 117 cells; `run_ndpnet35.py`, Top-1 and CV | absolute errors or distances first; six only; weights renormalised | independent program; plan v2 line 293 |
| 8 | Statistics code, streams, denominators, main numbers unchanged | `check_code35.py`; `run_joint35.py` | - | delivered digests; original programs on the same data |
| 9 (reply 03) | The F and C journals hold no FDE per action; every other column keeps its bytes | `run_joint35.py` against the original journals with two columns cut out; `check_records34.py` | an FDE column put back, declared or not | original programs |
| 10 (supplement 04) | Five endpoint aggregates for three seeds; the pooled value is the equal-weight mean of the passing seeds; W4, W2 only of a passing seed | `run_endpoint35.py`: points, standard errors, 2,000 replicate means, pooled points and band | one field taken out of a seed or of the pooled part; pooled value moved, or a single seed's; seeds swapped | second calculation in plain loops from the generator's truth; amendment 02 r5 |
| 10a (supplement 04) | H and Hdel choose their winner by FDE; Hdel is 0 at L = 0 | `run_endpoint35.py` | the ADE winner; deletions counted at L = 0: do not agree | same |
| 10b (supplement 04) | W4 and W2 use the corrections of frame 30 and the acts and choices made on ADE | `run_endpoint35.py`; the same corrections give back the stored ADE W4 and W2 window by window | corrections of frame 29; everything at frame 29: do not agree | same |
| 10c (supplement 04) | E_FDE is the S0 FDE of the native totals | `check_records34.py`, `check_extra34.py` | moved by 1e-6 mm | native totals |
| 10d (supplement 04) | No record holds an FDE of a window or of an input | `check_records34.py` on every seed | `run_records35.py`: a column, a row field or an array put back in each of the nine records; fault `FDE_column` | - |
| 11 (reply 03) | 12b on arm C with C's trajectories and F's windows and tiers; a fault there changes nothing of F | `run_reference35.py`, `run_ndpnet35.py` | faults `cert_stream`, `cert_call`, `C_breaks` | independent program |
| 12 (not listed) | Every one of the 16 registered files is needed: a seed stops before the first label. Loss prevented: a read whose projection cannot be finished | all runs | `run_missing35.py`: one byte more in each file | - |
| 13 (not listed) | The acceptance program refuses incomplete or swapped files. Loss prevented: an incomplete first read taken as complete | the unchanged pair | `run_refuse35.py` 3 and 4b: about fifty single changes | `KEYS33.txt`, from NDPNet's program |
| 14 (not listed) | Time and memory at 5,858 windows | `run_scale35.py` completes | - | observed only |

Reply 03 section 3 withdrew the example "each path's error first, then weighted"; row 7 uses the replacements it names.
