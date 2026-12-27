"""CL1039 entry-only checks. No authority or access-log writer."""
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import sys

BASE=Path(__file__).resolve().parent
HOME=Path('/home/thsxw/cl788')
RUNTIME=HOME/'wayformer_nuplan_policy31_runtime_cl1015'
FORMAL=HOME/'wayformer_nuplan_policy31_formal_20261211_a01'
OUT=HOME/'wayformer_nuplan_postfit_cl1025'
FEATURES=HOME/'wayformer_nuplan_policy31_bind_20261211'/'features'
DELTA_SHA='de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e'
FEATURE_SHA='47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267'
SEEDS=(20261006,20261007,20261008)
MODULES=('policy31.variants_v12.core','policy31.cl1012_r1.labels_r4','policy31.cl1012_r1.report_r4')
KEYS=('reference','stat_inference','delta_lock','features/MANIFEST.json','label/HEADER.json')+tuple(
    f'{folder}/{pol}_s{s}.{ext}' for folder,ext in (('actions','csv'),('selection','json'))
    for pol in ('P_del','G_direct') for s in SEEDS)

def digest(p):
    with Path(p).open('rb') as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(4194304),b''):h.update(b)
        return h.hexdigest()

def checked(path, expected, role):
    if type(expected) is not str or digest(path)!=expected:
        raise ValueError(f'{role}: SHA mismatch')

def json_bytes(p,expected,role):
    raw=Path(p).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=expected:raise ValueError(f'{role}: SHA mismatch')
    return json.loads(raw)

def within(p,r,role):
    q=Path(p).resolve()
    if not q.is_relative_to(r.resolve()):raise ValueError(f'{role}: outside bound Wayformer root')
    return q

def expected_paths(a):
    f=Path(a.features); l=Path(a.labels)
    result={'reference':Path(a.reference),'stat_inference':Path(a.stat_inference),
            'delta_lock':Path(a.delta_lock),'features/MANIFEST.json':f/'MANIFEST.json','label/HEADER.json':l/'HEADER.json'}
    for key in KEYS[5:]:
        folder,name=key.split('/')
        result[key]=Path(a.actions_dir if folder=='actions' else a.selection_dir)/name
    return result

