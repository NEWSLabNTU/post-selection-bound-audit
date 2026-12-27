"""Counts from S0PRE_COMPARE_01.txt: windows over 1e-3 m whose top mode itself is over 1e-3 m, and the zero-amplitude N1 rows
in windows over 1e-3 m (N outside-of-ego slots times L). Reads the text output only. Usage: python -B count_top_mode.py"""
import re
from pathlib import Path
t = (Path(__file__).resolve().parents[1] / 'S0PRE_COMPARE_01.txt').read_text(encoding='utf-8')
for seed in (20261006, 20261007, 20261008):
    rows = re.findall(rf'^OVER {seed} (\S+) max_m (\S+) mode \d+ step \d+ axis \w is_top_mode (\w+) max_in_top_mode_m (\S+) .* N (\d+) L (\d+)$', t, re.M)
    top = [float(r[3]) for r in rows if float(r[3]) > 1e-3]
    print(f'SEED {seed} over_1e-3 {len(rows)} max_m {max(float(r[1]) for r in rows):.2f} top_mode_over_1e-3 {len(top)} top_mode_max_m {max(top):.3f} '
          f'windows_with_L>0 {sum(int(r[5]) > 0 for r in rows)} N1_zero_rows_in_them {sum(int(r[4]) * int(r[5]) for r in rows)} median_max_m {sorted(float(r[1]) for r in rows)[len(rows) // 2]:.2f}')
