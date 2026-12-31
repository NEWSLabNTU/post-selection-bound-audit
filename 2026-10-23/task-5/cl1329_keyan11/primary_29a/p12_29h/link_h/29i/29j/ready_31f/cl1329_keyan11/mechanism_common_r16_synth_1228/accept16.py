"""Local synthetic acceptance; no options and no input files beyond the bound plan and sources."""
from pathlib import Path
import os,sys,hashlib,json
from collections import defaultdict
D=Path(__file__).resolve().parent
R=D/'records'
sys.path.insert(0,str(D))
for env in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[env]='1'
import numpy as np
from book16 import raw,adapt,teacher,student,features,combine,learn,gate,bins,axis_rule,NAMES,WORLDS,ARMS
from exact16 import fit
from oracle16 import brute
from account16 import static,refit,pack,draws,aim30,coeff

hits=defaultdict(int)
pins=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def compare(i,x,y,tol=1.e-9):
    X,Y=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(y,dtype=float))
    ok=np.isclose(X,Y,rtol=0,atol=tol,equal_nan=True)
    if not ok.all():
        ix=int(np.flatnonzero(~ok)[0])
        print('STOP',i,'at',ix,'observed',X.flat[ix],'expected',Y.flat[ix],flush=True)
        raise SystemExit(1)
    hits[i]+=ok.size

def reject(i,x,y,wrong):
    # Same scalar equality predicate for the designated single-field counterexample.
    compare(i,x,y)
    a=bool(np.isclose(wrong,y,rtol=0,atol=1.e-9))
    print('property',i,'observed',x,'expected',y,'mutated',wrong,'accepted',a,'expected False',flush=True)
    if a:raise SystemExit(1)

def emit(name,obj):
    p=R/name
    with p.open('x',encoding='utf8',newline='\n') as f:
        json.dump(obj,f,allow_nan=False,ensure_ascii=False,separators=(',',':'))
    print('created',name,pins(p),flush=True)
    return json.loads(p.read_text(encoding='utf8'))

def choose(old):
    # Choose against the complete candidate snapshot, prior to writing.
    ref=[]
    for grid in old:
        picked={}
        for k in ARMS:
            u=grid[k]; best=max(r[-1] for r in u)
            j=next(j for j,r in enumerate(u) if best-r[-1]<=1.e-6)
            picked[k]=[j]+u[j]
        ref.append(picked)
    return ref

def verify_arm(ref,back):
    for aa,bb in zip(ref,back):
        winner=lambda x:max(ARMS,key=lambda k:x[k][-1])
        compare(13,ARMS.index(winner(aa)),ARMS.index(winner(bb)))
        for k in ARMS:
            compare(13,aa[k],bb[k])

