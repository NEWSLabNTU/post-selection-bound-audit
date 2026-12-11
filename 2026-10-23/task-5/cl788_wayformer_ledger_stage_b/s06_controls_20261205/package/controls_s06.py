"""Wayformer CL143 port and separate CL131 batch-flip port; history cache only."""
import argparse,ast,csv,inspect,json,os,sys,traceback
from datetime import datetime
from pathlib import Path
import numpy as np
from wfledger.history import Action,build_action,input_sha,load_cache_index,load_window
from wfledger.storage import array_sha,canonical,digest,file_sha,json_new,json_verified,npz_new

HERE=Path(__file__).resolve().parent
KINDS=('P1','P2','P3')
def now():return datetime.now().astimezone().isoformat(timespec='milliseconds')
def write(p,v):json_new(p,v);return dict(path=str(p),sha256=file_sha(p))
def event(tag,value):print(tag,json.dumps(value,sort_keys=True,allow_nan=False),flush=True)
def loc(function):
    lines,start=inspect.getsourcelines(function);p=Path(inspect.getsourcefile(function)).resolve()
    return dict(path=str(p),start_line=start,end_line=start+len(lines)-1,sha256=file_sha(p))
def load_request(path,wanted):
    cfg=json_verified(path,wanted)
    for name,h in cfg['package_files'].items():
        if file_sha(HERE/name)!=h:raise ValueError('package bytes differ: '+name)
    return cfg
def invalid_slots(mask):return np.flatnonzero(~mask.any(axis=1)).tolist()
def edit_object_values(obj,mask,kind,idx,slots=None):
    """Common edit path: all 39 channels and all 21 frames; no mask edits."""
    slots=invalid_slots(mask) if slots is None else list(slots)
    out=obj.copy()
    if kind=='P1':out[slots,:,:]=np.float32(7)
    elif kind=='P2':
        occupied=[k for k in range(1,32) if mask[k].any()]
        if not occupied:return out,True
        out[slots,:,:]=obj[occupied[0],:,:]
    elif kind=='P3':
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113,143,idx])))
        v=rng.uniform(-50,50,size=(len(slots),21,39)).astype(np.float32)
        v[v>=np.float32(50)]=np.nextafter(np.float32(50),np.float32(0))
        out[slots,:,:]=v
    else:raise ValueError(kind)
    if not np.isfinite(out).all():raise ValueError('nonfinite edited input')
    if out.tobytes()==obj.tobytes():raise ValueError('perturbation leaves input unchanged')
    keep=[k for k in range(32) if k not in slots]
    if out[keep].tobytes()!=obj[keep].tobytes():raise ValueError('nonselected slot changed')
    return out,False

def entry(window,fields,ids,arm,ordinal,idx,o=-1):
    inv=invalid_slots(fields['obj_trajs_mask'])
    if 0 in inv:raise ValueError('target has no valid history')
    metadata=dict(arm=arm,ordinal=ordinal,rng_index=idx,window_id=window.identity,
        key=window.key,o_slot=o,object_id=window.slot_ids[o] if o>=0 else None,
        slot_ids=list(ids),fully_invalid_slots=inv,input_sha256=input_sha(window,fields,ids))
    return dict(meta=metadata,fields={**fields,**window.maps})
