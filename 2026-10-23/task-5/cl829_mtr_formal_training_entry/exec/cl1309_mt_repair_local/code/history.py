"""Static training-domain library. Site supplies immutable training capabilities only."""
from contextlib import contextmanager
import csv, hashlib, io, json
import h5py
import numpy as np

BIND='9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600'
ROOTS='de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2'
ADAPTER='34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5'
AG=('obj_trajs','obj_trajs_mask','obj_trajs_pos','obj_trajs_last_pos')
MP=('map_polylines','map_polylines_mask','map_polylines_center')
META=('track_index_to_predict','center_objects_type','dataset_name')

def need(ok):
    if not ok: raise ValueError('training boundary mismatch')

def checked(raw,digest):
    need(hashlib.sha256(raw).hexdigest()==digest)
    return raw

def plans(bindings,roots,seed):
    def read(raw,h):
        return list(csv.DictReader(io.StringIO(checked(raw,h).decode('utf-8-sig')),delimiter='\t'))
    pins=read(bindings,BIND)
    rows=read(roots,ROOTS)
    need(len(rows)==len(set(x['root_id'] for x in rows))==100)
    need(sum(int(r['reference_rows']) for r in rows)==486484)
    pin,=[p for p in pins if int(p['seed'])==seed]
    need(pin['cfg_order_proof']=='exact_config_order_match')
    return pin,rows

def value(group,name):
    need('/' not in name and isinstance(group.get(name,getlink=True),h5py.HardLink))
    field=group[name]
    need(isinstance(field,h5py.Dataset) and not field.is_virtual and not field.external)
    return field[()]

def scalar(v):
    z=np.asarray(v).reshape(()).item()
    return z.decode('utf8') if isinstance(z,bytes) else z

def identity(group):
    return tuple(str(scalar(value(group,f))) for f in ('scenario_id','center_objects_id'))

def shape_check(x):
    need(set(x)==set(AG+MP+META))
    need(int(x['track_index_to_predict'])==0 and x['track_index_to_predict']==0)
    need([x[f].shape for f in AG]==[(32,21,39),(32,21),(32,21,3),(32,3)])
    p=x[MP[0]]
    need(p.ndim==3 and p.shape[0]==768 and p.shape[2]==29 and x[MP[1]].shape==p.shape[:2])
    need(x[MP[2]].shape==(768,3))
    for f in AG+MP:
        need(x[f].dtype==(np.bool_ if f.endswith('_mask') else np.float32))
        need(np.isfinite(x[f]).all())
    return True

class HistoryRoot:
    def __init__(self,h):
        self.h=h
        self.current=None
    def index_in_link_order(self):
        positions=[]
        for name in self.h:
            need(isinstance(self.h.get(name,getlink=True),h5py.HardLink))
            positions.append((int(self.h.id.links.get_info(name.encode('utf8')).u),name))
        seen=set()
        for addr,name in sorted(positions):
            self.current=name
            pair=identity(self.h[name])
            need(pair not in seen)
            seen.add(pair)
            yield addr,name,*pair
        self.current=None
    def history_and_map_only(self,record):
        need(self.current==record)
        g=self.h[record]
        x={f:value(g,f) for f in AG+MP}
        x.update({f:scalar(value(g,f)) for f in META})
        shape_check(x)
        return x

class Native:
    def __init__(self,adapter,torch):
        self.adapter,self.t=adapter,torch
        self.verified=None
    def native_raw_queries(self,x):
        shape_check(x)
        def high():
            t=self.t
            need(t.get_float32_matmul_precision()=='highest' and not t.backends.cuda.matmul.allow_tf32
                 and not t.backends.cudnn.allow_tf32 and t.are_deterministic_algorithms_enabled()
                 and not t.backends.cudnn.benchmark)
        high()
        out=self.adapter.forward({f:x[f][None] for f in AG},{'w_'+f:x[f] for f in MP},
                                 {f:x[f] for f in META[1:]})
        high()
        self.verified=out['probs'][0]
        return np.arange(64),out['traj'][0],self.verified,out['kept_ids'][0]

