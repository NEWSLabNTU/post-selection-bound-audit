"""Inactive worker for a fresh high-precision order pair. No CLI, approval or site operation.
An enabled original supervisor must supply an authenticated ticket after real admission.
One fresh interpreter per arm. No reuse of a failed or interrupted attempt.
"""
import csv,hashlib,importlib,io,json,os,re,socket,sys,time
from pathlib import Path
import numpy as np
import original as o
import verify_order as V
import verify_ordercert as Q
from types import SimpleNamespace as NS
HERE=Path(__file__).resolve().parent
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/h')
R06=HOME/'mtr_formal_241/throughput06_20261206'
R07=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/vt/thsxw_mtr_womd07_139_20261210')
R08=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/vt/thsxw_mtr_womd08_139_20261212')
RUN08='MT139-CL1311-08-a01'
MAIN={'06':(HOME/'cl1284_mtr06_gpu0/formal',HOME/'cl1286_mtr06_gpu0/certificate'),
      '07':(Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/vt/MT139-CL1311-07-a01/formal'),HOME/'MT139-CL1311-07-a01/cold/certificate'),
      '08':(Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/wd/thsxw')/RUN08/'hot/formal',Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/wd/thsxw')/RUN08/'cold/certificate')}
GPU06='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
GPU139='GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
DATA='9ae3a58590e66d7fb4b7919849fe0389a6a9c24234f38fc604c3228773510423'
SEL='bef88b00648eed07aaedb34c5d76923ac058bbfa087101d12404cc28194f6a84'
ORIGIN={'06':'c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908',
        '07':'32694ffa89056385d68237745b091931e5d48b18ca61eac564e832a0656d661e'}
