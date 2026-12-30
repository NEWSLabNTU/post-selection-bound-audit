from pathlib import Path
from hashlib import sha256
import json
w=Path(__file__).resolve().parent
s=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
raw=(w/'basis08.py').read_bytes()
with (w/'records/inspect_basis.txt').open('x',encoding='utf8') as log, (w/'records/scan_original.jsonl').open('xb') as out:
    def note(*x):print(*x,file=log)
    note('bytes',len(raw),'sha',sha256(raw).hexdigest())
    for i,l in enumerate(raw.split(b'\n'),1):
        if i>=119:note(i,len(l),ascii(l[:55]),ascii(l[-64:]))
    try:
        raw.decode('utf8')
        note('utf8 strictly decodes')
    except UnicodeDecodeError as e:
        note('bad',e.start,e.end,e.reason,raw[e.start-40:e.start+46].hex())
    keys=set()
    for i,row in enumerate(s.open('rb'),1):
        if b'"response_item"' not in row[:180] or not row.endswith(b'\n'):continue
        e=json.loads(row)
        if e['timestamp']<'2026-12-27T15:57':continue
        m=e['payload']
        if m.get('type') in ('custom_tool_call','function_call'):
            v=str(m.get('input',m.get('arguments','')))
            if 'inspect_basis.py' not in v and ('"basis08.py","basis08.txt"' in v or 'store("scan8",tool)' in v):
                out.write(row)
                note('call',i,m.get('call_id'),e['timestamp'])
                keys.add(m.get('call_id'))
        elif m.get('call_id') in keys and m.get('type','').endswith('_output'):
            out.write(row)
            note('output',i,m.get('call_id'),e['timestamp'],str(m.get('output'))[:135])
