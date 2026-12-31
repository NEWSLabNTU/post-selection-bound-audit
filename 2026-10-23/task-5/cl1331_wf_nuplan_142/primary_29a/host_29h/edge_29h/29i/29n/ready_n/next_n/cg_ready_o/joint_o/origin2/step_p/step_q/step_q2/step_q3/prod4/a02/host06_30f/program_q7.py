"""29Q7. Original-domain host assembly for the approved development arm only.

No CLI, file discovery, credential issuer or automatic progression. The privileged
bootstrap authenticates this file, role and source of its inputs before import.
Never pass these objects or directory descriptors out of the owning process.
"""
import ast
import hashlib
import io
import json
import os
from pathlib import PurePosixPath
import stat
from threading import Lock
from types import ModuleType

SEEDS = (20261006, 20261007, 20261008)
LINK = '7bf593e9c1fb8a652b02827d0ce2d5fee70362178ac11af1bdeff139641226d2'
HOST = '86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b'
PEER = '780303bdf619cdd8c17d4d7a77f8e63acc613d1103a07357eba2c3638d1631da'
ORIGINAL = '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48'
REVIEW = '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0'
_ONCE = Lock()


def _need(value, label):
    if not value:
        raise ValueError(label)


def _sha(raw):
    _need(type(raw) is bytes, 'immutable bytes')
    return hashlib.sha256(raw).hexdigest()


def _path(text):
    _need(type(text) is str and text.startswith('/') and not text.startswith('//')
          and '\\' not in text and '\x00' not in text, 'POSIX name')
    p = PurePosixPath(text)
    _need(str(p) == text and '..' not in p.parts and p.name, 'exact path')
    return p


def inventory(ref, original_code, review_bytes):
    """Plain software constants only. Never import the prior entry or open its paths."""
    _need(_sha(original_code) == ORIGINAL and _sha(review_bytes) == REVIEW, 'original software')
    sources = ref.references(original_code, review_bytes)
    assignment, = (n.value for n in ast.parse(original_code).body if isinstance(n, ast.Assign)
                   and getattr(n.targets[0], 'id', None) == 'EXPECTED')
    original = ast.literal_eval(assignment)
    _need(tuple(sources) == tuple(original) == SEEDS, 'source order')
    prepared = []
    for s in SEEDS:
        src = sources[s]
        a, lab = original[s]['inputs'], original[s]['labels']
        c, y = src['shared']['common'], src['system']
        folder, ledger = _path(a['features_dir']), _path(a['ledger_dir'])
        docs = {'manifest': [str(folder/'MANIFEST.json'), c['features']],
                'folds': [str(_path(a['folds_csv'])), c['folds']],
                'cache_index': [str(_path(a['cache_dir'])/'INDEX.json'), c['cache_index']]}
        docs.update({k: [str(folder/k), src['shared']['members'][k]] for k in ref.FILES})
        stores = {'dev_store': [str(_path(lab['h5_path'])), c['dev_store']],
                  'group_map': [str(_path(lab['groups_path'])), c['group_map']]}
        if prepared:
            _need(docs == shared and stores == held, 'common origins')
        else:
            shared, held = docs, stores
        _need(src['batch'] == 128 and len(docs) == 10, 'original packing')
        prepared.append(dict(seed=s, basis=ref.basis(s, src), checkpoint=y['checkpoint'],
            ledger_header=[str(ledger/'HEADER.json'), y['ledger_header']],
            ledger_index=[str(ledger/'INDEX.json'), y['ledger_index']],
            shard=str(ledger/'{window_id}.npz'), shard_pin='ledger_index.windows[].shard_sha256'))
    _need(len({m['shard'] for m in prepared}) == 3, 'ledger separation')
    return dict(original=ORIGINAL, review=REVIEW, host_receipt=HOST, peer_receipt=PEER,
                link=LINK, arm=ref.ARM, plan=ref.PLAN, program=ref.ENGINE, shared=shared,
                per_release=held, members=prepared)


