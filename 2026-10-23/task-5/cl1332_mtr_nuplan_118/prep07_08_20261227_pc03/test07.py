"""Only synthetic in-memory rows. No issue, no GPU calls, no remote paths opened."""
import ast,base64,copy,hashlib,io,json,re,sys,traceback,types,zlib
from contextlib import redirect_stdout,redirect_stderr
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(key,seen,want):
    print(key,'observed',seen,'expected',want,flush=True)
    if seen!=want:raise ValueError(key)
def read(path,h):
    data=(T/path).read_bytes()
    eq(path,sha(data),h)
    return data
def code(data,name):
    m=types.ModuleType(name)
    m.__file__=name
    exec(compile(data,name,'exec'),m.__dict__)
    return m
def extract(tag):
    if tag=='F':
        b=read('cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_F01.sh','c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b')
        coded=re.search(br"b64decode\('([A-Za-z0-9+/=]+)'\)",b)[1]
        p,body=json.loads(zlib.decompress(base64.b64decode(coded)))
        data={k:base64.b64decode(v) for k,v in body.items()}
    else:
        b=read('cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/K407_C01.sh','077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff')
        t=b.decode()
        x,y=ast.parse(t[t.index('text_parts={'):t.index('data={k:v[1:-1]')]).body
        data={k:v[1:-1].encode() for k,v in ast.literal_eval(x.value).items()}
        p=json.loads(ast.literal_eval(y.value)[1:-1])
    eq(tag+' payload',len(data)==7 and p['files']=={k:sha(v) for k,v in data.items()},True)
    return p,data

class Memory:
    def __init__(self,d): self.key=str(d)
    def __truediv__(self,k):return Memory(self.key+'/'+k)
    def __eq__(self,q):return str(q)==self.key
    def __str__(self):return self.key
    def read_bytes(self):
        if self.key.endswith('.npz'):
            reads.append(self.key)
        return buffers[self.key]
