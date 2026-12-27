import json
from pathlib import Path
for e in json.loads((Path(__file__).resolve().parents[1] / 'rows' / 'E.json').read_text('utf-8')):
    print(e['id'], e['reached'], e['kind'], e['main_state'], '|', e['stops'], '|', ' '.join(m.rsplit('/', 1)[-1] for m in e['members'][:9]), '...' if len(e['members']) > 9 else '')
