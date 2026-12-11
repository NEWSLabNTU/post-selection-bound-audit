"""Label-free P/T/U/K and scoring gates on the bound Wayformer path."""

import ast
from collections import Counter
import csv
from itertools import zip_longest
import json
from pathlib import Path

import numpy as np

from cl807_artifacts import Share, share_identity
from cl807_forward import Draws, METHODS, Prepared, VERSIONS, invoke
from cl807_frozen import AMPS
from cl807_reference import IndependentWindow, bitwise, reference_keys, sort_reference, verified_fields
from cl807_selector import aligned_mask
from wfledger.history import AGENT_FIELDS, MAP_FIELDS, input_sha
from wfledger.scoring import read_label, score_ledger, score_window
from wfledger.storage import array_sha, file_sha, json_new


def need(condition, why):
    if not condition:
        raise ValueError(why)


def verify_independence():
    path = Path(__file__).with_name('cl807_reference.py')
    imports = set()
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Import):
            imports.update(x.name for x in node.names)
        if isinstance(node, ast.ImportFrom):
            imports.add(node.module)
    need(imports == {'numpy'}, 'reference dependency overlaps production')
    return file_sha(path)


class VectorWitness:
    def __init__(self, reference):
        self.expected = iter(reference.moves())
        self.count = 0

    def __call__(self, key, vector):
        expected = next(self.expected, None)
        need(expected is not None and key == expected[0], f'U vector key/order differs for {key!r}')
        need(vector is not None and bitwise(vector, expected[1]), f'U vector bytes differ for {key!r}')
        self.count += 1

    def finish(self):
        need(next(self.expected, None) is None, 'U vector witness did not cover every expected object')


class InputWitness:
    def __init__(self, fields, maps, context):
        self.fields, self.maps, self.context = fields, maps, context
        self.rows = 0

    def forward(self, actual):
        need(set(actual) == {*AGENT_FIELDS, *MAP_FIELDS}, f'{self.context}: adapter field set differs')
        verified_fields(actual, self.fields, self.context)
        size = self.fields['obj_trajs'].shape[0]
        for key, expected in self.maps.items():
            received = actual[key]
            need(received.shape == (size, *expected.shape) and received.dtype == expected.dtype,
                 f'{self.context}: adapter {key} shape or dtype differs')
            copies = received[:1] if received.strides[0] == 0 else received
            need(all(bitwise(part, expected) for part in copies), f'{self.context}: adapter {key} bytes differ')
        need(int(self.maps['track_index_to_predict']) == 0, f'{self.context}: target is not zero')
        self.rows += size


def zero_input(window, method, ordinal):
    versions = [Prepared(Draws(window, method, 0, ordinal, zero=True)).batches('formal', v) for v in VERSIONS]
    counts = Counter()
    for registered, sorted_batch in zip_longest(*versions):
        need(registered is not None and sorted_batch is not None, 'zero R/S lost a batch')
        need((registered.keys, registered.identities, registered.start, registered.stop) ==
             (sorted_batch.keys, sorted_batch.identities, sorted_batch.start, sorted_batch.stop),
             f'{window.identity} {method}: zero R/S identities or batch slicing differ')
        verified_fields(registered.group, sorted_batch.group, 'zero R/S')
        width = registered.stop - registered.start
        if method != 'N2':
            expected = {f: np.broadcast_to(window.s0[f], (width, *window.s0[f].shape)) for f in AGENT_FIELDS}
            verified_fields(registered.group, expected, f'{window.identity} {method} P')
            counts['P_rows_two_versions'] += 2 * width
        counts['zero_equal_rows'] += width
        counts['zero_equal_batches'] += 1
    return counts


def positive_input(window, method, amplitude_index, ordinal):
    draw = Draws(window, method, amplitude_index, ordinal)
    reference = IndependentWindow(window, method, amplitude_index, ordinal, draw.amplitude)
    witnesses = [VectorWitness(reference) for _ in VERSIONS]
    orders = [Prepared(draw, w).batches('formal', v) for v, w in zip(VERSIONS, witnesses)]
    counts = Counter()
    for batch_R, batch_S in zip_longest(*orders):
        need(batch_R is not None and batch_S is not None, 'T version lost a batch')
        start, stop = batch_R.start, batch_R.stop
        need((start, stop) == (batch_S.start, batch_S.stop), 'T version batch offsets differ')
        refs = reference.batch(start, stop)
        for version, batch, (fields, ids) in zip(VERSIONS, (batch_R, batch_S), refs[:2]):
            need(batch.identities == ids and list(batch.keys) == reference.keys[start:stop],
                 f'T {version} action or object identities differ')
            context = f'{window.identity} {method} ordinal={amplitude_index} version={version} start={start}'
            observer = InputWitness(fields, window.maps, context)
            invoke(observer, batch, validate=False)
            need(observer.rows == stop - start, 'T adapter handoff was not observed')
            counts['checked_positive_rows'] += observer.rows
        changed = sum(x != y for x, y in zip(batch_R.identities, batch_S.identities))
        need(changed == refs[2], 'T reference and producer reorder counts differ')
        counts['reordered'] += changed
        counts['method_rows'] += stop - start
    for witness in witnesses:
        witness.finish()
        counts['verified_vector_assignments'] += witness.count
    need(counts['method_rows'] == len(reference.keys), 'T omitted expected production rows')
    return counts


