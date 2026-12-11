"""Immutable NAS history locator. No alternate input source or production writes."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

PREP=Path('/tmp3/thsxw_wf/cl807/s07_production_prep_r2')
MOUNT=Path('/home/thsxw/labdrive_home')
SOURCE=Path('/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive')
INDEX_SHA='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'

def verified(path,expected):
    raw=Path(path).read_bytes()
    if sha256(raw).hexdigest()!=expected:raise ValueError('NAS control file digest differs: '+str(path))
    return json.loads(raw)

def available(doc):
    expected=[str(MOUNT),'thsxw@140.112.28.100:/home','fuse.sshfs']
    observed=subprocess.check_output(['findmnt','-T',str(MOUNT),'-o','TARGET,SOURCE,FSTYPE','-n'],text=True).split()
    if observed!=expected or doc['mount']!=dict(zip(('target','source','fstype'),expected)):
        raise ValueError('bound NAS mount unavailable or changed; no local fallback')
    cache=Path(doc['cache_path'])
    if cache!=MOUNT/'wayformer_cl807'/('history_'+INDEX_SHA) or cache.resolve()!=cache or not cache.is_dir():
        raise ValueError('bound NAS cache unavailable or redirects; no local fallback')
    return cache

def member(doc,name):
    cache=available(doc)
    if Path(name).name!=name:raise ValueError('NAS input member escapes cache')
    path=cache/name
    if path.resolve()!=path or not path.is_file():raise ValueError('NAS input member unavailable or redirects')
    return path

def load_binding(spec):
    path=Path(spec['binding_path'])
    if path.parent!=PREP:raise ValueError('NAS binding outside preparation directory')
    doc=verified(path,spec['binding_sha256'])
    if doc['schema']!='cl807-nas-input-v1' or doc['seed']!=20261007 or doc['fallback'] is not False:
        raise ValueError('NAS binding identity differs')
    if doc['source_cache_path']!=str(SOURCE) or doc['index_sha256']!=INDEX_SHA:
        raise ValueError('NAS content identity differs from accepted source')
    receipt_path=Path(doc['copy_receipt_path'])
    if receipt_path.parent!=PREP:raise ValueError('NAS copy receipt outside preparation directory')
    receipt=verified(receipt_path,doc['copy_receipt_sha256'])
    if (receipt['schema'],receipt['source'],receipt['cache_path'],receipt['mount'],receipt['index_sha256'],receipt['windows'])!=(
            'cl807-nas-copy-v1',str(SOURCE),doc['cache_path'],doc['mount'],INDEX_SHA,2915):
        raise ValueError('NAS copy receipt identity differs')
    files=receipt['files']
    if len(files)!=2916 or len({r['name'] for r in files})!=2916 or sum(r['bytes'] for r in files)!=receipt['total_bytes']:
        raise ValueError('NAS copy inventory differs')
    available(doc)
    return doc,receipt

def initialize(run,args,base,doc,receipt):
    # Same source-WAVE, bundle, checkpoint, ledger and numerical identities as base.Run.
    run.args=args
    run.root=base.require_remote_root(args.work)
    run.manifest=base.json_verified(run.root/'WAVE.json',args.wave_sha)
    wave=run.manifest
    base.need(wave['seed']==base.SEED and wave['scope']=='rehearsal','completed source identity differs')
    base.need((wave['dispatch_sha256'],wave['volume_sha256'])==(base.DISPATCH_SHA,base.VOLUME_SHA),'release bytes differ')
    base.verified_bundle(run.root/'BUNDLE_SHA256.txt',wave['code_manifest_sha256'])
    base.need(base.file_sha(base.PLAN/'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json')==base.BINDINGS_SHA,
              'model binding file changed')
    base.need(wave['cache']==dict(path=doc['source_cache_path'],sha256=doc['index_sha256']),
              'original WAVE content identity differs from NAS binding')
    run.nas_input=doc
    run.cache_path=available(doc)
    run.cache_sha=doc['index_sha256']
    member(doc,'INDEX.json')
    run.cache=base.load_cache_index(run.cache_path,run.cache_sha)
    accepted={r['window_id']+'.npz':r['shard_sha256'] for r in run.cache['windows']}
    accepted['INDEX.json']=run.cache_sha
    base.need(accepted=={r['name']:r['sha256'] for r in receipt['files']},'NAS inventory and accepted index differ')
    run.wids=base.window_ordinals(run.cache['windows'])
    base.need(len(run.wids)==2915,'registered full window count differs')
    run.rows={row['window_id']:row for row in run.cache['windows']}
    formal=wave['formal']
    run.ledger=base.Ledger(formal['path'],formal['sha256'])
    run.meta={row['window_id']:row for row in run.ledger.windows}
    base.need(run.meta.keys()==run.rows.keys(),'formal ledger window set differs from history cache')
    base.need((run.ledger.header['model']['checkpoint_sha256'],run.ledger.header['model']['epoch'],
              run.ledger.header['store'],run.ledger.header['batch_size'],run.ledger.header['code_sha256'],
              run.ledger.header['cache_sha256'])==(
              wave['checkpoint']['sha256'],150,'full',128,base.code_sha256(),run.cache_sha),
              'the actual formal model, packing, code or cache identity differs')
    run.selected=list(wave['windows'])
    base.need(len(set(run.selected))==len(run.selected) and set(run.selected)<=run.rows.keys(),'rehearsal named windows differ')
    run.all_sha=base.digest(base.canonical(list(run.wids)))
    run.rehearsal_sha=base.digest(base.canonical(run.selected))
    run.binding=dict(seed=base.SEED,checkpoint_sha256=wave['checkpoint']['sha256'],formal_sha256=formal['sha256'],
        cache_sha256=run.cache_sha,code_sha256=wave['code_manifest_sha256'],input_window_set_sha256=run.all_sha)
    run.records=run.root/'records'
    base.need(run.records.is_dir(),'completed source receipts unavailable')

def window(run,wid,base):
    member(run.nas_input,wid+'.npz')
    # The original reader decodes exactly the bytes it hashes and checks history_sha256.
    return base.load_window(run.cache_path,run.rows[wid])

def plan_reads(run):
    rows=[]
    for wid in run.selected:
        value=run.window(wid)
        rows.append(dict(window_id=wid,path=str(run.cache_path/(wid+'.npz')),
            history_sha256=value.history_sha256,candidates=len(value.candidate_ids)))
    return rows
