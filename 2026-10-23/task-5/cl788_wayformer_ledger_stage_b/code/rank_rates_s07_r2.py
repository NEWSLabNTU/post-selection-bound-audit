"""Measure CL788 Supplement 07 rank and boundary rates using 31 or 14 non-target slots."""

import argparse
import ast
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from hashlib import sha256
import io
import json
from pathlib import Path
import tarfile
import time

import numpy as np

import export_autobot_s07 as autobot


TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
CL286 = T5 / 'cl286_noise_controls_execution'
FROZEN_SOURCE = CL286 / 'stageB/code/cl286_forward.py'
FROZEN_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'
FROZEN_MANIFEST = CL286 / 'SHA256SUMS_CL286.txt'
FROZEN_MANIFEST_SHA = '6dffe04bb0247e8f4b5c82b5cf04886f87ad540cd48cf577ed78d29b94a6bee6'
TRAIN_PLAN = T5 / 'cl447_wayformer_train_h5_build/evidence/s14/real/real/plan.json'
TRAIN_PLAN_SHA = 'c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0'
DEV_WRITER = T5 / 'cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py'
DEV_WRITER_SHA = '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7'
ARCHIVE = TASK / 'records/s05_full_relay_resume_03/history_cache.tar'
ARCHIVE_SHA = '5f84d423b47fcf78354fec103494bbc4a18dc114035d66f04941a6e4bb26a18d'
INDEX_SHA = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
INPUT_PREFLIGHT = TASK / 'records/s05_full_01/INPUT_PREFLIGHT.json'
INPUT_PREFLIGHT_SHA = 'da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9'
SEED = 20261117
METHODS = ('N1', 'N1b', 'N2')
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
MAP_FIELDS = ('map_polylines', 'map_polylines_mask', 'track_index_to_predict')
RATE_FIELDS = (
    'inputs', 'rank_violations', 'rank_violations_before', 'boundary_inputs',
    'boundary_comparable', 'boundary_outward', 'boundary_inward', 'boundary_both_moved',
    'boundary_before', 'boundary_new_both_moved',
)
CSV_FIELDS = (
    'window_id', 'window_index', 'coverage', 'occupied_slots', 'L', 'valid_inside', 'valid_outside',
    'experiment', 'amplitude_index', 'amplitude_m', *RATE_FIELDS, 'rank_delta_counts',
)


def file_sha(path):
    digest = sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def check(label, observed, expected):
    if observed != expected:
        raise ValueError(f'{label}: observed={observed!r}, expected={expected!r}')


def verified_read(path, expected):
    data = path.read_bytes()
    check(str(path), sha256(data).hexdigest(), expected)
    return data


def frozen_functions():
    """Load the named pure functions, with their original ASTs and no CL286 imports."""
    listed = verified_read(FROZEN_MANIFEST, FROZEN_MANIFEST_SHA).decode('utf-8').splitlines()
    check('frozen manifest lists the source', listed.count(f'{FROZEN_SHA}  stageB/code/cl286_forward.py'), 1)
    tree = ast.parse(verified_read(FROZEN_SOURCE, FROZEN_SHA), filename=str(FROZEN_SOURCE))
    constants = {'ROOT_SEED', 'EXP', 'AMPS', 'XY_FIELDS', 'LAST_FIELD'}
    functions = {'n_angles', 'draw_vectors', 'shift_row', 'noise_moves', 'build_noise_rows'}
    pure = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id in constants:
                ast.literal_eval(node.value)
                pure.append(node)
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            pure.append(node)
    check('frozen definitions selected', len(pure), len(constants) + len(functions))
    namespace = {'np': np, 'AGENT_FIELDS': AGENT_FIELDS}
    exec(compile(ast.Module(body=pure, type_ignores=[]), str(FROZEN_SOURCE), 'exec'), namespace)
    check('registered seed', namespace['ROOT_SEED'], SEED)
    check('registered experiment ids', namespace['EXP'], {'N1': 1, 'N1b': 3, 'N2': 2})
    check('registered amplitudes', namespace['AMPS'],
          {'N1': (0.1, 0.3, 1.0, 3.0), 'N1b': (0.1, 0.3, 1.0, 3.0), 'N2': (0.01, 0.1)})
    return namespace