class Provider:
    no_future=staticmethod(shape_check)
    def __init__(self,site,pin,rows):
        self.site,self.pin=site,pin
        self.roots={r['train_mtr_241']:r for r in rows}
        self.ids={r['root_id']:r['identity_original_sha_only'] for r in rows}
        self.used=set()
        self.total=0
    def authenticated_training_material(self,pin):
        need(pin==self.pin)
        return tuple(checked(self.site.training_bytes(f,pin['run_identity']),pin[h])
                     for f,h in [('config','run_config_sha256'),('order','order'),('membership','membership')])
    def training_sdc_only(self,rid,digest):
        need(self.ids[rid]==digest and rid not in self.used)
        self.used.add(rid)
        result={}
        # Isolated projection service alone handles the original identity file.
        for scene,sdc in self.site.identity_projection(rid,digest):
            need(type(scene) is str and type(sdc) is str and scene and sdc and scene not in result)
            result[scene]=sdc
        return result
    @contextmanager
    def mtr_history_root(self,path,artifact,complete):
        row=self.roots[path]
        need(row['artifact']==artifact and row['complete_sha']==complete)
        with self.site.training_snapshot(row,role='history') as h:
            need(h.mode=='r' and h.filename==path)
            self.total+=len(h)
            yield HistoryRoot(h)
    def sdc_coverage(self,rid,count,hits):
        need(0<=hits<=count)
        self.site.private_counts(rid,count,hits)
    @contextmanager
    def epoch40_training_only(self,pin,precision):
        need(pin==self.pin and precision=='highest')
        with self.site.training_model(pin,ADAPTER) as (adapter,torch,live):
            need(live['run_identity']==pin['run_identity'] and live['entry_sha256']==pin['entry_sha256'])
            need(live['adapter_sha256']==ADAPTER and live['order']==pin['order'])
            self.native=Native(adapter,torch)
            yield self.native,live
    def original_softmax_verified(self,p):
        return p is self.native.verified
    def private_predictions(self,pin):
        need(pin==self.pin)
        return self.site.exclusive_sink(pin,completion=self.complete)
    def complete(self):
        need(self.total==486484+507 and len(self.used)==100)
        return True

def project_history(site,train,bindings,roots,seed):
    pin,rows=plans(bindings,roots,seed)
    site.require_training_role('history',pin)
    provider=Provider(site,pin,rows)
    cfg,order,membership=provider.authenticated_training_material(pin)
    keep=train.bind(order,membership,cfg,pin,rows)
    yield from train.training_ego(provider,rows,keep)
    provider.complete()

def predict(site,train,bindings,roots,seed):
    # Model worker has only a capability for the broker output. No snapshot method.
    pin,rows=plans(bindings,roots,seed)
    site.require_training_role('predict',pin)
    provider=Provider(site,pin,rows)
    with site.projected_history(pin) as source,provider.epoch40_training_only(pin,'highest') as (native,live):
        for key in ('checkpoint_sha256','run_config_sha256','anchors_sha256','mtr_source_sha256','nms_source_sha256'):
            need(live[key]==pin[key])
        need(live['epoch']==40 and live['seed']==seed and live['precision']=='highest')
        seen=set()
        with site.exclusive_sink(pin,completion=source.complete) as emit:
            for key,item in source:
                need(key not in seen and key[0] in provider.ids and shape_check(item))
                seen.add(key)
                ids,y,p,kept=native.native_raw_queries(item)
                need(np.array_equal(ids,np.arange(64)) and y.shape==(64,30,2) and p.shape==(64,))
                need(provider.original_softmax_verified(p) and len(set(kept))==len(kept)==6 and set(kept)<=set(ids))
                j=int(np.argmax(p))
                x=y.astype(np.float64)
                mix=np.sum(p.astype(np.float64)[:,None,None]*x,axis=0,dtype=np.float64)
                need(emit.append(key,x[j],mix,j,tuple(kept),j not in kept) is True)
            need(source.complete() is True and len(seen)==source.expected_count and len(seen)>0)
            return emit.seal()
