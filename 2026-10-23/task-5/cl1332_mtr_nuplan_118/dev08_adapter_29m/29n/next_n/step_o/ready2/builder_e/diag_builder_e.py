"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[6]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/diag_builder_e.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import mmap
    me()
    b=raw('C3206')
    v=json.loads(b)
    for k in ['worker_template','spec_template','launch_template']:
        log(k,'raw Python type',type(v[k]).__name__)
        if type(v[k]) is dict:
            log('raw fields',list(v[k]))
            log('manifest type',type(v[k]['manifest']).__name__)
            log('entry type',type(v[k]['members']['scoring_entries.py']).__name__)
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    with src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
        off=m.find(b'P12_HOME_OBSERVE_29O_r2.md')
        m.seek(m.rfind(b'\n',0,off)+1)
        seen=set()
        while m.tell()<len(m):
            pos=m.tell()
            s=m.readline()
            if not s.endswith(b'\n') or b'response_item' not in s[:200]:continue
            e=json.loads(s)['payload']
            a=e.get('input',e.get('arguments',''))
            if e.get('type') in ('function_call','custom_tool_call') and a.startswith("let k=eval(load('hKey')),pin=n=>") and 'Unissued. Requires a separately authenticated keeper.' in a:
                log('builder input byte offset and ID',pos,e.get('call_id'))
                log('original generator lines',*[x for x in a.splitlines() if 'JSON.parse' in x])
                seen.add(e.get('call_id'))
                with (W/'records/builder_first.js.txt').open('xb') as fout:fout.write(a.encode('utf-8'))
            if e.get('type') in ('function_call_output','custom_tool_call_output') and e.get('call_id') in seen:
                msg=e.get('output','')
                log('original response',pos,msg)
                with (W/'records/builder_first_error.txt').open('xb') as fout:fout.write(json.dumps(msg,ensure_ascii=False).encode('utf-8'))
    me()
