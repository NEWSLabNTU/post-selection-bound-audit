import json, re
from pathlib import Path
V = Path(__file__).resolve().parents[3] / 'first_read_s_donor' / 'code'
clean = lambda s: re.sub(r'[*`\s]', '', s)
for e in json.loads((Path(__file__).resolve().parents[1] / 'rows' / 'E.json').read_text('utf-8')):
    for field in ('source', 'condition', 'note', 'way_on', 'main_depends'):
        for path, line, quote in re.findall(r'([A-Za-z][\w:/.\-]*\.(?:md|py)|):(\d+) "([^"]+)"', e[field]):
            f = Path(path) if ':' in path else V / (path or e['members'][0].rsplit(':', 1)[0])
            if not f.exists():
                print('NO FILE', e['id'], path); continue
            lines = f.read_text('utf-8').splitlines()
            near = clean(' '.join(lines[int(line) - 1:int(line) + 1]))
            parts = [clean(x) for x in re.split(r'\.\.\.|…', quote) if x.strip()]
            print('ok ' if all(x in near for x in parts) else 'BAD', e['id'], f.name, line, quote[:70])
