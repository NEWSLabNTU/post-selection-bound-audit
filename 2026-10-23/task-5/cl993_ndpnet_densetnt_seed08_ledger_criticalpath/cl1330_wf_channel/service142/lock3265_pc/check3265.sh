nvidia-smi --help >/dev/null || exit $?
set -euo pipefail
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=""
/home/thsxw/cl464/venv310/bin/python -IB - <<'WF142_IMPORT_ONLY'
# Source-only check. No installation, stage, credential, device query or exchange.
import fcntl, hashlib, importlib.util, json, os, pwd, resource, socket, stat, sys, types
from pathlib import Path

ROOT = Path('/tmp3/thsxw_wf/wf1206')
UID = 1000090
PINS = {'code/20261006.json': (20251, '6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe'), 'code/20261007.json': (20251, '0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c'), 'code/20261008.json': (20251, 'c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b'), 'code/attach142.py': (4970, '7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549'), 'code/census.py': (5596, '234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635'), 'code/channel30.py': (13864, '4b9b956f6ebc5313631515b3c19ef7305b3f6567ef20f871867c0ce0ab6b2a87'), 'code/control04.py': (11981, 'a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00'), 'code/controls_r5.py': (3945, '28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82'), 'code/endpoint142.py': (1665, '6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c'), 'code/forward142.py': (10205, 'e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88'), 'code/model.py': (4409, '1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7'), 'code/models.review.json': (2895, '002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c'), 'code/port30_142.py': (2294, '3faec580ab6496691a31374b6bdc52795ce50e1e616887c85a2dc87b2bcb2af5'), 'code/prechecks_r2.py': (7509, '0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e'), 'code/prior30.py': (4560, 'ba718851af19bcb148a6c0180ef2d00db0e0ae116cbce8b1825ea65ccbaa7d88'), 'code/production_ledger_r3.py': (5133, 'cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6'), 'code/production_ledger_r6.py': (2977, 'ce199539c6a878fa39735cd7f9a83eb405c010e10d061b72fa3b9d05d30bd11b'), 'code/r6_scope.py': (2864, 'f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7'), 'code/receive.py': (5720, 'e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54'), 'code/relay30.py': (7832, '93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e'), 'code/return_bridge.py': (2461, '1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee'), 'code/split.py': (11031, '7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3'), 'code/terminal08.json': (626, 'b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc'), 'code/wfledger/__init__.py': (71, '1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782'), 'code/wfledger/adapter.py': (6649, '21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a'), 'code/wfledger/history.py': (11826, '14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f'), 'code/wfledger/ledger.py': (5989, '8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a'), 'code/wfledger/preflight.py': (8083, 'bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2'), 'code/wfledger/storage.py': (2266, '3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65')}
LOAD = ('split', 'census', 'receive', 'relay30', 'channel30', 'prior30', 'attach142', 'port30_142', 'endpoint142')
DONE = 'a97d3fe131cf0917bcdec4486820f0efd8ff7db05c4642f4a9f2302386bc206f'
RESERVED = 'a60d982ad18fcbd53622f4f0eb62e3ee6779fe4d07a68ee2c5c6c00640fbcb7d'
DEP = '16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46'
ENDS = 'b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6'
DEP_SRC = r'''"""WF nuPlan 142 only. One fresh transfer process per authorized phase.

The custodian must authenticate this file, the complete role tree, environment
and permit, and own the lock and STOP path before calling. No stage or GO here.
Call enter142 OR bind then use the original ends13.enter142, never both.
Any exception terminates this process through the original STOP path.
"""
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import socket
import sys
import sysconfig

PY = Path('/home/thsxw/cl464/venv310/bin/python')
PY_SHA = '03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490'
ABI = 'cpython-310-aarch64-linux-gnu'
SYSTEM = Path('/usr/lib/python3/dist-packages')
PHASES = {'project': 'receive_history', 's20261006': 'send_s20261006',
          's20261007': 'send_s20261007', 's20261008': 'send_s20261008'}
# Exact system modules observed by #3264. The original environment remains
# responsible for all numerical imports and its separate inventory checks.
PINS = {
    '_cffi_backend': ('_cffi_backend.cpython-310-aarch64-linux-gnu.so', '4f7901b3814da9d326403051bbfc78bd92531f177703a6e013abe38e7fd289e7'),
    'cryptography': ('cryptography/__init__.py', 'a99f7ff7ac49f1abbe00a91d9362aaeb444a37bcc66a29bff1863fac0cb7fd06'),
    'cryptography.hazmat.backends.openssl.backend': ('cryptography/hazmat/backends/openssl/backend.py', '63ade458f2e4a53e0e6b24b85df6aaa6e4bf305f982e8eb124da83a1936ae74a'),
    'cryptography.hazmat.bindings.openssl.binding': ('cryptography/hazmat/bindings/openssl/binding.py', '75ebc91225f159a0c11524741cddb99c94b2114b734ae0c2b42c7676f9f07ce4'),
    'cryptography.hazmat.primitives.asymmetric.x25519': ('cryptography/hazmat/primitives/asymmetric/x25519.py', 'fa76da1a5813d6cb9f3bd21cfaeaf0283aa5f036b453718bea164920ca878157'),
    'cryptography.hazmat.primitives.asymmetric.ed25519': ('cryptography/hazmat/primitives/asymmetric/ed25519.py', '438d9fd42a6796df544d27e1dbd4fcc5c74482235a896af65a2737b0bfde2679'),
    'cryptography.hazmat.primitives.serialization': ('cryptography/hazmat/primitives/serialization/__init__.py', '4402c4b6117bc118e53324ef4aad3d5e62907b2ef8b6c49d0c20ac0da0fac905'),
    'cryptography.hazmat.primitives.kdf.hkdf': ('cryptography/hazmat/primitives/kdf/hkdf.py', '76847bd308ce700e7a87186142d57633e7a46a38e3af98684f917c28cc6865da'),
    'cryptography.hazmat.primitives.hashes': ('cryptography/hazmat/primitives/hashes.py', '70b34970a2ac23c13a66110d2a4a69b09ffc4ba5bdef2d2d1f35daf8004186d6'),
    'cryptography.hazmat.primitives.ciphers.aead': ('cryptography/hazmat/primitives/ciphers/aead.py', '78acd51f699ffb968549a04e1bd26724001ded70677fdc38047d94bb6653d35c'),
    'cryptography.hazmat.bindings._openssl': ('cryptography/hazmat/bindings/_openssl.abi3.so', 'fc7b5b1a1b5f20bcf73a8d97256927bcad1407d7f171f3d8873e2f9c6897e782'),
}


def _require(ok):
    if not ok:
        raise RuntimeError('WF 142 transfer dependency hold')


def _file(path, digest):
    _require(path.resolve(strict=True) == path and path.is_file())
    _require(hashlib.sha256(path.read_bytes()).hexdigest() == digest)


def _load(name):
    path = SYSTEM / PINS[name][0]
    spec = importlib.util.spec_from_file_location(name, path)
    _require(spec is not None and spec.loader is not None and name not in sys.modules)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    _require(sys.modules[name] is module)


def bind():
    _require(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    _require(sys.implementation.name == 'cpython' and sys.version_info[:3] == (3, 10, 12))
    _require(sysconfig.get_config_var('SOABI') == ABI and socket.gethostname() == 'arm-a100')
    _require(Path(sys.executable) == PY and Path(sys.prefix) == PY.parent.parent)
    _require(os.environ.get('CUDA_VISIBLE_DEVICES') == '')
    _file(PY.resolve(strict=True), PY_SHA)
    _file(Path('/proc/self/exe').resolve(strict=True), PY_SHA)
    _require(not any(n.split('.')[0] in ('cryptography', '_cffi_backend', 'channel30',
                                         'endpoint142', 'port30_142') for n in sys.modules))
    before = tuple(sys.path)
    _require(str(SYSTEM) not in before)
    for rel, digest in PINS.values():
        _file(SYSTEM / rel, digest)
    _load('_cffi_backend')
    _load('cryptography')
    for name, (rel, digest) in PINS.items():
        module = importlib.import_module(name)
        path = SYSTEM / rel
        _require(Path(module.__file__) == path and Path(module.__spec__.origin) == path)
        _file(path, digest)
    _require(sys.modules['_cffi_backend'].__version__ == '1.15.0')
    _require(sys.modules['cryptography'].__version__ == '3.4.8')
    backend = sys.modules['cryptography.hazmat.backends.openssl.backend'].backend
    _require(backend.openssl_version_text() == 'OpenSSL 3.0.2 15 Mar 2022')
    _require(tuple(sys.path) == before)
    return True


def enter142(service, ctx, prior, spec):
    stage = spec['stage']
    permit = ctx.permit
    _require(stage in PHASES and permit['phase'] == PHASES[stage])
    _require(type(permit['attempt']) is int and permit['attempt'] == 1)
    _require(permit['truth_join'] is False)
    bind()
    # Existing authenticated module paths only. No new Offer until prepare.
    import ends13
    import endpoint142
    return ends13.enter142(endpoint142, service, ctx, prior, spec)
'''.encode('ascii')
ENDS_SRC = r'''"""Offline source for original verified service processes, never imported on relay.
Bootstrap owns module/host/permit authentication and durable attempt locks.
Call with an exclusive process-bound order. No constructors for services,
jobs, descriptors or credentials here. Never put ctx, prior or ACK on the PC.
"""
from hashlib import sha256
import json


def need(ok):
    if not ok:
        raise ValueError('WF transfer hold')


def enter241(bootstrap241,phase,service,spec):
    # The original 241 operator authenticates the offer, retains station in
    # process, and supplies its grant only once after both peers approve GO.
    station=bootstrap241.station(service,spec)
    need(service.publish_public_once(station.public) is True)
    phase.exchange_from_verified_bootstrap(station)  # exits 0 or 2
    raise RuntimeError('241 exit unknown')


def enter142(endpoint142,service,ctx,prior,spec):
    # Inside the issuer's existing authorization and STOP scope. Transfer
    # descriptors belong exclusively to this phase. No second exchange.
    r=endpoint142.channel30.r
    s=r.validate(spec)
    stage=s['stage']
    local=endpoint142.prepare(ctx,stage,pair=s['pair'],files=s['files'],expires_ns=s['expires_ns'])
    need(local.host==142 and r.wire(local.spec)==r.wire(s))
    need(service.publish_public_once(dict(local.public)) is True)
    g=service.verified_transfer_for_this_process()
    need(g.phase==ctx.permit['phase'] and g.inventory==s['inventory_sha256'])
    need(r.pair_sha(s,g.peer_public,local.public)==g.pair_sha256)
    need(g.permit==g.permit_pins['142']!=g.permit_pins['241'] and g.rx is not g.tx)
    if stage=='project':
        need(g.prior_pins is None)
    else:
        need(type(g.forward_exit) is int and g.forward_exit==0 and g.no_stop is True)
        need(g.forward_done_sha256==g.prior_pins['done']==ctx.permit['prior'][stage])
    saved=[]
    def persist(receipt):
        need(not saved and receipt['session']==g.pair_sha256 and receipt['stage']==stage)
        need(receipt['link']==s['link'] and receipt['files']==s['files'])
        need(sum(receipt['wire_bytes'])<=r.bound(s))
        raw=r.wire(receipt)
        need(service.persist_closure_and_readback(stage,raw)==raw)
        saved.append(raw)
        return True
    ack=endpoint142.complete(ctx,prior,local,public241=g.peer_public,
        approved_pair_sha=g.pair_sha256,rx=g.rx,tx=g.tx,
        authenticated_rows=g.authenticated_rows,project_pin=g.project_pin,
        inventory_sha=g.inventory,permit_sha=g.permit,permit_pins=g.permit_pins,
        persist=persist,prior_pins=g.prior_pins)
    raw,=saved
    closure=json.loads(raw)
    need(closure['ack_sha256']==sha256(endpoint142.channel30.rx.encode(ack)).hexdigest())
    # Link the already sealed closure to the ACK, never rewrite the closure.
    need(service.commit_private(stage,ack,closure) is True)
    return ack  # local only, original phase still owes done, true exit and readback
'''.encode('ascii')
STEP = 'host'


