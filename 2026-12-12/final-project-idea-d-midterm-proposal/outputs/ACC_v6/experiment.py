"""Reproducible ACC v6. All inputs are in protocol.json. Run from any directory."""
from pathlib import Path
import json, hashlib, sys, platform, time
import numpy as np
import pandas as pd
import scipy
from scipy.io import savemat
from scipy.integrate import solve_ivp
from scipy.ndimage import minimum_filter1d

ROOT = Path(__file__).resolve().parent
RES, DATA = ROOT/'results',ROOT/'data'
for path in (RES, DATA): path.mkdir(exist_ok=True)
settings=(ROOT/'protocol.json').read_bytes()
p=json.loads(settings)
tau=np.array(p['tau'])
n=p['n']; base=p['v0']; L=p['L']; d0=p['d0']; tol=p['tol']; floor=p['den_floor']
groups={'H':np.full(n,p['nominal']),'O':tau,'A':tau[np.array(p['orderA'])-1]}
assert np.array_equal(np.sort(groups['A']),tau) and abs(tau.mean()-p['nominal'])<1e-14
w=np.r_[0,np.logspace(-3,2,4001)]
def dump(name, rows):
    z=pd.DataFrame(rows)
    z.to_csv(RES/(name+'.csv'),index=False,float_format='%.15g',na_rep='NaN')
    return z
def grid(key):
    a,b,c=p[key+'_grid']
    return np.linspace(a,c,round((c-a)/b)+1).round(10)
def margins(th,t):
    h,k,v=th
    a=v+h*k
    # |D|^2-|N|^2 = w^2 Q(w^2); exact minimum of Q on [0, infinity).
    return a-t*k, k*(k*h*h+2*v*h-2)-np.maximum(a-0.5/t,0)**2
def transfer(th,t,omega):
    h,k,v=th
    s=1j*np.atleast_1d(omega)[:,None]
    return (k+v*s)/(k+(v+k*h)*s+s*s+np.asarray(t)*s**3)
def leader(t,case,f=0.):
    if f:
        return p['sine_A']*np.sin(2*np.pi*f*t)*(.5-.5*np.cos(np.pi*np.minimum(t/p['sine_ramp_s'],1.)))
    t0,drop,T,hold,_=p[case]
    def ramp(x):
        z=np.clip(x/T,0.,1.)
        return z-np.sin(2*np.pi*z)/(2*np.pi)
    return drop*(ramp(t-t0-T-hold)-ramp(t-t0))
def propagate(th,tv,dt,case='test',f=0.):
    """Linear RK4 with precomputed stage weights for u(t), u(t+dt/2), u(t+dt)."""
    h,k,v=th
    end=p['sine_end'] if f else p[case][-1]
    t=np.arange(round(end/dt)+1)*dt
    b0=leader(t,case,f); bh=leader(t[:-1]+.5*dt,case,f)
    I=np.eye(n); O=I*0; P=np.diag(np.ones(n-1),-1)-I; D=np.diag(1/tv)
    Z=dt*np.block([[O,P,O],[O,O,I],[k*D,D@(v*P-h*k*I),-D]])
    b=np.zeros(3*n); b[0]=1.; b[2*n]=v/tv[0]
    E=np.eye(3*n); Z2=Z@Z; Z3=Z2@Z
    F=E+Z+Z2/2+Z3/6+Z3@Z/24
    B=dt/6*np.stack([(E+Z+Z2/2+Z3/4)@b,(4*E+2*Z+Z2/2)@b,b])
    inputs=np.column_stack([b0[:-1],bh,b0[1:]])@B
    Y=np.zeros((len(t),3*n))
    for i,inc in enumerate(inputs): Y[i+1]=F@Y[i]+inc
    r,x,a=np.hsplit(Y,3)
    x=np.column_stack([b0,x])
    e=r-h*x[:,1:]
    u=k*e-v*np.diff(x,axis=1)
    return dict(t=t,dv=x,gap=d0+base*h+r,e=e,a=a,u=u,j=(u-a)/tv)
