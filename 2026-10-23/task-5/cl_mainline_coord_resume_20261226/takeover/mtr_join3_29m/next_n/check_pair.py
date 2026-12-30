from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dataclasses import replace
from core_n import j,np,S
from fixture_n import old,fresh,check,reject
from cg_n import Model,CG,GS,pick,freeze,same_output
from pair_n import Dev,donors,produce,futures,solution,PairAbsent,frozen
from join_n import synthetic_join
from compare_n import rows,identity,summarize,hook,J,DAY
from fractions import Fraction as F

U=Model('SYNTH-S',1.,0.,0,0)
V=Model('SYNTH-D',.5,0.,0,1)
U1=replace(U,kappa=1)
V1=replace(V,kappa=1)
empty=frozenset()
def make(K):
    rows=[]
    for i in range(260):
        f=i%5
        a=K|{f}
        # donor error always +0.25m for both test policies
        rows.append(Dev(f'SYNTH-DEV-{i:03}',f'day{i%10}',f,1.,True,old.xy(-.25),a,a,
                        {U.ridge:old.xy(0),V.ridge:old.xy(0)}))
    return rows[::-1]

def assignment():
    for f in range(5):
        K=frozenset([f])
        r=make(K)
        z=donors(r,1.,K)
        check('training fold '+str(f),(len(z),any(t.fold in K for t in z)),(201,False))
    K=frozenset([0])
    r=make(K)
    z=donors(r,1.,K)
    check('tie rank',(z[0].wid,z[-1].wid),('SYNTH-DEV-001','SYNTH-DEV-251'))
    q=r.copy()
    q[0]=replace(q[0],fit_excl=K)
    reject('own fold',lambda:donors(q,1.,K),'fit exclusion')
    q=r.copy()
    q[0]=replace(q[0],day=q[1].day)
    reject('date split',lambda:donors(q,1.,K),'vehicle day')
    reject('short pool',lambda:donors(r[:250],1.,K),'short donor pool')
    vals=[replace(d,R=old.xy(-b)) for b,d in enumerate(z)]
    check('positions',futures(U1,old.xy(0),vals,101)[:,0,0].tolist()==list(range(0,201,2)),True)
    # 2-D equilateral centre test and multiple repeats.
    R=np.array([[1.,0.],[-.5,np.sqrt(.75)],[-.5,-np.sqrt(.75)]])
    t=np.repeat(np.tile(R,(67,1))[:,None,:],30,1)
    check('2D median',np.max(np.abs(solution(t)))<1.e-6,True)
    check('duplicate median',np.array_equal(solution(np.repeat(old.xy(2)[None],201,0)),old.xy(2)),True)

def effects():
    losses={'S':6,CG:4,GS:10,'pick/201':3,'correct/201':7}
    d=rows(losses)
    check('signs',tuple(d[h] for h in ('S-CG','S-CG_S','F1/201','F2/201','F3/201')),(-2,4,4,3,-3))
    identity(d)
    for key,x in [('F2/201',-3),('S-CG',d['S-CG_S'])]:
        reject('wrong '+key,lambda:identity({**d,key:x}),'F1 sum')
    check('missing CG',(rows({**losses,CG:None})['F3/201'],rows({**losses,CG:None})['F1/201']),(None,4))
    w=[dict(city=c,vehicle_day=f'SYNTH-N-{h}-{i}',vehicle=f'V{h}-{i}',date=f'D{h}-{i}',
            recording=f'rec{h}-{i}') for h,c in enumerate(DAY.CITIES) for i in range(6)]
    v={s:[float(h+3*i) for i in range(30)] for h,s in enumerate(S)}
    a=summarize(w,v)
    b=summarize(w,{s:[x-1 for x in v[s]] for s in S})
    check('joint point',(a['average']['point'],b['average']['point']),(44.5,43.5))
    check('two bands',all(x['day']['usable'] and x['cluster']['usable'] for x in (*a.values(),*b.values())),True)
    h={x['day']['index_sha256'] for x in (*a.values(),*b.values())}
    check('shared indices',len(h),1)
    day=[DAY.Day(z['city'],z['vehicle_day'],z['vehicle'],z['date'],0.) for z in w]
    check('distinct from main',DAY.allocate([day],j.stat)[DAY.signature(day)].bundle.sha256 not in h,True)

