# Acceptance plan r7: supplement 02, reply 03 and supplement 04 (MTR WOMD)

Governing: `SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md` (adc438b6) section 3; `REPLY03_MTR_WOMD_FIRST_READ_20261222.md` (86210f04) sections 2 to 4;
`SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md` (20ccf52c) section 3, which withdraws the per-window FDE number of reply 03.
Replaces r6 (kept), whose run of 22:34 passed every check. Two reviewers who had not written the programs then found no wrong number, but
two places where the programs or their acceptance did not do what the plan said (their scripts: `records/evidence_r6/`):
1. after two failed writes of F_statistics that record could not be written again by the parent, although the text said it could; an
   analysis that failed in the stream could not be finished either;
2. the acceptance programs accepted a list with one value per window when it did not carry the name FDE, and did not compare the joint
   members with the seeds' sealed records, so a wrong pooled band passed.
Both are corrected in new files. Unchanged since r6: `mtr_sink34.py`, `projection33.py`, `profile33.py`, `projection_sign/`, `made35.py` and every
number. New: `staged_r7.py`, `endpoint36.py` (text; pooled values no longer depend on a seed that failed its gate), `check_extra36.py`,
`check_records36.py`, `NAMES36.txt` (made by `make_names36.py`). PC only, made-up data, no labels, no server.
Every input of the joint step is written by `staged_r7.py` itself, one process per seed. Driver: `drive36.py`. Outputs: `records/r7/`.
A line that starts with `!!` in `SUMMARY.txt` did not end as expected.

| # | Property | Must pass | Must be refused | Expected value from |
|---|---|---|---|---|
| 1 | Retained IDs 0..5, winner inside, no ties: the same numbers as NDPNet's program | `run_ndpnet36.py`, three seeds, no tolerance | `run_refuse36.py` 5: comparing places instead of raw IDs | `projected.py` 5fb6d2b0 |
| 2 | Windows whose Top-1 is outside the six are counted | `run_reference36.py` | fault `drop_outside` | independent program |
| 3 | g - B <= D <= g for every deletion, both versions, both sides | all runs complete | faults `big_D`, `small_D`, `big_D_top1` | addendum v0.10 |
| 4 | The donors are those item 12a drew | digests equal | fault `other_donor`; another digest stored by the parent | item 12a's own result |
| 5 | Three seeds reach `complete` with the registered wording | `run_joint36.py` | `run_missing36.py`: addendum absent or changed: the wording is named alone | addendum bytes |
| 6 | A fault in projection, 12b or the endpoint aggregates, wherever it arises, leaves all other files byte-equal, asks for no second read, and tells the parent what exists only in memory | `run_joint36.py` | seventeen faults: in the stream, in the computation, in the call itself, in the donor digest; four analyses that return no document; failed writes in the seed process and in the writer; changed records; a fault in the joint step | the run without the fault |
| 6a (new) | What a fault or two failed writes left open can be finished in the same process, without opening the truth again: afterwards every member has the bytes of the good run | `run_refuse36.py` 1 and 2: each of the seventeen faults; four records, and all seven, refused twice | a second pass that stops early or is out of order: refused, nothing changed | the good run |
| 7 | 12b: coordinates averaged with all 64 stored weights, then the error; Top-1 and registered CV beside it | `run_reference36.py`, 117 cells; `run_ndpnet36.py`, Top-1 and CV | absolute errors or distances first; six only; weights renormalised | independent program; plan v2 line 293 |
| 8 | Statistics code, streams, denominators, main numbers unchanged | `check_code36.py`; `run_joint36.py` | - | delivered digests; original programs on the same data |
| 9 (reply 03) | The F and C journals hold no FDE per action; every other column keeps its bytes | `run_joint36.py` against the original journals with two columns cut out; `check_records36.py` | an FDE column put back, declared or not | original programs |
| 10 (supplement 04) | Five endpoint aggregates for three seeds; the pooled value is the equal-weight mean of the passing seeds; W4, W2 only of a passing seed | `run_endpoint36.py`: points, standard errors, 2,000 replicate means, pooled points and band | one field taken out of a seed or of the pooled part; pooled value moved, or a single seed's; seeds swapped | second calculation in plain loops from the generator's truth; amendment 02 r5 |
| 10a (supplement 04) | H and Hdel choose their winner by FDE; Hdel is 0 at L = 0 | `run_endpoint36.py` | the ADE winner; deletions counted at L = 0: do not agree | same |
| 10b (supplement 04) | W4 and W2 use the corrections of frame 30 and the acts and choices made on ADE | `run_endpoint36.py`; the same corrections give back the stored ADE W4 and W2 window by window | corrections of frame 29; everything at frame 29: do not agree | same |
| 10c (supplement 04) | E_FDE is the S0 FDE of the native totals | `check_records36.py`, `check_extra36.py` | moved by 1e-6 mm | native totals |
| 10d (supplement 04) | No record and no member holds an FDE of a window or of an input as a number written down. (It can still be worked out: from the registered ADE per action, and for single windows from the replicate means. That is for the coordinator, see the delivery.) | `check_records36.py`, `check_extra36.py` on every seed and member | `run_records36.py`: a column, a row field, an array, or a list or one number per window under the name FDE, a neutral name or a known name, in each of the nine records; `run_refuse36.py` 3: the same in the four joint members; fault `FDE_column` | - |
| 10e (new) | A joint member shows what the sealed records of the three seeds give, intervals and bands included | `check_extra36.py` on three and on two passing seeds | bands moved, of another field, of one seed, of two of three; joint interval moved; records of another seed or none | the registered programs on the sealed records |
| 10f (new) | A record belongs to its seed, to these F and C bytes and this index, and is complete | `check_records36.py` | each record taken from another seed; blank tables, cells, replicates; not-a-number arrays | the F and C files |
| 11 (reply 03) | 12b on arm C with C's trajectories and F's windows and tiers; a fault there changes nothing of F | `run_reference36.py`, `run_ndpnet36.py` | faults `cert_stream`, `cert_call`, `C_breaks` | independent program |
| 12 (not listed) | Every one of the 16 registered files is needed: a seed stops before the first label. Loss prevented: a read whose projection cannot be finished | all runs | `run_missing36.py`: one byte more in each file | - |
| 13 (not listed) | The acceptance program refuses incomplete or swapped files. Loss prevented: an incomplete first read taken as complete | the unchanged pair | `run_refuse36.py` 3 and 4b: about ninety single changes | `KEYS33.txt`, from NDPNet's program |
| 14 (not listed) | Time and memory at 5,858 windows | `run_scale36.py` completes | - | observed only |

Reply 03 section 3 withdrew the example "each path's error first, then weighted"; row 7 uses the replacements it names.
