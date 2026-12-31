"""Private, label-free CL787 view. No pathname or issuing capability.
Only the custodian may call capture. The sole consumer of a raw shard is slice_s0.
"""
import csv
import hashlib
import io
import json
import struct
import zipfile
from dataclasses import dataclass
import numpy as np
from origin_ready import SEEDS, FILES, basis, canon, digest, is_sha, need, references

def _raw(x):
    return canon(x)[:-1]   # wfledger.storage.canonical excludes LF for window IDs

def _checked(raw,pin):
    need(type(raw) is bytes and is_sha(pin) and digest(raw)==pin,'opaque identity')
    return raw

def _json(raw):
    obj=json.loads(raw)
    need(canon(obj)==raw,'native document')
    return obj

def _read_field(raw,archive,name,target_shape,kind,selection):
    # np.savez, ZIP_STORED. Check the genuine .npy member before making a restricted view.
    m=archive.getinfo(name+'.npy')
    off=m.header_offset
    need(m.compress_type==zipfile.ZIP_STORED and m.flag_bits&9==0 and
         m.compress_size==m.file_size and raw[off:off+4]==b'PK\x03\x04','array storage')
    n,extra=struct.unpack_from('<HH',raw,off+26)
    need(raw[off+30:off+30+n]==m.filename.encode('ascii'),'local member')
    start=off+30+n+extra
    end=start+m.file_size
    need(end<=len(raw) and raw[start:start+6]==b'\x93NUMPY','array magic')
    version=raw[start+6:start+8]
    need(version in (b'\x01\x00',b'\x02\x00'),'array version')
    nlen=2 if version[0]==1 else 4
    head=8+nlen+int.from_bytes(raw[start+8:start+8+nlen],'little')
    need(0<head<=10012 and start+head<=end,'array header')
    f=io.BytesIO(raw[start:start+head])
    v=np.lib.format.read_magic(f)
    read=np.lib.format.read_array_header_1_0 if v==(1,0) else np.lib.format.read_array_header_2_0
    shape,is_f,dt=read(f)
    need(shape==target_shape and dt.str==kind and f.tell()==head and
         head+int(np.prod(target_shape))*dt.itemsize==m.file_size,'array schema')
    strides=[0]*len(shape)
    step=dt.itemsize
    for i in (range(len(shape)) if is_f else reversed(range(len(shape)))):
        strides[i]=step
        step*=shape[i]
    # First action only. No np.load of the prediction arrays. No parent buffer escapes.
    view=np.ndarray(selection,dtype=dt,buffer=raw,offset=start+head,strides=tuple(strides[1:]))
    return np.frombuffer(view.tobytes(order='C'),dtype=dt).reshape(selection)

def slice_s0(raw,sha,n):
    _checked(raw,sha)
    need(type(n) is int and n>0,'actions')
    with zipfile.ZipFile(io.BytesIO(raw),'r') as z:
        need(sorted(z.namelist())==['probability.npy','top1.npy','trajectory.npy'],'shard members')
        xy=_read_field(raw,z,'trajectory',(n,6,60,5),'<f4',(6,30,2))
        prob=_read_field(raw,z,'probability',(n,6),'<f4',(6,))
        best=int(_read_field(raw,z,'top1',(n,),'<i2',()).item())
    need(np.isfinite(xy).all() and np.isfinite(prob).all() and (prob>=0).all() and
         (prob<=1).all() and abs(prob.sum(dtype=np.float64)-1)<=1e-6 and
         best==int(prob.argmax()),'S0 native')
    return xy,prob,best

def _actions(row):
    slots=row['slot_ids']
    ids=row['candidate_ids']
    need(type(slots) is list and len(slots)==32 and type(ids) is list,'native slots')
    n=next((j for j,k in enumerate(slots) if k is None),32)
    active=slots[:n]
    need(n>0 and not any(x is not None for x in slots[n:]) and
         all(type(x) is str and x for x in active+ids) and
         len(set(active+ids))==n+len(ids) and
         ids==sorted(ids,key=lambda x:x.encode()) and (not ids or n==32),'native order')
    def action(kind,s=-1,i=-1):
        return dict(kind=kind,slot=s,candidate=i,object_id=None if s<0 else slots[s],
                    candidate_id=None if i<0 else ids[i])
    rows=[action('S0')]+[action('D',s) for s in range(1,n)]
    rows.extend(action('R',s,i) for s in range(1,n) for i in range(len(ids)))
    count=len(rows)
    need(_raw(row['actions'])==_raw(rows) and len(row['input_sha256'])==count and
         all(is_sha(x) for x in row['input_sha256']),'native actions')
    need(_raw(row['batches'])==_raw([[i,min(count,i+128)] for i in range(0,count,128)]),'batches')
    return count

