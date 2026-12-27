"""Only selected-window integrity SHA, metadata and targeted raw result slices."""
from pathlib import Path
import os,stat,hashlib,io,zipfile,json
import numpy as np
from instrument import need,paired
def sha(b):return hashlib.sha256(b).hexdigest()
def stable(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        st=os.fstat(f.fileno())
        b=f.read()
        def stamp(a):return a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns
        need(stamp(st)==stamp(os.fstat(f.fileno()))==stamp(p.lstat()))
    need(sha(b)==h)
    return b
def selected_rows(data,n,indices):
    need(indices and all(0<=i<n for i in indices))
    def take(i,k,z,dtype,tail):
        with z.open(k+'.npy') as f:
            header=np.lib.format
            need(header.read_magic(f)==(1,0))
            shape,order,dt=header.read_array_header_1_0(f)
            need(dt==np.dtype(dtype) and shape==(n,)+tail and not order)
            offset=f.tell()
            size=dt.itemsize*int(np.prod(tail,dtype=np.int64))
            need(z.getinfo(k+'.npy').file_size==offset+n*size)
            f.seek(offset+i*size)
            return np.frombuffer(f.read(size),dtype=dt).reshape((1,)+tail).copy()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        need(len(z.namelist())==len(set(z.namelist())) and all(v.compress_type==zipfile.ZIP_STORED for v in z.infolist()))
        fields={'traj':('<f4',(64,30,2)),'probs':('<f4',(64,)),'kept_ids':('<i8',(6,)),
                'kept_traj':('<f4',(6,30,2)),'top1':('<i2',()),'a_type':('|i1',()),'o_slot':('<i2',()),'i_index':('<i4',())}
        pred={i:{k:take(i,k,z,*v) for k,v in fields.items()} for i in indices}
        side=np.load(io.BytesIO(z.read('side_json.npy')),allow_pickle=False)
        need(side.ndim==1 and side.dtype==np.uint8)
        return pred,json.loads(side.tobytes())
def row(data,n,i):
    pred,side=selected_rows(data,n,[i])
    return pred[i],side
def one(b,adapter,arrays,meta,start,end,index,chosen,stored,phase):
    e=b.entry;editor=e.editor
    actions=editor.enumerate_actions(meta['slot_ids'],meta['cand_ids'])
    count=len(actions)
    need(start%128==0 and start<=index<end==min(start+128,count))
    chunk=actions[start:end]
    j=index-start
    need(list(map(int,chunk[j]))==chosen['key'])
    original,cand=({k:arrays[p+k] for k in e.AGENT_FIELDS} for p in ('s0_','cand_'))
    agents=editor.build_actions(original,cand,chunk)
    for r,(kind,o,i) in enumerate(chunk):
        after=editor.check_identity(meta['slot_ids'],kind,o,meta['cand_ids'],i,meta['target_id'])
        need(all(editor.arrays_equal(agents[k][r,0],original[k][0]) for k in e.AGENT_FIELDS))
        if kind==e.A_S0:need(all(editor.arrays_equal(agents[k][r],original[k]) for k in e.AGENT_FIELDS))
        if kind==e.A_REP:need(all(editor.arrays_equal(agents[k][r,-1],cand[k][i]) for k in e.AGENT_FIELDS))
        if kind==e.A_DEL:
            back=editor.writeback({k:agents[k][r] for k in e.AGENT_FIELDS},o,{k:original[k][o] for k in e.AGENT_FIELDS})
            need(all(editor.arrays_equal(back[k],original[k]) for k in e.AGENT_FIELDS))
        for pred,side in stored:
            need(side['post_ids'][r+start]==after and side['tensor_sha256'][r+start]==editor.tensor_digest(agents,r))
    for pred,side in stored:
        need([int(pred[k][0]) for k in ('a_type','o_slot','i_index')]==chosen['key'])
    f,c=[v[0] for v in stored]
    x=np.abs(f['traj'][0].astype(np.float64)-c['traj'][0].astype(np.float64))
    need(float(x.max())>0.001 and list(np.unravel_index(x.argmax(),x.shape)[:2])==[chosen['mode'],chosen['frame']])
    return paired(adapter,agents,arrays,meta,j,f,c,phase)
