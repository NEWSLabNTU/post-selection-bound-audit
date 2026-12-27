import json, sys
from pathlib import Path
E = [e for k in 'ABCDEF' for e in json.loads((Path(sys.argv[1]) / (k + '.json')).read_text('utf-8'))]
for e in E:
    if e['reached'] in ('after_open', 'joint', 'acceptance') and e['kind'] == 'SELF':
        print(e['id'], e['reached'][:5], '|', ' '.join(e['members'][:7]), '(%d)' % len(e['members']) if len(e['members']) > 7 else '', '|', e['meaning'][:95], '|', e['main_state'], '|', e['main_depends'][:22], '|', e['stops'][:26])