def need(ok):
    if not ok:
        raise ValueError('hold')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def regular(p):
    need(p.resolve(strict=True) == p)
    f = os.fdopen(os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb')
    st = os.fstat(f.fileno())
    need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_uid == UID)
    need(st.st_dev == 2080 and stat.S_IMODE(st.st_mode) == 0o600)
    need(os.path.samestat(st, p.lstat()))
    return f


def read(p, pin, size):
    with regular(p) as f:
        data = f.read(size + 1)
        need(len(data) == size and sha(data) == pin and os.path.samestat(os.fstat(f.fileno()), p.lstat()))
        return data


def roots():
    need(ROOT.parent.resolve(strict=True) == ROOT.parent and ROOT.parent.stat().st_uid == UID)
    for p in (ROOT, ROOT/'authority', ROOT/'code', ROOT/'code/wfledger'):
        st = p.lstat()
        need(stat.S_ISDIR(st.st_mode) and p.resolve(strict=True) == p)
        need(st.st_dev == 2080 and st.st_uid == UID and stat.S_IMODE(st.st_mode) == 0o700)
    need(ROOT.lstat().st_ino == 151657405)
    try:
        (ROOT/'authority/install.stop.json').lstat()
    except FileNotFoundError:
        return
    raise ValueError('install hold')