def make_data(cfg):
    pre=json_verified(cfg['preflight']['path'],cfg['preflight']['sha256'])
    speed=json_verified(cfg['speed']['path'],cfg['speed']['sha256'])
    cache=load_cache_index(cfg['cache']['path'],cfg['cache']['sha256'])
    if pre['checks']!='pass' or pre['speed_sha256']!=cfg['speed']['sha256'] or pre['cache_sha256']!=cfg['cache']['sha256']:raise ValueError('input binding differs')
    rows=cache['windows'];byid={f"{r['key']['recording_id']}|{r['key']['anchor_us']}|{r['key']['center_id']}":r for r in rows}
    ar=[r for r in rows if sum(x is not None for x in r['slot_ids'])-1<31]
    ar.sort(key=lambda r:r['window_id'])
    A=[]
    for i,r in enumerate(ar):
        w=load_window(cfg['cache']['path'],r);x=entry(w,w.s0,w.slot_ids,'A',i,i)
        if x['meta']['fully_invalid_slots']!=list(range(1+w.occupancy,32)):raise ValueError('A invalid-tail differs')
        A.append(x)
    B=[];Bb=[];native=[]
    for sr in speed:
        w=load_window(cfg['cache']['path'],byid[sr['id']]);native.append(entry(w,w.s0,w.slot_ids,'speed',len(native),-1))
        if w.occupancy!=31:raise ValueError('speed-list S0 is not full')
        start=len(B)
        for o in range(1,32):
            fields,ids=build_action(w,Action('D',o));idx=len(B)
            x=entry(w,fields,ids,'B',idx,100000+idx,o)
            if x['meta']['fully_invalid_slots']!=[31]:raise ValueError('B invalid-tail differs')
            B.append(x)
        Bb.append(list(range(start,len(B))))
    if (len(A),len(B),len(native))!=(959,3100,100):raise ValueError('registered support counts differ')
    Ab=[list(range(i,min(i+128,len(A)))) for i in range(0,len(A),128)]
    return A,Ab,B,Bb,native
def positive_selection(A):
    for x in A:
        mask=x['fields']['obj_trajs_mask']
        for k in range(1,32):
            if mask[k].any():
                return dict(arm_ordinal=x['meta']['ordinal'],window_id=x['meta']['window_id'],key=x['meta']['key'],
                    slot=k,object_id=x['meta']['slot_ids'][k],perturbation='P1',constant=7,
                    rule='From arm A ordinal 0 take first window with a history-valid non-target slot; take lowest native eligible slot')
    raise ValueError('Arm A has no positive-control eligible slot; no forward permitted')
def layouts(native):
    rows=[]
    for k in range(len(native)):
        other=[j for j in range(len(native)) if j!=k][:7];rev=other[::-1];m=len(other)//2
        rows.append(dict(target=k,alone=[k],first=[k]+other,last=other+[k],middle_reversed=rev[:m]+[k]+rev[m:]))
    return rows
def adapter_metadata():
    p=HERE/'wfledger/adapter.py';tree=ast.parse(p.read_text());f=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='forward')
    return dict(path=str(p),sha256=file_sha(p),forward_start_line=f.lineno,forward_end_line=f.end_lineno,
                assembly_lines=[n.lineno for n in ast.walk(f) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='history' for t in n.targets)])
def prepare(cfg,cfgsha):
    out=Path(cfg['work'])/'prepare';out.mkdir()
    A,Ab,B,Bb,native=make_data(cfg);selected=positive_selection(A)
    refs={}
    for name,value in [('A_INPUTS.json',[x['meta'] for x in A]),('B_INPUTS.json',[x['meta'] for x in B]),
                       ('A_BATCHES.json',Ab),('B_BATCHES.json',Bb),('BATCH_INPUTS.json',[x['meta'] for x in native]),('BATCH_LAYOUTS.json',layouts(native))]:
        refs[name]=write(out/name,value)
    pos=write(out/'POSITIVE_SELECTION.json',dict(at=now(),selection=selected,config_sha256=cfgsha,inputs=refs['A_INPUTS.json'],batches=refs['A_BATCHES.json']))
    bind=dict(at=now(),historical_field='11 月无绑定记录',config_sha256=cfgsha,seed=20261006,checkpoint=cfg['checkpoint'],cache=cfg['cache'],speed=cfg['speed'],
        registered_method=cfg['registered_method'],package_files=cfg['package_files'],ordered=refs,positive_selection=pos,loaded_adapter_candidate=adapter_metadata(),
        injection=loc(edit_object_values),input_provider=loc(forward_fields),forward_provider=loc(do_forward),no_forward_executed=True)
    ref=write(out/'BINDING.json',bind);event('S06_CONTROLS_PREPARED',dict(binding=ref,positive=selected))