def more(b,t,d,r,w):
    for k in ('S','CG','N6','C'):compare(1,d[k],r[k])
    for k in ('pg','ps','h','m'):compare(2,t[k],r[k])
    compare(2,t['s'],r['score'])
    compare(2,t['s'],np.abs(t['ps'])-np.abs(t['ps']-t['dstar']))
    compare(2,t['h']*np.array(r['g0']),d['CG'])
    compare(3,t['j'],r['j']);compare(3,t['dstar'],r['dstar'])
    compare(3,t['m']*np.array(r['s0']),d['S'])
    compare(3,t['nh']*d['N6'],r['N6'])
    compare(4,sum(d[k+'Count'] for k in ('mh','m','h','none')),1)
    compare(5,d['mg'],np.array(r['g0'])*d['mCount']);compare(5,d['hs'],np.array(r['s0'])*d['hCount'])
    for k in 'abc':compare(6,d[k],r[k])
    compare(6,d['a']+d['b']+d['c'],d['S']-d['CG'])
    for key in ('Gall','Gon','Nall','Non'):compare(7,d[key],r[key])
    if w=='direct':compare(7,d['Sfield'].mean()>0,True)
    compare(8,d['H'],r['H'])
    for k in ['G','N']:
        compare(9,d[k+'off'],r[k+'off']);compare(9,d[k+'upper'],r[k+'upper'])
        compare(9,d[k+'all']<=d[k+'upper']+1.e-10,True)
    compare(10,d['band'],r['band'])
    compare(10,(d['delta']>=-d['q']-1.e-10)&(d['delta']<=np.minimum(d['q'],2*d['e']-d['q'])+1.e-10),True)
    compare(10,sum((d['band']==j)*d['a'] for j in range(4)),d['a'])
    compare(14,d['H']>=d['S'],True);compare(14,d['CG-H']<=d['CG']-d['S'],True)
    compare(15,d['qmin'],r['qmin']); compare(15,d['q'],r['q'])
    compare(15,(d['excess']>=0)&(d['excess']<=2*np.abs(t['pg']-t['ps'])+1e-10),True)
    for x,y in [(d['qmin'],np.array(r['qmin'])),(d['excess'],np.array(r['q'])-r['qmin'])]:
        compare(15,x>2*d['e'],y>2*np.array(r['e']))
    for k in ('B','V','J','K','W'):
        compare(17,t[k+'w']>=0,True)
        compare(17,t['three'+k+'w']>=0,True)
    compare(19,d['rC'],np.abs(b['u']-t['B'])-np.abs(b['u']-t['S']))
    compare(19,d['rC'],d['rE']+d['rB']-d['rHs'])
    compare(19,d['rD'],d['rA']-d['rE']);compare(19,d['rG'],d['rE']-d['rC'])
    compare(21,d['HR'],r['HR']);compare(21,d['H']>=d['HR'],True)
    compare(22,d['SR'],r['SR']);compare(22,d['SR'][d['hit']],d['S'][d['hit']])
    for k in ('near','nearDist','step1','step2'):compare(23,d[k],r[k])
    compare(23,d['step1']+d['step2'],d['LS'])
    off=~(t['h']|t['nh'])
    compare(31,d['offtotal'],d['rF']*off)
    I=t['I']; same=I&(b['d']==t['dd']).all(1)
    compare(34,t['T'][same],t['S'][same]);compare(34,t['D'][same],t['R'][same])
    for k in ['T','D']:compare(34,t[k][~I],0)
    for k in ('A0','common','parallel','perp','noaxis'):compare(36,d[k],r[k])
    compare(36,d['A0'],d['parallel']+d['perp']+d['noaxis'])
    compare(36,d['perp'],(d['A0']-d['mirror'])/2)
    base,alpha,W1,W2,W3,F=coeff(b,t)
    compare(37,d['fv']<=np.abs(alpha*(t['S']-t['H']))+1e-9,True)
    compare(37,d['fv'],np.abs(b['u']-base-alpha*t['H'])-np.abs(b['u']-t['V']))
    compare(37,t['J'],t['Jw'][:,0]*t['G']+t['Jw'][:,2]*t['N']+t['Jw'][:,3]*t['H'])

