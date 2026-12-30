nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
exec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - P01 <<'CL829_END_DEV08'
"""118 nuPlan 08 only. Bound, foreground stages. Imports have no effects."""
import hashlib,json,os,shutil,subprocess,sys,time
from pathlib import Path

E=Path('/home/thsxw/mtr_eval_118_20261212')
P=E/'prod_r1'
G=P/'score_gates_r2'
ROOT=P/'DEV08_CHECK27_A01'
N=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan')
D=N/'dev_input_20261212'
L=N/'ledgers_4090_20261212'
PY='/home/thsxw/cl820/cl823/venv/bin/python'
GPU='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
JOB=P/'jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json'
PROGRAM=P/'tools/ledger_4090_s08_pc.py'
JOB_SHA='e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017'
CODE='468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262'
CK='1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db'
WL='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931'
RUN='6ed211df6bff4deaab0585426490e088'
SEED=20261008
SIZES={'formal':128,'certificate':1}
ROWS=2915
ACTIONS=2563170
HEAD={'formal':'0f8a9a0f7949196f5416743bd8a221fdb25a6e7a7e4fdc2aab984481cbeca631',
      'certificate':'2ee76a76e3873d6566e7b6c69087d93332fe36b3ffd711911d7775ab66c2d338'}
TABLE={'formal':'a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962',
       'certificate':'f28e461a1691dd37f4b0fc79b47d5da4bb9cdec95b527864e19e5bf2b59c3a45'}
PROD={'formal':'2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f','certificate':'511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c'}
PINS={
  "B10_ORDERS.json": "f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6",
  "cache/INDEX.json": "7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d",
  "gate_evidence_mtr.py": "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5",
  "t124_r1/gate_evidence_mtr.py": "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5",
  "t3_r1/gate_evidence_mtr.py": "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5",
  "t124_r1/t124_mtr.py": "b83c2d868c120d01a6235f6e386c22cdadacfb860b56e2a5f033804a8fbd81c3",
  "t3_r1/t3_mtr.py": "bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f",
  "ties_r1/ties_mtr.py": "9ff73d4160801a5e3efdbc9d1a221e383f973020ed6df8937f28cc8abd7d39d9",
  "make_receipts_mtr.py": "b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309",
  "t3_r1/T3_LIST.json": "d43ea858893ca7fb5b22b3e568ac15ff0eb6e801297e9af2af7a90dabad149de",
  "t124_r1/T3_LIST.json": "d43ea858893ca7fb5b22b3e568ac15ff0eb6e801297e9af2af7a90dabad149de",
  "t3_r1/UNDER.json": "6bf55b132b27f7f1c7a06fc3c2a549ad014d2c4f94d7afcf0ee93c1617369885",
  "packing_r1/packing_parallel.py": "88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86",
  "bundle/index_mtr_ledger.py": "f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e",
  "bundle/wfledger/__init__.py": "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782",
  "bundle/wfledger/history.py": "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f",
  "bundle/wfledger/ledger.py": "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567",
  "bundle/wfledger/packing.py": "6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457",
  "bundle/wfledger/storage.py": "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65",
  "bundle/cl807_forward.py": "2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"
}
CACHE=PINS['cache/INDEX.json']
GATE=PINS['gate_evidence_mtr.py']
INPUTS=PINS['t3_r1/T3_LIST.json']
ORDERS=PINS['B10_ORDERS.json']
VIEW=ROOT/'I01'
DEVICES={'I01':0,'P01':0,'T01':4608,'B01':9216}
HDR={'seed':SEED,'checkpoint_sha256':CK}
NO_LABEL=dict(labels_read=False)
def need(ok,why):
    if not ok: raise ValueError(why)
def match(x,**expected):
    for k,v in expected.items():
        need(type(x.get(k))==type(v) and x[k]==v,'identity:'+k)
def digest(path):
    v=hashlib.sha256()
    with path.open('rb') as f:
        for buf in iter(lambda:f.read(1<<22),b''): v.update(buf)
    return v.hexdigest()
def pin(path,want):
    need(digest(path)==want,'digest:'+path.name)
def doc(path):
    return json.loads(path.read_bytes())
def emit(event,**fields):
    print(event,json.dumps(dict(when=time.time(),**fields),sort_keys=True,allow_nan=False),flush=True)
