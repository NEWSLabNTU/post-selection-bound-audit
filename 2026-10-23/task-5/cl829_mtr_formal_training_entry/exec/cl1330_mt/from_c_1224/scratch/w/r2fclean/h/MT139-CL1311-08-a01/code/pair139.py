"""CL1311 pair implementation. See caller.py for the independent release path."""
import csv,hashlib,io,json,os,sys
from pathlib import Path
import numpy as np
import downstream,metrics,construct,evidence,placement
from receipt import union_witness_for_future_windows

A=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fclean/vt/thsxw_mtr_womd07_139_20261210')
B=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fclean/vt/thsxw_mtr_womd08_139_20261212')
INPUT=A/'full_inputs'
GPU='GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
PREVIOUS={'07':'d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790',
          '08':'4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce'}
FILES=('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json')
def need(ok):
    if not ok: raise ValueError('139 pair mismatch')
def digest(b):return hashlib.sha256(b).hexdigest()
def read(f):return json.loads(f.read_bytes())
def four(root):return {n:digest((root/n).read_bytes()) for n in FILES}
def encode(x):return (json.dumps(x,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def create(path,data):
    with path.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
def env(s):
    need(s in PREVIOUS)
    return dict(PYTHONPATH=f'{A}/shared/code/derived:{A}/shared/repos/MetaDrive:{A}/shared/repos/ScenarioNet',
                CUDA_VISIBLE_DEVICES=GPU,CUDA_DEVICE_ORDER='PCI_BUS_ID',PYTHONHASHSEED='202610'+s,
                CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True')

def bind(site,s,role,prod,bindings):
    need(s in PREVIOUS and role in ('formal','certificate'))
    need(digest(bindings)=='9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600')
    pin,=[x for x in csv.DictReader(io.StringIO(bindings.decode('utf-8-sig')),delimiter='\t')
          if x['seed']=='202610'+s]
    runtime=A if s=='07' else B
    need(prod.RUNTIME==runtime and (s=='07' or prod.S07==A))
    need(Path(sys.executable)==A/'runtime/bin/python' and sys.dont_write_bytecode)
    need(all(os.getenv(k)==v for k,v in env(s).items()))
    need(os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1')
    b=prod.b
    attempt={'07':'a0008','08':'a0004'}[s]
    config=runtime/f'config_s{s}_{attempt}.json'
    _,vals,_=b.load_run_config(str(config),pin['run_config_sha256'])
    need(vals['seed']==vals['data_order_seed']==int(pin['seed']) and vals['max_epochs']==int(pin['epoch'])==40)
    need(vals['run_identity']==pin['run_identity']==f'cl829-mtr-womd-s202610{s}-{attempt}')
    need(vals['mtr']['order']['sha256']==pin['order'] and pin['cfg_order_proof']=='exact_config_order_match')
    need(vals['mtr']['order']['path']==f"C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fclean/h/mtr_formal_241/membership_v1/order_{pin['seed']}.jsonl")
    need(vals['mtr']['anchors']['sha256']==pin['anchors_sha256'])
    need(pin['membership']=='8312a6bd8bde59ea38fe1e0af7347cd0135e23fbe2dba45e08d7c5323300d49d')
    need(vals['mtr']['dataset']=='womd' and vals['run_phase']==vals['mtr']['purpose']=='formal')
    need((b.SEED,b.RUN_IDENTITY,prod.CKPT_SHA,prod.RUN_SHA)==
         (int(pin['seed']),pin['run_identity'],pin['checkpoint_sha256'],pin['run_config_sha256']))
    raw=(runtime/'production/formal/RUN_IDENTITY.json').read_bytes()
    need(digest(raw)==PREVIOUS[s])
    original=json.loads(raw)
    sources=[Path(prod.__file__),Path(b.__file__),b.WORK/'entry.py',b.WORK/'editor.py',b.WORK/'mtr_adapter.py']
    if s=='08':sources.append(Path(prod.parts.__file__))
    code={p.name:digest(p.read_bytes()) for p in sources}
    need(code==original['launch_code'] and original['s4b']['verdict']=='pass')
    modules=(construct,metrics,downstream,evidence,placement,sys.modules[union_witness_for_future_windows.__module__])
    for f in [Path(__file__)]+[Path(m.__file__) for m in modules]:code[f.name]=digest(f.read_bytes())
    need(site.attest(s,role,code,GPU,env(s),pin) is True)
    return pin,original,code

def high(t):
    need((t.get_float32_matmul_precision(),t.backends.cuda.matmul.allow_tf32,
          t.backends.cudnn.allow_tf32,t.are_deterministic_algorithms_enabled(),
          t.backends.cudnn.benchmark)==('highest',False,False,True,False))

def bound_arm(folder,chosen,digests,pins):
    need(four(folder)==pins)
    run,head,rd=[read(folder/n) for n in (FILES[0],FILES[1],FILES[3])]
    rows=[json.loads(z) for z in (folder/FILES[2]).read_bytes().splitlines()]
    need(head['model']==run['model']==rd['model'] and head['model']['matmul_precision']=='highest')
    need(head['code']==run['launch_code'] and run['s4b']['verdict']=='pass')
    need(head['cache_header_sha256']==run['input_sha256']==digests[0] and run['selection_sha256']==digests[1])
    need(head['packing']==rd['packing']==folder.name and rd['labels_read'] is False)
    need(head['batch_size']==(128 if folder.name=='formal' else 1))
    need(len(rows)==len(chosen)==len(rd['windows'])==5858 and sum(r['n_actions'] for r in rows)==3150786)
    need(head['window_order']==[w['window_id'] for w in chosen])
    for r,w,v in zip(rows,chosen,rd['windows']):
        need(r['window_id']==w['window_id']==v['window_id'])
        need(r['n_actions']==w['n_actions']==v['actions'])
        need(v['batches']==(w['formal_batches'] if folder.name=='formal' else [1]*v['actions']))
    return head,rows

def produce(site,s,role,prod,bindings,root,formal_pins=None):
    pin,orig,code=bind(site,s,role,prod,bindings)
    b=prod.b
    manifest,chosen,digests=prod.load_inputs(INPUT)
    need(digests==[orig['input_sha256'],orig['selection_sha256']])
    cert=role=='certificate'
    if cert:
        need(site.closed_formal(s,root,formal_pins) is True)
        fh,fr=bound_arm(root/'formal',chosen,digests,formal_pins)
    else:need(formal_pins is None)
    folder=root/role
    folder.mkdir()
    (folder/'w').mkdir()
    adapter,ident,entry,record=(construct.build07 if s=='07' else construct.build08)(prod)
    need(ident==orig['model'] and entry==orig['training_entry'] and record==orig['training_record'])
    need(ident['checkpoint']==pin['formal_ledger_path'])
    need(ident['matmul_precision']=='medium' and ident['epoch']==40)
    for k in ('anchors_sha256','entry_sha256','mtr_source_sha256','nms_source_sha256','checkpoint_sha256','run_config_sha256'):
        need(ident[k]==pin[k])
    t=b.torch
    t.use_deterministic_algorithms(True)
    t.backends.cudnn.benchmark=False
    t.backends.cuda.matmul.allow_tf32=False
    t.backends.cudnn.allow_tf32=False
    t.set_float32_matmul_precision('highest')
    high(t)
    ident['matmul_precision']='highest'
    m,a,_,_=b.load_window(INPUT,manifest['windows'][0])
    s4=b.s4b_check(adapter,m,a)
    need(s4['verdict']=='pass')
    high(t)
    size=1 if cert else 128
    head=dict(version='mtr-query-ledger-1',packing=role,batch_size=size,model=ident,frame=b.entry.FRAME,
              cache_header_sha256=digests[0],window_order=[w['window_id'] for w in chosen],code=code,
              input_producer=manifest['producer'],scientific_ledger=False)
    if cert:
        need(all(head[f]==fh[f] for f in ('code','model','frame','window_order','input_producer')))
        (root/'diagnostics').mkdir()
    run=dict(model=ident,launch_code=code,training_entry=entry,training_record=record,started_utc=b.utc(),
             input_sha256=digests[0],selection_sha256=digests[1],s4b=s4,bound_formal_pins=formal_pins,
             original=PREVIOUS[s],gpu=GPU,torch=str(t.__version__),cuda=t.version.cuda,cudnn=t.backends.cudnn.version(),
             numpy=np.__version__,tf32=[False,False],site_environment=site.environment_digest(s))
    if cert:need(run['site_environment']==read(root/'formal'/FILES[0])['site_environment'])
    run['order']=pin['order']
    run['membership']=pin['membership']
    run['binding_sha256']=digest(bindings)
    run['request_sha256']=site.request_digest()
    run['runtime_start']=evidence.runtime(t,GPU,run['site_environment'])
    if cert:need(run['runtime_start']==read(root/'formal'/FILES[0])['runtime_start'])
    create(folder/FILES[0],encode(run))
    create(folder/FILES[1],encode(head))
    counts=[]
    if cert:
        from aggregate30 import Census
        census=Census()
    with (folder/FILES[2]).open('xb') as journal:
        for k,(item,w) in enumerate(zip(manifest['windows'],chosen,strict=True)):
            need(site.check_common_stop(s,role,k) is True)
            meta,arrays,h,_=b.load_window(INPUT,item)
            need(h==item['sha256']==w['npz_sha256'])
            high(t)
            out,side=b.entry.run_window(adapter,meta,arrays,size)
            high(t)
            side.update(input_sha256=h,seed=b.SEED,packing=role,checkpoint_sha256=prod.CKPT_SHA)
            buf=io.BytesIO()
            np.savez(buf,side_json=np.frombuffer(b.canonical_json(side).encode(),dtype=np.uint8),**out)
            rel='w/'+b.shard_key(w['window_id'])+'.npz'
            need(rel=='w/'+digest(w['window_id'].encode())[:24]+'.npz')
            create(folder/rel,buf.getvalue())
            row=dict(window_id=w['window_id'],n_actions=w['n_actions'],file=rel,sha256=digest(buf.getvalue()))
            y,v=downstream.read_shard((folder/rel).read_bytes(),row,item,w,head)
            metrics.schema(y,w['n_actions'])
            if cert:
                need(fr[k]['file']==rel)
                x,u=downstream.read_shard((root/'formal'/rel).read_bytes(),fr[k],item,w,fh)
                metrics.schema(x,w['n_actions'])
                need(all(u[f]==v[f] for f in ('tensor_sha256','post_ids','fixed_window_fields_sha256')))
                need(all(np.array_equal(x[f],y[f]) for f in ('a_type','o_slot','i_index','w_center_objects_world','w_map_center','w_track_index_to_predict')))
                census.push(k,item,w,x,u,y,v)
                z=metrics.compare(x,y)
                union=list(union_witness_for_future_windows(x,y))
                for pos,f in enumerate(('winner','ordered','all64')):
                    need(sum(vals[pos]>1 for j,vals in union)==z[f][3])
                create(root/'diagnostics'/f'{k:04}.json',encode(dict(k=k,window=w['window_id'],
                    formal_sha256=fr[k]['sha256'],certificate_sha256=row['sha256'],counts=z,
                    above1=metrics.outliers(x,y),union=union,details=evidence.witnesses(x,y,union))))
                counts.append(z)
            journal.write(encode(row))
            journal.flush()
            os.fsync(journal.fileno())
    high(t)
    final=evidence.runtime(t,GPU,site.environment_digest(s))
    need(final['environment']==run['site_environment'])
    need(all(final['libraries'].get(k)==v for k,v in run['runtime_start']['libraries'].items()))
    if cert:need(final==read(root/'formal'/'RUNTIME_END.json'))
    create(folder/'RUNTIME_END.json',encode(final))
    if cert:
        need(four(root/'formal')==formal_pins)
        total=metrics.total(counts)
        create(root/'comparison.json',encode(total))
        audit=census.finish()
        need(audit['counts']['all'][:7]==[3150786]+[total[k][3] for k in ('winner','ordered','all64')]+[total[k] for k in ('winner_changes','order_changes','set_changes')])
        create(root.dirs['audit']/'census08.json',encode(audit))
        need(not audit['hold_N4'])

def original_readback(prod,root,role):
    need(role in ('formal','certificate'))
    folder=root/role
    result=prod.b.entry.readback(folder)
    need(result['labels_read'] is False and len(result['windows'])==5858)
    need(sum(r['actions'] for r in result['windows'])==3150786)
    create(folder/'READBACK.json',encode(result))
    _,chosen,digests=prod.load_inputs(INPUT)
    pins=four(folder)
    bound_arm(folder,chosen,digests,pins)
    print('READBACK_PASS',role,5858,3150786,flush=True)
    return pins
