"""Fill diag_p4x_241.template.sh with the 32 P4 keys (142 REC lines, #2619) and their sdc ids (241 identity dump)."""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent
rec = [json.loads(l[4:])['scenario_id'] for l in (here.parent / 'records/SELECT32_142_venv310_console.txt').read_text(encoding='utf-8').splitlines() if l.startswith('REC ')]
sdc = {}
for l in (here.parent / 'records/S2_IDENTITY00008_console.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('ID '):
        r = json.loads(l[3:]); sdc[r['scenario_id']] = str(r['sdc_id'])
assert len(rec) == 32
keys = [[k, sdc[k]] for k in rec]
t = (here / 'diag_p4x_241_r2.template.sh').read_text(encoding='utf-8').replace('__KEYS__', json.dumps(keys))
with open(here / 'diag_p4x_241_r2.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(t)
print(len(keys))
