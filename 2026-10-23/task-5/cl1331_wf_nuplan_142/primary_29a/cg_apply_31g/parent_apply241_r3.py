"""241 private apply process. Called by the verified issuer, never by a transfer.
The independently verified order digest and the live Apply241 are delivered privately.
A successful SystemExit is only the child result. The issuer retains the actual exit.
"""
from contextlib import ExitStack
from io import BytesIO
from pathlib import Path
from types import ModuleType, SimpleNamespace
import fcntl
import hashlib
import json
import os
import resource
import socket
import stat
import sys
import time
import zipfile

ROOT = Path('/home/thsxw/wf_nuplan_7b_241_a01')
AUTH = ROOT / 'authority'
APP = ROOT / 'apply_cg_31g'
STAGE = ROOT / 'apply.private'
SUPERVISOR = Path('/home/thsxw/wf_cg_dev_29o_a02/software/cg_supervisor_o.py')
SUPERVISOR_SHA = 'dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d'
SOFTWARE_SHA = '1b82aae929fe640407c429a4708a2c0eb112dea6b8fdaa622ea1e2224e623820'
PROVIDERS = {
    'archive22': '38f7449df427e3e95233a755171937ebb8e469b8ef077361bf4d5d33f45ffa7a',
    'custody': '78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932',
    'fit_archive241': '75e093201c471a84968ecd757b3a358f9224d94b8a4c5c1bf32156b3ff9e13c1',
    'cg31g_once': '9df63124b3b5d3ea03bfc11666d52ef0aeec608a1a09328518e38f4586195faf',
    'cg31g_custodian': '1306a497df58bcff3c668b385fec8448710a31a3e2ecc3dc7f75030e3a5294e6',
    'first13_confirm': '90115ffeb2f33b234dcf9bd3a3510f06a873b8cb3bb5c306795797118e25848c',
}
SEEDS = (20261006, 20261007, 20261008)
PARENT = 'b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
INVENTORY = '7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
MODULES = {
    'phase': '0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa',
    'apply_session': 'a378f98b43d26812fe826dd0b00926d3aebd02ae432a9718ee2827e419521438',
    'actions': '41cb2e87e8e3a5b71736cac903f3e32990b33792f06480aa9e1b64dfbf9eb694',
    'bridge': 'ced5216c272dbfcdc551df1fe40c3fb683488a161df143d2011f156059417fe0',
    'pairs241': '4a48c4eacb01b4d13cac25412694fe9a382753e45f208597e65f2dbb6349b560',
}
# REF22, OWN33 and the original day adapter. Only ordinary code bytes.
SUPPORT = {
    'own33': '8b68131d6bb598c4a7668591f41ec5ee6e246eccc7d0bd86add6c1aa0b4bd98b',
    'own_final': 'c096496ea7b07fb4054546d61a754b8ebf2cd5ffb76be6fe2e8ab5550e869411',
    'wfpc.contract': 'f3abcc321cd2749ce61c7ec45a743916cbd60dedbced1aed65f4b84093aaa5b2',
    'wfpc.variants_v12.core': '7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b',
    'wfday.day_bands': '6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4',
    'wfday.stat_inference': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
    'wfday.postlabel_analysis': 'a1bf3cd3927e4b8aec116785ebda99137fd1e5c93163b670c5f7b0383f84ab0f',
    'wfday.adapter': 'a2696fbc189dc4aacefbc2eb9072742ec02dfa782f1165a2c1871e8b7c32d9cb',
}


def need(ok):
    if not ok:
        raise ValueError('241 apply HOLD')


def load(name, raw, origin, expected):
    need(name not in sys.modules and type(raw) is bytes and hashlib.sha256(raw).hexdigest() == expected)
    m = ModuleType(name)
    m.__file__ = str(origin)
    m.__package__ = name.rpartition('.')[0]
    sys.modules[name] = m
    exec(compile(raw, m.__file__, 'exec'), vars(m))
    if m.__package__:
        setattr(sys.modules[m.__package__], name.rsplit('.', 1)[1], m)
    return m


