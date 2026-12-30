"""Only fresh local geometry. The issuer never calls the custody projector or its numerical code."""
import io,json,hashlib
import numpy as np
from peer28 import wire,ROLES,SEEDS,DIFF
from admin27 import H, demand

roots=('/mnt/evo/thsxw/cl1346_pre06_b01/planted/root',
       '/mnt/evo/thsxw/cl1346_pre06_b01/blank/root',
       '/home/thsxw/mtr_womd_first_read_run1/root')
def tag(t):return H(('PC27-only/'+str(t)).encode())
n=50

def build(home,code):
    home.mkdir()
    def put(path,raw):
        f=home/H(path.encode())
        with f.open('xb') as x:x.write(raw)
        return H(raw)
    buckets=[[] for _ in range(5)]
    for i in range(2000):
        w='PC-CUSTODY27-%05d'%i
        a=buckets[int(H(('womd-fold-v1|'+w).encode()),16)%5]
        if len(a)<10:a.append(w)
    ids=sum(buckets,[])
    demand(len(ids)==n,'fixture-size')
    order=H(wire(ids))
    index=tag('whole roster/simulated only')
    base='/custody-pc-only/npz'
    ip='/custody-pc-only/INPUT.json'
    windows=[]
    for i,w in enumerate(ids):
        b=io.BytesIO()
        v=np.zeros((32,21,39),dtype='<f4')
        v[0,20,35]=i%10
        np.savez_compressed(b,s0_obj_trajs=v,s0_obj_trajs_mask=np.ones((32,21),dtype=bool))
        key='w/'+H(w.encode())[:24]+'.npz'
        windows.append(dict(meta=dict(window_id=w),file=key,sha256=put(base+'/'+key,b.getvalue())))
    manifest=put(ip,wire(dict(windows=windows)))
    parent=dict(manifest=manifest,index=index,n=n,order=order,root_binding=tag([ip,base,manifest]))
    prefix=H(np.random.Generator(np.random.PCG64(20261115)).integers(0,n,(2000,n)).astype('<i8').tobytes())
    ref=dict(member='joint',line='MTR-F',unit='mm',column='S_S0_mm',raw='12.0')
    lease=dict(lab_only=True,scope='MTR-WOMD-b01-run1-speed-aggregate',code=list(code),
        exclusive=True,new_label_access=False,receiver='custodian-summary-only',parent=parent,
        input=ip,npz_root=base,input_authority=parent['root_binding'],primary_pin=H(wire(ref)),
        body_pins=[],admin_pins=[],case_pins=[],review_pins=[],location_pins={})
    papers={}
    for k,r in enumerate(ROLES):
        seedlist=SEEDS if k==2 else SEEDS[:1]
        root=roots[k]
        rel=tag(r+'/release') if k<2 else 'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
        program='43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533' if k<2 else tag('formal-program')
        pins={}
        def adm(file,x):
            pins[file]=put(root+'/admin/'+file,wire(x)+b'\n')
            return pins[file]
        def end(name):
            adm('EXIT_'+name+'_01.json',dict(at='SYNTHETIC',seconds=3,rc=0,peak_mb=8,out=tag(name),err=H(b'')))
        for seed in SEEDS:
            adm('PRELABEL_%d.json'%seed,dict(release=rel,index=index,seed=seed))
            end('prelabel_%d'%seed)
        body=dict(role=r,root=root,release=rel,parent=parent,input=ip,npz_root=base,
                  programs=program,design_proof=tag('design-'+r),admin=pins,hold=[],counts=[n],
                  release_verified=True,latest_closed=True,joint=None)
        if k==2:
            body.update(kind='MTR_WOMD_FIRST_READ',run='mtr_womd_first_read_run1',
                joint=dict(attempt='joint/a01',exited=True,exit_rc=0,acceptance=2,disposition='HELD'))
        else:body.update(made_design_and_release_match=True)
        entries=[]
        proofs=[]
        positions={}
        for pos,seed in enumerate(seedlist,1):
            m=(3,0,pos)[k]
            bucket=root+'/records_%d'%seed
            fs=[bucket+'/stage_01',bucket+'/finish_01']
            F=tag([r,seed,'F'])
            C,G,S,D,N='C|F0','CG|F0','S|F0','Sdonor|F0','N6|F0'
            receipts={'F':F}
            amounts={C:11,G:10,S:10+m,D:12,N:11,'baseline':10,'S_choice':0,'Sdonor_choice':1}
            flags={C:1,G:0,S:1,D:1,N:1}
            counts={a:dict(acted=n*v,abstained=n*(1-v),not_replaceable=0) for a,v in flags.items()}
            cols={'F_statistics':(1,dict(unit='mm',table=dict(resampling=dict(indices_sha256=prefix,
                         scenarios=n,replicates=2000))),amounts),
                  'F_acted':(0,dict(order_sha256=order,counts=counts),dict(flags,replaceable=1)),
                  'F_product':(0,dict(eps=1e-10,native27=dict(windows=n,acted=n,abstain_nonempty=0,empty_swap=0)),
                                         dict(W1=m,W4=1,W2=m-1))}
            final={}
            for arm,(directory,header,values) in cols.items():
                head=dict(header,arm=arm,version=1,index=index,source=F,seed=seed,gate={'pass':True},
                          arrays=[[i,[n]] for i in values])
                buf=wire(head)+b'\n'+b''.join(np.full(n,v,dtype='<f8').tobytes() for v in values.values())
                pin=put(fs[directory]+'/'+arm,buf)
                receipts[arm]=pin
                final[arm]=dict(name=arm,sha256=pin,copies=1,folder=fs[directory])
            state=dict(seed=seed,index=index,receipts=receipts)
            done=dict(seed=seed,release=rel,handed=dict(state,failure=None,record_error=None,unrecorded=[],item12={}),
                      folders=fs,open=[],differs=[],closed='by the process of the read',judged='none',
                      acceptance=0,unannotated=0,unresolved=0)
            end(str(seed))
            text=f'seed {seed}, {n} windows, gate passed\nF ACCEPTED, C accepted\n'
            adm('CHECK_%d_01.json'%seed,dict(folders=fs,rc=0,out=text,err=''))
            evidence=adm('HANDED_%d.json'%seed,done)
            positions[str(seed)]=final
            x=dict(seed=seed,exit_rc=0,check_rc=0,head='gate passed',tail='F ACCEPTED, C accepted',
                   acceptance=0,judged='none',evidence=evidence)
            entries.append(dict(x,handed=state,final=final,folders=fs,past_label_opens=None,
                                latest_complete=True,open=[],exited=True))
            proofs.append(dict(x,open_count=0,f=F,acted_name='F_acted',acted=receipts['F_acted']))
        cert=H(wire(body))
        ident=dict(role=r,root=root,release=rel,parent=parent,administrative=cert,
                   programs=program,design_proof=body['design_proof'],prelabel_codes=[0,0,0])
        admin=dict(ident,proof_complete=True,unresolved_HOLD=[],exited=True,joint=body['joint'],entries=entries)
        case=dict(ident,hold_count=0,entries=proofs)
        lease['body_pins'].append(cert)
        lease['admin_pins'].append(H(wire(admin)))
        lease['case_pins'].append(H(wire(case)))
        lease['review_pins'].append(tag('independent-peer/'+r))
        owners={}
        for x in entries:
            t=x['seed']
            members=[[a,a,u['sha256'],u['folder'],1] for a,u in x['final'].items()]
            owners[str(t)]=H(wire(['members-v1',[r,root,rel,cert],t,x['evidence'],x['folders'],members]))
        lease['location_pins'][r]=owners
        papers[r]=(body,positions)
    return lease,papers,ref

