"""Test only. Main-arm ledgers of the synthetic production module, used for both seeds."""
import json,io,sys,os,types
from pathlib import Path
import numpy as np
from common import sha,enc,write
def LIBS(root):
    r=str(root).replace('\\','/')
    return {r+'/vt/thsxw_mtr_womd07_139_20261210/runtime/lib/1':'%064x'%1,r+'/lib/libtorch_cuda.so':'e'*64}
def libs07(root):
    return dict(LIBS(root),**{str(root/'usr/lib/x86_64-linux-gnu/libnss_sss.so.2'):'8c882fc66c0b3ac61992b4415c00e72e0208ba28524ba9e89506cf809a186a19'})
def runtime(t,gpu,environment,libs):
    return dict(gpu=gpu,driver='580.105.08',torch=str(t.__version__),cuda=t.version.cuda,cudnn=t.backends.cudnn.version(),numpy=np.__version__,
        precision='highest',deterministic=True,benchmark=False,tf32=[False,False],environment=environment,libraries=libs)
def code(prod):
    b=prod.b;ps=[Path(prod.__file__),Path(b.__file__),b.WORK/'entry.py',b.WORK/'editor.py',b.WORK/'mtr_adapter.py']
    if hasattr(prod,'parts'):ps.append(Path(prod.parts.__file__))
    return {p.name:sha(p.read_bytes()) for p in ps}
def window(prod,adapter,role,inputs,item,model):
    b=prod.b;meta,arrays,h,_=b.load_window(inputs,item)
    out,side=b.entry.run_window(adapter,meta,arrays,128 if role=='formal' else 1)
    side.update(input_sha256=h,seed=b.SEED,packing=role,checkpoint_sha256=prod.CKPT_SHA)
    buf=io.BytesIO();np.savez(buf,side_json=np.frombuffer(b.canonical_json(side).encode(),dtype=np.uint8),**out)
    return out,side,buf.getvalue()
def header(role,model,frame,DATA,items,codes):
    return dict(version='mtr-query-ledger-1',packing=role,batch_size=128 if role=='formal' else 1,model=model,frame=frame,cache_header_sha256=DATA,
        window_order=[i['meta']['window_id'] for i in items],code=codes,input_producer='synthetic',scientific_ledger=False)
def certificate07(root,A,folder,fix,DATA,SEL):
    """The kept C ledger of 07, whose last receipt is missing there too, plus the fingerprints that 07B recorded."""
    sys.path[:0]=[str(A),str(A/'shared/code/derived')]
    os.environ['CUDA_DEVICE_ORDER']='PCI_BUS_ID'
    import production_s07 as prod
    from importlib.machinery import SourceFileLoader
    from common import E
    build=types.ModuleType('construct_original');exec(compile((E/'cl1311_mtr139_r2/construct.py').read_bytes(),'construct.py','exec'),build.__dict__)
    adapter,ident,entry,record=build.build07(prod);ident['matmul_precision']='highest'
    items=json.loads((A/'full_inputs/INPUT.json').read_bytes())['windows'];codes=code(prod);rows=[]
    for item in items:
        out,side,raw=window(prod,adapter,'certificate',A/'full_inputs',item,ident)
        rel='w/'+prod.b.shard_key(item['meta']['window_id'])+'.npz'
        rows.append(dict(window_id=item['meta']['window_id'],n_actions=side['n_actions'],file=rel,sha256=write(folder/rel,raw)))
    formal='7'*64
    run=dict(model=ident,launch_code=codes,training_entry=entry,training_record=record,input_sha256=DATA,selection_sha256=SEL,s4b=dict(verdict='pass',rows=128),
        bound_formal_pins={n:formal for n in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json')},gpu=fix['gpu'],tf32=[False,False],
        site_environment=fix['build']['07'],runtime_start=runtime(prod.b.torch,fix['gpu'],fix['build']['07'],libs07(root)))
    fp={}
    for n,b in (('RUN_IDENTITY.json',enc(run)),('HEADER.json',enc(header('certificate',ident,prod.b.entry.FRAME,DATA,items,codes))),('LEDGER.jsonl',b''.join(map(enc,rows)))):
        fp[str(folder/n)]=write(folder/n,b)
    for n in list(sys.modules):
        if n in ('production_s07','womd_throughput_gpu0'):del sys.modules[n]
    return fp,formal
