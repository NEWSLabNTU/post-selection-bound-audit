nvidia-smi -L >/dev/null
cat > /tmp3/thsxw_wf/wf1206_walk_02/w5_h5_142.py <<'E'
"""142, read only. usage: python -I -B w5_h5_142.py ROOT. Looks only at paths the forwards themselves opened (opens records).
For each seed: non-library paths by folder and suffix; which opened source files mention h5py, with lines; atime of nothing else."""
import collections, json, os, re, sys
from pathlib import Path
root = Path(sys.argv[1])
allsrc = set()
for s in ('s20261006', 's20261007', 's20261008'):
    r = json.loads((root / 'service/ex' / (s + '.opens.json')).read_bytes())
    ps = r['paths']
    data = [p for p in ps if not re.search(r'\.(py|pyc|so[.\d]*|pth|json5?|txt|yaml|cfg)$', p) and '/site-packages/' not in p and not p.startswith(('/usr/', '/etc/', '/proc/', '/sys/', '/dev/'))]
    g = collections.Counter((os.path.dirname(p), os.path.splitext(p)[1]) for p in data)
    print(s, 'h5py', r['h5py_loaded'], 'paths', len(ps), 'data-like groups', dict((str(k), v) for k, v in g.most_common(25)))
    print('   any h5/hdf5/lzf/pkl/lmdb/tfrecord:', [p for p in ps if re.search(r'\.(h5|hdf5|lzf|pkl|lmdb|mdb|tfrecord|db)$', p, re.I)][:20])
    print('   json/txt/yaml outside libraries:', sorted(p for p in ps if re.search(r'\.(json|txt|yaml|cfg)$', p) and '/site-packages/' not in p and not p.startswith(('/usr/', '/etc/', '/proc/', '/sys/')))[:40])
    for p in ps:
        if p.endswith('.py'):
            allsrc.add(p)
        m = re.match(r'(.*)/__pycache__/([^/]+)\.cpython-310\.pyc$', p)
        if m:
            allsrc.add('%s/%s.py' % m.groups())
hits = {}
for p in sorted(allsrc):
    if '/h5py/' in p:
        continue
    try:
        t = open(p, encoding='utf-8', errors='replace').read()
    except OSError:
        continue
    if 'h5py' in t:
        hits[p] = [(i, x.strip()[:150]) for i, x in enumerate(t.splitlines(), 1) if 'h5py' in x][:12]
print('source files read by the forwards that mention h5py:', len(hits), 'of', len(allsrc))
for p, v in hits.items():
    print('  ', p)
    for x in v:
        print('       ', x)
print('DONE')
E
for r in wf1206_walk_02 wf1206; do echo "##### $r"; CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/w5_h5_142.py /tmp3/thsxw_wf/$r; done
