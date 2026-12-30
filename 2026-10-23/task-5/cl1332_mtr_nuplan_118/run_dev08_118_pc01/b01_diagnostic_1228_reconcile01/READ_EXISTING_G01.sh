nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
exec /home/thsxw/cl820/cl823/venv/bin/python -IBS -X utf8 - <<'END_EXISTING_GEO'
"""Existing G01 only. No calls to the worker, network, model, or any package.
The caller supplies authenticated request constants and a read-only byte provider.
"""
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
def g_validate(c,get,shape=(100,32,4)):
    raw_src=get('src')
    raw_exit=get('exit')
    g_source(c,raw_src,raw_exit)
    case=c['source']['case']
    bundles=c['source']['sources']
    for k in ('neighbours28.py','diag_full_s06.py'):
        g_match(get(k),bundles[k],'deployed_program')
    g_match(get('gate'),case['gate'],'gate')
    g_match(get('ledger_program'),case['model_program'],'ledger_program')
    job=json.loads(g_match(get('job'),case['job'],'job'))
    g_need(job['seed']==case['seed'] and job['checkpoint_sha256']==case['checkpoint']
           and job['windows_jsonl_sha256']==case['inputs'] and job['kind']=='ledger'
           and job['mode']=='real' and job['purpose']=='check' and job['batch']==1
           and job['order']=='natural' and job['packing']=='certificate' and job['gpu_uuid']==c['gpu'],'job_fields')
    spec=json.loads(g_match(get('orders'),case['orders'],'orders'))['production']
    plans=g_support(spec,shape,4)
    raw_summary=get('summary')
    summary=g_exact(raw_summary,True)
    g_keys(summary,'what worker_rc parts rows controls seconds program_sha256 rows_sha256 job_sha256 peak_reserved labels_read facts','summary_schema')
    g_need(summary['what']=='geometry' and summary['labels_read'] is False and summary['controls']==[]
        and summary['job_sha256']==case['job'] and summary['program_sha256']==bundles['neighbours28.py'],'summary_identity')
    g_need(g_encode(summary['worker_rc'])==g_encode([0]*4) and summary['parts']==4 and
        type(summary['seconds']) in (float,int) and summary['seconds']>=0,'worker_exit')
    merged=[]
    part_hashes=[]
    peaks=[]
    for i,seq in enumerate(plans):
        raw=get('part_%02d'%i)
        part_hashes.append(g_sha(raw))
        part=g_exact(raw,True)
        g_keys(part,'rows controls flags peak_reserved','part_schema')
        flags=part['flags']
        g_keys(flags,'deterministic_algorithms cudnn_deterministic cudnn_benchmark matmul_precision device_name mode','flag_schema')
        g_need(flags['mode']=='real' and flags['device_name']=='NVIDIA GeForce RTX 4090' and
            flags['cudnn_benchmark'] is False and flags['deterministic_algorithms'] is bool(job['strict'])
            and flags['matmul_precision']=='highest','flags')
        g_need(part['controls']==[] and type(part['peak_reserved']) is int,'part_meta')
        peaks.append(part['peak_reserved'])
        keys=[g_rowkey(r) for r in part['rows']]
        g_need(len(set(keys))==len(keys),'duplicate')
        g_need(keys==seq,'worker_sequence')
        for r in part['rows']:
            g_keys(r,'window q order tokens rows_changed rows_exact rows_tied max_spread map_only boundary_ties example','row_schema')
            g_need(all(type(r[f]) is int for f in ('tokens','rows_changed','rows_exact','rows_tied','map_only','boundary_ties'))
                and type(r['max_spread']) in (int,float) and type(r['example']) is list,'row_fields')
        merged.extend(part['rows'])
    g_need(g_encode(peaks)==g_encode(summary['peak_reserved']),'worker_manifest')
    merged.sort(key=g_rowkey)
    raw_rows=get('rows')
    g_need(raw_rows==g_encode(merged,True),'merge')
    g_match(raw_rows,summary['rows_sha256'],'rows_digest')
    g_need(summary['rows']==len(merged) and len(set(map(g_rowkey,merged)))==len(merged),'coverage')
    g_need(g_encode(summary['facts'])==g_encode(geometry_facts(merged)),'summary_consistency')
    parts_hash=g_sha(g_encode(part_hashes))
    return dict(stage='G01',status='existing_verified',outer_rc=1,process_rc=0,parts_pin=parts_hash,
                link=g_link(c,raw_src,raw_exit,raw_rows,raw_summary,parts_hash))

