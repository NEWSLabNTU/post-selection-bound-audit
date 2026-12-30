from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core_n import j,S,feature,pools,support,level,exact_action,compare,np,DEC
from fixture_n import fresh,old,check,reject
from join_n import synthetic_join

def pool_cases():
    W=[dict(window_id=('w%03d'%((k*19)%47)),vehicle_day='d'+str(k//2)) for k in range(41)]
    speed=np.array([1.]*34+[0.,.49,.5,5.,9.,float('nan'),2.])
    valid=[i!=40 for i in range(41)]
    ade=[i%7 for i in range(41)]
    for s in S:
        near,draw=pools(W,speed,valid,ade,s)
        check(str(s)+' pool length',(len(near[0]),len(near[34]),len(near[37]),draw[39],draw[40]),(20,0,1,None,None))
        check(str(s)+' draws',all(len(draw[i])==20 and set(draw[i])<=set(near[i]) for i in range(34)),True)
        reject('pool mutation',lambda:compare((0,)+near[0][1:],near[0],'pool'),'pool')
        reject('draw mutation',lambda:compare((0,)+draw[0][1:],draw[0],'draw'),'draw')
    W,A,B,Y=fresh()
    a=A[S[0]]
    check('column',feature(W,a).tolist(),[.5,2.,4.95,5.])
    a['axis']=a['axis'][::-1]
    reject('wrong F0',lambda:synthetic_join(W,A,B,Y,j.MemoryReceipt()),'F0-axis')
    check('unspent',Y.opens,0)

def ratios():
    w=[dict(vehicle_day=str(d),recording=str(r)) for d,r in [(0,1),(0,1),(0,2),(1,3),(1,3)]]
    v=[0.,0.,4.,8.,100.]
    check('weights',level(w,v,range(4)),5.)
    g={s:[dict(H=x,H_prime=x*2,H_nat=x,H_nat_prime=x,H_C=x,H_C_prime=x,AM=0.,AM_prime=-1.,
        draw=(4,)*20) for x in v] for s in S}
    g[S[2]][4]['draw']=None
    k=support(w,[True]*5,[True]*5,g)
    check('common',(k['n_common'],k['missing_pool'][str(S[2])]),(4,1))
    check('common ratio',k['ratios']['H']['average'],dict(base=5.,donor=10.,ratio=2.))
    check('undefined',k['ratios']['AM']['average']['ratio'],None)

def integrated():
    src=fresh()
    W,A,B,Y=src
    sink=j.MemoryReceipt()
    r=synthetic_join(*src,sink)
    check('missing',r['missing'],{})
    v=r['items']
    check('sealed first',list(sink.data)[:3],['formal','certificate','SCORES'])
    check('readback',all(sink.data[k]==j.encoded(x) for k,x in v.items()),True)
    check('once',Y.opens,1)
    check('reads',set(tuple(b.calls) for x in B.values() for b in x.values()),{(2,2,2,2)})
    f='formal/20261006/0/'
    c='certificate/20261006/0/'
    check('formal vs certificate C',(v[f+'C-med']['top1_ade_mm'],v[c+'C-med']['top1_ade_mm']),(500.,625.))
    check('formal vs certificate N6',(v[f+'N6']['top1_ade_mm'],v[c+'N6']['top1_ade_mm']),(250.,375.))
    check('wrong shift detected',v[c+'C-med']!=v[f+'C-med'],True)
    check('formal N6 origin',(v[f+'n6_start']['chosen_mm'],v[c+'n6_start']['chosen_mm']),(-500.,-375.))
    check('physical key',v[f+'S']['key'],j.action_key(B['formal'][S[0]].windows[0]['actions'][32]))
    check('switch and envelopes',('native_winner_ade_mm' in v[f+'actions'][32]['bound'],len(v[f+'actions'])),(True,63))
    check('facts',set(v[f+'facts'])=={'F0','x_P_diff',*DEC},True)
    check('zero extension',v['formal/20261006/3/donor']['H'],0.)
    check('ratio axis',v['formal/tables/donor']['n_common'],3)
    check('same donors',all(v[f'formal/{s}/{i}/donor']['draw']==v[f'certificate/{s}/{i}/donor']['draw']
        for s in S for i in range(4)),True)
    check('20 keys',(len(v[c+'donor']['winners']),len(v[c+'donor']['winners'][0])),(20,4))
    reject('no mode output',lambda:exact_action(dict(v[f+'actions'][0],mode=[0.]*64)),'whitelist')
    failed=old.FaultSink('SCORES')
    old.must_reject('main stop',lambda:synthetic_join(*fresh(),failed),OSError)
    check('no supplement',list(failed.data),['formal','certificate'])
    fault=f+'facts'
    bad=synthetic_join(*fresh(),old.FaultSink(fault))
    check('one fault',bad['missing'],{fault:'OSError'})
    check('same commitment',bad['main'],r['main'])
    check('independent',j.encoded(bad['items'])==j.encoded({k:y for k,y in v.items() if k!=fault}),True)
    print('RESULT: PASS')
if __name__=='__main__':
    pool_cases()
    ratios()
    integrated()

