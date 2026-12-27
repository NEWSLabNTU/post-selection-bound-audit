"""python -I -B cl_mainline_next_keyan11_active_20261218/verify_active.py
Approved aggregates, original source bytes and deterministic counterexamples only.
No originals containing observations, SSH, model, fitted reader or label access.
"""
from pathlib import Path
from hashlib import sha256
from math import fsum
import json,sys,csv,io,zipfile,itertools
root=Path(__file__).resolve().parents[1]
def data(p):
    b=(root/p).read_bytes()
    print(p,sha256(b).hexdigest())
    return b
def txt(p):return data(p).decode('utf-8-sig')
def show(*a):return ' '.join(f'{x:.9f}' for x in a)
def check(a,b):assert abs(a-b)<1e-9,(a,b)
def avg(a):return fsum(a)/len(a)
print('Python',sys.version.split()[0],'stdlib. No random sampling. Time and gains are separate.')
ab=json.loads(txt('cl1323_arm241/RECEIPT_9679.json'))
wf=json.loads(txt('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
dis=list(csv.reader(io.StringIO(txt('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')),delimiter='\t'))
print('WOMD. AutoBot seed, W2, DA, Doff, b, T_lo, T_hi, b_active flips at T, b_active lo and hi, Gact_lo, G, active_rate')
a1=[]
for i,(left,right) in enumerate(zip(ab['W2_side_mm'],ab['gain_appendix_mm'])):
    assert left[:3]==right[:3]
    w,a,b=left[3:];hs,hn,p,q,cp,cb,r=right[3:]
    check(p-cp,a);check(q-cb,b);check(hn-hs,b);check(w-hn,r)
    key=str(left[1][0]) if i<3 else 'pool'
    u,=[v for v in dis if v[:3]==['WOMD',key,'S-N6']]
    da=float(u[9]);off=w-da
    lo=abs(off);hi=min(2*cp+off,2*q-off)
    if i<3:
        rate=int(u[4])/5858;a1.append([lo,hi,rate,da,w])
    else:
        lo,hi,rate,da0,w0=map(avg,zip(*a1));check(da0,da);check(w0,w)
    threshold=2*b-off
    g=p+q+cp+cb
    assert abs(off)<=lo+1e-9 and hi>=lo-1e-9
    print(key,show(w,da,off,b,lo,hi,threshold,(threshold-hi)*.5,(threshold-lo)*.5,g-hi,g,rate))
print('Wayformer seed, n_on, n_skip_nonempty, P, Q, gross, active share among nonempty, gross fraction min, on mean lo, skip mean hi, ratio floor')
cnt=[]
for i,(left,right) in enumerate(zip(wf['W2_side_mm'],wf['gain_appendix_mm'])):
    assert left[:3]==right[:3]
    w,a,b=left[3:];hs,hn,p,q,cp,cb,r=right[3:]
    check(p-cp,a);check(q-cb,b);check(hn-hs,b);check(w-hn,r)
    if i<3:
        sid,(empty,skip,on)=wf['support'][i]
        assert empty==2611 and empty+skip+on==5858 and left[1]==[sid]
        cnt.append([on,skip,p,cb,q+cp])
    else:
        sid='mean'
        on,skip,meanp,meancb,rest=map(avg,zip(*cnt))
        check(p,meanp);check(cb,meancb);check(q+cp,rest)
    g=p+cb+q+cp
    ma=(p+cb)*5858/on
    ub=(g-p-cb)*5858/skip
    print(sid,show(on,skip,p,cb,g,on/(on+skip),(p+cb)/g,ma,ub,ma/ub))
# All claims below use paired outcomes per seed and a single S indicator.
for x,y in itertools.product((-3,-1,0,1,4),repeat=2):
    for A in ([0,1] if x==0 else [1]):
        d=x-y
        b=max(0,-y)-max(0,-x)
        a=max(0,x)-max(0,y)
        q=max(0,b)
        p=max(0,a)
        off=(1-A)*d;t=(1-A)*abs(d)
        check(A*b,b-(t+off)/2);check(A*a,a+(t-off)/2)
        check(A*(x-max(0,y)),x-max(0,y)+(t-off)/2)
        check(x-A*d,A*y)
        assert (p+q-b)<=A*abs(d) and abs(off)<=t<=min(2*(p-a)+off,2*q-off)
print('Verified all sign patterns and ties on a 5 by 5 grid including S off.')
# Same sign information, common reported summaries, same positive-valued C losses (10 mm).
X=[6,-3,-1,1,0,0];A=[1,1,1,1,0,0]
same=[]
for Y in ([-1,3,5,-5,2,-2],[-1,3,2,-2,5,-5]):
    assert all(bool(x)==bool(on) and y!=0 and min(10-x,10-y)>0 for x,y,on in zip(X,Y,A))
    z=list(zip(X,Y,A))
    val=lambda f:avg([f(*v) for v in z])
    cp=lambda t:max(0,t)
    cm=lambda t:max(0,-t)
    w1=avg(X);w4=avg(Y);w2=w1-w4
    da=val(lambda x,y,on:on*(x-y))
    hs=avg(list(map(cm,X)));hn=avg(list(map(cm,Y)))
    p=val(lambda x,y,on:cp(cp(x)-cp(y)))
    q=val(lambda x,y,on:cp(cm(y)-cm(x)))
    g=val(lambda x,y,on:abs(x-y))
    ra=val(lambda x,y,on:on*(x-max(0,y)))
    ba=val(lambda x,y,on:on*(cm(y)-cm(x)))
    t=val(lambda x,y,on:(1-on)*abs(x-y))
    off=w2-da
    check(ba,hn-hs-(t+off)/2);check(ra,w2-hn+(t-off)/2)
    same.append((w1,w4,w2,da,hs,hn,p,q,g,sorted(Y)))
    print('toy Y',Y,'W1 W4 W2 DA hS hN p q G T_off b_A R_A',show(*same[-1][:-1],t,ba,ra))
assert same[0]==same[1]
# T_off does not recover N-on overlap, action identity, or which windows matter.
print('Both toys have S-active exactly when X!=0. Y never zero. Same A and marginal values, opposite signs for active avoidance.')
arm='cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/arms.py'
manifest='cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json'
code=data(arm); m=txt(manifest)
assert '"womdr/arms.py": "'+sha256(code).hexdigest()+'"' in m
print('S_F0_action_row producer digest matched the issued manifest.')
with zipfile.ZipFile(io.BytesIO(data('cl1312_hp_origin/code_only.zip'))) as z:
    s=z.read('actions.py')
    print('Source clue only. Recheck effective Q6 binding, not a deployment assertion.',sha256(s).hexdigest())
    print('actions.py 211',s.decode().splitlines()[210].strip())
print('Point-value boundaries only, not tests, mm: seed, b_active=a_active at T=b-a, b_active=0 at T=2b-Doff')
for v in ab['W2_side_mm']:
    sid=str(v[1][0]) if len(v[1])==1 else 'pool'
    w,a,b=v[3:]
    da,=[float(r[9]) for r in dis if r[:3]==['WOMD',sid,'S-N6']]
    off=w-da
    for t in (0.,abs(off),b-a,2*b-off,1.,2.):
        aa=a+(t-off)*.5
        bb=b-(t+off)*.5
        check(aa+bb,da);check(bb-aa,b-a-t)
    print(sid,show(b-a,2*b-off))
