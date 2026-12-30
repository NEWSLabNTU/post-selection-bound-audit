"""Check the new AutoBot projection using fabricated source buffers only."""

from dataclasses import replace
from pathlib import Path
import sys

import numpy as np


def check(label, observed, expected):
    print(f"{label} expected={expected!r} observed={observed!r}", flush=True)
    if observed != expected:
        raise AssertionError(label)


def main(root):
    hooks = root / "cl1329_keyan11"
    records = root / "cl436_womd_reader_implementation/s12/records"
    sys.path[:0] = [str(Path(__file__).parent), str(hooks / "range_a04_28h"),
                   str(hooks / "range_a04_28d_distance"),
                   str(records / "cl885_candidate_and_A/candidate/dev35")]
    from ab_a04_source_30g import AdmittedRow, to_intake
    from history_d1 import Contract, Ref
    from route_h import Proof, Scope

    def fabricated(key, idx, n, outside, got_menu=True):
        selected = tuple(f"obj{j}" for j in range(n))
        slots = ("ego", *selected, *((None,) * (14 - n)))
        r = {"scenario_id": key, "window_id": key, "superset_index": idx, "status": "cached"}
        cache = dict(r, native=1, deletion=n, replacement=n * len(outside), order=n)
        meta = dict(r, future_zero=True, t1={"mock-flag": True}, slot_ids=slots, cand_ids=outside,
                    n_occ=n, N_w=n + len(outside), L_w=len(outside))
        s0 = np.zeros((15, 21, 39), dtype=np.float32)
        s0[0, :, 34] = 1
        s0[0, 20, 35:37] = (3, 4)
        s0[0, 18, :2] = (13, 21)
        mask = np.zeros((15, 21), dtype=bool)
        mask[:n + 1, 20] = True
        mask[0, 18] = True
        cand = np.zeros((len(outside), 21, 39), dtype=np.float32)
        cand[:, 19, :2] = (8, 9)
        cand_mask = np.zeros((len(outside), 21), dtype=bool)
        cand_mask[:, 19] = True
        arrays = {"s0_obj_trajs": s0, "s0_obj_trajs_mask": mask,
                  "cand_obj_trajs": cand, "cand_obj_trajs_mask": cand_mask}
        ledger = {"scenario_id": key, "superset_index": idx,
                  "actions": 1 + 2 * n + n * len(outside)}
        aliases = {k: f"@{k}" for k in ("ego", *selected, *outside)}
        return Ref(f"@{key}", "@ego", tuple(aliases[k] for k in outside + selected)), AdmittedRow(
            cache, meta, arrays, aliases, (ledger,) if got_menu else ()
        )

    fs = (fabricated("mock_z", 9, 14, ("outside",)), fabricated("mock_a", 2, 1, ()),
          fabricated("mock_x", 7, 1, (), False))
    refs, rows = map(tuple, zip(*fs))
    contract = Contract("WOMD", "AutoBot", 0.1, 21, refs)
    axis = (("mock_z", 9, "mock_z", "@mock_z"), ("mock_a", 2, "mock_a", "@mock_a"),
            ("mock_x", 7, "mock_x", "@mock_x"))
    scope = Scope("WOMD", "AutoBot", "@mock_batch", "F0", "@mock_order", "@mock_pool")
    proof = Proof(True, True, True, True, True, True, True)

    def invoke(data=rows, order=axis, claim=proof):
        return to_intake(scope, claim, contract, order, iter(data))

    result = invoke()
    _, windows, menus = result.inputs
    check("original non-lexical axis", tuple(w.key for w in windows), ("@mock_z", "@mock_a", "@mock_x"))
    check("original anchor speed versus last-two position speed", windows[0].anchor_mps, 5.0)
    check("history and masked outage", windows[0].pose[18:21], ((13., 21., 0.), None, (0., 0., 0.)))
    check("outside history in independent roster order", windows[0].others[0][1][19:21], ((8., 9.), None))
    check("full pre-cut pool", menus[0].pre_count, 15)
    check("one complete legal replacement grid", menus[0].legal,
          tuple((f"@obj{j}", "@outside") for j in range(14)))
    check("verified empty and unknown are separate", (menus[1].legal, menus[2].legal), ((), None))
    check("effective proof admits the gap", result.proof.legal_basis, False)
    check("unverified anchor kept missing", invoke(claim=replace(proof, anchor_source=False)).inputs[1][0].anchor_mps, None)

    def rejected(label, expected, callback):
        try:
            callback()
        except (ValueError, RuntimeError) as error:
            check(label, str(error), expected)
        else:
            raise AssertionError(label)

    bad_index = dict(rows[0].cache_index, superset_index=8)
    rejected("substituted cache index", "cache-row-identity",
             lambda: invoke(data=(replace(rows[0], cache_index=bad_index), *rows[1:])))
    aliases = dict(rows[0].object_aliases, outside="@obj0")
    rejected("two physical objects share an alias", "cache-full-pool",
             lambda: invoke(data=(replace(rows[0], object_aliases=aliases), *rows[1:])))
    bad_ledger = dict(rows[0].ledger_index_rows[0], actions=42)
    rejected("partial ledger menu", "ledger-menu-binding",
             lambda: invoke(data=(replace(rows[0], ledger_index_rows=(bad_ledger,)), *rows[1:])))
    bad_history = dict(rows[0].history)
    bad_history["cand_obj_trajs_mask"] = np.zeros((1, 21), dtype=bool)
    rejected("unproved outside history", "cache-mask-roster",
             lambda: invoke(data=(replace(rows[0], history=bad_history), *rows[1:])))
    rejected("one omitted original row", "all-original-windows", lambda: invoke(data=rows[:2]))

    def forbidden():
        raise AssertionError("input needed authorization")
        yield

    check("incomplete proof does not consume rows",
          to_intake(scope, replace(proof, history_only=False), contract, axis, forbidden()).inputs, None)
    print("RESULT: PASS", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True))
