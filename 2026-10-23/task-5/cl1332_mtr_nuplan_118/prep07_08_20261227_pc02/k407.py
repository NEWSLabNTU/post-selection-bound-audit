"""Single packing. Installed only by a separately approved request. No job continuation."""
import hashlib, json, os, re, shutil, subprocess, sys, time, traceback, types
from pathlib import Path

def need(ok, label):
    if not ok:
        raise ValueError(label)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def parse(raw):
    def distinct(items):
        x=dict(items)
        need(len(x)==len(items),'duplicate field')
        return x
    return json.loads(raw,object_pairs_hook=distinct)

def match(d,fields,label):
    for key,value in fields.items():
        need(key in d and d[key]==value and type(d[key]) is type(value),label+' '+key)

def save(path,d):
    raw=(json.dumps(d,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode()
    with path.open('xb') as f:
        f.write(raw)
    need(path.read_bytes()==raw,'record readback')
    return sha(raw)

def module(data,name):
    m=types.ModuleType(name)
    m.__file__=name
    exec(compile(data,name,'exec'),m.__dict__)
    return m

def check_pair_jobs(a,b):
    need(a['seed']==b['seed']==20261007 and a['purpose']==b['purpose']=='check','seed or scope')
    need((a['gpu_uuid'],b['gpu_uuid'])==('GPU-911e7491-9515-5b40-860a-2a3e24c60be8','GPU-24d17003-cd42-7adc-fa80-2da689e6f151'),'cards')
    need(a.keys()==b.keys() and {k for k in a if a[k]!=b[k]}==
         {'gpu_uuid','formal_config','formal_config_sha256','name','ctl','out','spool'},'job differences')
    for k in ('name','ctl','out','spool'):
        need(b[k]==a[k].replace('gpu1_', 'gpu0_'),'target '+k)
    need(len(set(a['selection']))==len(a['selection'])==32,'selection')
    need(a['kind']=='ledger' and a['order']=='natural' and a['strict'] is False and a['mode']=='real','scope')
    need((a['packing'],a['batch'],a['workers']) in [('formal',128,2),('certificate',1,8)],'layout')

def result_ok(r,job,jsha,prog):
    match(r,dict(job=job['name'],job_sha256=jsha,program_sha256=prog,complete=True,windows=32,written=32,
                 actions=18832,kept_from_before=0,missing=0,worker_rc=[0]*job['workers'],labels_read=False),'result')
    workers=r['workers']
    need(sorted(t['index'] for t in workers)==list(range(job['workers'])) and
         all(t['error'] is None for t in workers) and
         [sum(t[k] for t in workers) for k in ('windows','actions')]==[32,18832],'workers')

def check_id(h,j,jsha,cfg,p,program):
    match(h,dict(version='mtr-query-ledger-1',kind='ledger',order='natural',packing=j['packing'],
        batch_size=j['batch'],cache_header_sha256=j['windows_jsonl_sha256'],input_producer=j['input_producer'],
        scientific_ledger=False,strict_determinism=False,job_sha256=jsha),'header')
    match(h['flags'],dict(mode='real',matmul_precision='highest',deterministic_algorithms=False,
          cudnn_benchmark=False,device_name=j['gpu_name']),'flags')
    env=cfg['fields']['required_process_env']['value']
    need(env['CUDA_VISIBLE_DEVICES']==j['gpu_uuid'] and cfg['fields']['seed']['value']==j['seed'],'config')
    match(h['model'],dict(seed=j['seed'],checkpoint_sha256=j['checkpoint_sha256'],checkpoint_epoch=40,
          run_id=p['run'],weights_spec_sha256=p['weights'],a1_eval_config_sha256=p['a1'],
          intention_points_sha256=cfg['mtr']['anchors']['sha256'],formal_config=j['formal_config'],
          formal_config_sha256=j['formal_config_sha256'],required_process_env=env,torch='2.11.0+cu128'),'model')
    match(h['code'],{program[0]:program[1]},'driver')

def rest(h,program):
    m=dict(h['model'])
    for k in ('formal_config','formal_config_sha256'):
        del m[k]
    env=dict(m['required_process_env'])
    del env['CUDA_VISIBLE_DEVICES']
    m['required_process_env']=env
    code=dict(h['code'])
    del code[program[0]]
    return (m,code,h['flags'],h['frame'],h['window_order'])

def checked_index(cmp,j,jsha,cfg,p,program,base,selected):
    here=Path(j['out'])
    need(sha((here/'JOB.json').read_bytes())==jsha,'stored job')
    result=parse((here/'RESULT.json').read_bytes())
    result_ok(result,j,jsha,program[1])
    if base:
        match(result,dict(header_sha256=p['head'],ledger_jsonl_sha256=p['ledger']),'old pins')
    raw={k:(here/k).read_bytes() for k in ('HEADER.json','LEDGER.jsonl')}
    for key,col in [('HEADER.json','header_sha256'),('LEDGER.jsonl','ledger_jsonl_sha256')]:
        need(sha(raw[key])==result[col],'result digest '+key)
    # Retain the original rows_of checks, feeding the exact bytes already bound above.
    class Cached:
        def __init__(self,key=None): self.key=key
        def __truediv__(self,key): return Cached(key)
        def read_text(self,encoding): return raw[self.key].decode(encoding)
        def read_bytes(self): return raw[self.key]
    index=types.FunctionType(cmp.rows_of.__code__,dict(vars(cmp),Path=Cached))
    h,rows=index(here)
    check_id(h,j,jsha,cfg,p,program)
    want=[(x['window_id'],x['n_actions']) for x in selected]
    need(len(rows)==len(set(x[0] for x in want))==32 and
         [(r['window_id'],r['n_actions']) for r in rows]==want and sum(n for _,n in want)==18832,'index order/counts')
    for r in rows:
        need(r['file']=='w/'+sha(r['window_id'].encode())[:24]+'.npz' and
             re.fullmatch('[0-9a-f]{64}',r['sha256']) is not None,'member')
    return (h,rows,result)

def side_check(a,s,r,j,source):
    n=r['n_actions']
    match(s,dict(seed=j['seed'],checkpoint_sha256=j['checkpoint_sha256'],window_id=r['window_id'],
          n_actions=n,packing=j['packing'],batch_size=j['batch'],strict=False,input_sha256=source['history_sha256']),'side')
    need(len(s['tensor_sha256'])==n and all(len(a[k])==n for k in
         ('a_type','o_slot','i_index','traj','probs','kept_ids','kept_traj','top1')),'array length')

def pair_once(cmp,judge,jobs,indices,selected):
    import numpy as np
    key='K4f' if jobs[0]['batch']==128 else 'K4c'
    dirs=[Path(j['out']) for j in jobs]
    by_id={r['window_id']:r for r in selected}
    counts={k:0 for k in cmp.KEYS}
    total=[0]
    def shard(d,r):
        a,s=cmp.shard(d,r)
        side_check(a,s,r,jobs[dirs.index(d)],by_id[r['window_id']])
        return a,s
    def rows_equal(a,b):
        per,eq=cmp.rows_equal(a,b)
        n=len(eq)
        bits=np.ones(n,dtype=bool)
        for k in cmp.KEYS:
            x,y=a[k],b[k]
            if x.shape!=y.shape or x.dtype!=y.dtype:
                same=np.zeros(n,dtype=bool)
            else:
                xb=np.ascontiguousarray(x).view(np.uint8).reshape(n,-1)
                yb=np.ascontiguousarray(y).view(np.uint8).reshape(n,-1)
                same=(xb==yb).all(axis=1)
            counts[k]+=int(same.sum())
            bits &= same
        total[0]+=int(bits.sum())
        return per,eq
    # Separate globals for the two calls. No change to the original module or its result.
    add=types.FunctionType(cmp.add.__code__,dict(vars(cmp),rows_equal=rows_equal))
    pair=types.FunctionType(cmp.pair.__code__,dict(vars(cmp),add=add,shard=shard,
        rows_of=lambda d:indices[dirs.index(d)][:2]))
    result=pair(*dirs,key)
    formal=key=='K4f'
    numeric=judge.holds(result,None)[0] if formal else judge.holds(None,result)[1]
    comparable=bool(result.get('comparable'))
    return result,dict(pair=key,comparable=comparable,original_holds=numeric,
        original_equal_actions=result.get('bitwise_equal_actions'),byte_equal_actions=total[0] if comparable else None,
        byte_equal_by_field=counts if comparable else None,byte_all=comparable and total[0]==18832,
        eligible=numeric and total[0]==18832)

def station(root,p,data):
    a,b=(parse(data[f]) for f in ('base.json','target.json'))
    check_pair_jobs(a,b)
    cmp=module(data['compare_ledgers.py'],'compare_ledgers')
    judge=module(data['judge_k4.py'],'judge_k4')
    driver=module(data['ledger_4090_s07_g0.py'],'ledger_4090_s07_g0')
    cfg=[]
    for j in (a,b):
        raw=Path(j['formal_config']).read_bytes()
        need(sha(raw)==j['formal_config_sha256'],'configuration digest')
        cfg.append(parse(raw))
    wt=Path(a['lineage']).read_bytes()
    need(sha(wt)==p['weights'] and sha(Path(parse(wt)['a1_eval_config']).read_bytes())==p['a1'],'lineage')
    need(sha((Path(a['tools_dir'])/'formal_model_118.py').read_bytes())==p['builder'],'builder')
    selected=driver.window_list(a)
    old=checked_index(cmp,a,p['j1'],cfg[0],p,p['prog1'],True,selected)
    common=rest(old[0],p['prog1'])
    r4=Path(a['r4_dir'])
    need(all(sha((r4.parent/'work/editor.py' if name=='editor.py' else r4/name).read_bytes())==val
             for name,val in common[1].items()),'baseline code')
    need(not any(os.path.lexists(b[k]) for k in ('ctl','out','spool')) and
         not any(Path(b['ctl']).parent.glob(b['name']+'.run*')),'target already present')
    space=[shutil.disk_usage(Path(b[k]).parent).free for k in ('spool','out')]
    print('BASE',p['head'],p['ledger'],'free_B',space,'needed_B',b['local_free_min'],b['out_free_min'],flush=True)
    need(space[0]>=b['local_free_min'] and space[1]>=b['out_free_min'],'volumes')
    env=dict(os.environ,**p['env'],CUDA_VISIBLE_DEVICES=b['gpu_uuid'])
    match(env,cfg[1]['fields']['required_process_env']['value'],'process')
    cmd=[sys.executable,'-B','-u',str(root/p['prog0'][0]),'supervise','--job',str(root/'target.json'),
         '--job-sha256',p['j0'],'--gpu-increment-mib',str(p['mib'])]
    with (root/'supervise.out').open('xb') as dst:
        rc=subprocess.call(cmd,cwd=p['P'],env=env,stdin=subprocess.DEVNULL,stdout=dst,stderr=subprocess.STDOUT)
    save(root/'supervise_exit.json',dict(rc=rc,time=time.time()))
    print('SUPERVISE_EXIT',rc,flush=True)
    if rc: return rc
    new=checked_index(cmp,b,p['j0'],cfg[1],p,p['prog0'],False,selected)
    need(common==rest(new[0],p['prog0']),'model/code/flags/frame/window order')
    d,record=pair_once(cmp,judge,[a,b],[old,new],selected)
    record.update(header=[x[2]['header_sha256'] for x in (old,new)],ledger=[x[2]['ledger_jsonl_sha256'] for x in (old,new)],
                  cmp_sha256=save(root/'original.json',d),seed=b['seed'],windows=d.get('windows'),
                  actions=d.get('actions'),matmul=new[0]['flags']['matmul_precision'],workers=new[2]['worker_rc'],
                  cuda=b['gpu_uuid'],job=p['j0'],driver=p['prog0'][1],time=time.time())
    pin=save(root/'receipt.json',record)
    print('PACKING',pin,json.dumps(record,sort_keys=True),flush=True)
    return 0 if record['eligible'] else 5

def run(root,p,data):
    rc=6
    try:
        rc=station(root,p,data)
    except Exception as e:
        with (root/'failure.txt').open('x') as f:
            traceback.print_exc(file=f)
        print('STOP',type(e).__name__,flush=True)
    save(root/'exit.json',dict(rc=rc,time=time.time()))
    print('END_K407',rc,flush=True)
    return rc
