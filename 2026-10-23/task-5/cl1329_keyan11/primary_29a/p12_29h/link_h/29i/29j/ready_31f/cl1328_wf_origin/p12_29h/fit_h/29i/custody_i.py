"""Trusted original-process connection for the Wayformer-only P12 simulation.

No CLI, path argument, fixture flag, signing, release or result writer.  The trusted
host supplies a scoped capability. It must verify the current executable, process
isolation, whitelist and complete label-free writer provenance independently.
"""
from dataclasses import dataclass
import json
import os
import stat
import sys

from ... import wf29h as wf, wire29h as w
from .origins_i import ROUTE as R

SCOPE = 'P12-29I-Wayformer-WOMD-sim-only'
SCHEDULE = ('configuration','history-index','history','ledger-header','ledger-index','trajectory')
ROLES = ('stage','excluded') + SCHEDULE


def require(ok):
    w.need(ok, 'WF_OBJECT')


def process():
    import pwd, resource, socket
    w.need(socket.gethostname() == 'newslab-server-241' and
           os.getuid() == os.geteuid() != 0 and pwd.getpwuid(os.getuid()).pw_name == 'thsxw'
           and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize
           and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
           and resource.getrlimit(resource.RLIMIT_CORE)[0] == 0, 'WF_PROCESS')
    return os.getpid(), sys.executable


def sig(s):
    return s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns,s.st_mode
def _bytes(p):
    require(p.startswith('/') and all(z not in ('','.','..') for z in p.split('/')[1:]))
    parts=p.split('/')[1:]
    dirs=os.O_PATH|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC
    at=os.open('/',dirs)
    try:
        for part in parts[:-1]:
            nxt=os.open(part,dirs,dir_fd=at)
            os.close(at)
            at=nxt
        leaf=parts[-1]
        def stamp():
            s=os.stat(leaf,dir_fd=at,follow_symlinks=False)
            require(stat.S_ISREG(s.st_mode) and s.st_size>0)
            return sig(s)
        before=stamp()
        flags=os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK
        with os.fdopen(os.open(leaf,flags,dir_fd=at),'rb') as f:
            require(sig(os.fstat(f.fileno()))==before)
            b=f.read(before[2]+1)
            require(len(b)==before[2] and stamp()==before==sig(os.fstat(f.fileno())))
            return b
    finally:
        os.close(at)

def document(raw):
    return json.loads(raw.decode('utf8'), object_pairs_hook=w.unique,
                      parse_float=w.real, parse_constant=w.reject_number)


def _checked(path, expected):
    w.need(w.pin(expected), 'WF_PIN')
    data = _bytes(path)
    w.need(type(data) is bytes and w.sha(data) == expected, 'WF_DIGEST')
    return data


def verify_code():
    root = R['app'] + '/'
    m = document(_checked(root+'FILES.json', R['manifest_pin']))
    w.need(m['F.json'] == R['config_pin'] == R['pins']['F'], 'WF_CONFIG_REF')
    for name, pin in R['code'].items():
        key = 'wfledger/'+name+'.py'
        w.need(m[key] == pin, 'WF_SOURCE_REF')
        _checked(root+key, pin)
    # ledger.code_sha256 uses the package's top-level .py files in name order.
    # Use the original manifest, never enumerate a live directory.
    pairs = sorted((s.split('/')[1], h) for s,h in m.items() if s.startswith('wfledger/')
                   and s.count('/') == 1 and s.endswith('.py'))
    w.need(len(pairs) >= len(R['code']) and all(w.pin(h) for _,h in pairs), 'WF_SOURCE_SET')
    return w.sha(w.canon(pairs))


