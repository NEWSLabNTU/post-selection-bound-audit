"""Scope of PREP_NUPLAN_118. Only local administrative bindings and task record names."""
from pathlib import Path
import hashlib,sys,traceback,re
from datetime import datetime
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(f,h):
    b=(T/f).read_bytes()
    eq(f,sha(b),h)
    return b
def main():
    print('PC only',datetime.now().astimezone().isoformat(),sha(Path(__file__).read_bytes()))
    r=get('cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt','b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446').decode('utf-8-sig').splitlines()
    eq('result',r[-1],'RESULT: PASS')
    h='de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900'
    eq('fill',r[1],'draft sha256 after fill: '+h)
    d=get('cl_mainline_coord_resume_20261226/takeover/PREP_NUPLAN_118_K407_CHECK08_20261227.md',h).decode('utf-8-sig')
    refs=d.split('```claims\n')[1].split('```')[0].strip().splitlines()
    eq('claims',len(refs),20)
    data={}
    for line in refs:
        i,k,p,digest=line.split(' | ')
        if i in data or k!='sha' or not p.startswith('T5\\') or '..' in p:raise ValueError(i)
        data[i]=get(p[3:],digest)
    for i,j in [(2192,2193),(2400,2401),(2403,2408),(2404,2409),(2405,2410),(2411,2412),(2413,2414)]:
        rhs=data['C'+str(j)].decode('utf-8-sig').splitlines()
        eq(j,rhs[-1],'RESULT: PASS')
        eq(j,rhs[1],'draft sha256 after fill: '+sha(data['C'+str(i)]))
    folder=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
    print('PC wrapper names only',folder,'top level, target families and most recent agent receipts')
    rx=re.compile(r'(?i)k4(?:[^0-9]|$)|cross|card.?0|_two.?gpu|gpu0|pair.?gpu|_s07.*(?:check|gpu)|check.*s0[78]|s08.*(?:gate|t124|_t3|t5|tie|order|index)|(?:t124|_t3|t5|tie|order|index).*s08|^score_gates_(?:lookc_after08|read_after08|s08|recount_after08)')
    safe=re.compile(r'(?i)^(?!.*(?:truth|sealed|confirmation|judgement|真值|封存|heldout|label|private)).*\.txt$')
    names=sorted(p.name for p in folder.glob('*.txt') if safe.match(p.name))
    print('matched original name hints')
    for n in names:
        if rx.search(n):print(n)
    print('latest PC timestamps, record names only, no content or site inference')
    for t,n in sorted(((folder/n).stat().st_mtime,n) for n in names)[-15:]:
        print(datetime.fromtimestamp(t).astimezone().isoformat(),n)
if __name__=='__main__':
    with (W/'records/prep_bound.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:main()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
