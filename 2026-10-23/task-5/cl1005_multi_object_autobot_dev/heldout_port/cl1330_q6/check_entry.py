from check import *
from collections import Counter
for branch in ('q6','q6_off'):
    base=T/'cl1330_hp_origin'
    folder=base/branch
    rows=(base/(branch+'.tsv')).read_text().splitlines()
    for line in rows:
        h,n=line.split()
        assert hashlib.sha256((folder/n).read_bytes()).hexdigest()==h
    print(branch,'verified',len(rows))
    U.need=lambda ok,msg:q.need(ok)
    begin=extract(folder/'ho_label.py','registered_reader',U=U)
    newdiff=extract(folder/'ho_label.py','differing_fields',U=U)
    require=NS(require=q.need,SEEDS=q.SEEDS)
    actual=extract(folder/'supplement30.py','gate',g=require)
    actual(W,reg,want,newdiff)
    for c in q.ARMS:
        for s in q.ROWS:
            for k in q.FIELDS:
                bad=copy.deepcopy(want)
                bad[c][s][k]=np.nextafter(bad[c][s][k],math.inf)
                reject(actual,W,reg,bad,newdiff)
    for mode in ('refuse','lost','unknown','ok'):
        events=[]
        def start(*args):
            events.append('start')
            if mode=='refuse':raise ValueError()
            if mode=='lost':return False
            if mode=='ok':R.accounting.phase='registered'
        R=NS(accounting=NS(start=start,phase='unknown'),site=NS(identity=None),session=NS(plan=None,messages=None),registration_attempted=False)
        ctor=lambda:events.append('construct')
        if mode=='ok':begin(R,ctor)
        else:reject(begin,R,ctor)
        reject(begin,R,ctor)
        assert events==(['start','construct'] if mode=='ok' else ['start'])
    weights=extract(folder/'gain20.py','plan_weights',Counter=Counter,require=q.need)
    assert np.array_equal(weights(pop),pop.alpha)
    print(branch,'24 rejected, constructor ordering, repeated begin refusal, weight match PASS')

