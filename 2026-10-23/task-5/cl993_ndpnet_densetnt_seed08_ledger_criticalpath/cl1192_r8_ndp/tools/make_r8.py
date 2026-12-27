"""Makes code/n0_ledger_r8.py from r5 the way r7 was made from r4: the landed displacement is kept as float64 instead of float32. Every replacement must hit exactly once. Writes outputs/R8_DIFF.txt."""
import ast, difflib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; a = (H.parent / 'cl1180_n1zero243/code/n0_ledger_r5.py').read_bytes().decode(); sha = lambda t: hashlib.sha256(t.encode()).hexdigest(); assert sha(a) == 'f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a'
b = a
for x, y in [
 ('Usage: python -B n0_ledger_r5.py --model', 'Usage: python -B n0_ledger_r8.py --model'),
 ('key, objects <i8 [m], dxy <f4 [m, 21, 2]) of the arm', 'key, objects <i8 [m], dxy <f8 [m, 21, 2]; r2 to r5: <f4) of the arm'),
 ('  Each value is asserted exact in float32 and the subtraction exact in float64 (a + d == b).\n', '  The subtraction is asserted exact in float64 (a + d == b).\n'),
 ('  option the files are those of r4 except for the entry digest.\n"""', '''  option the files are those of r4 except for the entry digest.

r8 supersedes n0_ledger_r5.py (f45a3def) for positive amplitudes of NDPNet, by the change that made n0_ledger_r7.py from r4.
One change, in what is recorded, not in what the model sees: the landed displacement is stored as float64 (dxy <f8 [m, 21, 2]).
As float32 it is not always exact: where an object stands within about the displacement of a coordinate axis,
float64(after) - float64(before) of two float32 numbers of very different size has more than 24 significant bits.
The assertion that the subtraction is exact in float64 (a + d == b) is as before.
"""'''),
 ('    Returns (objects <i8 [m], dxy <f4 [m, HISTORY, 2]) with NaN where a frame was not moved."""', '    Returns (objects <i8 [m], dxy <f8 [m, HISTORY, 2]) with NaN where a frame was not moved."""'),
 ("    out = dxy.astype('<f4')\n    assert np.array_equal(out.astype(np.float64), dxy, equal_nan=True), 'landed displacement not exact in float32'\n    return objects, out\n", '    return objects, dxy\n'),
 ("'table landed: objects <i8 [m], dxy <f4 [m,21,2] = float64(after) - float64(before) in the model input dtype; '", "'table landed: objects <i8 [m], dxy <f8 [m,21,2] = float64(after) - float64(before) in the model input dtype; '")]: assert b.count(x) == 1, (b.count(x), x[:80]); b = b.replace(x, y)
(H / 'code/n0_ledger_r8.py').open('xb').write(b.encode()); out = ''.join(difflib.unified_diff(a.splitlines(1), b.splitlines(1), 'n0_ledger_r5.py', 'n0_ledger_r8.py', n=1)); (H / 'outputs/R8_DIFF.txt').open('xb').write(out.encode()); print(sha(b), 'n0_ledger_r8.py'); print(out)
bare = lambda t: [ast.dump(n) for n in ast.parse(t).body[1:]]; p, q = bare(a), bare(b); d = [i for i, (x, y) in enumerate(zip(p, q)) if x != y]; print('STATEMENTS', len(p), len(q), 'that differ', len(d), [ast.parse(b).body[1:][i].name for i in d])
