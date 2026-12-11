#!/usr/bin/env python3
"""CL v0.94 sample identity manifest (membership) and per-epoch exposure (consumption): two separate layers (1357 line 24).

Identity = root_id + artifact_sha256 + h5 file name + record key.  The record key is data_loaded_keys[idx]
(base_dataset.py lines 108 and 503), which is the H5 group name written at line 138.  Line 98 merges roots with
dict.update, so two roots sharing a key would silently collapse: membership is therefore checked root by root."""
import collections
import hashlib
import json
import math
import os
import posixpath  # rev11: the mapped paths are the target host's POSIX paths

ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
ACCEPTED_ROOT_STATES = ('COMMITTED', 'ACCEPTED')  # a CLOSED_RESIDUAL root is not training input (server plan section 0)


class ManifestError(RuntimeError):
    pass


def canonical_row(row):
    return json.dumps({k: row[k] for k in ROW_KEYS}, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def manifest_bytes(rows):
    """Fixed serialization: one canonical JSON object per line, UTF-8, LF, in dataset index order."""
    return ''.join(canonical_row(r) + '\n' for r in rows).encode('utf-8')


def manifest_sha256(rows):
    return hashlib.sha256(manifest_bytes(rows)).hexdigest()


def build_manifest(dataset, roots):
    """Read identities from the dataset as built; a sample whose H5 file is in no bound root is an error."""
    by_dir = {os.path.normcase(os.path.normpath(r['h5_dir'])): r for r in roots}
    rows = []
    for key in dataset.data_loaded_keys:
        h5_path = dataset.data_loaded[key]['h5_path']
        root = by_dir.get(os.path.normcase(os.path.normpath(os.path.dirname(h5_path))))
        if root is None:
            raise ManifestError('sample %s comes from %s, which is not a bound root' % (key, h5_path))
        rows.append({'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'],
                     'h5_name': os.path.basename(h5_path), 'record_key': key})
    return rows


def map_h5_paths(dataset, roots, mapping):
    """rev11, RULINGS_2026-11-10_0100 point 1: after the dataset is built, swap the h5_path prefix in memory; file_list.pkl stays as it is.
    None (243) does nothing at all and returns None.  Otherwise returns a record whose problems refuse the run: every sample mapped from the
    old prefix, each root mapped exactly |H| times, every mapped path equal to its bound h5_dir/0.h5, and no path left on the old prefix."""
    if mapping is None:
        return None
    old, new = mapping['from_prefix'], mapping['to_prefix']
    targets = {posixpath.join(r['h5_dir'], '0.h5'): r['root_id'] for r in roots}
    mapped = collections.Counter()
    problems = []
    for key in dataset.data_loaded_keys:
        info = dataset.data_loaded[key]
        path = info['h5_path']
        if path.startswith(old + '/'):
            path = new + path[len(old):]
            info['h5_path'] = path
            root_id = targets.get(path)
            if root_id is None:
                problems.append('sample %s maps to %s, not the h5_dir/0.h5 of any bound root' % (key, path))
            else:
                mapped[root_id] += 1
        else:
            problems.append('sample %s opens %s, not under the old prefix %s' % (key, path, old))
        if len(problems) > 20:
            break
    for root in roots:
        if mapped[root['root_id']] != root['h_count']:
            problems.append('%s: %d samples mapped, |H| is %d' % (root['root_id'], mapped[root['root_id']], root['h_count']))
    left = sum(1 for key in dataset.data_loaded_keys if dataset.data_loaded[key]['h5_path'].startswith(old))
    if left:
        problems.append('%d paths still start with the old prefix %s' % (left, old))
    return {'from_prefix': old, 'to_prefix': new, 'mapped_per_root': dict(sorted(mapped.items())), 'old_prefix_left': left, 'problems': problems}