buffers={}
reads=[]
def raw(d):return json.dumps(d,sort_keys=True).encode()
def nact(i):return 590 if i<30 else (1117 if i==30 else 15)
# 30*(1+31*19) + (1+31*36) + 15 = 18832.
def sample(j,source,defect):
    import numpy as np
    n=source['n_actions']
    side=dict(window_id=source['window_id'],n_actions=n,slot_ids=list(range(32 if n!=15 else 15)),
          cand_ids=list(range(32,32+((n-1)//31-1))) if n!=15 else [],
          tensor_sha256=['a'*64]*n,seed=20261007,input_sha256=source['history_sha256'],
          packing=j['packing'],batch_size=j['batch'],strict=False,checkpoint_sha256=j['checkpoint_sha256'])
    a=dict(a_type=np.zeros(n,'i1'),o_slot=np.zeros(n,'i2'),i_index=np.arange(n,dtype='i4'),
           traj=np.zeros((n,64,30,2),'f4'),probs=np.full((n,64),1/64,'f4'),kept_ids=np.tile(np.arange(6),(n,1)),
           kept_traj=np.zeros((n,6,30,2),'f4'),top1=np.zeros(n,'i4'))
    if defect=='sign':a['traj'][0,63,0,0]=-0.0
    if defect=='tiny':a['traj'][0,63,0,0]=0.000001
    if defect=='key':a['o_slot'][0]=1
    v=io.BytesIO()
    np.savez_compressed(v,side_json=np.frombuffer(raw(side),dtype='u1'),**a)
    return v.getvalue()
def suite(tag,cfg1):
    p,src=extract(tag)
    k=code(src['k407.py'],'k407')
    cmp=code(src['compare_ledgers.py'],'compare_ledgers')
    judge=code(src['judge_k4.py'],'judge_k4')
    drv=code(src[p['prog0'][0]],'ledger0')
    jobs=[json.loads(src[x]) for x in ('base.json','target.json')]
    cfg=[cfg1,json.loads(src['EVAL_07_118_GPU0.json'])]
    k.check_pair_jobs(*jobs)
    eq(tag+' config only UUID',sha(src['EVAL_07_118_GPU0.json'].replace(jobs[1]['gpu_uuid'].encode(),jobs[0]['gpu_uuid'].encode())),jobs[0]['formal_config_sha256'])
    eq(tag+' count and layout',[len(jobs[0]['selection']),jobs[0]['batch'],jobs[0]['workers'],p['mib']],
        [32,128,2,13312] if tag=='F' else [32,1,8,6949])
    for card,free,want in [(0,p['mib'],True),(0,p['mib']-1,False),(1,p['mib'],False)]:
        response=types.SimpleNamespace(returncode=0,stdout='%d,%s,%s,%d\n'%(card,jobs[1]['gpu_uuid'],jobs[1]['gpu_name'],free))
        drv.subprocess=types.SimpleNamespace(run=lambda *a,**kw:response)
        eq('%s fake card %s free %s'%(tag,card,free),drv.card_free(jobs[1],p['mib'])[0],want)
    # All reads by the actual index and member functions resolve in memory.
    cmp.Path=k.Path=Memory
    selected=[dict(window_id='pc%02d'%i,n_actions=nact(i),history_sha256=sha(str(i).encode())) for i in range(32)]
    base_rows=[]
    for i,x in enumerate(selected):
        fn='w/'+sha(x['window_id'].encode())[:24]+'.npz'
        buf=sample(jobs[0],x,None)
        for j in jobs:buffers[j['out']+'/'+fn]=buf
        base_rows.append(dict(window_id=x['window_id'],file=fn,sha256=sha(buf),n_actions=x['n_actions']))
    def index(card,defect):
        j=jobs[card]
        root=j['out']+'/'
        rows=copy.deepcopy(base_rows)
        if card==1 and defect:
            b=sample(j,selected[-1],defect)
            buffers[root+rows[-1]['file']]=b
            rows[-1]['sha256']=sha(b)
        jl=b''.join(raw(r)+b'\n' for r in rows)
        m=dict(seed=j['seed'],checkpoint_epoch=40,checkpoint_sha256=j['checkpoint_sha256'],run_id=p['run'],
               a1_eval_config_sha256=p['a1'],weights_spec_sha256=p['weights'],torch='2.11.0+cu128',
               formal_config=j['formal_config'],formal_config_sha256=j['formal_config_sha256'],
               required_process_env=cfg[card]['fields']['required_process_env']['value'],
               intention_points_sha256=cfg[card]['mtr']['anchors']['sha256'])
        prog=p['prog1' if card==0 else 'prog0']
        jb=src['base.json' if card==0 else 'target.json']
        hd=dict(model=m,version='mtr-query-ledger-1',kind='ledger',order='natural',packing=j['packing'],batch_size=j['batch'],
                scientific_ledger=False,strict_determinism=False,input_producer=j['input_producer'],cache_header_sha256=j['windows_jsonl_sha256'],
                flags=dict(mode='real',device_name=j['gpu_name'],matmul_precision='highest',deterministic_algorithms=False,cudnn_benchmark=False),
                frame='fixture',job_sha256=sha(jb),window_order=[x['window_id'] for x in rows],ledger_jsonl_sha256=sha(jl),code={prog[0]:prog[1]})
        n=j['workers']
        workers=[dict(index=i,windows=32//n,actions=18832//n,error=None) for i in range(n)]
        result=dict(job=j['name'],job_sha256=sha(jb),program_sha256=prog[1],complete=True,windows=32,written=32,missing=0,
                    actions=18832,kept_from_before=0,labels_read=False,worker_rc=[0]*n,workers=workers,ledger_jsonl_sha256=sha(jl),header_sha256=sha(raw(hd)))
        for name,content in [('JOB.json',jb),('HEADER.json',raw(hd)),('LEDGER.jsonl',jl),('RESULT.json',raw(result))]:
            buffers[root+name]=content
        simulated=dict(p,head=sha(raw(hd)),ledger=sha(jl))
        return k.checked_index(cmp,j,sha(jb),cfg[card],simulated,prog,card==0,selected)
    left=index(0,None)
    changed=copy.deepcopy(left[0])
    changed['model']['seed']=20261008
    try:k.check_id(changed,jobs[0],p['j1'],cfg[0],p,p['prog1'])
    except ValueError as e:outcome=str(e)
    else:outcome='unexpected acceptance'
    eq(tag+' wrong seed',outcome,'model seed')
    for defect,want in [(None,[True,True,18832,18832,True]),('sign',[True,True,18832,18831,False]),
                        ('tiny',[True,False,18831,18831,False]),('key',[False,False,None,None,False])]:
        right=index(1,defect)
        eq(tag+' common',k.rest(left[0],p['prog1'])==k.rest(right[0],p['prog0']),True)
        reads.clear()
        d,r=k.pair_once(cmp,judge,jobs,[left,right],selected)
        eq(tag+' '+str(defect),[r[x] for x in ('comparable','original_holds','original_equal_actions','byte_equal_actions','eligible')],want)
        eq(tag+' one buffer per member',[len(reads),len(set(reads))],[64,64])
    buffers.clear()
if __name__=='__main__':
    with (W/'records/test07.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:
            print('PC synthetic only',sha(Path(__file__).read_bytes()))
            cfg1=json.loads(read('cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07/prod_r1/payload/EVAL_07_118_GPU1.json','48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2'))
            for tag in ['F','C']:suite(tag,cfg1)
            print('PASS PC synthetic only. No issue or site.')
        except Exception:
            traceback.print_exc()
            sys.exit(1)
