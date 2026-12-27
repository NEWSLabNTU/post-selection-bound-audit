"""Compare a walk with flags (entry r3) against a reference walk on the same invented data (research 11, 2026-12-23).

Version r2: run compare_good01 failed P6 on my own rule, not on the walk.  r1 applied the export's vector rule (no
list longer than three, main.disclosure) also to joint.json, which is the restricted joint kept beside the private
files, not the export, and which carries the registered projection tables (lists of 45, 61 and 4 items, equal to the
reference walk).  r2 keeps the vector rule for restricted_summary.json and, for joint.json, checks that neither flag
name occurs and that no list has one entry per window; each has its own injected negative.  No other change.
Plan ACCEPTANCE_PLAN_ACTED_FLAGS_20261223.md rows P4, P6, P7, P8.  Strict: every difference is listed; nothing is
excused here.
usage: compare_r6q.py <reference out folder> <new out folder> <good|fault>
  good : new rows carry bool N6_abstain and S_eligible in both views; fault: both are None everywhere.
  In both modes: rows without the two fields, components.npz, seed.json except its 'rows' digest, joint.json except
  'receipts', and restricted_summary.json bytes must equal the reference; joint.json and restricted_summary.json of
  the new walk must not carry the fields or any per-window list (P6, with an injected negative).
"""
import json
import sys
from pathlib import Path

import numpy as np

SEEDS = ('20261006', '20261007', '20261008')
VIEWS = ('F0-29', 'F0-36-weight6')
FIELDS = ('N6_abstain', 'S_eligible')
OK = []


def say(ok, text):
    OK.append(bool(ok))
    print('%s %s' % ('OK  ' if ok else 'FAIL', text))


def rows(folder, s):
    with (folder / s / 'actions.jsonl').open('rb') as f:
        out = [json.loads(line) for line in f]
    assert all(str(r['id']).startswith('fixture') for r in out), 'not invented data'
    return out


def strip(r):
    q = dict(r)
    for v in VIEWS:
        q[v] = {k: x for k, x in r[v].items() if k not in FIELDS}
    return q


def diff_keys(a, b):
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


def exported_clean(doc_bytes):
    """P6: no flag field and no list longer than three anywhere (the disclosure's own vector rule)."""
    if any(f.encode() in doc_bytes for f in FIELDS):
        return False

    def walk(x):
        if isinstance(x, dict):
            return all(walk(v) for v in x.values())
        if isinstance(x, list):
            return len(x) <= 3 and all(walk(v) for v in x)
        return True
    return walk(json.loads(doc_bytes))


def joint_clean(doc_bytes, n_windows):
    """P6 for the restricted joint: no flag field and no list with one entry per window."""
    if any(f.encode() in doc_bytes for f in FIELDS):
        return False

    def walk(x):
        if isinstance(x, dict):
            return all(walk(v) for v in x.values())
        if isinstance(x, list):
            return len(x) != n_windows and all(walk(v) for v in x)
        return True
    return walk(json.loads(doc_bytes))


def main():
    ref, new, mode = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    assert mode in ('good', 'fault')
    for s in SEEDS:
        a, b = rows(ref, s), rows(new, s)
        say(len(a) == len(b) and [r['id'] for r in a] == [r['id'] for r in b], '%s same windows in the same order (%d)' % (s, len(b)))
        bad = [i for i, (x, y) in enumerate(zip(a, b)) if strip(y) != x]
        say(not bad, '%s rows equal the reference once the two fields are removed (differing rows: %s)' % (s, bad[:5]))
        if mode == 'good':
            ok = all(type(r[v][f]) is bool for r in b for v in VIEWS for f in FIELDS)
            say(ok, '%s both fields written as true/false in both views for every window' % s)
        else:
            ok = all(r[v].get(f, 'absent') is None for r in b for v in VIEWS for f in FIELDS)
            say(ok, '%s fault mode: both fields None (missing) in every window' % s)
        with np.load(ref / s / 'components.npz', allow_pickle=False) as za, np.load(new / s / 'components.npz', allow_pickle=False) as zb:
            same = set(za.files) == set(zb.files) and all(np.array_equal(za[k], zb[k], equal_nan=True) for k in za.files)
        say(same, '%s components.npz arrays equal' % s)
        ma, mb = (json.loads((f / s / 'seed.json').read_bytes()) for f in (ref, new))
        d = [k for k in diff_keys(ma, mb) if k != 'rows']
        say(not d, '%s seed.json equal except the rows digest (differing keys: %s)' % (s, d))
    ja, jb = (json.loads((f / 'joint.json').read_bytes()) for f in (ref, new))
    d = [k for k in diff_keys(ja, jb) if k != 'receipts']
    say(not d, 'joint.json equal except receipts (differing keys: %s)' % d)
    ra, rb = ((f / 'restricted_summary.json').read_bytes() for f in (ref, new))
    say(ra == rb, 'restricted_summary.json bytes equal')
    jbytes = (new / 'joint.json').read_bytes()
    n = len(rows(new, SEEDS[0]))
    say(exported_clean(rb), 'P6 restricted_summary.json (the export) carries neither field and no list longer than three')
    say(joint_clean(jbytes, n), 'P6 joint.json carries neither field and no list with one entry per window (%d)' % n)
    doc = json.loads(rb)
    doc['injected'] = {'N6_abstain': [True, False, True, False]}
    say(not exported_clean(json.dumps(doc).encode()), 'P6 negative: an export carrying the flags is caught by the same check')
    doc = json.loads(jbytes)
    doc['injected'] = [True] * n
    say(not joint_clean(json.dumps(doc).encode(), n), 'P6 negative: a per-window list in joint.json is caught by the same check')
    print('RESULT:', 'PASS' if all(OK) else 'FAIL', '(%s mode, %d checks)' % (mode, len(OK)))
    return 0 if all(OK) else 1


if __name__ == '__main__':
    sys.exit(main())
