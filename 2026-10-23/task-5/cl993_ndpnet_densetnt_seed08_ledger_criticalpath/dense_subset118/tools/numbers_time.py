"""Times of the 0.1 m subset from the speed of the main rewrite on the same cards (RATE line 'before', one process of four), and the pace of the all-window checks. Writes outputs/NUMBERS_TIME_02.txt (new)."""
import re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; L = (H.parent / 'n0_entry/records/cl1187_state118_02').read_text(encoding='utf-8'); s = {float(x) for x in re.findall(r'before (0\.\d+) running', L)}; assert len(s) == 1; s = s.pop(); n = 12294492
m = [float(x) for x in re.findall(r' ptu rc=0 PASS ([0-9.]+) min', L)]; now = [float(x) for x in re.findall(r'main s per forward (0\.\d+) before', L)]
t = [f'FORWARDS a seed {n} ; seconds per forward of one process {s} ; four processes ; hours a seed {n * s / 4 / 3600:.1f} ; three seeds {3 * n * s / 4 / 3600:.1f}', f'CHECKS ptu shards done {len(m)} of 144 ; minutes a shard {min(m)} to {max(m)}', f'MAIN slower during the checks by {100 * (min(now) / s - 1):.1f} to {100 * (max(now) / s - 1):.1f} percent']
(H / 'outputs/NUMBERS_TIME_02.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(t) + '\n'); print('\n'.join(t))
