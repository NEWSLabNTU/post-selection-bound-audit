nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
exec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - <<'END_ACTION_08'
"""No input or model. Use the original one-card binding, no process listing."""
import sys, os, subprocess, shutil, time, socket, json
from pathlib import Path
from importlib import metadata as package_metadata
PY='/home/thsxw/cl820/cl823/venv/bin/python'
GPU='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
E=Path('/home/thsxw/mtr_eval_118_20261212')
P=E/'prod_r1'
N=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan')
def need(ok,why):
    if not ok: raise ValueError(why)
def emit(tag,**fields):
    print(tag,json.dumps(dict(when=time.time(),**fields),sort_keys=True,allow_nan=False),flush=True)
def survey(use_card=True):
    host=socket.gethostname()
    need(host=='newslab-118-server' and sys.executable==PY,'identity')
    devices=[os.stat(p).st_dev for p in (P,N)]
    space=[shutil.disk_usage(p).free for p in (P,N)]
    ram=int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024
    versions={k:package_metadata.version(k) for k in ('torch','numpy')}
    free=None
    if use_card:
        line=subprocess.check_output(['nvidia-smi','-i',GPU,'--query-gpu=index,uuid,name,memory.free','--format=csv,noheader,nounits'],text=True,timeout=30).strip()
        fields=[x.strip() for x in line.split(',')]
        need(len(fields)==4 and fields[:3]==['1',GPU,'NVIDIA GeForce RTX 4090'] and fields[3].isdecimal(),'GPU1')
        free=int(fields[3])
    emit('RESOURCES',host=host,python=sys.version.split()[0],packages=versions,devices=devices,free_B=space,host_B=ram,gpu1_mib=free)
    return free,ram,space

"""Stage-independent checks on job metadata, registered keys and exit records."""
def keys(spec, shape=(100,32,4)):
    a,b,c=shape
    actions=spec['actions']
    need(len(actions)==a,'window count')
    all_keys=set()
    active=set()
    for w,qs in actions.items():
        need(len(qs)==len(set(qs))==b and all(type(q) is int for q in qs),'actions')
        for q in qs:
            orders=spec['orders']['%s:%d'%(w,q)]
            need(len(orders)==c,'orders')
            for n,perm in enumerate(orders):
                key=(w,q,n)
                all_keys.add(key)
                base=list(range(1,len(perm)+1))
                need(sorted(perm)==base,'permutation')
                if perm!=base:active.add(key)
    need(len(all_keys)==a*b*c and active,'key count')
    return all_keys,active

def coverage(rows,active,all_keys=None):
    seen=set()
    for r in rows:
        k=(r['window'],r['q'],r['order'])
        need(type(k[1]) is int and type(k[2]) is int and k not in seen,'repeated key')
        seen.add(k)
        if all_keys is not None:need(r['informative'] is (k in active),'informative')
    need(seen==(active if all_keys is None else all_keys),'coverage')

def layer_signature(expected,dimensions,queries,previous):
    need(expected>0 and len(dimensions)==expected and queries==64,'layer/query count')
    need(all(len(s)==3 and s[:2]==(1,queries) and s[2]>0 for s in dimensions),'layer dimensions')
    need(previous is None or dimensions==previous,'unaligned decoder axes')
    return dimensions

def outcome(stage,rc,summary,n):
    if stage!='J01':
        need(summary.get('worker_rc')==[0]*n and summary.get('parts')==n,'worker or part failure')
    need(summary.get('labels_read') is False,'scope')
    if stage in ('D01','J01'):
        names=('D1','D2','D3','D4') if stage=='D01' else ('N1','N2','N3','N4')
        rules=summary['rules']
        need(set(rules)==set(names) and all(type(v) is bool for v in rules.values()),'rule fields')
        status=summary['status']
        need((status,rc) in [('pass',0),('fail',3)] and (status=='pass')==all(rules.values()),'verdict')
        return 'criteria_stop' if rc else 'checked'
    need(rc==0 and summary['what']=={'G01':'geometry','F01':'forward'}[stage],'mode/exit')
    return 'checked'

def allowed_parent(expected,stage,receipt):
    need((receipt['stage'],receipt['state'],receipt['rc'])==(stage,'checked',0),'parent state')
    need(receipt['case']==expected,'parent scope')

def budget(free,ram,space,required,owed):
    need(len(owed)==4 and all(type(v) is int and v>=0 for v in owed),'commitments')
    have=(free if free is not None else 0,ram,*space)
    need(len(have)==4 and all(a-b>=c for a,b,c in zip(have,owed,required)),'resources')

N=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan')
D=N/'dev_input_20261212'
JOB=P/'jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json'
PROGRAM=P/'tools/ledger_4090_s08_pc.py'
JOB_SHA='e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017'
CODE='468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262'
CK='1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db'
WL='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931'
RUN='6ed211df6bff4deaab0585426490e088'
SEED=20261008
ROWS=2915
HDR={'seed':SEED,'checkpoint_sha256':CK}
def match(x,**expected):
    for k,v in expected.items():
        need(type(x.get(k))==type(v) and x[k]==v,'identity:'+k)
def digest(path):
    v=hashlib.sha256()
    with path.open('rb') as f:
        for buf in iter(lambda:f.read(1<<22),b''): v.update(buf)
    return v.hexdigest()
def doc(path):
    return json.loads(path.read_bytes())
def gpu_job(x):
    match(x,**HDR,kind='ledger',purpose='check',packing='certificate',batch=1,mode='real',order='natural',
          name='gpu1_cert_off_s08',gpu_uuid=GPU,gpu_name='NVIDIA GeForce RTX 4090',windows_total=ROWS,
          formal_config_sha256='602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45',windows_jsonl_sha256=WL,windows_jsonl=str(D/'WINDOWS.jsonl'),
          inputs_root=str(D/'windows'),lineage=str(E/'payload/WEIGHTS_08_E40.json'))
