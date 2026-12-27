"""Scenes a..b of 5,867 in mixed forms: converted pickles, inputs by the native route of MTR. Usage: full_gen.py <folder> <a> <b>"""
from common_odd import *
OUT, a, b = Path(sys.argv[1]).resolve(), int(sys.argv[2]), int(sys.argv[3])
ds, route = T.native()
np.savez, right = np.savez_compressed, np.savez
plain = T.put
T.put = lambda path, data: plain(path.with_name('%05d_%s' % (a, path.name)) if path.name in ('INPUT.json', 'SELECTION.json', 'stage.jsonl') else path, data)


def make(i):
    r = np.random.default_rng([77, i])
    n = int(r.choice([0, 1, 5, 8, 12, 40], p=[.02, .08, .3, .3, .28, .02]))
    s = T.scene(i, n, r.random() > .1, np.float32)
    k = int(r.integers(0, 7))
    for j, t in enumerate(s['tracks'].values()):
        st = t['state']
        if k == 1 or k == 2 and j % 2:
            for q in T.L.STATE[:-1]:
                st[q] = st[q].astype(np.float64)
        if k == 3:
            for q in ('length', 'width', 'height', 'heading', 'valid'):
                st[q] = st[q][:, None]
        if k == 4:
            st['valid'] = st['valid'].astype(np.float32)[:, None]
        if k == 5:
            st['valid'] = st['valid'].astype(np.uint8)
    if k == 6:                                               # tracks of the future only
        u = pickle.loads(pickle.dumps(next(iter(s['tracks'].values()))))
        u['state']['valid'][:21] = False
        s['tracks'] = {'55%d' % i + '000': u, **s['tracks']}
        s['metadata']['ts'] = (np.arange(91) * .1 + r.uniform(-.003, .003, 91)).astype(np.float64)
    return s


scenes = [make(i) for i in range(a, b)]
gone = set(json.loads((OUT / 'excluded.json').read_text()))
keep = [i for i in range(a, b) if i not in gone]
for i in range(a, b):
    if i in gone:                                            # what excludes a scene: a future frame of the ego is missing
        s = scenes[i - a]
        s['tracks'][s['metadata']['sdc_id']]['state']['valid'][33] = 0
with contextlib.redirect_stdout(io.StringIO()):
    T.inputs(OUT / 'inputs', ds, route, [scenes[i - a] for i in keep])
rows = []
r = np.random.default_rng([78, a])
said = []
for i in range(a, b):
    s = scenes[i - a]
    sid, ego = s['id'], s['metadata']['sdc_id']
    x = plain(OUT / 'converted' / ('%05d' % (i // 300)) / ('sd_%s.pkl' % sid), pickle.dumps(s, 4))
    ids = [k for k in s['tracks']]
    count = {k: 2 if k != ego and r.random() < .05 else 1 for k in ids}
    if r.random() < .93:
        said.append(dict(id=sid, labelers=[[str(r.choice(['', ' ', '0'])) + ids[int(r.integers(len(ids)))] + str(r.choice(['', ' ', 'x'], p=[.8, .1, .1])) for _ in range(int(r.integers(0, 4)))] for _ in range(int(r.integers(0, 6)))]))
    rows.append(dict(sid=sid, ego=ego, file=x, count=count, anchor=int(round(float(s['metadata']['ts'][20]) * 1e6))))
plain(OUT / ('part_%05d.json' % a), wire(dict(rows=rows, said=said, keep=keep)))
print(a, b, len(keep))
