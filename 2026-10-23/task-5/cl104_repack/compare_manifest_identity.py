#!/usr/bin/env python3
"""CL104r1: identity check of two sample_manifest.jsonl (for formal training v3, before it starts).

(root_id, h5_name, record_key) must be the same sequence, row by row.  artifact_sha256 is not compared; instead the
old -> new correspondence is printed, and within each root it must be unique (one old SHA, one new SHA).
Usage: compare_manifest_identity.py OLD_MANIFEST OLD_SHA256 NEW_MANIFEST NEW_SHA256.  Exit 0 only if it passed."""
import hashlib
import json
import sys

ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20


def load(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit('%s: SHA-256 differs from %s' % (path, want))
    rows = [json.loads(line) for line in data.decode('utf-8').splitlines()]
    for n, row in enumerate(rows, 1):
        if set(row) != set(ROW_KEYS):
            raise SystemExit('%s line %d: fields %s' % (path, n, sorted(row)))
    return rows


def main(argv=None):
    old_path, old_sha, new_path, new_sha = argv if argv is not None else sys.argv[1:]
    old, new = load(old_path, old_sha), load(new_path, new_sha)
    ident = lambda r: (r['root_id'], r['h5_name'], r['record_key'])  # noqa: E731
    mismatched, first = 0, []
    for i in range(min(len(old), len(new))):
        if ident(old[i]) != ident(new[i]):
            mismatched += 1
            if len(first) < MAX_LISTED:
                first.append(i)
    pairs = {}
    for o, n in zip(old, new):
        pairs.setdefault(o['root_id'], set()).add((o['artifact_sha256'], n['artifact_sha256']))
    not_unique = sorted(root for root, s in pairs.items() if len(s) != 1)
    passed = len(old) == len(new) and not mismatched and not not_unique
    print(json.dumps({'kind': 'identity', 'old_rows': len(old), 'new_rows': len(new), 'mismatched_rows': mismatched,
                      'first_mismatches': first, 'roots_not_unique': not_unique,
                      'mapping': {root: sorted(s) for root, s in pairs.items()}, 'passed': passed}, sort_keys=True))
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())
