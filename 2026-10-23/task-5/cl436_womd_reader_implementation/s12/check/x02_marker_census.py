"""CL436 supplement 12: how far the six stored stand-in runs exercise items 1 and 2. Read-only; prints counts only."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'records/dev32_s1/t32/runs'
for run in ('dev32_4', 'base160', 'two110', 'one110', 'zero110', 'large600'):
    for s in ('20261006', '20261007', '20261008'):
        d = json.loads((ROOT / run / 'run/seed' / s / 'PROJECTION_SIGN.json').read_text(encoding='utf-8'))
        print(run, s, 'markers', len(d['suppressed']), '| band scenes', d['support']['band'], '| Kp scenes',
              d['support']['primary_Kp'], '| smallest of the main supports',
              min(v for k, v in d['support'].items() if k != 'companion'),
              '|', sorted(set(d['suppressed'].values())), sorted(d['suppressed'])[:6])
    j = json.loads((ROOT / run / 'run/joint/PROJECTION_SIGN.json').read_text(encoding='utf-8'))
    print(run, 'site | markers', len(j['site']['suppressed']), '| mean formed', j['site']['mean'] is not None)