def anchor(m):
    p = Path(m.__file__)
    need(p.is_absolute() and p.resolve(strict=True) == p and str(p) == m.__spec__.origin)
    need(Path(sys.prefix) in p.parents and p.is_file())
    need(sys.modules[m.__name__] is m)
    return dict(name=m.__name__, path=str(p), sha256=sha(p.read_bytes()))


def load(name, raw, origin):
    # Compile only pre-verified bytes. No sys.path, pyc or installation changes.
    need(name not in sys.modules)
    mod = types.ModuleType(name)
    mod.__file__ = origin
    mod.__spec__ = importlib.util.spec_from_file_location(name, origin)
    sys.modules[name] = mod
    exec(compile(raw, origin, 'exec', dont_inherit=True), vars(mod))
    need(sys.modules[name] is mod and mod.__file__ == origin)
    return mod


def symbols(ch):
    for cls, names in (
        (ch.x25519.X25519PrivateKey, ('generate', 'public_key', 'exchange')),
        (ch.x25519.X25519PublicKey, ('from_public_bytes', 'public_bytes')),
        (ch.ed25519.Ed25519PrivateKey, ('generate', 'public_key', 'sign')),
        (ch.ed25519.Ed25519PublicKey, ('from_public_bytes', 'public_bytes', 'verify')),
        (ch.HKDF, ('derive',)), (ch.AESGCM, ('encrypt', 'decrypt')),
        (ch.Offer, ('open_once',)),
        (ch.Channel, ('send_prior', 'receive_prior', 'finish', 'checked_offer', 'checked_prefix')),
    ):
        need(all(callable(getattr(cls, name)) for name in names))
    need(ch.Encoding.Raw is not None and ch.PublicFormat.Raw is not None)
    need(callable(ch.hashes.SHA256) and callable(ch.verified_channel))