def check_read_binding(dataset, roots, frozen_roots, sha256_file):
    """The opened file, the artifact identity, the acceptance basis and the SHA, tied together (23:14 point 5; section 4.6).

    The inputs are the frozen record's root list and SHAs.  A matching path string or a well-formed SHA string proves nothing
    alone, so the actual bytes are hashed.  Only the layout CL92 read is taken: one h5 file and one file_list.pkl per root.
    Returns problems.  `file_list.pkl` content and h5_path on the server are first read for real by test T3."""
    problems = []
    by_id = {r.get('root_id'): r for r in frozen_roots}
    used = collections.defaultdict(set)
    bound = {os.path.normcase(os.path.normpath(r['h5_dir'])): r for r in roots}
    for key in dataset.data_loaded_keys:
        path = dataset.data_loaded[key]['h5_path']
        root = bound.get(os.path.normcase(os.path.normpath(os.path.dirname(path))))
        if root is None:
            problems.append('sample %s opens %s, in no bound root' % (key, path))
            continue
        used[root['root_id']].add(path)
    for root in roots:
        root_id = root['root_id']
        frozen = by_id.get(root_id)
        if frozen is None:
            problems.append('%s: not in the frozen root record' % root_id)
            continue
        if frozen.get('artifact_sha256') != root['artifact_sha256']:
            problems.append('%s: artifact identity differs between the config and the frozen record' % root_id)
        acceptance = frozen.get('acceptance') or {}
        if acceptance.get('state') not in ACCEPTED_ROOT_STATES:
            problems.append('%s: acceptance state %r is not usable: settled billing is not acceptance' % (root_id, acceptance.get('state')))
        basis = acceptance.get('basis') or {}
        if not basis.get('path') or not os.path.exists(basis['path']) or sha256_file(basis['path']) != basis.get('sha256'):
            problems.append('%s: acceptance basis does not match its bound SHA' % root_id)
        expected = os.path.join(root['h5_dir'], str(frozen.get('h5_name')))
        opened = used.get(root_id, set())
        if {os.path.normcase(os.path.normpath(p)) for p in opened} != {os.path.normcase(os.path.normpath(expected))}:
            problems.append('%s: opened files %s, frozen record names only %s' % (root_id, sorted(opened), expected))
        if not os.path.exists(expected):
            problems.append('%s: %s does not exist' % (root_id, expected))
        elif sha256_file(expected) != frozen.get('artifact_sha256'):
            problems.append('%s: bytes of %s differ from the frozen SHA' % (root_id, expected))
        listing = os.path.join(root['h5_dir'], 'file_list.pkl')
        if not os.path.exists(listing) or sha256_file(listing) != frozen.get('file_list_sha256'):
            problems.append('%s: file_list.pkl differs from the frozen SHA' % root_id)
    return problems


def parse_manifest(data):
    rows = []
    for line in data.decode('utf-8').splitlines():
        row = json.loads(line)
        if set(row) != set(ROW_KEYS):
            raise ManifestError('manifest row has fields %s' % sorted(row))
        rows.append(row)
    return rows


def check_membership(rows, frozen_rows, roots):
    """No missing, extra or repeated sample, per root and globally, and count = sum(|H|) (1403 line 24)."""
    problems = []
    expected_total = sum(r['h_count'] for r in roots)
    declared = {r['root_id']: r['h_count'] for r in roots}
    actual_by_root = collections.defaultdict(collections.Counter)
    frozen_by_root = collections.defaultdict(collections.Counter)
    for row in rows:
        actual_by_root[row['root_id']][canonical_row(row)] += 1
    for row in frozen_rows:
        frozen_by_root[row['root_id']][canonical_row(row)] += 1
    for root_id in sorted(set(actual_by_root) | set(frozen_by_root) | set(declared)):
        actual, frozen = actual_by_root[root_id], frozen_by_root[root_id]
        missing = list((frozen - actual).elements())
        extra = list((actual - frozen).elements())
        repeated = [k for k, n in actual.items() if n > 1]
        if missing:
            problems.append('%s: %d missing, first %s' % (root_id, len(missing), missing[0]))
        if extra:
            problems.append('%s: %d extra, first %s' % (root_id, len(extra), extra[0]))
        if repeated:
            problems.append('%s: %d repeated, first %s' % (root_id, len(repeated), repeated[0]))
        count = sum(actual.values())
        if root_id not in declared:
            problems.append('%s: root is not bound' % root_id)
        elif count != declared[root_id]:
            problems.append('%s: count %d != |H| %d' % (root_id, count, declared[root_id]))
    if len(rows) != expected_total:
        problems.append('global count %d != sum |H| %d' % (len(rows), expected_total))
    if len(frozen_rows) != expected_total:
        problems.append('frozen manifest has %d rows, sum |H| is %d' % (len(frozen_rows), expected_total))
    return problems


class IdentityTrackingDataset:
    """Carry the dataset index through the loader without touching the record (no agent or slot change, 1357 line 19)."""

    def __init__(self, dataset):
        self.dataset = dataset

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self, idx):
        return idx, self.dataset[idx]

    def collate(self, items):
        batch = self.dataset.collate_fn([record for _idx, record in items])
        batch['cl89_sample_indices'] = [int(idx) for idx, _record in items]
        return batch


class ExposureRecorder:
    """One line per training step, written when the step starts: prefetched batches never reach this (note line 28)."""

    def __init__(self, directory, rank, files):
        self.path = os.path.join(directory, 'exposure_rank%d.jsonl' % rank)
        self.rank = rank
        self.files = files

    def record(self, epoch, batch_idx, global_step, indices):
        self.files.append_row(self.path, {'epoch': epoch, 'batch_idx': batch_idx, 'global_step': global_step,
                                          'rank': self.rank, 'indices': list(indices)})


def read_exposure(paths):
    rows = []
    for path in paths:
        with open(path, encoding='utf-8') as handle:
            rows.extend(json.loads(line) for line in handle)
    return rows


