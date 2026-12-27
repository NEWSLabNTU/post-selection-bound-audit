"""Annotations of odd forms through bound.annotations + NativeProvider.annotations and through labels41.Converted; then bindings of other forms."""
from common_odd import *
import random
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir()
ds, route = T.native()
n = 9
scenes = [T.scene(i, 6, True, np.float32) for i in range(n)]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(OUT / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
stage = [(s['id'], s['metadata']['sdc_id']) for s in scenes]
anchor = {s['id']: int(round(float(s['metadata']['ts'][20]) * 1e6)) for s in scenes}
base, _ = T.labels(OUT / 'files', scenes)
good = json.loads(Path(base['bindings']['path']).read_bytes())


def variant(k, said, change=lambda d: None, dir=None):
    F = OUT / ('v%03d' % k)
    d = json.loads(json.dumps(good))
    tf = T.put(F / 'made.tfrecord', T.framed([json.dumps(dict(id=a, labelers=b)).encode() for a, b in said]))
    d['annotations'].update(tf)
    change(d)
    b = T.put(F / 'RELEASE.json', wire(d))
    return dict(base, bindings=b, annotations=tf), F


def new(entry, F):
    sys.modules.pop('causal_labels_pb2', None)
    t = T.truth(F / 'run', src, entry)
    with contextlib.redirect_stdout(io.StringIO()):
        got = T.outcome(t.take)
    if isinstance(got, str):
        return got + (' AFTER THE ACCESS RECORD' if t.opened else ' before the access record'), None
    t.source.used.remove('annotations')
    return None, t.source.annotations(src.ids)


rng, bad, trials = random.Random(5), 0, 0
for k in range(60):
    said, twice = [], {}
    for sid, ego in stage + [('elsewhere', '1'), stage[2], stage[4]]:                # two scenes come twice, one is not asked for
        if rng.random() < .2:
            continue
        ids = [x for x in good['annotations']['track_id_counts'].get(sid, {'1': 1})]
        def form(x):
            return rng.choice([x, x, x, ' %s ' % x, '0%s' % x, '000%s\t' % x, '\u3000%s' % x, '+%s' % x, '-1', '', ' ', '%s.0' % x, '999999', '\uff15', 'x' + x, ego])
        said.append((sid, [[form(rng.choice(ids)) for _ in range(rng.randrange(5))] for _ in range(rng.randrange(4))]))

    def change(d):
        for sid, _ in stage:
            c = d['annotations']['track_id_counts'][sid]
            for x in list(c):
                if x != dict(stage)[sid] and rng.random() < .15:
                    c[x] = 2
                elif x != dict(stage)[sid] and rng.random() < .1:
                    del c[x]
    entry, F = variant(k, said, change)
    wf, wa = wayformer(ds, entry, stage, anchor)
    why, got = new(entry, F)
    trials += 1
    if why or wa is None or got != wa:
        bad += 1
        print('DIFFERENT', k, why, wf if isinstance(wf, str) else '')
    if k < 2:
        print(k, {a: (sorted(v['selected']), v['unresolved']) for a, v in wa.items()})
print('annotation sets tried', trials, 'different', bad)

one = [(stage[0][0], [[list(good['annotations']['track_id_counts'][stage[0][0]])[0]]])]
CH = {
    'locators: sdc_id a number': lambda d: [v.update(sdc_id=int(v['sdc_id'])) for v in d['locators'].values()],
    'proto_dir with a slash at its end': lambda d: d['annotations'].update(proto_dir=d['annotations']['proto_dir'] + '/'),
    'one window: the ego id counted twice': lambda d: d['annotations']['track_id_counts'][stage[3][0]].update({stage[3][1]: 2}),
    'one window: some id counted 0': lambda d: d['annotations']['track_id_counts'][stage[3][0]].update({'424242': 0}),
}
for j, (name, c) in enumerate(CH.items()):
    entry, F = variant(100 + j, one, c)
    wf, wa = wayformer(ds, entry, stage, anchor)
    why, got = new(entry, F)
    print('%-40s Wayformer: %-30s new: %s' % (name, wf if isinstance(wf, str) else 'given', why or ('same' if got == wa else 'DIFFERENT')))
