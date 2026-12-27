"""PC only, research 11, 2026-12-22. Starts every lane of one PC run as its own process (pc_lane5.py), waits for all,
and writes RESULT.json with the exit codes and wall times.  The run root must not exist.
usage: python -I -B pc_run5.py <code root> <run root (new)> <mode 3|1> [lane=extra args ...]
       e.g. A="--hook check/hook5.py:stage_fault" passes those words to lane A only."""
import json, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
code, run, mode = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
extra = {}
for a in sys.argv[4:]:
    k, v = a.split('=', 1)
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
codes = {}
for lane, (p, out) in procs.items():
    codes[lane] = p.wait()
    out.close()
res = dict(code=str(code), mode=mode, exit=codes, seconds=round(time.time() - t0, 1), extra={k: ' '.join(v) for k, v in extra.items()})
with (run / 'RESULT.json').open('x', encoding='utf8') as f:
    f.write(json.dumps(res, sort_keys=True) + '\n')
print(json.dumps(res, sort_keys=True))
