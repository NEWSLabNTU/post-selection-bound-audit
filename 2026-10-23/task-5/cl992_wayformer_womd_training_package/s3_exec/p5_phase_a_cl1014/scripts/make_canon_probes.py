"""Fill canon_142/241 templates: canon.py text, the 32 P4 records (142 REC lines #2619: scenario_id, group) and sdc ids."""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent
canon = (here / 'canon.py').read_text(encoding='utf-8')
assert '"""' in canon and 'r"""' not in canon
canon = canon.replace('"""', "'''").rstrip('\n')
recs = [json.loads(l[4:]) for l in (here.parent / 'records/SELECT32_142_venv310_console.txt').read_text(encoding='utf-8').splitlines() if l.startswith('REC ')]
assert len(recs) == 32
t142 = (here / 'canon_142.template.sh').read_text(encoding='utf-8').replace('__CANON__', canon).replace('__RECS__', json.dumps([[r['scenario_id'], r['record_key']] for r in recs]))
t241 = (here / 'canon_241.template.sh').read_text(encoding='utf-8').replace('__CANON__', canon).replace('__KEYS__', json.dumps([[r['scenario_id'], str(r['sdc_id'])] for r in recs]))
for n, t in (('canon_142.sh', t142), ('canon_241.sh', t241)):
    with open(here / n, 'w', encoding='utf-8', newline='\n') as h: h.write(t)
print('ok')