def environment(gpu):
    env=dict(os.environ,CUBLAS_WORKSPACE_CONFIG=':4096:8',CUDA_DEVICE_ORDER='PCI_BUS_ID',PYTHONHASHSEED=str(SEED),
             PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True',HOME=str(E/'home'),TMPDIR=str(E/'tmp'),XDG_CACHE_HOME=str(E/'cache'),
             MPLCONFIGDIR=str(E/'cache'),TORCH_HOME=str(E/'cache'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
             MKL_NUM_THREADS='1',WANDB_MODE='disabled',PYTHONDONTWRITEBYTECODE='1',CUDA_VISIBLE_DEVICES=GPU if gpu else '',
             PYTHONPATH=str(P/'tools' if gpu else G/'bundle'))
    return env
HEADER='0f8a9a0f7949196f5416743bd8a221fdb25a6e7a7e4fdc2aab984481cbeca631'
EVAL='602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45'
WEIGHTS='7dacbf49081746b7adf58f76c3b60602d4773a14b9ae9d2dd81b8bceb65ae731'
A1='04d51faca65d48f2f729d2d3bfc11eae30c9cac40d61f60720c928e1f944565b'
BUILDER='643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192'
GATE='15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5'
ORDERS='f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6'
SUMMARY='8df743d9fdea696050538bf38c04fe6970f5a193a7c30e644fa66f0dc21cae61'
DETAIL='3076be7dda416054145566296cb3b909833bf4eba42b132b3a55e57bf1903b21'

"""118 original channel. Only a single requested stage per shell. Never a scheduler."""
import hashlib,traceback
G=P/'score_gates_r2'
B10=P/'DEV08_CHECK27_A01/B01/b10_s08'
CASE='DEV08_CAUSE28_R2'
def wd(stage):
    return P/(CASE+'_'+stage)
def checked(p,d):
    need(p.is_file() and not p.is_symlink(),'regular file')
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==d,'bound bytes')
    return b
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b),'short write')
        f.flush()
        os.fsync(f.fileno())
    d=hashlib.sha256(b).hexdigest()
    checked(p,d)
    return d
def record(p,x):
    return put(p,(json.dumps(x,sort_keys=True,allow_nan=False)+'\n').encode())
def wire(stage):
    return dict(group=CASE,seed=SEED,checkpoint=CK,job=JOB_SHA,model_program=CODE,orders=ORDERS,
                gate=GATE,inputs=WL,stamped_by=stage)
import hashlib,json,stat,os,sys,socket
from pathlib import Path
class ReconcileError(Exception):pass
def g_need(ok,code):
    if not ok:raise ReconcileError(code)
def g_sha(b):return hashlib.sha256(b).hexdigest()
def g_encode(obj,pretty=False):
    return (json.dumps(obj,sort_keys=True,indent=1 if pretty else None,allow_nan=False)+'\n').encode('utf-8')
def g_exact(raw,pretty=False):
    x=json.loads(raw)
    g_need(g_encode(x,pretty)==raw,'serialization')
    return x
def g_match(b,d,reason):
    g_need(g_sha(b)==d,reason)
    return b
def g_keys(obj,fields,code):g_need(type(obj) is dict and set(obj)==set(fields.split()),code)
def g_rowkey(r):
    g_need(type(r['window']) is str and type(r['q']) is int and type(r['order']) is int,'key_type')
    return (r['window'],r['q'],r['order'])
def g_read(path):
    p=Path(path)
    g_need(p.is_absolute() and p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode),'regular')
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW)
    with os.fdopen(fd,'rb') as f:
        ident=lambda s:(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
        start=os.fstat(f.fileno())
        g_need(stat.S_ISREG(start.st_mode) and ident(start)==ident(p.lstat()),'file_identity')
        buf=f.read()
        g_need(len(buf)==start.st_size and ident(start)==ident(os.fstat(f.fileno()))==ident(p.lstat()),'file_stability')
        return buf
def g_source(c,raw,exit_bytes):
    g_need(raw==g_encode(c['source']),'source_identity')
    x=g_exact(exit_bytes)
    g_keys(x,'stage rc when','exit_fields')
    g_need(x['stage']=='G01' and type(x['rc']) is int and x['rc']==0 and
           type(x['when']) is float and c['begin']<=x['when']<=c['child_end'],'process_exit')
def g_link(c,src,exit_bytes,rows,summary,parts_hash):
    # This is a separate post-failure binding; it is not the missing review.json.
    g_source(c,src,exit_bytes)
    return g_sha(g_encode(dict(kind='G01_EXISTING_R2_V1',request=c['request'],record=c['record'],
        outer_rc=1,process_rc=0,source=g_sha(src),process=g_sha(exit_bytes),rows=g_sha(rows),
        summary=g_sha(summary),parts=parts_hash)))
def g_support(spec,shape,n):
    a,b,d=shape
    windows=sorted(spec['actions'])
    g_need(len(windows)==a,'windows')
    plans=[[] for _ in range(n)]
    for i,w in enumerate(windows):
        qs=spec['actions'][w]
        g_need(len(qs)==len(set(qs))==b and all(type(q) is int for q in qs),'actions')
        for q in qs:
            perms=spec['orders']['%s:%d'%(w,q)]
            g_need(len(perms)==d,'permutations')
            for j,perm in enumerate(perms):
                base=list(range(1,len(perm)+1))
                g_need(all(type(t) is int for t in perm) and sorted(perm)==base,'permutation')
                if perm!=base:plans[i%n].append((w,q,j))
    g_need(sum(map(len,plans))==a*b*d,'effective')
    return plans
BOUND={'request': 'dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086', 'record': '7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b', 'gpu': 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'python': '/home/thsxw/cl820/cl823/venv/bin/python', 'begin': 1798393633.0938873, 'child_end': 1798393744.6422138, 'paths': {'src': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/source.json', 'exit': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/process.exit.json', 'summary': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/SUMMARY.json', 'rows': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/ROWS.json', 'job': '/home/thsxw/mtr_eval_118_20261212/prod_r1/jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json', 'ledger_program': '/home/thsxw/mtr_eval_118_20261212/prod_r1/tools/ledger_4090_s08_pc.py', 'orders': '/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/B10_ORDERS.json', 'gate': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/gate_evidence_mtr.py', 'neighbours28.py': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/neighbours28.py', 'diag_full_s06.py': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/diag_full_s06.py', 'part_00': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_00.json', 'part_01': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_01.json', 'part_02': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_02.json', 'part_03': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_03.json'}, 'source': {'case': {'group': 'DEV08_CAUSE28_R2', 'seed': 20261008, 'checkpoint': '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db', 'job': 'e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017', 'model_program': '468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262', 'orders': 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6', 'gate': '15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5', 'inputs': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', 'stamped_by': 'G01'}, 'sources': {'neighbours28.py': 'f56a69c22ad582d4d3328c736a95e39894945497965363d167ff2aab5dd6ed2f', 'diag_full_s06.py': 'fb48e0b6a9d2b41aa623c1fbc2da71098667bd467089e35af0cddf256dfbe91b'}, 'parents': {}, 'cmd': ['/home/thsxw/cl820/cl823/venv/bin/python', '-B', '-u', '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/neighbours28.py', 'geometry', '--program', '/home/thsxw/mtr_eval_118_20261212/prod_r1/tools/ledger_4090_s08_pc.py', '--job', '/home/thsxw/mtr_eval_118_20261212/prod_r1/jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json', '--job-sha', 'e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017', '--orders', '/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/B10_ORDERS.json', '--orders-sha', 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6', '--helpers', '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01', '--out', '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result', '--workers', '4', '--limit', '0']}}
F_BUNDLE={'neighbours28.py': 'f56a69c22ad582d4d3328c736a95e39894945497965363d167ff2aab5dd6ed2f', 'diag_full_s06.py': 'fb48e0b6a9d2b41aa623c1fbc2da71098667bd467089e35af0cddf256dfbe91b'}
D_PROGRAM='c9d7f0dcf2be3c20af88304d3df76c1cc89f1e18e511b7abc4846d89200767d9'
G_PARTS='f99d233dc77b871d675b302ecc05c4e08da3d4ca9c1b28f616ccda5478a91bb5'
# Separate binding after failed outer G01. Never writes a G01 review.
def g_parent(pin,active):
    root=wd('G01')
    d=root/'result'
    g_need(BOUND['source']['case']==wire('G01') and BOUND['source']['sources']==F_BUNDLE,'g_case')
    g_need(str(d/'ROWS.json')==BOUND['paths']['rows'],'g_directory')
    src=g_read(root/'source.json')
    end=g_read(root/'process.exit.json')
    rows=g_read(d/'ROWS.json')
    summary=g_read(d/'SUMMARY.json')
    g_need(g_link(BOUND,src,end,rows,summary,G_PARTS)==pin,'g_link')
    m=g_exact(summary,True)
    g_keys(m,'what worker_rc parts rows controls seconds program_sha256 rows_sha256 job_sha256 peak_reserved labels_read facts','g_manifest')
    g_need(outcome('G01',0,m,4)=='checked' and m['controls']==[] and
           m['program_sha256']==F_BUNDLE['neighbours28.py'] and m['job_sha256']==JOB_SHA,'g_manifest_identity')
    r=g_exact(rows,True)
    coverage(r,active)
    g_need(m['rows']==len(active) and list(map(g_rowkey,r))==sorted(active),'g_sequence')
    g_match(rows,m['rows_sha256'],'g_rows')
    return d,m,dict(rows=g_sha(rows),summary=g_sha(summary)),r

