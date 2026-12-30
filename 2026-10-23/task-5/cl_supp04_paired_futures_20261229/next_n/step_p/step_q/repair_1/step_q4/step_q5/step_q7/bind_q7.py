"""A04 29Q7. In-process calls after original custody, with no data I/O.
Only independent source bindings from the current authorized batch are valid.
The caller retains all original evidence and controls any subsequent release.
"""
from dataclasses import dataclass, replace
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import sys


_ROUTES = {
    ('WOMD','AutoBot'): 'intake',
    ('WOMD','NDPNet'): 'intake',
    ('WOMD','Wayformer'): 'tuple',
    ('WOMD','MTR'): 'mtr',
    ('WOMD','DenseTNT'): 'formal_b',
    ('nuPlan_dev','AutoBot'): 'intake',
    ('nuPlan_dev','Wayformer'): 'development_batch',
    ('nuPlan_dev','MTR'): 'tuple',
}
_MANIFEST = 'e9ea918e6aa46fc7432531e49d8a693ddea5d5743c3e5d67caeaf1e838525705'


def _need(ok, code):
    if not ok:
        raise ValueError(code)


def _modules(kind):
    """Resolve the original module instances in a single-threaded import phase."""
    root=Path(__file__).resolve().parent
    manifest=(root/'records'/'sources.txt').read_bytes()
    _need(sha256(manifest).hexdigest()==_MANIFEST,'manifest')
    lines=manifest.decode('utf8').splitlines()
    picks=[21,24,30,16 if kind=='mtr' else 11]
    if kind=='intake':
        picks.append(43)
    elif kind=='development_batch':
        picks.append(44)
    paths={}
    for i in picks:
        name,digest=lines[i-1].split()
        p=root.parents[7]/name
        _need(sha256(p.read_bytes()).hexdigest()==digest,'module-digest')
        paths[i]=p
    old=sys.path[:]
    try:
        sys.path[:0]=list(dict.fromkeys(str(p.parent) for p in paths.values()))
        mods={}
        for i,p in paths.items():
            mod=import_module(p.stem)
            _need(Path(mod.__file__).resolve()==p.resolve(),'module-location')
            mods[i]=mod
        return mods
    finally:
        sys.path[:]=old


def _no_demo(v):
    # These explicit legacy fixture markers are never production evidence.
    # Absence of a marker is not authentication.
    _need(not (isinstance(v,str) and v.startswith(('toy:', 'paper-'))),'fixture-input')


def _original(c):
    for ref in c.ordered:
        for value in (ref.key,ref.ego,ref.recording,ref.vehicle_day,*ref.roster):
            _no_demo(value)


@dataclass(frozen=True)
class Endpoint:
    kind: str
    target: object
    source: object
    proof: object
    offers: tuple
    reused: object
    status: object
    implementation: object
    wrapper: object
    checker: object
    route: object

    def prior(self, *, base=None, increment=None):
        """All cells. Reconcile existing common aggregates or offers, no reader call."""
        return self.checker(self.target,self.proof,source=self.source,offers=self.offers,
                            reused=self.reused,status=self.status,base=base,increment=increment)

    def mtr_result(self, native):
        """Only an existing MTR Result, including its pending and gap sidecar."""
        _need(self.kind=='mtr','mtr-only')
        return self.implementation.receive(native,self.target,self.source,self.proof,
                                           self.offers,reused=self.reused,status=self.status)

    def mtr_batch(self, batch):
        """Only for a new MTR handoff from the authorized, isolated projection."""
        _need(self.kind=='mtr','mtr-only')
        self.route.exact(batch,self.implementation.producer.Batch)
        _need(batch.scope==self.source,'batch-scope')
        for ref in batch.original.ordered:
            for value in (ref.key,ref.scene,ref.ego,*ref.roster):
                _no_demo(value)
        return self.implementation.mtr(self.target,self.proof,batch,self.offers,
                                       reused=self.reused,status=self.status)

    def _send(self, original, inputs, base, increment):
        return self.implementation.summarize(self.target,self.source,self.proof,original,inputs,
                    offers=self.offers,reused=self.reused,status=self.status,
                    base=base,increment=increment)

    def returned(self, original, packet, *, base=None, increment=None):
        """The independent Contract is supplied by the original receiver.
        Do not obtain it by copying or unwrapping packet. Keep packet locally.
        """
        _need(self.kind!='mtr','use-mtr-result')
        self.route.exact(original,self.implementation.history.Contract)
        _original(original)
        if self.kind=='intake' and type(packet) is not tuple:
            self.route.exact(packet,self.wrapper)
            _need(packet.scope==self.source,'intake-scope')
            inputs=packet.inputs
            _need(inputs is not None,'intake-missing')
            _need(type(inputs) is tuple and len(inputs)==3,'intake-return')
            # The intake preserves known menus when some evidence is missing.
            # Check the downgrade, retain the independent upstream proof. Q5
            # derives the same effective proof when routing eligible fields.
            effective=self.proof
            if any(m.legal is None for m in inputs[2]):
                effective=replace(effective,legal_basis=False)
            _need(packet.proof==effective,'intake-proof')
            gaps=self.route.absent(effective)
            if any(w.anchor_mps is None for w in inputs[1]):
                gaps+=('missing-speed',)
            _need(packet.gaps==gaps,'intake-gaps')
        elif self.kind=='development_batch' and type(packet) is not tuple:
            self.route.exact(packet,self.wrapper)
            inputs=packet.inputs()
            _need(packet.eligible_keys==tuple(m.key for m in inputs[2] if m.legal) and
                  packet.unknown_keys==tuple(m.key for m in inputs[2] if m.legal is None),
                  'batch-index')
        else:
            # Includes a previously converted B triple. No re-projection.
            inputs=packet
        _need(type(inputs) is tuple and len(inputs)==3,'tuple-return')
        _need(inputs[0]==original,'return-contract')
        return self._send(original,inputs,base,increment)

    def formal_b(self, original, index, rows, *, base=None, increment=None):
        """Independently authorized BOrder plus already isolated native Slice tuple."""
        _need(self.kind=='formal_b','B-only')
        self.route.exact(original,self.implementation.history.Contract)
        _original(original)
        _no_demo(index.batch)
        _no_demo(index.history_origin)
        inputs=self.implementation.convert_b(self.target,self.source,self.proof,original,index,rows)
        return self._send(original,inputs,base,increment)


def bind(target,source,proof,*,offers=(),reused=None,status=None):
    """Use original route_h objects. No assumed batch, default order or evidence."""
    kind=_ROUTES.get((target.domain,target.model))
    _need(kind is not None,'cell')
    mods=_modules(kind)
    route=mods[24]
    route.validate(target)
    route.validate(source)
    _need(source==target,'source-scope')
    route.absent(proof)
    if kind=='mtr':
        impl=mods[16].load_port('MTR')
    else:
        impl=mods[11].link(dense=kind=='formal_b')
        if kind=='formal_b':
            _need(target!=impl.native.SCOPE,'fixture-scope')
            _need(target.view=='F0-29','B-view')
    wrapper=(mods[43].Intake if kind=='intake' else
             mods[44].Batch if kind=='development_batch' else None)
    return Endpoint(kind,target,source,proof,offers,reused,status,
                    impl,wrapper,mods[30].check_cell,route)

