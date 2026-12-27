"""PC in-memory fixtures only. No model, GPU, torch, real windows, worker or remote access."""
import hashlib, json, sys, types, traceback
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

HERE=Path(__file__).resolve().parent
T=HERE.parents[3]
counts=[]
def equal(name,got,want):
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want: raise AssertionError(name)
    counts.append(name)

def source(p,want):
    b=p.read_bytes()
    equal(p.name,hashlib.sha256(b).hexdigest(),want)
    return b

def module(name,p,want):
    m=types.ModuleType(name)
    m.__file__=str(p)
    exec(compile(source(p,want),str(p),'exec'),m.__dict__)
    return m

def refuse(name,fn,want):
    try: fn()
    except ValueError as e:
        equal(name,str(e),want)
    else: raise AssertionError(name)

def pred(n,dtype,shift):
    t=np.zeros((n,64,30,2),dtype=dtype)
    # Uniform tie: raw q0=0 can be outside the six. Only raw 13 moves.
    t[0,13,4,0]=shift
    return dict(traj=t,probs=np.full((n,64),1/64,dtype=dtype),
                kept_ids=np.tile(np.arange(1,7),(n,1)),kept_traj=t[:,1:7].copy(),
                top1=np.zeros(n,dtype=np.int16))

def fixture(k):
    listed=[]
    for i in range(2915):
        # 0 belongs to both sets. First eleven all have n>1.
        nv,nc=((32,4),(32,1),(3,0),(32,0))[i%4] if i<11 or i%5 else (1,0)
        listed.append(dict(index=i,window_id='fake'+str(i),history_sha256='a'*64,
                           n_slots=nv,n_candidates=nc,n_actions=1+(nv-1)*(nc+1)))
    def stream():
        for r in listed:
            i=r['index']
            n=min(r['n_actions'],128)
            side=dict(window_id=r['window_id'],target_id=0,input_sha256=r['history_sha256'],
                      seed=20261007,checkpoint_sha256=k.MODEL['checkpoint_sha256'],strict=False,
                      packing='formal',batch_size=128,n_actions=3,tensor_sha256=['c'*64]*3,
                      slot_ids=list(range(r['n_slots']))+[None]*(32-r['n_slots']),
                      cand_ids=list(range(40,40+r['n_candidates'])),
                      packings=['alone',f'first of {n}',f'last of {n}'])
            p=pred(3,np.float32,0)
            p['traj'][1:,13,4,0]=0.002 if i==0 else 0.0002 if i<11 else 0.
            yield side,p
    return listed,stream

def simulate(k,chosen):
    # Substitute returned arrays at run_rows boundary. No forward method.
    orders=[k.ORDER]*6
    rows={w['r']['window_id']:w for w in chosen}
    buffers={wid:(w['side'],None,w['r']['history_sha256']) for wid,w in rows.items()}
    def runtime():
        torch=NS(float32=np.float32,float64=np.float64,current=np.float32,
                 get_float32_matmul_precision=lambda:'highest',are_deterministic_algorithms_enabled=lambda:False,
                 backends=NS(cudnn=NS(benchmark=False)),get_num_threads=lambda:1)
        torch.get_default_dtype=lambda:torch.current
        sel=NS(impose=None)
        def start():
            sel.layers=[]
        sel.start=start
        decoder=NS(apply_dynamic_map_collection=sel)
        adapter=NS(model=NS(motion_decoder=decoder,training=False),future_fill=None,batch_sizes=[],
                   identity=dict(k.MODEL,container=dict(strict_load=dict(missing=[],unexpected=[]))))
        def enumerate_actions(s,c):
            return list(range(1+(sum(a is not None for a in s)-1)*(1+len(c))))
        def run_rows(entry,a,meta,arrays,actions,idx,bs):
            w=rows[meta['window_id']]
            n=len(idx)
            assert bs==128 and idx==list(range(n)) and n in (1,w['n'])
            delta=0.
            dtype=torch.current
            if n>1 and dtype is np.float32:
                delta=float(w['B']['traj'][0,13,4,0])
                if rt.bridge: delta*=0.5
            sel.layers=[np.zeros((n,64,2),np.int32) for _ in range(6)]
            if delta>0.001: sel.layers[3][0,13,0]=9
            a.batch_sizes.append(n)
            return pred(n,dtype,delta),None,['c'*64]*n,[n]
        def double(a,t): t.current=t.float64
        rt=NS(adapter=adapter,torch=torch,previous=None,entry=NS(editor=NS(enumerate_actions=enumerate_actions)),
              flags=dict(mode='real',device_name='NVIDIA GeForce RTX 4090',matmul_precision='highest',
                         deterministic_algorithms=False,cudnn_benchmark=False),
              selections=sel,ledger=NS(run_rows=run_rows),inputs=buffers,query_order=lambda d,s:orders,
              ops=NS(to_double=double,pair_weight=object(),pair_value=object()),bridge=False)
        return rt
    main=runtime()
    a=k.run_variant('original32',main,chosen)
    b=k.run_variant('formula64',main,chosen)
    other=runtime()
    other.bridge=True
    # Only this candidate's private module table is a toy namespace.
    mods={'unitraj.models.mtr.ops.knn.knn_utils':NS(knn_batch_mlogk=None)}
    both=[NS(),NS()]
    for name,op in zip(('attention_utils','attention_utils_v2'),both):
        mods['unitraj.models.mtr.ops.attention.'+name]=op
    k.sys=NS(modules=mods)
    c=k.run_variant('formula32',other,chosen)
    equal('two substituted functions per attention module',
          all(m.attention_weight_computation is other.ops.pair_weight and
              m.attention_value_computation is other.ops.pair_value for m in both),True)
    return dict(original32=a,formula32=c,formula64=b)

