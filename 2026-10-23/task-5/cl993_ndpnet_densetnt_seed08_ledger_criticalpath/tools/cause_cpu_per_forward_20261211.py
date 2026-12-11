"""CPU seconds per forward: DenseTNT main ledgers (06, 07) on 133 versus the N0 first hour, from saved records only.

Ledger side: every read133.sh reading in dense07_concurrency/records/server_*.txt that holds a live writer's CPU ticks
(ledgers[seed]['cpu']: cumulative utime/stime of the writer at the reading, hz, 'cores' over a 5 s sample) and a
committed-row snapshot. For each writer pid: cumulative CPU per committed row since launch, and per interval between
consecutive readings: rows/s, mean cores (delta CPU / delta wall), CPU ms per row, utime share.
First-hour side: n0_entry/first_hour_01/samples.txt (sampler every ~10 s: 'N0 pid utime stime', 'LOAD', 'GPU'),
job.log RUN_START / RUN_END, run_copy/receipt.json forwards.
Usage: python -B cause_cpu_per_forward_20261211.py OUT_TXT
"""
import datetime as dt, json, re, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[1]
REC = CP / 'dense07_concurrency' / 'records'
out = []


def say(s):
    out.append(s); print(s, flush=True)


T = dt.datetime.fromisoformat
pts = {}
for f in sorted(REC.glob('server_*.txt')):
    js = [x for x in f.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('{')]
    if not js:
        continue
    j = json.loads(js[-1])
    for seed, L in (j.get('ledgers') or {}).items():
        c, snap = L.get('cpu'), L.get('snapshot')
        if not c or not snap or snap.get('rows') is None:
            continue
        cpu_u, cpu_s = c['ticks_b'][0] / c['hz'], c['ticks_b'][1] / c['hz']
        apps = (j.get('gpu_apps') or {}).get('stdout', '').strip().splitlines()
        pts.setdefault((seed, L['writer_pid'], L['launch']['time']), []).append(dict(
            file=f.name, t=T(snap['time']), rows=snap['rows'], cpu=cpu_u + cpu_s, utime=cpu_u, stime=cpu_s,
            cores5=c['cores'], rss_mb=c['rss_pages'] * 4096 / 2**20, load=j.get('loadavg', ''), apps=len(apps),
            gpu=(j.get('gpu') or {}).get('stdout', '').strip()))
for (seed, pid, launch), ps in sorted(pts.items()):
    ps.sort(key=lambda p: p['t'])
    t0 = T(launch)
    say(f'== ledger {seed} writer {pid} launch {launch}')
    for p in ps:
        el = (p['t'] - t0).total_seconds()
        say(f"  {p['file']}: {p['t'].isoformat(timespec='seconds')} rows {p['rows']:,} cpu {p['cpu']:,.0f} s "
            f"(stime {100 * p['stime'] / p['cpu']:.2f}%) since launch: {1000 * p['cpu'] / p['rows']:.2f} cpu-ms/row, "
            f"{1000 * el / p['rows']:.2f} wall-ms/row, mean cores {p['cpu'] / el:.3f}; 5s cores {p['cores5']:.3f}; "
            f"rss {p['rss_mb']:.0f} MiB; load {p['load'].split(' ')[0] if p['load'] else '?'}; gpu apps {p['apps']}")
    for a, b in zip(ps, ps[1:]):
        dtt = (b['t'] - a['t']).total_seconds(); dr = b['rows'] - a['rows']; dc = b['cpu'] - a['cpu']
        if dr <= 0:
            continue
        say(f"  interval {a['file']} -> {b['file']}: {dr:,} rows / {dtt:,.0f} s = {dr / dtt:.2f} rows/s; "
            f"mean cores {dc / dtt:.3f}; {1000 * dc / dr:.2f} cpu-ms/row; {1000 * dtt / dr:.2f} wall-ms/row")

# first hour
jl = (CP / 'n0_entry/first_hour_01/job.log').read_text()
rs = T(re.search(r'(\S+) RUN_START', jl).group(1)); re_ = T(re.search(r'(\S+) RUN_END rc=0', jl).group(1))
rc = json.loads((CP / 'n0_entry/first_hour_01/run_copy/receipt.json').read_text())
fw = sum(v['rows'] for v in rc['arms'].values())
smp = (CP / 'n0_entry/first_hour_01/samples.txt').read_text().splitlines()
n0 = [x.split() for x in smp if x.startswith('N0 ')]
last = n0[-1]
cpu = (int(last[2]) + int(last[3])) / 100.0
wall = (re_ - rs).total_seconds()
loads = [float(x.split()[3]) for x in smp if x.startswith('T ') and 'LOAD' in x]
gpus = [int(x.split()[1]) for x in smp if x.startswith('GPU ')]
say(f'== first hour (entry r1), pid {last[1]}: {fw:,} forwards in {wall:.0f} s wall; process cpu at last sample {cpu:,.1f} s '
    f'(stime {100 * int(last[3]) / (int(last[2]) + int(last[3])):.2f}%, hz 100 as the ledger readings report for this host)')
say(f'  {1000 * cpu / fw:.2f} cpu-ms/forward, {1000 * wall / fw:.2f} wall-ms/forward, mean cores {cpu / wall:.3f}; '
    f'samples {len(n0)}; load 1-min min {min(loads):.2f} max {max(loads):.2f}; gpu util samples min {min(gpus)} max {max(gpus)} %')
Path(sys.argv[1]).write_text('\n'.join(out) + '\n', encoding='utf-8')
