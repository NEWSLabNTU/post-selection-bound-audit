"""CL463: for each pinned package of 241 unitraj_cu128 (Python 3.10), classify aarch64 availability from PyPI file lists only (JSON metadata; nothing downloaded or installed)."""
import json, re, sys, urllib.request, concurrent.futures as cf
src, out = sys.argv[1], sys.argv[2]
pins = []
for line in open(src, encoding='utf-8'):
    line = line.strip()
    if '==' in line: n, v = line.split('==', 1); pins.append((n, v))
UA = {'User-Agent': 'wheel-check/1.0'}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: return r.read().decode()
def ok_py(fn):
    m = re.search(r'-((?:cp|py)[0-9.]+(?:\.[a-z0-9]+)*)-([a-z0-9_]+)-([a-z0-9_.]+)\.whl$', fn)
    if not m: return False
    py, abi, plat = m.groups()
    pys = py.split('.')
    return any(p in ('cp310', 'py3', 'py2.py3') or p.startswith('py3') for p in pys) or (abi == 'abi3' and any(re.fullmatch(r'cp3(\d+)', p) and int(p[3:]) <= 10 for p in pys))
def classify(n, v):
    base = v.split('+')[0]
    if '+' in v:
        # local version (e.g. +cu128): look on the PyTorch index
        try:
            html = get('https://download.pytorch.org/whl/%s/%s/' % (v.split('+')[1], n.lower().replace('_', '-')))
            fns = re.findall(r'>([^<]+\.whl)<', html)
            hit = [f for f in fns if f.startswith('%s-%s' % (n.replace('-', '_'), v.replace('+', '%2B'))) or f.startswith('%s-%s' % (n.replace('-', '_'), v))]
            a = [f for f in hit if 'aarch64' in f and 'cp310' in f]
            return (n, v, 'pytorch-index', 'aarch64 wheel' if a else ('no aarch64 cp310 wheel' if hit else 'version not on index'), ' '.join(a[:2]))
        except Exception as e:
            return (n, v, 'pytorch-index', 'lookup error', repr(e)[:120])
    try:
        d = json.loads(get('https://pypi.org/pypi/%s/%s/json' % (n, base)))
    except Exception as e:
        return (n, v, 'pypi', 'not on PyPI / lookup error', repr(e)[:120])
    fns = [u['filename'] for u in d.get('urls', [])]
    whl = [f for f in fns if f.endswith('.whl')]
    anyw = [f for f in whl if f.endswith('-none-any.whl') and ok_py(f)]
    arm = [f for f in whl if 'aarch64' in f and ok_py(f)]
    sd = [f for f in fns if f.endswith(('.tar.gz', '.zip'))]
    if anyw: c = 'pure-python wheel'
    elif arm: c = 'aarch64 wheel'
    elif sd: c = 'sdist only (build from source)'
    elif whl: c = 'wheels but none for aarch64/cp310'
    else: c = 'no files'
    return (n, v, 'pypi', c, (anyw or arm or sd or whl or [''])[0])
with cf.ThreadPoolExecutor(8) as ex: rows = list(ex.map(lambda p: classify(*p), pins))
with open(out, 'w', encoding='utf-8') as f:
    f.write('package\tversion\tsource\tclass\texample_file\n')
    for r in rows: f.write('\t'.join(r) + '\n')
from collections import Counter
print(Counter(r[3] for r in rows))
for r in rows:
    if r[3] not in ('pure-python wheel', 'aarch64 wheel'): print('\t'.join(r))
