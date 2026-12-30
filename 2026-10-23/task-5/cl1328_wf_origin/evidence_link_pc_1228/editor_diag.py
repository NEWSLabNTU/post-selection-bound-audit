from pathlib import Path
import sys,json
d=Path(__file__).resolve().parent/'records'
needle="store("+"'meta29',String.raw"
cid=None
with (d/'editor_raw.txt').open('x',encoding='utf8',newline='\n') as w, Path(sys.argv[1]).open('rb') as f:
    for i,b in enumerate(f,1):
        if i<=14434 or not b.endswith(b'\n'):continue
        x=json.loads(b)
        if x.get('type')!='response_item':continue
        p=x['payload']
        if p.get('type')=='custom_tool_call' and p.get('input','').startswith(needle):
            cid=p['call_id']
            print(i,p['type'],cid,file=w)
            print(p['input'],file=w)
            print(i,p['type'],cid)
            for j,line in enumerate(p['input'].splitlines(),1):
                if chr(96) in line:print(j,line)
        if cid and p.get('call_id')==cid and p.get('type')=='custom_tool_call_output':
            print(i,p,file=w)
            print(i,p)
            break