def f_source(parents):
    w=wd('F01')
    return dict(case=wire('F01'),sources=F_BUNDLE,parents=parents,
        cmd=[PY,'-B','-u',str(w/'neighbours28.py'),'forward','--program',str(PROGRAM),'--job',str(JOB),
             '--job-sha',JOB_SHA,'--orders',str(G/'B10_ORDERS.json'),'--orders-sha',ORDERS,'--helpers',str(w),
             '--out',str(w/'result'),'--workers','3','--limit','0','--geometry',str(wd('G01')/'result/ROWS.json')])

def f_identity(parents,src,end,summary,rows,active):
    g_keys(parents,'G01','f_parents')
    g_keys(parents['G01'],'proof rows summary','f_parent_fields')
    g_need(src==g_encode(f_source(parents)),'f_origin')
    done=g_exact(end)
    g_keys(done,'stage rc when','f_exit_fields')
    g_need(done['stage']=='F01' and type(done['when']) is float and type(done['rc']) is int and done['rc']==0,'f_exit')
    m=g_exact(summary,True)
    g_keys(m,'what worker_rc parts rows controls seconds program_sha256 rows_sha256 job_sha256 peak_reserved labels_read','f_manifest')
    g_need(outcome('F01',0,m,3)=='checked' and m['job_sha256']==JOB_SHA and
           m['program_sha256']==F_BUNDLE['neighbours28.py'] and m['rows']==len(active),'f_identity')
    g_need(g_encode(m['worker_rc'])==g_encode([0]*3) and len(m['peak_reserved'])==3,'f_workers')
    g_need([c['precision'] for c in m['controls']]==[32,64]*3,'f_control_sequence')
    for control in m['controls']:g_keys(control,'precision same wrong_m','f_control_fields')
    r=g_exact(rows,True)
    coverage(r,active)
    g_need(list(map(g_rowkey,r))==sorted(active),'f_sequence')
    g_match(rows,m['rows_sha256'],'f_rows')
    return m,r,dict(source_pin=g_sha(src),exit_pin=g_sha(end),order_pin=ORDERS)

def f_partitions(parts,plans,geom,m,rows):
    g_need(len(parts)==len(plans)==3,'f_parts')
    changed={g_rowkey(r) for r in geom if r['rows_changed']}
    merged=[]
    ctl=[]
    peaks=[]
    for part,seq in zip(parts,plans):
        g_keys(part,'controls rows flags peak_reserved','f_part_fields')
        keys_now=[g_rowkey(r) for r in part['rows']]
        g_need(len(keys_now)==len(set(keys_now)),'f_duplicate')
        g_need(keys_now==seq,'f_partition_sequence')
        for k,r in zip(keys_now,part['rows']):
            g_keys(r,'window q order 32'+(' 32f 64f' if k in changed else ''),'f_branches')
            for mode in ('32','32f','64f'):
                if mode in r:g_keys(r[mode],'max_m top1_same top1_max_m top1_mean_m kept_same kept_max_m prob','f_fields')
        peaks.append(part['peak_reserved'])
        ctl.extend(part['controls'])
        merged.extend(part['rows'])
    g_need(g_encode(peaks)==g_encode(m['peak_reserved']) and g_encode(ctl)==g_encode(m['controls']),'f_merged_controls')
    g_need(g_encode(sorted(merged,key=g_rowkey))==g_encode(rows),'f_merge')

def parent(stage,pin,active):
    root=wd(stage)
    need(root.is_dir() and not root.is_symlink(),'parent root')
    if stage=='G01':return g_parent(pin,active)
    need(stage in ('D01','F01'),'parent stage')
    x=g_exact(checked(root/'review.json',pin))
    allowed_parent(wire(stage),stage,x)
    end=g_read(root/'process.exit.json')
    done=g_exact(end)
    need(done['stage']==stage and type(done['rc']) is int and done['rc']==0,'parent exit')
    d=root/'result'
    rows=checked(d/'ROWS.json',x['rows'])
    summary=checked(d/'SUMMARY.json',x['summary'])
    need(x['workers']==3 and x['worker_rc']==[0]*3,'parent workers')
    if stage=='D01':
        coverage(json.loads(rows),active)
        m=json.loads(summary)
        need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'parent inputs')
        need(m['program_sha256']==D_PROGRAM and m['b10_detail_sha256']==DETAIL and
             outcome('D01',0,m,3)=='checked','precision parent')
    else:
        m,_,evidence=f_identity(x['parents'],g_read(root/'source.json'),end,summary,rows,active)
        match(x,**evidence)
    return d,m,x

def tied_parents(prior,parent_pins):
    geo=prior['G01'][2]
    f=prior['F01'][2]
    g_need(f['parents']=={'G01':dict(proof=parent_pins['G01'],rows=geo['rows'],summary=geo['summary'])},'f_lineage')