def _id(st):
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def _file(lease, seed, event, key, location):
    """Only the original custodian can lend a directory. It retains its descriptor.

    lease must verify this current role, reservation/event, absolute location,
    ancestry and generation independently. A pathname never confers access.
    Neither directory enumeration nor reopening by path is supported.
    """
    path, pin = location
    p = _path(path)
    directory, parent_pin, file_pin = lease(seed, event, key, path, pin)
    _need(type(directory) is int and directory >= 0 and not os.get_inheritable(directory)
          and type(parent_pin) is tuple and type(file_pin) is tuple and len(file_pin) == 5
          and all(type(n) is int for n in parent_pin + file_pin), 'lease fields')
    ds = os.fstat(directory)
    _need(stat.S_ISDIR(ds.st_mode) and (ds.st_dev, ds.st_ino) == parent_pin, 'lease parent')
    st = os.stat(p.name, dir_fd=directory, follow_symlinks=False)
    _need(stat.S_ISREG(st.st_mode) and _id(st) == file_pin and st.st_size > 0, 'lease file')
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
    fd = os.open(p.name, flags, dir_fd=directory)
    try:
        st = os.fstat(fd)
        _need(stat.S_ISREG(st.st_mode) and _id(st) == file_pin and
              not os.get_inheritable(fd), 'changed descriptor')
        return io.FileIO(fd, 'rb', closefd=True), file_pin
    except BaseException:
        os.close(fd)
        raise


def _body(lease, seed, event, key, location):
    f, pin = _file(lease, seed, event, key, location)
    with f:
        data = f.read()
        _need(len(data) == pin[2] and _id(os.fstat(f.fileno())) == pin and
              _sha(data) == location[1], 'immutable source')
    return data


class _Keeper:
    """Used only by the installed Batch. It owns sharing, scope and single-call checks."""
    def __init__(self, ref, spec, custody, lease):
        self.ref, self.spec = ref, spec
        self.custody, self.lease = custody, lease
        self.pos, self.generation, self.pending = 0, None, None

    def reserve_batch(self, context):
        return self.custody.reserve_batch(context)

    def reserve_public_inputs(self, seed, source_id):
        _need(self.generation is None and self.pos < len(SEEDS) and
              seed == SEEDS[self.pos], 'source sequence')
        self.member = self.spec['members'][self.pos]
        _need((seed, source_id) == (self.member['seed'], self.member['basis']), 'source member')
        self.seed = seed
        self.pos += 1
        self.generation = self.custody.reserve_public_inputs(seed, source_id)
        self.documents = {'ledger_header', 'ledger_index'}
        if self.pos == 1:
            self.documents.update(self.spec['shared'])
        self.ledger = None
        return self.generation

    def _current(self, token):
        _need(self.ref.is_sha(token) and token == self.generation, 'source generation')

    def document(self, token, name):
        self._current(token)
        _need(name in self.documents, 'document already used or outside scope')
        self.documents.remove(name)
        spec = self.spec['shared'] if name in self.spec['shared'] else self.member
        raw = _body(self.lease, self.seed, token, name, spec[name])
        if name == 'ledger_index':
            rows = json.loads(raw)['windows']
            self.ledger = {r['window_id']: r['shard_sha256'] for r in rows}
            _need(len(self.ledger) == len(rows) == 2915 and
                  all(self.ref.is_sha(k) and self.ref.is_sha(v) for k,v in self.ledger.items()),
                  'shard inventory')
        return raw

    def shard(self, token, key, sha):
        self._current(token)
        _need(not self.documents and self.pending is None and self.ledger is not None
              and self.ref.is_sha(key) and key in self.ledger and self.ledger[key] == sha,
              'shard binding')
        self.pending = (key, self.ledger.pop(key))
        location = self.member['shard'].format(window_id=key), sha
        return _body(self.lease, self.seed, token, key, location)

    def verified(self, token, key, sha):
        self._current(token)
        _need(self.pending == (key, sha) and
              self.custody.verified(token, key, sha) is True, 'shard witness')
        self.pending = None
        return True

    def attest(self, token, seed, source_id, pins, keys):
        self._current(token)
        _need(self.seed == seed and self.member['basis'] == source_id and
              self.ledger == {} and not self.documents and self.pending is None, 'source coverage')
        self.generation = None
        return self.custody.attest(token, seed, source_id, pins, keys)


