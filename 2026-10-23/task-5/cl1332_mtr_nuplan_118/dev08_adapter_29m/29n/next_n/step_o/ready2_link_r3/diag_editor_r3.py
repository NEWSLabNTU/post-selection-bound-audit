from pathlib import Path
import json,hashlib,sys
w=Path(__file__).resolve().parent
z=w/'records'
z.mkdir(exist_ok=True)
p=Path(__file__)
def digest():return hashlib.sha256(p.read_bytes()).hexdigest()
with (z/'diag_editor_r3.txt').open('x',encoding='utf8') as out:
    print('script before observed',digest(),'expected',sys.argv[1],file=out)
    loc=Path('C:/Users/12254/.codex/sessions/2026/12/02')
    files=list(loc.glob('rollout-*01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl'))
    print('own session',files,file=out)
    for f in files:
        hits=set()
        with f.open('rb') as r:
            for i,b in enumerate(r,1):
                if not hits and b'store("base",String.raw' not in b:continue
                try: a=json.loads(b).get('payload',{})
                except ValueError:continue
                s=a.get('input','')
                if isinstance(s,str) and s.startswith('store("base",String.raw') and 'zero_link_r3' in s:
                    print(i,a.get('type'),a.get('call_id'),repr(s),file=out)
                    hits.add(a.get('call_id'))
                elif a.get('call_id') in hits and a.get('type') in ['function_call_output','custom_tool_call_output']:
                    print(i,a.get('type'),repr(a.get('output')),file=out)
                    break
    print('script after observed',digest(),'expected',sys.argv[1],file=out)
