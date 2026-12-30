"""P09 writer only. Controlled in-process entry for an authenticated custodian.

Supply the exact public software bytes in a clean, dedicated interpreter.
The custodian owns interpreter/dependency and deployment authentication,
the irreversible directory assignment, external identities, revocation,
the original producer and the independent read channel. No service discovery.
"""
from hashlib import sha256
import json
import sys
from threading import Lock
from types import MappingProxyType, ModuleType, SimpleNamespace as NS


MANIFEST = '34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7'
_INIT = Lock()


class Hold(RuntimeError):
    pass


def require(ok, label):
    if not ok:
        raise Hold(label)


def _digest(raw):
    require(type(raw) is bytes, 'software bytes')
    return sha256(raw).hexdigest()


def verify(manifest, members):
    """No application imports. Member names are bundle keys, never path requests."""
    require(_digest(manifest) == MANIFEST, 'manifest')
    plan = json.loads(manifest)
    require(type(members) is dict and all(type(k) is str for k in members), 'members')
    copy = members.copy()
    rows = [plan['versions']] + plan['modules']
    require(len(copy) == len(rows) and set(copy) == {r['member'] for r in rows}, 'inventory')
    for r in rows:
        require(_digest(copy[r['member']]) == r['sha256'], 'member digest')
    legacy = json.loads(copy[plan['versions']['member']])
    require(legacy == {r['role']: {'path': r['source'], 'sha256': r['sha256']}
                       for r in plan['modules'] if r['origin'] == 'VERSIONS.json'}, 'versions')
    return plan, MappingProxyType(copy)


def _publish(name, package=False):
    require(name not in sys.modules, 'occupied module')
    parent, _, leaf = name.rpartition('.')
    obj = ModuleType(name)
    obj.__package__ = name if package else parent
    if package:
        obj.__path__ = []
    if parent:
        space = vars(sys.modules[parent])
        require(leaf not in space, 'occupied alias')
        space[leaf] = obj
    sys.modules[name] = obj
    return obj


def load(manifest, members):
    """One cold load per process. Never repair or re-use a partial load."""
    require(_INIT.acquire(blocking=False), 'loader spent')
    plan, fixed = verify(manifest, members)
    keys = plan['packages'] + [r['module'] for r in plan['modules']]
    require(len(set(keys)) == len(keys) and not any(n in sys.modules for n in keys),
            'occupied module')
    # Compile exactly the authenticated buffers. No project pathname is opened.
    code = [(row, compile(fixed[row['member']], row['member'], 'exec', dont_inherit=True))
            for row in plan['modules']]
    for name in plan['packages']:
        _publish(name, True)
    mods = {}
    for row, unit in code:
        obj = _publish(row['module'])
        obj.__file__ = row['member']
        exec(unit, vars(obj))
        mods[row['role']] = obj
    require(all(sys.modules[r['module']] is mods[r['role']] for r in plan['modules']),
            'module replacement')
    return _assemble(plan, mods, fixed[plan['versions']['member']])


def _assemble(plan, m, versions):
    """Pin aliases consumed by the original writer and the two different cores."""
    api, service = m['host29h'], m['service_link']
    day, sec = m['wf.r2.day_bands'], m['wf.secondary22.secondary_r2']
    lib = NS(**{r['slot'][4:]: m[r['role']] for r in plan['modules']
                if r['slot'].startswith('lib.')})
    inputs = {r['slot'][12:]: m[r['role']] for r in plan['modules']
              if r['slot'].startswith('site.inputs.')}
    require(api.service is service and api.connect29 is m['connect29']
            and api.resource29g is m['resource29g']
            and api.resource29g.old is m['budget29d_py39']
            and api.LengthMeter is m['writer29d_py39'].LengthMeter
            and api.connect29.Writer is m['file29'].Writer
            and api.pack is m['file29'].pack, 'writer imports')
    require(m['host'].adapter is m['adapter'] and m['host'].join22 is m['join22']
            and m['host'].a13_r2 is m['a13_r2']
            and m['join22'].FullSink is m['fullpass'].FullSink
            and lib.bands.v2 is sec and lib.bands.day is m['host'].day is day
            and lib.bands.stat is m['adapter'].stat is m['wf.r2.stat_inference']
            and sec.pa is m['adapter'].pa is m['wf.r2.postlabel_analysis']
            and inputs['core'].ref is m['cl474_core']
            and inputs['core'].ref.C is m['cl240_core']
            and inputs['core'].ref.C is not lib.core, 'host imports')
    ids = {r['role']: r['sha256'] for r in plan['modules']}
    require(tuple(plan['external']) == service.EXTERNAL and
            api.HOST == ids['host'] and api.P7 == ids['p7'] and
            service.VERSIONS == _digest(versions), 'host versions')
    return _Session(api, lib, versions, inputs,
                    {k:(m[k], ids[k]) for k in ('host','p7')})


