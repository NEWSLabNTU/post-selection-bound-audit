"""29P item 2. One inherited skew fixture. No parameter override or search over fixtures."""
from pathlib import Path
import sys,time,datetime
import numpy as np
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root.parent.parent)]
from check_scope import sha,check,rec,inputs,work
def lock():
    for line in (rec/'lock.txt').read_text('utf8').splitlines():
        f,h=line.split()
        check(f,sha(root/f),h)
    for i,f,h in inputs():check('input '+str(i),sha(f),h)
lock()
import fixtures
import paired_b3 as B
import pending04 as T
import reference04 as R
seeds=(20261006,20261007,20261008)
cols=('scoring','shape','question1','change','gate','question2','shape_limit','second_limit')
tol=1e-8
def compare(x,y,what):
    T.close(49,what,x,y,tol)
def identities(v,what):
    s,h,q,c,g,p,a,b=v.T
    for name,error in [('sum one',abs(s+h-q)),('sum two',abs(c+g-p)),('shape excess',abs(h)-a),('second excess',abs(p)-b)]:
        peak=float(error.max())
        T.log(49,what+' '+name,peak,'<=1e-8 mm',peak<=tol)
def norm(d):
    return np.hypot(d[...,0],d[...,1]).mean(axis=-1)*1000
def check_grid(rows,win,label):
    # Observe the already returned candidate list. The implementation has chosen before this callback.
    by=[max(r['U'] for r in rows if r['kappa']==k) for k in (0,1)]
    high=max(by)
    check(label+' candidates',[sum(r['kappa']==k for r in rows) for k in (0,1)],[480,480])
    keep=[r for r in rows if high-r['U']<=B.TOL]
    ref=min(keep,key=lambda r:(r['kappa'],r['lam'],-r['alpha'],r['rate'],r['grid']))
    def pack(row):
        return tuple(row[k] for k in ('kappa','alpha','lam','grid','par','tau','U','rate'))
    check(label+' selection',pack(win),pack(ref))
    check(label+' negative inverted flag',1-win['kappa']==ref['kappa'],False)
    return by
def run_seed(seed,eng):
    z=fixtures.make(460,seed,'skew')
    d=z.d
    check('seed rows',d.n,460)
    B.say('START SLOT',seed,'input hashes',B.digest(z.X),B.digest(z.E),B.digest(d.fold),B.digest(d.repl))
    ref=np.zeros((d.n,8))
    ordinals=np.full((d.n,4),-1,dtype=np.int64)
    k_by_row=np.full(d.n,-1,dtype=np.int64)
    gates=np.zeros((d.n,2),dtype=bool)
    choices=[]
    seen=[]
    confirm=T.companions(B,eng)
    def trace(c,a,t,pairs,cand,desc,o,odd):
        ix=np.flatnonzero(d.repl & (d.fold==a))
        chosen=o.chosen[a][0]
        k=int(chosen['kappa'])
        label=str(seed)+' fold '+str(a)
        by=check_grid(cand[0][0],chosen,label+' 201')
        byodd=check_grid(cand[1][0],odd.chosen[a][0],label+' 101')
        print('Q CHOICE',seed,a,'201',k,'101',odd.chosen[a][0]['kappa'],'levels U',by,byodd,'eligible',len(ix),flush=True)
        choices.append([a,k,odd.chosen[a][0]['kappa'],*by,*byodd,chosen['alpha'],chosen['lam'],chosen['tau'],chosen['grid'],chosen['U']])
        seen.append(a)
        k_by_row[ix]=k
        A=o.act[0,ix]
        Ap=desc['Ap']
        gates[ix]=np.column_stack([A,Ap])
        ordinals[ix]=desc['keys'].T
        if k:
            # Original, unchanged conditional checks. Direct Q loss, signed envelope and companion path.
            print('NONZERO BEGIN',seed,a,'rows',len(ix),'common digest',desc['shared'],flush=True)
            confirm(c,a,t,pairs,cand,desc,o,odd)
            # One known bad cost on the first selected row of this fold, using the direct-loss predicate.
            K=frozenset([a])
            i=ix[0]
            tr=np.flatnonzero(d.repl & (d.fold!=a))
            donors=sorted(tr,key=lambda v:(abs(d.v0[v]-d.v0[i]),d.window_id[v]))[:201]
            al,la=chosen['alpha'],chosen['lam']
            eps=-c.R[K][donors]+la*c.donor_pred(K,al)[donors]
            cloud=eps-la*c.pred[a,al][i]
            menu=B.deltas(z,i)
            h=R.envelope(cloud,desc['x'][0],menu)
            cost=pairs[0].sc[1,chosen['par'],i]-o.score[0,i]
            def accepted(x):
                return bool(h.delta<=.001 and h.lo-1e-6<=x<=h.hi+1e-6 and abs(x-h.c)<=1e-6)
            print('47 first-row costs',label,float(cost),float(h.c),'bound',float(h.lo),float(h.hi))
            check('47 observed on selected path',accepted(cost),True)
            check('47 negative cost plus 1 mm',accepted(cost+1.),False)
            print('NONZERO END',seed,a,'rows',len(ix),flush=True)
        # Rebuild the two totals and both executed displacement bounds from selected actions.
        u=-c.R[frozenset([a])][ix]
        D=np.stack([B.deltas(z,i)[ordinals[i]] for i in ix])
        G=norm(u)[:,None]-norm(u[:,None]-D)
        q,s,n,p=G.T
        m=A.astype(float)
        b=Ap.astype(float)
        ref[ix]=np.column_stack([m*(s-n),m*(q-s),m*(q-n),m*(q-p),(m-b)*p,
            m*q-b*p,m*norm(D[:,0]-D[:,1]),norm(m[:,None,None]*D[:,0]-b[:,None,None]*D[:,3])])
    result=B.calculate(z,eng,trace=trace)
    check('outer sequence',seen,list(range(5)))
    actual=np.column_stack([result.stats[k] for k in cols])
    check('kappa propagation',np.array_equal(result.stats['kappaQ'][d.repl],k_by_row[d.repl]),True)
    nz=k_by_row==1
    positive=int(nz.sum())
    cv=dict(rows=positive,active=int(gates[nz,0].sum()),pool=int(gates[nz,1].sum()),
            gate_diff=int(np.count_nonzero(gates[nz,0]!=gates[nz,1])),
            positive_shape=int(np.count_nonzero(actual[nz,6]>0)),positive_second=int(np.count_nonzero(actual[nz,7]>0)))
    print('COVERAGE',seed,cv,'Q 201',[int(row[1]) for row in choices],'Q 101',[int(row[2]) for row in choices])
    for j,key in enumerate(cols):compare(actual[:,j],ref[:,j],str(seed)+' windows '+key)
    identities(actual,str(seed)+' windows')
    if positive:
        identities(actual[nz],str(seed)+' selected windows')
    with (rec/('seed_%d.npz'%seed)).open('xb') as f:
        np.savez_compressed(f,seed=seed,fold=d.fold,eligible=d.repl,choices=np.array(choices),gates=gates,
                 ordinals=ordinals,kappa=k_by_row,cols=np.array(cols),actual=actual,reference=ref,
                 cost=result.stats['menu_cost'],nearest=result.stats['q'])
    B.say('COMPLETE SLOT',seed,'checksum',sha(rec/('seed_%d.npz'%seed)))
    return result,ref,positive