W=32
PICKS=tuple(k*W//32 for k in range(32))
NAMES=('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json')
def need(ok):
    if not ok:raise ValueError('order held')
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(h):return type(h) is str and re.fullmatch('[a-f0-9]{64}',h)
def enc(x):return (json.dumps(x,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def blob(p,h):
    need(p.resolve(strict=True)==p and p.is_file() and digest(h))
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
    return sha(b)
def source(s,role,ticket):
    root=MAIN[s][role=='certificate']
    pins=ticket.pins
    need(ticket.root==root and digest(ticket.receipt))
    if s in ORIGIN:need(ticket.receipt==ORIGIN[s])
    if s=='07' and role=='certificate':
        need(ticket.exception=='07B' and ticket.C_exit==1 and ticket.C_end=='UNKNOWN')
        need(set(pins)==set(NAMES[:3]))
    else:need(set(pins)==set(NAMES))
    # Archive integrity and the receipt -> pins projection are verified by the
    # issuing custodian. Never request the 07 C READBACK or a full main-arm replay.
    run,head=[json.loads(blob(root/n,pins[n])) for n in NAMES[:2]]
    rows=[json.loads(b) for b in blob(root/NAMES[2],pins[NAMES[2]]).splitlines()]
    need(run['model']==head['model'] and run['s4b']['verdict']=='pass')
    need(head['model']['matmul_precision']=='highest' and head['model']['seed']==int('202610'+s))
    need(head['packing']==role and head['batch_size']==(128 if role=='formal' else 1))
    need(run['launch_code']==head['code'] and head['cache_header_sha256']==run['input_sha256']==DATA)
    need(run['selection_sha256']==SEL and len(rows)==W and sum(r['n_actions'] for r in rows)==584)
    return root,run,head,rows

def high(t):
    need([t.get_float32_matmul_precision(),t.backends.cuda.matmul.allow_tf32,t.backends.cudnn.allow_tf32,
          t.are_deterministic_algorithms_enabled(),t.backends.cudnn.benchmark]==['highest',False,False,True,False])

def construct(s,run,head):
    gpu=GPU06 if s=='06' else GPU139
    need(os.environ['CUDA_VISIBLE_DEVICES']==gpu and os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1')
    need(os.environ['CUBLAS_WORKSPACE_CONFIG']==':4096:8' and os.environ['PYTHONHASHSEED']=='202610'+s)
    need(os.environ['PYTORCH_CUDA_ALLOC_CONF']=='expandable_segments:True' and os.environ['CUDA_DEVICE_ORDER']=='PCI_BUS_ID')
    if s=='06':
        need(Path(sys.executable)==HOME/'cl870_mtr_5090_short/venv/bin/python')
        import construct06 as prod
        need(prod.GPU==gpu)
        adapter,ident,entry,record=prod.build()
    else:
        import construct as replica
        runtime=R07 if s=='07' else R08
        need(Path(sys.executable)==R07/'runtime/bin/python' and Path.cwd()==runtime)
        sys.path.insert(1,str(runtime))
        prod=importlib.import_module('production_s'+s)
        need(Path(prod.__file__)==runtime/('production_s'+s+'.py') and prod.RUNTIME==runtime)
        need(s=='07' or prod.S07==R07)
        adapter,ident,entry,record=(replica.build07 if s=='07' else replica.build08)(prod)
        need(ident['matmul_precision']=='medium')
        t=prod.b.torch
        t.use_deterministic_algorithms(True);t.backends.cudnn.benchmark=False
        t.backends.cuda.matmul.allow_tf32=False;t.backends.cudnn.allow_tf32=False
        t.set_float32_matmul_precision('highest')
        ident['matmul_precision']='highest'
    b=prod.b
    high(b.torch)
    need(b.torch.cuda.device_count()==1 and (str(b.torch.__version__),b.torch.version.cuda)==('2.11.0+cu128','12.8'))
    need('GPU-'+str(b.torch.cuda.get_device_properties(0).uuid).removeprefix('GPU-')==gpu)
    if s!='06':
        need(sha(Path(prod.__file__).read_bytes())==head['code']['production_s'+s+'.py'])
        if s=='08':need(sha(Path(prod.parts.__file__).read_bytes())==head['code'][Path(prod.parts.__file__).name])
    need(ident==head['model'] and entry==run['training_entry'] and record==run['training_record'])
    need(b.SEED==int('202610'+s) and ident['epoch']==40 and b.entry.FRAME==head['frame'])
    pin,=[p for p in csv.DictReader(io.StringIO(blob(HERE/'BINDINGS.tsv',
          '9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600').decode('utf-8-sig')),delimiter='\t')
          if p['seed']==str(b.SEED)]
    for key in ('checkpoint_sha256','entry_sha256','anchors_sha256','mtr_source_sha256','nms_source_sha256','run_config_sha256'):
        need(ident[key]==pin[key])
    code={p.name:sha(p.read_bytes()) for p in (Path(b.__file__),b.WORK/'entry.py',b.WORK/'editor.py',b.WORK/'mtr_adapter.py')}
    need(all(head['code'][k]==h for k,h in code.items()))
    o.b=b
    return b,adapter,code,gpu

def reference(root,row,role,head):
    need(row['file']=='w/'+sha(row['window_id'].encode())[:24]+'.npz')
    raw=blob(root/row['file'],row['sha256'])
    with np.load(io.BytesIO(raw),allow_pickle=False) as ar:
        a={k:ar[k] for k in ar.files}
    side=json.loads(bytes(a.pop('side_json')))
    need(side['packing']==role and side['window_id']==row['window_id'] and side['n_actions']==row['n_actions'])
    need(side['seed']==head['model']['seed'] and side['checkpoint_sha256']==head['model']['checkpoint_sha256'])
    return a,side

def verify_h(ctx):
    b,adapter,role=ctx.b,ctx.adapter,ctx.role
    formal=role=='formal'
    need(tuple(b.N2_EPSILONS)==o.REGISTERED_EPS and b.NOISE_SEED==20261117 and b.NOISE_EXP['n2']==2)
    initial=b.n2_perturb
    b.n2_perturb=o.n2_perturb
    total=0;results=[];controls=None
    try:
        for k in PICKS:
            ctx.check()
            row,item,w=ctx.rows[k],ctx.items[k],ctx.chosen[k]
            meta,arrays,h,_=ctx.first if k==0 else b.load_window(ctx.inputs,item)
            need(h==item['sha256']==w['npz_sha256'])
            ref,side=reference(ctx.root,row,role,ctx.head)
            need(side['input_sha256']==h and int(ref['a_type'][0])==b.A_S0)
            ctx.native[k]=(side['tensor_sha256'][0],side['batches'][0],
                           {key:ref[key][0].copy() for key in ('traj','probs','kept_ids','top1')})
            high(b.torch)
            if formal:
                zero,_=b.n2_perturb(meta,arrays,1,0.)
                need(all(b.bitwise_equal(zero[f],arrays[f]) for f in arrays))
                out,fed,_=o.run_n2(adapter,meta,arrays,(0.,0.),1)
                need(fed['epsilon_m']==0 and fed['batches']==w['formal_batches'])
            else:
                out,fed=b.entry.run_window(adapter,meta,arrays,1)
                need(fed['batches']==[1]*row['n_actions'])
            high(b.torch)
            result=o.compare(out,ref)
            result['kept_ok']=formal or b.bitwise_equal(out['kept_traj'],ref['kept_traj'])
            result['fed_ok']=fed['batches']==side['batches'] and fed['tensor_sha256']==side['tensor_sha256']
            result['ordinal']=k
            result['pass']=bool(result['all_equal'] and result['kept_ok'] and result['fed_ok'])
            results.append(result)
            total+=result['n_rows_out']
            if not result['pass']:
                put(ctx.stage/'H_FAILURE.json',enc(result))
                need(False)
            if controls is None and meta['cand_ids']:
                need(k==0 and row['n_actions']==156)
                controls=meta,arrays,ref
        need(total==584 and controls is not None)
        meta,arrays,ref=controls
        flip={k:v.copy() for k,v in ref.items()}
        flip['traj'][len(flip['traj'])//2].reshape(-1).view(np.uint32)[0]^=1
        a=o.compare(flip,ref)
        need(not a['all_equal'] and a['rows_differing']=={k:int(k=='traj') for k in o.KEYS})
        ctx.check();high(b.torch)
        if formal:
            live,info,_=o.run_n2(adapter,meta,arrays,o.REGISTERED_EPS,0)
            need(info['epsilon_m']==0.01)
        else:
            pert,_=b.n2_perturb(meta,arrays,0,0.01)
            live,_=b.entry.run_window(adapter,meta,pert,1)
        high(b.torch)
        neg=o.compare(live,ref)
        need(not neg['all_equal'] and neg['action_keys_equal'])
        return dict(windows=results,actions=total,control_ordinal=0,one_bit=a,live_eps_0_01=neg)
    finally:
        b.n2_perturb=initial
