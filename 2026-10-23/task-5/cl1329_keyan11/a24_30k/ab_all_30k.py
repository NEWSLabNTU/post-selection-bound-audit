"""30K item 3. AutoBot WOMD F0, six new all-window aggregates only.

Call in the original trusted process after the operator admits this purpose.
The receiver supplies its authenticated Scope, Proof and *final* ordered axis.
The holder supplies the separately admitted original Scope, config bytes and
two exact entries (purpose, scope, role, path, pin) under the existing lock.
No authority is minted here. Never derive either witness from the checked CSVs.
"""
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import sys

SOFTWARE = (
    ("route_h", "cl1329_keyan11/range_a04_28h/route_h.py", "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"),
    ("table2", "cl1329_keyan11/four_tables_28f/table2.py", "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"),
    ("extensions", "cl1329_keyan11/four_tables_28f/extensions.py", "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"),
    ("womdr", "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/__init__.py", "4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee"),
    ("womdr.common", "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py", "01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4"),
    ("womdr.inputs", "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py", "9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99"),
    ("read_ab_a04_all_30j", "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py", "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"),
    ("check_cell_q", "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py", "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"),
)


class Hold(ValueError):
    pass


def need(ok, reason):
    if not ok:
        raise Hold(reason)


def software():
    """Original T5-relative layout. Call during the single-threaded import phase."""
    root = Path(__file__).resolve().parents[2]
    paths = {}
    for name, rel, digest in SOFTWARE:
        path = root / rel
        need(path.resolve(strict=True) == path and sha256(path.read_bytes()).hexdigest() == digest,
             "software")
        if name in sys.modules:
            need(Path(sys.modules[name].__file__).resolve() == path, "module")
        paths[name] = path
    old = sys.path[:]
    try:
        sys.path[:0] = list(dict.fromkeys(
            str(p.parent.parent if name == "womdr" else p.parent)
            for name, p in paths.items() if "." not in name
        ))
        for name, path in paths.items():
            need(Path(import_module(name).__file__).resolve() == path, "module")
    finally:
        sys.path[:] = old
    return tuple(sys.modules[name] for name in
                 ("route_h", "womdr.common", "read_ab_a04_all_30j", "check_cell_q"))


def axis(rows, common):
    """Rows already in original evaluated order. Never sort, filter or infer membership.

    Accept an independently held (scenario, superset index) projection, or the
    original R4 three-tuple with fold. Always compute the registered fold afresh.
    """
    need(type(rows) is tuple and rows, "missing-axis")
    out, seen, last = [], set(), -1
    for row in rows:
        need(type(row) is tuple and len(row) in (2, 3) and len(row) == len(rows[0]),
             "axis-schema")
        key, index = row[:2]
        need(type(key) is str and key and key not in seen, "key")
        need(type(index) is int and index > last, "index-order")
        f = common.fold_of(key)
        if len(row) == 3:
            need(type(row[2]) is int and row[2] == f, "fold")
        seen.add(key)
        last = index
        out.append((key, index, f))
    return tuple(out)


def prepare(modules, target, source, proof, independent_rows, admissions):
    route, common, reader, checker = modules
    route.validate(target)
    route.validate(source)
    need(source == target and (target.domain, target.model, target.view) ==
         ("WOMD", "AutoBot", "F0"), "scope")
    need(not reader.REQUIRED_PROOF.intersection(route.absent(proof)), "proof")
    expected = axis(independent_rows, common)
    # The two existing holder decisions are inputs, not copies of reader.specs().
    need(type(admissions) is tuple and len(admissions) == 2, "admission-count")
    authorized = {}
    for entry in admissions:
        need(type(entry) is tuple and len(entry) == 5, "admission-shape")
        purpose, scope, role, path, pin = entry
        route.validate(scope)
        need(type(purpose) is str and purpose == reader.PURPOSE and scope == target,
             "admission-scope")
        need(type(role) is str and role in ("history", "folds") and role not in authorized,
             "admission-role")
        need(type(path) is str and path and type(pin) is str and pin, "admission-member")
        authorized[role] = entry

    def match_existing_admission(purpose, scope, role, path, pin):
        return authorized.get(role) == (purpose, scope, role, path, pin)

    return expected, match_existing_admission


def checked(modules, counts, n):
    route, common, reader, checker = modules
    keys = tuple("count." + name + ".all" for name in route.COARSE + route.FINE)
    checker.keys(counts, keys)
    for name in keys:
        checker.vector(counts[name])
    checker.cross_checks(counts, False)
    need(sum(sum(counts[k]) for k in keys[:3]) == n, "full-window-total")
    return counts


def receive(config_bytes, target, source, proof, independent_rows, admissions):
    """One original reader call. No extra business reads, printing, write or dispatch."""
    modules = software()
    expected, check = prepare(modules, target, source, proof, independent_rows, admissions)
    counts = modules[2].run(config_bytes, target, proof, expected, check)
    return checked(modules, counts, len(expected))
