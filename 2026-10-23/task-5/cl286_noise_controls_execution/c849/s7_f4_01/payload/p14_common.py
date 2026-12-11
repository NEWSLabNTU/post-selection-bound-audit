"""S6 case authority, authenticating only members below the new synthetic root."""
import datetime
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

CASES = ('F4a', 'F4b', 'F4c', 'F4d', 'F4e', 'F4old', 'F4main')
AUTHORITY = '5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e'
GOVERNING='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'
REMOTE = Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
REFERENCE = REMOTE.parent/'cl558_p2_01'

def bundle_root():
    if os.environ['CL286_P14_BUNDLE'] != str(REMOTE) or REMOTE.resolve() != REMOTE:
        raise ValueError('unexpected synthetic bundle')
    return REMOTE

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load(path):
    return json.loads(Path(path).read_bytes())

def write_new(path, value):
    path = Path(path)
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('x', encoding='utf-8') as out:
        json.dump(value, out, ensure_ascii=False, sort_keys=True, indent=2)
        out.write('\n')

def install_io_guard(write_root):
    root = Path(write_root).resolve()
    if not root.is_relative_to(REMOTE):
        raise ValueError('guard must cover a new synthetic path')
    flags = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
    def audit(event, args):
        if event != 'open' or not isinstance(args[0], (bytes,str,os.PathLike)):
            return
        path = Path(os.fsdecode(args[0])).resolve()
        if path == Path(os.devnull) or (os.fsdecode(args[0])=='/proc/self/clear_refs' and path==Path('/proc')/str(os.getpid())/'clear_refs'):
            return
        if (path.suffix.lower() in ('.h5', '.hdf5') or path.name=='DEV_TRUTH_ACCESS_LOG.md'
                or 'cl149_seed2_usability_gate' in path.parts
                or 'cl286_noise_controls_data' in path.parts):
            raise PermissionError('denied protected path before open')
        if path.is_relative_to(Path('/home/thsxw/cl131')) and not (path.is_relative_to(REMOTE) or path.is_relative_to(REFERENCE)):
            raise PermissionError('open outside authorized synthetic CL131 roots')
        if args[2] & flags and not path.is_relative_to(root):
            raise PermissionError('write outside synthetic root: '+str(path))
    sys.addaudithook(audit)

def approval(starting=False):
    root = bundle_root()
    install_io_guard(root)
    a = load(root/'APPROVAL.json')
    plan = load(root/'PLAN.json')
    if digest(root/'APPROVAL.json') != os.environ['CL286_P14_APPROVAL_SHA']:
        raise ValueError('approval digest')
    if (a.get('approved') is not True or a.get('synthetic_f4_authorized') is not True
            or a['ruling_sha256'] != AUTHORITY or a['governing_sha256'] != GOVERNING or plan['cases'] != list(CASES)
            or plan['remote_root'] != str(root)
            or a['training_watch'] != load(root/'RESOURCE_CONFIG.json')['training_watch']
            or a['payload_manifest_sha256'] != digest(root/'PAYLOAD_MANIFEST.json')):
        raise ValueError('S6 authority, version, monitor or plan mismatch')
    now = datetime.datetime.now(datetime.timezone.utc)
    if starting and not datetime.datetime.fromisoformat(a['not_before_utc']) <= now < datetime.datetime.fromisoformat(a['expires_at_utc']):
        raise ValueError('outside approved time window')
    for name, expected in load(root/'PAYLOAD_MANIFEST.json').items():
        path = root/name
        if path.resolve() != path or not path.is_relative_to(root) or digest(path) != expected:
            raise ValueError('bundle member differs: '+name)
    return a,plan

def enforce_resources(cfg):
    if any(os.environ.get(k) != '1' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')):
        raise ValueError('thread limit differs')
    if os.getpriority(os.PRIO_PROCESS,0) != 19:
        raise ValueError('nice differs')
    if cfg['free_bytes'] != 10**12 or cfg['desktop']['free_bytes'] != 80*10**9:
        raise ValueError('capacity threshold differs')
    if (cfg['training_watch']['max_epoch_seconds'],cfg['training_watch']['interval_seconds']) != (1800,5):
        raise ValueError('training watch rules differ')
    for path in (bundle_root(), Path(cfg['paths']['data'])):
        free = shutil.disk_usage(path).free
        print('S6_REAL_CAPACITY '+json.dumps(dict(path=str(path),free=free,minimum=cfg['free_bytes'])),flush=True)
        if free < cfg['free_bytes']:
            raise ValueError('actual disk free below prerequisite')
    for filename, expected in cfg['dependencies'].items():
        path=Path(filename)
        if not path.is_relative_to(bundle_root()) or path.resolve()!=path or digest(path)!=expected:
            raise ValueError('synthetic dependency differs: '+filename)
