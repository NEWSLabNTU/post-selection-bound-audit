"""Numbers for DELIVERY_CL1147, from stored records only. Usage: python -B numbers_cl1147.py  (prints)"""
import json, re
from datetime import datetime, timedelta
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; T = datetime.fromisoformat
log = (CP / 'dense_n1zero118/watch/watch_long_03.log').read_text(encoding='utf-8', errors='replace'); old = (CP / 'dense_n1zero118/watch/watch_long_02.log').read_text(encoding='utf-8', errors='replace')
n44 = (CP / 'cl1144_118_next/outputs/NUMBERS_CL1144_01.txt').read_text(encoding='utf-8'); exp = (H / 'outputs/MAKE_EXPECTED_05.txt').read_text(encoding='utf-8')
fw = json.loads(re.search(r'D process (\[.*?\])', exp)[1]); gb = eval(re.search(r'bytes to write (\{.*?\})', exp)[1])
nd = float(re.search(r'^NDPNET .* per_s ([\d.]+)', n44, re.M)[1]); dn = float(re.search(r'^DENSE .* per_s_with_start_and_close ([\d.]+)', n44, re.M)[1])
a = fw[0] * 6 / nd / 3600; b = sum(fw[1:4]) / nd / 3600
print(f'RATES ndpnet {nd} densetnt {dn} forwards per s'); print(f'A six passes forwards {fw[0] * 6} minutes_per_pass {fw[0] / nd / 60 + 0.0481 * fw[0] / 60:.1f} hours {a + 6 * 0.0481 * fw[0] / 3600:.2f}')
print(f'B forwards {sum(fw[1:4])} hours {b:.2f}'); print(f'D forwards {fw[4] * 6} hours_if_no_gain_from_more_processes {fw[4] * 6 / dn / 3600:.2f} one_process_minutes {fw[4] / dn / 60:.1f}')
print(f'WRITES_GB {gb} total {sum(gb.values()):.2f}')
st = {(s, n): T(t) for t, k, s, n in re.findall(r'^\s*(\S+) (SHARD_START) (2026100\d)_s(\d\d) ', old + log, re.M)}; en = {(s, n): (T(t), int(f)) for t, s, n, f in re.findall(r'^\s*(\S+) SHARD_END (2026100\d)_s(\d\d) .* free (\d+)$', old + log, re.M)}
dur = [(en[k][0] - st[k]).total_seconds() for k in en if k in st]; print('SHARD_SECONDS count', len(dur), 'mean', round(sum(dur) / len(dur)), 'min', min(dur), 'max', max(dur))
done = len({(s, n) for s, n in re.findall(r'SHARD_CHECK (2026100\d)_s(\d\d) rc=0 ', old + log)}); running = sorted(k for k in st if k not in en); print('SHARDS done', done, 'running', running)
m = sum(dur) / len(dur); free_lane = sorted(st[k] + timedelta(seconds=m) for k in running); left = 36 - done - len(running); lanes = list(free_lane)
for _ in range(left):
    i = lanes.index(min(lanes)); lanes[i] += timedelta(seconds=m)
print('ZERO_JOB_END_ESTIMATE lanes', [x.isoformat(timespec='minutes') for x in lanes])
last = max(en.values()); per = 831120620; now_left = (36 - done) * per; at = last[1] - now_left
print('FREE last_shard_end', last[0].isoformat(), last[1], 'expected at the end of the zero job', round(at / 1e9, 1), 'GB; above the line 32 GB by', round(at / 1e9 - 32, 1), 'after this batch', round(at / 1e9 - sum(gb.values()), 1))