def forward_fields(inputs,batch,kind=None,positive=None):
    """Shared original/perturbed assembly; only obj_trajs is replaced."""
    rows=[];skips=[]
    for i in batch:
        x=inputs[i];f=x['fields'];v=f['obj_trajs'];skip=False
        if positive is not None and i==positive['arm_ordinal']:
            v,skip=edit_object_values(v,f['obj_trajs_mask'],'P1',x['meta']['rng_index'],[positive['slot']])
        elif kind in KINDS:v,skip=edit_object_values(v,f['obj_trajs_mask'],kind,x['meta']['rng_index'])
        rows.append(dict(obj_trajs=v,obj_trajs_mask=f['obj_trajs_mask'],map_polylines=f['map_polylines'],
                         map_polylines_mask=f['map_polylines_mask'],track_index_to_predict=f['track_index_to_predict']))
        skips.append(skip)
    return {k:np.stack([r[k] for r in rows]) for k in rows[0]},skips
def do_forward(adapter,fields,log,metadata):
    log.write(json.dumps(dict(at=now(),event='before_forward',**metadata),sort_keys=True)+'\n');log.flush()
    return adapter.forward(fields)
def take(pred,index):return tuple(v[index:index+1] for v in pred)
def comparison(a,b):
    t,p,i=a;u,q,j=b
    delta=t.astype(np.float64)-u.astype(np.float64)
    return dict(traj_bitwise=t.tobytes()==u.tobytes(),prob_bitwise=p.tobytes()==q.tobytes(),top1_same=bool(np.array_equal(i,j)),
        max_abs_xy=float(np.abs(delta[...,:2]).max()),max_abs_all_parameters=float(np.abs(delta).max()),
        max_euclidean_xy=float(np.hypot(delta[...,0],delta[...,1]).max()),max_abs_probability=float(np.abs(p.astype(np.float64)-q.astype(np.float64)).max()),
        nonfinite=not bool(np.isfinite(u).all() and np.isfinite(q).all()))
def pass_group(adapter,inputs,batches,kind,out,log):
    n=len(inputs);pred=(np.empty((n,6,60,5),np.float32),np.empty((n,6),np.float32),np.empty(n,np.int16));skipped=[False]*n
    for ib,b in enumerate(batches):
        fields,skip=forward_fields(inputs,b,kind)
        result=do_forward(adapter,fields,log,dict(arm=inputs[0]['meta']['arm'],pass_name=kind,batch=ib,indices=b))
        for dest,v in zip(pred,result):dest[b]=v
        for k,v in zip(b,skip):skipped[k]=v
    npz_new(out/(kind+'.npz'),dict(trajectory=pred[0],probability=pred[1],top1=pred[2]))
    event('S06_T3_PASS',dict(at=now(),arm=inputs[0]['meta']['arm'],pass_name=kind,inputs=n,skipped=sum(skipped)))
    return pred,skipped
def positive_control(adapter,A,Ab,selection,out,log):
    batch=next(b for b in Ab if selection['arm_ordinal'] in b);position=batch.index(selection['arm_ordinal'])
    f,_=forward_fields(A,batch);a=do_forward(adapter,f,log,dict(control='positive_original',batch=batch,position=position))
    f,_=forward_fields(A,batch,positive=selection);b=do_forward(adapter,f,log,dict(control='positive_P1',batch=batch,position=position))
    left,right=take(a,position),take(b,position);cmp=comparison(left,right);changed=not(cmp['traj_bitwise'] and cmp['prob_bitwise'])
    npz_new(out/'POSITIVE_OUTPUTS.npz',dict(original_trajectory=left[0],edited_trajectory=right[0],original_probability=left[1],edited_probability=right[1]))
    result=dict(at=now(),selection=selection,position=position,batch_indices=batch,comparison=cmp,original_top1=int(left[2][0]),edited_top1=int(right[2][0]),
        changed_trajectory=not cmp['traj_bitwise'],changed_mode_scores=not cmp['prob_bitwise'],passed=changed,outputs_sha256=file_sha(out/'POSITIVE_OUTPUTS.npz'))
    write(out/'POSITIVE_CONTROL.json',result);event('S06_POSITIVE_CONTROL',result)
    if not changed:raise ValueError('fixed positive-control case unchanged; no replacement and no T3 continuation')
    return result
