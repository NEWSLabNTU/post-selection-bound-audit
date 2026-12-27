"""Bindings of 5,867 scenes in other forms: cursor.registry() of the Wayformer first read (its own text, only the pins and the root replaced) and labels41.Converted.ready()."""
from common_odd import *
OUT = Path(sys.argv[1]).resolve()
rows = [x for p in sorted(OUT.glob('part_*.json')) for x in json.loads(p.read_bytes())['rows']]
gone = sorted(json.loads((OUT / 'excluded.json').read_text()))
entry = json.loads((OUT / 'entry.json').read_text())
lists = OUT / 'lists_0'
stage = (lists / 'stage.jsonl').read_bytes()
holes = b''.join(wire(dict(superset_index=i, scenario_id=rows[i]['sid'])) for i in gone)
start = wire(dict(run='WF9-CL1314-a01', build='b', files=[dict(index=i, path=rows[i]['file']['path'], sha256=rows[i]['file']['sha256']) for i in gone]))
good = json.loads(Path(entry['bindings']['path']).read_bytes())
text = (T5 / 'cl1315_wf_cursor_r2/cursor.py').read_text('utf-8')


def registry(b):
    env = dict(__name__='cursor')
    sys.modules['cursor'] = types.ModuleType('cursor')
    exec(compile(text, 'cursor', 'exec'), env)
    env.update(STAGE=sha(stage), EXCLUDED=sha(holes), RELEASE=sha(b), WF9_START=sha(start), BUILD='b', ROOT=Path(entry['converted_root']))
    try:
        return '%d records' % len(env['registry'](stage, holes, b, start))
    except Exception as e:
        return '%s %s' % (type(e).__name__, e)


items = json.loads((lists / 'INPUT.json').read_bytes())['windows']
with np.load(OUT / 'inputs' / items[0]['file']) as z:
    print('one input file', {k: z[k].shape for k in ('s0_obj_trajs', 'w_center_objects_world')})
sel = json.loads((lists / 'SELECTION.json').read_bytes())['windows']
inp = {k: dict(path=str(lists / n), sha256=sha((lists / n).read_bytes())) for k, n in (('input', 'INPUT.json'), ('selection', 'SELECTION.json'), ('stage', 'stage.jsonl'))}
counts = [len(items), sum(x['n_actions'] for x in sel), sum(x['n_valid'] - 1 for x in sel)]
src = T.reader(dict(inp, npz_root=str(OUT / 'inputs')), counts)
asked = L.rows(src)
forms = {'as made': lambda d: d, 'sdc_id a number': lambda d: dict(d, locators={k: dict(v, sdc_id=int(v['sdc_id'])) for k, v in d['locators'].items()}),
         'locators one level down': lambda d: dict(annotations=d['annotations'], converted=dict(locators=d['locators']))}
F = OUT / ('forms_%d' % len(list(OUT.glob('forms_*'))))
for k, (name, f) in enumerate(forms.items()):
    b = wire(f(good))
    pin = T.put(F / ('%d.json' % k), b)
    sys.modules.pop('causal_labels_pb2', None)
    s = L.Converted(ledger41.Files(), dict(entry, bindings=pin), 20261006, asked)
    print('%-26s registry: %-14s ready(): %s' % (name, registry(b), T.outcome(s.ready) or 'accepted'))
