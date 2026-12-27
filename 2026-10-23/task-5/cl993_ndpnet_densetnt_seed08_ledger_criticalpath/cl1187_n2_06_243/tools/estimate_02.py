"""New time table of 243 after the three measured speeds. Usage: estimate_02.py <saved output of progress243 with the RATE lines> <out, new>
A unit of work is one second of S0 forwards of one process on 118 (make_shards.py), so a rate of 1.14 means 1.14 times the speed of one process on 118. N2 and the subset are scaled by rows: assumption."""
import datetime as d, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; K = H.parent / 'cl1180_n1zero243'; t = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace'); out = []
total = json.loads((K / 'shards/SHARDS.json').read_text())['work_hours_118']; r = {int(a): float(b) for a, b in re.findall(r' RATE ([123]) processes ([\d.]+) work per s ', t)}; assert set(r) == {1, 2, 3}
fast, slow = max(r.values()), min(r.values()); one = r[1]; met = d.datetime(2026, 12, 14, 15, 37, 59)  # CONDITIONS_MET, clock of 243
assert re.search(r'^2026-12-14T15:37:58\+0800 CONDITIONS_MET ', t, re.M)
out.append(f'SPEED one {r[1]:.3f} two {r[2]:.3f} three {r[3]:.3f} two_over_one {r[2] / r[1]:.3f} three_over_one {r[3] / r[1]:.3f} chosen 1')
out.append(f'WORK one_seed_N1_hours_of_one_process_on_118 {total:.2f}'); end = {'fast': met, 'slow': met}
rows = 2 * 2996460 + 2 * 3150786  # the 0.1 m reading subset of one seed: N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m
for name, w in (('zero_N1', total), ('zero_N2', total * 3150786 / 2996460), ('subset_01m', total * rows / 2996460)):
    h = {'fast': w / fast, 'slow': w / slow}
    for c in end: end[c] += d.timedelta(hours=h[c])
    out.append(f'SEED06 {name} one_process_118_hours {w:.1f} hours {h["fast"]:.1f} to {h["slow"]:.1f} end {end["fast"]:%m-%d %H} to {end["slow"]:%m-%d %H}')
Path(sys.argv[2]).open('x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print('\n'.join(out))