def geometry_facts(rows):
    c = [r for r in rows if r['rows_changed']]
    base = {(r['window'], r['q']): r['boundary_ties'] for r in rows}
    return dict(orders=len(rows), orders_changed=len(c), rows_changed=sum(r['rows_changed'] for r in rows), rows_exact_tie=sum(r['rows_exact'] for r in rows), rows_tied=sum(r['rows_tied'] for r in rows), rows_map_only=sum(r['map_only'] for r in rows), max_spread=max([r['max_spread'] for r in rows], default=0.0),
                actions=len(base), actions_with_boundary_ties=sum(v > 0 for v in base.values()), windows_changed=len({r['window'] for r in c}))
BOUND={'request': 'dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086', 'record': '7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b', 'gpu': 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'python': '/home/thsxw/cl820/cl823/venv/bin/python', 'begin': 1798393633.0938873, 'child_end': 1798393744.6422138, 'paths': {'src': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/source.json', 'exit': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/process.exit.json', 'summary': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/SUMMARY.json', 'rows': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/ROWS.json', 'job': '/home/thsxw/mtr_eval_118_20261212/prod_r1/jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json', 'ledger_program': '/home/thsxw/mtr_eval_118_20261212/prod_r1/tools/ledger_4090_s08_pc.py', 'orders': '/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/B10_ORDERS.json', 'gate': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/gate_evidence_mtr.py', 'neighbours28.py': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/neighbours28.py', 'diag_full_s06.py': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/diag_full_s06.py', 'part_00': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_00.json', 'part_01': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_01.json', 'part_02': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_02.json', 'part_03': '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result/part_03.json'}, 'source': {'case': {'group': 'DEV08_CAUSE28_R2', 'seed': 20261008, 'checkpoint': '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db', 'job': 'e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017', 'model_program': '468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262', 'orders': 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6', 'gate': '15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5', 'inputs': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', 'stamped_by': 'G01'}, 'sources': {'neighbours28.py': 'f56a69c22ad582d4d3328c736a95e39894945497965363d167ff2aab5dd6ed2f', 'diag_full_s06.py': 'fb48e0b6a9d2b41aa623c1fbc2da71098667bd467089e35af0cddf256dfbe91b'}, 'parents': {}, 'cmd': ['/home/thsxw/cl820/cl823/venv/bin/python', '-B', '-u', '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/neighbours28.py', 'geometry', '--program', '/home/thsxw/mtr_eval_118_20261212/prod_r1/tools/ledger_4090_s08_pc.py', '--job', '/home/thsxw/mtr_eval_118_20261212/prod_r1/jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json', '--job-sha', 'e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017', '--orders', '/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/B10_ORDERS.json', '--orders-sha', 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6', '--helpers', '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01', '--out', '/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01/result', '--workers', '4', '--limit', '0']}}

def existing_only():
    try:
        g_need(socket.gethostname()=='newslab-118-server' and sys.executable==BOUND['python'],'machine')
        result=g_validate(BOUND,lambda key:g_read(BOUND['paths'][key]))
    except Exception as exc:
        print('G01_STOP',str(exc) if isinstance(exc,ReconcileError) else type(exc).__name__,flush=True)
        return 1
    print('G01_RECONCILE',json.dumps(result,sort_keys=True,allow_nan=False),flush=True)
    return 0
sys.exit(existing_only())
END_EXISTING_GEO