def save(path,x):
    with path.open('x') as f:
        json.dump(x,f,sort_keys=True,allow_nan=False)
        f.write('\n')
    return digest(path)
def source(role):
    return L/('prod_'+role+'_s08')
def idx(role):
    return VIEW/source(role).name/'index'
def check_head(x,r):
    match(x,kind='ledger',scientific_ledger=True,packing=r,batch_size=SIZES[r],order='natural',
          ledger_jsonl_sha256=TABLE[r],job_sha256=PROD[r],cache_header_sha256=WL)
    match(x['model'],**HDR,run_id=RUN,checkpoint_epoch=40)
    match(x['flags'],matmul_precision='highest')
    need(x['code'][PROGRAM.name]==CODE and len(x['window_order'])==ROWS,'ledger binding')
def inputs(x):
    match(x,gate='T1_T2_T4',status='pass',windows=100,actions=146358,deletions=3100,replacements=143158,
          T1_windows_equal=100,input_receipts_equal=100,T2_not_restored=0,T4_windows_ids_ok=100,T4_actions_wrong=0,
          program_sha256=PINS['t124_r1/t124_mtr.py'],windows_sha256=WL,**NO_LABEL)
def gpu_job(x):
    match(x,**HDR,kind='ledger',purpose='check',packing='certificate',batch=1,mode='real',order='natural',
          name='gpu1_cert_off_s08',gpu_uuid=GPU,gpu_name='NVIDIA GeForce RTX 4090',windows_total=ROWS,
          formal_config_sha256='602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45',windows_jsonl_sha256=WL,windows_jsonl=str(D/'WINDOWS.jsonl'),
          inputs_root=str(D/'windows'),lineage=str(E/'payload/WEIGHTS_08_E40.json'))
def gate_rank(x):
    match(x,**HDR,gate='RANK',status='pass',windows=ROWS,windows_total=ROWS,actions=ACTIONS,
          digest_differences=0,order_violations=0,ledger_jsonl_sha256=TABLE['formal'],
          windows_sha256=WL,packing='formal',program_sha256=GATE,**NO_LABEL)
    need(x['controls']==x['controls_refused']>0,'rank-controls')
def t3(x):
    match(x,**HDR,gate='T3',worker_rc=[0,0],repeat_bitwise=True,support_as_registered=True,positive_control_changes=True,
          job_sha256=JOB_SHA,list_sha256=INPUTS,under_sha256=PINS['t3_r1/UNDER.json'],program_sha256=PINS['t3_r1/t3_mtr.py'],**NO_LABEL)
    need(x['status'] in ('invariant','sensitive_to_padding'),'T3-status')
    for arm,n in [('A',959),('B',3100)]:
        match(x['table'][arm+' R0prime'],inputs=n,compared=n,changed=0)
def b10(x):
    match(x,**HDR,gate='B10',orders_sha256=ORDERS,job_sha256=JOB_SHA,program_sha256=GATE,
          certificate_ledger_jsonl_sha256=TABLE['certificate'],**NO_LABEL)
    match(x['facts'],windows=100,actions=3200,orders=12800,orders_wanted=12800,worker_rc=[0]*8,base_differs_from_certificate=0)
    need(x['status'] in ('pass','over_line'),'B10-status')
    return x['status']=='pass'
def packing(x,ids):
    match(x,schema='cl787-packing-v1',formal_sha256=ids['formal'],certificate_sha256=ids['certificate'],actions=ACTIONS)
    mm=x['max_xy_mm']
    need(x['status']==('hold' if mm>1.0 else 'investigate' if mm>0.1 else 'ready'),'packing-status')
def capacity(line,mib):
    row=[i.strip() for i in line.split(',')]
    need(len(row)==4 and row[:3]==['1',GPU,'NVIDIA GeForce RTX 4090'] and row[3].isdecimal() and int(row[3])>=mib,'gpu1')
    return int(row[3])

