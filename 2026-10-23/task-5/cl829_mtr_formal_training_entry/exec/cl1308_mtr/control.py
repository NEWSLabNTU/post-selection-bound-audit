"""Prospective trusted supervisor contract. Never invokes a shell or grants a role."""
from pair139 import A,B,GPU,PREVIOUS,FILES,INPUT,env,need,four,read,digest

def request(site,s):
    need(s in PREVIOUS and site.scientific_06_accepted() is True)
    need(site.same_precision_extension_required() is True)
    need(site.per_seed_permission(s) is True)
    if s=='08':need(site.accepted_07_closeout() is True)
    runtime=A if s=='07' else B
    # External site owns reservation, exclusive new path, exit capture and immutable records.
    with site.reserve_once(s,GPU) as ticket:
        root=ticket.root
        need(root.is_absolute() and root.resolve()==root and not root.exists())
        need(all(p!=root and p not in root.parents and root not in p.parents for p in (A,B)))
        root.mkdir(mode=0o700)
        receipts={}
        formal=None
        for role in ('formal','certificate'):
            context=env(s)
            for var,part in [('CUDA_CACHE_PATH','cuda'),('TORCH_HOME','torch'),('MPLCONFIGDIR','mpl'),('XDG_CACHE_HOME','cache')]:
                context[var]=str(root/part)
            stages=[]
            for phase in ('produce','original_readback'):
                spec=dict(seed=s,phase=phase,role=role,root=root,inputs=INPUT,python=A/'runtime/bin/python',
                    flags=('-B','-u'),cwd=runtime,module='production_s'+s,env=context.copy(),
                    prior=PREVIOUS[s],bound_formal=formal)
                need(ticket.check_members_and_site(spec) is True)
                z=ticket.fresh_worker(spec)
                need(z.exit_code==0 and z.original_exit_verified is True and z.seed==s and z.role==role
                     and z.phase==phase and z.request_bound is True and z.device==GPU and z.environment_digest)
                stages.append(z)
            producer,verification=stages
            need(verification.environment_digest==producer.environment_digest)
            need(producer.process_id!=verification.process_id)
            folder=root/role
            pins=four(folder)
            need(verification.pins==pins and verification.readback_pass_count==1)
            need(verification.windows==5858 and verification.actions==3150786)
            run=read(folder/FILES[0])
            need(run['site_environment']==producer.environment_digest and run['bound_formal_pins']==formal)
            need(run['gpu']==GPU and run['original']==PREVIOUS[s] and run['tf32']==[False,False])
            need(run['model']['matmul_precision']=='highest' and run['model']['seed']==int('202610'+s))
            if role=='formal':
                formal=pins
                need(ticket.close_formal_immutable(stages,pins) is True)
            else:
                need(four(root/'formal')==formal)
                totals=read(root/'comparison.json')
                need(totals['windows']==5858 and totals['actions']==3150786)
                need(reconcile(root,totals) and ticket.reconcile_diagnostics(root,totals) is True)
            receipts[role]=(stages,pins)
        return ticket.hold_for_review(receipts)

def worker(site,spec,prod,bindings):
    from pair139 import produce,original_readback,bind
    s,role,root=spec['seed'],spec['role'],spec['root']
    need(site.authenticate_worker(spec) is True)
    if spec['phase']=='produce':
        return produce(site,s,role,prod,bindings,root,spec['bound_formal'])
    need(spec['phase']=='original_readback')
    bind(site,s,role,prod,bindings)
    return original_readback(prod,root,role)

def reconcile(root,summary):
    from metrics import total
    path=root/'diagnostics'
    need({p.name for p in path.iterdir()}=={f'{i:04}.json' for i in range(5858)})
    records=[]
    for i in range(5858):
        data=read(path/f'{i:04}.json')
        z=data['counts']
        need(data['k']==i and len(data['above1'])==z['all64'][3])
        seen=set()
        for j,v in data['union']:
            need(0<=j<z['all64'][0] and j not in seen and len(v)==3 and max(v)>1)
            seen.add(j)
        for j,key in enumerate(('winner','ordered','all64')):
            need(sum(v[j]>1 for _,v in data['union'])==z[key][3])
        need({x['action0'] for x in data['above1']}=={j for j,v in data['union'] if v[2]>1})
        records.append(z)
    need(total(records)==summary)
    return True
