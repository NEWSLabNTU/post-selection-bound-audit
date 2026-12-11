"""Materialize or verify one A-only staged extract from a digest-bound source inventory."""
import argparse
import hashlib
import io
import json
from pathlib import Path

import numpy as np

from build_a_release import Inventory, sha

SEEDS = (20261006, 20261007, 20261008)
PRODUCER_FILE = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py')
PRODUCER_SHA = 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a'
EMPTY_MASK = 'index 0 is out of bounds for axis 0 with size 0'


def authorized_exceptions(rows, fixture):
    if fixture:
        return all((r['exception_type'], r['function']) == ('IndexError', 'find_true_segments') for r in rows)
    if PRODUCER_FILE.resolve(strict=True) != PRODUCER_FILE or sha(PRODUCER_FILE) != PRODUCER_SHA:
        raise ValueError('source producer frame code identity')
    # The producer verifies the enclosing traceback frame and emits the terminal frame.
    return all((r['exception_type'], r['message'], r['file'], r['line'], r['function']) ==
               ('IndexError', EMPTY_MASK, str(PRODUCER_FILE), 197, '<listcomp>') for r in rows)


class SourceInventory(Inventory):
    required_groups = frozenset(('cache', 'stage0', 'exclusions', 'original_06', 'original_07', 'original_08'))


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def observed(binding, pin, fixture):
    raw = binding.read_bytes()
    if digest(raw) != pin:
        raise ValueError('source binding digest')
    plan = json.loads(raw)
    if plan['purpose'] != ('CL436-A-fixture-source' if fixture else 'CL436-A-source') or plan['mode'] != 'standin':
        raise ValueError('source purpose')
    inv = SourceInventory(plan)

    def leaf(root, name, want, group):
        part = Path(name)
        if part.is_absolute() or '..' in part.parts:
            raise ValueError('source relative path')
        p = inv.require(str(Path(root) / part), want, group)
        if p.resolve() != p:
            raise ValueError('source path alias')
        raw = p.read_bytes()
        if digest(raw) != want:
            raise ValueError('source leaf digest')
        return raw

    def jsonl(raw):
        return [json.loads(line) for line in raw.splitlines()]

    def key(r):
        return (r['superset_index'], r['scenario_id'])

    cfg = plan['inputs']
    cache = cfg['cache']
    original_cache = jsonl(leaf(cache['dir'], 'WINDOWS.jsonl', cache['index_sha256'], 'cache'))
    cached = sorted(map(key, original_cache))
    stage = jsonl(leaf(cfg['formal_root'], *cfg['stage0'], 'stage0'))
    excluded = jsonl(leaf(cfg['formal_root'], *cfg['excluded'], 'exclusions'))
    stage_keys = list(map(key, stage))
    exception_keys = set(map(key, excluded))
    if (len(excluded) != 9 or len(exception_keys) != 9 or not authorized_exceptions(excluded, fixture)
            or len(stage_keys) != len({i for i, _ in stage_keys})
            or len(stage_keys) != len({w for _, w in stage_keys})
            or len(stage_keys) != len(cached) + 9 or set(cached) & exception_keys
            or set(stage_keys) != set(cached) | exception_keys or not cached
            or (not fixture and len(cached) != 5858)):
        raise ValueError('source census identity/count')
    census = []
    for row in stage:
        _, w = key(row)
        objects = row['context'] + row['outside']
        ids = [o['track_id'] for o in objects]
        if not isinstance(w, str) or not w or any(not isinstance(t, str) or not t for t in ids):
            raise ValueError('stage0 identity type')
        census.append({'id': w, 'cached': key(row) not in exception_keys, 'track_ids': ids})

    sources, ledgers = {}, {}
    for seed in SEEDS:
        s = str(seed)
        group = 'original_' + s[-2:]
        spec = cfg['ledgers'][s]
        directory = spec['dir']
        rows = sorted(json.loads(leaf(directory, 'INDEX.json', spec['index_sha256'], group)), key=key)
        ident = jsonl(leaf(directory, 'ACTION_IDENTITIES.jsonl', spec['identities_sha256'], group))
        header = json.loads(leaf(directory, 'HEADER.json', spec['header_sha256'], group))
        if (list(map(key, rows)) != cached or list(map(key, ident)) != cached or header['seed'] != seed
                or header['store'] != 'xy30' or header['cache_index_sha256'] != cache['index_sha256']
                or len({r['file'] for r in rows}) != len(rows)):
            raise ValueError('source index/header identity')
        tracks, probabilities, top = [], [], []
        links = []
        for row, i in zip(rows, ident):
            archive = leaf(directory, row['file'], row['sha256'], group)
            with np.load(io.BytesIO(archive), allow_pickle=False) as z:
                act = np.column_stack((z['a_type'], z['o_slot'], z['i_index']))
                if act.dtype.kind != 'i' or act.tolist() != i['action_ids'] or np.count_nonzero(act[:, 0] == 0) != 1:
                    raise ValueError('source shard actions')
                s0 = int(np.flatnonzero(act[:, 0] == 0)[0])
                if act[s0].tolist() != [0, -1, -1]:
                    raise ValueError('registered S0 action identity')
                traj, probs, mode = z['traj'][s0], z['probs'][s0], z['top1'][s0]
                full = z['full_s0'][:, :30, :2]
                if (traj.shape != (6, 30, 2) or probs.shape != (6,) or mode.dtype.kind != 'i'
                        or not np.isfinite(traj).all() or not np.isfinite(probs).all()
                        or int(mode) != int(np.argmax(probs)) or traj.dtype != full.dtype
                        or traj.tobytes() != full.tobytes()):
                    raise ValueError('source S0 slice or first argmax')
            tracks.append(traj)
            probabilities.append(probs)
            top.append(int(mode))
            links.append([*key(row), row['sha256'], s0, int(mode)])
        ledgers[s] = dict(ids=np.array([w for _, w in cached]), probs=np.stack(probabilities),
                          top1=np.array(top, dtype=np.int64), traj=np.stack(tracks))
        sources[s] = {'index_sha256': spec['index_sha256'], 'identities_sha256': spec['identities_sha256'],
                      'header_sha256': spec['header_sha256'], 'ordered_shard_links_sha256': digest(encode(links)),
                      'scenes': len(links)}
    provenance = {'binding_sha256': pin, 'extractor_sha256': sha(Path(__file__)), 'source_ledgers': sources,
                  'stage0_sha256': cfg['stage0'][1], 'exclusions_sha256': cfg['excluded'][1],
                  'cache_index_sha256': cache['index_sha256'], 'prenative': len(census), 'cached': len(cached),
                  'exceptions': 9, 'track_id_origin': 'stage0 context and outside, input order'}
    return census, ledgers, provenance


