"""Pure 28K pre-production schedule projection. Import alongside 28J bridge_occupancy.
No files, draws, scores, permissions, or command generation. Inputs are decoded structures.
"""
from typing import NamedTuple
from bridge_occupancy import arm, keys, need

_EXPERIMENT = {'N1': 1, 'N2': 2, 'N1b': 3}
_STAGE = {'W17': 'small', 'W19': 'curve'}


class Step(NamedTuple):
    window_id: str
    position: int
    arm: str
    forwards: int
    landed_rows: int
    stream_id: tuple

    def timing(self):
        return dict(window_id=self.window_id, position=self.position,
                    arm=self.arm, forwards=self.forwards)


class Batch(NamedTuple):
    seed: int
    stage: str
    index_size: int
    windows: int
    steps: tuple
    arms: dict

    @property
    def full_dimensions(self):
        # Shape only. Does not verify roster provenance or authority.
        return self.index_size == self.windows == 5858


def _arms(stage, text):
    need(stage in _STAGE, 'stage')
    result = []
    for part in text.split(','):
        method, amplitude = part.split(':')
        spec = arm(method, float(amplitude))
        need(spec.stock == _STAGE[stage], 'stage')
        need(spec not in result, 'duplicate arm')
        result.append(spec)
    return result


def prepare(seed, stage, arms, index_rows, *, windows=None, rotate=False, actions=None):
    """One requested job, no completeness inference. Supply the full *preselection* index.

    windows: decoded lines of the optional r4 selection (None means original order).
    actions: for N2 only, mapping of selected window to the original formal iterator.
    steps retain only counts, names and original stream coordinates, not action rosters.
    """
    need(type(seed) is int and seed in (20261006, 20261007, 20261008), 'seed')
    need(type(rotate) is bool, 'rotate')
    specs = _arms(stage, arms)
    by_id, scenarios = {}, set()
    for row in index_rows:
        wid, sid = row['window_id'], row['scenario_id']
        need(type(wid) is str and wid and wid not in by_id, 'window identity')
        need(type(sid) is str and sid and sid not in scenarios, 'scenario identity')
        by_id[wid] = row
        scenarios.add(sid)
    order = {s: i for i, s in enumerate(sorted(scenarios, key=str.encode))}
    requested = list(by_id) if windows is None else [v.strip() for v in windows if v.strip()]
    need(requested and len(requested) == len(set(requested)), 'selection')
    need(all(w in by_id for w in requested), 'unknown window')
    totals = {s.name: dict(rows=0, landed_rows=0) for s in specs}
    steps = []
    for position, wid in enumerate(requested):
        row = by_id[wid]
        shift = position % len(specs) if rotate else 0
        counts = {}
        for spec in specs[shift:] + specs[:shift]:
            method = spec.key[0]
            if method not in counts:
                seq = None
                if method == 'N2':
                    need(actions is not None and wid in actions, 'source actions')
                    seq = actions[wid]
                # Consume a formal action iterator once per selected window even for both N2 arms.
                counts[method] = tuple(map(len, keys(row, method, seq)))
            forwards, landed = counts[method]
            stream = (20261117, _EXPERIMENT[method], int(spec.index), order[row['scenario_id']])
            steps.append(Step(wid, position, spec.name, forwards, landed, stream))
            totals[spec.name]['rows'] += forwards
            totals[spec.name]['landed_rows'] += landed
    return Batch(seed, stage, len(by_id), len(requested), tuple(steps), totals)


def compare_order(batch, timing):
    """Compare all arm lines together, including inter-arm order not checked per arm in 28J.
    window_setup is the non-arm annotation. This projection does not verify annotation data.
    """
    entries = (line for line in timing if line['arm'] != 'window_setup')
    for step in batch.steps:
        line = next(entries, None)
        need(line is not None, 'missing step')
        for field, expected in step.timing().items():
            observed = line.get(field)
            need(type(observed) is type(expected) and observed == expected,
                 f'{step.position}/{step.arm}/{field}')
    need(next(entries, None) is None, 'extra step')
    return len(batch.steps)
