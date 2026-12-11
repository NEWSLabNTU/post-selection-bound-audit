import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
import json
pi=np.pi
P=dict(m=1900,g=9.807,C=60000,re=.305,rs=.29,rho=1.2,Cd=.3,A=1.6+.00056*(1900-765),Iw=1,R=.867,d=3.31,MAX=.1843,patm=101325,Rair=287.04,T=298,Vm=.0027,Ve=.0038,Ie=14.54,cT=498636)
def engine(y,a):
 m,w=y
 eta=(24.5*w-3.1e4)*m*m+(-.167*w+222)*m+(8.1e-4*w+.352)
 mo=P['Ve']/(4*pi*P['Vm'])*eta*m*w
 mi=P['MAX']*(1-np.cos(a+pi/12))*(1-np.exp(9*(m*P['Rair']*P['T']/P['Vm']/P['patm']-1)))
 te=P['cT']*mo/w-(.001056*w+1.46)
 return np.array([mi-mo,te/P['Ie']]),te
def car(y,te):
 x,v,wf,wr=y; vf=.305*wf; vr=.305*wr
 ff=60000*(vf-v)/max(vf,v); fr=60000*(vr-v)/max(vr,v)
 trr=.0015*1900*9.807
 return np.array([v,(ff+fr-.5*1.2*.3*P['A']*v*v)/1900,(.867*3.31*te-ff*.305-trr),(-fr*.305-trr)])
def sol(f,y,end,dt):
 t=np.linspace(0,end,round(end/dt)+1)
 r=solve_ivp(f,[0,end],y,t_eval=t,method='Radau',rtol=1e-10,atol=1e-12)
 assert r.success and np.isfinite(r.y).all(); return r
res={}
e=sol(lambda t,y:engine(y,pi/4+(pi/4-pi/12)*np.cos(t))[0],[.00032,2*pi*1000/60],100,.1)
te=np.array([engine(y,0)[1] for y in e.y.T]); res['P1']={'rpm_range':(e.y[1]*60/(2*pi)).tolist()[::1000], 'rpm_minmax':[float(e.y[1].min()*60/(2*pi)),float(e.y[1].max()*60/(2*pi))],'torque_minmax':[float(te.min()),float(te.max())]}
print('P1',res['P1'],flush=True)
v0=[0,2.5,2.5/.305,2.5/.305]
v=sol(lambda t,y:car(y,300 if t<150 else 0),v0,250,.1)
res['P2']={'x_end':v.y[0,-1],'v_max':v.y[1].max(),'v_end':v.y[1,-1]}; print('P2',res['P2'],flush=True)
def comb(t,y):
 ed,te=engine(y[4:],pi/8); return np.r_[car(y[:4],te),ed]
c=sol(comb,v0+[.00032,2*pi*1000/60],250,.1)
res['P3']={'v_end':c.y[1,-1],'te_end':engine(c.y[4:,-1],pi/8)[1],'ma_end':c.y[4,-1],'rpm_end':c.y[5,-1]*60/(2*pi),'v_max':c.y[1].max()};print('P3',res['P3'],flush=True)
def cmd(t):return .5*(4*pi/180)*(np.tanh((t-.8)/.08)-np.tanh((t-3.6)/.08))
def servo(t,y):
 d,dv,z=y; err=cmd(t)-d; road=3*(2<=t<2.35); tm=150*err+250*z-4*dv
 return [dv,(tm-road-.35*dv-8*d)/.055,err]
s=sol(servo,[0,0,0],5.5,.002); er=cmd(s.t)-s.y[0]
res['servo']={'rms_deg':float(np.sqrt(np.mean(er**2))*180/pi),'max_deg':float(np.max(np.abs(er))*180/pi),'poles':[str(x) for x in np.roots([.055,4.35,158,250])]}
res['EPS']={str(k):{'G':(g:=.35+3.65*np.exp(-((k/3.6)/12)**2)),'driver':10/(1+g),'motor':10*g/(1+g)} for k in [5,100]}
print('servo',res['servo'],flush=True); print('EPS',res['EPS'],flush=True)
Path('audit_tmp/independent_results.json').write_text(json.dumps(res,indent=2))
np.savez('audit_tmp/trajectories.npz',te=e.t,ye=e.y,tv=v.t,yv=v.y,tc=c.t,yc=c.y,ts=s.t,ys=s.y)
