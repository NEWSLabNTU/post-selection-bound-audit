"""One fresh process per seed. No data discovery, reuse, background waiter or label interface."""
import os,sys,json,subprocess
from pathlib import Path
from census import require
# PC candidate. The immutable inventory supplies this pin on BOTH hosts.
# Only the separately authorised 142 wrapper may supply live observations.
PIN142=dict(host='arm-a100',physical_index=0,parent_uuid='GPU-d675772b-2b14-5155-8855-14786b425f58',
            mig_uuid='MIG-1f985427-c4d5-5325-8248-9d6294931ce8',profile='7g.40gb',
            driver='570.124.06',total_mib=40443,cuda_total_bytes=42406903808,gi=0,ci=0)

def device_pin(ctx):
    pin=ctx.config['device142']
    require(isinstance(pin,dict) and pin==PIN142)
    require(all(type(pin[k]) is type(v) for k,v in PIN142.items()))
    return pin

def admit_device(ctx,seed,projection):
    import socket
    from split import device142
    pin=device_pin(ctx)
    require(seed in LOCKS and socket.gethostname()==pin['host'])
    visible=os.environ['CUDA_VISIBLE_DEVICES']
    require(visible==pin['mig_uuid'] and os.environ['CUBLAS_WORKSPACE_CONFIG']==':4096:8')
    require(ctx.permit['coordinator_clearance'] and ctx.permit['accepted_comparison']==projection['comparison']['sha256'])
    require(bool(projection['comparison']['sha256']))
    hardware=subprocess.check_output(['nvidia-smi','-i','0','--query-gpu=uuid,driver_version,mig.mode.current',
                      '--format=csv,noheader,nounits'],text=True)
    require([v.strip() for v in hardware.strip().split(',')]==[pin['parent_uuid'],pin['driver'],'Enabled'])
    # Fresh per-process sample from the trusted wrapper, never from a returned ledger.
    obs=ctx.observe_device142()
    require(all(type(obs[k]) is type(v) and obs[k]==v for k,v in pin.items()))
    require(type(obs['visible_count']) is int and type(obs['cuda_index']) is int)
    return device142(pin,obs,visible,ctx.permit['minimum_free_MiB'])

SOURCE='f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c'
LOCKS={
20261006:('6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe','aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f','15c9bc888dad5d11dfbe55351c66365865c43bb012443ff501b5d6d3bc53574c'),
20261007:('0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c','1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f','b47c2cae1398e14bb14744bebfd4894cad923667446191d62d54e84e50fe7be0'),
20261008:('c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b','112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5','84d056990f0d3de4269d1d86c7dfdb3cf2202e535f9030032615aff0174a6bdf')}

def lock_controls(ctx,projection):
    from wfledger.history import load_cache_index,load_window
    from wfledger.preflight import verify_compaction,window_counts
    from prechecks_r2 import speed_rows,registered_id
    idx=load_cache_index(ctx.root/'cache',projection['cache_sha256'])
    common=ctx.read(projection['common'])
    require([r['key'] for r in idx['windows']]==common and len(common)==projection['windows'])
    counts=[]
    for r in idx['windows']:
        w=load_window(ctx.root/'cache',r)
        verify_compaction(w)
        counts.append(dict(id=registered_id(w.key),**window_counts(w)))
    require(len({r['id'] for r in counts})==len(counts))
    from control04 import lock_orders
    selected=speed_rows(counts)
    speed=ctx.save('SPEED_WINDOWS',selected)
    orders=lock_orders(idx['windows'],selected,projection['cache_sha256'],speed['sha256'],ctx.root)
    return ctx.save('inputs',dict(checks='pass',scope='full',cache_sha256=projection['cache_sha256'],
               speed_sha256=speed['sha256'],orders_sha256=orders,origin='wf1206 protected projection',bindings=idx['bindings']))