def recorded_counts(path, expected_sha):
    need(file_sha(path) == expected_sha, 'registered rate table bytes changed')
    windows, groups = {}, {}
    with Path(path).open(encoding='utf-8', newline='') as file:
        for row in csv.DictReader(file):
            wid, ordinal = row['window_id'], int(row['window_index'])
            prior = windows.setdefault(wid, ordinal)
            key = wid, row['experiment'], int(row['amplitude_index'])
            need(ordinal == prior and key not in groups, 'registered rate table key or ordinal repeats differently')
            groups[key] = int(row['rank_violations'])
    return windows, groups


def check_mapping(actual, expected):
    need(actual == expected, 'window identities and registered UTF-8 ordinals differ')


def compare_group(counts, registered):
    need(counts.get('reordered', 0) == registered, f'positive S/R reconciliation differs: {counts}, registered={registered}')


def original_input(window, doc):
    need(list(window.slot_ids) == doc['slot_ids'] and list(window.candidate_ids) == doc['candidate_ids'],
         f'{window.identity}: cached native/outer slots differ from formal ledger')
    need(doc['actions'][0]['kind'] == 'S0'
         and input_sha(window, window.s0, window.slot_ids, array_sha(window.maps)) == doc['input_sha256'][0],
         f'{window.identity}: live unshifted cache does not match formal S0 input digest')


def pseudo_reference(ledger, meta):
    trajectories, probabilities, mode = ledger.read_predictions(meta)
    native = trajectories[0, mode[0], :30, :2]
    label = read_label({meta['window_id']: (native, np.ones(30, dtype=bool))}, meta['window_id'])
    need(label is not None, 'all 30 pseudo frames must be scorable')
    rows, _ = score_window(meta, (trajectories, probabilities, mode), label)
    need(len(rows) == len(meta['actions']) and rows[0]['losses']['top1_ade_mm'] == 0 and
         all(row['gains']['top1_ade_mm'] <= 0 for row in rows),
         f'{meta["window_id"]}: scorer violates the zero pseudo-native error or nonpositive gains')
    return len(rows)


class Markers:
    """Unique share/row tag and 32 tags moving with the actual N2 fields."""

    def __init__(self, header, window, ordinal):
        self.header, self.ordinal = header, ordinal
        self.method = header['method']
        self.pos = {agent: i+1 for i, agent in enumerate((*[x for x in window.slot_ids if x is not None],
                                                         *window.candidate_ids))}
        self.pos[None] = 0
        self.count = 0

    def tag(self, row):
        seed = int(self.header['seed'])
        return [seed // 10000, seed % 10000, METHODS.index(self.method), self.header['amplitude_index'],
                VERSIONS.index(self.header['version']), self.ordinal, row]

    def __call__(self, fields, ids, keys):
        array = fields['obj_trajs']
        for i, (row_ids, key) in enumerate(zip(ids, keys)):
            array[i, 0, 0, 4:11] = self.tag(self.count if self.method == 'N2' else key)
            if self.method == 'N2':
                array[i, :, 0, 11] = [self.pos[x] for x in row_ids]
            self.count += 1


class Echo:
    def forward(self, fields):
        x = fields['obj_trajs']
        count = len(x)
        trajectory = np.zeros((count, 6, 60, 5), np.float32)
        trace = np.concatenate((x[:, 0, 0, 4:11], x[:, :, 0, 11]), axis=1)
        # Both formats retain these xy coordinates through the common row mapper.
        trajectory[:, 0, :20, :2] = np.pad(trace, ((0, 0), (0, 1))).reshape(count, 20, 2)
        probability = np.repeat(np.asarray([[1.0, 0, 0, 0, 0, 0]], np.float32), count, axis=0)
        return trajectory, probability, np.zeros(count, np.int16)


