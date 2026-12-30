"""Only print raw fields of our own source creation call and JS parser, if logged."""
import mmap,sys,json,hashlib
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
def sha(): return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
with (W/'records/edit_diag_i.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*a):print(*a,file=fo,flush=True)
    def pin():
        x=sha()
        log('script observed',x,'expected',sys.argv[1])
        if x!=sys.argv[1]:raise SystemExit('script changed')
    pin()
    i=m.find(b'DISPATCH_AUX_28I')
    log('28I source offset',i,'last byte',len(m))
    log('original source file exists',(W/'sources_i.py').exists())
    if i>=0:
        m.seek(m.rfind(b'\n',0,i)+1)
        while m.tell()<len(m):
            s=m.readline()
            if b'response_item' not in s[:200] or not s.endswith(b'\n'): continue
            e=json.loads(s).get('payload',{})
            if e.get('type') not in ('custom_tool_call','function_call','custom_tool_call_output','function_call_output'):continue
            code=e.get('input',e.get('arguments',''))
            raw=str(e.get('output',''))
            if code.strip().startswith("let n='sources_i.py';"):
                for j,l in enumerate(code.splitlines(),1):
                    if chr(96) in l:log('backtick',j,l)
                log('original call id',e.get('call_id'))
            if raw.strip().startswith('Script failed') and "Unexpected token" in raw[:300]:
                log('parser output',e.get('call_id'),raw[:300])
    pin()
print('viewer of source editing call only')
