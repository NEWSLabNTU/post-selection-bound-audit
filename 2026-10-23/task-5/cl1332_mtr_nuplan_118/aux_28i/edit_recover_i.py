"""Save first editor call, then recover the intended unexecuted Python draft as bytes, never eval a transcript."""
import hashlib,json,mmap,sys,difflib
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
callid='call_0c02e8e89157492b86f12e972713441e'
def save(p,s):
    with (W/p).open('x',encoding='utf-8',newline='\n') as f:f.write(s)
with (W/'records/edit_recover_i.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def same(k,x,y):
        print(k,'observed',x,'expected',y,file=fo,flush=True)
        if x!=y:raise SystemExit(k)
    def pin():same('self',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    pin()
    i=m.find(b'DISPATCH_AUX_28I')
    same('anchor',i>=0,True)
    m.seek(m.rfind(b'\n',0,i)+1)
    calls=[]
    while m.tell()<len(m):
        line=m.readline()
        if callid.encode() not in line or not line.endswith(b'\n'):continue
        e=json.loads(line).get('payload',{})
        if e.get('call_id')==callid and e.get('type') in ('custom_tool_call','function_call'):
            calls.append(e.get('input',e.get('arguments','')))
    same('source creation calls',len(calls),1)
    old=calls[0].strip()
    same('quote count',old.count(chr(96)),3)
    save('records/edit_call_i.js.txt',old+'\n')
    draft=old.split(chr(96),1)[1].rsplit(chr(96),1)[0]+'\n'
    same('unexecuted draft size in lines',len(draft.splitlines()),52)
    new=draft.replace(chr(96),r'\x60')
    save('records/edit_i.diff',''.join(difflib.unified_diff(draft.splitlines(True),new.splitlines(True),'uncreated/sources_i.py','sources_i_02.py')))
    save('sources_i_02.py',new)
    pin()
print('Saved one unexecuted corrected source draft and its diff')
