"""Preserve this thread's public tool event and the following PC call trail. No validation or retry."""
import hashlib,json
from pathlib import Path
base=Path(__file__).resolve().parent/'records'
base.mkdir(exist_ok=True)
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
event=None
def save(name,data):
    with (base/name).open('xb') as out:
        out.write(data)
    print(name,len(data),hashlib.sha256(data).hexdigest())
with src.open('rb') as f:
    for line in f:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        rec=json.loads(line)
        i=rec.get('ordinal',0)
        if i<3294 or rec.get('type')!='response_item':continue
        t=rec['payload']
        if t.get('type')=='custom_tool_call':
            q=t.get('input','')
            if 'preserve_a6.py' in q:break
            if event is None and 'STATUS_CL1315.md' in q and 'Get-Content' in q:
                event=t['call_id']
                save('original_input.txt',q.encode())
                save('first_call.jsonl',line)
            elif event is not None:
                save('continued_%s.txt'%i,q.encode())
        if event and t.get('type')=='custom_tool_call_output' and t.get('call_id')==event:
            save('original_output.txt',str(t['output']).encode())
            save('first_result.jsonl',line)
