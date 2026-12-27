"""Source-only post-freeze adapter. No CLI, approval mechanism or live default.
The authorized outer owner authenticates original receipts, enforces one durable
claim, isolates this CPU process and its native descriptors, and records raw exit.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import sys
import zipfile

import numpy as np
from .tables import need, SEEDS, produce
from .independent import verify

ROOT = Path('/tmp3/thsxw_wf/womd_v1')
SOURCE = ROOT / 'wft_cl1306_a01'
OUTPUT = ROOT / 'wft_tables_cl1308_a01'
RUN = 'WF-TABLE-CL1308-a01'
WF = 'WF-T-CL1307-a01'
MODULE = 'b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca'
ADDENDUM = '73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff'
IDENTITY = 'adef77b6931a19193e2e260f8024d814d68a1f92c097a87680c2c988e427f6a9'
FILES = ('RECORDS.npz','GATE_VALUES.json','SEALED_SHA256SUMS.txt')
PYTHON = '/home/thsxw/cl464/venv310/bin/python'


def digest(b):
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return (json.dumps(x, sort_keys=True, allow_nan=False, separators=(',',':'))+'\n').encode()


def identity():
    raw = Path(__file__).with_name('identity.json').read_bytes()
    need(digest(raw) == IDENTITY)
    return json.loads(raw)


def receipts(owner, spec):
    # The three byte strings are authenticated administrative copies from the PC collector.
    # Authentication of the terminal SHA and original exit belongs to the outer owner.
    terminal, administrative, public = owner.verified_wft_receipts(WF)
    t, a, p = map(json.loads, (terminal, administrative, public))
    need(t['exit'].startswith('RAW_EXIT 0 ') and t['end'].startswith('OUTER_END '))
    need(t['administrative'] == digest(administrative) and t['public'] == digest(public))
    need(a['host']=='arm-a100' and a['run']==WF and a['pid']==989278 and a['readback'] is False)
    need(a['manifest']==spec['wft_manifest'] and a['exe']==PYTHON)
    need(a['owner_record']=='ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c')
    need(set(a['identities'])==set(spec['models'])==set(map(str,SEEDS)))
    for seed, expected in spec['models'].items():
        got = a['identities'][seed]
        need(all(got[k]==expected[k] for k in ('checkpoint_sha256','config_sha256','source_sha256','epoch','model')))
        need(got['precision']=='float32/highest' and got['deterministic'] is True)
    hashes = a['artifact_sha256']
    need(set(p)=={'v0','counts','sha256'} and p['sha256']==hashes and set(hashes)==set(FILES))
    need(all(re.fullmatch('[0-9a-f]{64}', h) for h in hashes.values()))
    listed = ''.join(hashes[name]+'  '+name+'\n' for name in FILES[:2]).encode()
    need(digest(listed)==hashes[FILES[2]])
    need(len(p['counts'])==len(spec['roots'])==100)
    for i,(c,root) in enumerate(zip(p['counts'],spec['roots'])):
        need(all(type(x) is int and x>=0 for x in c.values()))
        need([c['root_index'],c['records'],c['scenarios']]==root and root[0]==i)
        need(c['ego']+c['zero']==c['scenarios'])
        need(c['fail_both']<=min(c['fail_future30'],c['fail_hist1920']))
        need(c['ego']==c['fail_future30']+c['fail_hist1920']-c['fail_both']+c['cv_none']+c['included'])
    need(sum(c['records'] for c in p['counts'])==486484 and sum(c['scenarios'] for c in p['counts'])==48379)
    need(200<=p['v0']['n']==sum(c['included'] for c in p['counts'])<=48379)
    return p, digest(terminal)


def signature(s):
    return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns


def secure_dir(p):
    need(p.resolve(strict=True)==p)
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    st=os.fstat(fd)
    need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
    return fd


def one_read(sha):
    fd=secure_dir(SOURCE)
    try:
        need(set(os.listdir(fd))==set(FILES))
        snap={}
        for name in FILES:
            s=os.stat(name,dir_fd=fd,follow_symlinks=False)
            need(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
            need(s.st_uid==os.geteuid() and s.st_nlink==1 and s.st_size>0)
            snap[name]=signature(s)
        # Neither GATE_VALUES nor the checksum list is opened. Only RECORDS is consumed.
        with os.fdopen(os.open(FILES[0],os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd),'rb') as f:
            need(signature(os.fstat(f.fileno()))==snap[FILES[0]])
            raw=f.read()
            need(digest(raw)==sha and len(raw)==snap[FILES[0]][2])
        need(all(signature(os.stat(k,dir_fd=fd,follow_symlinks=False))==v for k,v in snap.items()))
        return raw
    finally:
        os.close(fd)


def decode(raw,p):
    n=p['v0']['n']
    keys=['root_index','group','v0','a0','a0_tier','tier_p3','u']
    keys += [f'{kind}_{seed}' for seed in SEEDS for kind in ('e','e_mix','ade')]
    # Validate the ordered, duplicate-free NPZ inventory. ADE is never used in a statistic.
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        need(z.namelist()==[k+'.npy' for k in keys])
        for seed in SEEDS:
            with z.open('ade_%d.npy'%seed) as entry:
                need(np.lib.format.read_magic(entry)==(1,0))
                shape,_,dt=np.lib.format.read_array_header_1_0(entry)
                need(shape==(n,) and dt==np.dtype('<f8'))
    r={}
    with np.load(io.BytesIO(raw),allow_pickle=False) as a:
        for k in keys:
            if k.startswith('ade_'):
                continue
            x=a[k]
            need(x.shape==((n,30,2) if k=='u' or k.startswith('e_') else (n,)))
            if k=='group':
                need(x.dtype.kind=='U' and all(len(name)>0 for name in x))
            elif k in ('root_index','tier_p3','a0_tier'):
                need(x.dtype==np.dtype('<i8'))
            else:
                need(x.dtype==np.dtype('<f8'))
                need(not np.isinf(x).any() if k=='a0' else np.isfinite(x).all())
            x.setflags(write=False)
            r[k]=x
    # Original HDF5 link order is attested by the producer and archive SHA.
    # Group names are not ordinal numbers. Never sort them or re-open the source H5.
    need(np.array_equal(r['root_index'],np.repeat(np.arange(100),[c['included'] for c in p['counts']])))
    need(len(set(zip(r['root_index'],r['group'])))==n)
    v,a=r['v0'],r['a0']
    need((v>=0).all() and int((v<0.5).sum())==p['v0']['below_half'])
    tiers=np.where(np.isnan(a),-1,np.where(a<-.5,0,np.where(a>.5,2,1)))
    need(np.array_equal(tiers,r['a0_tier']))
    need(np.array_equal(np.searchsorted([.5,5.],v,side='right'),r['tier_p3']))
    need(np.bincount(r['tier_p3'],minlength=3).tolist()==p['v0']['p3_counts'])
    return r


def put(fd,name,data):
    dest=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
    with os.fdopen(dest,'wb') as f:
        need(f.write(data)==len(data))
        f.flush()
        os.fsync(dest)
        st=os.fstat(dest)
        need(stat.S_IMODE(st.st_mode)==0o600 and st.st_size==len(data))
    return digest(data)


def run(owner):
    need(sys.executable==PYTHON and sys.flags.isolated and sys.dont_write_bytecode)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    spec=identity()
    public,terminal=receipts(owner,spec)
    need(ROOT.resolve(strict=True)==ROOT and not os.path.lexists(OUTPUT))
    # Authenticated original approvals, freeze chronology and durable claim precede ANY private access.
    need(owner.claim_postfreeze_once(RUN,WF,terminal,MODULE,ADDENDUM,IDENTITY,
                                    str(SOURCE/FILES[0]),str(OUTPUT)) is True)
    sha=public['sha256'][FILES[0]]
    rows=decode(one_read(sha),public)
    with np.errstate(over='raise',invalid='raise',divide='raise'):
        results=produce(rows)
        verify(rows,results)
    OUTPUT.mkdir(mode=0o700)
    parent=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(parent)
    finally:os.close(parent)
    fd=secure_dir(OUTPUT)
    try:
        hashes={}
        for seed,(cuts,values,counts,profile) in results.items():
            binding=dict(spec['models'][str(seed)],run=RUN,source_run=WF,records_sha256=sha,
                         terminal_sha256=terminal,module_sha256=MODULE,addendum_sha256=ADDENDUM,
                         identity_sha256=IDENTITY)
            with io.BytesIO() as stream:
                np.savez(stream,**binding,cuts=cuts,values=values,counts=counts,minimum_speed=0.5)
                name='C_TRAIN_%d.npz'%seed
                hashes[name]=put(fd,name,stream.getvalue())
            name='TRAIN_12B_%d.json'%seed
            hashes[name]=put(fd,name,wire(dict(binding=binding,axis='x',units='m',time='s',
                                               weighting='record',profile=profile)))
        need(set(os.listdir(fd))==set(hashes))
        os.fsync(fd)
    finally:
        os.close(fd)
    need(owner.confirm_closed_private(RUN,terminal,hashes.copy()) is True)
    return {'run':RUN,'terminal_sha256':terminal,'sha256':hashes}


def guarded(owner):
    try:
        return run(owner)
    except BaseException:
        try:owner.hold_without_retry(RUN)
        finally:raise SystemExit(41) from None
