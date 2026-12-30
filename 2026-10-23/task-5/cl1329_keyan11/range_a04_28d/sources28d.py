from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md','d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c','5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3')
refs={r.split(' | ')[0]:r.split(' | ')[2:] for r in doc if r.startswith('C') and ' | sha | ' in r}
def get(k):
    path,h=refs['C'+str(k)]
    return read(T/path[3:],h)
def tw(k,n):
    c=get(n);ck(str(n)+' tail',c[-1],'RESULT: PASS')
    ck(str(n)+' pin',c[1],'draft sha256 after fill: '+refs['C'+str(k)][1])
    return get(k)
def cut(p,intervals,pin=None):
    raw=p.read_bytes()
    h=hashlib.sha256(raw).hexdigest()
    if pin:ck('pinned '+p.name,h,pin)
    print('source',p.relative_to(T),h)
    lines=raw.decode('utf-8-sig').splitlines()
    for i,j in intervals:
        print('expected range',i,j,'observed available',len(lines))
        for n in range(i,j+1):print(p.name,n,lines[n-1])
k=T/'cl1329_keyan11'
cut(k/'ruler_1225/t2_01.py',[(72,84),(109,110),(147,159),(322,334),(517,517)])
cut(k/'b2_1226/pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md',[(51,51),(53,53),(57,57)])
cut(T/'cl162_policy_pipeline_code/code/cl162/features_v1.py',[(28,31),(41,42),(86,91),(98,103),(108,115),(122,123),(137,141),(203,204),(207,219),(271,271),(391,396)],'aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5')
for key,intervals in [(185,[(90,90)]),(187,[(47,50),(56,58)]),(181,[(70,72)]),(570,[(24,28),(32,35)])]:
    lines=get(key)
    for i,j in intervals:
        for n in range(i,j+1):print(key,n,lines[n-1])
for name,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    read(T/'cl958_reviewer_tools_v6/r3'/name,h)
print('RESULT: PASS')
