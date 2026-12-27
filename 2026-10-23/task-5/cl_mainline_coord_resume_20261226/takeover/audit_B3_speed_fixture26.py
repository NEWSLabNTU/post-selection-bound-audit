"""Independent review of recorded synthetic cases. No source execution or real data.
Reference: synthetic plan at PC, fixed input constants from fixture.py. Exact fractions.
Pre-run acceptance: all declared file digests must equal source and both receipts pass.
Compare 4x18 point + five draws, 4x16x2 A95 bounds. Absolute comparison 1e-12 on small fixtures only.
Single-field negative: changing the id of the original draw would break paired H or support.
Do not interpret these tolerances and examples as real-data criteria."""
from pathlib import Path
import ast,re,hashlib
from fractions import Fraction as Q
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def sha(x): return hashlib.sha256(x).hexdigest()
files={"C01":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\B3_SPEED_SYNTH_20261226.md","eea60336b12cf83298b68b45cbbfd5301a5810e0425685f84f7f1667842c363e"],"C02":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\CLAIMS_B3_SPEED_SYNTH_20261226.txt","4309dd509816359dba5ef17078b5814215fe2ee4b417b986f8bdc582120980c3"],"C03":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\PLAN_B3_SPEED_SYNTH_20261226.md","95fbc772c0bde607a65daf09e6baad4234594edcf2e1a07f65a90878e51276e5"],"C04":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\CLAIMS_PLAN_B3_SPEED_SYNTH_20261226.txt","647e05de583d76b97b0ec0fb606b6c6c98c22202f09b354cdcb04b3412f31f8f"],"C05":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\speed_arrays.py","1ab0e8c5a60a63f3afd7553b4b9ed599f5d7bc71ac3c63ea2155543b2a591686"],"C06":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\fixture.py","0eb8ab82ed7d3c92f068f9443b35d94d0815fbe289aa806de4acd055f91ed3f2"],"C07":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\check_speed.py","43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0"],"C08":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\records\\check_speed01.txt","cd8e6b700b65a1a7b029504888806cf798590a57dc702d7b2aec98dd74fe41b5"],"C09":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\records\\excerpt01.txt","2be1689a04a4d1cbe16817b3dcfafcba8e2f676307d4822ae040bbf64a71ac78"],"C10":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\records\\viewdiag01.txt","6742e2e52d5db796fdfd153e7bdefe23f570b0eb2beaf9342011c32d30381de9"],"C11":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\repair01\\reason.diff","37d86a4489e6a1271cc9ffb2ea47444bcf8410595e5c513c427a6b24260a0768"],"C12":["cl1329_keyan11\\b2_1226\\pc_b3_speed_synth_1226_01\\records\\excerpt02.txt","330737f7b382324c541b851a8a80a4098c318afa285363c664127bfd83c8f8b7"]}
pin=[
'eea60336b12cf83298b68b45cbbfd5301a5810e0425685f84f7f1667842c363e',
'4309dd509816359dba5ef17078b5814215fe2ee4b417b986f8bdc582120980c3',
'95fbc772c0bde607a65daf09e6baad4234594edcf2e1a07f65a90878e51276e5',
'647e05de583d76b97b0ec0fb606b6c6c98c22202f09b354cdcb04b3412f31f8f',
'1ab0e8c5a60a63f3afd7553b4b9ed599f5d7bc71ac3c63ea2155543b2a591686',
'0eb8ab82ed7d3c92f068f9443b35d94d0815fbe289aa806de4acd055f91ed3f2',
'43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0',
'cd8e6b700b65a1a7b029504888806cf798590a57dc702d7b2aec98dd74fe41b5']
blobs={}
for k,(file,h) in files.items():
    i=int(k[1:])
    b=Path(file).read_bytes()
    eq(file,sha(b),pin[i-1] if i<=8 else h)
    blobs[i]=b
