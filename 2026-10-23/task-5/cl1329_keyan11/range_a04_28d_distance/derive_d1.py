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
doc=pair(A/'DISPATCH_A04_DISTANCE_28D_01.md','bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b','8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317')
answer=read(A/'records/distance_question_reply_28d.json','a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799')
O=D.parent/'range_a04_28d'
ref={l.split(' | ')[0]:l.split(' | ')[2:] for l in doc if l.startswith('C') and ' | sha | ' in l}
def prior(k):
    p,h=ref['C'+str(k)]
    return read(T/p[3:],h)
import difflib
for k,j in [(574,575),(614,615)]:
    lines=prior(j)
    ck('tail',lines[-1],'RESULT: PASS')
    ck('binding',lines[1],'draft sha256 after fill: '+ref['C'+str(k)][1])
    prior(k)
for k in (570,572,576,585,600,602,603):prior(k)
for p,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),
            ('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    read(T/'cl958_reviewer_tools_v6/r3'/p,h)
dist="""def paired_distances(others,pose):
    # Upstream history validation is unchanged. Two valid masks are intersected.
    anchor=[]; history=[]
    for _,track in others:
        need(type(track) is tuple and len(track)==len(pose),'object-grid')
        need(any(p is not None for p in track),'empty-history')
        for t,p in enumerate(track):
            if p is None:continue
            x,y=xy(p)
            ego=pose[t]
            if ego is None:continue
            d=hypot(x-ego[0],y-ego[1])
            history.append(d)
            if t==len(pose)-1:anchor.append(d)
    return min(anchor,default=None),min(history,default=None)

"""
desc="""    ans['distance_definition']={
        'unit':'m','cross_dataset_comparable':False,
        'nearest_last':'object_last_valid_to_fixed_origin' if dev else 'paired_centres_anchor_only',
        'nearest_min':'object_valid_to_fixed_origin' if dev else 'paired_centres_history_including_anchor'}
"""
pairs=[('history28d.py','history_d1.py',[('def measures(c,r,w):',dist+'def measures(c,r,w):'),
    ('    last,closest=distances(w.others,n)','    last,closest=paired_distances(w.others,w.pose) if c.domain=="WOMD" else distances(w.others,n)')]),
    ('summary28d.py','summary_d1.py',[('from history28d import rows,need','from history_d1 import rows,need'),
    ('    near=[r for r in records',desc+'    near=[r for r in records')])]
delta=''
for old,new,edits in pairs:
    a=(O/old).read_text(encoding='utf-8')
    b=a
    for x,y in edits:
        ck('one old site '+old,b.count(x),1)
        b=b.replace(x,y,1)
    rev=b
    for x,y in reversed(edits):
        ck('one inverse '+old,rev.count(y),1)
        rev=rev.replace(y,x,1)
    ck('restored '+old,rev==a,True)
    dest=D/new
    with dest.open('xb') as f:f.write(b.encode())
    ck(new+' roundtrip',dest.read_bytes()==b.encode(),True)
    print('SHA',new,hashlib.sha256(dest.read_bytes()).hexdigest())
    delta+=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=old,tofile=new))
with (R/'distance_d1.diff').open('xb') as f:f.write(delta.encode())
print('SHA records/distance_d1.diff',hashlib.sha256((R/'distance_d1.diff').read_bytes()).hexdigest())
print(delta)
print('RESULT: PASS')