def writer_provenance():
    training_plan = json.loads(verified_read(TRAIN_PLAN, TRAIN_PLAN_SHA))
    training = training_plan['provenance_base_dataset']
    development = file_sha(DEV_WRITER)
    check('development writer source SHA', development, DEV_WRITER_SHA)
    return dict(training_plan=str(TRAIN_PLAN), training_plan_sha256=TRAIN_PLAN_SHA,
                training_source=training['path'], training_writer_sha256=training['sha256'],
                development_source=str(DEV_WRITER), development_writer_sha256=development,
                equal=training['sha256'] == development)


def wayformer_index(archive, max_slots):
    index_bytes = archive.extractfile('INDEX.json').read()
    check('local cache index SHA', sha256(index_bytes).hexdigest(), INDEX_SHA)
    index = json.loads(index_bytes)
    check('Wayformer history format', (index['schema'], index['K'], index['slots']), ('cl787-history-v1', max_slots, max_slots + 1))
    index_rows = index['windows']
    ids = [row['window_id'] for row in index_rows]
    check('full frozen window count', (len(ids), len(set(ids))), (2915, 2915))
    members = archive.getmembers()
    expected = {'INDEX.json', *(wid + '.npz' for wid in ids)}
    check('verified members', (len(members), {member.name for member in members}), (2916, expected))
    check('regular members', sum(member.isfile() for member in members), 2916)
    return sorted(index_rows, key=lambda row: row['window_id'].encode('utf-8'))


@dataclass(frozen=True)
class Window:
    native: dict
    candidates: dict
    occupied: int
    L: int


def autobot_index(archive, max_slots):
    manifest = json.loads(archive.extractfile('INDEX.json').read())
    check('AutoBot projected history format', (manifest['schema'], manifest['K'], manifest['slots']),
          ('cl788-s07-autobot-anchor-v1', max_slots, max_slots + 1))
    check('AutoBot bound cache path', manifest['cache'], autobot.CACHE_PATH)
    header = archive.extractfile('CACHE_HEADER.json').read()
    check('CL286 cache header byte SHA', (sha256(header).hexdigest(), manifest['header_file_sha256']),
          (autobot.CACHE_HEADER, autobot.CACHE_HEADER))
    canonical = sha256(autobot.canonical(json.loads(header))).hexdigest()
    check('canonical cache header SHA', manifest['canonical_header_sha256'], canonical)
    source_index = archive.extractfile('CACHE_WINDOWS.jsonl').read()
    check('original cache index SHA', sha256(source_index).hexdigest(), manifest['index_file_sha256'])
    source_rows = autobot.index(source_index)
    check('frozen CL286 action counts', manifest['counts'], autobot.EXPECTED)
    check('three seed bindings', sorted(manifest['ledgers']), sorted(autobot.LEDGER_HEADERS))
    for seed, entry in manifest['ledgers'].items():
        check(seed + ' input identity',
              (entry['header_file_sha256'], entry['matched_cache_shards'], entry['mismatches']),
              (autobot.LEDGER_HEADERS[seed], autobot.EXPECTED['windows'], 0))
    rows = manifest['windows']
    wids = [row['window_id'] for row in rows]
    check('frozen AutoBot window identities and order', wids, sorted(source_rows, key=lambda wid: wid.encode('utf-8')))
    member_names = {'INDEX.json', 'CACHE_HEADER.json', 'CACHE_WINDOWS.jsonl'}
    for ordinal, row in enumerate(rows):
        wid = row['window_id']
        check('AutoBot history member name', row['name'], f'{ordinal:04d}.npz')
        original = source_rows[wid]
        check('original AutoBot cache SHA references', (row['original_meta_sha256'], row['original_npz_sha256']),
              (original['meta_sha256'], original['npz_sha256']))
        member_names.add(row['name'])
    members = archive.getmembers()
    check('verified members', (len(members), {member.name for member in members}), (len(member_names), member_names))
    check('regular members', sum(member.isfile() for member in members), len(member_names))
    return rows, {key: value for key, value in manifest.items() if key != 'windows'}


