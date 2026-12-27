"""PC custody for the S6 whole-row extraction of DenseTNT-CL1330-T1-a01, s6row-r1 (research 11, 2026-12-23).  Import is
inert; no command line.  The route of the supplementary joint reading of 2026-12-22 (receive_join_r2.py b5adf815...,
called once as ssh_log #10587, accepted): same ssh command and 160 s limit, owner-only ACL (owner_only.py 25a74dce),
an exclusive new event folder as the one-time lock, the numbered ssh_log record and index line, response checks, the
accepted bytes put into the owner-only event folder.
Changed: the program (rowx.py) and its validator (validate_row.py), the authorization (SUPP02 ed9732bc... section 3 and
its record ORDER_S6ROW_20261223.md), the event folder (dense_s6row/DenseTNT-CL1330-T1-a01-s6row-r1), the response
prefix (ROW), the accepted file name (rowx.json), the hold fields (rowx.holds()); no file goes with the request."""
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
EVENT = HERE / 'DenseTNT-CL1330-T1-a01-s6row-r1'
HOST = '10.4.42.241'
SUPP02 = 'ed9732bc630c5750aa820529fa13021642e0ce487d8b9f826e3c8bcecf93c005'
ORDER = '7e496cc163df3c9dd0233af657e6eced41b5fd2cb40bc7df401e952fa3ee2c02'
CODE = '7ed0bdde6ed452889f6e54962286c2e206bb006e260656407d27e8a3be78d29b'
CHECK = 'df5769adbf53dc6a5f0f0f37d1d9e150178c553647f81ce64d38e92591ffcbc2'
ACL = '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
EXIT_LOG = '8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e'
SSH_LOG = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
FLAGS = frozenset(('owner_order', 'synthetic_walk', 'source_accepted', 'unused', 'no_inflight', 'no_gpu', 'precheck'))
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")


def require(b):
    if not b:
        raise RuntimeError('HOLD')


def checked(path, pin):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == pin)
    return raw


def load(path, key, digest):
    require(key not in sys.modules)
    src = checked(path, digest)
    spec = importlib.util.spec_from_file_location(key, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[key] = module
    exec(compile(src, str(path), 'exec'), module.__dict__)
    return module


def render(f, source):
    require(f.sha(source) == CODE)
    bind = f.sha(f.canon([f.ID, SUPP02, ORDER, CODE, CHECK, f.RESULT_SHA, f.RECORD_SHA]))
    head = (b"set -eu\numask 077\nulimit -c 0\n"
            b"export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1\n"
            b"nice -n 19 " + f.PY.encode('ascii') + b" -IB - <<'PY'\n")
    script = head + source + b"\nraise SystemExit(run(" + repr(bind).encode('ascii') + b"))\nPY\n"
    text = script.decode('ascii')
    require(not DENY.search(text) and not RM.search(text))
    return script, bind


def verify(f, validator, so, bind):
    require(so.startswith(b'ROW ') and so.endswith(b'\n') and len(so) <= 262150)
    raw = so[4:-1]
    r = f.parse(raw, 'response')
    require(f.canon(r) == raw and set(r) == {'extraction', 'attempt', 'binding', 'groups'} and
            r['extraction'] == f.ID and r['attempt'] == f.ATTEMPT and r['binding'] == bind)
    require(validator.accepted(r['groups']) is True)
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


def custody(f, validator, acl, data, bind):
    # One fixed, private new directory is itself the non-reclaimable lock.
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
        p = subprocess.run(cmd, input=data, capture_output=True, timeout=160)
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
    raw = verify(f, validator, so, bind)
    put(acl, EVENT / 'rowx.json', raw)
    for folder in (EVENT, d):
        acl.private(folder, True)
    return dict(meta, accepted=f.sha(raw), bytes=len(raw), binding=bind)


def prepare():
    """Load and check everything; render the request in RAM. Returns (f, validator, acl, data, bind)."""
    require(Path.cwd() == T == Path(r'D:\Codex\2026-10-23\task-5') and HERE == T / 'cl1329_keyan11/dense_s6row'
            and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    checked(T / 'cl1338_ndp_t1_prep/SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md', SUPP02)
    checked(HERE / 'ORDER_S6ROW_20261223.md', ORDER)
    checked(ORIG / 'exit_log.py', EXIT_LOG)
    checked(LOG.parent / 'ssh_log.py', SSH_LOG)
    acl = load(ORIG / 'owner_only.py', 'rowx_acl', ACL)
    acl.identity()
    f = load(HERE / 'rowx.py', 'rowx', CODE)
    validator = load(HERE / 'validate_row.py', 'rowx_validate', CHECK)
    data, bind = render(f, checked(HERE / 'rowx.py', CODE))
    return f, validator, acl, data, bind


def offline():
    """Render in RAM only. Administrative digests only; writes nothing."""
    try:
        f, _, _, data, bind = prepare()
        require(not os.path.lexists(EVENT))
        return dict(request_sha256=f.sha(data), bytes=len(data), binding=bind)
    except Exception:
        return {'hold': 'offline'}


def receive_once(*, request_sha256, preconditions):
    """Caller supplies the request digest of its own offline render and the truthfully checked preconditions."""
    try:
        require(type(preconditions) is dict and set(preconditions) == FLAGS and
                all(v is True for v in preconditions.values()))
        f, validator, acl, data, bind = prepare()
        require(f.sha(data) == request_sha256)
        require(not os.path.lexists(EVENT))
        return custody(f, validator, acl, data, bind)
    except Exception:
        return {'hold': 'custody'}
