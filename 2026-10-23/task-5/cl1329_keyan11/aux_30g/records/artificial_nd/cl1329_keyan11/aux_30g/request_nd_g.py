"""A04 30G. Single cell, in the original custodian's Python process.

The input is an already authorized in-memory projection. No reader, issue,
network, persistence or printing. Scope, proof and per-field offers MUST come
from the original independent authority. Never derive them from this table.
"""
from dataclasses import replace
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import sys

CELL = ('WOMD', 'NDPNet', 'F0-29')
CODE = (
    ("cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py", "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"),
    ("cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/records/sources.txt", "e9ea918e6aa46fc7432531e49d8a693ddea5d5743c3e5d67caeaf1e838525705"),
    ("cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py", "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"),
    ("cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/records/sources.txt", "8f2365d56f32a82841a283db92665d436c19cee8a6bfa3cfbbde9d37888c9988"),
    ("cl1329_keyan11/range_a04_28d_distance/history_d1.py", "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"),
    ("cl1329_keyan11/range_a04_28d_distance/summary_d1.py", "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"),
    ("cl1329_keyan11/range_a04_28e/counts_e.py", "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"),
    ("cl1329_keyan11/range_a04_28h/route_h.py", "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"),
    ("cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py", "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"),
    ("cl1329_keyan11/range_a04_28h/adapt_h.py", "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"),
)


def need(ok, tag):
    if not ok:
        raise ValueError(tag)


def software():
    """Keep the original module instances and the Q7/Q5 manifest layout."""
    root = Path(__file__).resolve().parents[2]
    start = root / CODE[0][0]
    for name, pin in CODE:
        f = root / name
        need(sha256(f.read_bytes()).hexdigest() == pin, 'software-lock')
        if f.suffix == '.py' and f.stem in sys.modules:
            need(Path(sys.modules[f.stem].__file__).resolve() == f, 'module-instance')
    old = sys.path[:]
    try:
        sys.path.insert(0, str(start.parent))
        q7 = import_module(start.stem)
        need(Path(q7.__file__).resolve() == start, 'q7')
    finally:
        sys.path[:] = old
    return q7


def _slice(r, table1, chosen):
    # No access to common, ten-layer, other-model, fine-result or arm tables.
    need(type(table1) is dict and set(table1) == {'objects','speed_mps','status','models'}, 'table-only')
    axes = r.COARSE + r.FINE
    speeds = ('[0,0.5)','[0.5,5)','[5,inf)','missing')
    for header, expected in (('objects', axes), ('status', r.STATUS), ('speed_mps', speeds)):
        seq = table1[header]
        need(type(seq) in (list,tuple) and tuple(seq) == expected, 'header-'+header)
    models = table1['models']
    need(type(models) is dict and set(models) == {CELL[1]}, 'single-model')
    cube = models[CELL[1]]
    need(type(cube) is list and len(cube) == len(axes), 'object-axis')
    values = {}
    for key, source, path in chosen:
        if source != 'A32':
            continue
        _, model, axis, state = path.split('.')
        need(model == CELL[1] and key == 'count.'+axis+'.'+state, 'identity')
        row = cube[axes.index(axis)]
        need(type(row) is list and len(row) == len(r.STATUS), 'status-axis')
        vector = row[r.STATUS.index(state)]
        need(type(vector) is list and len(vector) == 4 and
             all(type(v) is int and v >= 0 for v in vector), 'window-count')
        values[key] = vector[:]
    return values


def receive(target, source, proof, offers=(), *, table1=None, reused=None,
            base=None, increment=None, status=None, original=None, intake=None):
    """Return (Q7 Result, checked reused values) within the same custody boundary.

    table1: isolated native header plus models containing this model only.
    reused: alternatively already isolated values keyed by the original logical
    names, or other original offers. A missing vector never counts as verified.
    Only pass original + intake for an independently authorized remaining layer.
    """
    need((target.domain,target.model,target.view) == CELL, 'cell')
    port = software().bind(target,source,proof,offers=offers,status=status)
    r = port.route
    need((original is None) == (intake is None), 'independent-contract')
    if reused is None:
        reused = {}
    need(type(reused) is dict, 'projected-values')
    effective = proof
    if intake is not None:
        if type(intake) is port.wrapper:
            need(intake.scope == source, 'intake-scope')
            packet = intake.inputs
        else:
            packet = intake
        need(type(packet) is tuple and len(packet) == 3 and packet[0] == original,
             'intake-contract')
        if any(m.legal is None for m in packet[2]):
            effective = replace(proof, legal_basis=False)
    choice = r.choose(target,effective,offers)
    saved = dict(reused)
    if table1 is not None:
        newly = _slice(r,table1,choice.reuse)
        need(not (newly.keys() & saved.keys()), 'one-projection')
        saved.update(newly)
    need(saved.keys() <= {k for k,_,_ in choice.reuse}, 'selected-only')
    port = replace(port, reused=saved)
    if intake is None:
        result = port.prior(base=base,increment=increment)
    else:
        result = port.returned(original,intake,base=base,increment=increment)
    need(saved.keys() <= set(result.reuse) - set(result.unchecked_reuse), 'checked')
    return result, saved