def setup(src):
    W,A,B,Y=src
    rules={}
    dev=make(empty)
    for s in S:
        a=A[s]
        led=B['formal'][s]
        for i,meta in enumerate(led.windows):
            P,C=a['S0'][i],a['C_med'][i]
            e={U.ridge:P,V.ridge:P}
            def choose_pair(size,kind):
                # Separate preset synthetic validation cells per arm and per count.
                cand=[(U,1.),(V,3.),(U1,5. if kind==0 else 2.),(V1,4. if size==201 else 0.)]
                return pick(cand,0.)
            x=rules[s,i]=freeze(meta['window_id'],P,C,e,bool(j.replacements(meta)),U,a['S_acted'][i],
                                [(U,1.),(V,3.),(V1,4.)],0.)
            for size in J:
                m1,m2=choose_pair(size,0),choose_pair(size,1)
                a1,a2=produce(a,i,meta,led.predictions[i],empty,empty,dev,size,m1,m2,e)
                x[f'pick/{size}']=a1
                x[f'correct/{size}']=a2
            if s==S[0]:
                base,zero=produce(a,i,meta,led.predictions[i],empty,empty,dev,201,U,V,e)
                check('zero CG '+str(i),same_output(zero,x[CG]),True)
                check('zero S '+str(i),(base.acted,base.value.tobytes()==a['S'][i].tobytes()),
                      (bool(a['S_acted'][i]),True))
    check('before consumption',Y.opens,0)
    check('reselection',[rules[S[0],0][f'correct/{h}'].model.kappa for h in J],[1,0])
    check('sole case S implies CG_S',rules[S[0],0][GS].value.tobytes()==A[S[0]]['S'][0].tobytes(),True)
    return rules

def combined():
    src=fresh()
    rules=setup(src)
    prefix='formal/20261006/0/'
    # A local write fault, deliberately confined to one optional pair component.
    bad='formal/20261007/1/'
    fail=bad+'correct/101'
    sink=old.FaultSink(fail)
    r=synthetic_join(*src,sink,extra=hook(rules))
    check('optional fault',r['missing'],{fail:'OSError'})
    check('read once',src[3].opens,1)
    check('original saved',list(sink.data)[:3],['formal','certificate','SCORES'])
    v=r['items']
    check('isolated',tuple(v[bad+'effects'][k] is None for k in ('F1/101','F3/101','F1/201','S-CG')),
                        (True,True,False,False))
    check('joint unavailable',v['formal/tables/extra/F1/101']['average']['point'],None)
    check('CG intact',v['formal/tables/extra/S-CG']['average']['point'] is not None,True)
    check('no swap contrasts',set(v['certificate/20261006/3/effects'].values()),{0.})
    for p in j.PACKINGS:
        key=f'{p}/20261006/0/'
        weight=0. if p=='formal' else .125
        # independent single-axis calculation for the first menu
        # p=-1, t=-.75. closest actual row is 32 (-1), correction uses p=-.5 then +.25.
        check('forced choice '+p,(v[key+'pick/201']['key'],v[key+'pick/201']['top1_ade_mm']),
              ((1,'agent1','outside'),1000*(.5-weight)))
        check('correction '+p,v[key+'correct/201']['top1_ade_mm'],1000*(.25+weight))
    check('no borrowed arm',not any('donor' in k for k in v[prefix+'effects']),True)
    print('RESULT: PASS')

if __name__=='__main__':
    assignment()
    effects()
    combined()
