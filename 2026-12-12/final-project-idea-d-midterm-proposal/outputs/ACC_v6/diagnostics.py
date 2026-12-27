"""Post-selection diagnostics. No values are written to the primary results."""
from experiment import *
def main():
    sel=pd.read_csv(RES/'selected.csv')
    boundary=[]; robustness=[]; steps=[]
    for _,row in sel.iterrows():
        key=row.tune
        ts=np.array([p['nominal']]) if key=='N' else tau
        for k in np.r_[np.arange(1.50,4.01,.25),5.,6.,8.,10.]:
            th=np.array([row.h,k,row.kv])
            r,q=margins(th,ts)
            assert min(r)>tol and min(q)>=-tol
            peak=[]
            for lag in ts:
                y=propagate(th,np.full(n,lag),p['dt'],'training')
                peak.append([np.max(np.abs(y[f])) for f in ('e','a','j')])
            e,a,j=np.max(peak,0)
            J=np.dot(p['weights'],np.array([e,a,j])/p['scales'])
            boundary.append(dict(tune=key,h=row.h,kp=k,kv=row.kv,peak_e=e,peak_a=a,peak_j=j,J=J))
        for dh in (0,.05):
            for dv in [-.05,-.01,0,.01,.05]:
                th=np.array([row.h+dh,row.kp,row.kv*(1+dv)])
                r,q=margins(th,ts)
                robustness.append(dict(tune=key,delta_h=dh,rel_kv=dv,routh=min(r),Qmin=min(q),
                    feasible=min(r)>tol and min(q)>=-tol,peak_freq=abs(transfer(th,ts,w)).max()))
        th=np.array([row.h,row.kp,row.kv])
        for lag in (tau[:-1]+tau[1:])/2:
            tv=np.full(n,lag)
            a=propagate(th,tv,p['dt']); b=propagate(th,tv,p['verify_dt'])
            sa,_=summarize(a,th,tv,{});sb,_=summarize(b,th,tv,{})
            steps.append(dict(tune=key,tau=lag,v_min_fine=sb['v_min'],max_dv_error=abs(a['dv']-b['dv'][::2]).max(),
               delta_peak=abs(sa['tail_peak']-sb['tail_peak']),delta_L2=abs(sa['tail_L2']-sb['tail_L2']),
               delta_min_gap=abs(sa['gap_min']-sb['gap_min']),delta_peak_j=abs(sa['j_peak']-sb['j_peak'])))
    print(dump('posthoc_kp',boundary).round(6).to_string(index=False))
    print(dump('posthoc_margin',robustness).round(8).to_string(index=False))
    print(dump('mismatch_convergence',steps).max(numeric_only=True))
if __name__=='__main__':main()
