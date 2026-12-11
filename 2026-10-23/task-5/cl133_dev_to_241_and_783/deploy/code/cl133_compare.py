"""CL133 record comparison shared by the local fixture tests and the server acceptance.

Equality only: functions return positions / counts, never tensor values (future-truth fields are only compared).

Ruling 2026-11-11 (option A): the ego exemption lets the ego reach trajectory_filter lines 1024-1025, whose native side
effect sets trajs[ego, 80, valid] = 0.  The only allowed old/new difference is therefore, in the 783 newly-covered
scenes, on non-ego records, at the ego's slot, future index 59 (= frame 80), in obj_trajs_future_mask and
obj_trajs_future_state; and there the new value must equal what the native code produces when the ego passes the
filter: mask False, state 0 (get_agent_data zeroes future_state where future_mask == 0).
"""
import numpy as np

FUTURE_INDEX_FRAME80 = 59           # future_len 60, frames 21..80
EXPECTED_FIELDS = ('obj_trajs_future_mask', 'obj_trajs_future_state')


def _as_array(v):
    return v if isinstance(v, np.ndarray) else np.asarray(v)


def diff_positions(old, new):
    """Set of (field, index) where two records differ; structural differences are reported as (field, 'KEYSET'|'META')."""
    out = set()
    for k in sorted(set(old) | set(new)):
        if k not in old or k not in new:
            out.add((k, 'KEYSET'))
            continue
        a, b = _as_array(old[k]), _as_array(new[k])
        if a.dtype != b.dtype or a.shape != b.shape:
            out.add((k, 'META'))
            continue
        if a.dtype.kind == 'f':
            eq = (a == b) | (np.isnan(a) & np.isnan(b))
        else:
            eq = a == b
        eq = np.asarray(eq)
        if eq.shape == ():
            if not bool(eq):
                out.add((k, ()))
            continue
        for idx in np.argwhere(~eq):
            out.add((k, tuple(int(i) for i in idx)))
    return out


def expected_after_ego_pass(old, ego_slot):
    """Positions whose value the native ego-pass side effect changes, and the check that `new` holds the native value
    there.  Returns (expected_positions, cells) where cells = all (field, index) the rule constrains."""
    if ego_slot is None:
        return set(), []
    t = FUTURE_INDEX_FRAME80
    cells = [('obj_trajs_future_mask', (ego_slot, t))] + [('obj_trajs_future_state', (ego_slot, t, c)) for c in range(4)]
    exp = set()
    if bool(_as_array(old['obj_trajs_future_mask'])[ego_slot, t]):
        exp.add(cells[0])
    for c in range(4):
        if _as_array(old['obj_trajs_future_state'])[ego_slot, t, c] != 0:
            exp.add(cells[1 + c])
    return exp, cells


def new_holds_native_value(new, cells):
    """mask False and state exactly 0 at the constrained cells (equality test only)."""
    for field, idx in cells:
        v = _as_array(new[field])[idx]
        if field == 'obj_trajs_future_mask':
            if bool(v):
                return False
        elif v != 0:
            return False
    return True