def verify_installed(stage):
    if stage=='I01':
        files=['cache/INDEX.json','gate_evidence_mtr.py','ties_r1/ties_mtr.py','bundle/index_mtr_ledger.py',
               't124_r1/T3_LIST.json','t124_r1/t124_mtr.py','t124_r1/gate_evidence_mtr.py','t3_r1/T3_LIST.json']
    elif stage=='P01':
        files=['packing_r1/packing_parallel.py','bundle/wfledger/packing.py']
    elif stage=='T01':
        files=['t3_r1/'+n for n in ('T3_LIST.json','UNDER.json','gate_evidence_mtr.py','t3_mtr.py')]
    else:
        files=['B10_ORDERS.json','gate_evidence_mtr.py','make_receipts_mtr.py','bundle/cl807_forward.py']
    if stage!='T01':
        files+=['bundle/wfledger/'+n+'.py' for n in ('__init__','ledger','history','storage')]
    for rel in files: pin(G/rel,PINS[rel])
    for r in (SIZES if stage=='I01' else ['formal','certificate'] if stage=='B01' else ['formal'] if stage=='T01' else []):
        pin(source(r)/'HEADER.json',HEAD[r])
        head=doc(source(r)/'HEADER.json')
        check_head(head,r)
        if r=='formal':
            path=E/'tree/label_free_entry'
            for rel in ('throughput/entry_tp.py','work/editor.py'):
                pin(path/rel,head['code'][Path(rel).name])
        if stage=='I01' or r=='certificate': pin(source(r)/'LEDGER.jsonl',TABLE[r])
    if stage!='P01': pin(D/'WINDOWS.jsonl',WL)
    if DEVICES[stage]:
        for p,d in [(JOB,JOB_SHA),(PROGRAM,CODE),(P/'payload/EVAL_08_118_GPU1.json','602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45'),
                    (E/'payload/WEIGHTS_08_E40.json','7dacbf49081746b7adf58f76c3b60602d4773a14b9ae9d2dd81b8bceb65ae731'),(E/'payload/A1_DERIVED_FROM_06_SEED08.json','04d51faca65d48f2f729d2d3bfc11eae30c9cac40d61f60720c928e1f944565b'),
                    (E/'tools/formal_model_118.py','643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192')]:
            pin(p,d)
        gpu_job(doc(JOB))
        match(doc(E/'payload/WEIGHTS_08_E40.json'),epoch=40,weights_sha256=CK,run_id=RUN)
        # The original formal builder verifies the bound file itself before use.

def check_parent(x):
    match(x,stage='I01',**HDR,ledgers=TABLE,headers=HEAD,windows=WL,list_sha=INPUTS,cache=CACHE,
          actions=ACTIONS,n_windows=ROWS,rc=0)
    need(x['indices']['formal']!=x['indices']['certificate'],'same index')
def initial():
    inputs(doc(G/'t124_r1/T124.json'))
    reuse=digest(G/'t124_r1/T124.json')
    emit('REUSE',t124=reuse,windows_sha=WL,list_sha=INPUTS,editor=doc(source('formal')/'HEADER.json')['code']['editor.py'])
    ids={}
    for r in SIZES:
        dest=idx(r).parent
        dest.mkdir()
        for n in ('w','HEADER.json','LEDGER.jsonl'): (dest/n).symlink_to(source(r)/n)
        run('index_'+r,G/'bundle/index_mtr_ledger.py',dest,TABLE[r],r,G/'cache',CACHE)
        row=(work/('index_'+r+'.out')).read_text().splitlines()[-1].split()
        need(row==['INDEX',digest(idx(r)/'INDEX.json'),str(idx(r)),'windows',str(ROWS),'actions',str(ACTIONS)],'index:'+r)
        ids[r]=row[1]
        emit('INDEXED',role=r,sha=row[1],windows=ROWS,actions=ACTIONS)
    rank=work/'rank_s08.json'
    run('rank',G/'gate_evidence_mtr.py','rank','--windows',D/'WINDOWS.jsonl','--windows-sha',WL,'--inputs',D/'windows',
        '--ledger',source('formal'),'--ledger-sha',TABLE['formal'],'--workers',10,'--limit',0,'--out',rank)
    raw=doc(rank)
    gate_rank(raw)
    emit('RANK',sha=digest(rank),counts=raw['evidence'],mismatch=raw['digest_differences'],order=raw['order_violations'])
    t=work/'ties_s08.json'
    run('ties',G/'ties_r1/ties_mtr.py',source('formal'),TABLE['formal'],10,t)
    ties=doc(t)
    match(ties,windows=ROWS,ledger_jsonl_sha256=TABLE['formal'],program_sha256=PINS['ties_r1/ties_mtr.py'],**NO_LABEL)
    emit('TIES',sha=digest(t),windows=ties['windows_with_ties'],counts=ties['totals'])
    return dict(ledgers=TABLE,headers=HEAD,inputs_receipt=reuse,list_sha=INPUTS,windows=WL,cache=CACHE,
                actions=ACTIONS,n_windows=ROWS,indices=ids,rank_sha=digest(rank),ties_sha=digest(t))

