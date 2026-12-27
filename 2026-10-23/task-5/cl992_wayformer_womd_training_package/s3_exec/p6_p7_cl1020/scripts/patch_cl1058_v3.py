"""Version 3 of rehearse_cl1058.py, mode real only.  Reason: the ledger was made with 1 CPU thread, the waiter's segments run with 4, and on a CPU that moves last
digits, so gate V (bitwise) refused.  The main segments now run with the waiter's settings, as rehearse_p7g.py does in h17.  No check is changed."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'code/cl1058_rehearsal/rehearse_cl1058.py'
t = f.read_bytes().decode()
for old, new in [
    ("    ref = must('r_segment_1',", "    before = dict(os.environ)                   # the thread settings of the released waiters\n    for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):\n"
     "        os.environ.pop(name, None)\n    os.environ['OMP_NUM_THREADS'] = '4'\n    ref = must('r_segment_1',"),
    ("    must('r_input_gates',", "    os.environ.clear()\n    os.environ.update(before)\n    must('r_input_gates',"),
]:
    assert t.count(old) == 1, old
    t = t.replace(old, new)
f.write_bytes(t.encode())
