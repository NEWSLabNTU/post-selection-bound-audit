"""PC custody for the pooled candidate-range bands, one call per model (research 11, 2026-12-23).  Import is inert; no
command line.  The route of the S6 whole-row extraction (receive_row.py 7ff4738d..., called once as ssh_log #11237, accepted): ssh command,
owner-only ACL (owner_only.py 25a74dce), an exclusive new event folder per model as its one-time lock, the numbered
ssh_log record and index line, response checks, the accepted bytes put into the owner-only event folder.
Changed: the program (bandcore.py followed by one model part), its validator (validate_band.py), the authorization
(DISPATCH_POOLED_BANDS_WOMD_20261223.md aed372f9..., forwarded by the owner with the words saved in
ORDER_OWNER_SUPP02_POOLED_20261223.md), the event folders (dense_bands/<model>-bandx-r1), the response prefix (BAND),
the accepted file name (bandx.json), the time limit (1800 s: three seeds of stored per-window numbers, DenseTNT about
1.77 GB of private rows), the hold fields (holds() of the rendered program).  No file goes with the request."""
from pathlib import Path
import datetime
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
T = HERE.parents[1]
ORIG = T / 'cl1330_keyan10/t1/exit_custody'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
HOST = '10.4.42.241'
DISPATCH = 'aed372f978e85504c66b20c2fc1ad3a9bdd99e5ef0b9199a290141b24abcd9b5'
ORDER = '6635fed64c352e47b28beda35f2307e07f6045640789e714748e5592da34b991'
CORE = '5c316508715ec1f8f0080baf590264570ccc74a7c0f066e05c3c92dc1fc4defd'
CHECK = '281f997ce4a8278a12fd6c82d930c364d9e96aff9ac54a1dac8cd49e1852366d'
PARTS = {'dt': ('band_dt.py', 'afe4cbc36b6b821cd4059fb5efef45af829133dd61e098de774fe5e0a7262329', 'DenseTNT'),
         'ab': ('band_ab.py', '1b016db332682df2b9012b15fc965007fd2de1d7e1ca55fe949a32fc78dce3fe', 'AutoBot'),
         'wf': ('band_wf.py', '244ff1e5af7fb0a18e588d655eb7b072dc8f2e4c584d56d49947fccb19bfff31', 'Wayformer')}
ACL = '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
EXIT_LOG = '8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e'
SSH_LOG = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
TIMEOUT = 1800
FLAGS = frozenset(('owner_order', 'synthetic_trials', 'unused', 'no_inflight', 'no_gpu', 'precheck'))
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")


def require(b):
    if not b:
        raise RuntimeError('HOLD')


def checked(path, pin):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == pin)
    return raw


def load_source(key, name, source):
    """The program as it will run: bandcore followed by the model part, as one module (no execution of run)."""
    require(key not in sys.modules)
    spec = importlib.util.spec_from_loader(key, loader=None)
    module = importlib.util.module_from_spec(spec)
    sys.modules[key] = module
    exec(compile(source, name, 'exec'), module.__dict__)
    return module


