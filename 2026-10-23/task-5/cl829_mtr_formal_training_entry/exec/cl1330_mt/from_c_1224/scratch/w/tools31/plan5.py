"""ACCEPTANCE_PLAN_r5.md from r4."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'ACCEPTANCE_PLAN_r4.md').read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub('# Acceptance plan r4: supplement 02 and reply 03 (MTR WOMD)', '# Acceptance plan r5: supplement 02, reply 03 and supplement 04 (MTR WOMD)')
sub('(86210f04) sections 2 to 4.\n', '(86210f04) sections 2 to 4;\n`SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md` (20ccf52c) section 3, which withdraws the per-window FDE number of reply 03.\n')
sub('Replaces r3 (kept): two independent reviews found two unguarded statements, an acceptance program that let incomplete files pass, and the\nwrong constant velocity in item 12b. PC only',
    'Replaces r4 (kept), run once at 22:21 and superseded by supplement 04 at 22:23. Two of its checks failed, both by a wrong expectation in\nthe test: a C journal names the digest of its F journal, which changes with the removed columns; and a made-up window with a missing\nframe had no acceleration, so the two constant velocities were equal there. Both are corrected here. PC only')
sub('`staged_r5.py`, `mtr_sink32.py` (unchanged since r3), `projection33.py`, `profile33.py`, `projection_sign/`, `check_extra33.py`, `check_records33.py`',
    '`staged_r6.py`, `mtr_sink34.py`, `projection33.py` and `profile33.py` (unchanged since r4), `endpoint34.py`, `projection_sign/`,\n`check_extra34.py`, `check_records34.py`')
sub('written by `staged_r5.py` itself', 'written by `staged_r6.py` itself')
sub('Driver: `drive33.py`. Outputs: `records/r4/`.', 'Driver: `drive34.py`. Outputs: `records/r5/`.')
import re
t = re.sub(r'\b(check_code|check_extra|check_records|run_[a-z]+)33\.py', r'\g<1>34.py', t)
sub('eleven faults: in the stream, in the computation, in the call itself, in the donor digest;', 'fourteen faults: in the stream, in the computation, in the call itself, in the donor digest;')
sub('A fault in projection or 12b, wherever it arises,', 'A fault in projection, 12b or the endpoint aggregates, wherever it arises,')
k = t.index('| 10 (reply 03) |')
e = t.index('\n', k)
t = t[:k] + '''| 10 (supplement 04) | Five endpoint aggregates for three seeds; the pooled value is the equal-weight mean of the passing seeds; W4, W2 only of a passing seed | `run_endpoint34.py`: points, standard errors, 2,000 replicate means, pooled points and band | one field taken out of a seed or of the pooled part; pooled value moved, or a single seed's; seeds swapped | second calculation in plain loops from the generator's truth; amendment 02 r5 |
| 10a (supplement 04) | H and Hdel choose their winner by FDE; Hdel is 0 at L = 0 | `run_endpoint34.py` | the ADE winner; deletions counted at L = 0: do not agree | same |
| 10b (supplement 04) | W4 and W2 use the corrections of frame 30 and the acts and choices made on ADE | `run_endpoint34.py`; the same corrections give back the stored ADE W4 and W2 window by window | corrections of frame 29; everything at frame 29: do not agree | same |
| 10c (supplement 04) | E_FDE is the S0 FDE of the native totals | `check_records34.py`, `check_extra34.py` | moved by 1e-6 mm | native totals |
| 10d (supplement 04) | No record holds an FDE of a window or of an input | `check_records34.py` on every seed | `run_records34.py`: a column, a row field or an array put back in each of the nine records; fault `FDE_column` | - |''' + t[e:]
(F / 'ACCEPTANCE_PLAN_r5.md').write_text(t, 'utf-8', newline='\n')