def run(name,*args,gpu=False,retain=False):
    env=dict(os.environ,CUBLAS_WORKSPACE_CONFIG=':4096:8',CUDA_DEVICE_ORDER='PCI_BUS_ID',PYTHONHASHSEED=str(SEED),
             PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True',HOME=str(E/'home'),TMPDIR=str(E/'tmp'),XDG_CACHE_HOME=str(E/'cache'),
             MPLCONFIGDIR=str(E/'cache'),TORCH_HOME=str(E/'cache'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
             MKL_NUM_THREADS='1',WANDB_MODE='disabled',PYTHONDONTWRITEBYTECODE='1',CUDA_VISIBLE_DEVICES=GPU if gpu else '',
             PYTHONPATH=str(P/'tools' if gpu else G/'bundle'))
    emit('BEGIN',step=name)
    with (work/(name+'.out')).open('xb') as out,(work/(name+'.err')).open('xb') as err:
        rc=subprocess.run([PY,'-B','-u',*map(str,args)],cwd=work,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err).returncode
    save(work/(name+'.exit.json'),dict(name=name,rc=rc,when=time.time()))
    emit('EXIT',step=name,rc=rc)
    if rc and not (retain and rc==3): raise SystemExit(rc if rc>0 else 1)
    return rc
def pack(ids):
    for r in SIZES: pin(idx(r)/'INDEX.json',ids[r])
    out=work/'packing_s08'
    run('format',G/'packing_r1/packing_parallel.py',idx('formal'),ids['formal'],idx('certificate'),ids['certificate'],out,9)
    r=doc(out/'RECEIPT.json')
    packing(r,ids)
    pin(out/'DIFFERENCES.jsonl',r['differences_sha256'])
    emit('PACKING',receipt=digest(out/'RECEIPT.json'),**r)
    return dict(receipt=digest(out/'RECEIPT.json'),status=r['status'])

def device(stage,parent):
    if stage=='B01':
        pin(VIEW/'rank_s08.json',parent['rank_sha'])
        gate_rank(doc(VIEW/'rank_s08.json'))
        pin(idx('formal')/'INDEX.json',parent['indices']['formal'])
    line=subprocess.check_output(['nvidia-smi','-i',GPU,'--query-gpu=index,uuid,name,memory.free',
                                  '--format=csv,noheader,nounits'],text=True,timeout=30).strip()
    emit('CARD',reading=line,required=DEVICES[stage])
    capacity(line,DEVICES[stage])
    args=['--program',PROGRAM,'--job',JOB,'--job-sha',JOB_SHA,'--limit',0]
    if stage=='T01':
        d=work/'t3_s08'
        rc=run('t3',G/'t3_r1/t3_mtr.py','run',*args,'--list',G/'t3_r1/T3_LIST.json','--under',G/'t3_r1/UNDER.json',
               '--out',d,'--workers',2,gpu=True,retain=True)
        x=doc(d/'SUMMARY.json')
        emit('T3',status=x['status'],repeat=x['repeat_bitwise'],support=x['support_as_registered'],
             control=x['positive_control_changes'],workers=x['worker_rc'],table=x['table'],sha=digest(d/'SUMMARY.json'))
        if rc: raise SystemExit(rc)
        t3(x)
        return dict(summary=digest(d/'SUMMARY.json'),status=x['status'])
    d=work/'b10_s08'
    rc=run('b10',G/'gate_evidence_mtr.py','b10',*args,'--orders',G/'B10_ORDERS.json','--orders-sha',ORDERS,
           '--cert',source('certificate'),'--cert-sha',TABLE['certificate'],'--out',d,'--workers',8,gpu=True,retain=True)
    x=doc(d/'SUMMARY.json')
    facts=x['facts']
    emit('B10',status=x['status'],sha=digest(d/'SUMMARY.json'),detail=x['detail_sha256'],
         **{k:facts[k] for k in ('orders','orders_wanted','informative','windows','actions','max_xy_mm','over_0_1mm','over_1mm',
                                'top1_changes','kept_changes','max_probability','base_differs_from_certificate','controls',
                                'control_smallest_mm','controls_over_1mm','worker_rc')})
    if rc: raise SystemExit(rc)
    need(b10(x),'B10 withheld')
    parent['verified_complete']=join_full(parent)
    dest=work/'receipts_s08'
    run('receipts',G/'make_receipts_mtr.py',G/'bundle',idx('formal'),parent['indices']['formal'],VIEW/'rank_s08.json',d,dest)
    receipt={}
    for name in ('RANK','B10'):
        p=dest/(name+'.json')
        z=doc(p)
        match(z,gate=name,status='pass')
        match(z['binding'],**HDR,cache_sha256=CACHE,formal_sha256=parent['indices']['formal'],code_sha256=GATE)
        receipt[name]=digest(p)
    return dict(summary=digest(d/'SUMMARY.json'),receipts=receipt)

FIRST_INDEX='cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb'
REUSE_SHA='0952008ba99688557ccc135dd862c76064be8edb5bade8db440287cb77b98504'
# Scheduling only. No synthetic completion or replacement parent.
def parent_inputs(stage):
    need(VIEW.is_dir() and not VIEW.is_symlink(),'I01 root')
    need(not (VIEW/'first_error.txt').exists(),'I01 error')
    ref={'indices':{}}
    for role in (SIZES if stage=='P01' else ['formal']):
        name='index_'+role
        match(doc(VIEW/(name+'.exit.json')),name=name,rc=0)
        value=digest(idx(role)/'INDEX.json')
        if role=='formal': need(value==FIRST_INDEX,'formal identity')
        ref['indices'][role]=value
    if stage=='P01':
        need(ref['indices']['formal']!=ref['indices']['certificate'],'same index')
    if stage=='B01':
        match(doc(VIEW/'rank.exit.json'),name='rank',rc=0)
        ref['rank_sha']=digest(VIEW/'rank_s08.json')
    emit('PREREQUISITES',stage=stage,**ref)
    return ref

def join_full(ref):
    deadline=time.monotonic()+14400
    q=VIEW/'complete.json'
    while True:
        need(not (VIEW/'first_error.txt').exists(),'I01 error')
        need(time.monotonic()<deadline,'I01 deadline')
        if q.exists():
            need(q.is_file() and not q.is_symlink(),'I01 type')
            raw=q.read_bytes()
            if raw.endswith(b'\n'): break
        time.sleep(2)
    full=json.loads(raw)
    check_parent(full)
    match(full,inputs_receipt=REUSE_SHA)
    for role,value in ref['indices'].items():
        need(full['indices'][role]==value,'index changed')
    if 'rank_sha' in ref: need(full['rank_sha']==ref['rank_sha'],'rank changed')
    sha=hashlib.sha256(raw).hexdigest()
    pin(q,sha)
    emit('I01',sha=sha,indices=full['indices'])
    return sha

def main(stage):
    global work,owned
    need(stage in ('P01','T01','B01') and sys.executable==PY,'stage/interpreter')
    work=ROOT/stage
    emit('REQUEST',stage=stage,seed=SEED,checkpoint_sha256=CK)
    need(ROOT.is_dir() and not ROOT.is_symlink() and not VIEW.is_symlink(),'root')
    parent=parent_inputs(stage)
    work.mkdir(mode=0o700)
    owned=True
    free=[shutil.disk_usage(p).free for p in (P,N)]
    emit('SPACE',observed=free,required=[40000000000,500000000000])
    need(free[0]>=40000000000 and free[1]>=500000000000,'space')
    verify_installed(stage)
    if stage=='P01': result=pack(parent['indices'])
    else: result=device(stage,parent)
    parent_sha=parent['verified_complete'] if stage=='B01' else join_full(parent)
    receipt=dict(stage=stage,**HDR,rc=0,parent=parent_sha,**result)
    emit('COMPLETE',sha=save(work/'complete.json',receipt),**receipt)
if __name__=='__main__':
    rc=1
    try:
        main(sys.argv[1])
        rc=0
    except SystemExit as exc:
        rc=exc.code if isinstance(exc.code,int) and exc.code else 1
    except Exception as exc:
        if 'work' in globals() and globals().get('owned',False):
            with (work/'first_error.txt').open('x') as f: print(type(exc).__name__,str(exc),file=f)
        emit('STOP',error=type(exc).__name__)
    finally:
        emit('END_08',stage=sys.argv[1],rc=rc)
    sys.exit(rc)
CL829_END_DEV08
