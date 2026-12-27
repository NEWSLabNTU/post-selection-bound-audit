"""One fresh process per seed. No data discovery, reuse, background waiter or label interface."""
import os,sys,json,subprocess
from pathlib import Path
from census import require
GPU='GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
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
    require(seed in LOCKS and os.environ['CUDA_VISIBLE_DEVICES']==GPU and os.environ['CUBLAS_WORKSPACE_CONFIG']==':4096:8')
    hardware=subprocess.check_output(['nvidia-smi','-i','1','--query-gpu=uuid,memory.free,driver_version',
                      '--format=csv,noheader,nounits'],text=True).strip().split(',')
    require(hardware[0].strip()==GPU and hardware[2].strip()=='570.124.06'
            and int(hardware[1])>=ctx.permit['minimum_free_MiB']>0)
    require(ctx.permit['coordinator_clearance'] and ctx.permit['accepted_comparison']==projection['comparison']['sha256'])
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
    return dict(seed=seed,cache_sha256=sha,common=projection['common'],model=adapter.identity,
                gpu=GPU,header=ctx.bound(out/'HEADER.json'),index=ctx.bound(out/'INDEX.json'),
                completion=ctx.bound(out/'COMPLETE.json'),controls=spec,actions=actions,windows=len(common))
