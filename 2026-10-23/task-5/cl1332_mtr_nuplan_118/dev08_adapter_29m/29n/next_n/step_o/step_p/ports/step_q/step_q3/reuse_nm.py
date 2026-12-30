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
     "C3740": [
      "cl1332_mtr_nuplan_118/aux_nm_28k_format/HANDOFF_NM_FORMAT_28K.md",
      "300645799bde9ccba7374c8df7978cf00b5b1588d59d19491b91d892295ffb8f"
     ],
     "C3741": [
      "cl1332_mtr_nuplan_118/aux_nm_28k_format/CLAIMS_HANDOFF_NM_FORMAT_28K.txt",
      "48e8ac429095abd4fc1d65146aa238b3edff6f78cff2d794263e772748dc3438"
     ],
     "C3742": [
      "cl1332_mtr_nuplan_118/aux_nm_28k_format/records/trace_format.txt",
      "1917a9a7b1982efe4e1f410b9bd9cc54f60b80e243ef3fb28db9f92f66a5a080"
     ],
     "C3743": [
      "cl1332_mtr_nuplan_118/aux_nm_28k_format/records/keys_format.txt",
      "981c14cb85ec85ca25541a142217889f18bfcb00e1af4c6e381fb877858748b1"
     ],
     "C3710": [
      "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md",
      "d6f334a286b180d2d0b50cc809ea6928dca0919c50b6a72a03c45df7daea71cf"
     ],
     "C3711": [
      "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt",
      "50e971e27807193ad5fcbb0e87bc9def516df3b8906970b293958a02901ade5d"
     ]
    }
    for doc,rec in [["C3710","C3711"],["C3740","C3741"]]:
        s=pair(T/pins[doc][0],pins[doc][1],pins[rec][1])
        for i,r in enumerate(s.splitlines(),1):
            if doc=='C3710':
                if ' | ' not in r and re.search('N08|N09|07 |08 |专批|批次|签收|同号|普通作业',r) and not r.startswith('SUPERSEDED'): log(doc,i,r)
            elif not r.startswith('SUPERSEDED'):log(doc,i,r)
    for k in ['C3742','C3743']:
        b=pin(T/pins[k][0],pins[k][1])
        entries=b.decode('utf-8-sig').splitlines()
        log(k,'lines observed',len(entries),'expected original format trace only')
        for i,r in enumerate(entries,1):
            if re.search('RESULT:|summary|T1_B1|signature|CSV|writer|reader|schema',r,re.I) and len(r)<450:log(k,i,r)
    eq('prior documents and traces',len(pins),6)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
