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
    pins={
     "C7195": [
      "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q.tsv",
      "5d30a7d3abb3f69a33e346b145827fd42ed667d8c6f46f3c30295f7e5550b38c"
     ],
     "C7202": [
      "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28K_r2.md",
      "af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3"
     ],
     "C7203": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28K_r2.txt",
      "c1b6d567230fe2a77ea8861aa159a7b946cde0aa4cb22a1573bb0f81047d2ce3"
     ],
     "C7204": [
      "cl_mainline_coord_resume_20261226/takeover/DISPATCH_N10_FORMAT_28K.md",
      "7cce5281aaa1987a0c3166c20433dd3794f1444181fdfd0ad159177e9dbcf84c"
     ],
     "C7205": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_N10_FORMAT_28K.txt",
      "cd6414a4f1ee70b70b137a9492c8a7ade552ae4fb334ca6dec277bfc6dff1340"
     ],
     "C9514": [
      "cl1332_mtr_nuplan_118/aux_nm_28k/HANDOFF_NM_28K.md",
      "8bddfe798c20333f9ac717a60a57c3254d606160f6a1df9691be776740706db0"
     ],
     "C9515": [
      "cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_HANDOFF_NM_28K.txt",
      "2a033f03a6de0938c30962df0c52ad7eedca7408c1c157efaa397a4d8d428a1b"
     ]
    }
    for doc,rec in [["C7202","C7203"],["C7204","C7205"],["C9514","C9515"]]:
        s=pair(T/pins[doc][0],pins[doc][1],pins[rec][1])
        for i,r in enumerate(s.splitlines(),1):
            if doc=='C7202' and not re.search(r'N0[89]|N10|MTR|cl1332|28[kK]_format',r):continue
            if doc=='C9514' and ' | ' in r and not re.search(r'28[jik]|format|n10|28[JIK]|N10|28k|28K|C3718',r):continue
            log(doc,i,r)
    b=pin(T/pins['C7195'][0],pins['C7195'][1])
    for i,r in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if i==1 or re.search(r'(^|\t)N10(\t|$)',r):log('C7195',i,r)
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    with src.open('rb') as f:
        for i,b in enumerate(f,1):
            if i>29148:break
            if i in (25663,29148):
                data=json.loads(b)['payload']
                s=str(data.get('input',data.get('arguments','')))
                matches=re.findall(r'.{0,45}N08.{0,48}',s,re.I)
                log('isolated context',i,matches[:3],'expected=disambiguate prior assignment')
    eq('predecessors',len(pins),7)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
