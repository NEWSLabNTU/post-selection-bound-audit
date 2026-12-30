"""Artificial R9 packets and dedicated PC check. No station entry or legacy reader."""
from pathlib import Path
import sys
import subprocess
import json
import math
from dataclasses import replace
from types import SimpleNamespace as NS

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
import f029 as b
from f029 import ndp as m, np, packet, control

def ck(k,x,expected):
    print(k,'observed',x,'expected',expected,flush=True)
    if x!=expected: raise AssertionError(k)

def reject(k,fn,reason):
    msg='ACCEPT'
    try: fn()
    except ValueError as e: msg=str(e)
    ck(k,msg,reason)

def axis():
    keys={}
    n=0
    while len(keys)<5:
        key='pc29m-new-'+str(n)
        keys.setdefault(m.r.fold(key),key)
        n+=1
    return tuple(keys[i] for i in range(5))+('pc29m-no-action',)

def anchors(keys):
    return tuple(m.Anchor(k,i+11,m.r.fold(k),'pin-new-'+k,tuple(range(32)) if i<5 else (54,),
        (71,) if i<5 else (),(4.,3.,math.pi/2)) for i,k in enumerate(keys))

def project():
    keys=axis()
    aa=anchors(keys)
    hist=[dict(id=a.key,fold=a.fold,slot_ids=a.slots,cand_ids=a.outside,
               N=32 if a.outside else 0,L=len(a.outside),eligible_context=bool(a.outside),
               context=np.arange(18,dtype=float)*i,speed=2.+i) for i,a in enumerate(aa)]
    seeds=[]; packs=[]
    for j,tag in enumerate(m.r9.SEEDS):
        rows=[]; spans=[]; start=20
        cp='sim-m-'+str(tag)
        for i,a in enumerate(aa):
            n=94 if a.outside else 1
            buf=np.zeros(n,dtype=m.r9.ROW)
            buf['ordinal']=np.arange(start,start+n)
            buf['scores'][:,0]=1.
            buf['xy'][...,0]=5.+j
            buf['xy'][...,1]=6.+i
            buf['xy'][32:63,...,0]+=.25
            z=buf.tobytes()
            rows.append((a.key,z))
            slot=dict(id=a.key,slots=list(a.slots),outside=list(a.outside))
            spans.append((a.key,start,n,m.r9.key_hash(slot,tag,'NDPNet',cp,start),m.r.sha(z)))
            start+=n
        seeds.append(m.Seed(tag,cp,'sim-issue-'+cp,tuple(spans)))
        packs.append(m.Packet('new29',tag,cp,'sim-issue-'+cp,iter(rows)))
    proj=m.project(m.Scope('new29','F0-29',aa,tuple(seeds)),hist,tuple(packs))
    return proj,b.link.View('NDPNet','F0-29',m.COLUMNS,keys,tuple(a.pin for a in aa))

def dense():
    # Independent projected geometry. This is not a DenseTNT packet reader.
    aa=anchors(axis())
    groups=[]
    for j in range(3):
        rows=[]
        for i,a in enumerate(aa):
            acts=tuple((k,71) for k in range(1,len(a.slots)))
            nat=b._fixed(np.full((30,2),3000.+1000*j))
            delta=b._fixed(np.full((len(acts),30,2),125.))
            X=b._fixed(np.r_[np.arange(18)*i,(32 if acts else 0)/100.,len(a.outside)/100.,2.+i,np.zeros(8)])
            rows.append(b.intake_h.Item(a.key,a.fold,tuple(range(32,32+len(acts))),acts,nat,delta,X))
        groups.append(tuple(rows))
    cell=b.intake_h.Cell('DenseTNT',m.COLUMNS,axis(),tuple(range(5)),tuple(groups))
    view=b.link.View('DenseTNT','F0-29',m.COLUMNS,axis(),tuple(a.pin for a in aa))
    s0=b._fixed(np.stack([r.native for r in groups[0]])/1000.)
    menus=tuple(b._fixed((r.native+r.delta)/1000.) for r in groups[0])
    return m.Projection(cell,view,s0,menus),view

def make(src,bank,j,a):
    cell=src.cell
    rows=cell.records[j]
    n=len(rows)
    f=np.array([r.fold for r in rows])
    live=np.array([bool(x.positions) for x in rows])
    def arm(own=False):
        z=NS(source=np.full(n,-1),j=np.full(n,-1),position=np.full(n,-1),
             executed_position=np.full(n,-1),actions=[None]*n,act=np.zeros(n,bool),
             score=np.full(n,-np.inf),move_mm=np.zeros((n,30,2)),
             raw_mm=np.zeros((n,30,2)),prior_mm=np.zeros((n,30,2)))
        if own:
            for k,row in enumerate(rows):
                if row.positions:
                    z.source[k]=k
                    z.j[k]=0
                    z.position[k]=row.positions[0]
                    z.actions[k]=row.actions[0]
                    z.raw_mm[k]=row.delta[0]
                    z.score[k]=-float(np.hypot(*row.delta[0].T).mean())
        return z
    arms={k:arm(k=='S') for k in ('C','CG','N6','S','Sdonor')}
    cal=np.stack([r.native for r in rows])
    target=np.stack([z for k,pin,z in bank])
    return NS(cell=cell.name,view='F0-29',tag=packet.TAGS[j],outer=a,axis=cell.keys,live=cell.live,
        x=np.stack([rows[i].x for i in cell.live]),fold=f,test=f==a,keep=f!=a,
        train_idx=np.flatnonzero(live&(f!=a)),test_idx=np.flatnonzero(live&(f==a)),
        speed=np.arange(n),cal_mm=cal,target_mm=target,u_mm=target-cal,
        choices={k:dict(alpha=.1,lam=1.,tau=0.) for k in arms},arms=arms,T=arm(),R=arm())

