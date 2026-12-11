"""Test-only bootstrap, trace and fixture signing. Never imported by a production entry."""
import atexit
import hashlib
import json
import os
from pathlib import Path
import sys
import tarfile

HERE = Path(__file__).resolve().parents[1]
TASK = HERE.parent
sys.path.insert(0, str(TASK / 'amendment03_work/pythonlibs'))
sys.path.insert(0, str(HERE))


def tracing():
    dest = os.environ.get('CL286_TEST_TRACE')
    if not dest:
        return
    hits, edges, prior, hashes = {}, {}, {}, {}
    names = {'cl286_' + n + '.py' for n in ('controller','truth','roles','runtime','preflight','analysis','constructed')}
    def local(frame, event, arg):
        key = (frame.f_code.co_filename.replace('\\','/').rsplit('/',1)[-1], os.environ.get('CL286_CASE', 'new startup'))
        if key not in hashes:
            hashes[key] = hashlib.sha256(Path(frame.f_code.co_filename).read_bytes()).hexdigest()
        if event == 'line':
            hits.setdefault(key, set()).add(frame.f_lineno)
            if frame in prior:
                edges.setdefault(key, set()).add((prior[frame], frame.f_lineno))
            prior[frame] = frame.f_lineno
        elif event == 'return':
            prior.pop(frame, None)
        return local
    def calls(frame, event, arg):
        if event == 'call':
            name = frame.f_code.co_filename.replace('\\','/').rsplit('/',1)[-1]
            if name == 'model_adapter.py' and frame.f_code.co_name == 'forward':
                raise AssertionError('model forward forbidden in synthetic suite')
            if name in names:
                return local
    def finish():
        Path(dest).mkdir(parents=True, exist_ok=True)
        p = Path(dest) / (str(os.getpid()) + '.json')
        p.write_text(json.dumps([[f,c,sorted(v), sorted(edges.get((f,c),())),hashes[f,c]] for (f,c),v in hits.items()]), encoding='utf-8')
    atexit.register(finish)
    sys.settrace(calls)


def resign(auth, cfg, binding):
    from cl286_runtime import digest
    root = Path(auth[-1])
    def put(p, obj):
        p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    put(root/'config.json', cfg)
    put(root/'manifest.json', {p.relative_to(root).as_posix():digest(p) for p in sorted(root.rglob('*'))
                             if p.is_file() and p.name != 'manifest.json' and '__pycache__' not in p.parts})
    tar = root.parent/'amendment03_deploy.tar'
    with tarfile.open(tar,'w') as out:
        for p in sorted(root.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                out.add(p,arcname=p.relative_to(root))
    Path(auth[0]).write_text('Synthetic fixture\n```json\n'+json.dumps(dict(manifest_sha256=digest(root/'manifest.json'),
                            package_sha256=digest(tar),signed_at='test timestamp only'))+'\n```\n', encoding='utf-8')
    binding['freeze_sha256'] = digest(auth[0])
    put(Path(auth[2]),binding)
    return (auth[0],digest(auth[0]),auth[2],digest(auth[2]),str(root))


def protect_real_data():
    protected = os.path.normcase(os.path.abspath(TASK.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'))
    def audit(event,args):
        if event == 'open' and isinstance(args[0], (str,bytes)):
            p=Path(os.fsdecode(args[0]))
            if p.suffix.lower() in ('.h5','.hdf5') and p.name != 'synthetic_handle.h5':
                raise AssertionError('test attempted non-toy HDF5 open')
            if os.path.normcase(os.path.abspath(p)) == protected:
                raise AssertionError('test attempted authoritative journal access')
            if args[2] & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC) and '/cl286_noise_controls_data/' in p.as_posix():
                raise AssertionError('test attempted sealed-data write')
    sys.addaudithook(audit)

tracing()
protect_real_data()
