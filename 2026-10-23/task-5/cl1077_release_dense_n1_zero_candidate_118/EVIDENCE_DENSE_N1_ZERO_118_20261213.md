# EVIDENCE: DenseTNT zero-amplitude N1 on 118, entry r4

Written by 科研（8）. "Written by" is read from `n0_ledger_r4.py` (b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461) where a line is given.

| Needed by | Evidence | Written by | Exists only at | Compared by | Status |
|---|---|---|---|---|---|
| Gate R, addendum 04 line 211 (max abs difference ≤ 1e-3 m over 6 modes and 30 frames, same Top-1, against S0) | every N1:0 row (top index, xy30, scores) | r4:494, committed r4:504 | kept | executor's shard check; final gate by me | kept by the run |
| Gate R reference | main-ledger S0 rows of the seed from 133, with the ledger file's size and mtime and the row stream digest | CL1076 step 5 fetch | kept on the PC | same | captured by CL1076 |
| Which weight, entry and action table wrote the rows | metadata table: checkpoint digest, entry digest, action code and table digests | r4:417 | kept | shard check reads it | kept by the run |
| Which windows a shard held, in what order | the shard's window list file and timing.jsonl | job script; r4:510 | kept | shard check: lists are disjoint and cover 5,858 | kept; list files must be saved with their digest |
| Completeness of a shard | receipt.json with row counts and file digests | r4:523 | kept | shard check | kept by the run |
| Library versions (torch, numpy, cudnn, CUDA) and the card | nothing in the entry writes them | not written by r4 | only while the environment is unchanged | reported in the delivery | captured at launch by the job script: required in the release |
| Other processes on the same card during the run | nothing in the entry | not written by r4 | only during the run | reported | captured by the job script: card process table at each shard start and end |
| Free space on `/` | nothing in the entry | not written by r4 | at each shard start | the floor in the release | captured by the job script |
| Cross-process reproducibility on 118 | 06 S0 run twice (CL1076 step 4); r4 against the 12-11 r1 rows (WALK step 9) | those runs | kept | executor's comparison | captured |
| Baseline of the positive-amplitude reading | registration text | not needed for the zero arm | - | - | open; to be read before any positive-amplitude release |

No row is "not obtainable". The three rows the entry does not write are captured by the job script; without them the 243 case of today repeats (no library versions in the original ledger's metadata).
