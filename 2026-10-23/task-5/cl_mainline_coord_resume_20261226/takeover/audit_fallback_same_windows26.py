"""Review local papers, receipts and the generated PC worksheet. Never resolve a worksheet input."""
import hashlib,ast,collections,json
from pathlib import Path
D=Path(r"cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226")
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def file(k,path,h):
    b=Path(path).read_bytes()
    eq(k,hashlib.sha256(b).hexdigest(),h)
    return b
def report(n,m,r,total):
    p=D/(n+'.md')
    c=file('receipt',D/('CLAIMS_'+n+'.txt'),r).decode('utf-8-sig').rstrip().splitlines()
    eq('tail',c[-1],'RESULT: PASS')
    eq('text binding',c[1],'draft sha256 after fill: '+m)
    t=file(n,p,m).decode('utf-8-sig').rstrip().splitlines()
    pins={}
    for line in t:
        if ' | sha | ' not in line:continue
        k,ty,f,h=line.split(' | ')
        eq('local',f.startswith('T5\\') and '..' not in Path(f).parts,True)
        file(k,f[3:],h)
        eq(k+' reference',sum(l.startswith(k+' sha ') and l.endswith('expected '+h+' | observed '+h+' | MATCH') for l in c),1)
        pins[k]=(f[3:],h)
    eq(n+' files',len(pins),total)
    return pins
a=report('PLAN_ONE_SAME_WINDOW_PC_20261226','edec32489f5df675bc0174cc08dd9225e0393ffe6c21913126f64b46bd6d290b','4e51fbaf740bcf80cea5ee68763da9f7c89bb033de2e65db779810c9f5be89af',45)
hand=report('HANDOFF_ONE_SAME_WINDOW_PC_20261226','28f0bcfc7c8ba31ceecdbbcab6499c550d75cd240241a69d0808cfe25c530942','05025833710be1bc98a5f4133234fb22537316939204cfd10d129696ede1316f',50)
eq('complete subset',all(hand[k]==v for k,v in a.items()),True)
for k in ('C158','C159','C160'):
    eq('handoff '+k,Path(hand[k][0]).read_text(encoding='utf-8-sig').rstrip().splitlines()[-1],'exit observed 0 expected 0')
def readout(p):
    return Path(p).read_text(encoding='utf8').splitlines()
def lines(k):return readout(a[k][0])
for k in ('C143','C145','C149','C152'):
    eq(k+' exit',[v for v in lines(k) if v][-1],'exit observed 0 expected 0')
for k,sha in [('C150','64de0bfdc30cb8346c9db0441c300af57e894823ec6bcb452016ca837f9b7219'),('C146','f7d0deec5116e34857fcd389bd06590361eca25e35983921589d3a273efb1497'),('C147','c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976')]:
    eq('reviewed '+k,a[k][1],sha)
import difflib
diff=lines('C149')
for u,v in [('C41','C146'),('C103','C147')]:
    z=list(difflib.unified_diff(lines(u),lines(v),a[u][0],a[v][0],lineterm=''))
    i=diff.index(z[0])
    eq(u+v+' unified exact',diff[i:i+len(z)]==z,True)
script=Path(a['C150'][0]).read_text(encoding='utf8')
syn=file('new toy',D/'records/synthetic_same01.txt','67c476184cd656a5199ac233ae51edf3c8f8d87781585033baff75d35860472c').decode('utf-8-sig').rstrip().splitlines()
eq('toy exit',syn[-1],'exit observed 0 expected 0')
eq('fixture pins',[(l.split()[0],l.split()[2]) for l in (syn[0],syn[-2])],[('pre',a['C150'][1]),('post',a['C150'][1])])
obs={}
for l in syn[17:83]:
    key,r=l.split(' observed ',1)
    val,target=r.split(' expected ',1)
    obs[key]=val
    if key in ('explicit fixture one copy','proxy excludes true opening of zero'):eq(key,ast.literal_eval(val),ast.literal_eval(target))
    else: eq(key,val,target)
eq('observations from module binding to delivery',len(obs),66)
internal={'CG slot for C '+m:'same-arm' for m in ['NDPNet','DenseTNT','AutoBot','Wayformer']}
internal.update({'gate '+str(k):'same-gate' for k in range(2)})
internal.update({'altered output '+str(k):'same-value' for k in range(3)})
internal.update({'MTR roster mutation':'mtr-binding','MTR missing C':'same-column'})
comparator={'hit divisor':'point','wrong own divisor':'point','fixed own draw denominator':'draw-mean','wrong legacy width':'width','restricted table in ordinary lane':'route'}
for kind,checks in [('implementation',internal),('test comparator',comparator)]:
    eq(kind,{k:obs[k] for k in checks},checks)
eq('planned negatives',(len(internal),len(comparator)),(11,5))
from fractions import Fraction as Q

import ast
# Read only assignment literals of the fixed synthetic example. Do not import or run it.
ns={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(script).body if isinstance(n,ast.Assign)
    and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('a','h','can','b','plain','s','blocks','want')}
eq('fixed inputs',len(ns),8)
# Select a strategy at each gate, then contrast its total. No multiplication of gain by a nonzero flag.
def pay(seed,j):
    start=ns['b'][j]
    left=right=start
    if not ns['a'][seed][j] and ns['h'][seed][j]:
        left+=ns['s'][seed][j]
        right+=ns['plain'][seed][j]
    return left-right
