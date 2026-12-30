"""New 29O local increment. No prior test invocation or input files."""
from pathlib import Path
from math import fsum
import sys
O=Path(__file__).resolve().parent
sys.path[:0]=[str(O),str(O.parent)]
from core_n import j,S,np
from fixture_n import fresh,check
from join_o import synthetic_join,reselect

B=('H','H_nat','H_C','AM')
D=tuple(x+'_prime' for x in B)

def integrated(change):
    w,a,b,mock=fresh()
    # New speed fixture: three eligible swappable peers and one non-swappable.
    for s in S:a[s]['F0'][:,20]=[.55,1.75,3.25,5.25]
    if change:
        # One certificate winner (donor 1) exactly matches the artificial target.
        # The mirrored kept tensor must be rebuilt from the same physical modes.
        d=b['certificate'][S[0]].predictions[1]
        d[0][0,int(d[2][0])]=mock.y[1]
        d.synthetic_kept_traj=d[0][np.arange(len(d[0]))[:,None],d.kept].copy()
    out=j.MemoryReceipt()
    r=synthetic_join(w,a,b,mock,out)
    check('receipt '+str(change),list(out.data)[:3],['formal','certificate','SCORES'])
    check('consumed '+str(change),mock.opens,1)
    check('ledger passes '+str(change),{tuple(z.calls) for p in b.values() for z in p.values()},{(2,2,2,2)})
    check('standalone items '+str(change),r['missing'],{})
    check('readback '+str(change),all(out.data[k]==j.encoded(t) for k,t in r['items'].items()),True)
    return r['items'],out.data,a,b,mock

def comparisons(base,changed):
    A,Y,_,_,_=base
    Z,X,_,_,_=changed
    keys=[k for k in Y if k=='formal' or k.startswith('formal/') or k.startswith(
          tuple('certificate/'+str(s)+'/' for s in S[1:]))]
    check('formal and independent seed bytes',all(X[k]==Y[k] for k in keys),True)
    check('changed only certificate main',Y['certificate']!=X['certificate'],True)
    check('same emitted keys',X.keys()==Y.keys(),True)
    name=lambda i:'certificate/'+str(S[0])+'/'+str(i)+'/'
    total=0
    for i in range(3):
        key=name(i)
        old=A[key+'donor']
        new=Z[key+'donor']
        check('control '+key,all(old[q] is not None for q in D),True)
        check('frozen draws '+key,old['draw']==new['draw']==Z[key.replace('certificate','formal')+'donor']['draw'],True)
        bad=[h for h,d in enumerate(old['draw']) if d==1]
        check('exact positions '+key,new.get('undefined_direction',()),tuple(bad))
        if i==1:
            check('zero donor as recipient',all(new[q] is not None for q in D),True)
            continue
        check('mixed positions '+key,0<len(bad)<20,True)
        total+=len(bad)
        check('surviving winners '+key,all(x==old['winners'][h] for h,x in enumerate(new['winners']) if h not in bad),True)
        check('affected winners '+key,[tuple(x) for x in new['unavailable']],[(h,c) for h in bad for c in range(4)])
        check('frozen length '+key,len(new['winners']),20)
        check('all four undefined '+key,tuple(new[q] for q in D),(None,)*4)
        check('ordinary gains '+key,tuple(new[q] for q in B),tuple(old[q] for q in B))
        check('other records '+key,all(X[k]==Y[k] for k in Y if k.startswith(key) and k!=key+'donor'),True)
    path='certificate/tables/donor'
    before,after=A[path],Z[path]
    check('control count','direction_counts' in before,False)
    check('flagged count',after['direction_counts'][str(S[0])],
          dict(positions=total,recipients=2,undefined_means={d:2 for d in D}))
    for t in (before,after):
        check('common support',(t['all_count'],t['eligible_swaps'],t['n_common']),(4,3,3))
        check('no missing pool or record',tuple(t['missing_pool'].values())+tuple(t['missing_record'].values()),(0,)*6)
    for base_name in B:
        row=after['ratios'][base_name]
        for seed in (*S,'average'):
            expected=[]
            for i in range(3):
                aa=[Z[f'certificate/{s}/{i}/donor'][base_name] for s in S]
                expected.append(fsum(aa)/3 if seed=='average' else aa[S.index(seed)])
            q=row[str(seed)]
            check('base '+base_name+' '+str(seed),q['base'],fsum(expected)/3)
            check('dependent amount '+base_name+' '+str(seed),q['donor'] is None,seed in (S[0],'average'))
            if seed in (S[0],'average'):
                check('ratio undefined '+base_name+' '+str(seed),q['ratio'],None)
            else:
                check('independent '+base_name+' '+str(seed),q,before['ratios'][base_name][str(seed)])
    check('all ceilings',all(q is not None for row in after['full'].values() for q in row.values()),True)
    check('unrelated endpoint outputs',all(k in Z for k in A if k.startswith('certificate/tables/')),True)

def atomic(data):
    _,_,A,BK,labels=data
    s=S[0];a=A[s]
    led=BK['certificate'][s]
    native=[j.j2.top1(p)[0] for p in led.predictions]
    ade=[j.j2.ade(x,y) for x,y in zip(native,labels.y)]
    check('one true zero',[i for i,x in enumerate(ade) if x==0],[1])
    target=labels.y.copy()
    def f(a,i):
        return reselect(led.predictions[i],a,i,led.windows[i],target[i],(1,)*20,native,target,ade,'certificate')
    bits=a['S_acted'].copy()
    bits[0]=False
    r=f(dict(a,S_acted=bits),0)
    check('closed arm',tuple(r[k] for k in D),(None,None,None,0.))
    check('closed winner dependency',{b for _,b in r['unavailable']},{0,1,2})
    r=f(a,3)
    check('no replacement',tuple(r[k] for k in D),(0.,None,0.,0.))
    q=a['C_med'].copy()
    q[0]=a['S0'][0]-native[0]
    r=f(dict(a,C_med=q),0)
    check('calibrated zero scale',(r[D[0]],r[D[1]],r[D[2]],r[D[3]] is not None),(None,None,0.,True))
    check('true forced amount',r[D[3]],r['AM'])
    # Construct a second zero recipient only in this direct kernel case.
    target[0]=native[0]
    ade[0]=0.
    r=f(a,0)
    check('native zero scale',tuple(r[k] for k in D),(0.,0.,None,None))
    check('frozen identities',r['draw'],(1,)*20)

if __name__=='__main__':
    ordinary=integrated(False)
    changed=integrated(True)
    comparisons(ordinary,changed)
    atomic(changed)
    print('RESULT: PASS')