def forward(ctx,seed,projection,prior):
    mig=admit_device(ctx,seed,projection)
    from model import production_adapter
    from control04 import run04
    from production_ledger_r6 import write_packing
    from wfledger.ledger import Ledger
    from wfledger.history import load_cache_index
    from wfledger.storage import canonical,digest
    from wfledger.adapter import validate_prediction
    import torch
    require(torch.cuda.device_count()==1)
    sha=projection['cache_sha256']
    root=ctx.root
    cache=root/'cache'
    idx=load_cache_index(cache,sha)
    common=ctx.read(projection['common'])
    require([r['key'] for r in idx['windows']]==common and len(common)==projection['windows'])
    pre=projection['preflight']
    require(ctx.read(pre)['cache_sha256']==sha)
    launch,ck,conf=LOCKS[seed]
    bindings=ctx.read(ctx.config['models'])
    require(bindings['launch'][str(seed)]['sha256']==launch)
    if seed==20261008:require(str(seed) not in bindings['checkpoints'] and bindings['terminal08'])
    adapter,record=production_adapter(bindings,seed,'cuda:0',bindings['terminal08'] if seed==20261008 else None)
    require(adapter.identity==dict(checkpoint_sha256=ck,config_sha256=conf,source_sha256=SOURCE,epoch=150,
                    model='Wayformer',torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest'))
    tag='s'+str(seed)
    control=root/(tag+'.controls.json')
    run04(cache,sha,adapter,pre,control,record['checkpoint']['path'])
    spec=dict(ctx.bound(control),input_preflight=pre)
    out=root/tag
    ident=write_packing(cache,sha,adapter,spec,out,'formal',digest(canonical(ctx.config['sources'])))
    ledger=Ledger(out,ident)
    require(ledger.header['cache_sha256']==sha and ledger.header['model']==adapter.identity
            and ledger.header['packing']=='formal' and ledger.header['batch_size']==128
            and ledger.header['control_protocol']=='04r5-r1'
            and ledger.header['controls_sha256']==spec['sha256']
            and digest(ledger.header['control_record_utf8'].encode())==spec['sha256']
            and [r['key'] for r in ledger.windows]==common)
    actions=0
    for row in ledger.windows:
        xy,p,i=ledger.read_predictions(row)
        n=len(row['actions'])
        require(xy.shape==(n,6,60,5) and p.shape==(n,6) and i.shape==(n,) and
                (str(xy.dtype),str(p.dtype),str(i.dtype))==('float32','float32','int16'))
        actions+=n
    require(actions==projection['actions'])
    complete=ctx.output(out/'COMPLETE.json')
    require(complete==dict(ledger_sha256=ident,windows=len(common),actions=actions))
    result=dict(seed=seed,cache_sha256=sha,common=projection['common'],model=adapter.identity,
                gpu=mig,header=ctx.bound(out/'HEADER.json'),index=ctx.bound(out/'INDEX.json'),
                completion=ctx.bound(out/'COMPLETE.json'),controls=spec,actions=actions,windows=len(common))
    recheck_seed(ctx,seed,projection,result)
    return result

def recheck_projection(ctx, prior):
    """Only previously authorised metadata. No H5, conversion, shards or model load."""
    from wfledger.history import load_cache_index
    from prechecks_r2 import registered_id, speed_rows
    p=prior['project']
    root=ctx.root
    comp=prior['compare']
    require(p['comparison']==comp['comparison']==ctx.bound(root/'comparison.json'))
    checks=ctx.read(p['comparison'])['checks']
    require(checks['pass'] is True and checks['bits_checked']==30*comp['windows'])
    require(p['common']==ctx.bound(root/'common_windows.json') and p['preflight']==ctx.bound(root/'inputs.json'))
    keys=ctx.read(p['common'])
    require(len(keys)==p['windows']==comp['windows'])
    cache=root/'cache'
    require(ctx.bound(cache/'INDEX.json')['sha256']==p['cache_sha256'])
    idx=load_cache_index(cache,p['cache_sha256'])
    rows=idx['windows']
    require(keys==[r['key'] for r in rows])
    proof=ctx.bound(root/'projection_inputs.json')
    meta=ctx.read(proof)
    require(meta['program']==ctx.config['sources'] and meta['product']==prior['build']
            and meta['comparison']==p['comparison'])
    require(idx['bindings']['window_manifest_sha256']==p['common']['sha256']
            and idx['bindings']['projection_sha256']==proof['sha256']
            and idx['bindings']['h5_sha256']==prior['build']['h5']['sha256'])
    pre=ctx.read(p['preflight'])
    require(pre['checks']=='pass' and pre['scope']=='full' and pre['bindings']==idx['bindings']
            and pre['cache_sha256']==p['cache_sha256'] and pre['origin']=='wf1206 protected projection')
    for stem,key in [('SPEED_WINDOWS','speed_sha256'),('B10_ORDERS','orders_sha256')]:
        require(ctx.bound(root/(stem+'.json'))['sha256']==pre[key])
    speed=ctx.output(root/'SPEED_WINDOWS.json')
    require(len(speed)==100 and speed==speed_rows([dict(id=registered_id(r['key']),L=len(r['candidate_ids'])) for r in rows]))
    return p


def recheck_seed(ctx,seed,p,result):
    from control04 import recheck04
    from wfledger.storage import canonical,digest
    tag='s'+str(seed)
    out=ctx.root/tag
    launch,ck,conf=LOCKS[seed]
    models=ctx.read(ctx.config['models'])
    require(models['launch'][str(seed)]['sha256']==launch)
    if seed==20261008:require(str(seed) not in models['checkpoints'] and models['terminal08'])
    expected=dict(checkpoint_sha256=ck,config_sha256=conf,source_sha256=SOURCE,epoch=150,
                  model='Wayformer',torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest')
    require(result['seed']==seed and result['gpu']==device_pin(ctx)['mig_uuid'] and result['model']==expected)
    for k in ('common','cache_sha256','windows','actions'):require(result[k]==p[k])
    for k,stem in [('index','INDEX'),('header','HEADER'),('completion','COMPLETE')]:
        require(result[k]==ctx.bound(out/(stem+'.json')))
    spec=dict(ctx.bound(ctx.root/(tag+'.controls.json')),input_preflight=p['preflight'])
    require(result['controls']==spec)
    ctx.read(spec)
    index=ctx.read(result['index'])
    header=ctx.read(result['header'])
    require(index['header_sha256']==result['header']['sha256'])
    sha=result['index']['sha256']
    require(ctx.read(result['completion'])==dict(ledger_sha256=sha,windows=p['windows'],actions=p['actions']))
    obj=recheck04(out,sha,'formal',ctx.root/'cache',p['cache_sha256'],spec,
                  expected_model=expected,tool=digest(canonical(ctx.config['sources'])))
    require(obj.index==index and obj.header==header and len(obj.windows)==p['windows']
            and sum(len(w['actions']) for w in obj.windows)==p['actions'])
    return obj