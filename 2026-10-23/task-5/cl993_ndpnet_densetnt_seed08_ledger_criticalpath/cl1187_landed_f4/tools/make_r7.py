"""Makes code/n0_ledger_r7.py from r4 and code/n0_landed_check_r4.py from r3: the landed displacement is kept as float64 instead of float32. Every replacement must hit exactly once. Writes outputs/R7_DIFF.txt."""
import difflib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; a = (CP / 'cl1147_118_abd/code/n0_ledger_r4.py').read_text(encoding='utf-8'); c = (CP / 'cl1187_dense_checks/code/n0_landed_check_r3.py').read_text(encoding='utf-8'); sha = lambda t: hashlib.sha256(t.encode()).hexdigest(); assert sha(a).startswith('b0364fad81ce')
def edit(t, pairs):
    for x, y in pairs: assert t.count(x) == 1, (t.count(x), x[:80]); t = t.replace(x, y)
    return t
b = edit(a, [
 ('Usage: python -B n0_ledger_r4.py --model', 'Usage: python -B n0_ledger_r7.py --model'),
 ('     file S0_0.sqlite, key S0, no displacement and no landed table.\n"""', '''     file S0_0.sqlite, key S0, no displacement and no landed table.

r7 supersedes n0_ledger_r4.py (b0364fad) for positive amplitudes. One change, in what is recorded, not in what the model sees:
  the landed displacement is stored as float64 (dxy <f8 [m, 21, 2]). As float32 it is not always exact: where an object stands
  within about the displacement of a coordinate axis, float64(after) - float64(before) of two float32 numbers of very
  different size has more than 24 significant bits. r4 stopped there by its own assertion (walk over all windows, 118, 12-14).
  The assertion that the subtraction is exact in float64 (a + d == b) is as before.
"""'''),
 ('    Returns (objects <i8 [m], dxy <f4 [m, HISTORY, 2]) with NaN where a frame was not moved."""', '    Returns (objects <i8 [m], dxy <f8 [m, HISTORY, 2]) with NaN where a frame was not moved."""'),
 ("    out = dxy.astype('<f4')\n    assert np.array_equal(out.astype(np.float64), dxy, equal_nan=True), 'landed displacement not exact in float32'\n    return objects, out\n", '    return objects, dxy\n'),
 ("'table landed: objects <i8 [m], dxy <f4 [m,21,2] = float64(after) - float64(before) in the model input dtype; '", "'table landed: objects <i8 [m], dxy <f8 [m,21,2] = float64(after) - float64(before) in the model input dtype; '")])
d = edit(c, [('r3 supersedes n0_landed_check_r2.py (ee8e2f0a): the same check D run against n0_ledger_r4.py; the arm S0 holds no landed table, like main.\n', 'r3 supersedes n0_landed_check_r2.py (ee8e2f0a): the same check D run against n0_ledger_r4.py; the arm S0 holds no landed table, like main.\nr4 supersedes n0_landed_check_r3.py: the same check D run against n0_ledger_r7.py, which stores dxy as float64; the negative control moves one value by one float64 spacing.\n'),
 ('RUN is a run of n0_ledger_r4.py --predictor', 'RUN is a run of n0_ledger_r7.py --predictor'), ('one stored value moved by one float32 spacing must fail.', 'one stored value moved by one float64 spacing must fail.'),
 ("spec = importlib.util.spec_from_file_location('n0_ledger_r4', HERE / 'n0_ledger_r4.py')", "spec = importlib.util.spec_from_file_location('n0_ledger_r7', HERE / 'n0_ledger_r7.py')"), ("n0_sha256=n0.sha(HERE / 'n0_ledger_r4.py')", "n0_sha256=n0.sha(HERE / 'n0_ledger_r7.py')"), ("'run was not written by this n0_ledger_r4.py'", "'run was not written by this n0_ledger_r7.py'"),
 ('moved by one float32 spacing."""', 'moved by one float64 spacing."""'), ('bad_dxy[m, t, c] = np.float32(bad_dxy[m, t, c]) + np.spacing(np.float32(bad_dxy[m, t, c]))', 'bad_dxy[m, t, c] = bad_dxy[m, t, c] + np.spacing(bad_dxy[m, t, c])'), ("np.frombuffer(d, '<f4').reshape(-1, H, 2)", "np.frombuffer(d, '<f8').reshape(-1, H, 2)")])
for n, t in (('n0_ledger_r7.py', b), ('n0_landed_check_r4.py', d)): (H / 'code' / n).open('xb').write(t.encode()); print(sha(t), n)
out = ''.join(difflib.unified_diff(a.splitlines(1), b.splitlines(1), 'n0_ledger_r4.py', 'n0_ledger_r7.py', n=1)) + ''.join(difflib.unified_diff(c.splitlines(1), d.splitlines(1), 'n0_landed_check_r3.py', 'n0_landed_check_r4.py', n=0)); (H / 'outputs/R7_DIFF.txt').open('xb').write(out.encode()); print(out)