def hand_control(r,t,c):
    # Analytic constant columns, no second sample stream and no access to any producer value.
    k=ROLES.index(r)
    m=(3.,0.,2.)[k]
    def point(v,count=50,gap=False):
        return dict(point=float(v),n=count,A95=None if gap else [float(v)]*2,
                    missing='empty_draw' if gap else None)
    stats={}
    for mode,lo in [('P10',15),('near_stationary',5)]:
        z=dict(groups={},full_D=m,I=point(0,gap=lo==5),R=point(m))
        for i,(g,nn) in enumerate([('low',lo),('rest',50-lo)]):
            z['groups'][g]={a:point(v,nn,gap=nn==5) for a,v in
                [('C',1),('CG',0),('N6',1),('S',m),('D'+str(i),m)]}
            z['groups'][g]['contribution']=m*nn/50
        stats[mode]=z
    # Cut 7: 39*.7 interpolates between 6 and 7 at rank 27 (zero-based).
    cut=6.+(39*.7-27)
    extra=dict(unit='mm',seventh_cut_mps_by_fold={str(i):cut for i in range(5)},
               v3_v6=dict(point(m,20),contribution_full_mm=m*20/50),
               v7_v9=dict(point(m,15),contribution_full_mm=m*15/50))
    donor={a:dict(paired=point(m-2),S_mm=10.+m,Sdonor_mm=12.,independent_S='not_evidenced',
                  independent_Sdonor='not_evidenced') for a in ('all','own')}
    e=dict(stationary=stats,middle_high=extra,donor=donor)
    if r=='formal':
        e['fallback']={a:{key:dict(n=50,point=v,A95=[v,v])
                     for key,v in zip(DIFF,(2.,0.,1.,0.,1.))} for a in ('all','own')}
        e['folds']={str(seed):{str(i):dict(n_O=10,n_U=10,sum_C_F0_O_mm=10.,sum_C_F0_U_mm=10.)
                    for i in range(5)} for seed in SEEDS}
    return dict(ticket=t,case=c,role=r,authority=tag('independent-peer/'+r),expected=e)

def independent(r,t,c):
    # Original direct-row control remains test-only. It cannot enter the live review schema.
    original=hand_control(r,t,c)
    return dict(original,expected={k:v for k,v in original['expected'].items() if k!='donor'})
