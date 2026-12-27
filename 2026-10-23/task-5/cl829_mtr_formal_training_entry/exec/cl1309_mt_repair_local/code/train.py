"""CL829 WOMD training domain adapter. Library only. Input keys from build_membership L95-98.
The prediction process has no access to future or sealed errors. The second process needs
a distinct training-side grant, and receives only permitted corresponding records."""
import hashlib,json,csv,io
import numpy as np
def need(q):
    if not q:raise ValueError('MTR training identity')
def check(b,h):
    need(hashlib.sha256(b).hexdigest()==h)
def identity(x):
    return x['root_id'],x['scenario_id'],x['center_objects_id']
def bind(order,membership,cfg,pin,roots):
    check(order,pin['order']);check(membership,pin['membership']);check(cfg,pin['run_config_sha256'])
    m=json.loads(cfg)
    need(m['mtr']['order']['sha256']==pin['order'] and m['fields']['seed']['value']==int(pin['seed']))
    roots={x['root_id']:x for x in roots}
    need(len(roots)==100)
    keep={}
    for line in membership.splitlines():
        x=json.loads(line);k=identity(x)
        need(k not in keep and x['h5_name']=='0.h5' and x['artifact_sha256']==roots[k[0]]['artifact'])
        keep[k]=x
    need(len(keep)==486484 and len({k[1:] for k in keep})==len(keep))
    need(len({(k[0],v['record_key']) for k,v in keep.items()})==len(keep))
    need(len({(k[0],v['reference_key']) for k,v in keep.items()})==len(keep))
    remaining=set(keep)
    for line in order.splitlines():
        x=json.loads(line);k=identity(x)
        need(k in remaining and x==keep[k]);remaining.remove(k)
    need(not remaining)
    return keep
def training_ego(provider,roots,keep):
    # Roster order by authenticated root, then MTR H5 link address, never hash/set order.
    seen=set();catalog=set()
    for r in roots:
        rid=r['root_id'];sdc=provider.training_sdc_only(rid,r['identity_original_sha_only'])
        need(not catalog.intersection(sdc));catalog.update(sdc)
        prev=-1;hit=set();mapped=0
        with provider.mtr_history_root(r['train_mtr_241'],r['artifact'],r['complete_sha']) as src:
            for address,record,scene,center in src.index_in_link_order():
                need(address>prev and scene in sdc);prev=address
                k=(rid,scene,center)
                if k not in keep:continue
                need(record==keep[k]['record_key'] and k not in seen)
                seen.add(k);mapped+=1
                if center==sdc[scene]:
                    need(scene not in hit);hit.add(scene)
                    yield k,src.history_and_map_only(record)
            need(mapped==int(r['reference_rows']))
            provider.sdc_coverage(rid,len(sdc),len(hit))
    need(len(catalog)==48379 and seen==set(keep))
def forward(provider,pin,roots):
    cfg,order,membership=provider.authenticated_training_material(pin)
    keep=bind(order,membership,cfg,pin,roots)
    with provider.epoch40_training_only(pin,precision='highest') as (adapter,live),provider.private_predictions(pin) as emit:
        for k in ('checkpoint_sha256','run_config_sha256','anchors_sha256','nms_source_sha256','mtr_source_sha256'):
            need(live[k]==pin[k])
        need(live['epoch']==40 and live['seed']==int(pin['seed']) and live['precision']=='highest')
        for k,item in training_ego(provider,roots,keep):
            need(provider.no_future(item))
            ids,y,p,selected=adapter.native_raw_queries(item)
            need(np.array_equal(ids,np.arange(64)) and y.ndim==3 and y.shape[0]==64 and y.shape[1]>=30 and y.shape[2]>=2)
            need(p.shape==(64,) and np.isfinite(y).all() and np.isfinite(p).all() and (p>=0).all())
            need(provider.original_softmax_verified(p) and len(set(selected))==len(selected)==6 and set(selected)<=set(ids))
            j=int(np.argmax(p))
            x=np.asarray(y[:,:30,:2],dtype=np.float64)
            mu=np.sum(p.astype(np.float64)[:,None,None]*x,axis=0,dtype=np.float64)
            need(emit.append(k,x[j],mu,j,tuple(selected),j not in selected) is True)
        return emit.seal()
def residuals(pairs):
    seen=set()
    for k,p,truth in pairs:
        need(k==p.key==truth.key and k not in seen);seen.add(k)
        # CL268 criteria and heading frame supplied by the bound reader.
        if not truth.past_19_20 or not truth.future_first30 or truth.cv is None:continue
        v=truth.speed
        need(np.isfinite(v) and v>=0)
        x=np.stack([p.top,p.mix,truth.cv,truth.y])
        need(x.shape==(4,30,2) and np.isfinite(x).all())
        yield k,v,x[0]-x[3],x[1]-x[3],x[3]-x[2],np.linalg.norm(x[0]-x[3],axis=1).mean()*1000
def table(sealed_training):
    moving=[(v,e) for k,v,e,*_ in sealed_training if v>=.5]
    v=np.asarray([x[0] for x in moving],dtype=np.float64)
    e=np.asarray([x[1] for x in moving],dtype=np.float64)
    need(len(v)>=50 and np.isfinite(v).all() and np.isfinite(e).all() and e.shape==(len(v),30,2))
    cuts=np.quantile(v,np.arange(1,10)/10,method='linear')
    g=np.searchsorted(cuts,v,side='right')
    count=np.bincount(g,minlength=10);need(count.min()>=5)
    a=np.stack([np.median(e[g==i],axis=0) for i in range(10)])
    need(np.isfinite(a).all())
    return cuts,a,count
def correct(speed,xy,cuts,values):
    need(np.isfinite(speed) and speed>=0)
    return xy if speed<.5 else xy-values[np.searchsorted(cuts,speed,side='right')]
