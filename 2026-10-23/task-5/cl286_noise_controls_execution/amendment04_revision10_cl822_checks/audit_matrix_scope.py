from pathlib import Path
from collections import Counter
import re, hashlib, json
root = Path(__file__).resolve().parent
records = root/'records'
session = Path.home()/'.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl'
def new_json(name, obj):
    with (records/name).open('x', encoding='utf8') as stream:
        json.dump(obj, stream, ensure_ascii=False, indent=2)
calls = []
pattern = re.compile(r'(?i)\b(?:rm|rmdir|mv|kill|taskkill|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch')
for line_number, raw in enumerate(session.open(encoding='utf8'),1):
    item = json.loads(raw)
    if line_number <= 297 or item['type'] != 'response_item': continue
    row = item.get('payload', {})
    if row.get('type') not in ('function_call','custom_tool_call'): continue
    cmd = str(row.get('input',row.get('arguments','')))
    calls.append(dict(line=line_number, at=item['timestamp'], tool=row.get('name'), command=cmd, matched=sorted(set(pattern.findall(cmd)))))
new_json('MATRIX_TOOL_CALLS.json', dict(source=str(session),start_line_exclusive=297,last_line=line_number,calls=calls))
entries=set()
for p in sorted(records.glob('scope_*.jsonl')):
    for line in p.open(encoding='utf8'):
        entries.add(tuple(json.loads(line)))
with (records/'MATRIX_OBSERVED_OPEN_PATHS.jsonl').open('x',encoding='utf8') as f:
    for entry in sorted(entries): f.write(json.dumps(entry)+'\n')
print('tool calls',len(calls),'calls with lexical matches',sum(bool(a['matched']) for a in calls),'distinct observed open events',len(entries))
