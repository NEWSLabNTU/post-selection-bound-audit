"""Preserve original PC lookup messages and only print the invalid expression and the literal diagnostic. No new source lookup."""
import json
from pathlib import Path
w=Path(__file__).resolve().parent/'records'
s=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
with (w/'lookup_diagnostic.txt').open('x',encoding='utf8') as out, (w/'lookup_first.jsonl').open('xb') as raw:
    print('source',s,file=out)
    selected=set()
    for i,row in enumerate(s.open('rb'),1):
        if b'"response_item"' not in row[:180] or not row.endswith(b'\n'):continue
        e=json.loads(row)
        if e['timestamp']<'2026-12-27T15:50':continue
        m=e['payload']
        if m['type'] in ('custom_tool_call','function_call'):
            text=str(m.get('input',m.get('arguments','')))
            if "Select-String -LiteralPath" in text and 'START_T124_r1.sh' in text and '^cat > ' in text and 'lookup_record.py' not in text:
                raw.write(row)
                selected.add(m['call_id'])
                print(i,e['timestamp'],m['call_id'],text,file=out)
        elif m.get('call_id') in selected and m.get('type','').endswith('_output'):
            raw.write(row)
            print(i,e['timestamp'],str(m.get('output',''))[-850:],file=out)
