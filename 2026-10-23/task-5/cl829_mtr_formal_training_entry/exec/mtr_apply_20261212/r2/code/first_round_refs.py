"""CL965 §6.7 reference bindings and label-free policy scoring."""

import csv
import io
import json
import math
from pathlib import Path

import numpy as np

from handoff import digest


SYSTEMS = (20261006, 20261007, 20261008)
POLICIES = ('H_cv', 'G_direct', 'P_del')
FINAL = Path('/home/thsxw/cl131/policy_real_cl231/runs/own/final')


class ReferenceError(ValueError):
    pass


def checked(data, expected, name):
    observed = digest(data)
    if observed != expected:
        raise ReferenceError(f'{name}: observation {observed}, expected {expected}')
    return data


def read_binding(root, supplement):
    """Project the frozen manifests and selections to the metadata needed to apply."""
    records = {}
    for line in supplement.read_text(encoding='utf-8').splitlines():
        if line.startswith('C') and ' | sha | ' in line:
            _, _, path, sha = line.split(' | ')
            records[path.removeprefix('T5\\').replace('\\', '/')] = sha

    base = 'cl231_policy_stage_real_run/results'

    def open_declared(relative):
        path = f'{base}/{relative}'
        return checked((root / path).read_bytes(), records[path], path)

    manifest = json.loads(open_declared('runs/own/MANIFEST.json'))
    inventory = {}
    for line in open_declared('logs/runs_sha256.txt').decode('utf-8').splitlines():
        sha, path = line.split(maxsplit=1)
        inventory[path] = sha

    observations = {}
    bindings = {}
    oracles = {}
    for system in SYSTEMS:
        bindings[system] = {}
        for policy in POLICIES:
            stem = f'{policy}_s{system}'
            sel = f'selection/{stem}.json'
            selection = json.loads(open_declared(f'runs/own/{sel}'))['final']
            chosen = selection['chosen']
            tau = float(chosen['tau'])
            budget = chosen['T']
            if math.isnan(tau) or (policy == 'H_cv' and budget is not None):
                raise ReferenceError(f'{stem}: invalid frozen threshold or budget')
            record = {'tau': str(tau), 'budget': budget, 'selection_sha256': records[f'{base}/runs/own/{sel}']}
            if policy != 'H_cv':
                if type(budget) is not int or budget <= 0:
                    raise ReferenceError(f'{stem}: invalid frozen budget')
                record.update(final_seed=selection['final_seed'], standardizer_sha256=selection['standardizer_sha256'])
                files = record['files'] = {}
                for kind in ('weights', 'standardizer'):
                    for ext in ('bin', 'json'):
                        name = f'{stem}_{kind}.{ext}'
                        rel = f'final/{name}'
                        expected = manifest[rel]['sha256']
                        in_log = inventory[f'./own/{rel}']
                        if in_log != expected:
                            raise ReferenceError(f'{name}: inventory {in_log}, manifest {expected}')
                        observation = {'manifest': expected, 'inventory': in_log}
                        if ext == 'bin':
                            ref = selection[f'{kind}_file_sha256']
                            if ref != expected:
                                raise ReferenceError(f'{name}: selection {ref}, manifest {expected}')
                            observation['selection'] = ref
                        files[name] = expected
                        observations[name] = observation
            bindings[system][policy] = record
        path = f'actions/H_cv_tau0_s{system}.csv'
        expected = manifest[path]['sha256']
        if inventory[f'./own/{path}'] != expected:
            raise ReferenceError(f'{path}: inventory/manifest disagreement')
        source = checked((root / f'{base}/runs/own/{path}').read_bytes(), expected, path)
        oracles[system] = (expected, source)
    return bindings, observations, oracles


