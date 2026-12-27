"""Local paper check of the submitted synthetic trace. No imports of the subject."""
import sys,ast,hashlib
from pathlib import Path
from fractions import Fraction as F
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
sha=lambda d:hashlib.sha256(d).hexdigest()
file=Path(__file__)
check('before',sha(file.read_bytes()),sys.argv[1])
pins={"C501":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\PLAN_PC27.md","ab26a41c7e57575683a6d872e122ba67f42799292b1f05eb216154edde44ac7a"],"C502":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\CLAIMS_PLAN_PC27.txt","19fdd1ab3b82c5ad4bae6c32914eb0c7f60150ce196adfd2513daba36e34e617"],"C503":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\records\\docs27_PLAN_PC27.txt","a5993ca26201d7d038d8d2dc251cf20565be6a93a70788e972854e8a627f2e44"],"C504":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\held27.py","c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575"],"C505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"C506":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\records\\check27.py","d085a9da84b23f3fbd4bbd3719a7a98a0ecd589aaf4de430a3a50d05a80383b6"],"C507":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\records\\bind27.py","3db47e66ce6ffd3789e6cfa3cf47bb33eee8bd3a13e17b49a8a05e83ce88e5e1"],"C520":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\PLAN_PC27_r2.md","c114ecba2a38a8cb2af856e291ba2fe51132f3b461dda58d41b79afc1b33c347"],"C521":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\CLAIMS_PLAN_PC27_r2.txt","957e9bc490508c51ff50241f1e1d804eabc4ea9e4686a79eb97a9aae9d3de867"],"C522":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\records\\check27.txt","81230991044c6e585e6f44ba280ded055d4ca3e3b509bc358d5c4db2692941dd"],"C216":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"]}
data={}
for k,(path,h) in pins.items():
    v=Path(path).read_bytes()
    check(k,sha(v),h)
    data[k]=v.decode('utf-8-sig')
before,after=[data[k].splitlines() for k in ('C501','C520')]
check('plan length',len(after),len(before))
check('changed rows',[i for i,(x,y) in enumerate(zip(before,after),1) if x!=y],[5,13])
check('header only',after[12],before[12].replace('预期','预期 [C95]'))
check('new digest',data['C521'].splitlines()[1],'draft sha256 after fill: '+pins['C520'][1])
check('gate',data['C521'].splitlines()[-1],'RESULT: PASS')
trace=data['C522'].splitlines()
check('last',trace[-1],'RESULT: PASS')
def comparable(x):
    try:return ast.literal_eval(x.replace('np.float64(0.02)','0.02').replace('np.False_','False').replace('np.True_','True'))
    except (SyntaxError,ValueError):return x
rows=[]
for line in trace:
    if ' observed ' not in line:continue
    key,z=line.split(' observed ',1)
    x,y=z.split(' expected ',1)
    a,b=map(comparable,[x,y])
    rows.append((key,a))
    check('witness '+key,a,b)
check('paired trace rows',len(rows),295)
check('negative trace rows',sum(k.startswith('negative ') for k,a in rows),41)
def observed(k,b):
    check('independent '+k,[a for tag,a in rows if tag==k],[b])
def point(k,f):
    observed(k,round(float(f),12))
# Independent rational calculation on one exact repetition from the pre-pinned example.
test=data['C506']
c,g,s,d,n=ast.literal_eval(test.split('c,g,s,d,nn=[til(z) for z in ',1)[1].split(')]',1)[0]+')')
v=list(map(lambda a:F(str(a)),ast.literal_eval(test.split('v=np.tile(np.array(',1)[1].split('),5)',1)[0])))
allw=set(range(10));own=allw-{9}
G={1,2,6,8};S={0,2,3,5,7}
o=own-G;u=o&S
for j in range(1,4):
    for f in range(5):
        observed('fold '+str((20261005+j,f)),{'n_O':len(o),'n_U':len(u),'sum_C_F0_O_mm':j*sum(c[i] for i in o),'sum_C_F0_U_mm':j*sum(c[i] for i in u)})
# Direct policy totals incl. fallback, use conditions before differencing.
def estim(mask,fn):
    return F(sum(j*fn(i) for j in (1,2,3) for i in mask),3*len(mask))
for name,m in (('all',allw),('own',own)):
    for tag,fn in [('donor',lambda i:s[i]-d[i]),('minus_CG',lambda i:(g[i] if i in G else s[i])-g[i]),
             ('minus_donor_fill',lambda i:0 if i in G else s[i]-d[i]),
             ('minus_N6_fill',lambda i:0 if i in G else s[i]-n[i]),
             ('minus_S',lambda i:(g[i] if i in G else s[i])-s[i]),
             ('same_windows_S_minus_C_F0',lambda i:s[i]-c[i] if i in u else 0)]:
        observed(name+' '+tag+' n',5*len(m))
        point(name+' '+tag+' point',estim(m,fn))
train=sorted([v[i] for i in own]*4)
p=F(len(train)-1)*3/10
cut=(train[int(p)]+train[int(p)+1])/2
check('fixture median of adjacent ranks',p%1,F(1,2))
check('Q30',cut,F(1,50))
for name,z in [('P10',cut),('near_stationary',F(1,20))]:
    low={i for i in allw if v[i]<z}
    fx=lambda i:s[i]-g[i]
    for tag,mask in [('low',low),('rest',allw-low)]:
        for lab,fn in [('C',c.__getitem__),('CG',g.__getitem__),('S',s.__getitem__),('N6',n.__getitem__),('D',fx)]:
            observed(name+tag+lab+' n',5*len(mask))
            point(name+tag+lab+' point',estim(mask,fn))
    point(name+' paired I hand',estim(low,fx)-estim(allw-low,fx))
    point(name+' R point',estim(allw,lambda i:s[i] if i in low else fx(i)))
    point(name+' full',estim(allw,fx))
observed('PRE06 original inputs exercised',False)
check('after',sha(file.read_bytes()),sys.argv[1])
print('PASS recorded comparisons, independent fixture support, points and 15 fold summaries; no real inputs, no redraw or subject execution')