class _Lease:
    """Wrap the single existing physical lease, never acquire a second one."""
    def __init__(self, physical, owner):
        self.physical, self.owner = physical, owner

    @property
    def binding(self):
        return self.physical.binding

    def valid(self, binding, stage):
        require(self.owner.lease == 'HELD', 'not held')
        ok = self.physical.valid(binding, stage)
        if stage == 'install' and ok is True:
            self.owner._installed = True
        return ok

    def release(self):
        require(self.owner.lease == 'HELD', 'release consumed')
        self.owner.lease = 'RELEASE_UNKNOWN'
        self.physical.release()
        self.owner.lease = 'RELEASED'


class _Session:
    """One use. Only the original writer can create the attempt and bodies."""
    def __init__(self, api, lib, versions, inputs, installed):
        self._lib, self._versions = lib, versions
        self._inputs, self._installed_modules = inputs, installed
        self._lane = api.Host241()
        self._once = Lock()
        self._installed = False
        self.state, self.lease, self.stream = 'NEW', 'NOT_ENTERED', 'NOT_STARTED'
        # These are constructors only. Supply independently authenticated values.
        self.Binding = api.service.Binding
        self.Scope = lib.parent.Scope
        self.Assignment = api.Assignment
        self.Shape = api.resource29g.old.Shape

    def status(self):
        h = self._lane
        return dict(state=self.state, lease=self.lease, stream=self.stream,
                    host=h.state, last_confirmed=h.last_confirmed,
                    pending=h.pending, last_witness=h.last_witness)

    def run_once(self, *, order, observed, scope, packs, day, services, producer,
                 current, reader, host_budget, read_budget):
        """All inputs held in the original domain. No fallback, discovery or resume.

        The authenticated producer owns position(order) and emit(push) under the
        same generation lock. Position is the number already dispatched before
        capture. The provider must exclude any other consumer until release.
        """
        require(self._once.acquire(blocking=False), 'session spent')
        self.state = 'CHECKING'
        h = self._lane
        try:
            require(type(order) is self.Assignment and type(scope) is self.Scope and
                    type(order.shape) is self.Shape and type(observed) is self.Binding and
                    type(order.binding) is self.Binding, 'loader types')
            require(callable(current) and callable(producer.position) and
                    callable(producer.emit) and callable(services.enter), 'provider')
            require(callable(services.encode) and callable(services.ret.save) and
                    callable(services.means.save) and callable(services.check_saved) and
                    callable(services.predictions.check) and callable(services.open_new) and
                    callable(services.open_means), 'service ports')

            def fresh():
                offset = producer.position(order)
                require(type(offset) is int and offset == 0, 'late producer')

            def guard(assigned, stage, bill):
                require(assigned is order and self.state == 'BOUND', 'order')
                require(current(assigned, stage, bill) is True, 'withdrawn')
                if stage in ('before_attempt', 'enter', 'install'):
                    fresh()
                return True

            def enter(sc):
                require(sc is scope and self.lease == 'NOT_ENTERED', 'lease spent')
                self.lease = 'ENTER_UNKNOWN'
                physical = services.enter(sc)
                self.lease = 'HELD'
                return _Lease(physical, self)

            def stream(push):
                require(self.lease == 'HELD' and self._installed and
                        self.stream == 'NOT_STARTED', 'capture not installed')
                fresh()
                self.stream = 'DISPATCHING'
                count = 0
                def accept(*args, **kw):
                    nonlocal count
                    require(self.stream == 'DISPATCHING' and self.lease == 'HELD', 'closed stream')
                    self.stream = 'PUSH_UNKNOWN'
                    push(*args, **kw)
                    count += 1
                    self.stream = 'DISPATCHING'
                try:
                    producer.emit(accept)
                    require(self.stream == 'DISPATCHING' and count == order.shape.windows,
                            'incomplete stream')
                    self.stream = 'DRAINED'
                except BaseException:
                    self.stream = 'HOLD'
                    raise

            # Input references only. The two rosters and two cores stay distinct.
            args = services.inputs
            fields = ('comparison','actual','roster','exposure_bytes','exposure_sha')
            supplied = NS(**self._inputs, **{k:getattr(args,k) for k in fields})
            ports = ('identity','encode','ret','means','check_saved','predictions',
                     'open_new','open_means','scale')
            site = NS(inputs=supplied, enter=enter, host=self._installed_modules['host'][0],
                      p7=self._installed_modules['p7'][0],
                      **{k:getattr(services,k) for k in ports})
            self.state = 'BOUND'
            result = h.use(self._lib,scope,packs,day,self._versions,observed,site,stream,
                           order=order,current=guard,installed=self._installed_modules,
                           reader=reader,host_budget=host_budget,read_budget=read_budget)
            require(h.state == 'RETURNED' and h.pending is None and
                    h.last_confirmed == 'bilateral' and h.last_witness == 'meter.returned'
                    and self.stream == 'DRAINED' and self.lease == 'RELEASED',
                    'incomplete confirmation')
            self.state = 'RETURNED'
            return result
        except BaseException:
            self.state = 'HOLD'
            raise
