"""S7 planning numbers (12-11): forward counts of the 95 first-hour windows, from the DenseTNT first-hour timing on 133,
and the NDPNet run length these imply at the two rates measured on 243 for NDPNet 07 (bench readback 2026-12-10:
12.93 actions/s end to end with load, 16.04 actions/s from commit 1 to commit 4). One action = one forward.

Usage: python -B s7_plan_numbers.py <run__timing.jsonl> <first_hour_windows.txt> <out.txt>   (refuses to overwrite)
"""
import json
import sys
from pathlib import Path

timing_path, windows_path, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
lines = [json.loads(x) for x in timing_path.read_text().splitlines() if x.strip()]
windows = [w.strip() for w in windows_path.read_text().splitlines() if w.strip()]
arms = sorted({t['arm'] for t in lines if t['arm'] != 'window_setup'})
per_window = {}
for t in lines:
    if t['arm'] == 'window_setup':
        continue
    per_window.setdefault(t['window_id'], {})[t['arm']] = t['forwards']
assert list(per_window) == windows, 'timing windows differ from the window list'
tot = {a: sum(per_window[w][a] for w in windows) for a in arms}
all_fwd = sum(tot.values())
wall = sum(t['wall'] for t in lines if t['arm'] != 'window_setup')
setup = sum(t['setup'] for t in lines if t['arm'] == 'window_setup')
first_t = min(t['time'] for t in lines if t['arm'] == 'window_setup')
last_t = max(t['time'] for t in lines if t['arm'] == 'window_setup')
out_lines = [f'windows {len(windows)} arms {arms}',
             'forwards per arm ' + json.dumps(tot), f'forwards all arms {all_fwd}',
             f'DenseTNT 133 arm wall sum {wall:.3f} s, setup sum {setup:.3f} s, first-to-last window_setup time {last_t - first_t:.3f} s',
             f'DenseTNT all-arm forwards per arm-wall second {all_fwd / wall:.4f}']
for rate, label in ((12.93, '243 end-to-end 12.93/s'), (16.04, '243 steady 16.04/s')):
    out_lines.append(f'NDPNet at {label}: {all_fwd / rate:.1f} s = {all_fwd / rate / 3600:.3f} h for all {len(windows)} windows')
sizes = sorted((sum(per_window[w].values()), i, w) for i, w in enumerate(windows))
out_lines.append('first three windows (position, all-arm forwards): ' +
                 json.dumps([(i, sum(per_window[w].values())) for i, w in enumerate(windows[:3])]))
out_lines.append('three smallest windows (all-arm forwards, position, window_id): ' + json.dumps(sizes[:3]))
out_lines.append('largest window (all-arm forwards, position, window_id): ' + json.dumps(sizes[-1]))
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out_lines) + '\n')
print('\n'.join(out_lines))