def fixed_cases(b,t,d,r,audit):
    reject(1,d['S'][1],r['S'][1],r['S'][1]+1)
    reject(2,t['h'][0],True,False)
    reject(3,t['j'][1],r['j'][1],0)
    for arm in ('S','CG'):
        compare(4,gate(np.array([1.,1.,float('inf'),float('nan')]),np.array([1.,-np.inf,-np.inf,0.])),[0,1,0,0])
    reject(4,gate(1.,1.),False,True)
    reject(5,d['mg'][1],r['g0'][1],r['g0'][1]+1.)
    reject(6,d['b'][1],r['b'][1],-r['b'][1])
    reject(7,d['Gon'][0],r['Gon'][0],d['S'][0])
    reject(8,b['d'][1,0],-6.,0.)
    reject(9,d['Gon'][1],0.,r['S'][1])
    compare(10,bins(np.array([0.,.5,1.,2.,3.]),np.array([0.,1.,1.,1.,1.])),[0,0,1,2,3])
    reject(10,bins(np.array([.5]),np.array([1.]))[0],0,1)
    reject(13,audit[0]['arms']['S'][-1],np.mean(r['S']),0.)
    reject(14,d['H'][1]>=d['S'][1],True,0.>=d['S'][1])
    reject(15,d['qmin'][0],r['qmin'][0],0.)
    f=b['f'];a=0
    def snapshot(b):
        T,selected,_=teacher(b,a)
        U=features(b,T['ps']);H,_=student(U,T['S'],f,a)
        c,_=combine(b,T,H,a)
        return T,selected,H,c
    T,sel,H,c=snapshot(b)
    tmp=b['u'].copy();tmp[f==a]+=17
    t2,s2,h2,c2=snapshot(dict(b,u=tmp))
    compare(16,sel==s2,True)
    for old,new in [(T,t2),(c,c2)]:
        for k in old:compare(16,old[k].tobytes()==new[k].tobytes(),True)
    compare(16,H.tobytes()==h2.tobytes(),True)
    alt=T['S'].copy();alt[f==1]+=9
    h3,_=student(features(b,T['ps']),alt,f,a)
    compare(16,H[f==1].tobytes()==h3[f==1].tobytes(),True)
    reject(16,int(np.unique(f[(f!=a)&(f!=1)])[0]),2,1)
    eq,_=combine(b,T,T['S'].copy(),a)
    compare(17,eq['Kw'][:,:-1],eq['Jw']);compare(17,eq['Kw'][:,-1],0.)
    reject(17,eq['Kw'][0,-1],0.,1.)
    erased=b['d'].copy();erased[f==a]=0.
    tx,_,hx,cx=snapshot(dict(b,d=erased))
    compare(18,hx[f==a].tobytes()==H[f==a].tobytes(),True)
    compare(18,cx['J'][f==a].tobytes()==c['J'][f==a].tobytes(),True)
    reject(18,np.any(cx['J'][f==a]!=c['J'][f==a]),False,True)
    reject(19,d['rC'][1],1.,0.)
    reject(21,d['HR'][1],r['HR'][1],r['H'][1])
    reject(22,b['rep'][0,0],1,8);reject(23,d['near'][1],r['near'][1],1)
    ones=np.ones(2,int);used=np.array([True,False])
    test=lambda x:axis_rule(ones,ones,np.array([5,15]),np.array([1,3]),used,np.array(x),False)
    compare(24,test([3.,0.]),[1,1,1]);reject(24,all(test([3.,1.])),False,True)
    compare(24,axis_rule(ones,ones+1,ones,ones,used,ones,True),[0,1,1])
    compare(24,axis_rule(ones,ones,ones,np.array([1,3]),used,ones,True),[1,0,1])
    for x,y,flags,path in [([[2.**-600]],[1.],[1],1),([[1.,2.],[2.,4.]],[1.,1.],[1,1],2)]:
        w,_,p=fit(np.array(x),np.array(y),flags)
        compare(24,p.path,path);compare(24,float(p.lower),np.abs(np.array(y)-np.array(x)@w).mean())
    w,_,p=fit(np.array([[1.]]),np.array([-3.]),[False])
    _,_,bad=fit(np.array([[1.]]),np.array([-3.]),[True])
    reject(25,float(p.lower),3.,float(bad.lower))
    x=np.column_stack([T['G'],T['N'],c['B']])
    _,_,p=fit(x,b['u'],[True,True,False])
    bound=np.abs(b['u']-c['B']).mean()+1e-10
    reject(26,float(p.lower)<=bound,True,float(p.lower)<=-1.)
    reject(30,np.sum(d['O'][t['nh']|t['h']]),0.,1.)
    reject(31,not(t['nh'][7] or t['h'][7]),False,True)
    reject(34,t['T'][5],0.,1.)
    vectors=lambda x:np.broadcast_to(np.array(x,float),(1,30,2))
    U,G,L,R=map(vectors,[[0,1],[1,0],[1,1],[1,-1]])
    geo=aim30(U,G,L,R)[0];flip=aim30(U,G,R,L)[0]
    compare(36,geo[1:],-flip[1:]);compare(36,aim30(U,G,L,L)[0,1:],0.)
    compare(36,geo[3],(geo[1]-geo[-1])/2)
    reject(36,geo[3],2.,0.)
    # Probe a closed teacher window with nonzero independent student.
    stub=dict(t,H=np.full(len(t['H']),2.),m=np.zeros_like(t['m']))
    vw=t['Vw'].copy();vw[:]=0.;vw[:,-1]=1.;stub['Vw']=vw
    F=coeff(b,stub)[-1]
    reject(37,F[1],abs(b['u'][1]-2.),abs(b['u'][1]-3.))

