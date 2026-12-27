"""Two-arm total variation bounds. Check analytical endpoints and arbitrary discrete feature laws.
No new measured labels; inputs are existing aggregate fields used in moments.py.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import *
def main():
    ar=json.loads(raw('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json'))
    wr=json.loads(raw('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
    rng=np.random.default_rng(256)
    f('script',sh(Path(__file__).read_bytes()))
    for (tag,_,v,_),delta in zip(read(),[ar['thresholds']['delta_W_mm'],wr['threshold'][1]]):
        P,N=(v[:,4]+v[:,5]).mean(),(v[:,6]+v[:,7]).mean()
        W=P-N
        assert P>N>0 and P>delta>W
        f(tag,'P N W Delta tv necessary sufficient dead-zone ends',P,N,W,delta,(delta-W)/N,delta/P,W/P)
        def cert(pos,neg):
            t=abs(pos-neg).sum(1)/2
            cost=(N*neg-P*pos).clip(min=0).sum(1)
            lo=(P*t-W).clip(min=0);hi=N*t
            assert np.all((cost>=lo-1e-9)&(cost<=hi+1e-9))
            return cost,lo,hi
        unit=np.array([[1.,0.]])
        t=np.linspace(0,1,1001)
        mix=np.stack([1-t,t],axis=1)
        y,l,u=cert(unit,mix);check(y,u)
        y,l,u=cert(mix,unit);check(y,l)
        cert(rng.dirichlet(np.ones(6),size=20000),rng.dirichlet(np.ones(6),size=20000))
        for tv in ([.09,.10,.15] if tag=='AB' else [.10,.26,.43]):
            f('t',tv,'optimal excess over N6, sharp endpoints',max(W,P*tv),W+N*tv)
        f('checked 1001 endpoints both sides and 20000 synthetic pairs of finite laws')
if __name__=='__main__':main()
