# -*- coding: utf-8 -*-
"""PC, research 11. section5.py (first version, kept) with two changes of format only: shares with four decimals, small distances as decimals, claim tags as used in the section file.
Also works out, from stored numbers alone, how much of the N2 06 window mean comes from windows with another first choice. Every number is read from a result file.
usage: python -I -B section5_02.py <result folder> <tables.json of the four-window reading>   writes <result folder>/TABLES_02.md and DERIVED_02.json"""
import json, sys
from pathlib import Path
R = Path(sys.argv[1]); src = Path(__file__).with_name('section5.py').read_text(encoding='utf-8')
for a, b in ((":.3%}", ":.4%}"), ("{20261006: '[T06]', 20261007: '[T07]', 20261008: '[T08]'}", "{20261006: '[C03]', 20261007: '[C04]', 20261008: '[C05]'}"), ("f'{v:.1e}' if abs(v) < 0.001 else", "f'{v:.1e}' if abs(v) < 0.00005 else f'{v:.5f}' if abs(v) < 0.01 else"),
             ("{d['score_min']:.3g}", "{d['score_min']:.6f}"), ("[T06]\"] for n, k in", "[C03]\"] for n, k in"), ("'TABLES.md'", "'TABLES_02.md'")):
    assert src.count(a) == 1, a; src = src.replace(a, b)
assert src.count('[TR]') >= 5; src = src.replace('[TR]', '[C06]'); exec(compile(src, 'section5_02', 'exec'))
L6 = json.loads((R / 'out/ledger_20261006.json').read_text()); e = json.loads(Path(sys.argv[2]).read_text())['other_first_choice']['N2_20261006']; far = {}
for r in e: far[r['window']] = max(far.get(r['window'], 0), r['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'] * 1e3)
m, n = L6['table_two_N2']['R_largest']['mean'], L6['table_two_N2']['windows']; s = sum(far.values()); z = dict(rows_with_other_first_choice=len(e), windows=len(far), sum_mm=s, share_of_the_window_mean=s / (m * n), mean_over_all_windows_mm=m, mean_of_the_remaining_windows_mm=(m * n - s) / (n - len(far)))
x = json.loads((R / 'out/rows.json').read_text()); t = x['table_three']; z['table_three'] = {k: t[k] for k in ('kind', 'top_two_gap_units', 'first_choices_apart_mm', 'two_modes_apart_within_ledger_mm')}; z['strict_formal_same_bytes_as_strict_zero'] = x['table_four']['strict_formal_run_same_bytes_as_strict_zero_run']
z['s0_share_within_1e-4'] = {str(q): json.loads((R / f'out/ledger_{q}.json').read_text())['table_one']['1e-4']['by_kind']['S0']['rows'] / 5858 for q in (20261006, 20261007, 20261008)}; z['2e-6_in_units'] = 2e-6 * 2 ** 24
(R / 'DERIVED_02.json').write_text(json.dumps(z, indent=1)); print(json.dumps(z, indent=1))
