from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "734": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28f.json",
    "947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b"
  ],
  "740": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
    "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
  ],
  "741": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
    "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
  ],
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "795": [
    "cl1329_keyan11\\four_tables_28f\\extensions.py",
    "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
  ],
  "796": [
    "cl1329_keyan11\\four_tables_28f\\more_hand.py",
    "827e6e7e59a02d1f651ddd47040da8762d7e4757ed0b1c1ab6d3051f69f284e7"
  ],
  "797": [
    "cl1329_keyan11\\four_tables_28f\\check_more.py",
    "8dd5063f6393b44867818031d28ef282fd7b23ecd731e78afd4132f39b8b94b6"
  ],
  "798": [
    "cl1329_keyan11\\four_tables_28f\\PLAN_MORE_28F.md",
    "2504c876fe8f8da95c9bd834f568fc3c74f3152bac3c21eb7d61f020262d4f97"
  ],
  "799": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_PLAN_MORE_28F.txt",
    "490ea49077af14629138eae5b98e36710ca227dbc4abc2d85e83d3ccd95ac0b7"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


# Tier 1 PC-only reviewer supplement. No original trial or acceptance script executed.
# C734, C740 fixed target composition with middle band, paired three-model draws.
# A passing input has noncoincident strata. A model contrast scales the base vector by 1,2,3.
# Simple base point is 1.5 with deciles, -0.5 with physical speed. Second contrast adds
# 3 to the high band; sign screen must give False then True. Compare six estimates and
# their pooled values to an independent fixed-weight oracle at 1e-9. Wrongly updating
# frequencies on resampling or interchanging the partitions must give different answers.
import types
from fractions import Fraction as F
import numpy as np
pair(740)
pair(798)
print('numpy',np.__version__)
for i,name in [(759,'table2'),(795,'extensions')]:
    check('fresh '+name,name in sys.modules,False)
    m=types.ModuleType(name)
    sys.modules[name]=m
    exec(compile(v[i],pins[str(i)][0],'exec'),m.__dict__)
keys=['AutoBot','NDPNet','Wayformer']
contrasts=['S-CG(F0)','S-N6']
idx=list(range(8))
n=[32,44,45,64,65,66,67,68]
ten=[0,9,0,0,0,0,9,9]
three=[0,2,2,2,0,2,0,2]
base=[0,4,21,-16,8,4,-4,0]
seq=[idx,[0,1,4,3,4,5,6,7],[0,1,7,3,4,5,6,7]]
xx=[[r*base[i]+(3 if i>=4 and j==1 else 0) for r in (1,2,3) for j in range(2)] for i in idx]
def one(a,d,reweight=False):
    total=F(0)
    for lev in sorted(set(a)):
        grp=[i for i in d if a[i]==lev]
        def wavg(t):return F(sum(base[i] for i in t),len(t))
        total+=F(len(grp) if reweight else a.count(lev),8)*(wavg([i for i in grp if i>=4])-wavg([i for i in grp if i<2]))
    return total
def triple(q):
    lo,mid,hi=sorted(q)
    return [float(q[0]),float((19*lo+mid)/20),float((19*hi+mid)/20)]
panels=[]
for w,a,expected in ((10,ten,F(3,2)),(3,three,F(-1,2))):
    u=m.evaluate(np.ones(8,dtype=bool),np.array(n),np.array(a),w,np.array(seq),np.array(xx,dtype=float))
    panels.append(u)
    q=[one(a,d) for d in seq]
    check('fixed point '+str(w),q[0],expected)
    check('reject varying weights '+str(w),triple(q)!=triple([one(a,d,True) for d in seq]),True)
    for b,scale in enumerate([1,2,3,2]):
        block=u['equal'] if b==3 else u['by_model'][keys[b]]
        for j,name in enumerate(contrasts):
            actual=block[name]
            want=triple([i*scale+3*j for i in q])
            values=[actual['point']]+actual['A95']
            print(w,b,name,'observed',values,'expected',want)
            check('fixed mean and limits',bool(max(abs(x-y) for x,y in zip(values,want))<=1e-9),True)
check('sign screen',m.interpretation(*panels),{contrasts[0]:False,contrasts[1]:True})
check('reject swapped axes',panels[0]['equal'][contrasts[0]]['point']!=panels[1]['equal'][contrasts[0]]['point'],True)
check("post",sha(script.read_bytes()),sys.argv[1])
