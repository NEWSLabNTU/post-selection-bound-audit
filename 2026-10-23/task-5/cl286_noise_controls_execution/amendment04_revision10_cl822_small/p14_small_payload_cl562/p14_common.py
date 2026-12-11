"""P14 draft shared identity, approval and I/O boundary. Never auto-authorizes a run."""
from pathlib import Path
import datetime,hashlib,json,os,sys
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):return json.loads(Path(path).read_bytes())
def write_new(path,value):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
def bundle_root():return Path(os.environ['CL286_P14_BUNDLE']).resolve()
def approval(starting=False):
    root=bundle_root();a=load(root/'APPROVAL.json');plan=load(root/'PLAN.json')
    if digest(root/'APPROVAL.json')!=os.environ['CL286_P14_APPROVAL_SHA']:raise ValueError('approval identity differs')
    if a.get('approved') is not True or a.get('small_fixture_during_cl308_authorized') is not True:raise ValueError('P14 not approved')
    if not isinstance(a.get('training_watch'),dict) or not all(a['training_watch'].get(k) for k in ('path','end_record')):raise ValueError('current training monitor binding must be provided by launch approval')
    if a.get('ruling_sha256')!='48879369fe92b1c9e1f286ffae4d555a521fd85f97702205554b4c911e537a0b':raise ValueError('CL562 authority differs')
    if plan['cases']!=['F1','F2']:raise ValueError('only small F cases authorized')
    if a['training_watch']!=load(root/'production_config.json')['training_watch']:raise ValueError('original training binding differs')
    if a['payload_manifest_sha256']!=digest(root/'PAYLOAD_MANIFEST.json'):raise ValueError('approved scripts differ')
    now=datetime.datetime.now(datetime.timezone.utc)
    if starting and not datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc']):raise ValueError('outside approved time window for new work')
    if str(root)!=plan['remote_root']:raise ValueError('unapproved root')
    for rel,sha in load(root/'PAYLOAD_MANIFEST.json').items():
        if digest(root/rel)!=sha:raise ValueError('draft payload changed: '+rel)
    return a,plan
def install_io_guard(write_root):
    write_root=Path(write_root).resolve();flags=os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND
    def guard(event,args):
        if event=='open' and args and isinstance(args[0],(str,bytes)):
            p=Path(os.fsdecode(args[0]));reason=None
            if p==Path(os.devnull) or p==Path('/proc/self/clear_refs'):return
            if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':reason='real HDF5 or formal journal forbidden on server'
            elif p.resolve().is_relative_to(Path('/home/thsxw/cl131/cl286_noise_controls_data')):reason='real prediction root forbidden for small bundle'
            elif args[2]&flags and not p.resolve().is_relative_to(write_root):reason='write outside own synthetic root'
            if reason:
                print('P14_DENIED '+json.dumps(dict(path=str(p),reason=reason)),file=sys.stderr,flush=True)
                raise RuntimeError(reason+': '+str(p))
    sys.addaudithook(guard)
def enforce_resources(cfg):
    import shutil
    for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
        if os.environ.get(k)!='1':raise ValueError('thread limit differs: '+k)
    if os.getpriority(os.PRIO_PROCESS,0)<19:raise ValueError('nice 19 required')
    if cfg['free_bytes']!=1000000000000 or cfg['desktop']['free_bytes']!=80000000000:raise ValueError('capacity lines changed')
    if cfg['training_watch'].get('max_epoch_seconds')!=1800 or cfg['training_watch'].get('interval_seconds')!=5:raise ValueError('training rule changed')
    available=shutil.disk_usage(bundle_root()).free
    print('P14_CAPACITY '+json.dumps(dict(observed_free_bytes=available,expected_minimum_bytes=cfg['free_bytes'])),flush=True)
    if available<cfg['free_bytes']:raise ValueError('capacity below 1 TB; observed='+str(available))
    for path,expected in cfg['dependencies'].items():
        if digest(path)!=expected:raise ValueError('bound dependency changed: '+path)