def read_window(archive, row, max_slots):
    name = row['name'] if max_slots == 14 else row['window_id'] + '.npz'
    raw = archive.extractfile(name).read()
    check(row['window_id'] + ' shard SHA', sha256(raw).hexdigest(), row['shard_sha256'])
    with np.load(io.BytesIO(raw), allow_pickle=False) as shard:
        expected = {prefix + field for prefix in ('s0_', 'cand_') for field in AGENT_FIELDS}
        if max_slots == 31:
            expected.update(MAP_FIELDS)
        check('history-only fields', set(shard.files), expected)
        native = {field: shard['s0_' + field] for field in AGENT_FIELDS}
        candidates = {field: shard['cand_' + field] for field in AGENT_FIELDS}
    slots, candidates_ids = row['slot_ids'], row['candidate_ids']
    occupied = sum(agent is not None for agent in slots) - 1
    L = len(candidates_ids)
    check('native slots compact', (len(slots), all(agent is not None for agent in slots[:occupied + 1]),
                                  all(agent is None for agent in slots[occupied + 1:])), (max_slots + 1, True, True))
    check('candidate order and identities', candidates_ids, sorted(set(candidates_ids), key=lambda name: name.encode('utf-8')))
    check('candidate slots full when present', bool(L and occupied != max_slots), False)
    check('candidates disjoint from native slots', bool(set(slots) & set(candidates_ids)), False)
    check('agent array counts', (native['obj_trajs'].shape[0], candidates['obj_trajs'].shape[0]), (max_slots + 1, L))
    check('anchor masks', (native['obj_trajs_mask'].dtype, candidates['obj_trajs_mask'].dtype), (np.bool_, np.bool_))
    check('padding anchors invalid', bool(native['obj_trajs_mask'][occupied + 1:, -1].any()), False)
    for fields, active in ((native, slice(1, occupied + 1)), (candidates, slice(None))):
        xy, valid = anchor(fields, active)
        distances = source_distance(xy, valid)[valid]
        if not np.all(np.isfinite(distances) & (distances < 1e10 - 3)):
            raise ValueError(f"{row['window_id']}: valid anchor distance overlaps the writer's invalid sentinel")
    return Window(native, candidates, occupied, L)


def anchor(fields, rows):
    return fields['obj_trajs'][rows, -1, :2], fields['obj_trajs_mask'][rows, -1]


def source_distance(xy, valid):
    distance = np.linalg.norm(xy, axis=-1)
    return np.where(valid, distance, np.asarray(1e10, dtype=distance.dtype))


def shifted_distance(xy, valid, vectors):
    updated = (xy.astype(np.float64) + vectors).astype(xy.dtype)
    return source_distance(updated, valid)


def rank_violated(distance):
    return (distance[..., :-1] > distance[..., 1:]).any(axis=-1)


def valid_max(distance, valid):
    return np.max(np.where(valid, distance, -np.inf), axis=-1, initial=-np.inf)


def outside_min(distance, valid):
    eligible = np.where(valid, distance, np.inf)
    nearest = np.min(eligible, initial=np.inf)
    without = np.full(eligible.shape, nearest, dtype=eligible.dtype)
    if eligible.size:
        closest = eligible.argmin()
        without[closest] = min(np.min(eligible[:closest], initial=np.inf),
                               np.min(eligible[closest + 1:], initial=np.inf))
    return nearest, without


