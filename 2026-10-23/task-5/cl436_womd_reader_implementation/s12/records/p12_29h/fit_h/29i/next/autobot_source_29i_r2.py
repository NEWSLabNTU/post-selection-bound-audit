"""Bind one AutoBot cell to its authorized label-free members, inside the original domain."""

from __future__ import annotations

import hashlib
import os
import platform
import stat
from dataclasses import dataclass
from pathlib import PurePosixPath

import numpy as np

from autobot_f0_supports import load_autobot_views
from autobot_p12 import AdmittedBuffers, FEATURE_WRITER, FORWARD, HEX, Permit, SEEDS, _csv, _json, _shard_name, need
from rebuild_s0_29i import RebuiltS0, bind_s0_writer


ISSUED_CONFIG = '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1'
ISSUED_CODE_MANIFEST = 'c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987'
CACHE_MEMBER = (None, 'WINDOWS.jsonl')
REBUILT_MEMBER = (SEEDS[-1], f'FEATURES_WOMD_S0_s{SEEDS[-1]}.csv')
PURPOSE = 'P12 AutoBot label-free full-cell rehearsal'


@dataclass(frozen=True)
class Member:
    path: str
    role: str
    sha: str
    producer: str | None


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def is_digest(value):
    return type(value) is str and HEX.fullmatch(value) is not None


def enrolled(raw, sha, refusal):
    need(type(raw) is bytes and is_digest(sha) and digest(raw) == sha, refusal)
    return _json(raw)


def absolute(path):
    member = PurePosixPath(path)
    need(member.is_absolute() and str(member) == path and '..' not in member.parts
         and member.root == '/', 'member_path')
    return member


def member_map(cfg):
    cache = cfg['cache']
    members = {CACHE_MEMBER: Member(str(absolute(cache['dir']) / 'WINDOWS.jsonl'),
                                    'cache_index', cache['index_sha256'], None)}
    for role, name in (('folds', 'FOLDS_WOMD.csv'), ('history', 'FEATURES_WOMD_HISTORY.csv')):
        path, sha = cfg[role]
        need(absolute(path).name == name, 'member_role_path')
        members[None, name] = Member(path, role, sha, FEATURE_WRITER)

    for seed in SEEDS:
        item = cfg['ledgers'][str(seed)]
        ledger = absolute(item['dir'])
        for name, role in (('HEADER.json', 'header'), ('INDEX.json', 'index'),
                           ('ACTION_IDENTITIES.jsonl', 'identities')):
            members[seed, name] = Member(str(ledger / name), role, item[role + '_sha256'], FORWARD[seed])
        name = f'FEATURES_WOMD_S0_s{seed}.csv'
        path, sha = cfg['s0_features'][str(seed)]
        need(absolute(path).name == name, 'member_role_path')
        members[seed, name] = Member(path, 's0_features', sha, FEATURE_WRITER)
    return members


def parse_admission(cfg, grant_raw, expected_sha, *, rebuild_third=False):
    grants = enrolled(grant_raw, expected_sha, 'external_grant_digest')
    need(set(grants) == {'purpose', 'tools', 'members'} and grants['purpose'] == PURPOSE, 'grant_purpose')
    n = cfg['cache']['expected_n']
    need(type(n) is int and n > 0, 'cache_count')
    need(set(grants['tools']) == {str(s) for s in SEEDS}, 'tools_seed_support')
    tools = {int(k): v for k, v in grants['tools'].items()}
    need(all(is_digest(v) for v in tools.values()), 'tools_digest')

    fixed = member_map(cfg)
    if rebuild_third:
        del fixed[REBUILT_MEMBER]
    paths, permits, counts = {}, {}, dict.fromkeys(SEEDS, 0)
    for entry in grants['members']:
        need(set(entry) == {'seed', 'member', 'role', 'sha256', 'first_read_sha256',
                            'producer_sha256', 'whole_file_label_free', 'whole_file_evidence_sha256'},
             'grant_fields')
        seed, name = entry['seed'], entry['member']
        need(seed is None or (type(seed) is int and seed in SEEDS), 'grant_seed')
        key = seed, name
        need(not rebuild_third or key != REBUILT_MEMBER, 'old_s0_open_forbidden')
        need(key not in permits, 'duplicate_member')
        role, sha, producer = (entry[c] for c in ('role', 'sha256', 'producer_sha256'))
        need(all(is_digest(v) for v in (sha, producer, entry['whole_file_evidence_sha256']))
             and entry['first_read_sha256'] == sha, 'member_binding')
        need(entry['whole_file_label_free'] is True, 'whole_member_admission')

        if key in fixed:
            approved = fixed[key]
            need(role == approved.role and sha == approved.sha
                 and (approved.producer is None or producer == approved.producer), 'fixed_member_binding')
            paths[key] = approved.path
        else:
            need(seed is not None and role == 'shard' and producer == FORWARD[seed], 'member_scope')
            paths[key] = str(absolute(cfg['ledgers'][str(seed)]['dir']) / _shard_name(name))
            counts[seed] += 1
        permits[key] = Permit(role, sha, entry['first_read_sha256'], producer, True)

    need(set(fixed) <= set(permits) and all(counts[s] == n for s in SEEDS), 'member_set')
    need(len(set(paths.values())) == len(paths), 'duplicate_member_path')
    return paths, permits, tools


