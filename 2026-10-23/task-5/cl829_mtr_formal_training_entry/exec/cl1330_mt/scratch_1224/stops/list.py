import json, sys
from pathlib import Path
E = [e for k in 'ABCDEF' for e in json.loads((Path(sys.argv[1]) / (k + '.json')).read_text('utf-8'))]
for e in E:
    if e['reached'] in sys.argv[2].split(',') and e['kind'] in sys.argv[3].split(','):
        print(e['id'], '|', ' '.join(e['members'][:9]), '(%d)' % len(e['members']) if len(e['members']) > 9 else '', '|', e['kind'], '|', str(e['condition'])[:150], '|', e['meaning'][:120], '| SRC', e['source'][:150], '| STOPS', e['stops'], '|', e['main_state'], '|', e['main_depends'][:70], '| WAY', e['way_on'][:130], '| LF', e['label_free'][:100], '| CH', e['checked'][:110])
