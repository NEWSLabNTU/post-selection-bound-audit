"""HP07-a01 in-domain adapter for the CL1306 parent. No CLI or path opener."""
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
from types import MappingProxyType, SimpleNamespace
import re

import numpy as np

from cl1306_keyan10.auto.core import policy, transport
from cl1306_keyan10.auto.core.bounds import SEEDS
from cl1306_keyan10.auto.core.pair import need, stamp


N = 4817
SIZE = 35478528
RUN = "HP07-a01"


@dataclass(frozen=True)
class Pin:
    """Supplied from independently authenticated bindings before consuming a stream."""
    grant: str
    seed: int
    package_sha256: str
    keys_sha256: str
    a1_sha256: str
    checkpoint_sha256: str
    config_fingerprint: str


def bind_modules(loaded):
    """Already pinned imports. Do not invoke the historical bulk loader."""
    names = dict(C="cl240_core", Q="cl244_core", K9="cl259_core", M="cl1005_core",
                 W="ho_core", ACT="actions", LED="cl131.ledger", SEM="cl131.semantics",
                 HO="handoff")
    m = SimpleNamespace(**{k: loaded[v] for k, v in names.items()})
    need(all(getattr(m, k).__name__ == v for k, v in names.items()))
    need(m.W.M is m.M and m.W.C is m.K9.C is m.M.C is m.C)
    need(m.W.K9 is m.K9 and m.M.P is m.K9.P is loaded["cl243_core"])
    need(m.LED.S is m.SEM and m.ACT.validate_binding_values is m.HO.validate_binding_values)
    need(m.W.KALL == policy.KS == (1, 2, 3, 5) and m.M.K_MAX == 5)
    need((m.C.K, m.C.A_S0, m.C.A_DEL, m.C.A_REP) == (14, 0, 1, 2))
    return m


def _array(a, dtype, shape):
    need(type(a) is np.ndarray and a.dtype.str == dtype and a.shape == shape)
    return np.frombuffer(a.tobytes(order="C"), dtype=dtype).reshape(shape)


def _arm_array(a, dtype, shape):
    # Recreate metadata independently. Only reuse a whole immutable byte buffer.
    need(type(a) is np.ndarray and a.dtype.str == dtype and a.shape == shape)
    base = a.base
    if type(base) is np.ndarray:
        base = base.base
    if (type(base) is bytes and len(base) == a.nbytes and
            a.flags.c_contiguous and not a.flags.writeable):
        view = np.frombuffer(base, dtype=dtype).reshape(shape)
        if view.ctypes.data == a.ctypes.data:
            return view
    return _array(a, dtype, shape)


def _decode(raw, pin):
    need(type(raw) is bytes and len(raw) == SIZE and sha256(raw).hexdigest() == pin.package_sha256)
    spec = {"picks": ("<i8", (N, 5)), "predicted_gain_mm": ("<f8", (N, 5))}
    omitted = set()
    for k in policy.KS:
        spec[f"acted_{k}"] = ("|b1", (N,))
        for name in ("action_top1", "output"):
            spec[f"{name}_{k}"] = ("<f8", (N, 30, 2))
        omitted.add(f"additive_top1_{k}")
        if k != 1:
            omitted.update((f"random_slots_{k}", f"random_top1_{k}"))
    # The authenticated archive is resident. Never materialize omitted members.
    with np.load(BytesIO(raw), allow_pickle=False) as z:
        names = set(spec) | omitted
        need(len(z.files) == len(names) and set(z.files) == names)
        need(set(z.zip.namelist()) == {name + ".npy" for name in names})
        return {k: _array(z[k], *s) for k, s in spec.items()}


def _history(m, w, i, z, s, n6):
    # Slot-major indices in picks differ from the ledger row numbers in a1.
    a = {name: col[i] for name, col in z.items()}
    picks, gains = a["picks"], a["predicted_gain_mm"]
    L = int(w.L)
    need(L == len(w.meta["cand_ids"]) and w.meta["window_id"] == w.key)
    swaps = np.flatnonzero(w.kind == m.C.A_REP)
    need(len(swaps) == 14 * L)
    path = m.M.prefix(picks, 5)
    need(np.all(picks[len(path):] == -1) and all(q < 14 * L for q in path))
    need(bool(path) == bool(L))
    need(np.isfinite(gains).all() if L else np.isnan(gains).all())
    if path:
        full = m.W.swap_key(path, L)
        m.M.combo_ids(w.meta["slot_ids"], w.meta["cand_ids"], full)
    old = {}
    multi = 0
    for k in policy.KS:
        top = a[f"action_top1_{k}"]
        need(np.isfinite(a[f"output_{k}"]).all())
        if not a[f"acted_{k}"]:
            need(np.isnan(top).all())
            continue
        qs = path[:k]
        need(qs and np.isfinite(top).all())
        key = m.W.swap_key(qs, L)
        rows = [int(swaps[q]) for q in qs]
        pairs = [(w.single["o_slot"][r], w.single["i_index"][r]) for r in rows]
        need(key == m.M.combo_key((), pairs))
        if len(qs) > 1:
            multi += 1
            need(stamp(old.setdefault(key, top)) == stamp(top))
    need(a["acted_1"] == s["acted"][i])
    s_rows = (int(s["ungated_row"][i]),) if s["acted"][i] else ()
    if s_rows:
        need(s_rows == (int(swaps[path[0]]),))
    need(stamp(a["output_1"]) == stamp(s["output"][i]))
    final = {"N6": n6["output"][i], "S": s["output"][i],
             **{k: a[f"output_{k}"] for k in m.W.KS}}
    a.update(s_rows=s_rows, n6_acted=n6["acted"][i], final=MappingProxyType(final))
    return MappingProxyType(a), tuple(sorted(old)), multi


