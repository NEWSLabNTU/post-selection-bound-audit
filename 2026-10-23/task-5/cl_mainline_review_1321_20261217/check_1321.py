"""Local independent CL1321 audit. No dataset, model runner or access to remote files.
Only summaries, administrative progress and supplied candidate arithmetic with dummy numbers."""
from pathlib import Path
import json,csv,zipfile,hashlib,re,sys,types,math,ast
from itertools import product
from datetime import datetime,timedelta
T=Path(__file__).resolve().parents[1] if __file__!='<stdin>' else Path.cwd()
J=T/'cl1321_keyan10'
H=T/'cl1321_hp_origin/bytes_delta'
C=J/'candidate'
K=T/'cl1319_keyan10'
F=J/'t1_revision'
def h(b):return hashlib.sha256(b).hexdigest()
def sha(f):return h(f.read_bytes())
def txt(f):return f.read_text(encoding='utf-8-sig')
def lines(f):return txt(f).splitlines()
def check(digest,p):
    assert p.resolve().is_relative_to(T) and sha(p)==digest,p
idx=J/'INDEX_CL1321.tsv'
items=list(csv.DictReader(lines(idx),delimiter='\t'))
assert len(items)==len({x['relative_to_T5'] for x in items})==318
for x in items:
    p=T/x['relative_to_T5']
    check(x['sha256'],p)
    assert p.stat().st_size==int(x['bytes'])
print('index matches',len(items))
Z=J/'CL1321_20261217.zip'
with zipfile.ZipFile(Z) as z:
    assert len(z.namelist())==len(set(z.namelist()))==28
    for a in z.namelist():
        p=J/a
        assert p.resolve().is_relative_to(J) and p.read_bytes()==z.read(a)
    print('zip',len(z.namelist()),sha(Z))
sm=J/'SUMMARY_CL1321_r2.md'
claims={}
for l in lines(sm):
    if re.match(r'^C\d+ \| ',l):
        k,mode,path,hx=l.split(' | ')
        p=T/path[3:]
        check(hx,p)
        claims[int(k[1:])]=p
print('summary',len(claims),sha(sm))
for file,root in [(C/'MANIFEST.sha256',C),(K/'K6_r3.sha256',T)]:
    for l in lines(file):
        hx,path=l.split()
        check(hx,root/path)
    print(file.name,len(lines(file)))
for file in (F/'SOURCES.tsv',C/'wf/LAYOUT21.tsv'):
    entries={}
    for l in lines(file):
        hx,k,path=l.split('\t')
        check(hx,T/path)
        entries[k]=hx
    if file.parent==F:assert entries=={l.split()[1]:l.split()[0] for l in lines(F/'C_T1.sha256')}
    print(file.name,len(entries))
v=json.loads(txt(H/'projection.json'))
def hpresolve(name):
    return next(r/name for r in (H/'guest',H/'T5',T) if (r/name).is_file())
for k,a in v['files'].items():
    check(a['review_only'],hpresolve(k))
    assert a['before']!=a['review_only']
for a in v['modules'].values():check(a['sha256'],hpresolve(a['path']))
for n,i in [('lifetime_decision',8),('bytes_decision',9)]:check(v[n],claims[i])
pin=H/'T5/cl1312_keyan10/hp/pins.tsv'
check(v['pins'],pin)
for l in lines(pin):
    hx,path=l.split('\t')
    check(hx,hpresolve(path))
bundle=hpresolve('cl1312_hp_origin/code_only.zip')
check(v['projected']['BUNDLE'],bundle)
files=hpresolve('cl1312_hp_origin/files.json')
check(v['projected']['MANIFEST'],files)
members=json.loads(txt(files))
with zipfile.ZipFile(bundle) as z:
    assert sorted([*members,'files.json'])==sorted(z.namelist()) and files.read_bytes()==z.read('files.json')
    for k,d in members.items():assert h(z.read(k))==d and (not (H/'guest'/k).exists() or sha(H/'guest'/k)==d)
patch=lines(H/'bytes.patch')
print('HP changed projections',len(v['files']),'text patches',sum(l.startswith('+++ ') for l in patch),'including separate zip',len(members),'modules',len(v['modules']),'PC pins',len(lines(pin)))
print('HP decisions both match',v['state'])
print('HP helper token lengths',[(n,len(re.findall("'([a-f0-9]{55,64})'",l)[0])) for n,l in enumerate(lines(H/'resource_input.py'),1) if re.search("'([a-f0-9]{55,64})'",l)])
print('actual C049',sha(claims[49]))

