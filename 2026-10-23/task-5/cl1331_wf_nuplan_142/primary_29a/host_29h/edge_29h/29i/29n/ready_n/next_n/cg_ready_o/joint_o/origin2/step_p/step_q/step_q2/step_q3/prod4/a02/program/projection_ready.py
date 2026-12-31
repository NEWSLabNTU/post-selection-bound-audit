"""Read only byte snapshots and an authenticated S0-only view supplied by the original custodian."""
import csv, io, json
import numpy as np
from origin_ready import need, canon, digest, FILES, is_sha, Stop

def csv_rows(data):
    reader=csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline=''))
    names=reader.fieldnames
    need(names and len(names)==len(set(names)),'csv fields')
    values=list(reader)
    need(all(None not in row and None not in row.values() for row in values),'csv row')
    return values

def array(data):
    f=io.BytesIO(data)
    z=np.load(f,allow_pickle=False)
    need(type(z) is np.ndarray and z.dtype.kind in 'iuf' and f.tell()==len(data),'array')
    return z

def unique(rows):
    table={r['window_id']:r for r in rows}
    need(len(table)==len(rows),'repeated key')
    return table

def snapshot(port,name,want):
    data=port.document(name)
    need(type(data) is bytes and digest(data)==want,'digest '+name)
    return data

def fact_table(src,port):
    shared=src['shared']
    c=shared['common']
    manifest=json.loads(snapshot(port,'manifest',c['features']))
    data={}
    for name in FILES:
        h=shared['members'][name]
        need(manifest[name]['sha256']==h,'member identity')
        data[name]=snapshot(port,name,h)
    need(c['eval_list']==shared['members']['eval_windows.csv'],'list identity')
    ev=csv_rows(data['eval_windows.csv'])
    ordered=[x['window_id'] for x in ev]
    need(ordered==sorted(set(ordered),key=lambda k:k.encode()) and all(ordered),'order')
    wi=csv_rows(data['windows_index.csv'])
    loc=unique(wi)
    idx=array(data['index_oi.npy'])
    xo=array(data['x_o.npy'])
    need(idx.ndim==2 and idx.shape[1]==4 and idx.dtype.kind in 'iu' and
         xo.shape==(31*len(wi),43),'index dimensions')
    # The two HCV arrays and column file are verified above, not used to score.
    pos=0
    cand=0
    for j,row in enumerate(wi):
        n=int(row['n_rows'])
        need(int(row['widx'])==j and int(row['row_offset'])==pos and
             int(row['cand_offset'])==cand and n>0 and n%31==0,'offsets')
        pos+=n
        cand+=n//31
    need(len(idx)==pos and set(loc)=={r['window_id'] for r in ev if int(r['replaceable'])==1},'replaceable roster')
    folds=csv_rows(snapshot(port,'folds',c['folds']))
    foldmap={}
    strata={}
    for row in folds:
        d=row['vehicle_day']
        rank=digest(('selector-fold-v1|'+d).encode())
        need(d not in foldmap and rank==row['sha256'],'fold identity')
        foldmap[d]=(row['city_stratum'],int(row['fold']))
        strata.setdefault(row['city_stratum'],[]).append((rank,row))
    need(set(foldmap)=={r['vehicle_day'] for r in ev},'fold coverage')
    for group in strata.values():
        for j,(_,r) in enumerate(sorted(group,key=lambda p:p[0])):
            need(int(r['rank_in_stratum'])==j and int(r['fold'])==j%5,'fold rank')
    for r in ev:
        need(foldmap[r['vehicle_day']]==(r['city_stratum'],int(r['fold'])),'fold link')
    return ev,loc,idx,xo

def s0(ledger,row):
    # This call may only deliver the six native modes, never a full menu prediction buffer.
    key,seal,t,p,best=ledger.read_s0(row)
    need(key==row['window_id'] and is_sha(seal) and ledger.verified(row,seal) is True,'s0 proof')
    t=np.asarray(t)
    p=np.asarray(p)
    need(t.shape==(6,30,2) and p.shape==(6,) and t.dtype.kind=='f' and p.dtype.kind=='f' and
         np.isfinite(t).all() and np.isfinite(p).all() and (p>=0).all() and
         type(best) in (int,np.int32,np.int64) and int(best)==int(p.argmax()),'s0 shape or mode')
    def freeze(x):
        return np.frombuffer(np.asarray(x,dtype='<f8').tobytes(order='C'),dtype='<f8').reshape(x.shape)
    return freeze(t),freeze(p),int(best)