v=[[pay(i,j) for j in range(4)] for i in range(3)]
eq('per seed x window',v,ns['want'])
eq('observed seed x window',ast.literal_eval(obs['explicit fixture one copy']),v)
eq('idle S when C nonzero',(ns['h'][0][1],ns['plain'][0][1]!=0,v[0][1]),(0,True,0))
eq('active S at zero',(ns['h'][1][1],ns['s'][1][1],v[1][1]),(1,0,-3))
eq('CG active at zero',(ns['a'][1][0],ns['s'][1][0],v[1][0]),(1,4,0))
q=[Q(sum(col),3) for col in zip(*v)]
eq('after seed mean',ast.literal_eval(obs['paired sequence']),q)
def avg(indices,only):
    z=[q[i] for i in indices if not only or ns['can'][i]]
    return sum(z)/len(z) if z else None
def quant(x,num):
    z=sorted(x)
    r=Q((len(z)-1)*num,40)
    j=int(r)
    return z[j]+(r-j)*(z[min(len(z)-1,j+1)]-z[j])
for k,only,pt,interval in [('all',False,Q(1,4),[Q(-1,2),Q(3,4)]),('own',True,Q(1,3),[-1,1])]:
    five=[avg(ix,only) for ix in ns['blocks']]
    eq(k+' five draws',ast.literal_eval(obs['five draws '+k]),list(map(float,five)))
    eq(k+' point',avg(range(4),only),pt)
    eq('MTR '+k+' point',float(obs['MTR '+k]),float(pt))
    fortyone=five*8+five[-1:]
    eq(k+' paired quantiles',[quant(fortyone,i) for i in [1,39]],interval)
    for m in ['AutoBot','NDPNet','Wayformer','DenseTNT']:
        eq(k+' check '+m,obs[k+' '+m],'True')
    print('toy',k,'n',sum(ns['can']) if only else 4,'point',pt,'ends',interval)
eq('empty draw',avg([3]*4,True),None)
eq('empty draw rule',obs['MTR empty resample keeps point only'],'None')
eq('WF disclosed proxy loses zero opener',ast.literal_eval(obs['proxy excludes true opening of zero']),
    [v[1][j] if ns['s'][1][j] else 0 for j in range(4)])
eq('subtract stored binary64 increments',float(obs['binary64 operation order']),float(Q(.3)-10)-float(Q(.1)-10))
eq('do not substitute total subtraction',float(obs['binary64 operation order'])==float(Q(.3)-Q(.1)),False)

import numpy as np
print('NumPy',np.__version__,'synthetic 4-window indices only. PCG64(20261115)')
m=np.random.Generator(np.random.PCG64(20261115)).integers(0,4,size=80000).reshape((20000,4))
draws=[avg(list(map(int,idx)),False) for idx in m]
eq('MTR all fixture 20k paired quantiles',list(map(float,[quant(draws,i) for i in [1,39]])),ast.literal_eval(obs['MTR all paired band']))
eq('MTR any own unsupported',bool((m==3).all(axis=1).any()),True)
for k in ['original columns','old bytes','one matrix and original width','C selection']:
    eq(k,[obs[k+' '+name] for name in ('NDPNet','DenseTNT','AutoBot','Wayformer')],['True']*4)
eq('prior MTR',obs['MTR unchanged'],'True')
# Current batch's admin only. No source data, no model files and no live contact.
admin={"C141":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12728_10.4.42.241\\stdout.txt","475cb7e43038af3c95b3d3d81de790bf363d50642bafdc8d2bc108b63f3b984b"],"C142":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12728_10.4.42.241\\meta.json","38c29f8772dfddc7cec4955a14eab677e66d9e89ed9cd38ea61c3526854c418c"],"C143":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12729_10.4.42.241\\stdout.txt","554d73926d10fe77cda5b9d4acc7af250461ee2a4ff953a892359b85125d1590"],"C144":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12729_10.4.42.241\\meta.json","5c878cb6f2dec4d80990b2d959759c814ca27665e7920ee3a1a07c7cc2da7a88"],"C145":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12730_10.4.42.241\\stdout.txt","4cb51898c5c4d5f1c49c2c6e83e34aa06d87760e2725c6f13636d9fabae6ec86"],"C146":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12730_10.4.42.241\\meta.json","98806a50122a9127fad42cd8f87cd837f9be85fdcaef9ec9ac383536d5918fdd"]}
for n in (12728,12729,12730):
    i=(n-12728)*2+141
    j='C'+str(i)
    out=file(j,*admin[j]).decode('utf8').splitlines()
    meta=json.loads(file(n,*admin['C'+str(i+1)]))
    eq('admin',(meta['n'],meta['host'],meta['rc'],meta['stdout_sha256'],meta['stderr_sha256']),(n,'10.4.42.241',0,admin[j][1],hashlib.sha256(b'').hexdigest()))
    if n==12728:
        transition=[l for l in out if l.startswith(('step 20261007_01 ended','step 20261008_01 started'))]
        eq('adjacent steps',len(transition),2)
        eq('immediate succession',transition[0].split()[3],transition[1].split()[3].rstrip(','))
        eq('accepted observations',sum('the next seed may start' in x for x in out),2)
    if n==12729:
        eq('08 active time vs transition',out[1].split()[:2],['20261008',transition[0].split()[3]])
    if n==12730:
        a7=json.loads(out[1])
        eq('07 close',[a7[k] for k in ['seed','at','exit_rc','opened','read_again','points']],['20261007',transition[0].split()[3],0,True,0,[True]*4])
print('CLOSE 45/50 SHA, 66 observations, PC-only numerical audit, admin 12728-30 only')