def main():
    k=module('cause07',HERE/'cause07.py','8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9')
    judge=module('oldjudge',T/'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/judge_float64_r2.py','85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f').judge
    job=source(T/'cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07/prod_r1/jobs/checks_gpu1_s07/gpu1_originals_s07.json',k.JOB)
    # No device query. These are arbitrary dummy MiB.
    stub=NS(card_free=lambda j,b:(True,dict(uuid=k.GPU,incremental_mib=b,free_mib=110)))
    equal('free minus outstanding exactly fits',k.admit(stub,job,100,10)[1]['free_mib'],110)
    refuse('one MiB short',lambda:k.admit(stub,job,100,11),'insufficient or unknown')
    listed,stream=fixture(k)
    sel=k.select_windows(listed,stream())
    expected=sorted({i*2915//60 for i in range(60)}|set(range(11)))
    equal('union in order',[w['r']['index'] for w in sel],expected)
    run=simulate(k,sel)
    evaluate=lambda:k.summarize(sel,run,judge)
    out=evaluate()
    equal('count and intersections',(out['tested'],out['listed'],out['overlap']),(70,11,1))
    equal('criteria',list(out['criteria'].values()),[True]*5)
    equal('actual n',sorted(out['by_n']),[1,3,32,63,128])
    equal('original selection accounting',(out['above_1mm'],out['above_1mm_changed'],out['above_100um_unchanged']),(1,1,10))
    group=out['by_n'][128]['comparisons']
    equal('packing, implementation, precision mm', [round(group[s]['max_mm'],4) for s in
          ('packing_original32','packing_formula32','packing_formula64','implementation_B','precision_B')],[2.,1.,0.,1.,1.])
    equal('no private key',any(t in json.dumps(out) for t in ('fake','window_id','slot_ids','tensor_sha256')),False)
    # Mutations on already simulated private rows, restoring only the fixture.
    def flip(check,arr,key,val):
        old=arr[key].copy()
        arr[key]=val
        try: equal(check,evaluate()['criteria'][check],False)
        finally: arr[key]=old
    a=run['original32'][0][1]['A'][0]['traj']
    a[0,13,0,0]=-0.0
    equal('signed zero numerical equality',evaluate()['criteria']['F1'],True)
    flip('F1',a,(0,13,0,0),0.00001)
    flip('F2',run['original32'][0][1]['B'][0]['traj'],(0,13,4,0),0.)
    flip('F3',run['formula64'][0][1]['B'][0]['traj'],(0,13,4,0),0.000002)
    flip('F4',run['formula64'][0][1]['B'][1][0],(13,0),1)
    edited=[r[1]['A'][0]['traj'] for r in run['formula64'][:35]]
    for t in edited:t[0,13,0,0]=0.0002
    equal('F5 upper middle even, A alone suffices',evaluate()['criteria']['F5'],False)
    for t in edited:t[0,13,0,0]=0.
    layers=[np.zeros((1,64,2),np.int32)]*6
    refuse('absent',lambda:k.observe([],[],1),'layer count')
    refuse('short',lambda:k.observe(layers[:-1],[k.ORDER]*6,1),'layer count')
    refuse('wrong width',lambda:k.observe([np.zeros((1,63,2),np.int32)]*6,[k.ORDER]*6,1),'layer dimensions')
    refuse('reversed query axis',lambda:k.observe(layers,[k.ORDER[::-1]]*6,1),'query order')
    pair=run['formula32'][0][1]
    pair['B']=(*pair['B'][:2],127)
    refuse('wrong actual n',evaluate,'observed length')
    print('PC_SYNTHETIC_ONLY',len(counts),'checks; no model, runtime kernels, actual authorizations, GPU, or data')

if __name__=='__main__':
    with (HERE/'records'/'synthetic01.txt').open('x',encoding='utf8') as f:
        sys.stdout=f
        try: main()
        except BaseException:
            traceback.print_exc(file=f)
            raise
        finally: sys.stdout=sys.__stdout__
