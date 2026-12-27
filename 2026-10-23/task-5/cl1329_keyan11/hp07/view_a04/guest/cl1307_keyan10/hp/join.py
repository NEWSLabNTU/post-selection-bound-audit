"""Reconcile the heldout caller with CL253 final r5 consumer.""" 
from types import SimpleNamespace
from cl1307_hp_combo.origin_r5 import Origin as Reader
from cl1307_hp_combo.combo import ComboInputs,need
class Origin:
    def __init__(self,site,common,grant,roster,pins):
        self.inputs=ComboInputs(grant,roster,pins)
        self._consume=Reader(site,common,pins).consume_combo
    def attach(self, seed, m, shared, singles, decisions, verified_a1_sha256):
        """Use only previously authenticated resident inputs from this seed."""
        need(len(singles) == len(shared))
        def join():
            for w, (h, side) in zip(shared, singles):
                need(side["window_id"] == w.key and side["cache_npz_sha256"] == w.cache_hash)
                need(all(side[k] == w.meta[k] for k in ("slot_ids", "cand_ids")))
                yield SimpleNamespace(system=seed, key=w.key, rec=w.rec, day=w.day, L=w.L,
                                      meta=w.meta, cache_hash=w.cache_hash, cache=w.cache,
                                      speed=w.speed, ctx18=w.ctx18, single=h, side=side,
                                      kind=h["a_type"])
        s, n6 = decisions
        return self.inputs.take(seed, m, join(), s, n6, verified_a1_sha256, self._consume)
