"""CL992: planning estimates for Wayformer WOMD training, read from stored sources only.
usage: python -I -B estimate_womd_wayformer.py <T5 root>
Prints every input with its source and every derived number; writes nothing.
"""
import json, re, sys, os
from datetime import datetime

T5 = sys.argv[1]
P = lambda *a: os.path.join(T5, *a)

# 1. AutoBot WOMD training cache on 241 (CL211)
summ = json.load(open(P('cl211_womd_train_repilot', 'final_summary.json'), encoding='utf-8'))
agg = json.load(open(P('cl211_womd_train_repilot', 'final_aggregate.json'), encoding='utf-8'))
shards = agg['shards']
nw = [s['native_write_seconds'] for s in shards if s.get('native_write_seconds') is not None]
cv = [s['conversion_seconds'] for s in shards if s.get('conversion_seconds') is not None]
print('CL211 samples', summ['samples'], 'scenarios', summ['scenarios'], 'steps_per_epoch', summ['steps_per_epoch'])
print('CL211 converted_total_bytes', summ['converted_total_bytes'], 'cache_total_bytes', summ['cache_total_bytes'])
print('CL211 active_seconds', summ['active_seconds'])
print('CL211 shards_with_native_write_seconds', len(nw), 'sum_native_write_s', round(sum(nw), 1), 'max', round(max(nw), 1), 'median', round(sorted(nw)[len(nw) // 2], 1))
print('CL211 shards_with_conversion_seconds', len(cv), 'sum_conversion_s', round(sum(cv), 1))
autobot_bytes_per_sample = summ['cache_total_bytes'] / summ['samples']
print('AutoBot WOMD bytes per sample', round(autobot_bytes_per_sample))

# 2. Wayformer nuPlan training H5 (CL447 final report)
rep = open(P('cl447_wayformer_train_h5_build', 'REPORT_CL447_FINAL20_20261123_1255.md'), encoding='utf-8').read().splitlines()
tot_bytes = tot_rec = None
for i, line in enumerate(rep, 1):
    m = re.match(r'TOTAL 0\.h5 bytes ([\d,]+)', line)
    if m:
        tot_bytes = int(m.group(1).replace(',', '')); print('CL447 line', i, line.strip())
    m = re.match(r'TOTAL records\s+([\d,]+)', line)
    if m:
        tot_rec = int(m.group(1).replace(',', '')); print('CL447 line', i, line.strip())
wf_bps = tot_bytes / tot_rec
print('Wayformer nuPlan bytes per record', round(wf_bps))
ratio_bytes = wf_bps / autobot_bytes_per_sample
print('Wayformer/AutoBot bytes-per-record ratio', round(ratio_bytes, 3))
est_raw = summ['samples'] * wf_bps
print('ESTIMATE Wayformer WOMD raw cache bytes (AutoBot sample count x Wayformer nuPlan bytes/record)', round(est_raw))
for lzf_ratio in (6.70,):
    print('ESTIMATE lzf bytes at ratio', lzf_ratio, round(est_raw / lzf_ratio))
print('ESTIMATE single-process native write hours (CL211 sum x bytes ratio)', round(sum(nw) * ratio_bytes / 3600, 2))
print('ESTIMATE 8-way ideal native write hours', round(sum(nw) * ratio_bytes / 3600 / 8, 2))

# 3. Relay time for converted scenes 241 -> PC -> 142 (CL464/CL462 measured 9-25 MiB/s)
for mib_s in (9, 25):
    print('ESTIMATE relay hours for converted_v2 at', mib_s, 'MiB/s', round(summ['converted_total_bytes'] / (mib_s * 1048576) / 3600, 2))

# 4. Wayformer nuPlan formal training wall times on 142 (daemon state in ssh log 1587)
raw = open(P('cl471_wayformer_training', 'remote', 'ssh142_log', '1587_10.2.15.142', 'stdout.txt'), encoding='utf-8', errors='backslashreplace').read()
txt = raw.replace('\\"', '"').replace('\\n', '\n')
txt = txt[txt.index('"runs": {'):]  # run01 took the earlier "prepared" block of the same name
fmt = '%Y-%m-%dT%H:%M:%S%z'
batches = 5515 * 150
res = {}
for seed in ('20261006', '20261007', '20261008'):
    m = re.search(r'"formal-s%s-v1": \{(.*?)\n  \}' % seed, txt, re.S)
    blk = m.group(1)
    card = re.search(r'"card": "([^"]+)"', blk).group(1)
    st = re.search(r'"started": "([^"]+)"', blk).group(1)
    en = re.search(r'"ended": "([^"]+)"', blk).group(1)
    ep = re.search(r'"completed_epochs": (\d+)', blk).group(1)
    h = (datetime.strptime(en, fmt) - datetime.strptime(st, fmt)).total_seconds() / 3600
    res[seed] = h
    print('NUPLAN', seed, 'card', card, 'started', st, 'ended', en, 'epochs', ep, 'hours', round(h, 2), 's_per_batch', round(h * 3600 / batches, 4))
sb_alone = res['20261008'] * 3600 / batches
sb_par = max(res['20261006'], res['20261007']) * 3600 / batches
B = summ['steps_per_epoch']
for label, sb in (('mostly_alone_08', sb_alone), ('concurrent_06_07_max', sb_par)):
    h = B * 150 * sb / 3600
    print('ESTIMATE WOMD per-seed hours', label, 'batches/epoch', B, 'epochs 150', round(h, 1))
alone = B * 150 * sb_alone / 3600
par = B * 150 * sb_par / 3600
print('ESTIMATE three seeds serial on one card hours', round(3 * alone, 1), 'days', round(3 * alone / 24, 2))
print('ESTIMATE two concurrent then one alone hours', round(par + alone, 1), 'days', round((par + alone) / 24, 2))
