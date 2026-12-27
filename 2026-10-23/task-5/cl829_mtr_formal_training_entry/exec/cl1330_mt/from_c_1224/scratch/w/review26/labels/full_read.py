"""5,867 scenes in the bindings, 5,858 windows in the roster: the unchanged programs of the Wayformer first read, then the new source. Usage: full_read.py <folder> wf|new|same"""
from common_odd import *
import time
OUT, what = Path(sys.argv[1]).resolve(), sys.argv[2]
parts = [json.loads(p.read_bytes()) for p in sorted(OUT.glob('part_*.json'))]
rows = [x for p in parts for x in p['rows']]
said = [x for p in parts for x in p['said']]
gone = set(json.loads((OUT / 'excluded.json').read_text()))
assert len(rows) == 5867 and len(gone) == 9
stage = [(x['sid'], x['ego']) for x in rows]
if what == 'wf':
    entry, tf = {}, T.put(OUT / 'try2/made.tfrecord', T.framed([json.dumps(x).encode() for x in said]))
    proto = T.put(OUT / 'try2/proto/causal_labels_pb2.py', T.PROTO)
    d = dict(locators={x['sid']: dict(x['file'], scenario_id=x['sid'], sdc_id=x['ego']) for x in rows}, annotations=dict(tf, proto_dir=str(OUT / 'try2/proto'), track_id_counts={x['sid']: x['count'] for x in rows}))
    b = T.put(OUT / 'try2/RELEASE.json', wire(d))
    (OUT / 'entry.json').write_text(json.dumps(dict(kind='womd-converted', converted_root=str(OUT / 'converted'), bindings=b, annotations=tf, proto=proto)))
entry = json.loads((OUT / 'entry.json').read_text())
t = time.time()
if what == 'wf':
    ds, _ = T.native()
    y, a = wayformer(ds, entry, stage, {x['sid']: x['anchor'] for x in rows}, [stage[i][0] for i in gone])
    assert not isinstance(y, str), y
    np.savez(OUT / 'wf.npz', ids=np.array(list(y)), y=np.array([v[1] for v in y.values() if v[1] is not None]), none=[k for k, v in y.items() if v[1] is None])
    (OUT / 'wf_marks.json').write_text(json.dumps({k: [sorted(v['selected']), v['unresolved']] for k, v in a.items()}))
    print('Wayformer programs:', len(y), 'scenes', sum(v[1] is not None for v in y.values()), 'truths', len(a), 'annotated,', sum(v['unresolved'] for v in a.values()), 'unresolved, %.0f s' % (time.time() - t))
else:
    from types import SimpleNamespace as NS
    items, chosen, stages, where = [], [], [], {}
    for p in parts:
        a = p['rows'][0]['sid'][4:].rjust(5, '0')
        items += json.loads((OUT / 'inputs' / (a + '_INPUT.json')).read_bytes())['windows']
        chosen += json.loads((OUT / 'inputs' / (a + '_SELECTION.json')).read_bytes())['windows']
        stages += [json.loads(x) for x in (OUT / 'inputs' / (a + '_stage.jsonl')).read_bytes().splitlines()]
    at = {x['sid']: i for i, x in enumerate(rows)}
    for x in chosen:
        x['superset_index'] = at[x['window_id']]
    by = {x['scenario_id']: dict(x, superset_index=at[x['scenario_id']]) for x in stages}
    lines = [by.get(s) or dict(superset_index=i, scenario_id=s, sdc_id=e, N=0, context=[], outside=[]) for i, (s, e) in enumerate(stage)]
    counts = [len(items), sum(x['n_actions'] for x in chosen), sum(x['n_valid'] - 1 for x in chosen)]
    new = OUT / ('lists_%d' % len(list(OUT.glob('lists_*'))))
    inp = dict(input=T.put(new / 'INPUT.json', wire(dict(windows=items))), selection=T.put(new / 'SELECTION.json', wire(dict(windows=chosen))), stage=T.put(new / 'stage.jsonl', b''.join(map(wire, lines))), npz_root=str(OUT / 'inputs'))
    src = T.reader(inp, counts)
    print('roster', len(src.ids), 'of', src.scenes, 'read in %.0f s' % (time.time() - t))
    t, truth = time.time(), T.truth(new / 'run', src, entry)
    y = truth.take()
    print('new source: %.0f s,' % (time.time() - t), truth.source.fit, 'without annotation', truth.unannotated)
    truth.source.used.remove('annotations')
    a = truth.source.annotations(src.ids)
    with np.load(OUT / 'wf.npz') as z:
        ids, wy, none = z['ids'].tolist(), z['y'], z['none'].tolist()
    print('same windows', [i for i in ids if i not in none] == list(src.ids), 'same truth to the bit', np.array_equal(wy, np.array(y)),
          'same marks and unresolved', {k: [sorted(v['selected']), v['unresolved']] for k, v in a.items()} == json.loads((OUT / 'wf_marks.json').read_text()), len(a))
    n = sum(len(x['slots']) - x['slots'].count(None) for x in truth.source.asked)
    print('objects compared', n, 'from', len(set(x['file']['path'] for x in rows)), 'files')