seen={}
for i,n in ((2,44),(4,37)):
    lines=blobs[i].decode('utf8').splitlines()
    eq('gate and flags',lines[-2:],['flags: 0','RESULT: PASS'])
    eq('filled sha','draft sha256 after fill: '+sha(blobs[i-1]) in lines,True)
    rows=[re.fullmatch(r'C\d+ sha (.+) expected ([\da-f]{64}) \| observed ([\da-f]{64}) \| MATCH',ln) for ln in lines]
    rows=[m for m in rows if m]
    eq('pins',len(rows),n)
    for m in rows:
        path,h,o=m.groups()
        p=Path(path).resolve()
        p.relative_to(Path.cwd().resolve())
        if p.suffix.lower() not in ('.py','.md','.txt','.diff','.ps1'):raise ValueError('unexpected reference type')
        if p not in seen: seen[p]=sha(p.read_bytes())
        eq(str(p.name),(h,o),(seen[p],seen[p]))
print('unique references',len(seen))
raw=blobs[8].decode('utf8').splitlines()
eq('original final','FINAL PASS 276 observations. Synthetic inputs only.' in raw,True)
eq('runner exit',raw[-1],'exit observed 0 expected 0')
def quant(x,p):
    y=sorted(x)
    h=p*(len(y)-1)
    t=int(h)
    return y[t] if t==h else y[t]+(h-t)*(y[t+1]-y[t])
def mean(x):
    x=list(x)
    return Q(sum(x),len(x))
# No import, parse constants only. Three equal seed perturbations cancel for every arm.
a=ast.parse(blobs[6].decode('utf8'))
def value(k):
    return next(t.value for t in a.body if isinstance(t,ast.Assign) and t.targets[0].id==k)
speeds=[Q(str(x)) for x in ast.literal_eval(value('SPEED'))]
fold=ast.literal_eval(value('FOLD'))
unav=ast.literal_eval(value('UNAVAILABLE'))
draws=ast.literal_eval(value('DRAWS'))
x={e.arg:ast.literal_eval(e.value) for e in value('AVG').keywords}
eq('arms',sorted(x),['C','CG','N6','S'])
ids=tuple(range(10))
eq('draw count',len(draws),5)
def points(low,sample):
    l=[i for i in sample if i in low]
    u=[i for i in sample if i not in low]
    r={'n0':len(l),'n1':len(u)}
    for name,arr in x.items():
        for j,ss in enumerate((l,u)):
            r[name+str(j)]=mean(arr[i] for i in ss)
    dif=lambda i:x['S'][i]-x['CG'][i]
    r['D0']=mean(map(dif,l))
    r['D1']=mean(map(dif,u))
    r['H']=r['D0']-r['D1']
    r['all']=mean(map(dif,sample))
    for j,ss in enumerate((l,u)):
        r['contrib'+str(j)]=Q(sum(map(dif,ss)),len(sample))
    for arm in ('CG','C'):
        r['R_'+arm]=mean(x['S'][i]-(x[arm][i] if i in u else 0) for i in sample)
    return r
def match(k,vals):
    v=[ast.literal_eval(a.split(' observed ',1)[1].split(' expected ',1)[0]) for a in raw if a.startswith(k+' observed ')]
    ref=list(map(float,vals))
    print(k,'observed',v,'expected',ref)
    if len(v)!=1 or len(v[0])!=len(ref) or not all(abs(i-j)<=1e-12 for i,j in zip(v[0],ref)): raise ValueError(k)
    return len(ref)
nc=nb=0
for model in ('AutoBot','NDPNet'):
    for name in ('P10','fixed'):
        if name=='P10':
            low={i for i in ids if speeds[i]<quant([speeds[j] for j in ids if fold[j]!=fold[i] and j not in unav[model]],Q(3,10))}
        else: low={i for i in ids if speeds[i]<Q(1,20)}
        rows=[points(low,ss) for ss in (ids,)+draws]
        print('GROUP',model,name,sorted(low),str(rows[0]['H']))
        for col in rows[0]:
            key=model+' '+name+' '
            values=[z[col] for z in rows]
            nc+=match(key+col,values)
            if col not in ('n0','n1'):
                nb+=match(key+'A95 '+col,[quant(values[1:],Q(v,40)) for v in (1,39)])
eq('recorded point and draws',nc,432)
eq('recorded interval ends',nb,128)
print('Synthetic rows only. No inference on missing real eligibility, independent W2, draw identities, labels or thresholds.')