def synced(directory):
    fd = os.open(directory, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def store(name, emit):
    """Exclusive private write, sync, digest and confirm the very same inode."""
    path = STAGE / name
    with path.open('x+b') as f:
        emit(f)
        f.flush()
        os.fsync(f.fileno())
        st = os.fstat(f.fileno())
        need(st.st_size and st.st_nlink == 1 and stat.S_IMODE(st.st_mode) == 0o600)
        f.seek(0)
        h = hashlib.sha256()
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
        need(f.tell() == st.st_size and os.path.samestat(path.lstat(), st))
        os.fchmod(f.fileno(), 0o400)
        os.fsync(f.fileno())
    synced(STAGE)
    return h.hexdigest()


def write_package(f, package):
    """Numeric arrays retain dtype, shape and null bit patterns. No pickle."""
    import numpy as np
    with zipfile.ZipFile(f, 'w', compression=zipfile.ZIP_STORED, allowZip64=True) as out:
        # The original action rows dominate memory. Encode one window at a time.
        with out.open('windows.jsonl', 'w', force_zip64=True) as rows:
            for row in package['windows']:
                rows.write(json.dumps(row, separators=(',', ':'), allow_nan=False).encode() + b'\n')
        def encode(x):
            if isinstance(x, (np.ndarray, np.generic)):
                name = 'v%d.npy' % len(out.filelist)
                with out.open(name, 'w', force_zip64=True) as stream:
                    np.lib.format.write_array(stream, np.asarray(x), allow_pickle=False)
                return ['scalar' if isinstance(x, np.generic) else 'array', name]
            if isinstance(x, dict):
                return ['dict', [[encode(k), encode(v)] for k, v in x.items()]]
            if isinstance(x, (list, tuple)):
                return [type(x).__name__, [encode(v) for v in x]]
            if type(x) is float:
                return ['float', x.hex()]
            if type(x) is bytes:
                return ['bytes', x.hex()]
            need(x is None or type(x) in (str, bool, int))
            return x
        structure = encode({k: v for k, v in package.items() if k != 'windows'})
        out.writestr('package.json', json.dumps(structure, separators=(',', ':'), allow_nan=False))


def references(p, accepted, metadata, ledgers):
    """At apply access only, reuse the pinned original OWN33 receipt and REF22 lock."""
    import own33
    import own_final
    from wfpc.variants_v12 import core
    from cl162 import features_v1
    from wfledger.history import load_cache_index, load_window
    receipt = p.read(ROOT / 'custody_before' / 'receipt.json', accepted['receipt_sha'])
    groups = own33.verify(receipt, owner_sha=p.ITEM, permit_sha=p.APPROVAL,
                          program_sha=p.OWN, lock_sha=accepted['lock_sha'], receipt_sha=accepted['receipt_sha'])
    cache = ROOT / 'cache'
    index = load_cache_index(cache, metadata['cache'])
    models = {s: {} for s in SEEDS}
    # Read just the 33 fixed members. No second observation or manifest-driven paths.
    with ExitStack() as stack:
        def directory(name, parent=None):
            fd = os.open(name, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_PATH, dir_fd=parent)
            stack.callback(os.close, fd)
            return fd
        base = directory('/')
        for component in own33.ROOT.split('/')[1:]:
            base = directory(component, base)
        dirs = {k: directory(k, base) for k in ('selection', 'final')}
        for (s, policy), (manifest, pin) in groups.items():
            raw = {'manifest': manifest}
            names = own_final.files(s, policy)
            need(names == own33.names(s, policy))
            for rel in names:
                folder, name = rel.split('/')
                at = dirs[folder]
                fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=at)
                with os.fdopen(fd, 'rb') as stream:
                    before = own33._st(os.fstat(fd))
                    raw[rel] = stream.read()
                    need(len(raw[rel]) == before[2] and before == own33._st(os.fstat(fd)) ==
                         own33._st(os.stat(name, dir_fd=at, follow_symlinks=False)))
            models[s][policy] = own_final.load_final(s, policy, pin, raw, core)
    windows = (load_window(cache, row) for row in index['windows'])
    return own_final.lock(metadata, ledgers, windows, models, core, features_v1)