def probe():
    global STEP
    need(socket.gethostname() == 'arm-a100' and os.getuid() == os.geteuid() == UID)
    need(pwd.getpwuid(UID).pw_name == 'thsxw' and __debug__ and sys.flags.isolated and sys.dont_write_bytecode)
    need(os.environ.get('CUDA_VISIBLE_DEVICES') == '' and resource.getrlimit(resource.RLIMIT_CORE)[0] == 0)
    need('SSLKEYLOGFILE' not in os.environ and sys.executable == '/home/thsxw/cl464/venv310/bin/python')
    need(sha(Path(sys.executable).read_bytes()) == '03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490')
    need(not set(('numpy','torch','model','forward142','cryptography','_cffi_backend',*LOAD)).intersection(sys.modules))
    paths = tuple(sys.path)
    STEP = 'original_lock'
    roots()
    lockpath = ROOT/'access.lock'
    with regular(lockpath) as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        need(os.fstat(lock.fileno()).st_size == 0 and os.path.samestat(os.fstat(lock.fileno()), lockpath.lstat()))
        STEP = 'installation'
        roots()
        read(ROOT/'authority/install.reserved.json', RESERVED, 491)
        read(ROOT/'authority/install.done.json', DONE, 862)
        need(len(PINS) == 29 and sha(DEP_SRC) == DEP and sha(ENDS_SRC) == ENDS)
        src = {}
        for rel, (size, pin) in PINS.items():
            raw = read(ROOT/rel, pin, size)
            if rel in ('code/'+k+'.py' for k in LOAD):
                src[Path(rel).stem] = raw
        need(set(src) == set(LOAD))
        STEP = 'numpy_before'
        import numpy as np
        from numpy._core import _multiarray_umath as ext
        need(np.__version__ == '2.2.6' and ext.__name__ == 'numpy._core._multiarray_umath')
        before = [anchor(np), anchor(ext)]
        need(tuple(sys.path) == paths)
        STEP = 'dependencies'
        dep = load('dependencies142', DEP_SRC, 'dependencies142.py')
        need(dep.bind() is True)
        STEP = 'transport_import'
        mods = {name: load(name, src[name], str(ROOT/'code'/(name+'.py'))) for name in LOAD}
        ends = load('ends13', ENDS_SRC, 'ends13.py')
        STEP = 'symbols'
        ep = mods['endpoint142']
        ch = mods['channel30']
        need(ep.channel30 is ch and ep.prepare is mods['port30_142'].prepare)
        need(ep.attach142 is mods['attach142'] and ch.r is mods['relay30'])
        need(ch.rx is mods['receive'] and ch.split is mods['split'])
        need(all(callable(fn) for fn in (ends.enter142, ep.prepare, ep.complete, ep.attach142.exchange,
                                          mods['prior30'].send, dep.enter142)))
        symbols(ch)
        STEP = 'numpy_after'
        need(np is sys.modules['numpy'] and np._core._multiarray_umath is ext)
        need(np.__version__ == '2.2.6' and before == [anchor(np), anchor(ext)] and tuple(sys.path) == paths)
        need(not set(('torch','model','forward142','production_ledger_r6')).intersection(sys.modules))
        roots()
        need(os.path.samestat(os.fstat(lock.fileno()), lockpath.lstat()))
        return dict(check='WF142_IMPORT_ONLY', n_install=3265, done=DONE, original_files=29,
                    numpy='2.2.6', anchors=before, same_objects=True, same_paths_and_hashes=True,
                    sys_path_unchanged=True, binding=DEP, ends=ENDS, symbols=True, imported=LOAD)


try:
    report = probe()
    print(json.dumps(report, sort_keys=True, separators=(',', ':')), flush=True)
except BaseException as exc:
    print('HOLD', STEP, type(exc).__name__, flush=True)
    sys.exit(1)
WF142_IMPORT_ONLY