def setup(a):
    if 'CL162_REAL_LABEL_UNLOCK' in os.environ:
        raise PermissionError('CL162_REAL_LABEL_UNLOCK is set; explicit unlock only')
    if os.environ.get('CUDA_VISIBLE_DEVICES','') or a.tol!=1e-9:
        raise ValueError('CPU only and fixed tolerance')
    if Path(a.out).exists():raise FileExistsError(f'output exists: {a.out}')
    local=a.mode=='pc'
    if local:
        root=Path(a.fixture_root).resolve(strict=True)
        if root.parent!=BASE or not root.name.startswith('synthetic_b_'):
            raise ValueError('not a local B synthetic root')
        if (root/'CL1025_SYNTHETIC_ONLY').read_bytes()!=b'CL1025 synthetic fixture\n':
            raise ValueError('not a local B synthetic fixture')
        for key in ('config','code','features','labels','actions_dir','selection_dir','reference','stat_inference','delta_lock','out'):
            within(getattr(a,key),root,key)
    else:
        within(a.config,OUT,'config')
        for key,r in (('out',OUT),('code',RUNTIME),('features',FEATURES),('actions_dir',FORMAL/'fits/own_base/actions'),
                      ('selection_dir',FORMAL/'fits/own_base/selection'),('stat_inference',RUNTIME),('delta_lock',OUT)):
            within(getattr(a,key),r,key)
        if Path(a.features).resolve()!=FEATURES or Path(a.code).resolve()!=RUNTIME:
            raise ValueError('changed Wayformer feature/runtime root')
        if a.mode=='formal':
            if Path(a.reference).resolve()!=FORMAL/'fits/own_base/report_P7.json' or Path(a.labels).resolve()!=FORMAL/'labels':
                raise ValueError('changed formal own reference or label root')
        else:
            for key in ('labels','reference'):
                within(getattr(a,key),OUT,key)
    if a.mode!='formal' and any((a.unlock,a.authority,a.authority_sha,a.access_snapshot)):
        raise PermissionError('synthetic modes never accept real authority, unlock or access snapshot')
    conf=json_bytes(a.config,a.config_sha,'config')
    if conf['mode']!=a.mode or set(conf['files'])!=set(KEYS):
        raise ValueError('wrong configuration stage or input set')
    if conf['files']['delta_lock']!=DELTA_SHA or (not local and conf['files']['features/MANIFEST.json']!=FEATURE_SHA):
        raise ValueError('locked Wayformer Delta or feature manifest differs')
    # All paths and declared file identities checked before imports or payload opens.
    for role,path in expected_paths(a).items():
        if local:within(path,root,role)
        else:
            roots={'reference':FORMAL/'fits/own_base' if a.mode=='formal' else OUT,
                   'stat_inference':RUNTIME,'delta_lock':OUT,'features/MANIFEST.json':FEATURES,
                   'label/HEADER.json':FORMAL/'labels' if a.mode=='formal' else OUT}
            within(path,roots.get(role,FORMAL/'fits/own_base'),role)
        if role!='label/HEADER.json':checked(path,conf['files'][role],role)
    code=Path(a.code).resolve()
    files={p.relative_to(code).as_posix():p for sub in ('policy31','wfledger')
           for p in (code/sub).rglob('*.py') if p.is_file()}
    if (code/'score_store.py').is_file():files['score_store.py']=code/'score_store.py'
    if set(files)!=set(conf['code']):
        raise ValueError('bound runtime module inventory mismatch')
    for rel,p in files.items():checked(within(p,code,'runtime'),conf['code'][rel],rel)
    # Authorize before even inspecting a real header.
    authority=None
    if a.mode=='formal':
        if not all((a.authority,a.authority_sha,a.access_snapshot,a.unlock)):
            raise PermissionError('D2-B needs new, explicit owner authority and reservation')
        for p in (a.authority,a.access_snapshot,a.unlock):within(p,OUT,'authority input')
        authority=json_bytes(a.authority,a.authority_sha,'authority')
        if not (authority.get('stage')=='wayformer_d2_b' and authority.get('approved') is True and
                authority.get('config_sha256')==a.config_sha and authority.get('label_header_sha256')==conf['files']['label/HEADER.json']):
            raise PermissionError('owner authority identity or stage mismatch')
        checked(a.access_snapshot,authority['access_snapshot_sha256'],'access snapshot')
        checked(a.unlock,authority['unlock_sha256'],'explicit unlock')
        res=authority['reservation']
        n,off=res['byte_count'],res['byte_offset']
        if type(n) is not int or type(off) is not int or not (0<n<=65536 and off>=0):
            raise ValueError('invalid access reservation range')
        with Path(a.access_snapshot).open('rb') as f:
            f.seek(off); b=f.read(n)
        if len(b)!=n or hashlib.sha256(b).hexdigest()!=res['record_sha256']:
            raise PermissionError('pre-open reservation differs')
    hd=json_bytes(Path(a.labels)/'HEADER.json',conf['files']['label/HEADER.json'],'label header')
    manifest=json.loads((Path(a.features)/'MANIFEST.json').read_bytes())
    if (hd.get('format')!='cl162-label-table-v1' or
        hd.get('binding')!={k:manifest[k]['sha256'] for k in ('index_oi.npy','eval_windows.csv','windows_index.csv','x_oi.npy','x_o.npy')}):
        raise ValueError('label header feature or format mismatch')
    if a.mode=='formal':
        if hd.get('synthetic') is not False or hd.get('real_marker')!='CL173-REAL-DEV-LABELS-FROM-SCORING-OUTPUTS':
            raise PermissionError('not the expected formal table type')
        u=json_bytes(a.unlock,authority['unlock_sha256'],'explicit unlock')
        verify_unlock(u,conf['files']['label/HEADER.json'],hd)
    elif hd.get('synthetic') is not True or hd.get('synthetic_marker')!='CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER':
        raise PermissionError('synthetic mode refuses this header')
    lock=json_bytes(a.delta_lock,DELTA_SHA,'Delta lock')
    delta=lock['delta_wf_mm']
    if type(delta) not in (int,float) or not math.isfinite(delta) or delta!=2.4881979157507845:
        raise ValueError('invalid Wayformer Delta')
    a.unlock=a.unlock or ''
    return delta,DELTA_SHA,conf

def verify_unlock(u,sha,header):
    if (u.get('format')!='cl162-real-label-unlock-v1' or u.get('accept_real_labels') is not True or
        u.get('label_header_sha256')!=sha):
        raise PermissionError('explicit unlock names another table or is not approved')
    sl=header.get('slices',[])
    if [x.get('system') for x in sl]!=list(SEEDS) or u.get('slice_header_sha256')!=[x.get('header_sha256') for x in sl]:
        raise PermissionError('explicit unlock slice binding mismatch')

def check_loaded(conf, shas):
    for n in MODULES:
        rel=n.replace('.','/')+'.py'
        if shas[n]!=conf['code'][rel]:raise ValueError('loaded module SHA mismatch '+n)

def mark_preopen(a, stage):
    with (Path(a.out)/'OPEN_BOUNDARY.json').open('x',encoding='utf8') as f:
        json.dump({'stage':stage,'mode':a.mode,'intent':'Table open requested; this record does not assert a payload was read.',
                   'config_sha256':a.config_sha},f)