class Parent:
    def __init__(self, p, order, accepted, submit):
        self.p, self.g, self.accepted, self.submit = p, order, accepted, submit
        self.permit = self.spent = self.sealed = None
        self.pins = []
        self.opened = False

    def verified_grant_for_this_process(self):
        p, g = self.p, self.g
        need(self.permit is None and self.spent is None)
        p.valid_window(g)
        a = p.parse(p.read(AUTH / 'apply.json', g['permit']))
        need(a['scope'] == 'Wayformer-nuPlan-7b' and a['purpose'] == 'apply-without-labels'
             and a['output_policy'] == 'stage-private-only' and a['truth_join'] is False
             and a['grant_id'] == g['issue'] and a['inventory_sha256'] == g['inventory']
             and a['order'] == list(SEEDS) and a['output_binding'])
        for k in ('phase', 'owner', 'signed_at', 'attempt', 'item13_sha256',
                  'required_free_bytes', 'required_inodes'):
            need(p.pack(a[k]) == p.pack(g[k]))
        self.permit = a
        return SimpleNamespace(inventory=g['inventory'], permit=g['permit'],
                               item13_sha256=g['item13_sha256'])

    def verify_and_consume(self, **pins):
        import phase
        p, g, a = self.p, self.g, self.permit
        need(a is not None and self.spent is None and not phase.STARTED)
        expected = dict(scope='Wayformer-nuPlan-7b', grant_id=g['issue'], phase='apply', attempt=1,
                        owner=g['owner'], signed_at=g['signed_at'], host=p.HOST,
                        inventory=INVENTORY, permit=g['permit'], item13=p.ITEM,
                        prior=tuple(p.pin(a['prior'][name]) for name in phase.ORDER))
        need(p.pack(pins) == p.pack(expected) and set(a['prior']) == set(phase.ORDER))
        p.check_root(self.accepted)
        space = p.available(g)
        p.valid_window(g)
        self.spent = p.put(AUTH / 'apply.spent.json',
            dict(submit=self.submit, consumed_for=expected, grant=g['grant_sha256'],
                 arms=g['arms_sha256'], space=space, spent_ns=time.time_ns()))
        return SimpleNamespace(consumed_for=expected, durable_receipt_sha256=self.spent)

    def open_private_staging(self, token, binding):
        import phase
        import pairs241
        from wfday import adapter
        from wfledger.ledger import Ledger
        p, a = self.p, self.permit
        need(not self.opened and phase.STARTED and self.spent and token == self.spent
             and p.pack(binding) == p.pack(a['output_binding']))
        self.opened = True
        p.read(AUTH / 'apply.spent.json', self.spent)
        access = p.parse(p.read(ROOT / 'apply.access.json'))
        need(access == dict(phase='apply', inventory=INVENTORY, permit=self.g['permit'], grant=token))
        p.check_root(self.accepted)
        STAGE.mkdir(mode=0o700)
        synced(ROOT)
        self.identity = p.directory(STAGE)
        # The installed open_private_staging call receives no ledger objects.
        # Use the signed 142 done index pins, at 241 only, without reading predictions.
        need(a['batch']['path'] == str(ROOT / 'batch.json'))
        meta = p.parse(p.read(ROOT / 'batch.json', a['batch']['sha256']))
        ledgers = {}
        for s in SEEDS:
            name = 's%d' % s
            d = p.parse(p.read(ROOT / (name + '.done.json'), a['prior'][name]))
            need(d['phase'] == name and d['private']['seed'] == s)
            ledgers[s] = Ledger(ROOT / name, p.pin(d['private']['index']['sha256']))
        locked = references(p, self.accepted, meta, ledgers)
        return pairs241.Pairs(meta, ledgers, binding, locked, float(adapter.DELTA), adapter,
                              self.write_one, self.seal)

    def write_one(self, binding, pair, package):
        p = self.p
        need(self.opened and self.sealed is None and len(self.pins) < 3
             and p.directory(STAGE) == self.identity and p.pack(binding) == p.pack(self.permit['output_binding']))
        seed = SEEDS[len(self.pins)]
        need(pair == (seed, p.pin(package['ledger_sha'])) and package['system'] == seed)
        h = store('s%d.zip' % seed, lambda f: write_package(f, package))
        self.pins.append((*pair, h))
        return h

    def seal(self, binding, pins, day_bytes, day_sha):
        p = self.p
        need(self.opened and self.sealed is None and p.directory(STAGE) == self.identity
             and p.pack(binding) == p.pack(self.permit['output_binding'])
             and len(self.pins) == 3 and pins == tuple(self.pins) and p.H(day_bytes) == day_sha)
        need(store('day.json', lambda f: f.write(day_bytes)) == day_sha)
        # No commitment before every member and the exact original day bytes are durable.
        self.sealed = p.put(STAGE / 'sealed.json', dict(binding=binding, pins=pins, day=day_sha,
            grant=self.spent, issue=self.g['issue'], permit=self.g['permit'], order=self.submit,
            sealed_ns=time.time_ns(), status='STAGED_PRIVATE'))
        os.chmod(STAGE / 'sealed.json', 0o400)
        synced(STAGE)
        return self.sealed


