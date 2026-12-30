from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    pin(Z/'reason_c3352.txt','d89d8fdbeb216849dc4ecab5222a1f00312111d433dea15091b49d6f21a08a18')
    old=pin(W/'HANDOFF_ENV149.md','af0245150cf3e8f6d2b7018eed6d022bfb7677c21500ff46a6c14d18d805d419')
    ref=pin(W/'CLAIMS_HANDOFF_ENV149.txt','8b61b9687ce33814ba3199f34dbe1ee5d7387011dc71a2ea6e327be5b12f7df6').decode('utf-8-sig').splitlines()
    eq('first flags',ref[-3:],['flags: 1','claim C3352 failed','RESULT: REFUSE'])
    raw=pin(W.parent/'step_30a/PLAN_ENV149.md','3c981803770eabf41f3645e514ab021406a8f6959c78c58a0546fa2d08c09d9a').decode('utf-8-sig')
    eq('original plan L12 all columns',raw.splitlines()[11],'|性质与脚本|预期与原据|须过|仅改一项须拒|')
    a=old.decode('utf-8')
    anchor=r'C3352 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\PLAN_ENV149.md | 12 | contains "|性质与脚本|预期与原据|"'
    eq('old C3352',a.splitlines()[118],anchor)
    eq('old C3352 count',a.count(anchor),1)
    newref=anchor.replace('|性质与脚本|预期与原据|','预期与原据')
    eq('new citation fields',len(newref.split('|')),5)
    b=a.replace(anchor,newref)
    eq('only changed line',[i for i,(x,y) in enumerate(zip(a.splitlines(),b.splitlines()),1) if x!=y],[119])
    eq('reversibility',b.replace(newref,anchor).encode()==old,True)
    stamp='台北 2026-12-30 11:00。'
    eq('time stamp',b.count(stamp),1)
    put(Z/'c3352.diff',''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'HANDOFF_ENV149.md','HANDOFF_ENV149_r2.md')).encode())
    put(W/'HANDOFF_ENV149_r2.md',b.replace(stamp,'台北 {{NOW}}。').encode())
    log('SCOPE Old full header fixed. Only C3352 quotation differs. New auto time pending. No live actions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
