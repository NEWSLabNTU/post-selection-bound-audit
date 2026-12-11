"""Numbers for SERVER_WORK_TO_1229_20261211.md, from saved records only (no server access). Estimates are labelled.

Reads (paths relative to the task folder):
  seed08_prep/records/status118_all_20261211_a.txt   118 at 12-11 15:11 (NDPNet 08 and DenseTNT 08 training)
  seed08_prep/records/status_ndp08_07.txt            NDPNet 08 at 12-08 17:4x (via eta118_08.py's own parser)
  dense07_concurrency/records/server_14_both.txt     133 ledgers 06/07 launch times, 06 finished_at
  n0_entry/records/status_first_hour_01_d.txt        133 at 12-11 15:11 (07 finished_at, disk)
  n0_entry/first_hour_01/job.log                     first-hour run start/end
  n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json    estimate_hours_r2.py output (first-hour timing, landed cost from standin_04)
Usage: python -B server_list_numbers_20261211.py OUT_TXT
"""
import datetime as dt, json, re, subprocess, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CP / 'dense07_concurrency' / 'tools'))
import readings as rd  # noqa: E402

out = []


def say(s):
    out.append(s); print(s, flush=True)


T = lambda s: dt.datetime.fromisoformat(s)
fmt = lambda t: t.strftime('%m-%d %H:%M')
NOW_LIMIT = T('2026-12-29T00:00:00+08:00')

# ---- 118 record of 12-11
r118 = (CP / 'seed08_prep/records/status118_all_20261211_a.txt').read_text(encoding='utf-8', errors='replace')
t118 = T(re.search(r'=== time (\S+) boot', r118).group(1))
say(f'118 reading time {t118.isoformat()}')
# NDPNet 08
ndp08_start = T(re.search(r'BEGIN_SEED 20261008 (\S+)', r118).group(1))
ndp08_upd = max(int(x) for x in re.findall(r'"seed": 20261008, "pid": \d+, "updates": (\d+)', r118))
ndp08_mtime = T(re.search(r'--- 20261008\.log mtime (\S+ \S+)\.\d+ (\+\d{4})', r118).expand(r'\1').replace(' ', 'T') + '+08:00')
ndp08_epochs = int(re.search(r'--- 20261008 gpu_memory epoch_end count (\d+)', r118).group(1))
TOTAL_NDP = 387904  # 32 x 12,122 (seed 06 SEED_COMPLETE global_step 387904)
e = subprocess.run([sys.executable, '-B', str(CP / 'seed08_prep/tools/eta118_08.py'), 'status_ndp08_03.txt', 'status_ndp08_07.txt'],
                   capture_output=True, text=True, cwd=CP / 'seed08_prep/tools').stdout
m = re.search(r'status_ndp08_07\.txt: update (\d+) at (\S+)', e)
p_upd, p_t = int(m.group(1)), T(m.group(2))
left = TOTAL_NDP - ndp08_upd
r_all = ndp08_upd / ((ndp08_mtime - ndp08_start).total_seconds() / 3600)
r_seg = (ndp08_upd - p_upd) / ((ndp08_mtime - p_t).total_seconds() / 3600)
say(f'NDPNet 08 (118 GPU1): start {ndp08_start.isoformat()}; updates {ndp08_upd} of {TOTAL_NDP} at {ndp08_mtime.isoformat()}; '
    f'epoch_end rows {ndp08_epochs}; left {left}')
for name, r in (('since start', r_all), (f'since {p_t.isoformat()} ({p_upd})', r_seg)):
    say(f'  rate {name}: {r:,.0f} updates/h -> end est. {fmt(ndp08_mtime + dt.timedelta(hours=left / r))} (estimate, rate assumed to hold)')
# DenseTNT 08
ps = re.search(r'\s704281\s+704273\s+(\w{3} \w{3} +\d+ \d\d:\d\d:\d\d \d{4})', r118).group(1)
d08_start = dt.datetime.strptime(ps, '%a %b %d %H:%M:%S %Y').replace(tzinfo=dt.timezone(dt.timedelta(hours=8)))
ep = [json.loads(x) for x in re.findall(r'(\{"seed": 20261008, "epoch": \d+, "seconds": [^\n]*\})', r118)]
d08_mtime = T(re.search(r'formal_20261008\.log mtime (\S+ \S+)\.\d+', r118).group(1).replace(' ', 'T') + '+08:00')
last_epoch = max(x['epoch'] for x in ep)
EPOCHS_D = 30
mean_all = (d08_mtime - d08_start).total_seconds() / last_epoch
mean_last = sum(x['seconds'] for x in ep) / len(ep)
say(f'DenseTNT 08 (118 GPU0): process start {d08_start.isoformat()}; epoch {last_epoch} of {EPOCHS_D} done at {d08_mtime.isoformat()}')
for name, s in (('mean since process start (start-up included)', mean_all), (f'mean of the last {len(ep)} epoch lines', mean_last)):
    say(f'  {name}: {s:,.1f} s/epoch -> {EPOCHS_D - last_epoch} epochs left -> end est. '
        f'{fmt(d08_mtime + dt.timedelta(seconds=(EPOCHS_D - last_epoch) * s))} (estimate)')
