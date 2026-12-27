"""Own copies of run_b with one thing changed, each judged by the unchanged read53.py. Usage: cases.py <run_b> <kept> <kit rehearsal> <new folder>"""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
base, kept, reh, out = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve()
out.mkdir()
J = lambda p: json.loads(p.read_bytes())

def rec(p):
    b = p.read_bytes(); i = b.index(b'\n') + 1; h, v = json.loads(b[:i]), {}
    for k, s in h['arrays']:
        n = int(np.prod(s)); v[k] = np.frombuffer(b, '<f8', n, i).reshape(s).copy(); i += 8 * n
    return h, v

def edit(p, f):
    h, v = rec(p); f(h, v)
    p.write_bytes((json.dumps(h, sort_keys=True, separators=(',', ':')) + '\n').encode() + b''.join(v[k].astype('<f8').tobytes() for k, _ in h['arrays']))

def stage(h, w): return Path(J(h / w / 'root/admin/HANDED_20261006.json')['folders'][-1])

def nan_window(h):
    d = stage(h, 'planted'); s, g = rec(d / 'F_statistics')[1], rec(d / 'F_gain')[1]
    size = g['replacements'].astype(int); first = np.cumsum(size) - size
    i = np.flatnonzero((s['S_choice'] < 0) & (size > 1))[0]
    edit(d / 'F_gain', lambda q, v: v['gain'].__setitem__(slice(first[i], first[i] + size[i]), np.nan))

def nan_chosen(h):
    d = stage(h, 'planted'); s, g = rec(d / 'F_statistics')[1], rec(d / 'F_gain')[1]
    size = g['replacements'].astype(int); first = np.cumsum(size) - size
    i = np.flatnonzero(s['S_choice'] >= 0)[0]
    edit(d / 'F_gain', lambda q, v: v['gain'].__setitem__(first[i] + int(s['S_choice'][i]), np.nan))

def nowhere(h):
    d = stage(h, 'blank')
    edit(d / 'F_acted', lambda q, v: v['S|F0'].fill(0.))
    edit(d / 'F_statistics', lambda q, v: v['S_choice'].fill(-1.))
    def p(q, v): v['W1'].fill(0.); v['W2'][:] = -v['W4']
    edit(d / 'F_product', p)

def flag(h):
    d = stage(h, 'planted'); i = int(np.argmax(np.abs(rec(d / 'F_product')[1]['W1'])))
    edit(d / 'F_acted', lambda q, v: v['S|F0'].__setitem__(i, 0.))

def programs(h):
    m = J(h / 'MADE.json'); m['programs'] = '0' * 64; m['design'] = 'other,across,9,9,9'
    (h / 'MADE.json').write_text(json.dumps(m))

def picks(h):
    edit(stage(h, 'planted') / 'F_pick', lambda q, v: v['pick'].__setitem__(v['pick'] >= 0, 0.))

def missing(h):
    d = stage(h, 'planted'); (d / 'F_gain').unlink()
    edit(d / 'F_product', lambda q, v: v['W2'].__isub__(v['W2'].mean()))

def sizes(h):
    def f(q, v):
        i, k = np.flatnonzero(v['replacements'] > 1)[:2]; v['replacements'][i] -= 1; v['replacements'][k] += 1
    edit(stage(h, 'blank') / 'F_gain', f)

def exits(h):
    p = h / 'planted/root/admin/EXIT_prelabel_20261007_01.json'; x = J(p); x['rc'] = 10; p.write_text(json.dumps(x))

SKIP = shutil.ignore_patterns('C', 'F', 'C_p*', 'F_endpoint', 'F_projection', 'F_profile', '*.md')
for f in (lambda h: None, nan_window, nan_chosen, nowhere, flag, programs, picks, missing, sizes, exits):
    name = f.__name__.strip('<>'); h = out / name
    shutil.copytree(base, h, ignore=SKIP)
    for w in ('planted', 'blank'):
        p = h / w / 'root/admin/HANDED_20261006.json'; x = J(p)
        x['folders'] = [str(h / Path(q).resolve().relative_to(base)) for q in x['folders']]; p.write_text(json.dumps(x))
    f(h)
    p = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-s', str(reh / 'read53.py'), str(h), kept, str(h / 'NUMBERS.json')], capture_output=True, text=True, encoding='utf-8')
    (out / (name + '.txt')).write_text(p.stdout + '\n---\n' + p.stderr, 'utf-8')
    L = p.stdout.splitlines()
    print('=====', name, 'rc', p.returncode, '| numbers file', (h / 'NUMBERS.json').exists(), '|', L[-1][:200], '|', p.stderr.strip().splitlines()[-1:] , flush=True)
    for x in L:
        if 'BAD' in x or 'did not act' in x or ('every replacement' in x) or x.startswith('design') or ' W2 ' in x: print('    ', x[:230])
