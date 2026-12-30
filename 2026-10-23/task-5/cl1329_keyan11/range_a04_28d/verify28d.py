"""28D PC-only artificial inputs. No data-file interface or dependency on old experiments."""
import sys,hashlib,json
from pathlib import Path
from dataclasses import replace
from math import pi,sqrt
from datetime import datetime,timezone
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import history28d as h
from summary28d import aggregate
def ck(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def equal(x,y):
    if type(y) is list:
        return type(x) is list and len(x)==len(y) and all(equal(a,b) for a,b in zip(x,y))
    if y is None:return x is None
    if type(y) is int:return type(x) is int and x==y
    return type(x) in (int,float) and abs(x-y)<=1.e-9
def number(name,x,y):
    print(name,'observed',x,'expected',y)
    if not equal(x,y):raise SystemExit(1)
def reject(name,code,action):
    try:action()
    except h.Invalid as e:actual=str(e)
    else:actual='ACCEPTED'
    ck(name,actual,code)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def report(b):
    return json.loads(aggregate(*b))
def rowchange(b,i,**changes):
    c,w,m=b
    return c,w[:i]+(replace(w[i],**changes),)+w[i+1:],m
def menuchange(b,i,**changes):
    c,w,m=b
    return c,w,m[:i]+(replace(m[i],**changes),)+m[i+1:]
def womd(model='AutoBot'):
    a=[]; windows=[]; menus=[]
    for i,(n,s,g,last,eligible) in enumerate(zip(
        (14,15,15,31,32,32,0),(0.,.049,.05,.5,5.,None,4.),
        (0.,1.,2.,3.,4.,-2.,None),(1.,2.,5.,10.,20.,21.,None),
        (False,True,False,None,True,None,False))):
        roster=tuple('object#'+str(j) for j in range(n))
        r=h.Ref('scene#'+str(i),'vehicle#self',roster)
        a.append(r)
        grid=(-1.5,-1.,-.5,0.)
        pose=tuple((8.*t+.5*g*t*t,0.,0.) for t in grid) if g is not None else (None,None,None,(0.,0.,None))
        pool=tuple((key,((last+j,0.),)*4) for j,key in enumerate(roster))
        windows.append(h.Window(r.key,r.ego,grid,pose,s,pool))
        legal=None if eligible is None else ((roster[0],roster[-1]),) if eligible else ()
        menus.append(h.Menu(r.key,'WOMD',model,n,roster[:14],roster[14:],legal))
    return h.Contract('WOMD',model,.5,4,tuple(a)),tuple(windows),tuple(menus)
def dev():
    rr=[];ww=[];mm=[]
    # All on the same raw count, but discrete record and day coverage.
    for i in range(101):
        ids=tuple('object#'+str(j) for j in range(15))
        r=h.Ref('dev#'+str(i),'vehicle#self',ids,'record#'+str(i//2),'day#'+str(i//2))
        rr.append(r)
        times=tuple((j-20)*.1 for j in range(21))
        pose=tuple(h.from_cl162(10*t,0.,0.,1.) for t in times)
        # At index 18 ego x=-2, object x=-2. At 19 ego x=-1, object x=3.
        # Object is invalid at anchor. Fixed-origin last=3 min=2. Synchronous last=4 min=0.
        obj=(None,)*18+((-2.,0.),(3.,0.),None)
        pool=tuple((key,obj if j==0 else ((9.,0.),)*21) for j,key in enumerate(ids))
        ww.append(h.Window(r.key,r.ego,times,pose,float(i if i<99 else i-1),pool))
        mm.append(h.Menu(r.key,'nuPlan_dev','AutoBot',15,ids[:14],ids[14:],((ids[0],ids[-1]),)))
    return h.Contract('nuPlan_dev','AutoBot',.1,21,tuple(rr)),tuple(ww),tuple(mm)
def p1():
    c,w,m=b=womd()
    # An artificial future sidecar is never an input to the computation.
    def fake(pair):
        return aggregate(*pair[0])
    ck('1.future sidecar',digest(fake((b,(500.,7.)))),digest(fake((b,(-88.,7.)))))
    reject('1.mixed source','history-only',lambda:aggregate(replace(c,history_only=False),w,m))
    reject('1.future time','clock',lambda:aggregate(*rowchange(b,0,seconds=(-1.5,-1.,-.5,.5))))
    reject('1.step mismatch','clock',lambda:aggregate(replace(c,tick_s=1.),w,m))
    reject('1.invalid anchor','anchor',lambda:aggregate(*rowchange(b,0,pose=w[0].pose[:-1]+(None,))))
    straight=h.measures(c,c.ordered[2],w[2])
    number('1.linear',list(straight[:5]),[.05,2.,0.,0.,0.])
    number('1.braking',list(h.measures(c,c.ordered[5],w[5])[1:3]),[2.,2.])
    wrong=list(straight[:5]);wrong[1]*=1000
    ck('1.wrong acceleration unit',equal(wrong,[.05,2.,0.,0.,0.]),False)
    # Quarter circles centred at (-1,0) rotated in a fixed map; constant heading offset.
    circ=((-1.,1.,.75*pi),(-2.,0.,-.75*pi),(-1.,-1.,-.25*pi),(0.,0.,.25*pi))
    def motion(t):
        return list(h.measures(c,c.ordered[0],replace(w[0],pose=t))[1:5])
    number('1.circle wrap',motion(circ),[0.,0.,pi,2*sqrt(2)*pi])
    bad=motion(circ);bad[2]=bad[2]*180/pi
    ck('1.degree rate instead of radians',equal(bad,[0.,0.,pi,2*sqrt(2)*pi]),False)
    number('1.gap no bridge',motion((circ[0],None,circ[2],circ[3])),[None,None,pi,2*sqrt(2)*pi])
    number('1.missing headings',motion(tuple((x,y,None) for x,y,t in circ)),[0.,0.,None,None])
    number('1.short',list(h.measures(c,c.ordered[-1],w[-1])[:7]),[4.,None,None,None,None,None,None])
    cd,wd,md=dev()
    dd=h.measures(cd,cd.ordered[0],wd[0])
    number('1.CL162 metadata speed not last2',dd[0],0.)
    number('1.CL162 last-valid and min',list(dd[5:7]),[3.,2.])
    ck('1.wrong synchronous last',equal([4.,dd[6]],[3.,2.]),False)
    ck('1.wrong synchronous minimum',equal([dd[5],0.],[3.,2.]),False)
    reject('1.wrong origin','origin',lambda:aggregate(*rowchange(b,0,pose=w[0].pose[:-1]+((3.,0.,0.),))))
    empty=((w[0].others[0][0],(None,)*4),)+w[0].others[1:]
    reject('1.empty track','empty-history',lambda:aggregate(*rowchange(b,0,others=empty)))
def p2():
    c,w,m=b=womd()
    a=report(b)
    ck('2.states',a['status_order'],['yes','no','unknown'])
    expected=[[0,0,2,0],[1,1,1,1],[2,1,0,1]]
    ck('2.WOMD exact edges',a['all']['pool_x_status'],expected)
    ck('2.supports',[a[k]['n'] for k in ('all','all_eligible','near','near_eligible')],[7,2,2,1])
    ck('2.rejoin',[[z['all']['n'],z['eligible']['n']] for z in a['by_womd_count']],[[2,0],[3,1],[2,1]])
    ck('2.near strict',a['near']['pool_x_status'],[[0,0,1,0],[1,1,0,0],[2,0,0,0]])
    ck('2.same count different eligibility',[[x.pre_count,x.legal is not None and len(x.legal)>0] for x in m[1:3]],[[15,True],[15,False]])
    ndp=menuchange(womd('NDPNet'),1,legal=())
    ck('2.NDP separate actual menu',report(ndp)['all_eligible']['n'],1)
    ck('2.budget cannot infer',report(menuchange(b,3,legal=()))['all']['pool_x_status']==expected,False)
    reject('2.self included','self',lambda:aggregate(*rowchange(b,0,others=((w[0].ego,w[0].others[0][1]),)+w[0].others[1:])))
    reject('2.early truncation','full-pool',lambda:aggregate(*rowchange(b,4,others=w[4].others[:14])))
    reject('2.pre-count','pre-count',lambda:aggregate(*menuchange(b,4,pre_count=14)))
    reject('2.wrong model','menu-id',lambda:aggregate(*menuchange(b,0,model='NDPNet')))
    reject('2.impossible swap','action',lambda:aggregate(*menuchange(b,1,legal=((m[1].selected[0],m[1].selected[1]),))))
    dc,dw,dm=dev()
    nu=report((dc,dw,dm))
    ck('2.nuPlan raw count',nu['all']['pool_x_status'],[[15,101,0,0]])
    ck('2.no WOMD split','by_womd_count' in nu,False)
    reject('2.wrong split','cell',lambda:aggregate(replace(dc,domain='nuPlan_other'),dw,dm))
def p3():
    c,w,m=b=womd()
    a=report(b)['all']; v=a['metrics']
    ck('3.valid and missing',[[z['valid'],z['missing']] for z in
       [v[k] for k in ('speed','long_peak','brake','yaw_abs','lateral_peak','nearest_last','nearest_min','pool_count')]],
       [[6,1]]*7+[[7,0]])
    q=[0.,.05,.25,1.25,2.,2.75,3.75,3.95,4.]
    number('3.linear quantiles',v['long_peak']['q'],q)
    wrong=q[:];wrong[1]=0.
    ck('3.nearest rank wrong',equal(v['long_peak']['q'],wrong),False)
    ck('3.speed edges',v['speed']['speed_bins_n'],[3,2,1])
    number('3.speed shares',v['speed']['speed_bins_share'],[.5,1./3,1./6])
    for name,expected in [('long_peak',[5,4,2,1]),('brake',[1,1,0,0]),('lateral_peak',[0,0,0,0]),
                          ('nearest_last',[2,3,4,5]),('nearest_min',[2,3,4,5])]:
        ck('3.inclusive '+name,v[name]['threshold_n'],expected)
        number('3.shares '+name,v[name]['threshold_share'],[z/6 for z in expected])
    ck('3.histogram',a['speed_x_peak'],[[1,1,1,0,0,0],[0,0,0,1,0,1],[0,0,0,0,1,0],[0,0,1,0,0,0]])
    ck('3.cumulative',a['speed_x_peak_ge'],[[2,1,0,0],[1,1,1,0],[1,1,1,1],[1,1,0,0]])
    missing=report(menuchange(menuchange(b,1,legal=()),4,legal=()))['all_eligible']['metrics']['long_peak']
    ck('3.undefined',missing['q']+missing['threshold_share'],[None]*13)
    cd,wd,md=dev()
    dv=report((cd,wd,md))['all']['metrics']
    ck('3.top tie',dv['speed']['top1'],dict(windows=3,recordings=2,vehicle_days=2))
    ck('3.top all ties',dv['nearest_last']['top1'],dict(windows=101,recordings=51,vehicle_days=51))
    reject('3.coverage-id','coverage-id',lambda:aggregate(replace(cd,ordered=(replace(cd.ordered[0],vehicle_day=None),)+cd.ordered[1:]),wd,md))
    reject('3.support permutation','identity',lambda:aggregate(c,w[::-1],m))
    reject('3.menu permutation','menu-id',lambda:aggregate(c,w,m[::-1]))
    data=aggregate(*b)
    ck('3.exact summary',digest(aggregate(*b,candidate=data)),digest(data))
    for k,val in [('raw_rows',[1]),('recording_id','record#10'),('restricted','private')]:
        z=json.loads(data);z[k]=val
        bad=json.dumps(z,sort_keys=True,separators=(',',':')).encode('ascii')
        reject('3.no extras '+k,'aggregate-only',lambda:aggregate(*b,candidate=bad))
    for bb in (b,womd('NDPNet'),(cd,wd,md)):
        raw=aggregate(*bb)
        ck('3.no identities '+bb[0].model,any(key in raw for key in
           (b'scene#',b'dev#',b'object#',b'record#',b'day#',b'vehicle#',b'raw_rows',b'restricted')),False)
        print('synthetic aggregate digest',bb[0].domain,bb[0].model,digest(raw))
if __name__=='__main__':
    print('START',datetime.now(timezone.utc).isoformat())
    for fn in (p1,p2,p3):
        fn()
        print(fn.__name__,'RESULT: PASS')
    print('FINISH',datetime.now(timezone.utc).isoformat())
    print('RESULT: PASS')
