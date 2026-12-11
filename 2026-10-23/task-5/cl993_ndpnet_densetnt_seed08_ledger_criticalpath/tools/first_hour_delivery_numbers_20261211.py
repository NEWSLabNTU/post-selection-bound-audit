"""Numbers for DELIVERY_N0_FIRST_HOUR_20261211.md, read from the estimator output (no server access).

Reads n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json (estimate_hours_r2.py on the first-hour copy, landed cost from
standin_04). Usage: python -B first_hour_delivery_numbers_20261211.py OUT_TXT
"""
import json, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[1]
h = json.loads((CP / 'n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json').read_text())
out = []


def say(s):
    out.append(s); print(s, flush=True)


say(f'windows complete {h["windows_complete"]} of sampled {h["windows_sampled"]}')
for a in ('main_0', 'N1_0', 'N2_0'):
    st = h['stage_share'][a]
    say(f'arm {a}: forwards {h["forwards"][a]} wall {h["wall_seconds"][a]:.1f} s rate {h["rate_forwards_per_s"][a]:.2f} fwd/s '
        f'share model {100 * st["model"]:.1f}% input {100 * st["input"]:.1f}%')
p = h['standin']['positive_over_zero']
say('stand-in positive/zero input seconds per forward: ' + ', '.join(f'{k} {v:.4f}' for k, v in p.items()))
say('hours per pass with landed: ' + ', '.join(f'{k} {v:.3f}' for k, v in h['hours_per_pass_with_landed'].items()))
for opt in ('A', 'B'):
    w = h[f'option_{opt}_per_seed_with_landed']; n = h[f'option_{opt}_per_seed']
    for k in ('with_O', 'without_O'):
        say(f'option {opt} per seed {k}: {w[k]:.2f} h with landed, {n[k]:.2f} h without landed, landed adds {w[k] - n[k]:.2f} h')
t = h['three_seeds_with_landed']
say('three seeds with landed: ' + ', '.join(f'{k} {v:.2f} h' for k, v in t.items()))
lc = h['landed_cost_seconds']
say(f'landed cost: N1 {1000 * lc["N1"]:.4f} ms/fwd, N1b {1000 * lc["N1b"]:.4f} ms/fwd, gate R {1000 * lc["gate_R"]:.4f} ms/fwd, '
    f'N2 {1000 * lc["N2_per_window"]:.3f} ms/window, gate V {1000 * lc["gate_V_per_window"]:.3f} ms/window')
s = h['storage_per_seed_with_landed']
say('storage per seed (estimator): ' + ', '.join(f'{k} {v:.2f}' for k, v in s.items()))
Path(sys.argv[1]).write_text('\n'.join(out) + '\n', encoding='utf-8')