def totals(b,T,D,F,L,M,N,support,refs,case):
    out,z,meas=pack(b,T,D,F,L,M,N,support)
    tested=case and support=='replace'
    mask=b['v']!=8 if support=='common' else np.ones(len(b['v']),bool)
    A=N*mask
    den=A.sum(1) if support!='all' else np.full(len(N),50)
    for k in ('S','CG','N6','H','HR','SR','a','b','c','Gon','Non','Gall','Nall','qmin','step1','step2','A0'):
        reference=sum(A@np.array(o[k]) for o in refs)/(3*den)
        compare(11,z[k],reference)
    compare(6,z['a']+z['b']+z['c'],z['S']-z['CG'])
    compare(14,z['CG-H']<=z['CG']-z['S']+1.e-9,True)
    compare(23,z['step1']+z['step2'],z['LS'])
    for k,(point,bound,vec) in meas.items():
        compare(27,out[k]['left']<=out[k]['right']+1.e-9,True)
        compare(24,bound,point,.001)
    bb=lambda k:meas[k][0]
    B=np.mean([np.abs(x['u']-t['B']) for x,t in zip(b['books'],T)],axis=0)
    baseErr=(A@B)/den
    V=baseErr-z['rA']
    compare(25,z['rA'],z['rA']-bb('b1')+bb('b1')-bb('b2')+bb('b2off')+bb('b2on'))
    compare(28,bb('b1')<=z['rA']+.001,True)
    compare(28,bb('b2')<=bb('b1')+.001,True)
    compare(28,bb('b3')<=bb('b2')+.001,True)
    compare(28,bb('b3')<=z['rF']+.001,True)
    compare(28,out['b5'][0]<=bb('b2')[0]+.001,True)
    for lab,(loss,aim,gap,new,width,delta,allow) in out['aim'].items():
        compare(29,loss<=aim+delta+allow+1.e-9,True)
        compare(29,aim<=new+allow+1.e-9,True)
        compare(29,gap,aim-loss)
    compare(30,z['O'],bb('b1')-bb('b2')+bb('b2off'))
    compare(31,z['offtotal']+z['ontotal'],z['rF'])
    compare(31,z['offtotal'],z['O']-z['borrow'])
    small=z['O']-np.maximum(bb('b1')-bb('b2'),z['borrow'])
    compare(32,small,np.minimum(bb('b2off'),z['offtotal']))
    expected=min(np.quantile(meas['b2off'][1][1:],.025),np.quantile(z['offtotal'][1:],.025))
    compare(32,out['min'][1],expected)
    for tag in ('off','on'):
        v=lambda k:z[tag+k]
        for top in (bb('b2'+tag),v('whole1'),v('whole2'),v('total')):
            compare(33,bb('b3'+tag)<=top+.001,True)
        compare(35,v('total'),v('weights')+v('rules')+v('menu')+v('absent'))
        compare(35,v('total'),v('alt')+v('back')+v('absent'))
        # A separate check on every slice/draw where all supplier actions coincide.
        same=np.logical_and.reduce([((t['I']&(t['dd']==x['d']).all(1))|
                                    ((t['h']|t['nh'])!=(tag=='on'))) for t,x in zip(T,b['books'])])
        use=(A@(~same).astype(int))==0
        compare(34,bb('b3'+tag)[use]<=.001,True)
    compare(37,z['fv']+z['refit'],z['rD'])
    compare(37,z['studentSwap']+z['studentOwn'],z['offmenu']+z['onmenu'])
    compare(36,z['parallel']+z['perp']+z['noaxis'],z['A0'])
    if tested:
        ordered=lambda y:out['b3']['left']<=y+1e-9
        reject(27,ordered(out['b3']['right']),True,ordered(out['b3']['left']-1))
        nested=lambda x:x<=bb('b2')[0]+.001
        reject(28,nested(bb('b3')[0]),True,nested(bb('b2')[0]+1))
        # Weight the diagnostic directly from the original residual frame lengths.
        width=out['aim']['b2'][4]
        reject(29,width>=0.,True,-1.>=0.)
        reject(32,out['min'][1],expected,expected+1.)
        ceiling=lambda x:x>=bb('b3off')[0]-.001
        reject(33,ceiling(z['offwhole2'][0]),True,ceiling(bb('b3off')[0]-1))
        reject(35,z['offtotal'][0],z['offalt'][0]+z['offback'][0]+z['offabsent'][0],
               z['offalt'][0]+z['offback'][0]+z['offabsent'][0]+1.)
    return out

