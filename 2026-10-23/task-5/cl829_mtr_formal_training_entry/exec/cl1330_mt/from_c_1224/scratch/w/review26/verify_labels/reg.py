"""cursor.registry() of the Wayformer read, its own text, on 5,867 made-up rows without any file; only pins and root are replaced."""
import json, sys, types, hashlib
from pathlib import Path
text = Path('D:/Codex/2026-10-23/task-5/cl1315_wf_cursor_r2/cursor.py').read_text('utf-8')
sha = lambda b: hashlib.sha256(b).hexdigest()
wire = lambda x: (json.dumps(x, sort_keys=True, separators=(',', ':')) + '\n').encode()
root = Path('C:/made/converted')
rows = [('s%05d' % i, str(100 + i)) for i in range(5867)]
gone = range(0, 9 * 600, 600)
f = lambda i: dict(path=str(root / '00000' / ('sd_%s.pkl' % rows[i][0])), sha256=sha(b'%d' % i))
stage = b''.join(wire(dict(superset_index=i, scenario_id=s, sdc_id=e)) for i, (s, e) in enumerate(rows))
holes = b''.join(wire(dict(superset_index=i, scenario_id=rows[i][0])) for i in gone)
start = wire(dict(run='WF9-CL1314-a01', build='b', files=[dict(index=i, **f(i)) for i in gone]))
loc = {s: dict(f(i), scenario_id=s, sdc_id=e) for i, (s, e) in enumerate(rows)}
for name, d in {'as made': dict(locators=loc, annotations={}), 'sdc_id a number': dict(locators={k: dict(v, sdc_id=int(v['sdc_id'])) for k, v in loc.items()}, annotations={}),
                'locators one level down': dict(converted=dict(locators=loc), annotations={})}.items():
    b, env = wire(d), dict(__name__='cursor')
    sys.modules['cursor'] = types.ModuleType('cursor')
    exec(compile(text, 'cursor', 'exec'), env)
    env.update(STAGE=sha(stage), EXCLUDED=sha(holes), RELEASE=sha(b), WF9_START=sha(start), BUILD='b', ROOT=root)
    try:
        print(name, '->', len(env['registry'](stage, holes, b, start)), 'records')
    except Exception as e:
        print(name, '->', type(e).__name__, e)