def identities(stage, excluded):
    """Only on full objects already cleared before access. No lookup in the mixed release."""
    n, holes, kept = wf.COUNTS[:3]
    lines, exceptions = stage.splitlines(), excluded.splitlines()
    w.need(len(lines) == n and len(exceptions) == holes, 'WF_CENSUS')
    gone = {}
    for raw in exceptions:
        r = document(raw)
        i, sid = r['superset_index'], r['scenario_id']
        w.need(type(i) is int and 0 <= i < n and i not in gone and w.uid(sid), 'WF_EXCLUSION')
        gone[i] = sid
    rows = []
    for i, raw in enumerate(lines):
        r = document(raw)
        sid, ego = r['scenario_id'], r['sdc_id']
        w.need(type(r['superset_index']) is int and r['superset_index'] == i and
               w.uid(sid) and w.uid(ego), 'WF_STAGE')
        w.need(i not in gone or gone[i] == sid, 'WF_EXCLUSION_PAIR')
        rows.append((i, sid, ego, 20, i in gone))
    full = [row[1] for row in rows]
    live = [row for row in rows if not row[4]]
    ids = tuple(row[1] for row in live)
    w.need(len(set(full)) == n and len(ids) == kept, 'WF_ORDER')
    ranks = {sid:i for i,sid in enumerate(sorted(full,key=str.encode))}
    store = {sid:i for i,sid in enumerate(sorted(ids,key=str.encode))}
    # Independent of ledger actions and the observed cache. wire.history_index
    # verifies the actual cache order and all four components against this pin.
    projected = [ids,[r[0] for r in live],[ranks[s] for s in ids],[store[s] for s in ids]]
    return w.Bound(R['pins']['F'],R['pins']['cache'],tuple(R['roots'][s] for s in w.SEEDS),
                   tuple(rows),tuple(gone.items()),w.sha(w.canon(projected,True)))


@dataclass(frozen=True, repr=False)
class Anchor:
    key: str
    superset_index: int
    lexical: int
    store: int
    center_id: str
    frame: int
    anchor_us: int
    window_id: str


def _anchors(raw, b):
    rows = document(raw)['windows']
    population = w.roster(b, wf.COUNTS)
    w.need(len(rows) == len(population), 'WF_CACHE_COUNT')
    position = {s:i for i,s in enumerate(sorted((v[0] for v in population),key=str.encode))}
    out = []
    for sid, ego, origin, rank in population:
        idx = position[sid]
        item = rows[idx]
        key = item['key']
        w.exact(key, 'recording_id anchor_us center_id', 'WF_KEY')
        wid = w.sha(w.canon(key))
        w.need(item['vehicle_day'] == key['recording_id'] == sid and key['center_id'] == ego and
               type(key['anchor_us']) is int and item['window_id'] == wid, 'WF_ANCHOR')
        out.append(Anchor(sid,origin,rank,idx,ego,20,key['anchor_us'],wid))
    w.need(len({v.window_id for v in out}) == len(out), 'WF_ANCHOR_UNIQUE')
    return tuple(out)


