"""AutoBot original-format, single-cell memory projection for calls to 28K."""

from dataclasses import dataclass

import one_pass_k as one

K = one.K
need = one.need
ROW = 'S_F0_action_row'
COUNT = 'nR'
ARM = 'ARM_GAINS.csv'
WINDOW = 'window_quantities.csv'
BASE = frozenset(('scenario_id', 'fold', 'C_eval_minus_S0_mm', 'S_F0_increment_mm',
                  'N6_F0_increment_mm', 'S_F0_total_mm', 'N6_F0_total_mm'))
GROUP = frozenset(('CG_F0_total_mm', 'replaceable'))
ROSTER = frozenset(('window_id', 'L_w', 'n_occ'))
RATIO_ARM = frozenset(('scenario_id', 'fold', 'S_F0_increment_mm', 'S_F0_total_mm', 'CG_F0_increment_mm',
                       'C_eval_minus_S0_mm', 'CG_F0_total_mm', 'replaceable'))
RATIO_WINDOW = frozenset(('window_id', 'H_top1'))


@dataclass(frozen=True)
class Rows:
    """Provenance from the approved decoder for an already-held member."""
    batch: str
    seed: str
    role: str
    rows: object


@dataclass(frozen=True)
class SeedRows:
    seed: str
    passed: bool
    arm: Rows
    window: object = None


def keyed(member, bound, seed, role, key_field, fields):
    need(isinstance(member, Rows) and (member.batch, member.seed, member.role) == (bound.batch, seed, role),
         'ab-member-origin')
    keys = set(bound.axis.keys)
    out = {}
    for row in member.rows:
        need(fields <= row.keys(), 'ab-requested-column')
        key = row[key_field]
        need(type(key) is str and key in keys and key not in out, 'ab-window-key')
        out[key] = row
    need(set(out) == keys, 'ab-window-coverage')
    return out


def eligible(arm):
    flag = K.integer(arm['replaceable'])
    need(flag in (0, 1), 'ab-eligible')
    return bool(flag)


def replacement_count(arm, window, action):
    outside, occupied = (K.integer(window[name]) for name in ('L_w', 'n_occ'))
    need(0 <= occupied <= 14 and outside >= 0 and (outside == 0 or occupied == 14), 'ab-menu-layout')
    n = 14 * outside
    need(eligible(arm) == (n > 0), 'ab-eligibility-count')
    if action:
        row = K.integer(arm[ROW])
        first = 1 + occupied
        need(row == -1 or first <= row < first + n, 'ab-S-original-row')
    return n


