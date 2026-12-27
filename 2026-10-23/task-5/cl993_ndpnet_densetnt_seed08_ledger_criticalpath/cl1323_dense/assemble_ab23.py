"""Static assembly. Reads only bound PC sources. No import or execution of the package."""
from pathlib import Path
import json,hashlib,difflib
D=Path(__file__).resolve().parent
T=D.parents[1]
B=T/'cl1322_keyan10/b3'
O=D/'b3'
old='f36d6200672dea6c369fcc493baed503be8736dc4339086b93d833029c8944d6'
inp='8c50af56bb7b4ef90b0685140c86e40b7310dc59d1be979d75a4ebdbfe2d7a99'
site='b189fa7e1eebf823dcaebbf2d8f920cc4d936ac75a0f888b361cb4cf81528e86'
def sha(b):return hashlib.sha256(b).hexdigest()
def take(p,h):
    b=p.read_bytes()
    if sha(b)!=h:raise ValueError(p)
    return b
def single(x,a,b):
    if x.count(a)!=1:raise ValueError(a)
    return x.replace(a,b)
def write(name,b):
    p=O/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(b)
    return sha(b)
diff=[]
def emit(n,x,y):
    diff.extend(difflib.unified_diff(x.splitlines(True),y.splitlines(True),'base/'+n,n))
    return write(n,y.encode())
pins={}
for line in take(B/'r2/AB.sha256',old).decode().splitlines():
    h,n=line.split('  ')
    src=B/'r2/AB'/n
    if not src.is_file():
        src=B/Path(n).name if n.endswith('22.py') else B.parent/'plan07.py' if n=='bridge/plan07.py' else D.parent/'cl1318_dense/AB'/n
    orig=take(src,h)
    x=orig.decode()
    if n=='bridge/anchors22.py':
        x=single(x,'need(seven[\'manifest\']==eight[\'manifest\']==MANIFEST)',"""from .origin23 import profile
    need(seven['manifest']==MANIFEST and six['storage']==seven['storage']=='local')
    profile(eight)""")
        x=single(x,"else:need(history==e['previous']==t['previous'])","""else:
            from .origin23 import profile, REVIEW
            name=profile(e)
            need(history==e['previous']==t['previous'] and t['review']==REVIEW)
            need(t['split'] is (name=='split') and t.get('storage','local')==e['storage'])
            if e['storage']=='full60':
                need(t['entries'] and len(t['entries'])==5858 and t['weight08']==WEIGHTS[s])""")
        x=single(x,'    return LocalSource(cap,',"""    if s==SEEDS[2] and anchor['lineage']['seeds'][str(s)]['storage']=='full60':
        from .origin23 import ArchiveSource
        need(ticket['entries']==list(map(list,entries)) and not ticket['split'])
        return ArchiveSource(cap,s,pipe,expected,anchor,raw,old,entries,prefix_raw,receipts)
    return LocalSource(cap,""")
    if n=='bridge/source22.py':
        x=single(x,"    need(proof_hash(c)==e['close_hash'])","""    need(proof_hash(c)==e['close_hash'])
    if s==SEEDS[2]:
        from .origin23 import profile
        profile(e)
        need(c.get('storage','local')==e['storage'] and c.get('catalogue')==e['relay']['catalogue'])""")
    if n=='bridge/lineage22.py':
        x=single(x,'Local 08 only.','Disk=1 for sealed 08 is the original staging identity, never a live file route.')
        x=single(x,"    need(a['storage']=='local' and proof_hash(close)==a['close_hash'])","""    need(proof_hash(close)==a['close_hash'])
    if pos==2:
        from .origin23 import profile
        profile(a)
        need(a['storage']==close.get('storage','local'))
        need(a['relay']['catalogue']==close.get('catalogue'))
    else:need(a['storage']=='local')""")
        x=single(x,"        need(rc['assignment']==assignment)","""        if a['storage']=='full60':need(pos==2 and disk==1 and run==RUN[2])
        need(rc['assignment']==assignment)""")
    if n=='bridge/open22.py':
        x=single(x,"    i=SEEDS.index(s)","""    i=SEEDS.index(s)
    if i==0:
        from .origin23 import admin
        admin(line)""")
    if n=='bridge/admission.py':
        x=single(x,"PINS={'linked':MANIFEST,","""from .origin23 import KIT,REVIEW,PROFILES
PINS={'kit23':KIT,'review23':REVIEW,'sealed23':PROFILES['sealed'],'compact23':PROFILES['compact'],'linked':MANIFEST,""")
    pins[n]=write('AB/'+n,orig) if x==orig.decode() else emit('AB/'+n,orig.decode(),x)
if len(pins)!=33:raise ValueError('baseline')
pins['bridge/origin23.py']=emit('AB/bridge/origin23.py','',(D/'origin23.py').read_text(encoding='utf8'))
new=write('AB.sha256',''.join(h+'  '+n+'\n' for n,h in pins.items()).encode())
base=take(B/'r3/AB_inputs22.py',inp).decode()
x=single(single(base,old,new),'len(files)==33','len(files)==34')
ip=emit('AB_inputs22.py',base,x)
base=take(B/'r3/site22.py',site).decode()
sp=emit('site22.py',base,single(base,inp,ip))
delta=write('changes.diff',''.join(diff).encode())
print(write('REVIEW_INPUTS.json',json.dumps(dict(status='PC static candidate, no release',base=[old,inp,site],
    pins={'AB.sha256':new,'site22.py':sp,'AB_inputs22.py':ip,'changes.diff':delta,
          'AB/bridge/origin23.py':pins['bridge/origin23.py'],'../assemble_ab23.py':sha(Path(__file__).read_bytes())},
    prior='Only 06 is the failed-outer cohort. 07 remains mixed-origin linked22. For 08 bind relay from actual evidence, before computing routing and the common B1_closes hash.',
    relay='Exactly kit, review, branch, accepted07, choice, issue.intent, accepted08, catalogue. Event fields are original raw SHA-256 under CL1323_dense_07_08/evidence, not ticket JSON. Branch whole/split => storage local, catalogue null. sealed/compact => storage full60, catalogue = hash from actual close. No key or private path in grant.',
    route='Original route list including staging disk 1 and digests for sealed windows. The signed lineage including relay, manifest and catalogue distinguishes immutable storage. Recompute both endpoint pins and the external call bindings. No previous plan/offer valid.',
    stream='Only the registered source launch consumes the real B3 grant and export claim. Then 118 original keeper22.b3_once exclusively marks b3.once. No extra traversal. EOF, per-window digest, physical IDs, full digest and actual producer completion precede R9 footer. No local fallback, thread failure stops acceptance.',
    pending='Require real 07 and 08 receipts, approved original authorities including fresh source and review, both site and timing proofs covering decryption if used, offer, prebinding, locks and untouched original release conditions. No issue.'
    ),indent=2).encode()+b'\n'))