def tagged_roundtrip(draw, method_header, dest, *, fixture=False):
    share = Share(dest, method_header, verify_space=not fixture)
    version = method_header['version']
    mark = Markers(method_header, draw.window, draw.ordinal)
    eng = Prepared(draw)
    saved, _ = share.produce(eng, Echo(), mark=mark)
    if not eng.count:
        need(saved is None and not mark.count, 'K wrote an empty search share')
        share.finish([])
        return dict(rows=0, batches=0, tail=0)
    indep = IndependentWindow(draw.window, draw.method, draw.amplitude_index, draw.ordinal, draw.amplitude)
    disk, values = share.existing(draw.window.identity)
    need(disk['meta']['keys'] == indep.keys and mark.count == len(indep.keys),
         'K stored keys or marker coverage differ from independently enumerated plan')
    observed = values['trajectory'][:, 0, :20, :2].reshape(eng.count, 40)
    if draw.method == 'N2':
        for q in range(eng.count):
            fields, ids = indep.row(q)
            if version == 'S':
                ids = tuple(ids[j] for j in sort_reference(fields, ids))
            need(observed[q, :7].tolist() == mark.tag(q)
                 and observed[q, 7:39].tolist() == [mark.pos[x] for x in ids], f'K N2 full-width marker differs at {q}')
    else:
        need(observed[:, :7].tolist() == [mark.tag(q) for q in range(eng.count)],
             'K search keys do not carry their original draw marker')
    share.finish([draw.window.identity])
    batches = disk['meta']['batches']
    return dict(rows=eng.count, batches=len(batches), tail=batches[-1][1]-batches[-1][0])


def prefix_gate():
    n1, n1b = aligned_mask('N1', 31, 40), aligned_mask('N1b', 31, 40)
    need(n1.sum() == n1b.sum() == 992 and bool(n1[31]) and not bool(n1[32])
         and bool(n1b[991]) and not bool(n1b[992]), 'K shared selector has the wrong prefix')
    for mask, before, after in ((n1, 31, 32), (n1b, 991, 992)):
        values = np.zeros(len(mask))
        values[before], values[after] = 4, 100
        need(values[mask].max() == 4, 'K selector included the outside peak')
    return dict(selector_sha256=file_sha(Path(__file__).with_name('cl807_selector.py')),
                N1_prefix=32, N1b_prefix=992, fixture_L=40)


def constructed_score(window, directory):
    # Synthetic arrays feed the production top-1 selector and scoring loop.
    import torch
    from wfledger.adapter import WayformerAdapter
    from cl807_forward import expanded_maps

    class Stub(torch.nn.Module):
        def _forward(self, history):
            return {'predicted_trajectory': torch.zeros((1, 6, 60, 5)),
                    'predicted_probability': torch.tensor([[0.0, 1, 1, 0, 0, 0]])}

    adapter = WayformerAdapter(Stub(), {'source': 'fixture'}, 'cpu')
    _, _, m = adapter.forward({**{name: arr[None] for name, arr in window.s0.items()},
                                **expanded_maps(window.maps, 1)})
    need(m.tolist() == [1], 'constructed tied maxima do not select the lowest mode')
    meta = dict(window_id=window.identity, actions=reference_keys(window, 'N2')[:32],
                input_sha256=['0'*64] * 32, vehicle_day=window.vehicle_day, key=window.key)
    # Use the independently enumerated native and deletion followed by two matching swaps.
    all_keys = reference_keys(window, 'N2')
    swaps = [x for x in all_keys if x['kind'] == 'R' and x['slot'] == 1][:2]
    need(len(swaps) == 2, 'constructed score needs two outside identities')
    meta['actions'] = [all_keys[0], all_keys[1], *swaps]
    meta['input_sha256'] = ['0'*64] * len(meta['actions'])
    trajectory = np.zeros((4, 6, 60, 5), np.float32)
    trajectory[:, :, :, 0] = np.array([4, 4, 1, 5], np.float32)[:, None, None]
    probability = np.repeat(np.array([[1., 0, 0, 0, 0, 0]], np.float32), 4, axis=0)
    prediction = (trajectory, probability, np.zeros(4, np.int16))
    mask = np.ones(30, dtype=bool)
    values = np.zeros((30, 2))
    label = read_label({window.identity: (values, mask)}, window.identity)
    rows, best = score_window(meta, prediction, label)
    need([row['gains']['top1_ade_mm'] for row in rows] == [0., 0., 3000., -1000.]
         and rows[0]['losses']['top1_ade_mm'] == 4000., 'constructed signed gains differ')
    modified = trajectory.copy()
    modified[..., 30:, :] = 321.
    need(score_window(meta, (modified, probability, prediction[2]), label) == (rows, best),
         'scoring responds to coordinates outside the first 30 frames')

    class SyntheticLedger:
        windows = [meta]
        sha256 = '0' * 64

        def read_predictions(self, _):
            raise ValueError('the ineligible synthetic window must not read predictions')

    mask[-1] = False
    source = {window.identity: (values, mask)}
    score_ledger(SyntheticLedger(), directory, lambda wid: read_label(source, wid))
    report = json.loads((directory / 'WINDOWS.jsonl').read_bytes())
    need(report['scorable'] is False and (directory / 'ACTIONS.jsonl').stat().st_size == 0,
         'false-frame synthetic window was scored')
    return dict(tie_top1=int(m[0]), native_ade_mm=4000, gains_mm=[3000, -1000],
                tail_invariant=True, false_frame_scorable=False, remaining_seventh_gate='pending')
