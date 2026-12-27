# Acceptance plan r9: supplement 05 on top of plan r8 (MTR WOMD)

Governing: `SUPP05_MTR_WOMD_REGISTRATION_ALIGN_20261223.md` (3b2baa82) sections 1 and 2, and the page it names,
`REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md` (275fcb66), Parts A and B; that page is not signed yet.
Plan r8 (f1fd690c, kept) and its run of 23:43 stay valid for every row that is not listed here. Supplement 05: "改动之后，只重跑受影响的
那几项和一次三颗完整路径。没有改到的结果照用，不重做。"

Changed programs, each a new file: `projection39.py` (note, reasons for what is not computed, the joint document names what is absent),
`endpoint39.py` (digest of the ordered window list; compared between passing seeds), `profile39.py` and `mtr_sink39.py` (names and text
only), `staged_r9.py`, `check_records39.py`, `check_extra39.py`, `SHAPES39.txt`. No statistic, stream, draw or number changes.
Two reviewers who had not written version 8 read it in the night; what they found is in the rows marked "review" (their scripts:
`records/evidence_r8/`). They found no wrong number and one acceptance fault, row 10e.
Driver: `drive39.py`, outputs `records/r9/`. PC only, made-up data, no labels, no server. A line that starts with `!!` in `SUMMARY.txt`
did not end as expected. The driver was tried in a scratch folder before this plan was fixed, to remove faults of the tests themselves.

| # | Property | Must pass | Must be refused | Expected value from |
|---|---|---|---|---|
| 15 | A pooled band needs one ordered window list in the passing seeds; each seed's record holds the digest of its list | `run_refuse39.py` 4c, same lists: five bands | 4c: two windows exchanged in one passing seed, the same number of windows: no pooled band, the reason written, the points kept; one window fewer: nothing pooled. `run_records39.py`: digest changed or gone | registration page B3, line 108 |
| 16 | The 2,000 replicate means stand in the seed's private record only | `check_extra39.py` on the joint members | `run_refuse39.py` 3: the means put into the pooled part, or into the part of one seed | page B5, line 128 |
| 17 | What is not computed stands in the output as absent: `fixed6`, `replace`, `magnitude_motion`, `sign_motion`, in the seed's record and in the joint document | all runs | each of the four written as 0 where its reason stands, and as 0 where its value would stand; each reason taken out; in the seed's record (`run_records39.py`) and in the joint document (`run_refuse39.py` 3) | page A3 item 8, line 38 |
| 18 | The note says which sites share the evaluation set (S1, S5, S6, S7) and names the page as its basis | read by the reviewer | - | page A2, line 23 |
| 9, 10d (review) | The row descriptors and the header of the F and C journals hold names, counts and one CV loss, nothing else | `check_records39.py` on every seed | nine changes of an F row, seven of its header, four of a C row: a list, a text or a number where it does not belong | the writer, `Journal` in `staged_r9.py`; `fit29/native.py` `menu` |
| 10f (review) | A record belongs to its seed. By value: seven rows of the table and the losses, actions and deletions of the projection are worked out from the F journal. By its header only: the other arms, the choices, item 12a, the executed share, item 12b of F, the order of the replicate rows | same | six table values moved by 1e-6 mm; four counts and the number of deletions larger by one | the F journal |
| 13 (review) | Correct but rare files are not refused; a missing record does not make others look wrong | `run_records39.py`: a pooled correlation that is blank because all values are equal; F_product alone gone: it alone is named | C complete with nothing beside it: F accepted, C named with where to look | registered `projection_sign.py`; `executed29.py` |
| 6a (review) | A second pass is the ledger that was read: a digest per window over the three losses of every input, in memory, decides. Before, only S0 was compared | `run_seed39.py`, `run_refuse39.py` 1: each stream fault finished with the right F and C; `run_finish39.py`: eight kinds of seed, 64 random sequences | one window short; out of order; another seed; C for F and F for C; one deletion of one window half a metre away; C whose S0 is that of F; other draws: refused, nothing changed | the first pass |
| 10e (review) | What is due is there, whatever the repeated joint step gives: exit status, main table and supplement once a seed passed, the four members beside them, and C status and C against F for every passing seed whose C journal is sealed. Before, a fault that came back in the repeated step was missing from both and the folder was called complete | `check_extra39.py`: three, two, one, no passing seed; without C, or with a broken C stream: exit 3, complete for F, the seed named | `run_refuse39.py` 2b: main table, supplement, statistics, C status and C against F fail in both; C of one seed not restored; the parent forgets to name C to the writer | registered `mtr_parent29.py`, `mtr_sink39.py` |
| 5, 6, 8, 10 | As in plan r8, on the new programs: one path of three seeds from start to end, with three and with two passing seeds, and every fault and failed write once more | `run_joint39.py`, `run_endpoint39.py`, `check_extra39.py`, `check_code39.py`, `run_missing39.py` | `run_refuse39.py`, the same as in r8 and the cases above | as in plan r8 |

Not run again, because nothing behind it changed: comparison with NDPNet's program and with the independent program (rows 1, 2, 7, 11), time and
memory (row 14), 170 windows from start to end (one seed of 170 windows is run and accepted here).
