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
def parent(stage,pin,active):
    root=wd(stage)
    need(root.is_dir() and not root.is_symlink(),'parent root')
    x=json.loads(checked(root/'review.json',pin))
    allowed_parent(wire(stage),stage,x)
    need(doc(root/'process.exit.json')['rc']==0,'parent exit')
    d=root/'result'
    r=json.loads(checked(d/'ROWS.json',x['rows']))
    coverage(r,active)
    m=json.loads(checked(d/'SUMMARY.json',x['summary']))
    need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'parent inputs')
    return d,m,x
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
def collect(w,stage,n,rc,active,parents,job,prog):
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
                need([c['precision'] for c in part['controls']]==[32,64],'control coverage')
        if stage=='D01':conclusion['dimensions']=signature
        if stage=='F01':need(len(m['controls'])==2*n,'control count')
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
    result=collect(w,stage,workers,rc,active,parents,job,sources[prog][1])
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

BUNDLE={'precision28.py': ('"""Cause of the coordinate differences found by the slot-order check: rounding, or a real dependence on the order of the objects?\nEvery order of the registered list is run again in single precision (as B10 did) and in double precision (conversion of the accepted cause program).\nusage: python -B b10_float64.py run    --helpers DIR --b10 B10_DIR + the arguments of gate_evidence_mtr.py b10\nLabel-free.  Rules D1-D4 of ACCEPTANCE_PLAN_B10_CAUSE.md."""\nimport argparse\nimport json\nimport subprocess\nimport sys\nimport time\nimport traceback\nfrom pathlib import Path\n\nimport numpy as np\n\nsys.dont_write_bytecode = True\nsys.path.insert(0, str(Path(__file__).resolve().parent))\nimport gate_evidence_mtr as G  # noqa: E402\n\nneed = G.need\n\ndef layer_signature(expected,dimensions,queries,previous):\n    need(expected>0 and len(dimensions)==expected and queries==64,\'layer/query count\')\n    need(all(len(s)==3 and s[:2]==(1,queries) and s[2]>0 for s in dimensions),\'layer dimensions\')\n    need(previous is None or dimensions==previous,\'unaligned decoder axes\')\n    return dimensions\n\n\ndef worker(a):\n    P = G.load_program(a.program)\n    sys.path[:0] = [a.helpers, str(Path(a.program).parent)]\n    import diag_full_s06 as D\n    from diag_map_selection_r2 import Selections\n    job = P.load_job(a.job, a.job_sha)\n    need(job[\'kind\'] == \'ledger\' and job[\'packing\'] == \'certificate\' and job[\'batch\'] == 1 and job[\'mode\'] == \'real\', \'not the one-action check job\')\n    sys.path.insert(0, job[\'r4_dir\'])\n    import entry_tp as E\n    import torch\n    torch.set_num_threads(1)\n    rows = {r[\'window_id\']: r for r in G.lines(job[\'windows_jsonl\'], job[\'windows_jsonl_sha256\'])}\n    raw = Path(a.orders).read_bytes()\n    need(G.sha(raw) == a.orders_sha, \'order list digest\')\n    spec = json.loads(raw)[\'production\']\n    chosen = sorted(spec[\'actions\'])[:a.limit or None][a.index::a.workers]\n    adapter, flags = P.build_adapter(E, job)\n    sel = Selections(adapter.model.motion_decoder, torch)\n    decoder = adapter.model.motion_decoder\n    declared = getattr(decoder, \'num_decoder_layers\', None)\n    if declared is None:\n        declared = len(decoder.map_decoder_layers)\n    signature, observations = None, 0\n    work = []\n    for wid in chosen:\n        _, windows = E.load_input(Path(job[\'inputs_root\']) / wid / \'INPUT.json\', rows[wid][\'input_sha256\'])\n        (meta, arrays, _), = windows\n        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in (\'s0_\', \'cand_\'))\n        actions = E.editor.enumerate_actions(meta[\'slot_ids\'], meta[\'cand_ids\'])\n        for q in spec[\'actions\'][wid]:\n            built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}\n            k = int(built[\'obj_trajs_mask\'].any(axis=1).sum()) - 1\n            need(spec[\'orders\'][\'%s:%d\' % (wid, q)] == G.orders_for(k), \'bound permutations\')\n            cases = [(\'base\', built)]\n            for n, order in enumerate(G.orders_for(k)):\n                if order != list(range(1, k + 1)):\n                    slots = [0, *order, *range(k + 1, G.SLOTS)]\n                    cases.append((n, {f: v[slots] for f, v in built.items()}))\n            if q == 0:\n                cases.append((\'control\', dict(built, obj_trajs=built[\'obj_trajs\'][[0, *G.orders_for(k)[0], *range(k + 1, G.SLOTS)]])))\n            work.append((wid, q, cases, arrays, meta))\n    got = {}\n    for precision in (32, 64):\n        if precision == 64:\n            D.to_double(adapter, torch)\n        for i, (wid, q, cases, arrays, meta) in enumerate(work):\n            for tag, fields in cases:\n                sel.start()\n                o = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)\n                need(o[\'traj\'].dtype == (np.float32 if precision == 32 else np.float64), \'output precision\')\n                signature = layer_signature(declared, tuple(tuple(v.shape) for v in sel.layers), int(o[\'traj\'].shape[1]), signature)\n                observations += 1\n                got[precision, i, tag] = o[\'traj\'], o[\'probs\'], int(o[\'top1\'][0]), np.asarray(o[\'kept_ids\']), [x[0] for x in sel.layers]\n    gap = lambda x, y: G.gap(dict(traj=x[0]), dict(traj=y[0]))\n    out, controls = [], []\n    for i, (wid, q, cases, _, _) in enumerate(work):\n        b32, b64 = got[32, i, \'base\'], got[64, i, \'base\']\n        for tag, _ in cases[1:]:\n            x32, x64 = got[32, i, tag], got[64, i, tag]\n            if tag == \'control\':\n                controls.append([gap(x32, b32), gap(x64, b64)])\n                continue\n            changed = [sum(int((x != y).any(dim=-1).sum()) for x, y in zip(m[4], n[4])) for m, n in ((x32, b32), (x64, b64))]\n            out.append(dict(window=wid, q=q, order=tag, gap32_m=gap(x32, b32), gap64_m=gap(x64, b64), base_32_64_m=gap(b32, b64), moved_32_64_m=gap(x32, x64), changed32=changed[0], changed64=changed[1],\n                            top1_same32=x32[2] == b32[2], top1_same64=x64[2] == b64[2], kept_same64=bool(np.array_equal(x64[3], b64[3])), layers=len(b32[4])))\n    G.new_json(Path(a.out) / (\'axis_%02d.json\' % a.index), dict(dimensions=signature, layers=declared, observations=observations))\n    G.new_json(Path(a.out) / (\'part_%02d.json\' % a.index), dict(rows=out, controls=controls, flags=flags, peak_reserved=int(torch.cuda.max_memory_reserved())))\n    return 0\n\n\ndef run(a):\n    t0, out = time.time(), Path(a.out)\n    out.mkdir()\n    cmd = [sys.executable, \'-B\', str(Path(__file__).resolve()), \'worker\'] + sum(([\'--\' + k.replace(\'_\', \'-\'), str(getattr(a, k))] for k in\n          (\'program\', \'job\', \'job_sha\', \'orders\', \'orders_sha\', \'helpers\', \'workers\', \'out\', \'limit\')), [])\n    ps = [subprocess.Popen(cmd + [\'--index\', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / (\'worker_%02d.out\' % i), \'wb\'), stderr=open(out / (\'worker_%02d.err\' % i), \'wb\')) for i in range(a.workers)]\n    rc = [p.wait() for p in ps]\n    parts = [json.loads(p.read_text(encoding=\'utf-8\')) for p in sorted(out.glob(\'part_*.json\'))]\n    doc = judge([r for p in parts for r in p[\'rows\']], [c for p in parts for c in p[\'controls\']], json.loads((Path(a.b10) / \'DETAIL.json\').read_text(encoding=\'utf-8\')))\n    doc.update(worker_rc=rc, parts=len(parts), workers=a.workers, orders_sha256=a.orders_sha, job_sha256=a.job_sha, b10_detail_sha256=G.sha((Path(a.b10) / \'DETAIL.json\').read_bytes()),\n               program_sha256=G.sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), peak_reserved=[p[\'peak_reserved\'] for p in parts], labels_read=False)\n    doc[\'status\'] = doc[\'status\'] if all(c == 0 for c in rc) and len(parts) == a.workers else \'fail\'\n    G.new_json(out / \'ROWS.json\', [r for p in parts for r in p[\'rows\']])\n    G.new_json(out / \'SUMMARY.json\', doc)\n    print(\'B10_CAUSE\', json.dumps(doc, sort_keys=True), flush=True)\n    return 0 if doc[\'status\'] == \'pass\' else 3\n\n\ndef judge(rows, controls, b10):\n    """D1-D4 on plain rows, so that the rule itself can be tested with false inputs."""\n    key = lambda r: (r[\'window\'], r[\'q\'], r[\'order\'])\n    before = {key(r): r for r in b10[\'rows\'] if r[\'informative\']}\n    now = {key(r): r for r in rows}\n    d1 = len(rows) == len(now) and set(now) == set(before) and all(now[k][\'gap32_m\'] == before[k][\'max_xy_m\'] and now[k][\'top1_same32\'] == before[k][\'top1_same\'] for k in now)\n    top = lambda f: 1000 * max([r[f] for r in rows], default=float(\'nan\'))\n    med = lambda f: 1000 * float(np.median([r[f] for r in rows])) if rows else float(\'nan\')\n    d2 = top(\'gap64_m\') <= 1e-3 and all(r[\'top1_same64\'] and r[\'kept_same64\'] for r in rows) and bool(controls) and max(c[1] for c in controls) > 1e-3\n    d3 = all(r[\'changed64\'] == 0 for r in rows)\n    d4 = med(\'base_32_64_m\') <= 0.1 and med(\'moved_32_64_m\') <= 0.1\n    over = [r for r in rows if r[\'gap32_m\'] > 1e-3]\n    facts = dict(orders=len(rows), over_0_1mm_32=sum(r[\'gap32_m\'] > 1e-4 for r in rows), over_1mm_32=len(over), max_gap32_mm=top(\'gap32_m\'), max_gap64_mm=top(\'gap64_m\'), changed32=sum(r[\'changed32\'] > 0 for r in rows),\n                 changed32_among_over_1mm=sum(r[\'changed32\'] > 0 for r in over), changed64=sum(r[\'changed64\'] > 0 for r in rows), top1_changes32=sum(not r[\'top1_same32\'] for r in rows), top1_changes64=sum(not r[\'top1_same64\'] for r in rows),\n                 kept_changes64=sum(not r[\'kept_same64\'] for r in rows), median_base_32_64_mm=med(\'base_32_64_m\'), median_moved_32_64_mm=med(\'moved_32_64_m\'), controls=len(controls),\n                 control_max64_mm=1000 * max([c[1] for c in controls], default=0.0), control_min64_mm=1000 * min([c[1] for c in controls], default=0.0), control_over_1mm=sum(c[1] > 1e-3 for c in controls))\n    rules = dict(D1=bool(d1), D2=bool(d2), D3=bool(d3), D4=bool(d4))\n    return dict(gate=\'B10_CAUSE\', rules=rules, status=\'pass\' if rows and all(rules.values()) else \'fail\', facts=facts)\n\n\ndef main():\n    p = argparse.ArgumentParser()\n    p.add_argument(\'what\', choices=(\'run\', \'worker\'))\n    for k in (\'program\', \'job\', \'job-sha\', \'orders\', \'orders-sha\', \'helpers\', \'b10\', \'out\'):\n        p.add_argument(\'--\' + k)\n    for k in (\'workers\', \'limit\', \'index\'):\n        p.add_argument(\'--\' + k, type=int, default=0)\n    a = p.parse_args()\n    if a.what == \'run\':\n        return run(a)\n    try:\n        return worker(a)\n    except Exception:\n        traceback.print_exc()\n        return 3\n\n\nif __name__ == \'__main__\':\n    sys.exit(main())\n', 'c9d7f0dcf2be3c20af88304d3df76c1cc89f1e18e511b7abc4846d89200767d9'), 'diag_full_s06.py': ('import sys\ndef gathered(key_batch_cnt, index_pair_batch, index_pair, features):\n    """Key rows of every (query, slot) pair, zero where the pair is empty: (queries, slots, heads, dim)."""\n    start = key_batch_cnt.long().cumsum(0) - key_batch_cnt.long()\n    empty = index_pair < 0\n    rows = start[index_pair_batch.long()][:, None] + index_pair.long().clamp(min=0)\n    return features[rows] * (~empty)[..., None, None].to(features.dtype)\n\n\ndef blocks(index_pair, features):\n    """Query ranges whose gathered keys stay below 2^27 numbers (1 GiB)."""\n    step = max(1, (1 << 27) // (index_pair.shape[1] * features.shape[1] * features.shape[2]))\n    return [slice(s, s + step) for s in range(0, len(index_pair), step)]\n\n\ndef pair_weight(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, query, key):\n    import torch\n    return torch.cat([(query[s][:, None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], key)).sum(-1) for s in blocks(index_pair, key)])\n\n\ndef pair_value(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, weight, value):\n    import torch\n    return torch.cat([(weight[s][..., None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], value)).sum(1) for s in blocks(index_pair, value)])\n\n\ndef to_double(adapter, torch):\n    """Model, stored anchor points and every floating input in float64; the nearest-neighbour operator keeps float32 coordinates (it returns indices)."""\n    knn = sys.modules[\'unitraj.models.mtr.ops.knn.knn_utils\']\n    original = knn.knn_batch_mlogk\n    knn.knn_batch_mlogk = lambda xyz, q, *rest: original(xyz.float().contiguous(), q.float().contiguous(), *rest)\n    for name in (\'attention_utils\', \'attention_utils_v2\'):\n        ops = sys.modules[\'unitraj.models.mtr.ops.attention.\' + name]\n        ops.attention_weight_computation, ops.attention_value_computation = pair_weight, pair_value\n    torch.set_default_dtype(torch.float64)\n    adapter.model.double()\n    dec = adapter.model.motion_decoder\n    dec.intention_points = {k: v.double() for k, v in dec.intention_points.items()}\n    entry = adapter.entry\n\n    def double_entry(model, batch):\n        d = batch[\'input_dict\']\n        for k, v in list(d.items()):\n            if torch.is_tensor(v) and v.is_floating_point():\n                d[k] = v.double()\n        return entry(model, batch)\n\n    adapter.entry = double_entry\n', 'fb48e0b6a9d2b41aa623c1fbc2da71098667bd467089e35af0cddf256dfbe91b'), 'diag_map_selection_r2.py': ('class Selections:\n    """Wraps the decoder\'s selection step: records its result per layer, or replaces it by a given one for given rows."""\n\n    def __init__(self, decoder, torch):\n        self.original, self.torch = decoder.apply_dynamic_map_collection, torch\n        self.layers, self.margins, self.impose, self.replaced, self.k = [], [], None, 0, None\n        decoder.apply_dynamic_map_collection = self\n\n    def start(self, impose=None):\n        self.layers, self.margins, self.impose, self.replaced = [], [], impose, 0\n\n    def __call__(self, **kw):\n        torch = self.torch\n        chosen, base = self.original(**kw)\n        layer = len(self.layers)\n        pos = kw[\'map_pos\'].clone()\n        pos[~kw[\'map_mask\']] = 10000000.0\n        k = kw[\'num_waypoint_polylines\']\n        out = []\n        for j in range(len(chosen)):                                                             # distance between the last chosen and the first left out\n            d = (kw[\'pred_waypoints\'][j][:, None, :, 0:2] - pos[j][None, :, None, 0:2]).norm(dim=-1).min(dim=-1)[0]\n            if d.shape[1] > k:\n                v = d.topk(k=k + 1, dim=-1, largest=False)[0]\n                out.append((v[:, k] - v[:, k - 1]).cpu())\n            else:\n                out.append(torch.full((len(d),), float(\'inf\')))\n        self.margins.append(torch.stack(out))\n        if self.impose is not None:\n            rows, want = self.impose\n            new = want[layer].to(chosen.device)\n            self.replaced += int((new != chosen[rows]).any(dim=-1).sum())\n            chosen = chosen.clone()\n            chosen[rows] = new\n        self.layers.append(chosen.detach().cpu().clone())\n        return chosen, base\n', 'da6c2d6613f876fbab6ffd17c44cb760c4d275764fc5bd5b5b579c4cb797cf78')}
sys.exit(main28('D01',3,[10752, 51539607552, 40000000000, 500000000000],[0,0,0,0],BUNDLE,{}))
END_ACTION_08
