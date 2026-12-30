"""Bridge original AutoBot 29L projection to the common optional-H entry."""

from dataclasses import replace

from autobot_projection_29l import AutoBotProjection, COUNT, GROUP, ROSTER, ROW, Rows, need, one

NATIVE = 'window_quantities.H_top1'


def single_cell_source(bound, arm_held, window_held, take_raw, *, native=False):
    """Return a one_pass_k.Source with the unchanged common take(fields) signature.

    native=True requires existing H in the window rows that will already be
    consumed for a requested count or recorded S row. It never adds H to the
    upstream request. Pass Existing to the common entry only in this case.
    """
    if not native:
        return AutoBotProjection(bound, arm_held, window_held, take_raw).source()

    window_held = frozenset(window_held)
    need(ROSTER | {'H_top1'} <= window_held, 'native-existing-window')
    captured = {}

    def retain(seed, rows):
        for row in rows:
            need({'window_id', 'L_w', 'H_top1'} <= row.keys(), 'native-not-in-existing-row')
            key = (seed, row['window_id'])
            need(key not in captured, 'duplicate-native-window')
            captured[key] = {field: row[field] for field in ('window_id', 'L_w', 'H_top1')}
            yield row

    def raw(arm_fields, window_fields):
        need('H_top1' not in window_fields, 'native-extra-column-request')
        rows = tuple(take_raw(arm_fields, window_fields))
        if not window_fields:
            return rows
        need(all(isinstance(packet.window, Rows) for packet in rows), 'native-window-stream')
        return tuple(replace(packet, window=replace(packet.window, rows=retain(packet.seed, packet.window.rows)))
                     for packet in rows)

    projection = AutoBotProjection(bound, arm_held, window_held, raw)

    def take(fields):
        fields = frozenset(fields)
        if GROUP <= fields:
            need(fields & {COUNT, ROW}, 'native-no-existing-window-projection')
        packets = projection.take(fields)
        if not GROUP <= fields:
            return packets
        return tuple(
            (seed, passed,
             tuple(dict(row, window_quantities=captured[(seed, row['scenario_id'])]) for row in payload),
             counts)
            for seed, passed, payload, counts in packets
        )

    return one.Source(bound, projection.held | {NATIVE}, take)
