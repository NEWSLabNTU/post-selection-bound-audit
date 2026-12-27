"""Bound CPU rehearsal / candidate formal launcher. No job submission or label authorization here."""
import argparse
import csv
import filecmp
from decimal import Decimal
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from policy31 import assemble, convert
from policy31.common import sha256_file
from .native_scores_r4 import project_scores
from wfledger.ledger import Ledger

SEEDS = (20261006, 20261007, 20261008)
MODES = ('own', 'additive', 'loso_mean')
K = 31
DELTA = None   # bound by bind_delta() to the digest-checked MTR lock; nothing runs before that


def bind_delta(p):
    """Delta_MTR comes only from the lock record of item 14: the mean of the three seeds' formal native day-equal S0 Top-1 ADE x 0.01."""
    global DELTA
    if p.get('model') != 'mtr-nuplan':
        raise ValueError('profile is not an MTR nuPlan profile')
    lock = verified_json(p['delta_lock'], p['delta_lock_sha256'])
    d = lock['delta_mtr_mm']
    if sorted(lock['seeds']) != [str(s) for s in SEEDS] or type(d) is not float or repr(d) != lock['delta_mtr_mm_repr'] or not d > 0:
        raise ValueError('Delta_MTR lock record is incomplete')
    for e in p['seeds']:
        if lock['seeds'][str(e['seed'])]['formal_sha256'] != e['ledger_sha256']:
            raise ValueError('Delta_MTR lock was computed from another formal ledger')
    DELTA = Decimal(repr(d))


def check_ledger(p, seed, ledger):
    h = ledger.header
    if h['packing'] != 'formal' or h['model']['seed'] != seed or h['scientific_ledger'] is not True:
        raise ValueError(f'not the scientific formal MTR ledger of seed {seed}')
    if h['cache_sha256'] != p['cache_sha256']:
        raise ValueError(f'cache lineage differs for {seed}')
SIX = tuple(f'{folder}/G_direct_s{seed}.{ext}' for folder, ext in
            (('actions','csv'),('selection','json')) for seed in SEEDS)


def verified_json(path, expected):
    import hashlib
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'digest mismatch: {path}')
    return json.loads(raw)


def require_numeric_delta(raw):
    d = raw.get('delta_mm')
    if DELTA is None or type(d) not in (int, float) or not math.isfinite(d) or Decimal(str(d)) != DELTA:
        raise ValueError('delta_mm must be the exact locked native numeric Delta_MTR')
    return repr(d)


