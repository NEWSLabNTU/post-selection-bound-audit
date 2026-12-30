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
