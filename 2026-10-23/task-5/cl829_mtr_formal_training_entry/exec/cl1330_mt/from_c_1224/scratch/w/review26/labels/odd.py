"""Odd files: the same file through the two programs."""
from common_odd import *
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir()
ds, route = T.native()
only = sys.argv[2:]


def f64(*names):
    def go(s):
        for t in s['tracks'].values():
            for k in names or T.L.STATE[:-1]:
                t['state'][k] = t['state'][k].astype(np.float64)
    return go


def valid(form):
    def go(s):
        for t in s['tracks'].values():
            t['state']['valid'] = form(t['state']['valid'])
    return go


def two_d(s):
    for t in s['tracks'].values():
        for k in ('length', 'width', 'height', 'heading', 'valid'):
            t['state'][k] = t['state'][k][:, None]


def extra(s):
    new = {}
    for i, (k, t) in enumerate(s['tracks'].items()):
        new[k] = t
        if i % 3 == 0:
            u = pickle.loads(pickle.dumps(t))
            u['state']['valid'][:21] = False                 # first seen in the future
            new['9%s' % k + '77'] = u
    s['tracks'] = new


def nothing_valid(s):
    u = pickle.loads(pickle.dumps(next(iter(s['tracks'].values()))))
    for v in u['state'].values():
        v[:] = 0
    s['tracks']['5555555'] = u


def more_keys(s):
    for t in s['tracks'].values():
        t['state']['bbox'] = np.zeros((91, 7), np.float32)
        t['state'] = dict(reversed(list(t['state'].items())))


def ts(change):
    def go(s):
        s['metadata']['ts'] = change(s['metadata']['ts'])
    return go


def some64(s):
    for i, t in enumerate(s['tracks'].values()):
        if i % 2:
            for k in T.L.STATE[:-1]:
                t['state'][k] = t['state'][k].astype(np.float64)


def ego_gaps(s):
    e = s['tracks'][s['metadata']['sdc_id']]['state']
    for k in (3, 4, 11):
        for v in e.values():
            v[k] = 0


def longer(s, n=200):
    for t in s['tracks'].values():
        for k, v in t['state'].items():
            t['state'][k] = np.concatenate([v, np.zeros((n - 91,) + v.shape[1:], v.dtype)])
    s['metadata']['ts'] = (np.arange(n) * .1).astype(np.float32)


def jitter(s):
    r = np.random.default_rng(1)
    s['metadata']['ts'] = (np.arange(91) * .1 + r.uniform(-.004, .004, 91)).astype(np.float32)


def gap(at, by):
    return ts(lambda t: np.where(np.arange(len(t)) >= at, t + np.float32(by), t).astype(np.float32))


FORMS = {
    'as the converter writes it': lambda s: None, 'all states float64': f64(), 'position float64 only': f64('position'), 'heading float64 only': f64('heading'), 'half of the tracks float64': some64,
    'valid uint8': valid(lambda v: v.astype(np.uint8)), 'valid int64': valid(lambda v: v.astype(np.int64)), 'valid float32': valid(lambda v: v.astype(np.float32)), 'valid (T,1) bool': valid(lambda v: v[:, None]),
    'every scalar state (T,1)': two_d, 'extra tracks first seen in the future': extra, 'a track never valid': nothing_valid, 'more keys, other order': more_keys,
    'ts float64': ts(lambda t: t.astype(np.float64)), 'ts a list': ts(lambda t: t.tolist()), 'ts not from 0': ts(lambda t: t + np.float32(3.7)), 'ts with 4 ms jitter': jitter,
    'ego unseen in three past frames': ego_gaps, '200 frames': longer, '81 frames': lambda s: ([t.update(state={k: v[:81] for k, v in t['state'].items()}) for t in s['tracks'].values()], ts(lambda t: t[:81])(s)),
    '60 frames': lambda s: ([t.update(state={k: v[:60] for k, v in t['state'].items()}) for t in s['tracks'].values()], ts(lambda t: t[:60])(s)),
    'metadata sdc_id a number': lambda s: s['metadata'].update(sdc_id=int(s['metadata']['sdc_id'])),
    'one step of 0.16 s at frame 45': gap(45, .06), 'one lost frame: 0.2 s at frame 30': gap(30, .1), 'one lost frame before the anchor': gap(10, .1), 'a drift of 2 ms a step': ts(lambda t: (t * 1.02).astype(np.float32)),
}
for k, (name, change) in enumerate(FORMS.items()):
    if only and str(k) not in only:
        continue
    F = OUT / ('%02d' % k)
    scenes = [T.scene(i, n, i != 1, np.float32) for i, n in enumerate((12, 3, 45))]
    for s in scenes:
        change(s)
    ego_text = [str(s['metadata']['sdc_id']) for s in scenes]
    with contextlib.redirect_stdout(io.StringIO()):
        try:                                                 # the number form cannot pass the native builder: the model was fed the text form
            fed = scenes if 'number' not in name else [T.scene(i, n, i != 1, np.float32) for i, n in enumerate((12, 3, 45))]
            inp, counts = T.inputs(F / 'inputs', ds, route, fed)
        except Exception as e:
            print(name, 'builder:', type(e).__name__, e, file=sys.stderr)
            continue
    src = T.reader(inp, counts)
    entry, expected = T.labels(F / 'files', fed, scenes)
    anchor = {s['id']: int(round(float(s['metadata']['ts'][20]) * 1e6)) for s in scenes}
    wf, wa = wayformer(ds, entry, [(s['id'], e) for s, e in zip(scenes, ego_text)], anchor)
    sys.modules.pop('causal_labels_pb2', None)
    t = T.truth(F / 'run', src, entry)
    with contextlib.redirect_stdout(io.StringIO()):
        got = T.outcome(t.take)
    if isinstance(got, str) or isinstance(wf, str):
        print('%-44s Wayformer: %-40s new: %s%s' % (name, wf if isinstance(wf, str) else 'truth given', got if isinstance(got, str) else 'truth given', ' AFTER THE ACCESS RECORD' if isinstance(got, str) and t.opened else ''))
        continue
    same = all(np.array_equal(wf[s['id']][1], y) and wf[s['id']][0].all() for s, y in zip(scenes, got))
    marks = [None if s['id'] not in wa else wa[s['id']]['selected'] for s in scenes] == [None if a is None else set(a) for a in t.selected]
    print('%-44s same truth %s, same ids %s, histories to the bit %d of %d' % (name, same, marks, t.source.fit['to_the_bit'], t.source.fit['windows']))