def tune():
    regular=grid('kv')
    gains=np.unique(np.r_[regular,.5/p['nominal'],.5/tau.max()])
    cand=np.stack(np.meshgrid(grid('h'),grid('kp'),gains,indexing='ij'),axis=-1).reshape(-1,3)
    screens=pd.DataFrame(cand,columns=['h','kp','kv'])
    screens['regular']=np.isin(cand[:,2],regular)
    chosen={}; costs=[]; design=[]; winners=[]
    for key,ts in [('N',np.array([p['nominal']])),('C',tau)]:
        r,q=margins(cand.T[:,:,None],ts[None,:])
        passed=(r.min(1)>tol)&(q.min(1)>=-tol)
        screens['routh_'+key]=r.min(1); screens['Q_'+key]=q.min(1); screens['pass_'+key]=passed
        if not passed.any(): raise ValueError('No feasible design for '+key)
        h=cand[passed,0].min()
        regular_h=cand[passed & screens.regular,0].min()
        pool=cand[passed & (cand[:,0]==h)]
        print(key,'feasible',passed.sum(),'of',len(cand),'minimum h',h,'shortlist',len(pool),flush=True)
        per=[]
        for th in pool:
            peaks=[]
            for lag in ts:
                y=propagate(th,np.full(n,lag),p['dt'],'training')
                pk=[np.max(np.abs(y[c])) for c in ('e','a','j')]
                peaks.append(pk)
                design.append([key,*th,lag,*pk])
            peak=np.max(peaks,0)
            J=np.dot(p['weights'],peak/np.array(p['scales']))
            per.append([*th,*peak,J])
            costs.append([key,*per[-1]])
        best=min(a[-1] for a in per)
        row=min((a for a in per if a[-1]<=best+tol),key=lambda a:(a[1],a[2]))
        chosen[key]=np.array(row[:3])
        winners.append([key,*row,d0+base*h,L+d0+base*h,1000/(L+d0+base*h),len(cand),passed.sum(),len(pool),regular_h])
    dump('screen',screens)
    fields=['tune','h','kp','kv','peak_e','peak_a','peak_j','J']
    dump('tuning_by_lag',pd.DataFrame(design,columns=fields[:4]+['tau']+fields[4:-1]))
    dump('shortlist',pd.DataFrame(costs,columns=fields))
    print(dump('selected',pd.DataFrame(winners,columns=fields+['gap0','pitch0','veh_km0','candidates','feasible','shortlisted','min_h_regular'])).to_string(index=False),flush=True)
    return chosen


def ratio(x,z):
    return np.divide(x,z,out=np.full(np.shape(x),np.nan,dtype=float),where=np.abs(z)>floor)