def t3(adapter,data,bind,out,log):
    A,Ab,B,Bb,_=data;selection=json_verified(bind['positive_selection']['path'],bind['positive_selection']['sha256'])['selection']
    positive=positive_control(adapter,A,Ab,selection,out,log);summary={};allrows=[]
    for name,inputs,batches in [('A',A,Ab),('B',B,Bb)]:
        dest=out/name;dest.mkdir();baseline,_=pass_group(adapter,inputs,batches,'R0',dest,log);repeat,_=pass_group(adapter,inputs,batches,'R0prime',dest,log)
        controls=[comparison(take(baseline,i),take(repeat,i)) for i in range(len(inputs))]
        write(dest/'REPEAT.json',dict(inputs=len(inputs),rows=controls))
        if not all(x['traj_bitwise'] and x['prob_bitwise'] and x['top1_same'] for x in controls):raise ValueError('original repeat differs; attribution stopped')
        rows=[dict(**x['meta'],repeat=controls[i],perturbations={}) for i,x in enumerate(inputs)]
        stats={}
        for kind in KINDS:
            pred,skips=pass_group(adapter,inputs,batches,kind,dest,log);comp=[]
            for i,row in enumerate(rows):
                v=dict(skipped=skips[i]) if skips[i] else dict(skipped=False,**comparison(take(baseline,i),take(pred,i)))
                row['perturbations'][kind]=v
                if not skips[i]:comp.append(v)
            stats[kind]=dict(inputs=len(comp),skipped=sum(skips),changed=sum(not(x['traj_bitwise'] and x['prob_bitwise'] and x['top1_same']) for x in comp),
                top1_changes=sum(not x['top1_same'] for x in comp),nonfinite=sum(x['nonfinite'] for x in comp),
                max_abs_xy=max(x['max_abs_xy'] for x in comp),max_abs_all_parameters=max(x['max_abs_all_parameters'] for x in comp),
                max_abs_probability=max(x['max_abs_probability'] for x in comp))
        write(dest/'PER_INPUT.json',rows);allrows.extend(rows)
        summary[name]=dict(inputs=len(inputs),batches=len(batches),repeat_bitwise=True,perturbations=stats,
            files={p.name:file_sha(p) for p in sorted(dest.iterdir()) if p.is_file()})
    sensitive=any(v['changed'] for g in summary.values() for v in g['perturbations'].values())
    result=dict(at=now(),status='completed_padding_sensitive' if sensitive else 'completed_bitwise_invariant',groups=summary,positive_control_sha256=file_sha(out/'POSITIVE_CONTROL.json'),
                binding_sha256=file_sha(Path(bind['positive_selection']['path']).parent/'BINDING.json'),model=adapter.identity,interpretation='Reproducible padding effects are reported, without changing registered scoring or padding')
    write(out/'T3_RECEIPT.json',result);event('S06_T3_COMPLETE',result)

