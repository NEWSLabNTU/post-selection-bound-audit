"""CL1014 P4 comparison: per-field digests of REFERENCE records against CANDIDATE records, joined on scenario_id.
REFERENCE / CANDIDATE: a 142 select32 console (lines 'REC {...}') or a builder record_digests.jsonl
(rows {record_key, digests}).  Prints every compared field; exit 0 when all equal, 3 otherwise.
usage: python -I -B compare_digests.py REFERENCE CANDIDATE [--limit-to-reference]"""
import json, sys


def load(path):
    out = {}
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.strip()
        if line.startswith('REC '):
            r = json.loads(line[4:]); out[r['scenario_id']] = r['digests']
        elif line.startswith('{') and '"record_key"' in line:
            r = json.loads(line); out[r['record_key']] = r['digests']
    return out


def main(ref_path, cand_path):
    ref, cand = load(ref_path), load(cand_path)
    keys = sorted(ref)
    missing = [k for k in keys if k not in cand]
    compared = equal = 0
    diffs = []
    for k in keys:
        if k in missing:
            continue
        for field in sorted(ref[k]):
            compared += 1
            if cand[k].get(field) == ref[k][field]:
                equal += 1
            else:
                diffs.append((k, field))
    print('P4 reference_records=%d candidate_records=%d missing_in_candidate=%d fields_compared=%d equal=%d differing=%d (expected: missing 0, differing 0)'
          % (len(ref), len(cand), len(missing), compared, equal, len(diffs)))
    for k in missing[:10]:
        print('P4_MISSING', k)
    for k, f in diffs[:40]:
        print('P4_DIFF', k, f)
    if missing or diffs or not keys:
        print('REFUSED P4'); sys.exit(3)
    print('P4_PASS')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