def summarize(Y,th,tv,label):
    t,x,g,e,a,j=(Y[i] for i in ['t','dv','gap','e','a','j'])
    dt=t[1]; vs=base+x[:,1:]; h,k,v=th
    def window(x,T):
        m=round(T/dt)
        assert abs(m*dt-T)<1e-12
        valid=minimum_filter1d(vs,m+1,axis=0,origin=m//2)[m:]>p['iso_min_speed']
        return (x[m:]-x[:-m])/T,valid
    aa,ma=window(vs,p['acc_window']); jj,mj=window(a,p['jerk_window'])
    def pk(z):return np.max(np.abs(z),0)
    def norm(z):return np.sqrt(np.trapezoid(z*z,t,axis=0))
    def rms(z):return norm(z)/np.sqrt(t[-1])
    def avg(z):return np.trapezoid(z,t,axis=0)/t[-1]
    def covered(z,m):
        r=np.max(np.where(m,np.maximum(z,0),-np.inf),axis=0)
        return np.where(m.any(0),r,np.nan)
    peak=pk(x); energy=norm(x)
    full=dict(**label,h=h,kp=k,kv=v,gap0=d0+h*base,pitch0=L+d0+h*base)
    metrics=dict(i=np.arange(1,n+1),tau=tv,v_min=vs.min(0),v_max=vs.max(0),
        dv_peak=peak[1:],dv_L2=energy[1:],adj_peak=ratio(peak[1:],peak[:-1]),
        adj_L2=ratio(energy[1:],energy[:-1]),from0_peak=ratio(peak[1:],peak[0]),
        from0_L2=ratio(energy[1:],energy[0]),e_rms=rms(e),e_peak=pk(e),
        gap_min=g.min(0),gap_min_s=t[g.argmin(0)],gap_mean=avg(g),
        a_max=a.max(0),a_min=a.min(0),a_rms=rms(a),j_max=j.max(0),j_min=j.min(0),j_rms=rms(j),
        a2_pos=covered(aa,ma),j1_neg=covered(-jj,mj),
        windows_a2=ma.shape[0],windows_j1=mj.shape[0],invalid_a2=(~ma).sum(0),invalid_j1=(~mj).sum(0),
        a2_over=((aa>p['acc_ref'])&ma).sum(0),j1_over=((-jj>p['negjerk_ref'])&mj).sum(0))
    df=pd.DataFrame({**full,**metrics})
    q,idx=np.unravel_index(g.argmin(),g.shape)
    mean=g.mean(1); pitch=mean+L; length=(n+1)*L+n*mean
    S=dict(**full,v_min=vs.min(),adj_peak_max=df.adj_peak.max(),adj_L2_max=df.adj_L2.max(),
       tail_peak=df.from0_peak.iloc[-1],tail_L2=df.from0_L2.iloc[-1],e_peak=df.e_peak.max(),
       e_peak_i=int(df.e_peak.idxmax()+1),e_rms=np.sqrt(np.mean(df.e_rms**2)),
       gap_min=g[q,idx],gap_i=idx+1,gap_s=t[q],a_peak=pk(a).max(),j_peak=pk(j).max(),
       a_rms=np.sqrt(np.mean(df.a_rms**2)),j_rms=np.sqrt(np.mean(df.j_rms**2)),
       a2_pos=df.a2_pos.max(),j1_neg=df.j1_neg.max(),invalid_a2=df.invalid_a2.sum(),invalid_j1=df.invalid_j1.sum(),
       a2_over=df.a2_over.sum(),j1_over=df.j1_over.sum(),gap_mean=avg(mean),pitch_mean=avg(pitch),
       length_mean=avg(length),length0=length[0],length_min=length.min(),length_max=length.max(),
       veh_km_mean=avg(1000/pitch),veh_km0=1000/pitch[0])
    return S,df
def harmonic(y,th,tv,f,label):
    keep=(y['t']>=p['fit_from']) & (y['t']<p['sine_end'])
    phi=2*np.pi*f*y['t'][keep]; x=y['dv'][keep]
    D=np.stack([np.ones_like(phi),np.sin(phi),np.cos(phi)],1)
    fit=np.linalg.lstsq(D,x,rcond=None)[0]; b=fit[1]+1j*fit[2]
    G=transfer(th,tv,2*np.pi*f)[0]; H=np.cumprod(G)
    m=np.abs(b[:-1])>floor
    R=np.divide(b[1:],b[:-1],where=m,out=np.full(n,np.nan+0j)); W=b[1:]/b[0]
    out=dict(**label,i=np.arange(1,n+1),tau=tv,amp_in=np.abs(b[:-1]),amp_out=np.abs(b[1:]),
             fit_rms=np.sqrt(np.mean((x-D@fit)**2,0))[1:])
    for s,r,z in [('adj',R,G),('from0',W,H)]:
        for field,val in [('gain',abs(r)),('gain_theory',abs(z)),('phase_deg',np.angle(r,deg=True)),
            ('phase_theory_deg',np.angle(z,deg=True)),('gain_error',abs(abs(r)-abs(z))),
            ('phase_error_deg',np.where(abs(b[1:])>floor,abs(np.angle(r/z,deg=True)),np.nan)),
            ('complex_error',abs(r-z))]:out[s+'_'+field]=val
    return pd.DataFrame(out)
def position_check(th,tv,y):
    # Independent ODE on absolute positions, including direct integration of x0.
    h,k,v=th
    def rhs(t,Y):
        pos=Y[:n+1]; vel=Y[n+1:2*n+1]; acc=Y[2*n+1:]
        speeds=np.r_[base+leader(t,'test'),vel]
        e=-np.diff(pos)-L-d0-h*vel
        return np.r_[speeds,acc,(k*e-v*np.diff(speeds)-acc)/tv]
    init=np.r_[-(L+d0+h*base)*np.arange(n+1),np.full(n,base),np.zeros(n)]
    r=solve_ivp(rhs,(0.,y['t'][-1]),init,method='DOP853',t_eval=y['t'],rtol=2e-12,atol=1e-13,max_step=.1)
    assert r.success
    g=-np.diff(r.y[:n+1].T,axis=1)-L
    return dict(dop_gap=np.max(abs(g-y['gap'])),dop_speed=np.max(abs(r.y[n+1:2*n+1].T-base-y['dv'][:,1:])),
                dop_a=np.max(abs(r.y[2*n+1:].T-y['a'])))


def spectrum(sel):
    poles=[]; peaks=[]; maps=[]; products=[]
    for key,th in sel.items():
        h,k,v=th
        for t0 in np.unique(np.r_[tau,(tau[:-1]+tau[1:])/2]):
            a=v+k*h
            roots=np.roots([t0,1,a,k]); r,q=margins(th,t0)
            z=abs(transfer(th,t0,w)[:,0]); m=z.argmax()
            row=dict(tune=key,tau=t0,routh=r,Qmin=q,alpha=roots.real.max(),gain_grid=z[m],omega_grid=w[m],
                     pass_analytic=(r>tol and q>=-tol))
            for i,rt in enumerate(roots,1):
                row[f'real{i}']=rt.real;row[f'imag{i}']=rt.imag
            poles.append(row)
        for h0 in grid('h'):
            for t0 in tau:
                r,q=margins((h0,k,v),t0)
                z=abs(transfer((h0,k,v),t0,w)[:,0])
                maps.append(dict(tune=key,h=h0,kp=k,kv=v,tau=t0,routh=r,Qmin=q,gain_grid=z.max()))
        for g,tv in groups.items():
            G=transfer(th,tv,w); H=G.cumprod(1)
            for ix in range(n):
                z=abs(G[:,ix]); l=abs(H[:,ix])
                peaks.append(dict(tune=key,group=g,i=ix+1,tau=tv[ix],adj_max=z.max(),adj_omega=w[z.argmax()],
                                  prefix_max=l.max(),prefix_omega=w[l.argmax()]))
            products.append(dict(name=g+key,G=G,H=H))
    dump('poles',poles);dump('frequency_peaks',peaks);dump('headway_sweep',maps)
    savemat(DATA/'frequency.mat',dict(omega=w,**{z['name']:dict(G=z['G'],H=z['H']) for z in products}),do_compression=True)
def run():
    start=time.perf_counter()
    print('protocol',hashlib.sha256(settings).hexdigest(),'Python',sys.version,'numpy',np.__version__,
          'scipy',scipy.__version__,'pandas',pd.__version__,platform.platform(),flush=True)
    sel=tune()
    spectrum(sel)
    main=[]; cars=[]; harmonics=[]; checks=[]; reorder=[]; mismatch=[]; cross=[]
    auxcars=[]; fkeys=[0]+p['sine_Hz']
    for key,th in sel.items():
        for f in fkeys:
            raw={}; tag='pulse' if f==0 else 'sine_%03d'%round(f*100)
            for g,tv in groups.items():
                label=dict(group=g,tune=key,case=tag,Hz=f)
                Y=propagate(th,tv,p['dt'],f=f); Z=propagate(th,tv,p['verify_dt'],f=f)
                S,car=summarize(Y,th,tv,label); R,cf=summarize(Z,th,tv,label)
                main.append(S);cars.append(car);raw[g]=Y
                err={k:np.max(abs(Y[k]-Z[k][::2])) for k in ['dv','gap','e','a','j']}
                for name in ['adj_peak_max','adj_L2_max','tail_peak','tail_L2','e_peak','e_rms','gap_min',
                             'a_peak','j_peak','a2_pos','j1_neg','v_min','veh_km_mean']:
                    err['diff_'+name]=abs(S[name]-R[name])
                if f:
                    H=harmonic(Y,th,tv,f,label); H2=harmonic(Z,th,tv,f,label)
                    harmonics.append(H)
                    err['diff_gain']=abs(H.adj_gain-H2.adj_gain).max()
                    err['diff_phase_deg']=abs((H.adj_phase_deg-H2.adj_phase_deg+180)%360-180).max()
                else:
                    err.update(position_check(th,tv,Y))
                    assert np.max(abs(Y['dv'][Y['t']<=p['test'][0]]))<1e-13
                checks.append(dict(**label,**err))
                assert np.isfinite(Y['j']).all()
                # Exact raw records; the lossless sine files can be rebuilt by run().
                savemat(DATA/f'{g}{key}_{tag}.mat',dict(**Y,theta=th,tau=tv,v0=base,L=L,d0=d0,Hz=f),
                        do_compression=True)
            dif=abs(raw['O']['dv'][:,1:]-raw['A']['dv'][:,1:])
            rec=dict(tune=key,case=tag,Hz=f,tail_max=dif[:,-1].max(),interior_max=dif[:,:-1].max(),
                 interior_i=dif[:,:-1].max(0).argmax()+1,local_gap_max=abs(raw['O']['gap']-raw['A']['gap']).max(),
                 local_e_max=abs(raw['O']['e']-raw['A']['e']).max())
            reorder.append(rec)
            print(key,tag,'max O/A tail residual',rec['tail_max'],'max interior',rec['interior_max'],flush=True)
        for t0 in (tau[:-1]+tau[1:])/2:
            tv=np.full(n,t0)
            Y=propagate(th,tv,p['dt'])
            S,D=summarize(Y,th,tv,dict(group='M',tune=key,case='mismatch',tau_uniform=t0,Hz=0.))
            r,q=margins(th,t0)
            gain=abs(transfer(th,t0,w)).max()
            S.update(routh=r,Qmin=q,adj_freq_max=gain,tail_freq_max=gain**n)
            mismatch.append(S);auxcars.append(D)
        alt=sel['C' if key=='N' else 'N'].copy();alt[0]=th[0]
        code='h'+key+'_k'+('C' if key=='N' else 'N')
        for g,tv in groups.items():
            Y=propagate(alt,tv,p['dt'])
            S,D=summarize(Y,alt,tv,dict(group=g,tune=code,case='cross',Hz=0.))
            S.update(Qmin=margins(alt,tv)[1].min(),adj_freq_max=abs(transfer(alt,tv,w)).max())
            cross.append(S);auxcars.append(D)
    allrows=dump('main',main)
    print(dump('pulse_matrix',allrows[allrows.Hz==0]).to_string(index=False))
    dump('vehicles',pd.concat(cars)); B=dump('sine_fit',pd.concat(harmonics))
    dump('convergence',checks); T=dump('permutation',reorder);dump('mismatch',mismatch)
    dump('crossed',cross);dump('supplement_vehicles',pd.concat(auxcars))
    assert len(main)==36 and len(B)==270 and len(mismatch)==16 and len(cross)==6
    print('Max tail residual',T.tail_max.max(),'adjacent gain and phase errors',B.adj_gain_error.max(),B.adj_phase_error_deg.max())
    print('Elapsed seconds',round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':run()