def stream(src,bank):
    return (make(src,bank,j,a) for j in range(3) for a in range(5))

def worker():
    report=dict(completed=[],terminal='pending-external-exit',failure_class=None)
    meter=b.link.Meter()
    with meter.measure(report):
        with meter.stage('read'):
            proj,view=project()
        with meter.stage('project-and-draw'):
            src=b.prepare(proj,view,'NDPNet')
            draw=b.draw29()
            ck('random projection shape',draw[0].shape,(90,1200))
        with meter.stage('AB/generate'):
            bank=b.bank_for(src,'AB')
        with meter.stage('AB/fit-combine'):
            p=make(src,bank,0,0)
            got,t=packet.fold_records(src.cell,bank,p,0,0,draw,b.check)
            ck('held',tuple(got),(0,))
            ck('student zero',bool(np.all(got[0].student==0)),True)
            ck('target identity',got[0].window.target is bank[0][2],True)
            ck('student logs',len(t.student),5)
    report.update(failed_stages=[],unmeasured=[],sample_misses=report['stages']['total']['misses'])
    data=control._project(report,True)
    print('ADMIN '+json.dumps(data,allow_nan=False))

def main():
    proj,view=project()
    src=b.prepare(proj,view,'NDPNet')
    ck('live and empty',(src.cell.live,len(src.cell.keys)),(tuple(range(5)),6))
    ck('position',src.cell.records[0][0].positions,tuple(range(32,63)))
    ck('heading',bool(np.allclose(src.cell.records[0][0].x[21:23],[3.,-1.])),True)
    ck('global',tuple(g[0].native[0,0] for g in src.cell.records),(5000.,6000.,7000.))
    wrong=replace(view,pins=view.pins[::-1])
    reject('pin',lambda:b.prepare(proj,wrong,'NDPNet'),'view')
    reject('view',lambda:b.prepare(proj,replace(view,name='F0'),'NDPNet'),'view')
    reject('cell',lambda:b.prepare(proj,view,'AutoBot'),'cell')
    g0,g1,g2=proj.cell.records
    first=replace(g1[0],actions=g1[0].actions[::-1])
    bad=replace(proj,cell=replace(proj.cell,records=(g0,(first,)+g1[1:],g2)))
    reject('menu',lambda:b.prepare(bad,view,'NDPNet'),'menu')
    for model in (src,b.prepare(*dense(),'DenseTNT')):
        for code,_ in b.w.ORDER:
            bank=b.bank_for(model,code)
            parts=list(b.stream(model.cell,bank,stream(model,bank)))
            ck(model.cell.name+' order '+code,[(j,a) for j,a,_ in parts],[(j,a) for j in range(3) for a in range(5)])
            y=(model.s0+model.e+('A' in code)*model.A+('B' in code)*model.B).astype('f4').astype('f8')*1000.
            ck(code+' shared and rounded',all(np.array_equal(e,z) and not e.flags.writeable
                for (_,_,e),z in zip(bank,y)) and all(np.array_equal(p.target_mm,y) for _,_,p in parts),True)
    bank=b.bank_for(src,'AB')
    reject('teacher',lambda:b.consume(src,bank,None),'T1-teacher')
    for key,reason in [('fold','fold'),('position','physical'),('feature','F0-29'),('width','F0-29'),
                       ('gate','gate'),('target','target'),('axis','sequence')]:
        p=make(src,bank,0,0)
        if key=='fold':p.fold[0]=1
        if key=='position':p.arms['S'].position[0]=31
        if key=='feature':p.x[0,0]+=1.
        if key=='width':p.x=np.zeros((len(src.cell.live),36))
        if key=='gate':p.arms['CG'].act[0]=True
        if key=='target':p.target_mm[0,0,0]+=1.
        if key=='axis':p.axis=p.axis[::-1]
        reject(key,lambda:b.check(src.cell,bank,p,0,0),reason)
    good=list(stream(src,bank))
    reject('short',lambda:list(b.stream(src.cell,bank,good[:-1])),'short')
    reject('extra',lambda:list(b.stream(src.cell,bank,good+good[:1])),'extra')
    job=subprocess.run([sys.executable,'-IB','-X','utf8',str(Path(__file__).resolve()),'--pc-one-fold'],
                        stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    lines=job.stdout.splitlines()
    for line in lines:
        if not line.startswith(b'ADMIN '): print(line.decode('utf8'),flush=True)
    ck('worker exit',job.returncode,0)
    ck('admin records',len([x for x in lines if x.startswith(b'ADMIN ')]),1)
    result=control._finish(lines[-1][6:],job.returncode)
    ck('real partial wait',result['terminal'],'incomplete')
    ck('measured stages',len(result['stages']),5)
    ck('misses',result['sample_misses'],0)
    print('RESULT: PASS')

if __name__=='__main__':
    if sys.argv[1:]==['--pc-one-fold']: worker()
    elif not sys.argv[1:]: main()
    else: raise ValueError('mode')

