"""As count_top_mode.py, plus windows with L>0 whose top mode is over 1e-3 m (the only ones whose N1 gain, taken against the
main-ledger S0, changes), and the overlap of the windows between seeds. Reads S0PRE_COMPARE_01.txt only."""
import re
from pathlib import Path
t = (Path(__file__).resolve().parents[1] / 'S0PRE_COMPARE_01.txt').read_text(encoding='utf-8')
sets = {}
for seed in (20261006, 20261007, 20261008):
    rows = re.findall(rf'^OVER {seed} (\S+) max_m (\S+) mode \d+ step \d+ axis \w is_top_mode (\w+) max_in_top_mode_m (\S+) .* N (\d+) L (\d+)$', t, re.M)
    sets[seed] = {r[0] for r in rows}
    b = [r for r in rows if int(r[5]) > 0 and float(r[3]) > 1e-3]
    print(f'SEED {seed} L>0_and_top_mode_over_1e-3 {len(b)} max_top_m {max((float(r[3]) for r in b), default=0):.3f} windows {" ".join(r[0] for r in b)}')
a, b, c = sets.values()
print('OVERLAP 06&07', len(a & b), '06&08', len(a & c), '07&08', len(b & c), 'all distinct windows', len(a | b | c))