def transfer(binding, pin, output, fixture=False, verify=False):
    census, ledgers, provenance = observed(binding, pin, fixture)
    if not verify:
        output.mkdir()
    manifest = {'purpose': 'A-fixture' if fixture else 'A-staged-extracts', 'original_s0': {}}
    data = output / 'census.json'
    if not verify:
        data.write_bytes(encode(census))
    if data.read_bytes() != encode(census):
        raise ValueError('extract census/order/origins')
    manifest['census'] = {'file': data.name, 'sha256': sha(data)}
    for seed, arrays in ledgers.items():
        leaf = output / f'original_{seed}.npz'
        if not verify:
            np.savez(leaf, **arrays)
        with np.load(leaf, allow_pickle=False) as z:
            if set(z.files) != arrays.keys() or len(z.files) != len(arrays):
                raise ValueError('extract fields')
            for k, v in arrays.items():
                got = z[k]
                if got.shape != v.shape or got.dtype != v.dtype or got.tobytes() != v.tobytes():
                    raise ValueError('extract payload differs from original S0')
        manifest['original_s0'][seed] = {'file': leaf.name, 'sha256': sha(leaf)}
    stage = output / 'stage.json'
    receipt = output / 'EXTRACTION_RECEIPT.json'
    if not verify:
        stage.write_bytes(encode(manifest))
        receipt.write_bytes(encode(dict(provenance, stage_sha256=sha(stage))))
    if (stage.read_bytes() != encode(manifest)
            or receipt.read_bytes() != encode(dict(provenance, stage_sha256=sha(stage)))):
        raise ValueError('extract manifest or receipt digest binding')
    return {'status': 'pass', 'prenative': len(census), 'cached': provenance['cached'], 'exceptions': 9,
            'stage_sha256': sha(stage), 'extraction_sha256': sha(receipt)}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=('write', 'verify'))
    p.add_argument('binding', type=Path)
    p.add_argument('sha256')
    p.add_argument('stage_dir', type=Path)
    p.add_argument('--fixture', action='store_true')
    a = p.parse_args()
    print(json.dumps(transfer(a.binding, a.sha256, a.stage_dir, a.fixture, a.mode == 'verify'), sort_keys=True))
