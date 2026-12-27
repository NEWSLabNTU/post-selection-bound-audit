"""Create documentary pins and a static schema partition, no experiment imports."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from context3 import *
pins=[('seed','input','digest_or_fingerprint','evidence','interpretation')]
def key(s,x,h,n,tag='historical digest, not authority or a current file check'):
    assert re.fullmatch('[0-9a-f]{64}',h),x
    pins.append((s,x,h,n,tag))
for i in range(3):
    s=str(20261006+i)
    for j in (11,12,14):
        n=j+4*i;t=row('A21',n).split()
        assert t[1]==s
        key(s,t[2] if j!=14 else 'handoff',t[-1],'A21 L'+str(n))
    m=json.loads(row('A21',42+i).split(' ',2)[2])['model']
    for field in ('checkpoint_sha256','autobot_sha256','config_fingerprint'):
        key(s,field,m[field],'A21 L'+str(42+i),'semantic model/config pin, verify actual loader and YAML separately')
    key(s,'a1.system',row('A21',34+i).split()[3],'A21 L'+str(34+i))
for n in (23,24,26,27,33,39,40,41):
    r=row('A21',n).split()
    key('common',r[0]+'/'+r[1],r[3 if 'equal' in r else 2],'A21 L'+str(n))
key('common','prelabel.manifest',row('A27',6).split(' MANIFEST ')[1].split()[0],'A27 L6','A31 L251-256. Derive per-system digest from approved manifest in custody only')
for k in ['Q03','Q07','I09','A25','A30','A40','G16','G17','G18','G19','G20','G21']:
    key('code',identify(k).name,sha(identify(k)),k,'source reference, no blanket import of readers')
if (F/'auto/KEYS.tsv').exists():
    assert list(csv.reader(doc('K02'),delimiter='\t'))==[list(r) for r in pins]
else:tab('auto/KEYS.tsv',pins)
decl={}
for i,l in enumerate(doc('I09'),1):
    if 15<=i<=47:
        for f in re.findall("'([a-z0-9_]+[.][a-zA-Z0-9._]+)' *:",l):decl[f]=i
    if 51<=i<=54:
        for f in re.findall("'([a-z0-9_]+)' *:",l):
            for a in ('n6','s'):decl[a+'.'+f]=i
for a in ('m1','m2'):
    for v in ('tau','grid','row'):decl[a+'.ref_n6_'+v]=57
replay={k for k in decl if (k.startswith('cmed.') and not k.endswith('_count')) or
        (k.split('.')[0] in {'s','n6'} and k.split('.')[1] not in ('grid','alpha','row'))}
used={k for k in decl if k.startswith(('m1.','m2.','n6_1se.')) or k in ['pdiff.n_updates','n6.row','n6.grid','n6.tau']}
assert len(replay)==23 and len(used)==17 and len(decl)==56,(len(decl),len(replay),len(used))
f=[('field','I09 definition','verified layout','I09 L112-128','calculation after projection','additional precheck')]
for k,i in decl.items():
    f.append((k,i,'yes','yes' if k in used else '-','inside only' if k in replay else 'exclude', 'finite' if k in ['pdiff.mean','pdiff.sd','s.alpha','n6.alpha'] else 'layout, original rules'))
tab('auto/FIELDS.tsv',f)
p=[('candidate','sha256','function','lines','scope')]
for n in ['runner','transport','fields','policy','pair','observe','bounds','independent']:
    q=F/'auto'/(n+'.py')
    for fn in ast.walk(ast.parse(q.read_text('utf8'))):
        if isinstance(fn,ast.FunctionDef):p.append((q.name,sha(q),fn.name,str(fn.lineno)+'-'+str(fn.end_lineno),'AST only'))
tab('auto/CHECKS.tsv',p)
print('pins',len(pins)-1,'functions',len(p)-1)
