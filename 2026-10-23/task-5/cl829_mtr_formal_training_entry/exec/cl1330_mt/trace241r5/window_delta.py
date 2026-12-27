"""PC synthetic session fixture. Only the window lifetime and projection changed."""
import sys,io,json,weakref,gc
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import numpy as np
w=Path(__file__).resolve().parent
sys.path.insert(0,str(w))
import session30 as s
from bound import enc,sha
from targetrow import selected_rows
def test(seq):
    inp,F,C=s.ROOTS['06']
    cases=[];data={};fp={};loads=[];refs={};order=[];sizes=[]
    def put(path,blob):
        data[path]=blob;fp[str(path)]=sha(blob)
    sizes_by_window={k:(seq.count(k)-1)*128+5 for k in set(seq)}
    for i,k in enumerate(seq):
        start=128*seq[:i].count(k)
        cases.append([k,start,min(start+128,sizes_by_window[k]),[[start+3,dict(roles=[i])]]])
    items=[dict(sha256='b'*64,meta=dict(window_id=str(k))) for k in range(5858)]
    chosen=[dict(n_actions=n,window_id=str(k),formal_batches=[128]*(n//128)+[n%128],npz_sha256='b'*64)
            for k in range(5858) for n in [sizes_by_window.get(k,5)]]
    for name,a in [('INPUT.json',items),('SELECTION.json',chosen)]:put(inp/name,enc(dict(windows=a)))
    for root,role in [(F,'formal'),(C,'certificate')]:
        model=dict(seed=20261006,matmul_precision='highest',checkpoint_sha256='a'*64)
        put(root/'RUN_IDENTITY.json',enc(dict(model=model,s4b=dict(verdict='pass'),input_sha256=fp[str(inp/'INPUT.json')],selection_sha256=fp[str(inp/'SELECTION.json')])))
        put(root/'HEADER.json',enc(dict(model=model,cache_header_sha256=fp[str(inp/'INPUT.json')],packing=role)))
        ledger=[b'{}\n']*5858
        for k,n in sizes_by_window.items():
            fields={}
            for key,dt,shape in [('traj','<f4',(64,30,2)),('probs','<f4',(64,)),('kept_ids','<i8',(6,)),('kept_traj','<f4',(6,30,2)),('top1','<i2',()),('a_type','i1',()),('o_slot','<i2',()),('i_index','<i4',())]:
                fields[key]=np.arange(n*np.prod(shape,dtype=int),dtype=dt).reshape((n,)+shape)
            side=dict(window_id=str(k),input_sha256='b'*64,packing=role,seed=20261006,checkpoint_sha256='a'*64,
                batches=chosen[k]['formal_batches'] if role=='formal' else [1]*n,post_ids=[[j] for j in range(n)],tensor_sha256=[str(j) for j in range(n)])
            stream=io.BytesIO()
            np.savez(stream,**fields,side_json=np.frombuffer(enc(side),np.uint8))
            name='w/'+sha(str(k).encode())[:24]+'.npz'
            put(root/name,stream.getvalue())
            sizes.append(len(data[root/name]))
            ledger[k]=enc(dict(file=name,window_id=str(k),n_actions=n,sha256=fp[str(root/name)]))
        put(root/'LEDGER.jsonl',b''.join(ledger))
    def stable(p,h):
        b=data.pop(p)
        assert sha(b)==h
        return b
    def load(_,item):
        k=int(item['meta']['window_id'])
        assert k not in loads
        loads.append(k);a=np.ones(1);refs[k]=weakref.ref(a)
        return item['meta'],dict(a=a),item['sha256'],0
    def capture(b,adapter,arrays,meta,start,end,index,key,stored,phase):
        k=int(meta['window_id']);i=len(order)
        gc.collect()
        for old,ref in refs.items():
            assert (ref() is not None)==(old in seq[i:])
        assert k==seq[i] and index==cases[i][3][0][0]
        order.append(k)
        for (pred,side),role in zip(stored,('formal','certificate')):
            assert side['packing']==role and set(side['post_ids'])==set(range(start,end))
            assert all(side['post_ids'][j]==[j] and side['tensor_sha256'][j]==str(j) for j in range(start,end))
            assert sum(a.nbytes for a in pred.values())==17113 and all(a.flags.owndata for a in pred.values())
            for a in pred.values():
                assert a.tobytes()==np.arange(index*a.size,(index+1)*a.size).astype(a.dtype).tobytes()
        return {}
    with patch.multiple(s,stable=stable,high=lambda t:None,previous=lambda k:fp,targets=lambda *a:cases,
         verify_previous=lambda k:(),model=lambda *a:(NS(torch=None,load_window=load),None),one=capture):
        out=s.execute('06','synthetic',lambda:None)
    gc.collect()
    assert not data and order==seq and all(r() is None for r in refs.values())
    assert [r['role'] for r in out]==[0,1,2]
    print('order',seq,'inputs',loads,'arm_files',len(sizes),'raw_sum',sum(sizes),'max_single_raw',max(sizes),'selected_8_fields',17113*6,'released_all')
for keys in ([0,1,2],[0,1,0],[0,0,0]):test(keys)

