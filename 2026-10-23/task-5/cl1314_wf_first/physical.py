"""Use only in the original restricted 241 CPU parent. No default authority."""
from .receipts import SEEDS, APP, MH, F_PIN, accepted, need, sha, wire
from pathlib import Path
from types import SimpleNamespace as NS
import hashlib, json, os, pwd, resource, socket, sys
import numpy as np

CACHE=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/action_cache')
CI='64cd34cf4b8292fd044593a51c6f8151b08bd523408a5d69b50d73f034672a72'
OUT=Path('/home/thsxw/WF_O_CL1306')
EXCEPTIONS='9beaa1711a0d286fcad77292338b89b7e69e38d8b4b8bfad348615576b6fb3d5'

def bind(auth,m,modules,receipts,F_bytes,files_bytes):
    # No training table, truth, F or O file opened here. The parent supplies authenticated receipts.
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()!=0)
    need(pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(auth.original_cpu_runtime(sys.executable,os.getpid(),m,modules,MH) is True)
    z=accepted(auth,receipts,F_bytes,files_bytes)
    files=json.loads(files_bytes)
    for key,name in [('H','wfledger.history'),('A','wfledger.adapter'),('L','wfledger.ledger'),
                     ('arc','wayformer.archive'),('src','wayformer.sources'),('order','wayformer.order'),
                     ('binding','wayformer.binding'),('spec','wayformer.order_origin'),('facts','wayformer.facts')]:
        mod=getattr(modules,key)
        rel=name.replace('.','/')+'.py'
        p=Path(APP)/rel
        need(sys.modules[name] is mod and Path(mod.__file__).resolve(strict=True)==p and sha(p.read_bytes())==files[rel])
    need(sha(Path(modules.exceptions.__file__).read_bytes())==EXCEPTIONS)
    need(modules.src.PINS is modules.binding.PINS and modules.src.SOURCE is modules.spec.SOURCE)
    need(modules.src.ORIGINS is modules.facts.ORIGINS and modules.order.PINS is modules.binding.PINS)
    need(modules.L.validate_prediction is modules.A.validate_prediction)
    for s in SEEDS:
        f=z[s].f
        spec=modules.spec.SOURCE[s]
        need(f['path']==modules.facts.ORIGINS[s]['F'] and f['code']==modules.L.code_sha256())
        need(f['cache']==spec['action_cache_index_sha256']==CI and spec['action_cache']==str(CACHE))
        need(f['model']['model']=='Wayformer' and f['model']['epoch']==150)
    return NS(m=m,u=modules,z=z,auth=auth)

def stage_objects(row,slots,outs):
    # Original K14 stage metadata, re-indexed by object identity in native WF action order.
    items=list(row['context'])+list(row['outside'])
    by={x['track_id']:x for x in items}
    ids=[x for x in slots[1:] if x is not None]
    need(len(by)==len(items)==row['N']==len(ids)+len(outs) and set(by)==set(ids+list(outs)))
    for i,x in enumerate(items,1):
        need(x['rank']==i and type(x['current_valid']) is bool and 0<=x['history_valid_frames']<=21)
        d=x['current_distance']
        if x['current_valid']:need(d is not None and np.isfinite(d) and d>=0)
        else:need(d is None)
    return dict(row,context=[by[k] for k in ids],outside=[by[k] for k in outs],
                L=len(outs),context_occupancy=len(ids))

def census(site,stage,identity,build,traces):
    # Independent metadata-only stream, supplied by the authorized parent, no raw scene handle.
    u=site.u
    need(len(stage)==len(identity)==5867 and len(traces)==9 and build)
    cache=u.H.load_cache_index(CACHE,CI)['windows']
    need(len(cache)==5858)
    keys=[c['key']['recording_id'] for c in cache]
    by=dict(zip(keys,cache))
    need(len(by)==5858)
    source=[]; rows=[]; physical={}
    for i,(r,v) in enumerate(zip(stage,identity)):
        sid=r['scenario_id']; ego=r['sdc_id']
        need(r['superset_index']==v['superset_index']==i and sid==v['sid'] and ego==v['source_sdc'])
        need(set(v)=={'sid','source_sdc','superset_index','anchor','ts20','valid','native_exception'})
        mask=np.asarray(v['valid'])
        need(mask.ndim==1 and len(mask)>=51 and np.isin(mask[:51],(0,1)).all() and v['anchor']==20)
        event=v['native_exception']
        source.append(sid)
        rows.append(dict(sid=sid,sdc_id=ego,source_sdc=v['source_sdc'],anchor=20,
                         valid=mask[:51].astype(bool),native_exception=event))
        if event is not None:
            need(sid not in by and traces[(i,sid)]==event)
            continue
        c=by[sid]
        need(c['key']==dict(recording_id=sid,center_id=ego,anchor_us=int(round(float(v['ts20'])*1e6))))
        slots,outs=c['slot_ids'],c['candidate_ids']
        need(slots[0]==ego)
        u.H.validate_ids(slots,outs)
        physical[sid]=stage_objects(r,slots,outs)
    need(len(physical)==5858)
    return dict(exceptions=u.exceptions,eligible=rows,source_ids=source,cache_ids=keys,
                build=build,traces=traces),physical

def open_f(site,s):
    u=site.u; f=site.z[s].f
    _,_,ledger,windows=u.src.order_sources(u.H,u.A,u.L,s,CACHE,CI)
    need(ledger.sha256==f['header']['ledger/INDEX.json'] and ledger.header['model']==f['model'])
    need(ledger.header['code_sha256']==f['code'])
    need(u.order.census(u.H,ledger,windows)==site.z[s].order['tally'])
    return ledger,windows

def stream(site,s,r,stages,slim,finish):
    u=site.u
    ledger,windows=open_f(site,s)
    need(len(r.ids)==len(r.source)==len(r.lexical)==len(r.store)==5858)
    need(set(r.store)==set(range(5858)))
    counts=[0,0,0,0,0]
    parity=hashlib.sha256()
    for j,sid in enumerate(r.ids):
        i=r.store[j]; fr=ledger.windows[i]; w=windows[i]
        u.H.validate_window(w)
        need(w.key==fr['key'] and w.key['recording_id']==sid and w.identity==fr['window_id'])
        slots,outs=w.slot_ids,w.candidate_ids
        need(slots==tuple(fr['slot_ids']) and outs==tuple(fr['candidate_ids']))
        st=stages[sid]
        need(st['superset_index']==r.source[j] and st['sdc_id']==slots[0] and st['scenario_id']==sid)
        need([x['track_id'] for x in st['context']]==[x for x in slots[1:] if x is not None])
        need([x['track_id'] for x in st['outside']]==list(outs))
        for objs,masks in ((st['context'],w.s0['obj_trajs_mask'][1:]),
                           (st['outside'],w.candidates['obj_trajs_mask'])):
            need(len(masks)>=len(objs))
            for obj,mask in zip(objs,masks):
                need(obj['history_valid_frames']==int(mask.sum()) and obj['current_valid']==bool(mask[20]))
        acts=fr['actions']
        physical=tuple(({'S0':0,'D':1,'R':2}[x['kind']],x['slot'],x['candidate'],
                        x['object_id'],x['candidate_id']) for x in acts)
        need(list(physical)==site.m.core.native.menu(slots,outs))
        h0=u.H.input_sha(w,w.s0,slots)
        need(h0==fr['input_sha256'][0])
        parity.update(wire([i,sid,w.identity,slots,outs,physical,fr['input_sha256'],fr['batches']]))
        n=w.occupancy
        for k,v in enumerate((1,n,n*len(outs),len(outs),int(bool(outs)))):counts[k]+=v
        t,p,a=ledger.read_predictions(fr)
        if slim is not None:
            need(slim[i] is None)
            slim[i]=dict(key=w.key,window_id=w.identity,slot_ids=slots,actions=acts[1:n+1],
                         input_sha256=[h0],batch=fr['batches'][0],
                         s0=(t[0].copy(),p[0].copy(),a[0]) if n else None)
        history={'s0_'+k:w.s0[k] for k in ('obj_trajs','obj_trajs_mask')}
        meta=NS(sid=sid,ego=slots[0],superset_index=r.source[j],lexical=r.lexical[j],slots=slots,
                outs=outs,physical=physical,stage=st,objects=st,history=history)
        yield meta,dict(trajectory=t,probability=p,top1=a)
    need(counts[:4]==[5858,148468,2996460,96660] and sum(counts[:3])==3150786)
    need(finish(s,parity.hexdigest(),tuple(counts)) is True)
