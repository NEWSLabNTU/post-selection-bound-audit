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
     "C7012": [
      "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
      "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
     ],
     "C7013": [
      "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
      "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
     ],
     "C7014": [
      "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
      "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
     ],
     "C7015": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
      "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
     ],
     "C7536": [
      "cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md",
      "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
     ],
     "C7537": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
      "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
     ],
     "C7565": [
      "cl_mainline_coord_resume_20261226/takeover/AUX_35_ASSIGNMENTS_28K_r2.md",
      "5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"
     ],
     "C7566": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_35_ASSIGNMENTS_28K_r2.txt",
      "07302fbf61c8b84473eedd97b9a247019418250542b8839cafae64855aa06206"
     ],
     "C7260": [
      "cl_mainline_coord_resume_20261226/takeover/records/AUX_PRIOR_29Q.tsv",
      "67d21104a43dcadf302b87e5e13abce7c3e1b8defa95e73ddc6b88ae96714d10"
     ]
    }
    for doc,rec in [('C7536','C7537'),('C7565','C7566')]:
        s=pair(T/pins[doc][0],pins[doc][1],pins[rec][1])
        for i,r in enumerate(s.splitlines(),1):
            if ' | ' not in r or re.search('118|N08|N09|N10|NUPLAN|NM[_0-9]|28K|29B|28J|CL1017',r,re.I):log(doc,i,r)
    for k in ['C7012','C7013','C7014','C7015','C7260']:
        b=pin(T/pins[k][0],pins[k][1])
        if k=='C7260':
            for i,r in enumerate(b.decode('utf-8-sig').splitlines(),1):
                if i==1 or re.search('118|N08|N09|N10|CL1017',r,re.I):log(k,i,r)
    eq("order and basis files",len(pins),9)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