def project(engine,src,port):
    ev,loc,idx,xo=fact_table(src,port)
    c=src['shared']['common']
    h=src['system']
    cache=snapshot(port,'cache_index',c['cache_index'])
    metadata=port.cache(cache)
    need(metadata['bindings']['h5_sha256']==c['dev_store'],'cache generation')
    cache_rows=unique(metadata['windows'])
    raw=snapshot(port,'ledger_header',h['ledger_header'])
    header=json.loads(raw)
    need(header['packing']=='formal' and int(header['batch_size'])==int(src['batch']) and
         header['cache_sha256']==c['cache_index'] and canon(header['model'])==canon(src['model']) and
         header['model']['checkpoint_sha256']==h['checkpoint'],'header generation')
    index=snapshot(port,'ledger_index',h['ledger_index'])
    view=port.open_s0(raw,index)
    out=[]
    try:
        windows=unique(view.windows)
        need(set(cache_rows)==set(windows)=={r['window_id'] for r in ev},'source coverage')
        for e in ev:
            name=e['window_id']
            w=windows[name]
            r=cache_rows[name]
            need(all(canon(w[k])==canon(r[k]) for k in ('key','vehicle_day','slot_ids','candidate_ids')) and
                 w['vehicle_day']==e['vehicle_day'] and w['key']['recording_id']==e['recording_id'],'cache link')
            raw_ids=w['candidate_ids']
            slots=w['slot_ids']
            need(isinstance(raw_ids,list) and isinstance(slots,list) and len(slots)==32 and
                 slots[0] is not None,'slots')
            present=[j for j in range(1,32) if slots[j] is not None]
            all_ids=[canon(t) for t in slots if t is not None]+[canon(t) for t in raw_ids]
            need(len(set(all_ids))==len(all_ids) and None not in raw_ids,'agent identity')
            # The numeric prefix orders the identity strings without sorting or changing any native ordinal.
            ids=tuple('%012d:'%j+canon(t).decode('utf8')[:-1] for j,t in enumerate(raw_ids))
            count=int(e['N_w'])
            L=len(ids)
            need(L==int(e['L_w'])==max(0,count-31) and len(present)+L==count and
                 int(e['replaceable'])==int(L>0),'occupancy')
            acts=w['actions']
            need(acts and acts[0]['kind']=='S0' and all(q['kind'] in ('D','R') for q in acts[1:]),'s0 position')
            pairs=tuple((q['slot'],q['candidate']) for q in acts if q['kind']=='R')
            need(all(type(a) is type(b) is int for a,b in pairs) and
                 pairs==tuple((o,i) for o in range(1,32) for i in range(L)),'menu order')
            if L:
                meta=loc[name]
                j=int(e['widx'])
                start=int(meta['row_offset'])
                need(j==int(meta['widx']) and len(pairs)==int(meta['n_rows']) and
                     np.array_equal(idx[start:start+len(pairs),:3],np.array([(j,o,i) for o,i in pairs])),'feature order')
                # X_O_POS = [0,3,4] + 5..20 + 69..86 + 87..92, hence ctx starts at 19.
                context=tuple(map(float,xo[j*31,19:37]))
            else:
                need(name not in loc and not pairs,'no menu')
                context=(0.,)*18
            t,p,best=s0(view,w)
            out.append(engine.Window(name,e['vehicle_day'],e['city_stratum'],e['recording_id'],
                       int(e['fold']),float(e['ego_speed_t0_mps']),count,ids,pairs,context,t,p,best))
        need(view.finish(tuple(x.key for x in out)) is True,'s0 coverage')
    finally:
        need(view.close() is True,'s0 close')
    byfold=[]
    for k in range(5):
        group=[x for x in out if x.fold==k]
        byfold.append([len({x.day for x in group}),len({x.recording for x in group}),len(group),
                       sum(bool(x.candidates) for x in group)])
    need(byfold==src['shared']['fold_counts'],'registered counts')
    return tuple(out)