def checked_axis(raw, count):
    rows = [_json(line) for line in raw.splitlines() if line.strip()]
    need(len(rows) == count, 'cache_count')
    need(all(type(r['scenario_id']) is str and r['scenario_id'] and r['window_id'] == r['scenario_id']
             and type(r['superset_index']) is int and r['superset_index'] >= 0 for r in rows), 'cache_identity')
    rows.sort(key=lambda r: r['superset_index'])
    index = tuple(r['superset_index'] for r in rows)
    axis = tuple(r['scenario_id'] for r in rows)
    need(len(set(index)) == count == len(set(axis)), 'cache_identity')
    return axis, index


def read_regular(path):
    """Open only one fixed leaf beneath no-symlink directory descriptors (Linux)."""
    parts = absolute(path).parts[1:]
    directory_flags = os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    parent = os.open('/', directory_flags)
    try:
        for piece in parts[:-1]:
            next_fd = os.open(piece, directory_flags, dir_fd=parent)
            os.close(parent)
            parent = next_fd
        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, 'rb') as stream:
            before = os.fstat(stream.fileno())
            need(stat.S_ISREG(before.st_mode), 'member_not_regular')
            raw = stream.read()
            after = os.fstat(stream.fileno())
        identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
        need(identity(before) == identity(after) and len(raw) == after.st_size, 'member_changed_during_read')
        return raw
    finally:
        os.close(parent)


def load_cell(cfg, paths, permits, tools, read_once, *, s0_writer=None):
    """Bytes are delivered once, authenticated, then reused in memory for checks and decode."""
    spent = set()

    def take(seed, name):
        key = seed, name
        need(key in paths and key not in spent, 'read_outside_grant_or_repeated')
        spent.add(key)
        return read_once(paths[key])

    cache_sha = cfg['cache']['index_sha256']
    raw = take(*CACHE_MEMBER)
    need(type(raw) is bytes and digest(raw) == cache_sha, 'cache_index_digest')
    axis, indices = checked_axis(raw, cfg['cache']['expected_n'])
    admitted = AdmittedBuffers(permits, take)
    reconstructed = None
    if s0_writer is not None:
        need(REBUILT_MEMBER not in paths, 'old_s0_open_forbidden')
        want = cfg['s0_features'][str(SEEDS[-1])][1]
        reconstructed = RebuiltS0(axis, indices, want, s0_writer)

    class SameCacheFold:
        def get(self, seed, name, role, producer, expected=None):
            if reconstructed is not None and (seed, name) == REBUILT_MEMBER:
                need(role == 's0_features' and producer == FEATURE_WRITER, 's0_virtual_role')
                return reconstructed.verified_csv()
            raw = admitted.get(seed, name, role, producer, expected)
            if role == 'folds':
                folds = tuple(_csv(raw, ('scenario_id', 'superset_index', 'fold')))
                need(tuple((row['scenario_id'], int(row['superset_index'])) for row in folds)
                     == tuple(zip(axis, indices)), 'fold_cache_index')
            if reconstructed is not None and seed == SEEDS[-1]:
                if role == 'index':
                    reconstructed.bind_index(raw)
                elif role == 'shard':
                    reconstructed.shard(name, raw)
            return raw

    result = load_autobot_views(SameCacheFold(), axis, cache_sha, tools)
    need(spent == set(paths), 'unused_grant_members')
    return result


def make_reader(config_raw, manifest_raw, grant_raw, expected_grant_sha, read_once=read_regular, *, frozen_cl298=None):
    """Build an unspent reader only after every external grant and first-read binding passes."""
    cfg = enrolled(config_raw, ISSUED_CONFIG, 'issued_config_digest')
    manifest = enrolled(manifest_raw, ISSUED_CODE_MANIFEST, 'issued_manifest_digest')
    refs = {f'/s0_features/{seed}': cfg['s0_features'][str(seed)][1] for seed in SEEDS}
    refs.update({f'/{role}': cfg[role][1] for role in ('folds', 'history')})
    need(all(manifest['inputs'].get(k) == v for k, v in refs.items()), 'issued_feature_inputs')
    paths, permits, tools = parse_admission(cfg, grant_raw, expected_grant_sha, rebuild_third=frozen_cl298 is not None)
    s0_writer = None
    if frozen_cl298 is not None:
        need(manifest['versions'].get('python') == platform.python_version()
             and manifest['versions'].get('numpy') == np.__version__, 's0_writer_runtime')
        s0_writer = bind_s0_writer(frozen_cl298)
    used = False

    def read_cell():
        nonlocal used
        need(not used, 'cell_already_read')
        used = True
        return load_cell(cfg, paths, permits, tools, read_once, s0_writer=s0_writer)

    return read_cell
