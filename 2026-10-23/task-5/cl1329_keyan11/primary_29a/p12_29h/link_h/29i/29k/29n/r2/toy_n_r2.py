"""Only a small new artificial projection. No site entry."""
from pathlib import Path
import sys
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import link_n as n

def toy(ctx):
    f,m=ctx.job.f,ctx.reader
    np=f.np
    fix=f._fixed
    keys=[]
    for i in range(11):
        c=0
        while f.ndp.r.fold('art-%d-%d'%(i,c))!=i%5:c+=1
        keys.append('art-%d-%d'%(i,c))
    keys=tuple(keys)
    pins=tuple('pin-'+k for k in keys)
    view=f.link.View(ctx.name,'F0-29',m.COLUMNS,keys,pins)
    if ctx.name=='NDPNet':
        anchors=[]; history=[]; packets=[]; seeds=[]
        for i,k in enumerate(keys):
            slots=tuple(range(32)) if i<10 else (0,)
            out=(72,) if i<10 else ()
            anchors.append(m.Anchor(k,i,i%5,pins[i],slots,out,(0,0,0)))
            history.append(dict(id=k,fold=i%5,slot_ids=slots,cand_ids=out,N=32 if out else 0,
                                L=len(out),eligible_context=bool(out),context=np.array([i+t for t in range(18)],dtype=np.float64),speed=2))
        for j,seed in enumerate(m.r9.SEEDS):
            start=0; blocks=[]; spans=[]
            for i,(anchor,h) in enumerate(zip(anchors,history)):
                meta=m._meta(anchor,h)
                count=meta['actions']
                b=np.zeros(count,dtype=m.r9.ROW)
                b['ordinal']=np.arange(start,start+count)
                b['scores'][:,0]=1
                b['xy'][...,0]=j+i
                if count>1:b['xy'][33:63,...,0]+=1000
                raw=b.tobytes()
                spans.append((anchor.key,start,count,m.r9.key_hash(meta,seed,m.NAME,'art',start),n.sha256(raw).hexdigest()))
                blocks.append((anchor.key,raw))
                start+=count
            seeds.append(m.Seed(seed,'art','ref'+str(j),tuple(spans)))
            packets.append(m.Packet('art',seed,'art','ref'+str(j),iter(blocks)))
        return m.project(m.Scope('art','F0-29',tuple(anchors),tuple(seeds)),history,packets),view
    # Independent DenseTNT fixture at the post-read boundary only. No mock of permissive preflight.
    groups=[]; starts=[]; menus=[]
    for j in range(3):
        rows=[]
        for i,k in enumerate(keys):
            v=np.zeros((30,2)); v[:,1]=i-j
            menu=np.repeat(v[None],31 if i<10 else 0,axis=0)
            menu[1:,:,1]+=1000.
            if j==0: starts.append(v); menus.append(fix(menu))
            x=np.r_[np.arange(18)-i,([.32,.01] if i<10 else [0.,0.]),2.,v[[9,19,29]].ravel(),0.,0.]
            actions=tuple((r+1,72) for r in range(len(menu)))
            rows.append(m.intake.Item(k,i%5,tuple(range(32,32+len(menu))),actions,fix(v*1000.),fix((menu-v)*1000.),fix(x)))
        groups.append(tuple(rows))
    cell=m.intake.Cell(ctx.name,m.COLUMNS,keys,tuple(range(10)),tuple(groups))
    return m.Projection(cell,view,fix(np.stack(starts)),tuple(menus)),view

def meter_only(ctx):
    # Stand-in only for the success/duplicate IPC boundary. Real child and real sampled meter.
    control=ctx.job.control
    Meter=ctx.job.link.Meter
    def synthetic(name,take,unused,report):
        meter=Meter()
        with meter.measure(report):
            for label in control.LABELS[1:]:
                with meter.stage(label):
                    if label=='read': take()
        report.update(completed=list(control.WORLDS),terminal='pending-external-exit',
                      failed_stages=[k for k,v in meter.rows.items() if v['status']!='ok'],
                      unmeasured=[k for k,v in meter.rows.items() if not v['samples']],
                      failure_class=None,sample_misses=meter.rows['total']['misses'])
        return object()
    return n.NS(name=ctx.name,reader=ctx.reader,job=n.NS(f=ctx.job.f,control=control,workload=synthetic))

if __name__=='__main__':
    ctx=n.load(sys.argv[2])
    def owner(run):
        def forbid(event,args):
            if event=='open' and len(args)>1 and args[1] and 'w' in args[1]:
                raise PermissionError('write-open')
        sys.addaudithook(forbid)
        print('must-stay-private')
        run(lambda:toy(ctx))
        if ctx.name=='DenseTNT':run(lambda:toy(ctx))
    raise SystemExit(n.worker(meter_only(ctx),owner,lambda:None))