# Only use the published, pure formula and presentation routines. No launcher or dataset.
mod=types.ModuleType('gain20')
sys.modules[mod.__name__]=mod
exec(txt(claims[56]),mod.__dict__)
t1={}
exec(txt(claims[55]),t1)
seeds=mod.SEEDS
def example(xs):
    rows=[(x,y,x-y) for x,y in xs]
    ave=lambda seq:math.fsum(seq)/len(seq)
    points=list(map(ave,zip(*rows)))
    base=mod.single(rows,[1./len(rows)]*len(rows),points,1e-9)
    v=mod.derive(points[2],base)
    assert v['R']==ave([min(x,x-y) for x,y in xs])
    assert v['net_improve']+v['net_avoid']==points[2]
    return base
base=example([(2.,-3.)])
for a,b in product((-3.,0.,5.),repeat=2): example([(a,b),(-a,-b),(b,a),(b,-a)])
total=0
for line in ['WF36','DenseTNT','NDPNet','ARM','Q6','MTR-F','WF-plan','MTR-plan']:
    three=line in ('ARM','Q6','WF-plan','MTR-plan')
    for pat in product((False,True),repeat=3):
        chosen=tuple(s for s,t in zip(seeds,pat) if t)
        d={s:5. for s in chosen}
        output=t1['layout'](line,chosen,{str(s):base for s in chosen},d,three)
        pool=len(chosen)>=(3 if three else 2)
        assert output['pool_available']==pool
        assert len(output['W2_side_mm'])==len(chosen)+int(pool)
        assert all(r[-3:]==(5.,2.,3.) for r in output['W2_side_mm'])
        assert all(r[-1]==2. for r in output['gain_appendix_mm'])
        missing=t1['layout'](line,chosen,{},d,three)
        assert not missing['pool_available'] and all(r[-3:]==(5.,None,None) for r in missing['W2_side_mm'])
        total+=1
print('dummy signs 9; layout masks',total,'including missing; arithmetic only, no real read')
print('budget seconds',[(t,math.ceil(133.5*t)+7200) for t in (300,1800)], 't ceiling', (48*3600-7200)/133.5)
P=Path(__file__).parent
a=[{k:int(v) for k,v in re.findall(r'(\w+)=(\d+)',row)} for row in lines(P/'OBS_118_PREFIX.txt') if re.match(r'^20261007\.\d/windows ref=',row)]
assert len(a)==2 and all(r['bad']==r['mismatch']==0 for r in a)
def plus(k):return sum(r[k] for r in a)
assert plus('left')+plus('logged')==5858 and plus('actions')+plus('tail')==3299254
print('logged/remaining windows',plus('logged'),plus('left'),'actions',plus('actions'),plus('tail'))
left=[plus('d0left'),plus('d1left')]
stop=[dict((k,int(v)) for k,v in re.findall(r'(\w+)=(\d+)',row)) for row in lines(P/'OBS_118_STOP.txt') if re.match(r'^20261006\.\d/windows ',row)][-2:]
full=[sum(r['disk'+str(j)] for r in stop) for j in range(2)]
assert full==[8948588544,10347745280]
print('D0 D1 tail',left,'08',full,'07 tail total',sum(left),'08 total',sum(full))
df=lines(P/'OBS_118_ARCHIVE.txt')
f=[int(s.split()[1]) for s in df if s.startswith('ext4')]
assert len(f)==2
cold=sum(int(s.split()[0]) for s in df if re.match(r'^\d+\s+cl13',s))
floor=[30*10**9,15*10**9];hold=512000000
print('23:39:01 free',f,'auxiliary per active volume',hold)
print('original D0 deficit 07 only no aux',floor[0]+left[0]-f[0])
print('fixed layout 07+08 incl aux, net', [f[j]-floor[j]-hold-left[j]-full[j] for j in range(2)])
spare=f[1]-floor[1]-hold-sum(left)
print('D1 only, after 07 above floor and auxiliary',spare, 'bytes required before 08 if same free space',sum(full)-spare)
print('D1 3 archive directories upper candidate credit',cold, 'still missing for D1 alone',sum(full)-spare-cold)
print('one temporary nonduplicated D1 tail, slower lane seconds if 76.84 actions/s',math.ceil(max(x['tail'] for x in a)/76.84))
print('orphan bytes confirmed short by',a[0]['nextlength']-7756315,'remainder of record',7756315%5845)
print('All checks passed. No transfer, production, approval or scoring.')