def aggregate_exposure(rows):
    """Use counts per rank and globally for each epoch, plus each rank's actual sequence."""
    per_rank = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    glob = collections.defaultdict(collections.Counter)
    sequences = collections.defaultdict(lambda: collections.defaultdict(list))
    for row in sorted(rows, key=lambda r: (r['epoch'], r['rank'], r['batch_idx'])):
        for idx in row['indices']:
            per_rank[row['rank']][row['epoch']][idx] += 1
            glob[row['epoch']][idx] += 1
        sequences[row['rank']][row['epoch']].extend(row['indices'])
    return {'per_rank': {r: {e: dict(c) for e, c in v.items()} for r, v in per_rank.items()},
            'global': {e: dict(c) for e, c in glob.items()},
            'sequences': {r: dict(v) for r, v in sequences.items()}}


def expected_rank_sequences(order, num_replicas, sampler_drop_last, batch_size, loader_drop_last):
    """The index sequence each rank must consume: DistributedSampler padding, then the loader's drop_last."""
    n = len(order)
    if sampler_drop_last:
        total = (n // num_replicas) * num_replicas
        padded = list(order[:total])
    else:
        total = int(math.ceil(n / num_replicas)) * num_replicas
        padded = list(order)
        while len(padded) < total:
            padded.extend(order[:total - len(padded)])
    out = []
    for rank in range(num_replicas):
        seq = padded[rank:total:num_replicas]
        if loader_drop_last:
            seq = seq[:(len(seq) // batch_size) * batch_size]
        out.append(seq)
    return out


def distributed_order(n, seed, epoch, shuffle, torch):
    """Replay torch DistributedSampler's permutation (checked against the real class in tests; server version pending)."""
    if not shuffle:
        return list(range(n))
    generator = torch.Generator()
    generator.manual_seed(seed + epoch)
    return torch.randperm(n, generator=generator).tolist()


def reconcile_exposure(sequence_by_rank, rule, n):
    """Compare one epoch's actual consumption with the frozen sampler rule, sample by sample (1403 line 25).

    rule: sampler = sequential | random | distributed; batch_size; loader_drop_last; num_replicas; sampler_drop_last;
    order = the epoch's index order where it is known.  A random sampler without a recorded order can only be checked
    by counts, which the result says."""
    problems = []
    kind = rule['sampler']
    batch_size, drop = rule['batch_size'], rule['loader_drop_last']
    replicas = rule.get('num_replicas', 1)
    order = rule.get('order')
    if kind == 'sequential':
        order = list(range(n))
    if kind == 'distributed' and order is None:
        return {'level': 'none', 'problems': ['distributed rule needs the epoch order']}
    if order is not None:
        expected = expected_rank_sequences(order, replicas, rule.get('sampler_drop_last', False), batch_size, drop)
        for rank in range(replicas):
            actual, want = sequence_by_rank.get(rank, []), expected[rank]
            if actual != want:
                pos = next((i for i, (a, b) in enumerate(zip(actual, want)) if a != b), min(len(actual), len(want)))
                problems.append('rank %d differs at position %d: actual %s, rule %s (lengths %d, %d)' % (
                    rank, pos, actual[pos:pos + 1], want[pos:pos + 1], len(actual), len(want)))
        want_counts = collections.Counter(i for seq in expected for i in seq)
        have_counts = collections.Counter(i for seq in sequence_by_rank.values() for i in seq)
        for idx in sorted(set(want_counts) | set(have_counts)):
            if want_counts[idx] != have_counts[idx]:
                problems.append('sample %d: used %d times, rule says %d' % (idx, have_counts[idx], want_counts[idx]))
                break
        return {'level': 'sequence', 'problems': problems}
    consumed = collections.Counter(i for seq in sequence_by_rank.values() for i in seq)
    total = (n // batch_size) * batch_size if drop else n
    if sum(consumed.values()) != total:
        problems.append('consumed %d samples, rule says %d' % (sum(consumed.values()), total))
    for idx, count in consumed.items():
        if count != 1 or not 0 <= idx < n:
            problems.append('sample %d: used %d times, rule says at most once' % (idx, count))
            break
    return {'level': 'count_only', 'problems': problems}


def describe_sampler(loader):
    """What the loader really uses; Lightning may have replaced the sampler, so this is read after setup."""
    sampler = getattr(loader, 'sampler', None)
    batch_sampler = getattr(loader, 'batch_sampler', None)
    return {'loader_class': type(loader).__name__,
            'sampler_class': '%s.%s' % (type(sampler).__module__, type(sampler).__name__),
            'batch_sampler_class': '%s.%s' % (type(batch_sampler).__module__, type(batch_sampler).__name__),
            'sampler_shuffle': getattr(sampler, 'shuffle', None),
            'sampler_drop_last': getattr(sampler, 'drop_last', None),
            'sampler_num_replicas': getattr(sampler, 'num_replicas', None),
            'sampler_seed': getattr(sampler, 'seed', None),
            'loader_drop_last': getattr(loader, 'drop_last', None),
            'batch_size': getattr(loader, 'batch_size', None),
            'num_workers': getattr(loader, 'num_workers', None),
            'persistent_workers': getattr(loader, 'persistent_workers', None),
            'has_generator': getattr(loader, 'generator', None) is not None,
            'has_set_epoch': callable(getattr(sampler, 'set_epoch', None))}
