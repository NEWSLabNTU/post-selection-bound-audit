"""Dispatch continuation under the two explicit scope instructions. Do not repeat completed cases."""
import sys,inspect,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import run_c as first
from run_c import M, test, fixtures
from pending04 import np, ex, r, log
def close(prop,item,a,b,eps,want=True):
    print(prop,item,'observed value',a,'reference',b,'want equal',want)
    return test.close(prop,item,a,b,eps,want)

def last_two(impl,eng):
    for i,(factory,expected) in enumerate([(ex.one,[.1388,0]),(ex.two,[0,.0913]),(ex.three,[0,0,.1333]),(ex.four,[.1333,-.6667])]):
        if i < 2: continue  # coordinator: case 1 completed, case 2 held
        evidence=[]
        # Repeated realized targets share deterministic menus and simulated scores.
        cache={}
        for p,e,shared,pool,menu,u,tau in factory():
            key=tuple(impl.digest(v) for v in (p,e,shared,pool,menu))
            if key not in cache:
                center=eng.median((p+e)[None])[0]
                def rank(mu,err):
                    a=eng.score(([0,len(menu),len(menu)],menu),mu[None,None],err[None,None],np.array([0]),False)[0,0]
                    return menu[int(a[3])],bool(a[0]>tau)
                dq,A=rank(p,e)
                ds,_=rank(center,shared)
                dn=menu[np.argmin(r.lengths(menu-center))]
                dp,Ap=rank(p,pool)
                cache[key]=(dq,ds,dn,dp,A,Ap)
            dq,ds,dn,dp,A,Ap=cache[key]
            g=[np.asarray([impl.gain(u,v)/1000]) for v in (dq,ds,dn,dp)]
            ans=impl.contrast(np.array([A]),np.array([Ap]),*g,dq[None],ds[None],dp[None])
            evidence.append([ans[t][0] for t in ('scoring','shape','change','gate')])
        actual=np.mean(evidence,axis=0)
        obs=actual[2:] if i==3 else actual[:len(expected)]
        close(50,'signed display case '+str(i+1),np.round(obs,4),expected,0.)
        if i==2:
            wrong=obs.copy();wrong[-1]=0
            close(50,'negative pool replaced by common',np.round(wrong,4),expected,0.,False)
        if i==3:
            gap=abs(evidence[0][2]+evidence[0][3])
            log(49,'negative use A for both executed displacements',gap,'exceeds wrong zero bound',gap>0)

def main(job):
    start=time.perf_counter()
    first.audit_sources()
    M.bind(['continue_c.py','continue_plan.md','records/b3/resume.txt'])
    for f,h in [('run_c.py','ee42b69297db584a10c88beb8f226b4d335bfe9792781e991e4836de6066729b'),
                ('records/b3/resume.txt','c842f9d45b0d62ecc9b8e5a13282e34849ae86edb5898d4b3e27b804012a45e2'),
                ('records/b3/acceptance.txt','263e188548075ceb977cc8344c875e7caf4cda79a71ff735a52fbedb11bb0af2')]:
        got=M.filehash(M.HERE/f)
        log('binding',f,got,h,got==h)
    M.say('begin independent job',job)
    if job=='draws':
        for f,h in [('timed.json','6a2e0c46435009179d4a467bb9e58ed358bece61b9b391c08dd06575cf1a3400'),
                    ('timed.npz','6eb3e9c23181feeabb323b1b83215d4cfe0d5528ef905b4efdecee3cb16c25b6')]:
            got=M.filehash(M.REC/'b3'/f)
            log('binding',f,got,h,got==h)
        first.full_draws()
    elif job=='hands':
        original=inspect.getsource(test.hands)
        original=original[original.index('    for i,(factory,expected)'):].rstrip()
        new=inspect.getsource(last_two).split('\n',1)[1].rstrip()
        restored=new.replace('        if i < 2: continue  # coordinator: case 1 completed, case 2 held\n','')
        log(50,'original loop apart from authorized routing',restored==original,True,restored==original)
        with M.Engine() as eng:last_two(M,eng)
    elif job=='worlds':
        with M.Engine() as eng:
            test.worlds(M,eng,fixtures.make)
            M.say('worlds certificates',eng.count,'peak bound mm',eng.gap)
    else:raise ValueError(job)
    M.say('COMPLETE',job,'elapsed seconds',time.perf_counter()-start)
if __name__=='__main__':main(sys.argv[1])