class _Store:
    """Only called from HolderDesk after its live, whole-file and original control gates."""
    def __init__(self, seed, spec, lease):
        self.seed, self.locations, self.lease = seed, spec['per_release'], lease
        self.event = None
        self.once = Lock()

    def take_once(self, event):
        _need(self.once.acquire(False) and type(event) is str and event, 'store already used')
        f, _ = _file(self.lease, self.seed, event, 'dev_store', self.locations['dev_store'])
        self.event = event
        return f  # no read, seek or extra hash here

    def original_groups(self, event):
        _need(self.event is not None and event == self.event, 'group event')
        self.event = None
        return _body(self.lease, self.seed, event, 'group_map', self.locations['group_map'])


class _Local:
    def __init__(self):
        self._pid = os.getpid()
        self._lock = Lock()

    def __reduce__(self):
        raise TypeError('process local only')

    def _here(self):
        _need(os.getpid() == self._pid, 'different process')


class _Holder(_Local):
    """Authenticated RPC methods for exactly one holder-side member."""
    def __init__(self, h, seed, spec, control, lease):
        super().__init__()
        self.seed, self.spec = seed, spec
        self.desk = h.HolderDesk(control=control, store=_Store(seed, spec, lease))
        self.stage = 'admit'

    def _burn(self, expected):
        self._here()
        stage, self.stage = self.stage, None
        _need(stage == expected, 'holder consumed')

    def admit(self, request):
        with self._lock:
            self._burn('admit')
            req = json.loads(request)
            _need(req['address']['seed'] == self.seed and
                  req['basis'] == self.spec['members'][SEEDS.index(self.seed)]['basis']
                  and all(req[k] == pair[1] for k,pair in self.spec['per_release'].items()),
                  'holder member')
            pair = self.desk.admit(request)
            self.stage = 'acquire'
            return pair

    def acquire(self, event):
        with self._lock:
            self._burn('acquire')
            raw = self.desk.acquire(event)
            self.stage = 'groups'
            return raw

    def groups(self, event):
        with self._lock:
            self._burn('groups')
            return self.desk.groups(event)


class _Source(_Local):
    """Keep the installed Batch alive in this domain. Nothing here signs a ticket."""
    def __init__(self, h, peer, batch, code, review):
        super().__init__()
        self.h, self.peer, self.batch = h, peer, batch
        self.code, self.review = code, review
        self.stage = 'prepare'

    def _burn(self, expected):
        self._here()
        stage, self.stage = self.stage, None
        _need(stage == expected, 'source consumed')

    def prepare(self):
        with self._lock:
            self._burn('prepare')
            self.rows = self.batch.prepare()
            self.stage = 'accept'
            return self.rows

    def accept(self, plan):
        with self._lock:
            self._burn('accept')
            _need(self.batch.accept(plan) is True, 'independent plan')
            self.plan = plan
            self.stage = SEEDS[0]
            return True

    def transfer(self, seed, *, pid, proof, entry, token, key, root, child_ids, seconds, publish):
        with self._lock:
            self._burn(seed)
            _need(type(seed) is int and seed in SEEDS, 'source seed')
            n = SEEDS.index(seed)
            s, issue, raw = self.rows[n]
            claim, summary = self.batch.entries[n]
            _need((seed, issue) == claim[:2] and s == seed, 'transfer member')
            self.h._peer(self.plan, seed, raw, proof, self.code, self.review)
            self.peer.source(self.batch, self.plan, seed, pid=pid, binding_bytes=raw,
                proof=proof, entry=entry, summary=summary, token=token, key=key, root=root,
                child_ids=child_ids, seconds=seconds, publish=publish)
            # Only the original witness can unlock the following member inside deliver.
            self.stage = SEEDS[n+1] if n+1 < len(SEEDS) else 'done'