def install_modules(p, g, software):
    trust = p.module('trust241.py', p.TRUST)
    assets = trust.tree(ROOT, g)
    trust.packages()
    cfg = p.parse(p.read(ROOT / 'inventory.json', INVENTORY))['241']
    need(cfg['sources'] == {n[5:]: h for n, h in assets.items() if n.startswith('code/')})
    need(p.directory(APP)[:2] == [2065, 34360793])
    with zipfile.ZipFile(BytesIO(p.check(software, SOFTWARE_SHA))) as bundle:
        sources = {name: bundle.read(name) for name in (*SUPPORT, *PROVIDERS)}
    for name, h in PROVIDERS.items():
        load(name, sources[name], '<' + name + '>', h)
    s = load('cg_supervisor_o', p.read(SUPERVISOR, SUPERVISOR_SHA), SUPERVISOR, SUPERVISOR_SHA)
    for name, h in MODULES.items():
        path = (ROOT / 'code' if name == 'phase' else APP) / (name + '.py')
        p.read(path, h)
    need(all(n not in sys.modules for n in (*MODULES, 'handoff', 'cl162', 'cl449', 'wfledger')))
    sys.path[:0] = [str(APP), str(ROOT / 'code')]
    import phase, apply_session, actions, bridge, pairs241
    for name in MODULES:
        folder = ROOT / 'code' if name == 'phase' else APP
        need(Path(sys.modules[name].__file__) == folder / (name + '.py'))
    for pkg in ('wfpc', 'wfpc.variants_v12', 'wfday'):
        need(pkg not in sys.modules)
        m = sys.modules[pkg] = ModuleType(pkg)
        m.__path__ = []
        if '.' in pkg:
            setattr(sys.modules[pkg.split('.')[0]], pkg.split('.')[1], m)
    for name, h in SUPPORT.items():
        load(name, sources[name], '<' + name + '>', h)
    return apply_session, s


