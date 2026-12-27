"""Compute derived descriptions from delivered model means only, not the data or training code."""
from pathlib import Path
import json, sys, csv, math, hashlib, zipfile
here=Path(__file__).resolve().parent
T=here.parent
def read(p): return (T/p).read_text(encoding='utf-8-sig')
def tsv(p): return list(csv.reader(read(p).splitlines(),delimiter='\t'))[1:]
def sha(x): return hashlib.sha256(x).hexdigest()
def avg(a):
    a=list(a)
    return math.fsum(a)/len(a)
def near(a,b):
    assert abs(a-b)<1e-8,(a,b)
act=tsv('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
wa='cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt'
assert sha((T/wa).read_bytes())=='75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'
wf=json.loads(read(wa).splitlines()[2].split(' ',3)[3])
arm=json.loads(read('cl1323_arm241/RECEIPT_9679.json'))
readings=json.loads(read('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json'))
assert arm['remote_exit']==0
print('Python',sys.version.split()[0],'Aggregate-only follow-up. All means in mm unless indicated.')
with zipfile.ZipFile(T/'cl1328_keyan10/wf/cpu28/wf24/WF21_tree.zip') as z:
    source=read('cl1323_arm241/arm241.py')
    dig=sha(z.read('wf16/gain20.py'))
    assert dig in source
    aa=(T/'cl1321_keyan10/candidate/arm/tables21.py').read_bytes()
    ww=z.read('wf16/tables21.py')
    assert sha(aa) in source
    assert aa.decode().splitlines()[6:52]==ww.decode().splitlines()[6:52]
    print('gain20 identical',dig)
    print('tables21 different arm and wf entry, same layout L7-52',sha(aa),sha(ww))
def lift(m,r):
    out=[]
    for i,(s,u) in enumerate(zip(r['W2_side_mm'],r['gain_appendix_mm'])):
        assert s[:3]==u[:3] and s[2]=='mm'
        seeds=s[1];w,a,b=s[3:];hs,hn,p,q,ci,ca,R=u[3:]
        if m=='AB':
            if i<3:
                t=[v for v in act if v[0]=='WOMD' and v[1]==str(seeds[0])]
                assert len(t)==2 and t[0][4]==t[1][4]
                X=float(t[0][8]);Y=X-w;rate=int(t[0][4])/5858
                d_A=float(t[1][9])
            else:
                X,Y,D=[readings['endpoints'][k]['point'] for k in ['W1','W4','W2']]
                near(D,w);rate=avg(u['s'] for u in out)
                d_A=avg(u['on'] for u in out)
        else:
            rows={k:x for _,_,_,m1,k,x,*_ in wf['core'] if m1==seeds}
            X,Y=rows['W1'],rows['W4'];near(rows['W2'],w)
            rate=avg(c[2]/5858 for j,c in wf['support'] if j in seeds)
            d_A=None
        for left,right in [(X-Y,w),(a+b,w),(hn-hs,b),(p-ci,a),(q-ca,b),(R,w-hn),(R,a-hs)]:near(left,right)
        xp,yp=X+hs,Y+hn
        common=xp-p;loss=hn-q
        near(common,yp-ci);near(loss,hs-ca)
        assert min(hs,hn,p,q,ci,ca,common,loss)>=0
        lo,hi=w-q,w+ci
        if d_A is not None:assert lo-1e-7<=d_A<=hi+1e-7
        row=dict(X=X,Y=Y,D=w,a=a,b=b,hs=hs,hn=hn,xp=xp,yp=yp,p=p,q=q,ci=ci,ca=ca,
                 R=R,Dp=p+q,Dm=ci+ca,absD=p+q+ci+ca,shared_up=common,shared_down=loss,
                 low_A=lo,high_A=hi,s=rate)
        if d_A is not None:row.update(on=d_A,off=w-d_A)
        if i==3:
            for k,v in row.items():near(v,avg(j[k] for j in out))
        out.append(row)
        print(m,'+'.join(str(n)[-2:] for n in seeds),' '.join(f'{k}={x:.6f}' for k,x in row.items()))
        print('per acted S (pool = ratio of means)',*(f'{k}={row[k]/rate:.6f}' for k in ('X','xp','hs','p','ca')),
              'perfect veto required %, 0/5/10% good lost',*[round(100*(w+y*yp)/hn,5) for y in (0,.05,.1)])
        # Three fast algebraic cross-checks of the counterfactuals.
        near(X+hs+ci,Y+hn+p)
        near(p+q-ci-ca,w)
        near((xp+hs)-(yp+hn),a-b)
    print(m,'seeds equally weighted after conditioning on A',*(f'{k}={avg(t[k]/t["s"] for t in out[:3]):.6f}' for k in ('p','X','hs')))
    for t in out[:3]:
        print(m,'omit one in order',*(f'{k}={avg(l[k] for l in out[:3] if l is not t):.6f}' for k in ('D','a','b','R')))
    return out
a=lift('AB',arm);w=lift('WF',wf)
print('WF minus AB for description only',*(f'{k}={w[-1][k]-a[-1][k]:.6f}' for k in a[-1] if k in w[-1]))
for line,r in [('AB',a),('WF',w)]:
    d=r[-1]
    print(line,'abs(D) net fraction',d['D']/d['absD'],'gross value over better pair',d['p'],'gross deficit vs pair',d['hs']+d['ci'])
    print(line,'fixed C,N,S gross value',d['Y']+d['hn']+d['p'],'abs X/Y',d['xp']+d['hs'],d['yp']+d['hn'])
    print(line,'if veto exactly 25% of N damage, lose 5% of N gain: residual S advantage',d['D']-.25*d['hn']+.05*d['yp'])
# Construct a distribution preserving the released point margins and support counts.
# Each entry is (active S, X, Y), X,Y measured as contributions before division by mass.
for i,d in enumerate(w[:3]):
    empty,skip,n=wf['support'][i][1]
    assert empty+skip+n==5858
    p,q,u,v,c,h=[d[k] for k in ('p','q','ci','ca','shared_up','shared_down')]
    for sign in ('low','high'):
        # Use two positive masses c+u and p, and a common loss h with differential loss v.
        terms=[(True,p,0),(True,-h-v,-h)]
        if sign=='low':terms += [(True,c,c+u),(False,0,-q)]
        else:terms += [(True,c,c),(True,p*0.5,-q),(False,0,u)];terms[0]=(True,p*0.5,0)
        mass=[n//sum(t[0] for t in terms) if a0 else skip for a0,_,_ in terms]
        mass[0]+=5858-empty-sum(mass)
        assert sum(m for m,(on,x,y) in zip(mass,terms) if on)==n and min(mass)>0
        def E(fn):
            return sum(m/5858*fn(on,x*5858/m,y*5858/m) for m,(on,x,y) in zip(mass,terms))
        for k,fn in dict(X=lambda _,x,y:x,Y=lambda _,x,y:y,hs=lambda _,x,y:max(-x,0),hn=lambda _,x,y:max(-y,0),
                         p=lambda _,x,y:max(x-max(0,y),0),q=lambda _,x,y:max(min(0,x)-y,0)).items():near(E(fn),d[k])
        da=E(lambda on,x,y:(x-y)*on);near(da,d[sign+'_A'])
        print('Algebra example only, seed',i+6,sign,'S-on contribution',round(da,7),'same X,Y,hS,hN,p,q and S status counts')
print('AB WOMD donor swap/native',*[avg(j['point'] for j in readings['12a'][k+'|donor']['per_seed'].values()) for k in ('swap','native')])
nu=tsv('cl1324_keyan10/AUTOBOT_MAIN.tsv')
nu={v[2]:float(v[3]) for v in nu if v[0].startswith('nuPlan') and v[1]=='average' and v[3]}
su=next(float(v[2]) for v in tsv('cl1304_keyan10_execution/paper/CONTROL.tsv') if v[:2]==['S-A-S','average'])
print('AB nuPlan S-U, U-C, D',su,nu['W1']-su,nu['W2'])
print('All checked. No new paired bands. Extremal examples match specified moments only.')
