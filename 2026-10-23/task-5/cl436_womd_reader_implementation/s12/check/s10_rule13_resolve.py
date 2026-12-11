"""CL436, discipline v3 rule 13: resolve the inventory's candidates whose range cannot be read off the matched line.

Opens the one named transcript only and walks nothing. For each candidate: the statements that define the searched
variables, the matched segments in full, and what kind of lines the output had. Output lines are shown with every digit
masked and cut short, so that no value is spread by this listing.
"""
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
# shell-call index of records/S09_rule13_inventory_r2.txt: its label there
SHELL = {5: 'A002', 34: 'A004', 88: 'A012', 99: 'A013', 144: 'A021', 148: 'A022', 252: 'A035', 385: 'A045', 463: 'A050',
         546: 'A054', 552: 'A056', 554: 'A057', 717: 'A067', 718: 'A068', 730: 'A072', 905: 'A079', 906: 'A080',
         1113: 'A086', 1247: 'A091', 1411: 'A102', 1417: 'A104', 1435: 'A106', 1440: 'A109', 1457: 'A112', 1514: 'A119',
         3: 'A001', 70: 'A007'}
BODIES = {'cl436_womd_reader_implementation\\s10\\check\\c01_bindings.py': ('C016', r'^(PUSH|copies|R|T5) ?='),
          'cl436_womd_reader_implementation\\s10\\check\\s03_stop_state.py': ('C017', r'^(T|S|R|T5) ?=|rglob'),
          'cl436_womd_reader_implementation\\s10\\check\\s12_locate_and_state.py': ('C023', r'^(T|S|R|T5) ?=|rglob'),
          'cl436_womd_reader_implementation\\exec\\remote\\s_44_real_partition.sh': ('C007', r'DATA ?=|listdir|for rel'),
          'cl436_womd_reader_implementation\\exec\\remote\\s_40_rehearsal_survey.sh': ('C013', r'^ *S ?=|listdir'),
          'cl436_womd_reader_implementation\\exec\\remote\\s_42_train_probe.sh': ('C014', r'^ *S ?=|listdir'),
          'cl436_womd_reader_implementation\\exec\\remote\\s_50_cl308_real_survey.sh': ('C015', r'\bW=|grep -r'),
          'scratchpad\\f2_release.py': ('C008', r'pkg_root ?='),
          'scratchpad\\tail_new.py': ('C010', r'entry ?=|os\.walk')}
SEG = re.compile(r'(?<![\w-])([ef]?grep|find|du|rg)\s|os\.walk|rglob|os\.listdir')
DEF = re.compile(r'^\s*(\w+)\s*=|(?<![\w])([A-Za-z_]\w*)=("[^"]*"|\S+)|^\s*cd\s|;\s*cd\s|^for\s')


def mask(s):
    return re.sub(r'\d', '#', s)[:150]


calls, results = [], {}
with open(str(LOG), encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use':
                calls.append((r.get('timestamp') or '', x['name'], x.get('input', {}), x['id']))
            elif x.get('type') == 'tool_result':
                body = x.get('content')
                if isinstance(body, list):
                    body = '\n'.join(y.get('text', '') for y in body if isinstance(y, dict))
                results[x.get('tool_use_id')] = str(body)
shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
for n in sorted(SHELL):
    ts, _, i, uid = shell[n]
    print('##', SHELL[n], ts[:19], i.get('description', ''))
    shown = 0
    for line in i.get('command', '').split('\n'):
        if SEG.search(line) or (DEF.search(line) and shown < 30):
            print('  cmd |', line.strip()[:900])
            shown += 1
    out = results.get(uid, '').split('\n')
    for line in out[:14]:
        print('  out |', mask(line))
    if len(out) > 14:
        print('  out | ... %d further lines' % (len(out) - 14))
done = set()
for ts, name, i, uid in calls:
    if name != 'Write':
        continue
    path = str(i.get('file_path', ''))
    for tail, (label, rx) in BODIES.items():
        if path.endswith(tail) and label not in done:
            done.add(label)
            print('##', label, path)
            for line in i.get('content', '').split('\n'):
                if re.search(rx, line):
                    print('  body |', line.strip()[:300])