class AutoBotProjection:
    """Map one already-authorized decoder call, with the original external axis.

    arm_held and window_held intersect physical availability with raw field
    permission. take_raw(arm_fields, window_fields) returns three SeedRows.
    windows=None is required if the window field request is empty.
    """

    def __init__(self, bound, arm_held, window_held, take_raw, *, ratio=False):
        need(type(bound.batch) is str and bound.batch and bound.axis.model == 'AutoBot', 'ab-scope')
        bound.axis.validate()
        need(bound.axis.seeds == K.SEEDS and callable(take_raw), 'ab-source')
        self.bound = bound
        self.take_raw = take_raw
        self.arm_held = frozenset(arm_held)
        self.window_held = frozenset(window_held)
        held = self.arm_held & (BASE | GROUP)
        if ROSTER <= self.window_held and 'replaceable' in self.arm_held:
            held |= {COUNT}
            if ROW in self.arm_held:
                held |= {ROW}
        self.held = frozenset(held)
        self.ratio_requested = ratio
        self.ratio_missing = tuple(sorted((RATIO_ARM - self.arm_held) | (RATIO_WINDOW - self.window_held)))
        self.used = False
        self.ratio_values = None

    def source(self):
        return one.Source(self.bound, self.held, self.take)

    def take(self, fields):
        fields = frozenset(fields)
        need(not self.used and fields <= self.held, 'ab-projection-consumed-or-scope')
        self.used = True
        ratio_ready = self.ratio_requested and not self.ratio_missing
        need(fields or ratio_ready, 'ab-empty-projection')
        need(not fields or {'scenario_id', 'fold'} <= fields, 'ab-projection-keys')
        roster = bool(fields & {COUNT, ROW})
        arm_fields = (fields - {COUNT}) | {'scenario_id', 'fold'}
        window_fields = ROSTER if roster else frozenset()
        if roster:
            arm_fields |= {'replaceable'}
        if ratio_ready:
            arm_fields |= RATIO_ARM
            window_fields |= RATIO_WINDOW
        need(arm_fields <= self.arm_held and window_fields <= self.window_held, 'ab-raw-scope')
        packets = tuple(self.take_raw(frozenset(arm_fields), frozenset(window_fields)))
        axis = self.bound.axis
        need(all(isinstance(p, SeedRows) for p in packets) and tuple(p.seed for p in packets) == axis.seeds,
             'ab-seed-order')
        result, ratios = [], []
        projected_fields = fields - {COUNT}

        for packet, passed in zip(packets, axis.passed):
            need(type(packet.passed) is bool and packet.passed == passed, 'ab-seed-gate')
            arms = keyed(packet.arm, self.bound, packet.seed, ARM, 'scenario_id', arm_fields)
            windows = None
            if window_fields:
                windows = keyed(packet.window, self.bound, packet.seed, WINDOW, 'window_id', window_fields)
            else:
                need(packet.window is None, 'ab-unrequested-window-stream')
            counts = {} if COUNT in fields else None
            payload, ratio_rows = [], []
            for key in axis.keys:
                row = arms[key]
                need(K.integer(row['fold']) == K.fold_of(key), 'ab-fold')
                if roster:
                    n = replacement_count(row, windows[key], ROW in fields)
                    if counts is not None:
                        counts[key] = n
                if ratio_ready:
                    s = K.scalar(row['S_F0_increment_mm'])
                    cg = K.scalar(row['CG_F0_increment_mm'])
                    baseline = K.scalar(row['C_eval_minus_S0_mm'])
                    total = K.scalar(row['CG_F0_total_mm'])
                    need(abs(baseline + cg - total) <= 1e-3, 'ab-ratio-CG-column')
                    need(abs(baseline + s - K.scalar(row['S_F0_total_mm'])) <= 1e-3, 'ab-ratio-S-column')
                    own = eligible(row)
                    h = K.scalar(windows[key]['H_top1'])
                    need(h >= 0. and (own or h == 0.), 'ab-ratio-H-support')
                    ratio_rows.append((s, cg, h, own))
                if fields:
                    payload.append({name: row[name] for name in projected_fields})
            if fields:
                result.append((packet.seed, packet.passed, tuple(payload), counts))
            if ratio_ready:
                ratios.append(tuple(zip(*ratio_rows)))
        if ratio_ready:
            self.ratio_values = tuple(zip(*ratios))
        return tuple(result)

    def ratio_summary(self):
        need(self.ratio_requested, 'ab-ratio-scope')
        if self.ratio_missing:
            missing = tuple('H_native_mm' if c == 'H_top1' else c for c in self.ratio_missing)
            return dict(missing=missing)
        if not self.used:
            self.take(())
        need(self.ratio_values is not None, 'ab-ratio-projection')
        import ratio29
        axis, batch = self.bound.axis, self.bound.batch
        columns = tuple(ratio29.Column(batch, axis.model, axis.keys, axis.seeds, tuple(axis.passed), name, data)
                        for name, data in zip(('W1_mm', 'CG_F0_increment_mm', 'H_native_mm', 'replaceable'),
                                              self.ratio_values))
        return ratio29.ratio(self.bound, *columns)


def reduce_autobot(scope, projection, items, *, support=None):
    """Keep the 28K reducer and registered support unchanged; return aggregates only."""
    result = one.reduce_once(scope, projection.source(), items, support=support)
    if projection.ratio_requested:
        result['menu_ratio'] = projection.ratio_summary()
    return result
