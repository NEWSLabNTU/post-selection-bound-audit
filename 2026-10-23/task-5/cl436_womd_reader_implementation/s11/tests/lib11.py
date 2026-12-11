"""CL436 supplement 11: shared functions of the runners and checkers. No reader import."""
import bisect
import json
import math
import os

import tlib as L

GIB = 1 << 30


def select(rows, limit=None):
    """The scenes of a run: all, or `limit` of them evenly spaced in stored order (the small pre-run)."""
    if not limit or limit >= len(rows):
        return list(rows)
    step = len(rows) // limit
    return [rows[i * step] for i in range(limit)]


def roster(ledger_dir):
    """Per scene in stored order, from a ledger's INDEX and ACTION_IDENTITIES alone (label-free):
    [L, occupied slots, actions, characters of the ID, of the slot IDs, of the candidate IDs]."""
    index = L.jload(os.path.join(ledger_dir, 'INDEX.json'))
    ident = {}
    with open(os.path.join(ledger_dir, 'ACTION_IDENTITIES.jsonl'), encoding='utf-8') as f:
        for line in f:
            if line.strip():
                x = json.loads(line)
                ident[x['scenario_id']] = x
    if len(ident) != len(index):
        raise ValueError('index and identities differ in length')
    out = []
    for r in sorted(index, key=lambda r: r['superset_index']):
        x = ident[r['scenario_id']]
        n, cands = len(x['order_slots']), len(x['candidate_ids'])
        if x['superset_index'] != r['superset_index'] or len(x['action_ids']) != 1 + n + n * cands or \
                int(r['actions']) != len(x['action_ids']) + n:
            raise ValueError('action counts do not reconcile')
        out.append([cands, n, int(r['actions']), len(r['scenario_id']),
                    sum(len(s) for s in x['slot_ids'] if s is not None), sum(len(s) for s in x['candidate_ids'])])
    return out


FIELDS = ('L', 'occupied slots', 'actions', 'ID characters', 'slot-ID characters', 'candidate-ID characters')


def scale_issues(have, need):
    """`have` must be no smaller than `need`: scenes, and scene by scene L, slots and actions; ID characters in total."""
    issues = []
    if len(have) < len(need):
        return ['scenes %d < %d' % (len(have), len(need))]
    for j in range(3):
        bad = [i for i, (a, b) in enumerate(zip(have, need)) if a[j] < b[j]]
        if bad:
            issues.append('%s: %d scenes smaller, first at position %d' % (FIELDS[j], len(bad), bad[0]))
    for j in range(3, 6):
        a, b = sum(r[j] for r in have), sum(r[j] for r in need)
        if a < b:
            issues.append('%s: total %d < %d' % (FIELDS[j], a, b))
    return issues


def partial_tree(run):
    """Every file name; bytes only for S1 files, seed and joint manifests and the census."""
    out = {}
    for d, _, files in os.walk(run):
        for name in files:
            p = os.path.join(d, name)
            rel = os.path.relpath(p, run).replace(os.sep, '/')
            keep = L.is_s1(rel) or rel.endswith('/CENSUS.jsonl') or \
                (rel.endswith('/SHA256SUMS.txt') and not rel.startswith('pair/'))
            data = b''
            if keep:
                with open(p, 'rb') as f:
                    data = f.read()
            out[rel] = data
    return out


def census_ids(tree):
    return {json.loads(x)['scenario_id'] for rel, data in tree.items() if rel.endswith('/CENSUS.jsonl')
            for x in data.decode('utf-8').splitlines() if x.strip()}


def manifests_streamed(run):
    n, issues = 0, []
    for d, _, files in os.walk(run):
        if 'SHA256SUMS.txt' not in files:
            continue
        rel = os.path.relpath(d, run).replace(os.sep, '/')
        base = d if rel.startswith('pair/') else run
        with open(os.path.join(d, 'SHA256SUMS.txt'), 'rb') as f:
            lines = L.manifest_lines(f.read())
        for h, name in lines:
            n += 1
            p = os.path.join(base, name.strip())
            if not os.path.isfile(p) or L.sha_file(p) != h:
                issues.append('%s: %s' % (rel, name.strip()))
    st = L.jload(os.path.join(run, 'run', 'STATUS.json'))['seeds']
    for s, e in st.items():
        if e.get('products_sha256'):
            n += 1
            if L.sha_file(os.path.join(run, 'seed', s, 'SHA256SUMS.txt')) != e['products_sha256']:
                issues.append('status record: seed %s' % s)
    return n, issues


def phases(marks, times, rss):
    """Per begin/end pair: seconds and peak resident bytes. The peak is exact when the process's high-water mark rose
    inside the phase; otherwise it lies between the largest value seen (20 ms sampling) and that mark."""
    out, begun = {}, {}
    for m in marks:
        if m['event'] == 'begin':
            begun[m['name']] = m
        elif m['event'] == 'end':
            b = begun.pop(m['name'])
            inner = rss[bisect.bisect_left(times, b['t']):bisect.bisect_right(times, m['t'])]
            low = max([b['rss'], m['rss']] + ([int(max(inner))] if len(inner) else []))
            exact = m['hwm'] > b['hwm']
            out[m['name']] = {'seconds': m['t'] - b['t'], 'rss_begin': b['rss'], 'rss_end': m['rss'],
                              'peak_lower': m['hwm'] if exact else low, 'peak_upper': m['hwm'], 'exact': exact,
                              'samples': len(inner)}
    if begun:
        raise ValueError('phase without an end: %s' % sorted(begun))
    return out


def budget(seed_peaks, joint_peak, provider_peak, release_bytes):
    """Fixed before any run. The seed process also holds the real provider and the release in a real read; the joint
    holds neither. A quarter on top, rounded up to whole GiB."""
    seed = max(seed_peaks) + provider_peak + release_bytes
    base = max(seed, joint_peak)
    return {'seed_peak_max': max(seed_peaks), 'provider_peak': provider_peak, 'release_bytes': release_bytes,
            'seed_with_provider_and_release': seed, 'joint_peak': joint_peak, 'factor': 1.25,
            'ram_bytes': int(math.ceil(base * 1.25 / GIB)) * GIB}
