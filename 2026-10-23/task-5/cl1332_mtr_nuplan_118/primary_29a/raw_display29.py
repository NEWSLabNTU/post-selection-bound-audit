"""v4 E. Print exact original values for the failed local display and its cache diagnostic only."""
from pathlib import Path
import json,mmap,hashlib,sys
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
def pin():
    actual=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print('self observed',actual,'expected',sys.argv[1],file=out,flush=True)
    if actual!=sys.argv[1]:raise SystemExit('self')
with (W/'records/raw_display29.txt').open('x',encoding='utf-8') as out,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    pin()
    a=m.find(b'DISPATCH_PRIMARY_29A_r2')
    print('anchor',a,file=out)
    m.seek(max(a,0))
    m.readline()
    which=None
    found=0
    while m.tell()<len(m):
        offset=m.tell()
        line=m.readline()
        if not line.endswith(b'\n') or b'response_item' not in line[:200]:continue
        o=json.loads(line)
        e=o['payload']
        if e.get('type') in ('custom_tool_call','function_call') and e.get('input','').lstrip().startswith(('let d={...load("step29A"),...load("ad29"),...load("srcRefs29")', 'text(load("new:raw_js29.py"));text(load(\'ftxt\'))')):
            which=e['call_id']
            print('input',offset,which,o['timestamp'],file=out)
            print(e['input'],file=out)
        elif which and e.get('call_id')==which and 'output' in e:
            print('output',offset,which,o['timestamp'],file=out)
            print(e['output'],file=out)
            found+=1
            if found==2:break
    pin()
print('PC display original values only')