def load_arrays(final, stem, files):
    meta_path, data_path = stem + '.json', stem + '.bin'
    meta = json.loads(checked((final / meta_path).read_bytes(), files[meta_path], meta_path))
    data = checked((final / data_path).read_bytes(), files[data_path], data_path)
    if meta['byte_order'] != 'little' or meta['bin_sha256'] != files[data_path]:
        raise ReferenceError(f'{stem}: byte order or sidecar digest')
    result = {}
    offset = 0
    for entry in meta['arrays']:
        key = entry['key']
        dtype = np.dtype(entry['dtype'])
        shape = tuple(entry['shape'])
        extent = math.prod(shape) * dtype.itemsize
        if (entry['offset'] != offset or key in result or dtype.kind not in ('f', 'i')
                or dtype.byteorder == '>' or not 0 < extent <= len(data) - offset):
            raise ReferenceError(f'{stem}: malformed array index')
        result[key] = np.frombuffer(data, dtype=dtype, count=math.prod(shape), offset=offset).reshape(shape)
        offset += extent
    if sorted(result) != list(result) or offset != len(data):
        raise ReferenceError(f'{stem}: array coverage')
    return result


def action_fields(dev, actions):
    selected = actions.g & (actions.row >= 0)
    candidate = np.full(len(dev.window_id), -1, dtype=np.int64)
    candidate[selected] = dev.row_i[actions.row[selected]]
    return {'acted': actions.g, 'feature_row': actions.row, 'slot': actions.o, 'candidate_index': candidate,
            'score': actions.score, 'tau': actions.tau, 'budget': actions.T}


def apply(dev, system, records, pc, asset_root=FINAL):
    """Use CL224 scoring and gate definitions with the already loaded action-feature view."""
    cfg = pc.Config(device='cpu', threads=4)
    torch = pc.setup_torch(cfg)
    wins = np.arange(dev.n_repl)
    indices, scores, rows = pc.hcv_scored(dev, wins)
    result = {'H_cv': action_fields(dev, pc.apply_threshold(dev, 'swap', scores, rows,
                                                           float(records['H_cv']['tau']), indices)),
              'H_cv_tau0': action_fields(dev, pc.apply_threshold(dev, 'swap', scores, rows, 0.0, indices))}
    for policy in ('G_direct', 'P_del'):
        record = records[policy]
        stem = f'{policy}_s{system}'
        entries = record['files']
        packed_std = load_arrays(asset_root, stem + '_standardizer', entries)
        std = pc.Standardizer(packed_std['mean'], packed_std['sd'], packed_std['mask'].astype(bool))
        if std.digest() != record['standardizer_sha256']:
            raise ReferenceError(f'{stem}: reconstructed standardizer digest')
        packed_weights = load_arrays(asset_root, stem + '_weights', entries)
        state = {key: torch.from_numpy(value.copy()) for key, value in packed_weights.items()}
        if record['final_seed'] != pc.derived_seed(system, pc.FINAL_A, 5):
            raise ReferenceError(f'{stem}: final seed differs from frozen derivation')
        init_seed, _ = pc.stream_seeds(record['final_seed'])
        net = pc.make_net(len(std.mean), init_seed)
        predictions = pc.predict(dev, cfg, policy, std, state, net, pc.rows_of(dev, policy, wins))
        scores, best, pred = pc.window_scores(dev, policy, wins, predictions)
        kind = pc.kind_of(policy)
        budget = record['budget']
        result[policy] = action_fields(dev, pc.apply_threshold(dev, kind, scores, best, float(record['tau']),
                                                               indices, pred=pred, T=budget))
        if policy == 'G_direct':
            result['G_direct_forced'] = action_fields(dev, pc.apply_threshold(dev, kind, scores, best, -math.inf,
                                                                            indices, pred=pred, T=budget))
    return result


def hcv_identity(keys, actions):
    for key, acted, slot, candidate in zip(keys, actions['acted'], actions['slot'], actions['candidate_index']):
        yield key, str(int(acted)), str(int(slot)) if acted else '', str(int(candidate)) if acted else ''


def compare_hcv(keys, actions, expected_csv):
    fields = ('window_id', 'act', 'o', 'i')
    oracle = [tuple(row[field] for field in fields) for row in csv.DictReader(io.StringIO(expected_csv.decode('utf-8')))]
    observed = list(hcv_identity(keys, actions))
    if observed != oracle:
        raise ReferenceError('H_cv_tau0: action identity differs from the CL231 label-free oracle')
    return len(observed)