def boundary(before_inside, after_inside, before_outside, after_outside=None):
    """Compare one side at a time, and preserve the both-sides event for N2."""
    outward = after_inside > before_outside
    previous = np.broadcast_to(before_inside > before_outside, np.shape(outward))
    result = dict(boundary_inputs=int(np.size(after_inside)),
                  boundary_comparable=int(np.count_nonzero(np.isfinite(after_inside) & np.isfinite(before_outside))),
                  boundary_outward=int(np.count_nonzero(outward)),
                  boundary_before=int(np.count_nonzero(previous)))
    if after_outside is not None:
        both = after_inside > after_outside
        result.update(boundary_inward=int(np.count_nonzero(after_outside < before_inside)),
                      boundary_both_moved=int(np.count_nonzero(both)),
                      boundary_new_both_moved=int(np.count_nonzero(both & ~previous)))
    return result


def search(window, method, index, amplitude, w_idx, noise):
    k, L = window.occupied, window.L
    count = k * L
    if count == 0:
        return {field: 0 for field in RATE_FIELDS}, {}
    xy, valid = anchor(window.native, slice(1, k + 1))
    before = source_distance(xy, valid)
    candidate_xy, candidate_valid = anchor(window.candidates, slice(None))
    nearest, _ = outside_min(source_distance(candidate_xy, candidate_valid), candidate_valid)
    n = noise['n_angles'](method, k, L)
    vectors = noise['draw_vectors'](noise['EXP'][method], index, w_idx, n, amplitude)
    displacement = {}
    if method == 'N1':
        slot = np.repeat(np.arange(k), L)
        moved = shifted_distance(xy[slot], valid[slot], vectors)
        after = np.broadcast_to(before, (count, k)).copy()
        after[np.arange(count), slot] = moved
        rank_before = (before[None, :] < before[:, None]).sum(axis=1)
        rank_after = (after < moved[:, None]).sum(axis=1)
        frequency = np.bincount(rank_after - rank_before[slot] + k - 1, minlength=2 * k - 1)
        displacement = {position - k + 1: int(n) for position, n in enumerate(frequency) if n}
    else:
        after = shifted_distance(xy, valid, vectors.reshape(count, k, 2))
    result = dict(inputs=count, rank_violations=int(rank_violated(after).sum()),
                  rank_violations_before=count * int(rank_violated(before)))
    result.update(boundary(valid_max(before, valid), valid_max(after, valid), nearest))
    return result, displacement


def n2_sources(window, index, amplitude, w_idx, noise):
    k, L = window.occupied, window.L
    vectors = noise['draw_vectors'](noise['EXP']['N2'], index, w_idx, noise['n_angles']('N2', k, L), amplitude)
    native = {field: array.copy() for field, array in window.native.items()}
    candidates = {field: array.copy() for field, array in window.candidates.items()}
    for offset, vector in enumerate(vectors[:k], start=1):
        noise['shift_row'](native, offset, vector)
    for offset, vector in enumerate(vectors[k:]):
        noise['shift_row'](candidates, offset, vector)
    return native, candidates


