"""Read the original order receipt and the 59 named artifacts, PC only."""
import hashlib, re, sys, traceback
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
def eq(k,a,b):
    print(k,"observed",a,"expected",b,flush=True)
    if a!=b: raise ValueError(k)
def get(p,h):
    data=(T/p).read_bytes()
    eq(p,hashlib.sha256(data).hexdigest(),h)
    return data
def main():
    r=get('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt','34a7e23a3fc204db7735a51049527a88ad775792a650e5db9a1a5c570b0f6015').decode('utf-8-sig').splitlines()
    eq('result',r[-1],'RESULT: PASS')
    d='3af171767e311251ace6e8f44f49c830eaa40352d37dfb6719e1d283b95afddf'
    eq('filled',r[1],'draft sha256 after fill: '+d)
    body=get('cl_mainline_coord_resume_20261226/takeover/ORDER_K407_118_TWO_PACKINGS_20261227_r2.md',d).decode('utf-8-sig')
    ls=re.findall(r'^(C[0-9]+) \| (?:sha|exec) \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',body,re.M)
    eq('references',len(ls),59)
    eq('distinct',len({s for s,p,h in ls}),59)
    rows={s:get(p,h) for s,p,h in ls}
    for text,claim in [('C2420','C2421'),('C2453','C2454'),('C2400','C2401'),('C2485','C2486'),('C2413','C2414'),('C2192','C2193')]:
        rr=rows[claim].decode('utf-8-sig').splitlines()
        eq(claim,rr[-1],'RESULT: PASS')
        eq(claim,rr[1],'draft sha256 after fill: '+hashlib.sha256(rows[text]).hexdigest())
    from datetime import datetime
    import os,json
    print('PC bindings only',datetime.now().astimezone().isoformat())
    eq('owner',json.loads(rows['C2402'])['item']['id'],'01a2b818-8e7c-7430-bfe5-5fe91f2487fb')
    slot=json.loads(rows['C2505'])
    eq('operator',slot['thread'],'01a2374b-9adf-7122-8e4f-82852e1ca366')
    log=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
    eq('original records directory',log.is_dir(),True)
    for i,key in [('F','C2491'),('C','C2494')]:
        out=log/('k407_118_'+i+'01.txt')
        eq(str(out)+' already used',os.path.lexists(out),False)
        eq(key+' announced',hashlib.sha256(rows[key]).hexdigest() in slot['text'] and out.name in slot['text'],True)
    eq('old synthetic',rows['C2504'].decode().splitlines()[-1],'PASS PC synthetic only. No issue or site.')
    print('PASS PC step 0')
if __name__=='__main__':
    with (W/'records/entry07.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try: main()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
