"""n0_checks_r6.py = n0_checks_r5.py + option --deltas: the N1 / N1b amplitudes whose inputs check T builds (default: all registered). U keeps every registered amplitude, P is zero amplitude, N2 keeps both. Every replacement must match once."""
import difflib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; src = H.parent / 'n0_entry/n0_checks_r5.py'; a = src.read_bytes().decode(); t = a
R = [("r5 supersedes n0_checks_r4.py (a3e004e8): the same checks run against n0_ledger_r4.py (N2 without O); nothing else changed.\n", "r5 supersedes n0_checks_r4.py (a3e004e8): the same checks run against n0_ledger_r4.py (N2 without O); nothing else changed.\nr6 = r5 (2ae09dbb) + --deltas: the N1 / N1b amplitudes of check T (CL1187 section 2 item 2 runs 0.1 m first); the amplitude index of the stream is the registered one; nothing else changed.\n"),
     ("args = ap.parse_args()\n", "ap.add_argument('--deltas', default=','.join(f'{d:g}' for d in n0.DELTAS))\nargs = ap.parse_args()\ndeltas_T = tuple(float(x) for x in args.deltas.split(','))\nassert deltas_T and set(deltas_T) <= set(n0.DELTAS)\n"),
     ("              checks_sha256=n0.sha(Path(__file__)), counts={}", "              checks_sha256=n0.sha(Path(__file__)), deltas_T=deltas_T, counts={}"),
     ("    for product, levels in (('N1', n0.DELTAS), ('N1b', n0.DELTAS)):\n        for amp in levels:\n            _, items = n0.plan(row, product, amp, wi)\n", "    for product, levels in (('N1', deltas_T), ('N1b', deltas_T)):\n        for amp in levels:\n            _, items = n0.plan(row, product, amp, wi)\n")]
for x, y in R: assert t.count(x) == 1, (t.count(x), x[:80]); t = t.replace(x, y)
assert hashlib.sha256(a.encode()).hexdigest().startswith('2ae09dbb937edba4'); compile(t, 'r6', 'exec'); (H / 'code/n0_checks_r6.py').open('xb').write(t.encode())
d = ''.join(difflib.unified_diff(a.splitlines(True), t.splitlines(True), 'n0_checks_r5.py', 'n0_checks_r6.py', n=0)); (H / 'outputs/CHECKS_R6_DIFF.txt').open('x', encoding='utf-8', newline='\n').write(d); print(d); print(hashlib.sha256(t.encode()).hexdigest())