def n2(window, index, amplitude, w_idx, noise):
    k, L = window.occupied, window.L
    native, candidates = n2_sources(window, index, amplitude, w_idx, noise)
    occupied = slice(1, k + 1)
    s0_xy, s0_valid = anchor(window.native, occupied)
    cand_xy, cand_valid = anchor(window.candidates, slice(None))
    s0_before = source_distance(s0_xy, s0_valid)
    s0_after = source_distance(*anchor(native, occupied))
    cand_before = source_distance(cand_xy, cand_valid)
    cand_after = source_distance(*anchor(candidates, slice(None)))
    near_before, omit_before = outside_min(cand_before, cand_valid)
    near_after, omit_after = outside_min(cand_after, cand_valid)
    result = Counter(inputs=1, rank_violations=int(rank_violated(s0_after)),
                     rank_violations_before=int(rank_violated(s0_before)))
    if L:
        result.update(boundary(valid_max(s0_before, s0_valid), valid_max(s0_after, s0_valid), near_before, near_after))
    for slot in range(k):
        keep = np.arange(k) != slot
        deletion_before, deletion_after = s0_before[keep], s0_after[keep]
        bad_before, bad_after = rank_violated(deletion_before), rank_violated(deletion_after)
        result.update(inputs=1 + L, rank_violations=int(bad_after), rank_violations_before=int(bad_before))
        if not L:
            continue
        max_before = valid_max(deletion_before, s0_valid[keep])
        max_after = valid_max(deletion_after, s0_valid[keep])
        result.update(boundary(max_before, max_after, near_before, near_after))
        # A replacement appends the chosen candidate after the compact retained slots.
        result['rank_violations'] += int(np.count_nonzero(bad_after | (deletion_after[-1] > cand_after)))
        result['rank_violations_before'] += int(np.count_nonzero(bad_before | (deletion_before[-1] > cand_before)))
        result.update(boundary(np.maximum(max_before, np.where(cand_valid, cand_before, -np.inf)),
                               np.maximum(max_after, np.where(cand_valid, cand_after, -np.inf)),
                               omit_before, omit_after))
    return dict(result), {}


def measure_window(row, window, w_idx, noise):
    metadata = dict(window_id=row['window_id'], window_index=w_idx, coverage=row['coverage'],
                    occupied_slots=window.occupied, L=window.L,
                    valid_inside=int(anchor(window.native, slice(1, window.occupied + 1))[1].sum()),
                    valid_outside=int(anchor(window.candidates, slice(None))[1].sum()))
    for method in METHODS:
        for index, amplitude in enumerate(noise['AMPS'][method]):
            if method == 'N2':
                counts, displacement = n2(window, index, amplitude, w_idx, noise)
            else:
                counts, displacement = search(window, method, index, amplitude, w_idx, noise)
            yield dict(metadata, experiment=method, amplitude_index=index, amplitude_m=amplitude,
                       **{field: counts.get(field, 0) for field in RATE_FIELDS},
                       rank_delta_counts=json.dumps(displacement, separators=(',', ':')) if displacement else '')


