"""Fill npyfeat_241.template.sh with the 32 P4 keys and sdc ids (142 REC lines #2619)."""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent
recs = [json.loads(l[4:]) for l in (here.parent / 'records/SELECT32_142_venv310_console.txt').read_text(encoding='utf-8').splitlines() if l.startswith('REC ')]
assert len(recs) == 32
t = (here / 'npyfeat_241.template.sh').read_text(encoding='utf-8').replace('__KEYS__', json.dumps([[r['scenario_id'], str(r['sdc_id'])] for r in recs]))
with open(here / 'npyfeat_241.sh', 'w', encoding='utf-8', newline='\n') as h: h.write(t)
print('ok')