def indices(docs,src):
    common=src['shared']['common']
    per=src['system']
    cache=_json(_checked(docs['cache_index'],common['cache_index']))
    header=_json(_checked(docs['ledger_header'],per['ledger_header']))
    listing=_json(_checked(docs['ledger_index'],per['ledger_index']))
    need(cache['schema']=='cl787-history-v1' and cache['K']==31 and cache['slots']==32 and
         cache['bindings']['h5_sha256']==common['dev_store'] and
         set(cache['bindings'])=={'h5_sha256','window_manifest_sha256','projection_sha256','source_sha256'}
         and all(is_sha(h) for h in cache['bindings'].values()),'history header')
    need(header['schema']=='cl787-ledger-v1' and header['K']==31 and header['slots']==32 and
         header['store']=='full' and header['packing']=='formal' and header['batch_size']==src['batch']==128
         and _raw(header['model'])==_raw(src['model']) and header['model']['checkpoint_sha256']==per['checkpoint']
         and header['cache_sha256']==common['cache_index'] and listing['header_sha256']==per['ledger_header'],
         'ledger header')
    groups=[]
    for table in (cache,listing):
        by={}
        for row in table['windows']:
            k=row['window_id']
            need(k==digest(_raw(row['key'])) and k not in by and is_sha(row['shard_sha256']),'native key')
            by[k]=row
        groups.append(by)
    left,right=groups
    need(left and left.keys()==right.keys(),'coverage')
    for k,row in right.items():
        need(all(_raw(row[j])==_raw(left[k][j]) for j in
                 ('key','vehicle_day','slot_ids','candidate_ids')),'action origin')
        _actions(row)
    return cache,right

def _csv(data):
    r=csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline=''))
    need(r.fieldnames and len(r.fieldnames)==len(set(r.fieldnames)),'columns')
    rows=list(r)
    need(all(None not in x and None not in x.values() for x in rows),'column alignment')
    return rows

def column_names():
    fields='last_x last_y vavg_x vavg_y dist_last dist_min dist_mean type_vehicle type_pedestrian type_cyclist speed_last2 path_rate heading_sin heading_cos valid_frac time_span'.split()
    return (['ctx_mean_h%02d_%s'%(i,x) for i,x in enumerate(fields,1)] +
            ['ctx_ego_speed_last2','ctx_ego_path_len','N_w_div100','L_w_div100','ego_speed_t0_mps_cache_anchor'] +
            ['s0_prob_mode%d'%i for i in range(6)]+['s0_top1_minus_second_prob']+
            ['s0_top1_%s_at_%ds_m'%(c,t) for t in range(1,4) for c in 'xy']+
            ['s0_end_sd_x_m','s0_end_sd_y_m'])

@dataclass(frozen=True)
class Snapshot:
    seed:int
    source_id:str
    generation:str
    docs:dict
    keys:tuple
    projected:dict
    pins:dict

