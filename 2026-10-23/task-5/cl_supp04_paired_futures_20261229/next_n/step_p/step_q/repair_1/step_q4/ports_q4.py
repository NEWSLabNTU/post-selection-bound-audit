"""A04, two independent in-memory producer ports. No data loading or export.
Use load_port('MTR') or load_port('DenseTNT') in a local single-threaded import phase.
Only the documented ordinary source files are imported. The DenseTNT port is toy-only.
"""
from dataclasses import dataclass
import hashlib
from importlib import import_module
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent
_T5 = _ROOT.parents[5]
_SOURCE_HASH = 'f28b9acfdeec5795ad773a4accc855b276bcfc36857729a76ca9c72392327ce5'


def _need(cond, code):
    if not cond:
        raise ValueError(code)


def _read(path, digest):
    body = path.read_bytes()
    _need(hashlib.sha256(body).hexdigest() == digest, 'module-digest')
    return body


@dataclass(frozen=True)
class Delivery:
    native: object        # original MTR Result or DenseTNT aggregate bytes
    checked: object       # original checker result, None for MTR with no delta


@dataclass(frozen=True)
class Port:
    model: str
    producer: object
    checker: object
    route: object
    adapter: object

    def _scope(self, target, source):
        self.route.validate(target)
        self.route.validate(source)
        _need((target.domain, target.model) == ('WOMD', self.model), 'port-model')
        _need(source == target, 'port-scope')
        if self.model == 'DenseTNT':
            _need(target == self.producer.SCOPE, 'formal-B-fixture')

    def receive(self, native, target, source, proof, offers=(), *, reused=None, status=None):
        """Consume an in-process return without re-running either producer.
        Preserve native missing-input notices separately from numerical checks.
        """
        self._scope(target, source)
        if self.model == 'MTR':
            self.route.exact(native, self.producer.Result)
            payload = native.delta
            if payload is None:
                return Delivery(native, None)
        else:
            payload = native
        _need(type(payload) is bytes, 'native-bytes')
        result = self.checker.check_cell(target, proof, source=source, offers=offers,
                                         delta=payload, reused=reused, status=status)
        if self.model == 'MTR':
            _need((native.reused, native.pending) == (result.reuse, result.pending),
                  'port-selection')
            _need(not result.missing, 'incomplete-delta')
        return Delivery(native, result)

    def mtr(self, target, proof, batch, offers=(), *, reused=None, status=None):
        """batch is the original connect_l.Batch with an independent source scope."""
        _need(self.model == 'MTR', 'port-model')
        self.route.exact(batch, self.producer.Batch)
        self._scope(target, batch.scope)
        native = self.producer.connect(target, proof, offers, batch)
        return self.receive(native, target, batch.scope, proof, offers, reused=reused, status=status)

    def dense(self, source, proof, authority, rows, offers=(), *, reused=None, status=None):
        """Original dense_port.Authority and original-order tuple of dense_join_l.Slice."""
        _need(self.model == 'DenseTNT', 'port-model')
        target = self.producer.SCOPE
        self._scope(target, source)
        native = self.producer.connect(proof, authority, rows, offers)
        return self.receive(native, target, source, proof, offers, reused=reused, status=status)


def load_port(model):
    """Bind only the model requested. An imported module from another path is an error."""
    _need(model in ('MTR', 'DenseTNT'), 'port-model')
    lines = _read(_ROOT/'records'/'sources.txt', _SOURCE_HASH).decode('utf8').splitlines()
    chosen = [23,24,25,26,32] + ([29,30,27] if model == 'MTR' else [31,28])
    targets = {}
    for i in chosen:
        name, digest = lines[i-1].split()
        path = _T5/name
        _read(path, digest)
        targets[path.stem] = path
    previous = sys.path[:]
    try:
        sys.path[:0] = list(dict.fromkeys(str(p.parent) for p in targets.values()))
        mods = {}
        for name, path in targets.items():
            mod = import_module(name)
            _need(Path(mod.__file__).resolve() == path.resolve(), 'module-location')
            mods[name] = mod
        if model == 'MTR':
            api = mods['wiring_l'].link()
            _need(api is mods['connect_l'], 'wiring')
            adapter = mods['mtr_projection_h']
        else:
            api, adapter = mods['dense_join_l'], mods['dense_port']
        return Port(model, api, mods['check_cell_q'], mods['route_h'], adapter)
    finally:
        sys.path[:] = previous