def metadata(stage):
    # Use bound admin header only for the two imports. No ledger shards.
    for p,d in ((JOB,JOB_SHA),(PROGRAM,CODE),(P/'payload/EVAL_08_118_GPU1.json',EVAL),
                (E/'payload/WEIGHTS_08_E40.json',WEIGHTS),(E/'payload/A1_DERIVED_FROM_06_SEED08.json',A1),
                (E/'tools/formal_model_118.py',BUILDER)):
        checked(p,d)
    job=doc(JOB)
    gpu_job(job)
    match(doc(E/'payload/WEIGHTS_08_E40.json'),epoch=40,weights_sha256=CK,run_id=RUN)
    code=json.loads(checked(N/'ledgers_4090_20261212/prod_formal_s08/HEADER.json',HEADER))['code']
    for rel in ('throughput/entry_tp.py','work/editor.py'):
        checked(E/'tree/label_free_entry'/rel,code[Path(rel).name])
    return job
def collect(w,stage,n,rc,active,parents,job,prog,spec,prior):
    d=w/'result'
    sp=d/'SUMMARY.json' if stage!='J01' else w/'judgment.json'
    m=doc(sp)
    state=outcome(stage,rc,m,n)
    need(m['program_sha256']==prog,'executed program')
    conclusion=dict(stage=stage,case=wire(stage),state=state,rc=rc,parents=parents,summary=digest(sp))
    if stage!='J01':
        rp=d/'ROWS.json'
        coverage(doc(rp),active)
        rows_sha=digest(rp)
        if stage=='F01':
            need(n==3,'F workers')
            fm,fr,pins=f_identity(parents,g_read(w/'source.json'),g_read(w/'process.exit.json'),
                                   g_read(sp),g_read(rp),active)
            need(g_sha(g_encode(fm,True))==conclusion['summary'] and g_sha(g_encode(fr,True))==rows_sha,'same F result')
            conclusion.update(**pins)
            parts_now=[]
        else:
            need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'result identity')
        if stage=='D01':
            need(m['b10_detail_sha256']==DETAIL,'detail used')
            need(m['facts']['orders']==len(active) and m['facts']['controls']==100,'D support')
        else:
            need(m['rows']==len(active) and m['rows_sha256']==rows_sha,'N support')
        signature=None
        for i in range(n):
            part=doc(d/('part_%02d.json'%i))
            flags=part['flags']
            match(flags,matmul_precision='highest',device_name='NVIDIA GeForce RTX 4090',
                  deterministic_algorithms=bool(job['strict']),cudnn_benchmark=False,mode='real')
            if stage=='D01':
                audit=doc(d/('axis_%02d.json'%i))
                require_shape=tuple(tuple(v) for v in audit['dimensions'])
                signature=layer_signature(audit['layers'],require_shape,64,signature)
                need(audit['observations']==2*(len(part['rows'])+len(part['controls'])+len({(r['window'],r['q']) for r in part['rows']})),'observed forwards')
            if stage=='F01':
                parts_now.append(part)
                need([c['precision'] for c in part['controls']]==[32,64],'control coverage')
        if stage=='D01':conclusion['dimensions']=signature
        if stage=='F01':
            need(len(m['controls'])==2*n,'control count')
            f_partitions(parts_now,g_support(spec,(100,32,4),n),prior['G01'][3],fm,fr)
            checked(wd('G01')/'result/ROWS.json',parents['G01']['rows'])
        conclusion.update(rows=rows_sha,workers=n,worker_rc=m['worker_rc'])
    else:
        for tag,key in [('D01','cause'),('G01','geometry'),('F01','forward')]:
            need(m[key+'_sha256']==parents[tag]['rows'],'J inputs')
    return conclusion
def execute(stage,workers,required,owed,sources,parent_pins):
    w=wd(stage)
    need(not os.path.lexists(w) and P.resolve(strict=True)==P,'unused')
    readings=survey(stage!='J01')
    emit('PLAN',stage=stage,workers=workers,required=required,owed=owed)
    budget(*readings,required,owed)
    gate=checked(G/'gate_evidence_mtr.py',GATE)
    spec=json.loads(checked(G/'B10_ORDERS.json',ORDERS))['production']
    all_keys,active=keys(spec)
    need(len(active)==len(all_keys)==12800,'original informative coverage')
    need(set(parent_pins)=={'D01':set(),'G01':set(),'F01':{'G01'},'J01':{'D01','G01','F01'}}[stage],'dependency keys')
    prior={s:parent(s,pin,active) for s,pin in parent_pins.items()}
    if stage=='J01':
        need(prior['F01'][2]['parents']['G01']['proof']==parent_pins['G01'],'wrong geometry lineage')
        tied_parents(prior,parent_pins)
    job=None
    if stage!='J01':job=metadata(stage)
    if stage=='D01':
        summary=json.loads(checked(B10/'SUMMARY.json',SUMMARY))
        match(summary,seed=SEED,status='over_line',job_sha256=JOB_SHA,orders_sha256=ORDERS,
              checkpoint_sha256=CK,detail_sha256=DETAIL,program_sha256=GATE,labels_read=False)
        coverage(json.loads(checked(B10/'DETAIL.json',DETAIL))['rows'],active,all_keys)
    w.mkdir(mode=0o700)
    put(w/'gate_evidence_mtr.py',gate)
    for name,(body,pin) in sources.items():
        need(put(w/name,body.encode('utf-8'))==pin,'source bytes')
    mode={'D01':'run','G01':'geometry','F01':'forward','J01':'judge'}[stage]
    prog='precision28.py' if stage=='D01' else 'neighbours28.py'
    cmd=[PY,'-B','-u',str(w/prog),mode]
    if stage!='J01':
        cmd += ['--program',str(PROGRAM),'--job',str(JOB),'--job-sha',JOB_SHA,'--orders',str(G/'B10_ORDERS.json'),
                '--orders-sha',ORDERS,'--helpers',str(w),'--out',str(w/'result'),'--workers',str(workers),'--limit','0']
        if stage=='D01':cmd += ['--b10',str(B10)]
    if stage in ('F01','J01'):cmd+=['--geometry',str(prior['G01'][0]/'ROWS.json')]
    if stage=='J01':
        cmd+=['--forward',str(prior['F01'][0]/'ROWS.json'),'--cause',str(prior['D01'][0]/'ROWS.json'),'--out',str(w/'judgment.json')]
    parents={s:dict(proof=parent_pins[s],rows=v[2]['rows'],summary=v[2]['summary']) for s,v in prior.items()}
    record(w/'source.json',dict(case=wire(stage),sources={k:v[1] for k,v in sources.items()},parents=parents,cmd=cmd))
    if stage!='J01':
        budget(*survey(),required,owed)
    emit('BEGIN',stage=stage)
    with (w/'stdout.local').open('xb') as out,(w/'stderr.local').open('xb') as err:
        rc=subprocess.run(cmd,env=environment(stage!='J01'),cwd=w,stdin=subprocess.DEVNULL,stdout=out,stderr=err).returncode
    record(w/'process.exit.json',dict(stage=stage,rc=rc,when=time.time()))
    emit('PROCESS_EXIT',stage=stage,rc=rc)
    if rc not in (0,3):raise ValueError('process')
    result=collect(w,stage,workers,rc,active,parents,job,sources[prog][1],spec,prior)
    if stage=='J01':
        checked(wd('F01')/'result/SUMMARY.json',parents['F01']['summary'])
    proof=record(w/'review.json',result)
    emit('REVIEW',stage=stage,state=result['state'],proof=proof,rc=rc,workers=workers)
    return rc
