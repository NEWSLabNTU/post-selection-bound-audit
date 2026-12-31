"""Holder-side WF_COMMON_31F write, using the already bound wf16 modules."""
import math

import numpy as np

from ..wire29h import SEEDS, need


_ROW = set(("key fold loss_mm m h nh q e qmin excess delta band Sfield a b c "
            "S CG N6 C Sdonor H S-H CG-H N6-H HA HR SA SR near distance first second "
            "hit closed pick fired ownSize otherSize missing common A0 parallel perp "
            "noaxis mirror").split())
_ROW.update(a + "." + b for a in ("S", "G", "N6", "C", "donor", "SG")
            for b in ("distance", "aim", "gap"))
_ROW.update(a + b for a in ("mh", "m", "h", "none") for b in ("Count", "s", "g", "diff"))
_ROW.update(a + b for a in ("G", "N")
            for b in ("all", "on", "off", "change", "upper", "SCount", "OCount", "bothCount"))
_ROW.update(a + b for a in ("D", "T")
            for b in ("ownlen", "ownL", "ownR", "otherlen", "otherL", "otherR"))
_LOSS = set("B V W J joint F CG S N6 C W1 W2 W3 fine_B fine_V fine_W fine_J fine_joint".split())
_DIRECT = ("C", "CG", "N1", "N2", "N3", "N4", "N5", "N6")
_QR = set(("repl fold present id_Q id_common id_near id_pool "
           "Q_mm R_mm QR_mm Q_near_pre_mm Q_pool_pre_mm "
           "Q R Q_act R_act shape_limit second_limit pool_on").split())


def _project(seed, part):
    # Do not serialize the rest of out, any fold snapshot, or any full-window object.
    need(set(part) == {"seed", "axis", "rows", "choices", "gate_sources", "qr"}
         and part["seed"] == seed, "WF_PROTECTED_PART")
    axis = part["axis"]
    need(all(type(k) is str and type(f) is int and type(m) is bool
             for k, f, m in axis), "WF_PROTECTED_AXIS")
    gates = part["gate_sources"]
    need(set(gates) == {"S", "CG", "N6"}
         and gates["S"] in ("unavailable", "count", "reconstructed")
         and all(gates[a] in ("unavailable", "reconstructed") for a in ("CG", "N6")),
         "WF_GATE_SOURCES")
    for row in part["rows"]:
        need(set(row) == _ROW and type(row["key"]) is str and set(row["loss_mm"]) == _LOSS,
             "WF_PROTECTED_FIELDS")
        need(all(type(x) in (bool, int, float) and math.isfinite(x)
                 for k, x in row.items() if k not in ("key", "loss_mm"))
             and all(type(x) is float and math.isfinite(x) for x in row["loss_mm"].values()),
             "WF_PROTECTED_SCALAR")
    for fold in part["choices"]:
        need(set(fold) == {"outer", "direct", "selected", "no_utility"} and type(fold["outer"]) is int
             and fold["direct"] in _DIRECT
             and set(fold["selected"]) == {*_DIRECT, "S", "Sdonor"}, "WF_PROTECTED_FOLD")
        for arm, pick in fold["selected"].items():
            fields = {"index", "alpha", "U", "lam" if arm in ("C","CG","S","Sdonor","N5") else "p"}
            if arm == "N5":
                fields.add("b")
            if arm != "C":
                fields.update(("T", "grid", "tau", "rate", "acted", "S_size"))
            need(set(pick) == fields and all(
                (k == "T" and x is None) or (k == "tau" and type(x) is str and x in ("+inf","-inf"))
                or (type(x) in (int, float) and math.isfinite(x)) for k, x in pick.items()),
                "WF_PROTECTED_PICK")
        # The nested grid utility belongs to N6. None of these arms enters DIRECT.
        aux, parent = fold["no_utility"], fold["selected"]["N6"]
        ref = dict(U=None, source="N6", index=parent["index"])
        need(set(aux) == {"M1", "M2", "N6-1se"} and aux["M1"] == aux["M2"] == ref,
             "WF_PROTECTED_INHERITANCE")
        one = aux["N6-1se"]
        need(set(one) == set(ref) | {"grid_index", "inherited"}
             and all(one[k] == x for k, x in ref.items()) and type(one["grid_index"]) is int,
             "WF_PROTECTED_1SE")
        row = one["inherited"]
        need(set(row) == (set(parent) - {"index"}) | {
                 "U_star", "tau_star", "SE", "D_units", "agg_z_equals_U_star", "flag"}
             and all((k == "T" and x is None) or (k == "flag" and type(x) is str)
                     or (k == "agg_z_equals_U_star" and type(x) is bool)
                     or (k in ("tau", "tau_star") and type(x) is str and x in ("+inf", "-inf"))
                     or (type(x) in (int, float) and math.isfinite(x)) for k, x in row.items()),
             "WF_PROTECTED_1SE_FIELDS")
    # Preserve absent rows and their numeric masks exactly, including float NaNs.
    qr = part["qr"]
    need(set(qr) == _QR | {"window_id"}, "WF_PROTECTED_QR_FIELDS")
    ids = tuple(qr["window_id"])
    need(all(isinstance(k, str) for k in ids) and ids == tuple(a[0] for a in axis)
         and all(isinstance(qr[k], np.ndarray) and qr[k].dtype.kind in "biuf"
                 and qr[k].shape == (len(axis),) for k in _QR), "WF_PROTECTED_QR_AXIS")
    return dict(part, qr=dict(qr, window_id=ids))


def write(root, name, out, bind, *, measured_next, pair_store, bound, reduced):
    """Use only the holder's new private destination and original binding callback."""
    pair_store.private(root)
    need(type(name) is str and name and name not in (".", "..") and (root / name).name == name,
         "WF_PROTECTED_NAME")
    original = out.protected
    need(len(original) == len(out.tolerances_mm) == len(SEEDS), "WF_PROTECTED_SEEDS")
    payload = tuple(_project(int(s), part) for s, part in zip(SEEDS, original))
    dst = root / name
    pin = pair_store.put(dst, reduced.dump(payload))
    pair_store.sync(root)
    # bound.read authenticates and returns the same single readback buffer.
    stored = reduced.load(bound.read(dst, pin, private=True))
    measured_next.readback(original, stored, out.tolerances_mm)
    need(bind(name, pin) is True, "WF_PROTECTED_BIND")
    return pin
