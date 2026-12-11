"""Third-seed and nuPlan schedule estimates from the 118 status file (estimates, not guarantees).
Usage: python -B schedule.py <status_once_*.txt>
Rates: NDPNet = (epoch-28 mtime - BEGIN_SEED) / epochs done (includes start-up);
DenseTNT per seed between 30 x mean of last three epochs of seed 07 and the observed total of seed 06.
nuPlan scale = 705,832 / 486,484 (nuPlan full training rows over the WOMD physical-centre rows; assumes the
same retained fraction and per-sample cost as WOMD).
"""
import json, re, sys, datetime as dt

text = open(sys.argv[1], encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
begin = dt.datetime.fromisoformat(re.search(r'BEGIN_SEED 20261006 (\S+)', text).group(1))
ndp = json.loads(re.search(r'^NDP_MEMORY (\{.*\})$', text, re.M).group(1))
ndp_mtime = dt.datetime.fromisoformat(ndp['mtime'])
ndp_done = ndp['records'][-1]['formal_epochs_completed']
rate = (ndp_mtime - begin).total_seconds() / 3600 / ndp_done
ndp_seed_h = 32 * rate
dense = {}
for m in re.finditer(r'^DENSE_EPOCHS (\{.*\})$', text, re.M):
    rec = json.loads(m.group(1))
    dense[rec['seed']] = rec
d6_total = sum(e['seconds'] for e in dense[20261006]['epochs']) / 3600
e7 = dense[20261007]['epochs']
d7_last3 = sum(e['seconds'] for e in e7[-3:]) / 3 / 3600
d7_mean = sum(e['seconds'] for e in e7) / len(e7) / 3600
d7_mtime = dt.datetime.fromisoformat(dense[20261007]['mtime'])
left7 = 30 - len(e7)
d7_end = (d7_mtime + dt.timedelta(hours=left7 * d7_last3), d7_mtime + dt.timedelta(hours=left7 * d7_mean))
dense_seed_h = (30 * d7_last3, d6_total)
ndp6_end = ndp_mtime + dt.timedelta(hours=(32 - ndp_done) * rate)
ndp7_end = ndp6_end + dt.timedelta(hours=ndp_seed_h)
f = lambda t: t.strftime('%m-%d %H:%M')
print(f'NDPNet rate {rate:.4f} h/epoch from BEGIN {begin.isoformat()} to epoch {ndp_done} at {ndp_mtime.isoformat()}; seed {ndp_seed_h:.1f} h')
print(f'DenseTNT seed range {dense_seed_h[0]:.1f}-{dense_seed_h[1]:.1f} h (07 last-3 x30, 06 observed total)')
print(f'NDPNet 06 end ~{f(ndp6_end)}; NDPNet 07 end ~{f(ndp7_end)}')
print(f'DenseTNT 07 end ~{f(d7_end[0])} to {f(d7_end[1])}')
# Option A: seed 08 on the same card as its model
a_d8 = (d7_end[0] + dt.timedelta(hours=dense_seed_h[0]), d7_end[1] + dt.timedelta(hours=dense_seed_h[1]))
a_n8 = ndp7_end + dt.timedelta(hours=ndp_seed_h)
print(f'Option A: DenseTNT 08 on GPU1 end ~{f(a_d8[0])} to {f(a_d8[1])}; NDPNet 08 on GPU0 end ~{f(a_n8)}')
# Option B: NDPNet 08 on GPU1 after DenseTNT 07; DenseTNT 08 on GPU0 after NDPNet 07
b_n8 = (d7_end[0] + dt.timedelta(hours=ndp_seed_h), d7_end[1] + dt.timedelta(hours=ndp_seed_h))
b_d8 = (ndp7_end + dt.timedelta(hours=dense_seed_h[0]), ndp7_end + dt.timedelta(hours=dense_seed_h[1]))
print(f'Option B: NDPNet 08 on GPU1 end ~{f(b_n8[0])} to {f(b_n8[1])}; DenseTNT 08 on GPU0 end ~{f(b_d8[0])} to {f(b_d8[1])}')
scale = 705832 / 486484
print(f'nuPlan scale {scale:.4f}; NDPNet nuPlan seed ~{ndp_seed_h * scale:.0f} h; DenseTNT nuPlan seed ~{dense_seed_h[0] * scale:.0f}-{dense_seed_h[1] * scale:.0f} h')
for seeds in (2, 3):
    tot = seeds * (ndp_seed_h * scale) + seeds * (dense_seed_h[0] * scale), seeds * (ndp_seed_h * scale) + seeds * (dense_seed_h[1] * scale)
    print(f'nuPlan GPU-hours, {seeds} seeds per model: {tot[0]:.0f}-{tot[1]:.0f}')