def aggregate(rows):
    totals = {key: sum(row[key] for row in rows) for key in RATE_FIELDS}
    per_window = [row['rank_violations'] / row['inputs'] for row in rows if row['inputs']]
    quantiles = np.quantile(per_window, (0.5, 0.9, 1), method='linear').tolist() if per_window else [None] * 3
    histogram = Counter()
    for row in rows:
        if row['rank_delta_counts']:
            histogram.update({int(rank): count for rank, count in json.loads(row['rank_delta_counts']).items()})
    inputs, boundary_inputs = totals['inputs'], totals['boundary_inputs']
    return dict(windows=len(rows), windows_with_inputs=len(per_window), **totals,
                rank_fraction=totals['rank_violations'] / inputs if inputs else None,
                window_median=quantiles[0], window_p90=quantiles[1], window_max=quantiles[2],
                boundary_fractions={key: value / boundary_inputs if boundary_inputs else None
                                    for key, value in totals.items() if key.startswith('boundary_') and key != 'boundary_inputs'},
                rank_delta_counts=dict(sorted(histogram.items())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--slots', required=True, type=int, choices=(14, 31), help='Non-target slot budget')
    parser.add_argument('--autobot-receipt', type=Path)
    args = parser.parse_args()
    max_slots = args.slots
    destination = args.destination.resolve()
    if destination.parent != TASK / 'records':
        raise ValueError('expected a new direct output directory within this task records folder')
    if destination.exists():
        raise FileExistsError(destination)
    noise = frozen_functions()
    if max_slots == 31:
        if args.autobot_receipt is not None:
            raise ValueError('the AutoBot receipt applies to the 14-slot cache')
        writer = writer_provenance()
        preflight = json.loads(verified_read(INPUT_PREFLIGHT, INPUT_PREFLIGHT_SHA))
        check('bound full input acceptance', (preflight['scope'], preflight['checks'], preflight['cache_sha256']),
              ('full', 'pass', INDEX_SHA))
        source_path, expected_sha = ARCHIVE, ARCHIVE_SHA
        provenance = dict(index_sha256=INDEX_SHA, input_preflight_sha256=INPUT_PREFLIGHT_SHA,
                          training_writer=writer)
    else:
        if args.autobot_receipt is None:
            raise ValueError('the 14-slot run requires the verified 241 archive receipt')
        receipt = json.loads(args.autobot_receipt.read_bytes())
        check('archive receipt identity', (receipt['host'], receipt['archive'], receipt['counts']),
              (241, 'autobot_anchor_history.tar.gz', autobot.EXPECTED))
        source_path = args.autobot_receipt.with_name(receipt['archive'])
        expected_sha = receipt['sha256']
        check('projected archive size', source_path.stat().st_size, receipt['bytes'])
        provenance = dict(autobot_receipt_sha256=file_sha(args.autobot_receipt))
    check('complete local archive', file_sha(source_path), expected_sha)
    print('S07_INPUT', json.dumps(dict(script_sha256=file_sha(Path(__file__)), archive_sha256=expected_sha,
          frozen_source_sha256=FROZEN_SHA, numpy=np.__version__, slots=max_slots)), flush=True)
    destination.mkdir()
    begin = time.perf_counter()
    groups = defaultdict(list)
    aggregate_path = destination / 'RANK_RATES_SUMMARY.json'
    csv_path = destination / 'RANK_RATES_BY_WINDOW.csv'
    with tarfile.open(source_path, 'r:*') as archive, csv_path.open('x', newline='', encoding='utf-8') as output:
        if max_slots == 31:
            rows = wayformer_index(archive, max_slots)
        else:
            rows, source_record = autobot_index(archive, max_slots)
            provenance.update(autobot_source=source_record)
        csv_writer = csv.DictWriter(output, CSV_FIELDS)
        csv_writer.writeheader()
        for w_idx, row in enumerate(rows):
            window = read_window(archive, row, max_slots)
            for measured in measure_window(row, window, w_idx, noise):
                csv_writer.writerow(measured)
                groups[measured['experiment'], measured['amplitude_index'], measured['amplitude_m']].append(measured)
            if (w_idx + 1) % 250 == 0 or w_idx + 1 == len(rows):
                print(f'S07_PROGRESS windows={w_idx + 1}/{len(rows)} seconds={time.perf_counter() - begin:.1f}', flush=True)
    summary = []
    for (method, index, amplitude), rows in groups.items():
        result = dict(experiment=method, amplitude_index=index, amplitude_m=amplitude)
        for name, group in (('all', rows), ('L0', [row for row in rows if row['L'] == 0]),
                            ('positive_L', [row for row in rows if row['L'] > 0])):
            result[name] = aggregate(group)
        summary.append(result)
    data = dict(archive_sha256=expected_sha, frozen_source_sha256=FROZEN_SHA, numpy=np.__version__,
                non_target_slots=max_slots, by_window_sha256=file_sha(csv_path), windows=len(rows),
                rows=10 * len(rows), results=summary, **provenance)
    check('full CSV coverage', sum(len(group) for group in groups.values()), data['rows'])
    with aggregate_path.open('x', encoding='utf-8') as output:
        json.dump(data, output, indent=2, sort_keys=True, allow_nan=False)
        output.write('\n')
    print('S07_DONE', json.dumps(dict(windows=data['windows'], rows=data['rows'], csv_sha=data['by_window_sha256'],
          summary_sha=file_sha(aggregate_path), seconds=round(time.perf_counter() - begin, 3))), flush=True)


if __name__ == '__main__':
    main()