class _Parent:
    """Only wf.assemble may request members. The original caller owns the capability.

    take_scope(scope, pid, executable, lock, manifest, build, roles) verifies the
    actual isolated worker and release, not a historical administrative receipt.
    prove_whole(scope, role, id, sha, path) must decide *before open*, including
    extra fields, archive members, stage and exact original WF9 exclusion/build
    binding. It can rely on the verified writer and index chain without another
    copy of each digest. No permissive fallback, discovery or trial read.
    """
    def __init__(self, keeper):
        self.scope = keeper
        self.used = set()
        self.pending = self.binding = self.anchors = self.code = None
        self.attested = False
        self.expected = {}
        self.order = []

    def _permission(self, role, name, h, path):
        w.need(role in ROLES and name not in self.used and w.pin(h), 'WF_MEMBER')
        self.used.add(name)
        w.need(self.scope.prove_whole(SCOPE,role,name,h,path) is True, 'WF_PRIOR_WHOLE')

    def begin(self):
        w.need(self.binding is None and not self.used, 'WF_BEGIN')
        pid, executable = process()
        w.need(self.scope.take_scope(SCOPE,pid,executable,w.CODE_LOCK,R['manifest_pin'],
                                     R['build'],ROLES) is True, 'WF_SCOPE')
        self.code = verify_code()
        for n in ('stage','excluded'):
            self._permission(n, n, R['pins'][n], R['fixed'][n])
        self.binding = identities(*(_checked(R['fixed'][n],R['pins'][n])
                                     for n in ('stage','excluded')))
        self.expected['cache/INDEX.json'] = ('history-index',self.binding.cache_pin,R['fixed']['cache'])
        self.expected['F.json'] = ('configuration',self.binding.f_pin,R['fixed']['F'])
        self.order = ['cache/INDEX.json','F.json']
        return self.binding

    def attest_originals(self, b):
        w.need(not self.attested and self.binding is b and b is not None, 'WF_ORIGINAL')
        self.attested = True
        return True

    def prove_member(self, role, name, h):
        w.need(self.attested and self.pending is None, 'WF_SEQUENCE')
        order = len(self.used)-2
        if order < 8:
            w.need(order < len(self.order) and name == self.order[order], 'WF_DOCUMENT_ORDER')
            want, digest, path = self.expected[name]
            w.need((role,h) == (want,digest), 'WF_SOURCE')
        else:
            # wf29h._cell and wire29h.index_for validate the original cache and
            # index chain before any chunk. No caller-supplied path or basename.
            i, j = divmod(order-8,4)
            w.need(i < len(self.anchors), 'WF_INDEX')
            leaf = self.anchors[i].window_id + '.npz'
            if j == 0:
                want, member = 'history', 'cache/' + leaf
                path = R['fixed']['cache'].rsplit('/',1)[0] + '/' + leaf
            else:
                s = w.SEEDS[j-1]
                want, member = 'trajectory', s+'/ledger/'+leaf
                path = R['roots'][s] + '/' + leaf
            w.need((role,name) == (want,member), 'WF_CHUNK_ORDER')
        self._permission(role,name,h,path)
        self.pending = (role,name,h,path)
        return True

    def read_once(self, role, name, h):
        ticket, self.pending = self.pending, None
        w.need(ticket is not None and ticket[:3] == (role,name,h), 'WF_TICKET')
        raw = _checked(ticket[3], h)
        if role == 'history-index':
            self.anchors = _anchors(raw, self.binding)
        elif role == 'configuration':
            config = document(raw)
            for seed in w.SEEDS:
                v = config[seed]
                w.need(v['code'] == self.code and v['cache'] == self.binding.cache_pin and
                       v['path'] + '/ledger' == R['roots'][seed], 'WF_CONFIG')
                for kind in ('HEADER','INDEX'):
                    leaf = 'ledger/' + kind + '.json'
                    key = seed + '/' + leaf
                    self.order.append(key)
                    self.expected[key] = ('ledger-'+kind.lower(),v['header'][leaf],
                                          R['fixed'][seed[-2:]+'_'+kind])
        return raw


class Origin:
    """Pass origin.read_cell as the single measured read and origin as lazy F0 view.
    The physical IDs are available only after complete assembly. The generator
    independently owns its anchor convention, world definitions and simulated bank.
    """
    cell = 'Wayformer'
    name = 'F0'
    columns = wf.COLUMNS

    def __init__(self, keeper):
        self._keeper = keeper
        self._anchors = None

    @property
    def anchors(self):
        w.need(self._anchors is not None, 'WF_UNREADY')
        return self._anchors

    @property
    def axis(self):
        return tuple(x.key for x in self.anchors)

    @property
    def pins(self):
        return tuple(x.window_id for x in self.anchors)

    def read_cell(self):
        keeper, self._keeper = self._keeper, None
        w.need(keeper is not None, 'WF_CONSUMED')
        try:
            parent = _Parent(keeper)
            data = wf.assemble(parent.begin(), parent)
            w.need(parent.pending is None and len(parent.used) == 10 + 4*wf.COUNTS[2]
                   and tuple(x.key for x in parent.anchors) == data['axis'], 'WF_CLOSURE')
            self._anchors = parent.anchors
            return data
        except w.Hold:
            raise
        except Exception:
            raise w.Hold('WF_SOURCE') from None