def run():
    files=('exact16.py','book16.py','account16.py','oracle16.py','accept16.py')
    plan=D/'PLAN_R16.tsv'
    manifest={k:pins(D/k) for k in files}
    print('plan',pins(plan),'sources',manifest,flush=True)
    for k,h in manifest.items():compare(12,k+'='+h in plan.read_text(encoding='utf8'),True)
    reject(12,manifest['book16.py'] in plan.read_text(encoding='utf8'),True,('0'*64) in plan.read_text(encoding='utf8'))
    checks=set(range(1,20))|set(range(21,38))
    compare(12,len(sys.argv),1)
    # Actual fixture schedule is shared by all cells, worlds, seed rows and arms.
    rawdraw=np.random.default_rng(20261228).integers(0,50,(2000,50))
    outputs={}; reusable={}
    for cell in NAMES:
        for world in WORLDS:
            case=cell=='AutoBot' and world=='both'
            label=cell+'_'+world
            books=[];T=[];D0=[];refs=[];local=[];snap=[]
            for seed in range(3):
                rows=raw(cell,seed,world)
                before=hashlib.sha256(repr(rows).encode()).hexdigest()
                b=adapt(cell,rows)
                rr,arms=brute(rows)
                t,audit,grids=learn(b)
                compare(12,before==hashlib.sha256(repr(rows).encode()).hexdigest(),True)
                compare(8,b['i'],rr['i'])
                compare(8,b['d'],[[x-row[4] for op,j,x in row[7] if op=='replace'] for row in rows if row[9]])
                compare(22,b['rep'],[row[9] for row in rows if row[9]])
                d=static(b,t)
                more(b,t,d,rr,world)
                ref=choose(grids)
                selected=[v['arms'] for v in audit]
                verify_arm(arms,selected);verify_arm(ref,selected)
                snap.append(ref)
                local.append({'source':before,'fit':audit,'fields':{k:v.tolist() for k,v in t.items()},
                              'rows':{k:v.tolist() for k,v in d.items()}})
                if case and seed==0:fixed_cases(b,t,d,rr,audit)
                books.append(b);T.append(t);D0.append(d);refs.append(rr)
            saved=emit('mock_'+label+'.json',local)
            for seed,s in enumerate(saved):
                verify_arm(snap[seed],[q['arms'] for q in s['fit']])
            b=dict(books[0],books=books)
            N=draws(b)
            judge=(rawdraw[:,:,None]==np.asarray(refs[0]['i'])[None,None,:]).sum(1)
            compare(11,N[1:],judge)
            if case:reject(11,N[1,0],judge[0,0],judge[0,0]+1)
            tables={}
            for support in (['replace','all','common'] if cell=='AutoBot' else ['replace','all']):
                F=[];L=[];M=[]
                for seed,(x,t) in enumerate(zip(books,T)):
                    count=N*(x['v']!=8) if support=='common' else N
                    # Only byte-identical, normalized synthetic inputs share an exact refit.
                    key=hashlib.sha256(count.tobytes()+b''.join(v.tobytes() for v in [*x.values(),*t.values()])).digest()
                    if key not in reusable:reusable[key]=refit(x,t,count)
                    f,l,m=reusable[key]
                    F.append(f);L.append(l);M.append(m)
                tables[support]=totals(b,T,D0,F,L,M,N,support,refs,case)
                tables[support]['priorDecisions']=[s['decisions'] for s in M]
            outputs[label]=tables
            print('chain',label,'observed',list(tables),'expected replace all + common only AutoBot',
                  'draws observed',len(N)-1,'expected 2000',flush=True)
    compare(12,{k:pins(D/k) for k in files}==manifest,True)
    compare(12,set(hits)==checks,True)
    emit('tables16.json',outputs)
    for i in sorted(checks):print('P',i,'scalar comparisons',hits[i],'observed mismatches 0 expected 0')
    print('chains observed',len(outputs),'expected 16; student recovery HELD; real domain NOT TESTED')
    print('RESULT: PASS')
if __name__=='__main__':run()
