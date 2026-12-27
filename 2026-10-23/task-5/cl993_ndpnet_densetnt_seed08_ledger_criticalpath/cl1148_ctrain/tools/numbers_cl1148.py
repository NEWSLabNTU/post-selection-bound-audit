"""Numbers of the CL1148 design, from stored records only. Usage: python -B numbers_cl1148.py > outputs/NUMBERS_CL1148_NN.txt"""
import json, re
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; T5 = CP.parent; R = CP / 'n0_entry/records'
t = (R / 'cl1148_count_json_03').read_text(encoding='utf-8'); a = t.index('\n{') + 1; doc, _ = json.JSONDecoder().raw_decode(t[a:]); tot = doc['total']; roots = doc['roots']
print('COUNT roots', len(roots), *(f'{k} {v}' for k, v in tot.items()), 'per_root_min', min(r['ego'] for r in roots.values()), 'per_root_max', max(r['ego'] for r in roots.values()))
print('EVERY_EGO_SELECTED', all(r['ego'] == r['selected'] for r in roots.values()), 'SLOW', tot['selected'] - tot['used'], 'USED_SHARE', round(100 * tot['used'] / tot['selected'], 1), 'SCENES_WITHOUT', tot['scenes'] - tot['ego'])
other = {m[1]: (int(m[2]), int(m[3])) for m in re.finditer(r'^\| \d+ \| (training-\d{5}) \| (\d+) \| \d+ \| (\d+) \|', (T5 / 'cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md').read_text(encoding='utf-8'), re.M)}
print('CL268_PER_ROOT roots', len(other), 'same_ego_count', sum(other[k][1] == v['ego'] for k, v in roots.items() if k in other), 'differs', sum(other[k][1] != v['ego'] for k, v in roots.items() if k in other), 'missing', len(set(roots) - set(other)))
print('NEGATIVE center list as the ego list: roots with another count', sum(v['centers'] != other[k][1] for k, v in roots.items()))
n = tot['used']; base = n // 10; print('STRATA about', base, 'to', base + 1, 'records each'); L2 = doc['coord_log2']; print('COORD used records with |xy| from 16384 m', sum(L2[14:]), 'below', sum(L2[:14]), 'share_pct', round(100 * sum(L2[14:]) / sum(L2), 2))
f = tot['ego'] * 3; d, p = 77.9, 34.69; print('FORWARDS per_model', f, 'both', 2 * f)
trial = (R / 'cl1148_read_03c').read_text(encoding='utf-8'); inp = {m: max(float(x) for x in re.findall(rf'^PRED {m} \d+ \S+ records 66 ms_per_forward \S+ input_ms (\S+)', trial, re.M)) for m in ('densetnt', 'ndpnet')}; cpu = {m: max(float(x) for x in re.findall(rf'^PRED {m} \d+ \S+ records 66 ms_per_forward (\S+)', trial, re.M)) for m in ('densetnt', 'ndpnet')}
for m, per_s in (('densetnt', d), ('ndpnet', p)):
    s = f / per_s + tot['ego'] * inp[m] / 1000; print(f'TIME {m} forwards {f} per_s {per_s} input_ms {inp[m]} minutes {s / 60:.0f} twice_as_slow_minutes {2 * s / 60:.0f} cpu_ms_per_forward {cpu[m]} cpu_hours {f * cpu[m] / 3.6e6:.1f}')
sizes = dict(re.findall(r'^(\d+)\t/mnt/renegade/thsxw/cl1148_ctrain/(\S+)$', (R / 'cl1148_check_full_01').read_text(encoding='utf-8'), re.M)[i][::-1] for i in range(4)); k = tot['ego'] / 66
print('DISK trial_03_bytes', sizes['trial_03'], 'records 66 full_estimate_GB', round(int(sizes['trial_03']) * k / 1e9, 2))
c = (CP / 'dense_s0pre118/S0PRE_COMPARE_01.txt').read_text(encoding='utf-8'); v = {s: json.loads(j) for s, j in re.findall(r'^VALUES (\d+) (\{.*\})$', c, re.M)}; print('S0_118_133 windows_over_1e-3_any_mode', *(v[s]['over']['0.001'] for s in sorted(v)), 'top_differs', *(v[s]['top_differs'] for s in sorted(v)), 'median_largest_difference_m', *(f"{v[s]['xy_quantiles_m']['0.5']:.1e}" for s in sorted(v)))
h = (CP / 'cl1148_ctrain/outputs/HOST_EFFECT_03.txt').read_text(); cells = [int(x) for x in re.findall(r' cells (\d+) ', h)]; ch = [float(x) for x in re.findall(r'largest_change_m (\S+)', h)]; over = [int(x) for x in re.findall(r'cells_over_1e-3_m (\d+)', h)]; ra = [float(x) for x in re.findall(r'largest_change_over_sampling_error (\S+)', h)]
print('HOST cells', sum(cells), 'over_1mm', sum(over), 'largest_mm', round(max(ch) * 1000, 2), 'largest_over_sampling_error', max(ra)); print('HOST_SCALED strata of', base, 'instead of about 408: sampling error falls by', round((base / 408) ** 0.5, 2))