def draws(cells,refs):
    bands=B.bands(cells)
    # PCG64 paired indices, with the original same-key mask. Explicit indexing avoids the count-matrix path.
    ids=np.random.Generator(np.random.PCG64(20261115)).integers(0,460,(2000,460))
    check('49 draw order',bands.draw,B.digest(ids))
    ix=np.vstack([np.arange(460),ids])
    mask=cells[0].repl
    numer=np.stack(refs).mean(axis=0)[ix].sum(axis=1)
    check('49 replaceable denominators',np.array_equal(bands.denom,mask[ix].sum(1)),True)
    output=dict(draws=ids,cols=np.array(cols),denom=bands.denom)
    for name,batch,counts in [('eligible',bands.rep,mask[ix].sum(1)),('all',bands.allrep,np.full(2001,460))]:
        values=np.column_stack([batch[k] for k in cols])
        oracle=numer/counts[:,None]
        for j,key in enumerate(cols):compare(values[:,j],oracle[:,j],name+' point and draws '+key)
        identities(values,name+' point and draws')
        print('49 positive limits',name,(values[1:,6:]>0).sum(0).tolist(),'of',len(ids))
        print('49 nonzero totals',name,(abs(values[1:,[2,5]])>tol).sum(0).tolist(),'of',len(ids))
        output[name]=values
        output[name+'_reference']=oracle
    corrupt=output['eligible'].copy()
    corrupt[1,5]+=1.
    broken=np.flatnonzero(abs(corrupt[:,5]-corrupt[:,3]-corrupt[:,4])>tol).tolist()
    check('49 negative one altered total',broken,[1])
    with (rec/'paired.npz').open('xb') as f:np.savez_compressed(f,**output)
    print('49 paired output',sha(rec/'paired.npz'))
def main():
    begin=time.perf_counter()
    check('one fresh run',list(rec.glob('start*')),[])
    with (rec/'started.txt').open('x',encoding='utf8') as f:
        print(datetime.datetime.now().astimezone().isoformat(),sha(Path(__file__)),file=f)
    B.bind(['fixtures.py','paired_b3.py','base.py','worker.ps1','Kernel.cs','pending04.py','reference04.py'])
    check('utility tie tolerance',float(B.TOL),1e-6)
    with B.Engine() as eng:
        slots=[run_seed(seed,eng) for seed in seeds]
    cells,refs,counts=zip(*slots)
    print('SELECTED Q1 rows',counts,'total',sum(counts),'eligible',sum(int(v.repl.sum()) for v in cells))
    if sum(counts):
        draws(cells,refs)
    else:
        print('GAP no selected nonzero Q. No conditional coverage, no substitute run.')
    lock()
    B.say('COMPLETE skew','elapsed seconds',time.perf_counter()-begin,'certificates',eng.count,'max gap mm',eng.gap)
if __name__=='__main__':main()
