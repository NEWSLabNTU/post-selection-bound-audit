"""29K AutoBot admission derived only from the issued label-free source chain."""

import io
import json
import platform
import zipfile

import numpy as np

from autobot_p12 import (
    FEATURE_WRITER, FORWARD, HISTORY, SEEDS, SHARD_COLUMNS, VIEWS,
    Permit, _csv, _json, _menu, _shard_name, need, original_fold,
)
from autobot_source_29i_r2 import (
    CACHE_MEMBER, ISSUED_CODE_MANIFEST, ISSUED_CONFIG, REBUILT_MEMBER,
    checked_axis, digest, enrolled, is_digest, load_cell, member_map, read_regular,
)
from rebuild_s0_29i import bind_s0_writer

CACHE_WRITER = '9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4'
TOOLS_SHA = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
TOOLS = dict.fromkeys(SEEDS, TOOLS_SHA)
CACHE_FIELDS = {
    'window_id', 'scenario_id', 'superset_index', 'status', 'meta_file', 'npz_file',
    'meta_sha256', 'npz_sha256', 'native', 'deletion', 'replacement', 'order',
}
INDEX_FIELDS = {'scenario_id', 'superset_index', 'file', 'sha256', 'actions'}
IDENTITY_FIELDS = {'scenario_id', 'superset_index', 'slot_ids', 'candidate_ids', 'action_ids', 'order_slots'}


def sha_checked(raw, expected, reason):
    need(type(raw) is bytes and is_digest(expected) and digest(raw) == expected, reason)
    return raw


def origin_axis(raw, expected_n):
    rows = [_json(line) for line in raw.splitlines() if line.strip()]
    need(all(type(r) is dict and set(r) == CACHE_FIELDS and r['status'] == 'cached'
             for r in rows), 'cache-roster-fields')
    axis, indices = checked_axis(raw, expected_n)
    return tuple(zip(axis, indices))


def native_window_pins(keys):
    return tuple(json.dumps([name, at], ensure_ascii=True, separators=(',', ':')) for name, at in keys)


def seed_members(seed, cfg, static, names, root):
    header = _json(static[seed, 'HEADER.json'])
    need((header['seed'], header['store'], header['cache_index_sha256'], header['tools_sha256'])
         == (seed, 'xy30', cfg['cache']['index_sha256'], TOOLS_SHA), 'issued-header')
    index = _json(static[seed, 'INDEX.json'])
    actions = [_json(line) for line in static[seed, 'ACTION_IDENTITIES.jsonl'].splitlines()]
    need(type(index) is list and all(type(r) is dict and set(r) == INDEX_FIELDS for r in index)
         and all(type(r) is dict and set(r) == IDENTITY_FIELDS for r in actions), 'ledger-roster-fields')
    for rows in (index, actions):
        need(tuple((r['scenario_id'], r['superset_index']) for r in rows) == names, 'original-ledger-axis')
    for row, identity in zip(index, actions):
        _, _, menu, _, controls = _menu(identity)
        need(type(row['actions']) is int and row['actions'] == len(menu) + controls, 'ledger-menu-size')
        rel = _shard_name(row['file'])
        sha = row['sha256']
        need(is_digest(sha), 'index-shard-identity')
        yield (seed, rel), root + '/' + rel, Permit('shard', sha, sha, FORWARD[seed], True)


def expanded_cell(cfg, s0_writer, bound_view, trace, read_once=read_regular):
    """Build the permitted member set before any shard opens, then reuse the original parser."""
    expected_n = cfg['cache']['expected_n']
    need(type(expected_n) is int and expected_n > 0, 'issued-cache-count')
    members = member_map(cfg)
    del members[REBUILT_MEMBER]
    physical = set()

    def opening(path, role, seed):
        need(path not in physical, 'second-physical-open')
        physical.add(path)
        trace(seed, role, 'attempt')
        raw = read_once(path)
        trace(seed, role, 'opened')
        return raw

    buffers = {}
    paths, permits = {}, {}
    for key, member in members.items():
        buffers[key] = sha_checked(opening(member.path, member.role, key[0]), member.sha, 'issued-member-digest')
        paths[key] = member.path
        permits[key] = Permit(member.role, member.sha, member.sha, member.producer or CACHE_WRITER, True)

    names = origin_axis(buffers[CACHE_MEMBER], expected_n)
    axis = tuple(key for key, _ in names)
    fold = tuple(_csv(buffers[None, 'FOLDS_WOMD.csv'], ('scenario_id', 'superset_index', 'fold')))
    need(tuple((r['scenario_id'], int(r['superset_index'])) for r in fold) == names
         and all(int(r['fold']) == original_fold(r['scenario_id']) for r in fold), 'independent-fold-axis')
    history = tuple(_csv(buffers[None, 'FEATURES_WOMD_HISTORY.csv'], HISTORY))
    need(tuple(row['scenario_id'] for row in history) == axis, 'independent-history-axis')

    for seed in SEEDS:
        for key, path, permit in seed_members(seed, cfg, buffers, names, cfg['ledgers'][str(seed)]['dir']):
            need(key not in paths, 'duplicate-index-shard')
            paths[key], permits[key] = path, permit

    by_path = {path: key for key, path in paths.items()}
    need(len(by_path) == len(paths), 'shared-physical-path')

    def pass_bytes(path):
        key = by_path[path]
        if key in buffers:
            return buffers.pop(key)
        permit = permits[key]
        raw = sha_checked(opening(path, permit.role, key[0]), permit.sha256, 'issued-shard-digest')
        with zipfile.ZipFile(io.BytesIO(raw)) as pack:
            need(sorted(pack.namelist()) == sorted(f'{field}.npy' for field in SHARD_COLUMNS), 'shard-columns')
        return raw

    data, rep = load_cell(cfg, paths, permits, TOOLS, pass_bytes, s0_writer=s0_writer)
    need(data['axis'] == axis and data['columns'] == VIEWS['all'] and not buffers
         and physical == set(by_path), 'final-original-support')
    view = bound_view('AutoBot', 'F0', VIEWS['all'], axis, native_window_pins(names))
    return data, view, rep


def bind(config_raw, manifest_raw, frozen_cl298, bound_view, trace):
    cfg = enrolled(config_raw, ISSUED_CONFIG, 'issued-config')
    manifest = enrolled(manifest_raw, ISSUED_CODE_MANIFEST, 'issued-code-manifest')
    refs = {f'/s0_features/{seed}': cfg['s0_features'][str(seed)][1] for seed in SEEDS}
    refs.update({f'/{role}': cfg[role][1] for role in ('folds', 'history')})
    need(all(manifest['inputs'].get(k) == sha for k, sha in refs.items()), 'issued-feature-inputs')
    need(manifest['versions'].get('python') == platform.python_version()
         and manifest['versions'].get('numpy') == np.__version__, 'issued-s0-runtime')
    s0_writer = bind_s0_writer(frozen_cl298)
    spent = False

    def take():
        nonlocal spent
        need(not spent, 'read-ab-already-consumed')
        spent = True
        return expanded_cell(cfg, s0_writer, bound_view, trace)

    return take