def load(path, key, digest):
    require(key not in sys.modules)
    src = checked(path, digest)
    spec = importlib.util.spec_from_file_location(key, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[key] = module
    exec(compile(src, str(path), 'exec'), module.__dict__)
    return module


def event(model):
    return HERE / ('%s-bandx-r1' % PARTS[model][2])


def render(f, model, source):
    bind = f.sha(f.canon([f.ID, DISPATCH, ORDER, CORE, PARTS[model][1], CHECK]))
    head = (b"set -eu\numask 077\nulimit -c 0\n"
            b"export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1\n"
            b"nice -n 19 " + f.PY.encode('ascii') + b" -IB - <<'PY'\n")
    script = head + source + b"\nraise SystemExit(run(" + repr(bind).encode('ascii') + b"))\nPY\n"
    text = script.decode('ascii')
    require(not DENY.search(text) and not RM.search(text) and text.count("\nPY\n") == 1)
    return script, bind


def verify(f, validator, model, so, bind):
    require(so.startswith(b'BAND ') and so.endswith(b'\n') and len(so) <= 262150)
    raw = so[5:-1]
    r = f.parse(raw, 'response')
    require(f.canon(r) == raw and set(r) == {'extraction', 'attempt', 'binding', 'groups'} and
            r['extraction'] == f.ID and r['attempt'] == f.ATTEMPT and r['binding'] == bind)
    require(validator.accepted(r['groups'], PARTS[model][2]) is True)
    return raw


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def put(acl, path, data):
    with path.open('xb') as fd:
        require(fd.write(data) == len(data))
        fd.flush()
        os.fsync(fd.fileno())
    acl.private(path, False)
    require(path.read_bytes() == data)


def custody(f, validator, acl, model, data, bind):
    # One fixed, private new directory per model is itself the non-reclaimable lock.
    EVENT = event(model)
    acl.identity()
    acl.hold(LOG)
    acl.existing(LOG / 'index.jsonl', False)
    require(not os.path.lexists(EVENT))
    acl.protect(EVENT, fresh=True)
    digest = f.sha(data)
    put(acl, EVENT / 'request.sh', data)
    put(acl, EVENT / 'sent', digest.encode('ascii'))
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / ('%04d_%s' % (n, HOST))
    acl.protect(d, fresh=True)
    put(acl, d / 'request.txt', data)
    for folder in (EVENT, d):
        acl.private(folder, True)
    cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
           '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@' + HOST, 'bash --noprofile --norc -s']
    meta = dict(n=n, host=HOST, start=now(), request_sha256=digest)
    try:
        p = subprocess.run(cmd, input=data, capture_output=True, timeout=TIMEOUT)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = 'timeout', e.stdout or b'', e.stderr or b''
    except OSError:
        rc, so, se = 'unknown', b'', b''
    meta.update(end=now(), rc=rc, stdout_sha256=f.sha(so), stderr_sha256=f.sha(se))
    put(acl, d / 'stdout.txt', so)
    put(acl, d / 'stderr.txt', se)
    put(acl, d / 'meta.json', json.dumps(meta, indent=1).encode())
    with (LOG / 'index.jsonl').open('a', encoding='utf8') as log:
        log.write(json.dumps(meta) + '\n')
        log.flush()
        os.fsync(log.fileno())
    if rc == 1 and not se and so.startswith(b'HOLD '):
        field = so[5:-1].decode('ascii')
        require(so.endswith(b'\n') and field in f.holds())
        return dict(meta, hold=field)
    require(rc == 0 and not se)
    raw = verify(f, validator, model, so, bind)
    put(acl, EVENT / 'bandx.json', raw)
    for folder in (EVENT, d):
        acl.private(folder, True)
    return dict(meta, accepted=f.sha(raw), bytes=len(raw), binding=bind)


def prepare(model):
    """Load and check everything; render the request in RAM. Returns (f, validator, acl, data, bind)."""
    require(model in PARTS)
    require(Path.cwd() == T == Path(r'D:\Codex\2026-10-23\task-5') and HERE == T / 'cl1329_keyan11/dense_bands'
            and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    checked(T / 'cl1342_pooled_bands_womd/DISPATCH_POOLED_BANDS_WOMD_20261223.md', DISPATCH)
    checked(T / 'cl1329_keyan11/ORDER_OWNER_SUPP02_POOLED_20261223.md', ORDER)
    checked(ORIG / 'exit_log.py', EXIT_LOG)
    checked(LOG.parent / 'ssh_log.py', SSH_LOG)
    acl = load(ORIG / 'owner_only.py', 'bandx_acl', ACL)
    acl.identity()
    name, pin, _ = PARTS[model]
    source = checked(HERE / 'bandcore.py', CORE) + b'\n\n' + checked(HERE / name, pin)
    f = load_source('bandx_' + model, 'bandcore.py+' + name, source)
    require(f.MODEL == PARTS[model][2])
    validator = load(HERE / 'validate_band.py', 'bandx_validate', CHECK)
    data, bind = render(f, model, source)
    return f, validator, acl, data, bind


def offline(model):
    """Render in RAM only. Administrative digests only; writes nothing."""
    try:
        f, _, _, data, bind = prepare(model)
        require(not os.path.lexists(event(model)))
        return dict(model=model, request_sha256=f.sha(data), bytes=len(data), binding=bind)
    except Exception:
        return {'hold': 'offline'}


def receive_once(*, model, request_sha256, preconditions):
    """Caller supplies the model key, the request digest of its own offline render and the checked preconditions."""
    try:
        require(type(preconditions) is dict and set(preconditions) == FLAGS and
                all(v is True for v in preconditions.values()))
        f, validator, acl, data, bind = prepare(model)
        require(f.sha(data) == request_sha256)
        require(not os.path.lexists(event(model)))
        return custody(f, validator, acl, model, data, bind)
    except Exception:
        return {'hold': 'custody'}