def _capture(seed,src,keeper):
    # Pre-input occupation, with no dev H5, group file, rights or model open operation.
    basis_id=basis(seed,src)
    generation=keeper.reserve_public_inputs(seed,basis_id)
    need(is_sha(generation),'scope before metadata')
    c=src['shared']['common']
    sy=src['system']
    pins=dict(manifest=c['features'],folds=c['folds'],cache_index=c['cache_index'],
              ledger_header=sy['ledger_header'],ledger_index=sy['ledger_index'])
    pins.update(src['shared']['members'])
    need(set(src['shared']['members'])==set(FILES) and
         pins['eval_windows.csv']==c['eval_list'],'feature pins')
    docs={k:_checked(keeper.document(generation,k),v) for k,v in pins.items()}
    manifest=json.loads(docs['manifest'])
    need(all(manifest[name]['sha256']==pins[name] for name in FILES),'feature members')
    _,rows=indices(docs,src)
    ev=_csv(docs['eval_windows.csv'])
    keys=tuple(e['window_id'] for e in ev)
    need(keys==tuple(sorted(rows)),'ordered support')
    metadata=_csv(docs['windows_index.csv'])
    pos={r['window_id']:i for i,r in enumerate(metadata)}
    need(len(pos)==len(metadata) and all(int(r['widx'])==i for i,r in enumerate(metadata))
         and set(pos)=={k for k in keys if rows[k]['candidate_ids']},'context origin')
    x=np.load(io.BytesIO(docs['x_o.npy']),allow_pickle=False)
    need(type(x) is np.ndarray and x.shape==(31*len(pos),43) and x.dtype.kind=='f','context size')
    # Independent commitment: rebuilt from authenticated native rows, not engine.project or its return.
    roster=[]
    signals=hashlib.sha256()
    projected={}
    for e in ev:
        key=e['window_id']
        row=rows[key]
        day,rec=row['vehicle_day'],row['key']['recording_id']
        ids=row['candidate_ids']
        count=sum(v is not None for v in row['slot_ids'][1:])+len(ids)
        need(e['recording_id']==rec and day==e['vehicle_day'] and count==int(e['N_w']) and
             len(ids)==int(e['L_w']) and int(e['replaceable'])==int(bool(ids)),'roster cross-check')
        order=[str(i).zfill(12)+':'+_raw(s).decode('utf8') for i,s in enumerate(ids)]
        roster.append([key,day,e['city_stratum'],rec,int(e['fold']),float(e['ego_speed_t0_mps']),count,order])
        if ids:
            need(int(e['widx'])==pos[key],'feature linkage')
            ctx=x.reshape(len(pos),31,43)[pos[key],0,19:37]
        else:
            ctx=np.zeros(18)
        sha=row['shard_sha256']
        # The holder keeps the opaque full file inside the original protected domain.
        xy,p,best=slice_s0(keeper.shard(generation,key,sha),sha,len(row['actions']))
        need(keeper.verified(generation,key,sha) is True,'shard generation')
        signals.update(canon([key,best]))
        for a in (ctx,xy,p):
            need(np.isfinite(a).all(),'finite projection')
            signals.update(np.ascontiguousarray(a,dtype='<f8').tobytes())
        projected[key]=(sha,xy,p,best)
    actual=dict(columns=digest(canon(column_names())),roster=digest(canon(roster)),
                projection=signals.hexdigest())
    need(keeper.attest(generation,seed,basis_id,canon(actual),digest(canon(keys))) is True,
         'independent projection')
    return Snapshot(seed,basis_id,generation,docs,keys,projected,actual)

def capture(*,seed,original_code,review_bytes,keeper):
    need(type(seed) is int and seed in SEEDS,'system')
    src=references(original_code,review_bytes)[seed]
    return _capture(seed,src,keeper)

class View:
    def __init__(self,index,snapshot,auth):
        self.snap,self.auth,self.windows=snapshot,auth,index['windows']
        self.lookup={w['window_id']:w for w in self.windows}
        self.pos,self.last,self.closed,self.finished=0,None,False,False
    def read_s0(self,row):
        need(not self.closed and self.last is None and self.pos<len(self.snap.keys),'view once')
        key=self.snap.keys[self.pos]
        need(self.lookup[key] is row,'view key')
        self.last=(row,key)
        return (key,*self.snap.projected[key])
    def verified(self,row,seal):
        need(not self.closed and self.last is not None and self.last[0] is row and
             row['shard_sha256']==seal and self.auth.same_shard(self.snap.generation,
             self.last[1],seal) is True,'view proof')
        self.pos+=1
        self.last=None
        return True
    def finish(self,keys):
        need(not self.closed and not self.finished and self.last is None and
             keys==self.snap.keys and self.pos==len(keys),'view coverage')
        self.finished=True
        return True
    def close(self):
        need(not self.closed,'view closed')
        self.closed=True
        return self.auth.close_view(self.snap.generation,self.pos,self.finished) is True