d08_end_lo = d08_mtime + dt.timedelta(seconds=(EPOCHS_D - last_epoch) * min(mean_all, mean_last))
d08_end_hi = d08_mtime + dt.timedelta(seconds=(EPOCHS_D - last_epoch) * max(mean_all, mean_last))
for line in r118.splitlines():
    mm = re.match(r'/dev/\S+\s+\d+\s+\d+\s+(\d+)\s+\d+% (\S+)$', line)
    if mm:
        say(f'118 disk {mm.group(2)} available {int(mm.group(1)):,} B = {int(mm.group(1)) / 1e9:.2f} GB')

# ---- 133
j = rd.load(CP / 'dense07_concurrency/records/server_14_both.txt')
l06, l07 = j['ledgers']['20261006'], j['ledgers']['20261007']
s133 = (CP / 'n0_entry/records/status_first_hour_01_d.txt').read_text(encoding='utf-8', errors='replace')
f07 = T(re.search(r'finished_at\.txt (\S+)', s133).group(1))
d06 = (T(l06['finished_at.txt']) - T(l06['launch']['time'])).total_seconds() / 3600
d07 = (f07 - T(l07['launch']['time'])).total_seconds() / 3600
say(f'DenseTNT 06 ledger: launch {l06["launch"]["time"]} finished {l06["finished_at.txt"]} -> {d06:.2f} h (measured)')
say(f'DenseTNT 07 ledger: launch {l07["launch"]["time"]} finished {f07.isoformat()} -> {d07:.2f} h (measured, card shared)')
say(f'DenseTNT 08 ledger, if started at its training end (no transfer time counted): end est. '
    f'{fmt(d08_end_lo + dt.timedelta(hours=min(d06, d07)))} to {fmt(d08_end_hi + dt.timedelta(hours=max(d06, d07)))} (estimate)')
avail = [int(x) for x in re.findall(r'/dev/nvme1n1p1\s+\d+\s+\d+\s+(\d+)\s+\d+%\s+/mnt/p5plus', s133)]
say(f'133 /mnt/p5plus available at the 12-11 status {avail[-1]:,} B = {avail[-1] / 1e9:.2f} GB')
jl = (CP / 'n0_entry/first_hour_01/job.log').read_text()
rs = T(re.search(r'(\S+) RUN_START', jl).group(1)); re_ = T(re.search(r'(\S+) RUN_END rc=0', jl).group(1))
say(f'first hour run {rs.isoformat()} to {re_.isoformat()} = {(re_ - rs).total_seconds() / 60:.1f} min (measured)')

# ---- noise hours, DenseTNT on 133 (first-hour timing)
h = json.loads((CP / 'n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json').read_text())
say('DenseTNT noise on 133 from the first-hour rate (rate measured; full-pass hours inferred), with the landed record:')
say(f'  main-arm rate {h["rate_forwards_per_s"]["main_0"]:.2f} forwards/s; N1_0 {h["rate_forwards_per_s"]["N1_0"]:.2f}; N2_0 {h["rate_forwards_per_s"]["N2_0"]:.2f}')
for k in ('with_O', 'without_O'):
    a, b = h['option_A_per_seed_with_landed'][k], h['option_B_per_seed_with_landed'][k]
    say(f'  option A per seed {k}: {a:.1f} h; three seeds {3 * a:.1f} h = {3 * a / 24:.2f} d on one card; '
        f'option B per seed {b:.1f} h; three seeds {3 * b:.1f} h = {3 * b / 24:.2f} d')
say(f'  storage per seed (64 KB pages): option A with O {h["storage_per_seed_with_landed"]["option_A_with_O_GB"]:.1f} GB, option B with O {h["storage_per_seed_with_landed"]["option_B_with_O_GB"]:.1f} GB')
a3 = 3 * h['option_A_per_seed_with_landed']['with_O']
say(f'133 one card, option A with O, three seeds + DenseTNT 08 ledger: {a3 + min(d06, d07):.1f} to {a3 + max(d06, d07):.1f} card-h '
    f'= {(a3 + min(d06, d07)) / 24:.2f} to {(a3 + max(d06, d07)) / 24:.2f} d (estimate; no transfers, decisions or disk moves counted)')
say(f'hours from the 118 reading to 12-29 00:00: {(NOW_LIMIT - t118).total_seconds() / 3600:.1f} h')
Path(sys.argv[1]).write_text('\n'.join(out) + '\n', encoding='utf-8')