def run_once(authenticated_order, *, verified_sha256, accepted_bytes, originals, desk,
             protected, changes_fd, software, permit_bytes=None):
    """Fresh private interpreter. The issuer authenticates the request and passes the
    independent pin, the original accepted OWN33 envelope and the two custodians' inputs.
    Pass support_apply241_r3.zip as bytes. The original service retains its private
    append descriptor through exit. Only the independent channel supplies originals,
    keyed by integer seed, separately from the software and signed permit.
    If not already deposited, deliver the signed permit bytes in the same private call.
    No CLI, signing, transfer grant, station search or unlock key.
    """
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize
         and os.environ.get('TMUX') and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
         and os.getuid() == os.geteuid() == 1000090 and socket.gethostname() == 'newslab-server-241'
         and os.uname().machine == 'x86_64' and ROOT.resolve(strict=True) == ROOT)
    source = ROOT / 'parent241.py'
    need(source.resolve(strict=True) == source)
    p = load('parent241', source.read_bytes(), source, PARENT)
    need(sys.executable == p.PY and p.ROOT == ROOT and p.A == AUTH)
    g = p.parse(p.check(authenticated_order, verified_sha256))
    need(g['root'] == str(ROOT) and g['phase'] == 'apply' and g['issue'] == 'P09_APPLY_31H01'
         and p.pack(g['attempt']) == b'1'
         and g['truth_join'] is False and g['item13_sha256'] == p.ITEM and g['inventory'] == INVENTORY
         and all(type(g[k]) is str and g[k].strip() for k in ('issue', 'owner', 'signed_at')))
    for k in ('permit', 'grant_sha256', 'arms_sha256', 'review_sha256', 'log_sha256'):
        p.pin(g[k])
    p.read(Path(__file__), g['parent_sha256'])
    y = p.accepted(accepted_bytes)
    p.check_root(y)
    p.directory(AUTH)
    fd = os.open(AUTH, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        p.valid_window(g)
        for base, names in ((AUTH, ('submit', 'spent', 'pending', 'hold')),
                            (ROOT, ('access', 'done', 'stop'))):
            for name in names:
                p.absent(base / ('apply.' + name + '.json'))
        p.absent(STAGE)
        p.read(AUTH / 'item13.md', p.ITEM)
        if permit_bytes is None:
            p.read(AUTH / 'apply.json', g['permit'])
        else:
            p.absent(AUTH / 'apply.json')
            p.check(permit_bytes, g['permit'])
        app, s = install_modules(p, g, software)
        from fit_archive241 import FitArchive241
        from first13_confirm import First13
        from cg31g_once import _cg31g
        from cg31g_custodian import take_model_once
        confirmer = First13(originals)
        need(callable(confirmer.authenticated_evidence) and callable(take_model_once))
        space = p.available(g)
        p.valid_window(g)
        submit = p.put(AUTH / 'apply.submit.json', dict(phase='apply', order=verified_sha256,
                       issue=g['issue'], accepted=p.ACCEPTED, space=space, submitted_ns=time.time_ns()))
        try:
            if permit_bytes is not None:
                with (AUTH / 'apply.json').open('xb') as out:
                    need(out.write(permit_bytes) == len(permit_bytes))
                    out.flush()
                    os.fsync(out.fileno())
                synced(AUTH)
                p.read(AUTH / 'apply.json', g['permit'])
            service = Parent(p, g, y, submit)
            fit = FitArchive241(service, confirmer, desk, changes_fd=changes_fd)
            confirmer.fit = fit
            cg = None

            # The application captures this callable before opening staging. Bind
            # CL812 only on the first actual request, then keep its ordered cursor.
            def take_cg_once(*, grant_receipt, system, issue):
                nonlocal cg
                need(fit.staging and fit.receipt and fit.receipt == service.spent == grant_receipt)
                if cg is None:
                    cg = _cg31g(receipt=fit.receipt, s=s, protected=protected,
                                take_model_once=take_model_once)
                return cg(grant_receipt=grant_receipt, system=system, issue=issue)

            fit.take_cg_once = take_cg_once
            try:
                app.once_from_verified_bootstrap(fit)
            except SystemExit as e:
                need(type(e.code) is int and e.code == 0)
            else:
                raise ValueError('apply did not exit')
            p.absent(ROOT / 'apply.stop.json')
            done = p.read(ROOT / 'apply.done.json')
            need(service.sealed and p.parse(done) == dict(phase='apply', status='PASS',
                 inventory=INVENTORY, permit=g['permit'], item13=p.ITEM,
                 private=dict(staged=service.sealed, grant=service.spent)))
            p.put(AUTH / 'apply.pending.json', dict(submit=submit, spent=service.spent,
                  access=p.H(p.read(ROOT / 'apply.access.json')), done=p.H(done), staged=service.sealed))
        except BaseException:
            p.put(AUTH / 'apply.hold.json', dict(submit=submit, stopped_ns=time.time_ns()))
            raise SystemExit(2) from None
    finally:
        os.close(fd)
    raise SystemExit(0)