def changed_batch(adapter,data,bind,out,log):
    from wfledger.packing import compare_window,coordinate_status
    native=data[-1];ls=layouts(native);rows=[];saved={k:[] for k in ('alone','first','last','middle_reversed')}
    for row in ls:
        k=row['target'];preds={}
        for name in saved:
            order=row[name];position=order.index(k);fields,_=forward_fields(native,order)
            for field,value in fields.items():
                if value[position].tobytes()!=native[k]['fields'][field].tobytes():raise ValueError('batch target input changed')
            p=do_forward(adapter,fields,log,dict(control='independent_batch_flip',target=k,layout=name,member_ordinals=order,position=position))
            preds[name]=take(p,position);saved[name].append(preds[name])
        for name in ('first','last','middle_reversed'):
            diff=next(compare_window(preds['alone'],preds[name]))
            rows.append(dict(target_ordinal=k,window_id=native[k]['meta']['window_id'],input_sha256=native[k]['meta']['input_sha256'],layout=name,
                member_ordinals=row[name],position=row[name].index(k),**diff,**comparison(preds['alone'],preds[name])))
        if (k+1)%10==0:event('S06_BATCH_PROGRESS',dict(at=now(),windows=k+1,total=100))
    for name,values in saved.items():
        npz_new(out/(name+'.npz'),dict(trajectory=np.concatenate([v[0] for v in values]),probability=np.concatenate([v[1] for v in values]),top1=np.concatenate([v[2] for v in values])))
    write(out/'PER_COMPARISON.json',rows);maximum=max(x['max_xy_mm'] for x in rows)
    result=dict(at=now(),status=coordinate_status(maximum),windows=100,comparisons=len(rows),max_xy_mm=maximum,top1_flips=sum(x['top1_flip'] for x in rows),
        integrity='pass',model=adapter.identity,speed_sha256=bind['speed']['sha256'],files={p.name:file_sha(p) for p in out.iterdir() if p.is_file()},
        binding_sha256=file_sha(Path(bind['positive_selection']['path']).parent/'BINDING.json'))
    write(out/'CHANGED_BATCH_RECEIPT.json',result);event('S06_CHANGED_BATCH_COMPLETE',result)

def run(cfg,cfgsha,mode):
    import torch
    from model import production_adapter
    from wfledger.adapter import WayformerAdapter
    prep=Path(cfg['work'])/'prepare';binding=json_verified(prep/'BINDING.json',cfg['prepared_binding_sha256'])
    if binding['config_sha256']!=cfg['preparation_config_sha256']:raise ValueError('preparation config lineage differs')
    data=make_data(cfg)
    for key,value in [('A_INPUTS.json',[x['meta'] for x in data[0]]),('B_INPUTS.json',[x['meta'] for x in data[2]]),('A_BATCHES.json',data[1]),('B_BATCHES.json',data[3]),('BATCH_INPUTS.json',[x['meta'] for x in data[-1]]),('BATCH_LAYOUTS.json',layouts(data[-1]))]:
        if json_verified(binding['ordered'][key]['path'],binding['ordered'][key]['sha256'])!=value:raise ValueError('prepared inputs or packing changed: '+key)
    out=Path(cfg['work'])/mode;out.mkdir()
    adapter,source=production_adapter(json_verified(cfg['model_bindings']['path'],cfg['model_bindings']['sha256']),20261006,'cuda:0')
    original=json_verified(cfg['original_control']['path'],cfg['original_control']['sha256'])
    if adapter.identity!=original['model']:raise ValueError('actual model identity differs from formal seed06')
    loaded=dict(at=now(),config_sha256=cfgsha,model=adapter.identity,source=source,adapter=loc(WayformerAdapter.forward),
        injection=loc(edit_object_values),provider=loc(forward_fields),forward=loc(do_forward),package_files=cfg['package_files'])
    if loaded['adapter']['sha256']!=cfg['package_files']['wfledger/adapter.py']:raise ValueError('loaded adapter differs')
    write(out/'LOADED.json',loaded)
    torch.cuda.reset_peak_memory_stats()
    with (out/'FORWARD_EVENTS.jsonl').open('x',encoding='utf-8') as log:
        try:
            (t3 if mode=='t3' else changed_batch)(adapter,data,binding,out,log)
        except Exception as exc:
            write(out/'ERROR.json',dict(at=now(),error_type=type(exc).__name__,error=str(exc),traceback=traceback.format_exc()))
            raise
        finally:
            write(out/'GPU_MEMORY.json',dict(at=now(),max_allocated=torch.cuda.max_memory_allocated(),max_reserved=torch.cuda.max_memory_reserved()))

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('prepare','t3','batch'));p.add_argument('--config',required=True);p.add_argument('--config-sha',required=True);a=p.parse_args()
    cfg=load_request(a.config,a.config_sha)
    if a.mode=='prepare':prepare(cfg,a.config_sha)
    else:run(cfg,a.config_sha,a.mode)
if __name__=='__main__':main()