class ComboInputs:
    """One instance held by the parent. Durable consumption belongs to its authority."""
    def __init__(self, grant, roster, pins):
        self.roster = tuple(tuple(row) for row in roster)
        keys = [w for w, rec, day in self.roster]
        need(len(keys) == len(set(keys)) == N and keys == sorted(keys, key=str.encode))
        need(all("\n" not in key for key in keys))
        order = sha256("\n".join(keys).encode("utf8")).hexdigest()
        self.pins = dict(pins)
        need(set(self.pins) == set(SEEDS))
        for seed, p in self.pins.items():
            need(type(p) is Pin and (p.seed, p.grant, p.keys_sha256) == (seed, grant, order))
            need(all(re.fullmatch("[0-9a-f]{64}", x) for x in
                     (grant, p.package_sha256, p.a1_sha256, p.checkpoint_sha256, p.config_fingerprint)))
        need(len({p.package_sha256 for p in self.pins.values()}) == len(SEEDS))
        need(len({p.a1_sha256 for p in self.pins.values()}) == len(SEEDS))
        need(len({p.checkpoint_sha256 for p in self.pins.values()}) == len(SEEDS))
        self.pins = MappingProxyType(self.pins)
        self.taken = set()
        self.failed = False

    def take(self, seed, m, windows, s, n6, verified_a1_sha256, consume):
        """Return private child windows, parent H checks and old companion keys."""
        need(not self.failed)
        self.failed = True
        need(seed in self.pins and seed not in self.taken)
        self.taken.add(seed)
        p = self.pins[seed]
        need(p.a1_sha256 == verified_a1_sha256)
        ws = tuple(windows)
        need(tuple((w.key, w.rec, w.day) for w in ws) == self.roster)
        need(all(w.system == seed and np.array_equal(w.kind, w.single["a_type"]) for w in ws))
        def arm(src):
            return dict(output=_arm_array(src["output"], "<f8", (N, 30, 2)),
                        acted=_arm_array(src["acted"], "|b1", (N,)))
        s = dict(arm(s), ungated_row=_arm_array(s["ungated_row"], "<i8", (N,)))
        n6 = arm(n6)
        # One approved blocking binary stream, at offset zero. No pathname fallback.
        with consume(RUN, p.grant, seed, f"prelabel_{seed}.npz", p.package_sha256) as stream:
            need(not stream.writable())
            raw = stream.read(SIZE + 1)
        z = _decode(raw, p)
        del raw
        projected, checks, companions = [], {}, {}
        count = active = multi = acted = 0
        fields = "system key rec day L speed meta cache cache_hash side single kind ctx18".split()
        for i, w in enumerate(ws):
            hist, old, num = _history(m, w, i, z, s, n6)
            projected.append(SimpleNamespace(hist=hist, **{k: getattr(w, k) for k in fields}))
            checks[w.key] = sha256(transport.encode(hist["final"])).hexdigest()
            companions[w.key] = old
            count += len(old)
            active += bool(old)
            multi += num
            acted += bool(hist["s_rows"])
        need((count, active, multi, acted) == policy.EXPECTED[seed])
        self.failed = False
        return projected, checks, companions


def forward_adapter(ad, model_adapter, pin, seed, grant):
    """Return the same checked model inside guard.checked_model, after the barrier."""
    need(type(pin) is Pin and pin.seed == seed and pin.grant == grant)
    need(type(ad) is model_adapter.LabelFreeAutoBot and ad.items == ad.calls == 0)
    need(ad.identity["checkpoint_sha256"] == pin.checkpoint_sha256)
    need(ad.identity["config_fingerprint"] == pin.config_fingerprint)
    need(ad.identity["autobot_sha256"] == model_adapter.AUTOBOT_SHA256)
    need(ad.identity["epoch_completed"] == 100 and ad.identity["matmul_precision"] == "highest")
    need(ad.identity["deterministic"] is True and ad.model.training is False)
    need(ad.device.type == "cuda" and ad.device.index in (None, 0))
    need(ad.torch.cuda.current_device() == 0 and ad.torch.get_num_threads() == 1)
    need(ad.torch.get_float32_matmul_precision() == "highest")
    need(ad.torch.are_deterministic_algorithms_enabled())
    return ad
