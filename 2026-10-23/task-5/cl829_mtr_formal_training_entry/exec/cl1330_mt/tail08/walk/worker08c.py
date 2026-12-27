"""Test only. Takes the place of the 08 producer inside the real parent. Same receipts and file names as worker.py; the diagnostics, the
comparison and the census come from the original metrics, evidence, receipt and aggregate30 modules."""
import os,sys,json,importlib
from pathlib import Path
import numpy as np
from site139 import Site,base,CODE,HOME,stop_check
from pair139 import A,B,FILES,GPU,INPUT,PREVIOUS,need,four,read,digest,encode,create
from placement import Layout
from evidence import sha_file
import metrics,evidence,construct
from receipt import union_witness_for_future_windows
from aggregate30 import Census
s,role,phase=sys.argv[1:]
site=Site(s,role);top=base(s);start=site.start;root=Layout(start['site']['plan']['paths']);fix=json.loads((HOME.parent/'fix.json').read_bytes())
key=role+'_'+phase;task=read(top/(key+'.task'))
need(os.getppid()==start['parent'] and task==dict(parent=os.getppid(),stage=key,start=sha_file(top/'START.json')) and Path.cwd()==B)
sys.path.insert(1,str(B));prod=importlib.import_module('production_s08');b=prod.b
import ledgers
folder=root/role;W,N=fix['windows'],fix['actions'];small=fix['mode']=='small'
if phase=='produce':
    if fix['scenario']=='produce' and role=='certificate':sys.exit(5)
    folder.mkdir();(folder/'w').mkdir()
    adapter,ident,entry,record=construct.build08(prod);t=b.torch
    t.use_deterministic_algorithms(True);t.set_float32_matmul_precision('highest');ident['matmul_precision']='highest'
    manifest=json.loads((INPUT/'INPUT.json').read_bytes());items=manifest['windows'];chosen=json.loads((INPUT/'SELECTION.json').read_bytes())['windows']
    formal=read(top/'formal.json')['pins'] if role=='certificate' else None;codes=ledgers.code(prod)
    end=evidence.runtime(t,GPU,start['site']['build'])
    run=dict(model=ident,launch_code=codes,training_entry=entry,training_record=record,input_sha256=sha_file(INPUT/'INPUT.json'),selection_sha256=sha_file(INPUT/'SELECTION.json'),
        s4b=dict(verdict='pass',rows=128),bound_formal_pins=formal,original=PREVIOUS[s],gpu=GPU,tf32=[False,False],site_environment=start['site']['build'],
        binding_sha256=sha_file(CODE/'BINDINGS.tsv'),request_sha256=start['request'],runtime_start=end)
    create(folder/FILES[0],encode(run))
    head=ledgers.header(role,ident,b.entry.FRAME,run['input_sha256'],items,codes)
    if not small:head['window_order']=[f'window-{k:04}' for k in range(W)]
    create(folder/FILES[1],encode(head))
    census=Census();counts=[];rows=[]
    if role=='certificate':(root/'diagnostics').mkdir();fr=[json.loads(l) for l in (root/'formal'/FILES[2]).read_bytes().splitlines()]
    def quiet(n,rep):
        o=census.out
        for k,v in zip(o,(1,int(rep),n,n,0,0,0,0)):o[k]+=v
        full=n-n%128;q,r=divmod(n,128)
        def add(name,m):census.totals.setdefault(name,np.zeros(14,dtype=np.int64))[0]+=m
        for name,m in (('all',n),('segment.unknown',n),('tail',n%128),('full',full)):add(name,m)
        for l in range(min(n,128)):add('position.'+str(l),q+(l<r))
        v=[n,0.0,0,0];return dict(all64=v,winner=v,ordered=v,shared=v,flips=[],order=0,sets=0,event=0,Wmax=0.0,Asum=0.0)
    for k in range(W):
        wid=f'window-{k:04}';rel='w/'+b.shard_key(wid)+'.npz';n=fix['sizes'][k]
        if k<fix['events']:
            y,v,raw=ledgers.window(prod,adapter,role,INPUT,items[k],ident);need(len(y['a_type'])==n);h=digest(raw)
            if small:create(folder/rel,raw)
        else:h=digest(f'{role} {k}'.encode())
        rows.append(encode(dict(window_id=wid,n_actions=n,file=rel,sha256=h)))
        if role=='formal':continue
        if k<fix['events']:
            x,u,_=ledgers.window(prod,adapter,'formal',INPUT,items[k],ident);census.push(k,items[k],chosen[k],x,u,y,v)
            z=metrics.compare(x,y);union=list(union_witness_for_future_windows(x,y));above=metrics.outliers(x,y);details=evidence.witnesses(x,y,union)
        else:z=quiet(n,fix['rep'][k]);union=above=details=[]
        with (root/'diagnostics'/f'{k:04}.json').open('xb') as f:
            f.write(encode(dict(k=k,window=wid,formal_sha256=fr[k]['sha256'],certificate_sha256=h,counts=z,above1=above,union=union,details=details)))
        counts.append(z)
    create(folder/FILES[2],b''.join(rows));create(folder/'RUNTIME_END.json',encode(end))
    if role=='certificate':
        total=metrics.total(counts);create(root/'comparison.json',encode(total));audit=census.finish()
        need(audit['counts']['all'][:7]==[N]+[total[k][3] for k in ('winner','ordered','all64')]+[total[k] for k in ('winner_changes','order_changes','set_changes')])
        create(root.dirs['audit']/'census08.json',encode(audit));need(not audit['hold_N4'])
        print('SYNTHETIC',json.dumps(total,sort_keys=True))
    pins={f:sha_file(folder/f) for f in FILES[:3]}
else:
    if fix['scenario']=='stage' and role=='certificate':sys.exit(3)
    if small:rd=b.entry.readback(folder)
    else:rd=dict(windows=[dict(window_id=f'window-{k:04}',actions=n) for k,n in enumerate(fix['sizes'])],labels_read=False,packing=role,model=None)
    create(folder/'READBACK.json',encode(rd));pins=four(folder);print('READBACK_PASS',role,W,N,flush=True)
    if role=='certificate':
        if fix['scenario']=='diag':
            p=root/'diagnostics'/'0003.json';z=json.loads(p.read_bytes());z['counts']['all64'][3]+=1;p.write_bytes(encode(z))
        base_=HOME.parent
        (base_/'host.json').write_bytes(encode(fix['after']['host']))
        (base_/'proc/meminfo').write_bytes(b'MemTotal: 200000000 kB\nMemAvailable: %d kB\n'%fix['after']['ram_kb'])
stop_check(s)
create(top/(key+'.done'),encode(dict(task=task,pid=os.getpid(),pins=pins,environment=site.environment_digest(s),runtime_end=sha_file(folder/'RUNTIME_END.json'))))
