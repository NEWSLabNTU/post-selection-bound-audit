"""PC only, research 11, 2026-12-22. Version b of pc_run5.py: also writes admin/<lane>.exit.json for each lane as soon
as that lane process ends (the PC stand-in of outer5.py's record: one line with rc, written after the exit), and can
kill one lane from outside after a delay (kill=B@90), to test a lane that dies without its own record.
Starts every lane of one PC run as its own process (pc_lane5.py), waits for all, writes RESULT.json.
usage: python -I -B pc_run5b.py <code root> <run root (new)> <mode 3|1> [lane="extra args" ...] [kill=<lane>@<seconds>]"""
import json, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
code, run, mode = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
extra, kill = {}, None
for a in sys.argv[4:]:
    k, v = a.split('=', 1)
    if k == 'kill':
        lane, sec = v.split('@')
        kill = (lane, float(sec))
    else:
        extra[k] = v.split()
(run / 'admin').mkdir(parents=True)
(run / 'restricted/packets').mkdir(parents=True)
lanes = ('A', 'B', 'C') if mode == '3' else ('S',)
t0 = time.time()
procs = {}
for lane in lanes:
    out = (run / (lane + '.console.txt')).open('x', encoding='utf8')
    procs[lane] = (subprocess.Popen([sys.executable, '-I', '-B', str(HERE / 'pc_lane5.py'), str(code), str(run), lane, mode,
                                     *extra.get(lane, [])], stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT), out)
codes, killed = {}, None
while len(codes) < len(procs):
    if kill and killed is None and time.time() - t0 >= kill[1] and kill[0] not in codes:
        procs[kill[0]][0].kill()
        killed = dict(lane=kill[0], after_s=round(time.time() - t0, 1))
    for lane, (p, out) in procs.items():
        if lane in codes or p.poll() is None:
            continue
        codes[lane] = p.returncode
        out.close()
        with (run / 'admin' / (lane + '.exit.json')).open('x', encoding='utf8') as f:
            f.write(json.dumps(dict(lane=lane, pid=p.pid, rc=p.returncode, end_ns=time.time_ns()), sort_keys=True) + '\n')
    time.sleep(0.5)
res = dict(code=str(code), mode=mode, exit=codes, seconds=round(time.time() - t0, 1), killed=killed,
           extra={k: ' '.join(v) for k, v in extra.items()})
with (run / 'RESULT.json').open('x', encoding='utf8') as f:
    f.write(json.dumps(res, sort_keys=True) + '\n')
print(json.dumps(res, sort_keys=True))
