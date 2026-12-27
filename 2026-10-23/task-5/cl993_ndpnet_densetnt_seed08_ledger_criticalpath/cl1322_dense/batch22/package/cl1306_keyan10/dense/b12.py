"""Independent CL1305 source candidate, no CLI, credential, dataset loader or device selection.
An approved parent would bind the same DD01.Dense class to both B1 and B2. No activation here.
Rows preserve native mode order, raw21..80, world coordinates. Archive index kept separately.
"""
from hashlib import sha256
from .storage import placement, Store
from types import SimpleNamespace
import json,struct,io,sys
DEVICES=('GPU-24d17003-cd42-7adc-fa80-2da689e6f151','GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
SEEDS=(20261006,20261007,20261008)
WEIGHTS={20261006:'3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce',
         20261007:'9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156',
         20261008:'205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d'}
ENTRY='b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461'
GENERATOR='36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a'
WINDOWS='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
SIZE=5845
def ok(x):
    if not x:raise ValueError('unaccepted source')
def h(x):return sha256(x).hexdigest()
def wire(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
def layout(original):
    ok(h(original)==WINDOWS)
    rows=[json.loads(s) for s in original.splitlines()]
    ok(len(rows)==len(set(x['window_id'] for x in rows))==len(set(x['scenario_id'] for x in rows))==5858)
    counts=[]; total=deletions=replacements=0
    for r in rows:
        a,b=r['roster'],r['outside'];n=len(a)-1
        ok(a[0]==r['sdc_id'] and 0<=n<=31 and (not b or n==31) and len(set(a+b))==len(a+b))
        count=1+2*n+n*len(b)
        counts.append((total,count));total+=count;deletions+=n;replacements+=n*len(b)
    ok((total,deletions,replacements)==(3299254,148468,2996460))
    # Assignment is seed-independent. No reordering within a window or within either physical stream.
    load=[0,0];slot={}
    for i in sorted(range(len(rows)),key=lambda i:(-counts[i][1],i)):
        j=int(load[1]<load[0]);slot[i]=j;load[j]+=counts[i][1]
    return tuple((i,r,*counts[i],DEVICES[slot[i]]) for i,r in enumerate(rows))
def bound_model(site,seed,card,domain):
    ok(__debug__ and not sys.flags.optimize and seed in SEEDS and card in DEVICES and domain in ('B1','B2'))
    ok(site.authenticated(domain,seed,card,ENTRY,GENERATOR,WINDOWS) is True)
    torch, np, entry = site.locked_modules()
    ok(torch.cuda.device_count()==1 and site.visible_physical_uuid()==card)
    torch.manual_seed(seed);np.random.seed(seed);torch.set_num_threads(1)
    torch.set_float32_matmul_precision('highest')
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    torch.backends.cudnn.benchmark=False
    # No fallback to an unregistered kernel profile. The signed deterministic profile must also hold.
    ok(site.live_environment('before_load',domain,card) is True)
    p,b=site.checkpoint(seed)
    ok(p.name=='last.pt' and h(b)==WEIGHTS[seed])
    args=SimpleNamespace(seed=seed,checkpoint=p,allow_any_checkpoint=False)
    path=entry.Dense(args,site.fresh_log_directory())
    model=path.load(torch.load(io.BytesIO(b),map_location='cpu',weights_only=False),args).to('cuda:0').eval()
    site.observe_load(path,model)
    ok(site.live_environment('after_load',domain,card) is True)
    def one(item):
        ok(not model.training and site.confirm_history_inputs(item,domain) is True)
        with torch.inference_mode(),torch.autocast('cuda',enabled=False):
            xy,p=path.predict(model,item,'cuda:0')
        site.observe_call(model,item,xy,p)
        ok(xy.shape==(6,60,2) and p.shape==(6,))
        ok(xy.dtype.kind==p.dtype.kind=='f' and xy.dtype.itemsize<=8 and p.dtype.itemsize<=8)
        x=np.ascontiguousarray(xy,dtype='<f8');s=np.ascontiguousarray(p,dtype='<f8')
        # CL1152 erratum. Six native log scores selected from the grid.
        ok(np.isfinite(x).all() and np.isfinite(s).all())
        ok(site.live_environment('forward',domain,card) is True)
        return x,s,int(s.argmax())
    return path,one,entry
def identity(seed,row,key,roster,outgoing,incoming):
    return sha256(wire(['DenseTNT',seed,WEIGHTS[seed],row['window_id'],row['scenario_id'],
                        row['sdc_id'],20,row['pose'],key,list(roster),outgoing,incoming])).digest()
def b1(site,seed,card,original):
    plan=layout(original)
    budgets,approved,roots,fds,wave=site.authenticated_disk_assignment(seed,card,WINDOWS,WEIGHTS[seed])
    ok(seed in wave and site.no_prior_attempt_and_order_bound(wave,seed,card) is True)
    selected,allocated=site.linked_layout(plan)
    ok(site.assignment_and_space(seed,card,selected,SIZE,allocated) is True)
    store=Store(fds,roots,selected,approved,site,wave)
    path,one,entry=bound_model(site,seed,card,'B1')
    for i,r,k,n,uuid in site.batch_sequence(plan):
        ok(uuid==card and not site.keep)
        raw=site.history_only(r)
        ok(h(raw)==r['payload_sha256'])
        ctx=path.window(raw,r)
        ok(ctx['scene'].scenario_id==r['scenario_id'])
        site.observe_anchor(ctx,r)
        initial=path.digest(ctx)
        digest=sha256(); count=0
        with store.window(i,k,n,seed,card) as dst:
            for key,roster,o,a in entry.actions(r):
                ok(count<n and site.compare_physical(i,count,key,roster,o,a) is True)
                # DD01 checks normalized states, validity, type and span order at the native boundary.
                item=path.make_input(ctx,roster,{})
                x,p,best=one(item)
                rawrow=struct.pack('<IB',k+count,best)+x.tobytes()+p.tobytes()+identity(seed,r,key,roster,o,a)
                ok(len(rawrow)==SIZE and dst.write(rawrow)==SIZE)
                digest.update(rawrow);count+=1
            ok(count==n and path.digest(ctx)==initial)
            ok(site.bind_pending_hash(seed,card,i,k,n,digest.hexdigest()) is True)
    ok(site.live_environment('end','B1',card) is True)
    return site.close_for_independent_readback('B1',seed,card)
def bound_training_items(site,seed):
    # DD05:25-31. Only the separately authorized inference process has access to these items.
    D,reader=site.bound_training_input_modules(seed)
    roster=tuple(site.authenticated_root_roster(seed))
    ok(len(set(roster))==len(roster)==100)
    for root in roster:
        with reader.open_bound_inference_only(root) as src:
            for scene,sdc in src.designated_sdc_in_order():
                raw=D.read_item(src.connection,scene,sdc)
                x=D.assert_no_future(D.inference_item(raw,src.goals))
                yield (root,scene,sdc),x
def b2_forward(site,seed,card):
    # Only training records. Future labels and calibration stay in a separate approved training stage.
    _,one,_=bound_model(site,seed,card,'B2')
    seen=set()
    with site.private_training_predictions(seed) as pipe:
        for key,item in bound_training_items(site,seed):
            ok(key not in seen and site.check_training_member(key,len(seen)) is True)
            seen.add(key)
            x,p,best=one(item)
            ok(pipe.append(key,x,p,best) is True)
        ok(len(seen)==36854 and site.training_cohort_complete(100,seen) is True)
    ok(site.live_environment('end','B2',card) is True)
    return site.close_for_independent_readback('B2',seed,card)
def b2_table(site,seed):
    ok(site.reconcile_same_loaded_build_and_model(seed) is True)
    ok(seed in SEEDS and site.separate_training_calibration_grant(seed,WEIGHTS[seed]) is True)
    np,L,B=site.checked_calibration_modules()
    top=[];v=[];truth=[];selected=[];seen=set()
    for key,c,p in site.ordered_training_pairs(seed):
        ok(key not in seen);seen.add(key)
        ok(site.check_training_member(key,len(v)) is True and c.key==p.key==key)
        ok(int(p.scores.argmax())==p.top and p.xy60.shape==(6,60,2) and c.y.shape==(30,2))
        top.append(L.to_heading(p.xy60[p.top,:30],c.pose))
        truth.append(c.y); v.append(c.v0);selected.append(c.selected)
    ok(len(v)==36854 and len({k[0] for k in seen})==100)
    y,t,v,u=map(np.asarray,(truth,top,v,selected))
    ok(u.dtype==np.bool_ and v.shape==u.shape==(36854,) and B.pairing_ok(t,v))
    mask=u & (v>=.5)
    ok(np.isfinite(v).all() and np.isfinite(t).all() and np.isfinite(y[mask]).all())
    cuts,table,counts=B.table(v[mask],(t-y)[mask])
    ok(cuts.shape==(9,) and table.shape==(10,30,2) and counts.shape==(10,) and min(counts)>=5)
    return site.private_table_and_independent_check(seed,cuts,table,counts,mask)