def require_31_rows(features):
    features = Path(features)
    with (features/'windows_index.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    with (features/'eval_windows.csv').open(encoding='utf-8', newline='') as f:
        n_eval = sum(1 for _ in csv.DictReader(f))
    ix = np.load(features/'index_oi.npy', mmap_mode='r', allow_pickle=False)
    xo = np.load(features/'x_o.npy', mmap_mode='r', allow_pickle=False)
    xi = np.load(features/'x_oi.npy', mmap_mode='r', allow_pickle=False)
    off = 0
    for w, r in enumerate(rows):
        l = int(r['L_w'])
        count = K*l
        if l<1 or (int(r['widx']),int(r['row_offset']),int(r['n_rows'])) != (w,off,count):
            raise ValueError(f'31-slot action count/order mismatch at widx={w}')
        x = ix[off:off+count]
        if x.shape!=(count,4) or not (np.all(x[:,0]==w) and
                np.array_equal(x[:,1],np.repeat(np.arange(1,K+1),l)) and
                np.array_equal(x[:,2],np.tile(np.arange(l),K))):
            raise ValueError(f'31-slot action index mismatch at widx={w}')
        off += count
    if ix.shape!=(off,4) or xi.shape!=(off,111) or xo.shape!=(K*len(rows),43):
        raise ValueError('31-slot feature totals mismatch')
    return dict(evaluation_windows=n_eval, replaceable_windows=len(rows),
                replacement_rows=off, deletion_rows=K*len(rows))


def require_six_equal(own, base):
    results = {}
    for f in SIX:
        a, b = Path(own)/f, Path(base)/f
        if not filecmp.cmp(a,b,shallow=False):
            raise ValueError(f'own/variant shared file differs: {f}')
        results[f] = sha256_file(a)
    return results


def validate_inputs(p):
    f = Path(p['features'])
    for path, expected in ((f/'MANIFEST.json',p['features_sha256']),
                            (f/'columns_v1_0.csv',p['columns_sha256']),
                            (Path(p['folds']),p['folds_sha256']),
                            (Path(p['cache'])/'INDEX.json',p['cache_sha256']),
                            (Path(p['matched']),p['matched_sha256']),
                            (Path(p['stat_inference']),p['stats_sha256'])):
        if sha256_file(path) != expected:
            raise ValueError(f'bound input digest mismatch: {path}')
    return require_31_rows(f)


def check_authority(p, stage, profile_sha, path, sha):
    if p['kind']=='synthetic':
        if path or sha or p['device']!='cpu':
            raise ValueError('synthetic profile must be CPU-only and cannot take a real authority file')
        return None
    if p['kind']!='real' or not path or not sha:
        raise PermissionError('formal stage requires separate owner-bound authority bytes')
    u = verified_json(path,sha)
    if (u.get('profile_sha256')!=profile_sha or u.get('stage')!=stage or
            u.get('approved') is not True):
        raise PermissionError('authority not bound to this approved profile and stage')
    return u

def require_reservation(u, key):
    if u is None:
        return
    import hashlib
    e=u['access_reservations'][key]
    n=e['byte_count']
    if not isinstance(n,int) or not 0<n<=65536:
        raise PermissionError(f'invalid access reservation bounds: {key}')
    # Wrapper binds the PC snapshot independently. All reservations read only the
    # one verified, per-invocation copy; never dereference embedded source paths.
    with Path(u['_verified_access_copy']).open('rb') as f:
        f.seek(e['byte_offset'])
        data=f.read(n)
    if len(data)!=n or hashlib.sha256(data).hexdigest()!=e['record_sha256']:
        raise PermissionError(f'official pre-open reservation differs: {key}')


def convert_stage(p, root, u):
    tabs=[]
    if tuple(e['seed'] for e in p['seeds'])!=SEEDS:
        raise ValueError('exact seed order required')
    for seed in SEEDS:
        require_reservation(u, str(seed))
    preflight=[]
    for e in p['seeds']:
        seed=e['seed']
        ledger=Ledger(e['ledger'],e['ledger_sha256'])
        check_ledger(p,seed,ledger)
        # Only receipt metadata, not score payload files. Finish all three before opening any.
        receipt=verified_json(Path(e['scores'])/'RECEIPT.json',e['receipt_sha256'])
        if receipt['status']!='passed' or receipt['ledger_sha256']!=ledger.sha256:
            raise ValueError(f'score receipt not accepted or ledger binding differs: {seed}')
        split='synthetic' if receipt.get('split')=='synthetic' else 'dev'
        if split!=('synthetic' if p['kind']=='synthetic' else 'dev'):
            raise ValueError(f'wrong synthetic/development score domain: {seed}')
        preflight.append((e,ledger))
    root.mkdir(exist_ok=False)
    print('WF31_ALL_CONVERT_PRECHECKS_PASS', *SEEDS, flush=True)
    for e,ledger in preflight:
        seed=e['seed']
        print('WF31_PROJECT_BEGIN',seed,flush=True)
        projection=root/f'projection_{seed}'
        header=project_scores(e['scores'],e['receipt_sha256'],ledger,projection)
        if header['split']!=('synthetic' if p['kind']=='synthetic' else 'dev'):
            raise ValueError('wrong synthetic/development score domain')
        files={n:projection/f for n,f in (('actions','actions.csv'),('windows','windows.csv'),('store','store.npz'))}
        slice_=root/f'slice_{seed}'
        args=['--system',str(seed),'--kind',p['kind'],'--cache',p['cache'],'--expect-cache',p['cache_sha256'],
              '--features',p['features'],'--out',str(slice_)]
        for n,f in files.items():
            args+=['--'+n,str(f),'--expect-'+n,sha256_file(f)]
        if convert.main(args)!=0:
            raise RuntimeError(f'slice conversion failed: {seed}')
        tabs.append(slice_)
    table=root/'labels'
    assemble.assemble(tabs,p['features'],table,p['kind'])
    receipt=dict(label_header_sha256=sha256_file(table/'HEADER.json'),
                 slice_header_sha256=[sha256_file(x/'HEADER.json') for x in tabs])
    (root/'CONVERSION_RECEIPT.json').write_text(json.dumps(receipt,sort_keys=True)+'\n',encoding='utf-8')
    print('WF31_CONVERSION_RECEIPT',json.dumps(receipt,sort_keys=True),flush=True)


def own_digest(own):
    import hashlib
    own=Path(own)
    if not own.is_dir():
        raise ValueError('prior own_base missing')
    for filename in (*SIX, 'CONFIG.json', 'report_P7.json'):
        if not (own/filename).is_file():
            raise ValueError('prior own_base incomplete')
    h=hashlib.sha256()
    for f in sorted(x for x in own.rglob('*') if x.is_file()):
        h.update((f.relative_to(own).as_posix()+' '+sha256_file(f)+'\n').encode())
    return h.hexdigest()


def fit_stage(p, root, u, delta, job):
    table=root/'labels'
    env=os.environ.copy()
    env.pop('CL162_REAL_LABEL_UNLOCK',None)
    selection=job['mode']
    if selection=='all':
        if u.get('mode','all')!='all':
            raise PermissionError('fit authority not bound to all modes')
        modes=MODES; own=fits=None
        for mode in modes:
            require_reservation(u,mode)
        fits=root/'fits'
    else:
        if selection not in MODES[1:] or u.get('mode')!=selection:
            raise PermissionError('resume authority not bound to requested mode')
        for k in ('resume_dir','prior_own'):
            if u.get(k)!=job[k]:
                raise PermissionError(f'resume authority not bound to {k}')
        fits=Path(job['resume_dir'])
        own=Path(job['prior_own'])
        if fits.parent!=root or not fits.name.startswith('fits_resume_') or own!=root/'fits'/'own_base':
            raise PermissionError('resume paths must preserve original own_base and use a new sibling')
        require_reservation(u, selection)
        if own_digest(own)!=u.get('prior_own_sha256'):
            raise PermissionError('prior own_base digest differs')
        modes=(selection,)
    if sha256_file(table/'HEADER.json')!=u['label_header_sha256']:
        raise PermissionError('assembled table differs from fit authority')
    if sha256_file(u['unlock'])!=u['unlock_sha256']:
        raise PermissionError('unlock bytes differ from fit authority')
    env['CL162_REAL_LABEL_UNLOCK']=u['unlock']
    env['CUDA_VISIBLE_DEVICES']=p['gpu_uuid'] if p['device']=='cuda' else ''
    env['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    for n in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
        env[n]=str(p['threads'])
    fits.mkdir(exist_ok=False)
    if own is None:
        own=fits/'own_base'
    actual, equals = {}, {}
    from .stage_wrapper import card_admit
    for mode in modes:
        if p['device']=='cuda':
            card_admit(p['gpu_uuid'],mode)
        env['WF31_MODE']=mode
        out=fits/f'{mode}_base'
        argv=[sys.executable,'-B','-m','policy31.cl1012_r1.run_pipeline_r4',
              '--features',p['features'],'--labels',str(table),'--matched',p['matched'],
              '--stat-inference',p['stat_inference'],'--out',str(out),
              '--timing',str(fits/f'{mode}_timing.json'),'--device',p['device'],'--threads',str(p['threads']),
              '--delta',delta,'--clip','none','--band-scope','listed','--band-strata','dev',
              '--label-variant',mode,'--budgets',p['budgets'],'--batch',str(p['batch']),
              '--rank-windows',str(p['rank_windows']),'--rank-pairs',str(p['rank_pairs']),
              '--band-replicates',str(p['replicates'])]
        if mode!='own':
            argv+=['--policies','G_direct','--diag-out',str(fits/f'{mode}_diagnostic')]
        print('WF31_MODE_START',mode,json.dumps(argv),flush=True)
        log=fits/f'{mode}.log'
        if job['fake_fail_mode']==mode:
            argv=[sys.executable,'-c','import sys; print("WF31_TEST_ADDITIVE_ERROR",flush=True); sys.exit(17)']
        with log.open('x',encoding='utf-8') as f, subprocess.Popen(
                argv,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                text=True,encoding='utf-8',errors='replace') as proc:
            for row in proc.stdout:
                f.write(row); print(row.rstrip('\\n'),flush=True)
            rc=proc.wait()
        if rc:
            print(f'WF31_MODE_FAILED {mode} rc={rc}',flush=True)
            return rc
        record=json.loads((out/'CONFIG.json').read_text(encoding='utf-8'))
        require_numeric_delta(record)
        if record['delta_source']!=delta:
            raise ValueError(f'{mode}: numeric delta argument differs')
        if mode!='own':
            diag=json.loads((fits/f'{mode}_diagnostic'/'CONFIG.json').read_text(encoding='utf-8'))
            require_numeric_delta(diag)
            if diag['delta_source']!=delta:
                raise ValueError(f'{mode}: diagnostic numeric delta argument differs')
            equals[mode]=require_six_equal(own,out)
        actual[mode]=dict(delta_mm=record['delta_mm'],delta_source=record['delta_source'],
                          report_sha256=sha256_file((out/'report_P7.json') if mode=='own' else
                                                    (fits/f'{mode}_diagnostic'/'report_diag.json')))
        print('WF31_MODE_PASS',mode,json.dumps(actual[mode],sort_keys=True),flush=True)
    if selection!='all' and own_digest(own)!=u['prior_own_sha256']:
        raise PermissionError('prior own_base changed during retry')
    receipt=dict(modes=actual,six_equal=equals)
    (fits/'FIT_COMPARISON_RECEIPT.json').write_text(json.dumps(receipt,sort_keys=True)+'\n',encoding='utf-8')
    print('WF31_SHARED_FILES_PASS',sum(map(len,equals.values())),json.dumps(equals,sort_keys=True),flush=True)


def run(job, access_copy):
    p=verified_json(job['profile'],job['profile_sha256'])
    stage=job['stage']
    bind_delta(p)
    delta=require_numeric_delta(p)
    u=check_authority(p,stage,job['profile_sha256'],job['authority'],job['authority_sha256'])
    if u is None or u.get('access_snapshot_sha256')!=job['log_sha256']:
        raise PermissionError('authority not bound to the PC access snapshot')
    u['_verified_access_copy']=str(access_copy)
    root=Path(p['output_root'])
    counts=validate_inputs(p)
    if counts!=p['expected_counts']:
        raise ValueError(f'bound feature count differs: {counts}')
    print('WF31_31_SLOT_PASS',json.dumps(counts,sort_keys=True),flush=True)
    if stage=='convert':
        convert_stage(p,root,u)
        return 0
    return fit_stage(p,root,u,delta,job) or 0
