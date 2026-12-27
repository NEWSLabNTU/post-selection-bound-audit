"""PC-only glue for a single WF phase. No CLI, SSH creation or role issuance.

The trusted PC caller authenticates this adapter and the independently approved
public spec before entry. The original registrar remains the only issuer of
consume_once and the original owner of any failure, including context exit.
"""
import hashlib
import importlib.util
from pathlib import Path
from contextlib import contextmanager

BASE = Path(__file__).resolve().parents[1]
T5 = BASE.parents[1]
PC = {
    'wire13': (BASE / 'pc13/wire13.py', '7f3681a5be15d8a41793d9bd4fa5266becb0701e3e524068b880f9a75112be67'),
    'custody': (T5 / 'cl1330_keyan10/wf/approval22/service_pc01/custody.py',
                '78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932'),
    'relay30': (BASE / 'r2/relay30.py', '93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e'),
}
ENDPOINTS = {
    'pc13/ends13.py': 'b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6',
    'service241/bootstrap241.py': 'e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0',
    'service241/dependencies24.py': 'c446ea37020f75a89d03f70f9f2a1233270fd18aaf3acba7730beaf170c12acf',
    'service142/dependencies142.py': '16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46',
    'r2/phase.py': '0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa',
    'r2/endpoint142.py': '6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c',
    'r2/bind241_r4.py': '6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e',
}


def _check(ok):
    if not ok:
        raise ValueError('WF PC binding mismatch')


def _bytes(path, expected):
    _check(path.resolve(strict=True) == path)
    data = path.read_bytes()
    _check(hashlib.sha256(data).hexdigest() == expected)
    return data


def sources():
    # Compare local endpoint sources only. The PC never imports either peer.
    for name, pin in ENDPOINTS.items():
        _bytes(BASE / name, pin)
    return {name: _bytes(path, pin) for name, (path, pin) in PC.items()}


def _module(name, data):
    path = PC[name][0]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    exec(compile(data, str(path), 'exec', dont_inherit=True), vars(mod))
    return mod


def relay_one(registrar, approved_spec):
    """One original registrar, one separately authenticated spec, one session digest."""
    raw = sources()
    w, c, r = (_module(k, raw[k]) for k in ('wire13', 'custody', 'relay30'))
    spec = r.validate(approved_spec)
    stage, expected = spec['stage'], r.wire(spec)

    class Bound:
        @contextmanager
        def consume_once(self, requested):
            _check(requested == stage)
            closed = False
            with registrar.consume_once(requested) as live:
                _check(r.wire(r.validate(live.spec)) == expected)
                yield live
                closed = True
            _check(closed)

    return w.Single(Bound(), c, r, stage).run()
