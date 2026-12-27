"""PC. Measured time of every phase of one root, read from ex/*.time.json, *.drive.json on both hosts,
and the straight-line estimate for the formal size. usage: python timing.py PUMP.json"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

P = pump.Pump(sys.argv[1])
BODY = '''import glob, json, os, sys
r = sys.argv[1]
out = {}
for p in sorted(glob.glob(r + '/service/ex/*.time.json')):
    n = os.path.basename(p)[:-10]
    d = p.replace('.time.', '.drive.')
    out[n] = dict(json.load(open(p)), drive=json.load(open(d)) if os.path.exists(d) else None)
sizes = {}
for s in ('cache', 's20261006', 's20261007', 's20261008'):
    q = os.path.join(r, s)
    if os.path.isdir(q):
        sizes[s] = [len(os.listdir(q)), sum(e.stat().st_size for e in os.scandir(q))]
st = os.statvfs(r)
print('JSON ' + json.dumps(dict(phases=out, sizes=sizes, free=st.f_bavail * st.f_frsize)))
'''
ACTIONS = {'walk': json.loads(Path(P.c['expect']).read_text())['actions'], 'formal': 4975485}
grow = ACTIONS['formal'] / ACTIONS['walk']
got = {h: P.ask(h, "/usr/bin/python3 -I -B - %s <<'PYEND'\n%sPYEND\n" % (P.c['root'][h], BODY), 'timing', 60) for h in ('142', '241')}
for h, g in got.items():
    print(h, 'free GB %.0f' % (g['free'] / 1e9), {k: v for k, v in g['sizes'].items()})
    for k, v in sorted(g['phases'].items(), key=lambda t: t[1]['started']):
        d = v['drive']
        io = '' if not d else ' tx %.0f MB io %.1fs, rx %.0f MB io %.1fs wait %.1fs, retries %d' % (
            d['tx']['bytes'] / 1e6, d['tx']['io_s'], d['rx']['bytes'] / 1e6, d['rx']['io_s'], d['rx']['wait_s'],
            d['tx']['retries'] + d['rx']['retries'])
        print('  %-18s %8.1fs  x%.1f = %.2f h%s' % (k, v['seconds'], grow, v['seconds'] * grow / 3600, io))
print('actions', ACTIONS, 'ratio %.2f. The straight-line figure also multiplies the fixed start-up time, so it is an upper estimate at equal load.' % grow)
for s, v in got['142']['sizes'].items():
    print('  %s formal bytes about %.1f GB' % (s, v[1] * grow / 1e9))
