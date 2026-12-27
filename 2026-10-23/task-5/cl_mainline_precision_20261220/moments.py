"""Reproduce from T5 with python -IB cl_mainline_precision_20261220/moments.py.
Official aggregate fields only. Zeros, fixtures and resampling proxy are distinct.
No scene file, model, network or ground truth. All distances in mm.
"""
import csv, json, hashlib, sys, platform, math
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
T=Path(__file__).resolve().parents[1]
n=5858
seeds=[20261006,20261007,20261008]
def sh(b):return hashlib.sha256(b).hexdigest()
def raw(name):
    b=(T/name).read_bytes()
    print('IN',sh(b),name)
    return b.decode('utf-8-sig')
def check(x,y,eps=1e-8):
    err=np.max(np.abs(np.array(x)-np.array(y)))
    assert err<eps,(err,x,y)
    return err
def f(*args):
    print(' '.join(('%.9f'%v if isinstance(v,(np.floating,float)) else str(v)) for v in args))
def read():
    ab='cl989_keyan3_dispatch_womd_open_readings/exec/'
    a=json.loads(raw(ab+'READINGS.json'))
    post=json.loads(raw(ab+'POST_READ_STDOUT.txt').splitlines()[-1])
    off=json.loads(raw('cl1329_keyan11/arm_toff/RECEIPT_TOFF_9813.json'))
    table=list(csv.DictReader(raw('cl1323_keyan10/AUTOBOT_WOMD.tsv').splitlines(),delimiter='\t'))
    w=json.loads(raw('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
    assert a['census']['passing']==seeds
    assert {v['support'] for v in a['item11'].values()}=={4972}
    assert [v[1][0] for v in w['support']]==[2611]*3
    def wfcore(group):return {r[4]:r[5:8] for r in w['core'] if r[3]==group}
    rows={'AB':[],'WF':[]}
    for i,sid in enumerate(seeds):
        t=table[i];p=post['seeds'][str(sid)]
        assert int(t['member'])==sid and not p['violations']
        x,da=[v['point'] for v in p['A']['contribution']]
        ad=p['G']['contribution']
        z=[float(t[k]) for k in ('h_S_mm','h_N_mm','p_mm','q_mm','cost_improve_mm','cost_avoid_mm')]
        rows['AB'].append([x,x-float(t['W2_mm']),*z,p['A']['support'],p['G']['support'],*ad,da,off['T_off_mm'][i],p['cut_mm'],x/p['A']['per_mm'][0],ad[0]/p['G']['per_mm'][0]])
        c=wfcore([sid]);g=w['gain_appendix_mm'][i]
        assert g[:3]==['WF36',[sid],'mm'] and w['support'][i][0]==sid
        check(c['W1'][0]-c['W4'][0],c['W2'][0])
        rows['WF'].append([c['W1'][0],c['W4'][0],*g[3:9],w['support'][i][1][2],0,0,0,0,0,0,0,0])
    aw=a['endpoints']['W2']
    check(np.mean([r[0]-r[1] for r in rows['AB']]),aw['point'])
    check(np.mean([r[0]-r[1] for r in rows['WF']]),wfcore(seeds)['W2'][0])
    print('Reported AB AF',aw['AF'])
    vals=np.array([wfcore([sid])['W2'] for sid in seeds])
    ue=(vals[:,2]-vals[:,1])/3.92
    proxy=(wfcore(seeds)['W2'][2]-wfcore(seeds)['W2'][1])/3.92
    f('WF widths /3.92, root-sum-squares scaled by 3, pooling, approx sum of paired covariances (ONLY assuming symmetric normal widths)',*ue,np.linalg.norm(ue)/3,proxy,(9*proxy**2-sum(ue**2))/2)
    return [('AB',4972,np.array(rows['AB']),aw['A95']),('WF',n-2611,np.array(rows['WF']),wfcore(seeds)['W2'][1:])]
def report(key,m,V,interval):
    x,y,hs,hn,p,q,ci,ca,act,top,xg,dg,da,toff,cut,M,Mg=V.T
    P=p+q;N=ci+ca;L=P+N;W=P-N
    check(W,x-y);check(p-ci,x+hs-y-hn);check(q-ca,hn-hs)
    l,w=L.mean(),W.mean()
    a=act/n;v=m/n
    mins=L**2-W**2
    zeros=L**2/v-W**2
    # When X=0 on A^c, costs avoiding losses and positive excess improvements are both zero there.
    # Also T_off <= q+ci. Optimize the 2-stratum bound over the remaining scalar if T_off unavailable.
    Z=np.minimum((v-a)*L/v,q+ci) if key=='WF' else toff
    assert np.all(Z<=q+ci+1e-9)
    strata=(L-Z)**2/a+Z**2/(v-a)-W**2
    assert np.all(strata>=zeros-1e-9)
    f(key,'active_support_max',m,'n',n,'band',*interval)
    print('j W L P N Q b action_n T_off_or_optimizer T_off_cap_by_arm_components. Marginal minimum SD/sqrt(n) and max |z|: base, empty menu, empty + acted')
    for j in range(3):
        f(seeds[j],W[j],L[j],P[j],N[j],P[j]/L[j],W[j]/L[j],int(act[j]),Z[j],q[j]+ci[j],
          *[r for zz in (mins,zeros,strata) for r in (math.sqrt(zz[j]/n),abs(W[j])/math.sqrt(zz[j]/n))])
    pr=(interval[1]-interval[0])/3.92
    naive=math.sqrt((l*l-w*w)/n)
    f('pool W L P N Q b width/3.92 W/proxy scale_proxy=sqrt((proxy^2*n+W^2))/L',w,l,P.mean(),N.mean(),P.mean()/l,w/l,pr,w/pr,math.sqrt(pr**2*n+w*w)/l)
    f('User proxy at n*3, |z|, width ratio, n only, |z|, width ratio',naive/math.sqrt(3),abs(w)*math.sqrt(3)/naive,pr*math.sqrt(3)/naive,naive,abs(w)/naive,pr/naive)
    for s,z in zip(('margins','structural zeros','strata'),(mins,zeros,strata)):
        lo=math.sqrt(sum(z)/9/n)
        f('IF aggregate covariance sum nonnegative:',s,lo,'|z| max',abs(w)/lo,'proxy/lo',pr/lo)
    f('Joint lower (only common support & W, no assumption on correlation)',abs(w)*math.sqrt((1/v-1)/n))
    if key=='AB':
        print('partial-sign information AB, top / other acted / off. row columns Wtop Wother Woff, optimal in-sample switch vs S, sign, leave-one-seed-out switch vs S, and flexible bound from P/N')
        c=np.array([dg,da-dg,W-da]).T
        for j,t in enumerate(c):
            f(seeds[j],*t,np.maximum(-t,0).sum(),''.join('S' if h>=0 else 'N' for h in t),-sum(t[(c.sum(0)-t)<0]),N[j])
        z=c.mean(0)
        f('common',*z,np.maximum(-z,0).sum(),'fraction of room',np.maximum(-z,0).sum()/N.mean())
        f('pooled using identity of seed and group',np.maximum(-c,0).sum()/3,'best given seed only',np.maximum(-W,0).mean())
        f('same rule use S only in top vs always S',z[0]-w)
        print('G vs rest active D by contribution. G sign verified all positive, rest active negative.')
        assert np.all(c[:,0]>0) and np.all(c[:,1]<0)
    return l,w
if __name__=='__main__':
    print('Python',platform.python_version(),'numpy',np.__version__,'scipy',scipy.__version__,'script',sh(Path(__file__).read_bytes()))
    for fixture in read():report(*fixture)
