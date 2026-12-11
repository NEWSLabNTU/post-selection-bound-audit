# CL1001 plan part B — addendum 05: P6 synthetic run on 241 (recorded before the generator's first run)

Supplements part A row P6 (3dd46740) and part B (8d749d91); no existing row, case or pass condition changes.

| Row | Property | Check | Passing case | Single-field refused case |
|---|---|---|---|---|
| P6-synth | delta_wf_lock.py (0f2ec47c, the bytes tested by test_delta_wf_lock.py 109784f5) parses the files the registered scoring entry wrote: formal RECEIPT/ACTIONS/WINDOWS of seed 06's full paired rehearsal (dec05_pair_01, receipt 509b277b…) and of the 07 and 08 P4 rehearsals (score.primary/formal) | `p6_synth_<TAG>_241.sh` from `exec/gen_p6_synthetic_241.py` 624e49ca979ff2ee55edfdab5fc118dafa4b6d0eaf88f674706c02b3f9587e12; aggregator ego_scorer.py 2c422b83… | LOCK rc=0; DELTA_WF_SYNTHETIC.json written; both paths agree (the script stops on any difference); three seeds 06/07/08 | P6_SYNTH_REFUSE_CONFIG: the 08 receipt digest with its last hex digit changed → non-zero rc, "STOP: 20261008: receipt digest differs", no output file |

- Receipt digests: 07 formal receipt bd0e6612cf0f3943cf5b4cd53fb0801ad56d921c2e153d7aec2978719960d1bb (read #6313, check_seed_241 INFO line); 08 formal receipt from 08's check_rehearsal INFO line after its SCORE_DONE.
- Writes only under /home/thsxw/cl1001_delta_wf_lock_01 (exec/delta_wf_lock.py and a new synthetic_<TAG> folder; the script refuses an existing folder); df printed first; runs after 08 SCORE_DONE (one CL1001 process at a time).
- Outputs are synthetic: the numbers in DELTA_WF_SYNTHETIC.json are on synthetic targets and fix nothing. The real lock run is outside CL1001 (dispatch section 5); the reviewer's release file DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md (f0ad1470) is not acted on until the owner hands it over in chat.