class _Role(_Local):
    def __init__(self, role, graph, spec, code, review, runtime):
        super().__init__()
        self.role = role
        self.h, self.peer, self.channels, self.fields = graph
        self.spec, self.code, self.review, self.runtime = spec, code, review, runtime

    def _enter(self, role, seed=None, plan=None):
        self._here()
        _need(self._lock.acquire(False) and role == self.role, 'wrong or spent role')
        if role != 'source':
            _need(type(seed) is int and seed in SEEDS, 'member seed')
        if role in ('child','parent'):
            _need(plan.runtime == self.runtime, 'runtime mismatch')
            self.h.transfer_o.plan_bytes(plan)

    def source(self, *, batch, custody, witness, lease):
        self._enter('source')
        _need(custody is not witness, 'independent witness')
        store = _Keeper(self.h.ref, self.spec, custody, lease)
        obj = self.h.source(original_code=self.code, review_bytes=self.review, batch=batch,
                            runtime=self.runtime, keeper=store, witness=witness)
        return _Source(self.h, self.peer, obj, self.code, self.review)

    def holder(self, seed, *, control, lease):
        self._enter('holder', seed)
        return _Holder(self.h, seed, self.spec, control, lease)

    def parent(self, plan, seed, *, loader, watch, lifetime, grace, prepared, prior, accepted):
        self._enter('parent', seed, plan)
        return self.peer.parent(plan, seed, loader=loader, watch=watch, lifetime=lifetime,
            grace=grace, prepared=prepared, prior=prior, accepted=accepted,
            original_code=self.code, review_bytes=self.review, channels=self.channels)

    def child_fields(self, plan, seed, *, binding_bytes, proof, provider, witness, take,
                     journal, authority, receive_seconds):
        self._enter('child', seed, plan)
        return self.fields(self.h, plan, seed, binding_bytes=binding_bytes, proof=proof,
            original_code=self.code, review_bytes=self.review, provider=provider,
            witness=witness, take=take, journal=journal, authority=authority,
            channels=self.channels, receive_seconds=receive_seconds)


def _installed(installation, peer_receipt, identities, approved):
    _need(_sha(installation) == HOST and _sha(peer_receipt) == PEER, 'installation records')
    a, b = json.loads(installation), json.loads(peer_receipt)
    expected = tuple(tuple(a[k]) + (a['uid'],) for k in ('root','code')) + (tuple(b['identity']),)
    _need(type(identities) is tuple and identities == expected and
          all(type(n) is int for triple in identities for n in triple), 'installed directories')
    _need(tuple(b['roots']) == approved and b['host_receipt'] == HOST and
          b['host'] == a['manifest'], 'approved software')


def activate(*, role, runtime, installation, peer_receipt, identities, approved, actual,
             link_bytes, index, files, route_bytes, independent, attest_loaded, attest_origins,
             process, original_code, review_bytes, catalog):
    """Fresh trusted bootstrap only. All actual identities come from this activation."""
    _need(_ONCE.acquire(False), 'used bootstrap')
    _installed(installation, peer_receipt, identities, approved)
    _need(_sha(link_bytes) == LINK and _sha(original_code) == ORIGINAL and
          _sha(review_bytes) == REVIEW, 'software inputs')
    link = ModuleType('link_q5')
    exec(compile(link_bytes, 'link_q5.py', 'exec', dont_inherit=True), vars(link))
    graph = link.connect(role=role, runtime=runtime, installation=installation, index=index,
        files=files, route_bytes=route_bytes, approved=approved, actual=actual,
        independent=independent, attest_loaded=attest_loaded, attest_origins=attest_origins,
        process=process)
    h = graph[0]
    spec = inventory(h.ref, original_code, review_bytes)
    _need(type(catalog) is bytes and catalog == h.canon(spec), 'source catalog')
    return _Role(role, graph, spec, original_code, review_bytes, runtime)
