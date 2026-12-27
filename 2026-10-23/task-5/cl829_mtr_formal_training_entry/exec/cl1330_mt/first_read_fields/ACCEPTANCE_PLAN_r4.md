# Acceptance plan r4: supplement 02 and reply 03 (MTR WOMD)

Governing: `SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md` (adc438b6) section 3; `REPLY03_MTR_WOMD_FIRST_READ_20261222.md` (86210f04) sections 2 to 4.
Replaces r3 (kept): two independent reviews found two unguarded statements, an acceptance program that let incomplete files pass, and the
wrong constant velocity in item 12b. PC only, made-up data, no labels, no server.
Under test: `staged_r5.py`, `mtr_sink32.py` (unchanged since r3), `projection33.py`, `profile33.py`, `projection_sign/`, `check_extra33.py`, `check_records33.py`.
Every input of the joint step is written by `staged_r5.py` itself, one process per seed. Driver: `drive33.py`. Outputs: `records/r4/`.
A line that starts with `!!` in `SUMMARY.txt` did not end as expected.

| # | Property | Must pass | Must be refused | Expected value from |
|---|---|---|---|---|
| 1 | Retained IDs 0..5, winner inside, no ties: the same numbers as NDPNet's program | `run_ndpnet33.py`, three seeds, no tolerance | `run_refuse33.py` 5: comparing places instead of raw IDs | `projected.py` 5fb6d2b0 |
| 2 | Windows whose Top-1 is outside the six are counted | `run_reference33.py` | fault `drop_outside` | independent program |
| 3 | g - B <= D <= g for every deletion, both versions, both sides | all runs complete | faults `big_D`, `small_D`, `big_D_top1` | addendum v0.10 |
| 4 | The donors are those item 12a drew | digests equal | fault `other_donor`; another digest stored by the parent | item 12a's own result |
| 5 | Three seeds reach `complete` with the registered wording | `run_joint33.py` | `run_missing33.py`: addendum absent or changed: the wording is named alone | addendum bytes |
| 6 | A fault in projection or 12b, wherever it arises, leaves all other files byte-equal, asks for no second read, and tells the parent what exists only in memory | `run_joint33.py` | eleven faults: in the stream, in the computation, in the call itself, in the donor digest; failed writes in the seed process and in the writer; changed records; a fault in the joint step | the run without the fault |
| 7 | 12b: coordinates averaged with all 64 stored weights, then the error; Top-1 and registered CV beside it | `run_reference33.py`, 117 cells; `run_ndpnet33.py`, Top-1 and CV | absolute errors or distances first; six only; weights renormalised | independent program; plan v2 line 293 |
| 8 | Statistics code, streams, denominators, main numbers unchanged | `check_code33.py`; `run_joint33.py` | - | delivered digests; original programs on the same data |
| 9 (reply 03) | The F and C journals hold no FDE per action; every other column keeps its bytes | `run_joint33.py` against the original journals with two columns cut out; `check_records33.py` | an FDE column put back, declared or not | original programs |
| 10 (reply 03) | One FDE number per window; its mean is the difference of the two native totals | `run_records33.py`, also against the generator's own truth | moved by one window (alone, and together with the choice); changed by 1e-6 mm; absent | native totals; generator |
| 11 (reply 03) | 12b on arm C with C's trajectories and F's windows and tiers; a fault there changes nothing of F | `run_reference33.py`, `run_ndpnet33.py` | faults `cert_stream`, `cert_call`, `C_breaks` | independent program |
| 12 (not listed) | Every one of the 16 registered files is needed: a seed stops before the first label. Loss prevented: a read whose projection cannot be finished | all runs | `run_missing33.py`: one byte more in each file | - |
| 13 (not listed) | The acceptance program refuses incomplete or swapped files. Loss prevented: an incomplete first read taken as complete | the unchanged pair | `run_refuse33.py` 3 and 4b: about fifty single changes | `KEYS33.txt`, from NDPNet's program |
| 14 (not listed) | Time and memory at 5,858 windows | `run_scale33.py` completes | - | observed only |

Reply 03 section 3 withdrew the example "each path's error first, then weighted"; row 7 uses the replacements it names.