def main28(stage,workers,required,owed,sources,parent_pins):
    rc=1
    try:
        rc=execute(stage,workers,required,owed,sources,parent_pins)
    except Exception as exc:
        emit('ENGINEERING_STOP',stage=stage,kind=type(exc).__name__,at=traceback.extract_tb(exc.__traceback__)[-1].lineno)
    emit('END_08_DIAG',stage=stage,rc=rc)
    return rc

BUNDLE={'neighbours28.py': ('"""Why does the output change when the surrounding objects are listed in another order?  Test of one explanation: in the encoder every token keeps its\nseven nearest tokens; when two tokens are exactly equally far, the operator keeps the one its scan order favours, and the scan order starts with the objects.\ngeometry  the real operator on the real positions, all orders of the registered list; which neighbour sets change, and are the exchanged tokens tied\nforward   single precision for every order, and double precision with the neighbours of the original order put in place of the permuted ones\nLabel-free.  Rules N1-N4 of ACCEPTANCE_PLAN_NEIGHBOURS.md.\nusage: python -B neighbours.py geometry|forward --program P --job J --job-sha S --orders B10_ORDERS.json --orders-sha S --helpers DIR --out DIR --workers W [--limit N] [--geometry GEOMETRY.json]\n       python -B neighbours.py judge --geometry G/ROWS.json --forward F/ROWS.json --cause C/ROWS.json --out OUT.json        python -B neighbours.py selftest"""\nimport argparse\nimport json\nimport subprocess\nimport sys\nimport time\nimport traceback\nfrom pathlib import Path\n\nimport numpy as np\n\nsys.dont_write_bytecode = True\nsys.path.insert(0, str(Path(__file__).resolve().parent))\nimport gate_evidence_mtr as G  # noqa: E402\n\nneed = G.need\nK = 7\nTIE = 1e-6          # relative; the operator computes squared distances in single precision, so anything closer than this is a tie for it\n\n\ndef token_map(slots, n_obj, n):\n    """new token t holds the old token p[t]; the first n_obj tokens are the target and the occupied slots, the rest is the map in unchanged order"""\n    p = np.arange(n)\n    p[:n_obj] = slots[:n_obj]\n    need(sorted(p.tolist()) == list(range(n)), \'not a permutation of the tokens\')\n    return p\n\n\ndef to_new(idx_old, p):\n    """neighbour table of the original order rewritten for the permuted tokens, same neighbours in the same place"""\n    inv = np.empty(len(p), np.int64)\n    inv[p] = np.arange(len(p))\n    return inv[idx_old[p]]\n\n\ndef set_changes(idx_old, idx_new, p, xyz_old):\n    """rows (old numbering) whose neighbour sets differ, with the exchanged tokens and their distances from exact float32 coordinates"""\n    back = np.empty_like(idx_new)\n    back[p] = p[idx_new]                                            # row and entries in the old numbering\n    a, b = np.sort(idx_old, axis=1), np.sort(back, axis=1)\n    out = []\n    for r in np.flatnonzero((a != b).any(axis=1)):\n        lost, won = sorted(set(a[r]) - set(b[r])), sorted(set(b[r]) - set(a[r]))\n        need(len(lost) == len(won) > 0, \'repeated neighbour\')\n        x = xyz_old.astype(np.float64)\n        d = lambda t: ((x[t] - x[r]) ** 2).sum()\n        far = max(d(t) for t in idx_old[r])\n        out.append(dict(row=int(r), lost=[int(t) for t in lost], won=[int(t) for t in won], spread=float(max(abs(d(t) - far) for t in lost + won) / max(far, 1e-30)), exact=all(d(t) == far for t in lost + won)))\n    return out\n\n\ndef boundary_ties(xyz, k=K):\n    """rows in which the k-th and the (k+1)-th neighbour are exactly equally far: the choice there depends on the scan order"""\n    x = xyz.astype(np.float64)\n    d = ((x[:, None] - x[None]) ** 2).sum(-1)\n    s = np.sort(d, axis=1)\n    return int((s[:, k - 1] == s[:, k]).sum())\n\n\ndef cases_of(E, fields_of, q, k):\n    base = fields_of\n    out = [(\'base\', base, list(range(G.SLOTS)))]\n    for n, order in enumerate(G.orders_for(k)):\n        if order != list(range(1, k + 1)):\n            slots = [0, *order, *range(k + 1, G.SLOTS)]\n            out.append((n, {f: v[slots] for f, v in base.items()}, slots))\n    return out\n\n\ndef worker(a):\n    P = G.load_program(a.program)\n    sys.path[:0] = [a.helpers, str(Path(a.program).parent)]\n    import diag_full_s06 as D\n    job = P.load_job(a.job, a.job_sha)\n    need(job[\'kind\'] == \'ledger\' and job[\'packing\'] == \'certificate\' and job[\'batch\'] == 1 and job[\'mode\'] == \'real\', \'not the one-action check job\')\n    sys.path.insert(0, job[\'r4_dir\'])\n    import entry_tp as E\n    import torch\n    torch.set_num_threads(1)\n    rows = {r[\'window_id\']: r for r in G.lines(job[\'windows_jsonl\'], job[\'windows_jsonl_sha256\'])}\n    raw = Path(a.orders).read_bytes()\n    need(G.sha(raw) == a.orders_sha, \'order list digest\')\n    spec = json.loads(raw)[\'production\']\n    chosen = sorted(spec[\'actions\'])[:a.limit or None][a.index::a.workers]\n    adapter, flags = P.build_adapter(E, job)\n    knn = sys.modules[\'unitraj.models.mtr.ops.knn.knn_utils\']\n    state = dict(force=None, seen=None, stop=False)\n\n    class Stop(Exception):\n        pass\n\n    def install():\n        under = knn.knn_batch_mlogk\n\n        def hook(xyz, query, batch_idxs, offsets, k):\n            need(k == K and len(offsets) == 2, \'one action per forward and seven neighbours\')\n            idx = under(xyz, query, batch_idxs, offsets, k)\n            state[\'seen\'] = xyz.float().cpu().numpy(), idx.cpu().numpy().astype(np.int64)\n            if state[\'stop\']:\n                raise Stop\n            if state[\'force\'] is None:\n                return idx\n            need(state[\'force\'].shape == tuple(idx.shape), \'forced table shape\')\n            return torch.from_numpy(state[\'force\']).to(idx)\n        knn.knn_batch_mlogk = hook\n\n    def forward(fields, arrays, meta, force=None):\n        state.update(force=force, seen=None)\n        o = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)\n        return {k: np.asarray(o[k][0]) for k in (\'traj\', \'probs\', \'kept_ids\', \'kept_traj\')} | dict(top1=int(o[\'top1\'][0]))\n\n    def only_neighbours(fields, arrays, meta):\n        state.update(force=None, seen=None, stop=True)\n        try:\n            adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)\n            raise RuntimeError(\'the operator was not called\')\n        except Stop:\n            return state[\'seen\']\n        finally:\n            state[\'stop\'] = False\n\n    install()\n    work = []\n    for wid in chosen:\n        _, windows = E.load_input(Path(job[\'inputs_root\']) / wid / \'INPUT.json\', rows[wid][\'input_sha256\'])\n        (meta, arrays, _), = windows\n        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in (\'s0_\', \'cand_\'))\n        actions = E.editor.enumerate_actions(meta[\'slot_ids\'], meta[\'cand_ids\'])\n        for q in spec[\'actions\'][wid]:\n            built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}\n            k = int(built[\'obj_trajs_mask\'].any(axis=1).sum()) - 1\n            need(spec[\'orders\'][\'%s:%d\' % (wid, q)] == G.orders_for(k), \'bound permutations\')\n            work.append((wid, q, k, cases_of(E, built, q, k), arrays, meta))\n    result, controls, table = [], [], {}\n    for i, (wid, q, k, cases, arrays, meta) in enumerate(work):\n        xyz0, idx0 = only_neighbours(cases[0][1], arrays, meta)\n        ties = boundary_ties(xyz0) if a.what == \'worker_geometry\' else None\n        for tag, fields, slots in cases[1:]:\n            xyz1, idx1 = only_neighbours(fields, arrays, meta)\n            p = token_map(slots, k + 1, len(xyz0))\n            need(xyz1.tobytes() == xyz0[p].tobytes(), \'the tokens are not the permuted ones\')\n            table[i, tag] = to_new(idx0, p)\n            if a.what == \'worker_geometry\':\n                ch = set_changes(idx0, idx1, p, xyz0)\n                result.append(dict(window=wid, q=q, order=tag, tokens=len(xyz0), rows_changed=len(ch), rows_exact=sum(c[\'exact\'] for c in ch), rows_tied=sum(c[\'spread\'] <= TIE for c in ch), max_spread=max([c[\'spread\'] for c in ch], default=0.0),\n                                   map_only=sum(all(t > k for t in c[\'lost\'] + c[\'won\']) for c in ch), boundary_ties=ties, example=ch[:1]))\n        table[i, \'base\'] = idx0\n    if a.what == \'worker_forward\':\n        changed = {(r[\'window\'], r[\'q\'], r[\'order\']) for r in json.loads(Path(a.geometry).read_text(encoding=\'utf-8\')) if r[\'rows_changed\']}\n        dist = lambda x, y: np.hypot(*np.moveaxis(x.astype(np.float64) - y.astype(np.float64), -1, 0))\n        got = {}\n        for precision in (32, 64):\n            if precision == 64:\n                D.to_double(adapter, torch)\n                install()\n            for i, (wid, q, k, cases, arrays, meta) in enumerate(work):\n                hit = [c for c in cases[1:] if (wid, q, c[0]) in changed]\n                if precision == 64 and not hit and i:\n                    continue\n                base = forward(cases[0][1], arrays, meta)\n                if i == 0:\n                    again = forward(cases[0][1], arrays, meta, force=table[i, \'base\'])\n                    wrong = table[i, \'base\'].copy()\n                    far = len(wrong) - 1 - np.arange(len(wrong)) % 5\n                    wrong[:, 0] = far                                   # another token in one place of every row\n                    other = forward(cases[0][1], arrays, meta, force=wrong)\n                    controls.append(dict(precision=precision, same=again[\'traj\'].tobytes() == base[\'traj\'].tobytes() and again[\'probs\'].tobytes() == base[\'probs\'].tobytes(), wrong_m=float(dist(other[\'traj\'], base[\'traj\']).max())))\n                for tag, fields, _ in (cases[1:] if precision == 32 else hit):\n                    for forced in ((False, True) if precision == 32 and (wid, q, tag) in changed else (precision == 64,)):\n                        o = forward(fields, arrays, meta, force=table[i, tag] if forced else None)\n                        same_top = o[\'top1\'] == base[\'top1\']\n                        d = dist(o[\'traj\'], base[\'traj\'])\n                        got.setdefault((wid, q, tag), {})[\'%d%s\' % (precision, \'f\' if forced else \'\')] = dict(max_m=float(d.max()), top1_same=same_top, top1_max_m=float(d[base[\'top1\']].max()), top1_mean_m=float(d[base[\'top1\']].mean()),\n                            kept_same=bool(np.array_equal(np.sort(o[\'kept_ids\']), np.sort(base[\'kept_ids\']))), kept_max_m=float(d[base[\'kept_ids\']].max()), prob=float(np.abs(o[\'probs\'].astype(float) - base[\'probs\'].astype(float)).max()))\n        result = [dict(window=w, q=q, order=t, **v) for (w, q, t), v in got.items()]\n    G.new_json(Path(a.out) / (\'part_%02d.json\' % a.index), dict(rows=result, controls=controls, flags=flags, peak_reserved=int(torch.cuda.max_memory_reserved())))\n    return 0\n\n\ndef run(a):\n    t0, out = time.time(), Path(a.out)\n    out.mkdir()\n    cmd = [sys.executable, \'-B\', str(Path(__file__).resolve()), \'worker_\' + a.what] + sum(([\'--\' + k.replace(\'_\', \'-\'), str(getattr(a, k))] for k in (\'program\', \'job\', \'job_sha\', \'orders\', \'orders_sha\', \'helpers\', \'workers\', \'out\', \'limit\', \'geometry\') if getattr(a, k) is not None), [])\n    ps = [subprocess.Popen(cmd + [\'--index\', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / (\'worker_%02d.out\' % i), \'wb\'), stderr=open(out / (\'worker_%02d.err\' % i), \'wb\')) for i in range(a.workers)]\n    rc = [p.wait() for p in ps]\n    parts = [json.loads(p.read_text(encoding=\'utf-8\')) for p in sorted(out.glob(\'part_*.json\'))]\n    rows = sorted((r for p in parts for r in p[\'rows\']), key=lambda r: (r[\'window\'], r[\'q\'], r[\'order\']))\n    G.new_json(out / \'ROWS.json\', rows)\n    doc = dict(what=a.what, worker_rc=rc, parts=len(parts), rows=len(rows), controls=[c for p in parts for c in p[\'controls\']], seconds=round(time.time() - t0, 1), program_sha256=G.sha(Path(__file__).read_bytes()),\n               rows_sha256=G.sha((out / \'ROWS.json\').read_bytes()), job_sha256=a.job_sha, peak_reserved=[p[\'peak_reserved\'] for p in parts], labels_read=False)\n    if a.what == \'geometry\':\n        doc[\'facts\'] = geometry_facts(rows)\n    G.new_json(out / \'SUMMARY.json\', doc)\n    print(\'NEIGHBOURS\', json.dumps(doc, sort_keys=True), flush=True)\n    return 0 if len(parts) == a.workers and not any(rc) else 3\n\n\ndef geometry_facts(rows):\n    c = [r for r in rows if r[\'rows_changed\']]\n    base = {(r[\'window\'], r[\'q\']): r[\'boundary_ties\'] for r in rows}\n    return dict(orders=len(rows), orders_changed=len(c), rows_changed=sum(r[\'rows_changed\'] for r in rows), rows_exact_tie=sum(r[\'rows_exact\'] for r in rows), rows_tied=sum(r[\'rows_tied\'] for r in rows), rows_map_only=sum(r[\'map_only\'] for r in rows), max_spread=max([r[\'max_spread\'] for r in rows], default=0.0),\n                actions=len(base), actions_with_boundary_ties=sum(v > 0 for v in base.values()), windows_changed=len({r[\'window\'] for r in c}))\n\n\ndef judge(geo, fwd, cause, controls):\n    key = lambda r: (r[\'window\'], r[\'q\'], r[\'order\'])\n    g, f, c = ({key(r): r for r in x} for x in (geo, fwd, cause))\n    need(set(g) == set(f) == set(c) and len(g) == len(geo) == len(fwd) == len(cause) > 0, \'the three runs cover different orders\')\n    changed = [k for k in g if g[k][\'rows_changed\']]\n    top = lambda x: 1000 * max(x, default=0.0)\n    n1 = bool(changed) and all(g[k][\'rows_tied\'] == g[k][\'rows_changed\'] for k in changed)\n    quiet = [k for k in g if not g[k][\'rows_changed\']]\n    n2 = top(c[k][\'gap64_m\'] for k in quiet) <= 1e-3 and all(c[k][\'top1_same64\'] and c[k][\'kept_same64\'] for k in quiet)\n    n3 = bool(changed) and all(\'64f\' in f[k] for k in changed) and top(f[k][\'64f\'][\'max_m\'] for k in changed) <= 1e-3 and all(f[k][\'64f\'][\'top1_same\'] and f[k][\'64f\'][\'kept_same\'] for k in changed)\n    n4 = bool(controls) and all(x[\'same\'] and x[\'wrong_m\'] > 1e-3 for x in controls)\n    all32 = [f[k][\'32\'] for k in f]\n    moved = lambda name: [1000 * x[name] for x in all32]\n    stats = lambda v: dict(max=max(v), over_0_1=sum(x > 0.1 for x in v), over_1=sum(x > 1 for x in v), p99=float(np.quantile(v, .99)))\n    facts = dict(orders=len(g), orders_changed=len(changed), over_1mm_64_with_change=sum(c[k][\'gap64_m\'] > 1e-3 for k in changed), over_1mm_64_without_change=sum(c[k][\'gap64_m\'] > 1e-3 for k in quiet), max_gap64_quiet_mm=top(c[k][\'gap64_m\'] for k in quiet),\n                 over_1mm_32=sum(x[\'max_m\'] > 1e-3 for x in all32), over_1mm_32_without_change=sum(f[k][\'32\'][\'max_m\'] > 1e-3 for k in quiet), max_64_forced_mm=top(f[k][\'64f\'][\'max_m\'] for k in changed if \'64f\' in f[k]),\n                 over_1mm_32_forced=sum(f[k][\'32f\'][\'max_m\'] > 1e-3 for k in changed if \'32f\' in f[k]), max_32_forced_mm=top(f[k][\'32f\'][\'max_m\'] for k in changed if \'32f\' in f[k]),\n                 top1_changes=sum(not x[\'top1_same\'] for x in all32), top1_traj_max_mm=stats(moved(\'top1_max_m\')), top1_traj_mean_mm=stats(moved(\'top1_mean_m\')), kept_changes=sum(not x[\'kept_same\'] for x in all32), kept_traj_max_mm=stats(moved(\'kept_max_m\')))\n    rules = dict(N1=n1, N2=bool(n2), N3=bool(n3), N4=n4)\n    return dict(gate=\'B10_NEIGHBOURS\', rules=rules, status=\'pass\' if all(rules.values()) else \'fail\', facts=facts)\n\n\ndef selftest():\n    ok, rng = {}, np.random.default_rng(5)\n\n    def heap(xyz, k=K):\n        """the operator\'s own algorithm (knn_gpu.cu, knn_batch_mlogk), scan order and tie rule included"""\n        x, out = xyz.astype(np.float64), []\n        for r in range(len(x)):\n            b, bi, n = [1e20] * (k + 2), [-1] * (k + 2), 0\n            for i in range(len(x)):\n                d = float(((x[r] - x[i]) ** 2).sum())\n                if n < k:\n                    n += 1; b[n], bi[n] = d, i; c, f = n, n >> 1\n                    while f > 0 and not b[c] < b[f]:\n                        b[c], b[f], bi[c], bi[f] = b[f], b[c], bi[f], bi[c]; c, f = f, f >> 1\n                elif not d > b[1]:\n                    b[1], bi[1] = d, i; c = 1\n                    while c <= k:\n                        s = c << 1\n                        if s > k:\n                            break\n                        if s + 1 <= k and b[s] < b[s + 1]:\n                            s += 1\n                        if not b[c] < b[s]:\n                            break\n                        b[c], b[s], bi[c], bi[s] = b[s], b[c], bi[s], bi[c]; c = s\n            out.append(bi[1:k + 1])\n        return np.array(out)\n    n_obj, xyz = 9, rng.normal(size=(40, 3)).astype(np.float32)\n    slots = [0] + list(range(n_obj - 1, 0, -1)) + list(range(n_obj, 32))\n    p = token_map(slots, n_obj, 40)\n    i0, i1 = heap(xyz), heap(xyz[p])\n    ok[\'no tie: the same sets in another order\'] = not set_changes(i0, i1, p, xyz) and boundary_ties(xyz) == 0\n    ok[\'rewritten table holds the same neighbours\'] = not set_changes(i0, to_new(i0, p), p, xyz)\n    grid = np.array([[x, y, 0] for x in range(5) for y in range(8)], np.float32)\n    g0, g1 = heap(grid), heap(grid[p])\n    ch = set_changes(g0, g1, p, grid)\n    ok[\'ties: sets change and every exchange is an exact tie\'] = bool(ch) and all(c[\'exact\'] for c in ch) and boundary_ties(grid) > 0\n    bad = g1.copy()\n    bad[3, 0] = next(t for t in range(40) if t not in g1[3])\n    ok[\'a wrong neighbour that is not tied is seen\'] = any(c[\'spread\'] > TIE for c in set_changes(g0, bad, p, grid + rng.normal(size=grid.shape).astype(np.float32) * 1e-2))\n    r = lambda o, ch=0, ex=0: dict(window=\'w\', q=0, order=o, rows_changed=ch, rows_exact=ex, rows_tied=ex)\n    s = lambda m, same=True: dict(max_m=m, top1_same=same, top1_max_m=m, top1_mean_m=m, kept_same=same, kept_max_m=m, prob=0.0)\n    c = lambda o, m: dict(window=\'w\', q=0, order=o, gap64_m=m, top1_same64=True, kept_same64=True)\n    geo, ctl = [r(0), r(1, 3, 3)], [dict(same=True, wrong_m=1.0)]\n    fwd = [dict(window=\'w\', q=0, order=0, **{\'32\': s(0.0)}), dict(window=\'w\', q=0, order=1, **{\'32\': s(0.2), \'32f\': s(1e-5), \'64f\': s(1e-12)})]\n    cause = [c(0, 1e-12), c(1, 0.2)]\n    J = lambda g=geo, f=fwd, k=cause, t=ctl: judge(g, f, k, t)[\'rules\']\n    ok[\'judge passes the clean case\'] = all(J().values())\n    ok[\'judge N1 fails on an exchange that is no tie\'] = not J(g=[r(0), r(1, 3, 2)])[\'N1\']\n    ok[\'judge N2 fails when an order without exchange still moves\'] = not J(k=[c(0, 0.002), c(1, 0.2)])[\'N2\']\n    ok[\'judge N3 fails when the forced neighbours do not cure it\'] = not J(f=[fwd[0], dict(fwd[1], **{\'64f\': s(0.01)})])[\'N3\']\n    ok[\'judge N4 fails when forcing has no effect\'] = not J(t=[dict(same=True, wrong_m=0.0)])[\'N4\']\n    for name, v in ok.items():\n        print(\'PASS\' if v else \'FAIL\', name)\n    print(\'NEIGHBOURS_SELFTEST\', \'PASS\' if all(ok.values()) else \'FAIL\', sum(map(bool, ok.values())), \'of\', len(ok))\n    return 0 if all(ok.values()) else 3\n\n\ndef main():\n    p = argparse.ArgumentParser()\n    p.add_argument(\'what\', choices=(\'geometry\', \'forward\', \'worker_geometry\', \'worker_forward\', \'judge\', \'selftest\'))\n    for k in (\'program\', \'job\', \'job-sha\', \'orders\', \'orders-sha\', \'helpers\', \'out\', \'geometry\', \'forward\', \'cause\'):\n        p.add_argument(\'--\' + k)\n    for k in (\'workers\', \'limit\', \'index\'):\n        p.add_argument(\'--\' + k, type=int, default=0)\n    a = p.parse_args()\n    if a.what == \'selftest\':\n        return selftest()\n    if a.what == \'judge\':\n        load = lambda f: json.loads(Path(f).read_text(encoding=\'utf-8\'))\n        doc = judge(load(a.geometry), load(a.forward), load(a.cause), load(Path(a.forward).parent / \'SUMMARY.json\')[\'controls\'])\n        doc.update({k + \'_sha256\': G.sha(Path(getattr(a, k)).read_bytes()) for k in (\'geometry\', \'forward\', \'cause\')}, program_sha256=G.sha(Path(__file__).read_bytes()), labels_read=False)\n        G.new_json(a.out, doc)\n        print(\'B10_NEIGHBOURS\', json.dumps(doc, sort_keys=True))\n        return 0 if doc[\'status\'] == \'pass\' else 3\n    if a.what in (\'geometry\', \'forward\'):\n        return run(a)\n    try:\n        return worker(a)\n    except Exception:\n        traceback.print_exc()\n        return 3\n\n\nif __name__ == \'__main__\':\n    sys.exit(main())\n', 'f56a69c22ad582d4d3328c736a95e39894945497965363d167ff2aab5dd6ed2f'), 'diag_full_s06.py': ('import sys\ndef gathered(key_batch_cnt, index_pair_batch, index_pair, features):\n    """Key rows of every (query, slot) pair, zero where the pair is empty: (queries, slots, heads, dim)."""\n    start = key_batch_cnt.long().cumsum(0) - key_batch_cnt.long()\n    empty = index_pair < 0\n    rows = start[index_pair_batch.long()][:, None] + index_pair.long().clamp(min=0)\n    return features[rows] * (~empty)[..., None, None].to(features.dtype)\n\n\ndef blocks(index_pair, features):\n    """Query ranges whose gathered keys stay below 2^27 numbers (1 GiB)."""\n    step = max(1, (1 << 27) // (index_pair.shape[1] * features.shape[1] * features.shape[2]))\n    return [slice(s, s + step) for s in range(0, len(index_pair), step)]\n\n\ndef pair_weight(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, query, key):\n    import torch\n    return torch.cat([(query[s][:, None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], key)).sum(-1) for s in blocks(index_pair, key)])\n\n\ndef pair_value(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, weight, value):\n    import torch\n    return torch.cat([(weight[s][..., None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], value)).sum(1) for s in blocks(index_pair, value)])\n\n\ndef to_double(adapter, torch):\n    """Model, stored anchor points and every floating input in float64; the nearest-neighbour operator keeps float32 coordinates (it returns indices)."""\n    knn = sys.modules[\'unitraj.models.mtr.ops.knn.knn_utils\']\n    original = knn.knn_batch_mlogk\n    knn.knn_batch_mlogk = lambda xyz, q, *rest: original(xyz.float().contiguous(), q.float().contiguous(), *rest)\n    for name in (\'attention_utils\', \'attention_utils_v2\'):\n        ops = sys.modules[\'unitraj.models.mtr.ops.attention.\' + name]\n        ops.attention_weight_computation, ops.attention_value_computation = pair_weight, pair_value\n    torch.set_default_dtype(torch.float64)\n    adapter.model.double()\n    dec = adapter.model.motion_decoder\n    dec.intention_points = {k: v.double() for k, v in dec.intention_points.items()}\n    entry = adapter.entry\n\n    def double_entry(model, batch):\n        d = batch[\'input_dict\']\n        for k, v in list(d.items()):\n            if torch.is_tensor(v) and v.is_floating_point():\n                d[k] = v.double()\n        return entry(model, batch)\n\n    adapter.entry = double_entry\n', 'fb48e0b6a9d2b41aa623c1fbc2da71098667bd467089e35af0cddf256dfbe91b')}
sys.exit(main28('F01',3,[10752, 21474836480, 40000000000, 500000000000],[0,0,0,0],BUNDLE,{'G01': 'a554c301addb10625562399903d17bd8a8f050362bde96adb44b27c708af437e'}))
END_ACTION_08
