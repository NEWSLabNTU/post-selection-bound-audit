"""CL1014 P3 check: read back a builder output and refuse any field outside the 14-field allow-list, any record
whose stored digests differ from record_digests.jsonl, or a key set other than the window keys.
usage: python -I -B readback_check.py OUTPUT_DIR WINDOW_LIST   (exit 0 PASS, 3 REFUSED)"""
import json, sys
from pathlib import Path
import h5py
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fingerprint as fp


def main(out, wl):
    out = Path(out)
    keys = [json.loads(l)['window_id'] for l in Path(wl).read_bytes().splitlines() if l.strip()]
    catalog = {}
    for line in (out / 'record_digests.jsonl').read_bytes().splitlines():
        row = json.loads(line)
        catalog[row['record_key']] = row['digests']
    extra_fields = 0
    bad = []
    with h5py.File(out / '0.h5', 'r') as f:
        if set(f.keys()) != set(keys):
            bad.append('key set differs: stored %d, windows %d' % (len(f.keys()), len(keys)))
        for k in keys:
            if k not in f:
                continue
            g = f[k]
            names = set(g.keys())
            outside = sorted(names - set(fp.FIELDS))
            extra_fields += len(outside)
            if outside:
                bad.append('%s fields outside the allow-list: %s' % (k, outside))
            if names != set(fp.FIELDS):
                missing = sorted(set(fp.FIELDS) - names)
                if missing:
                    bad.append('%s missing fields: %s' % (k, missing))
                continue
            got = fp.group_digests(g)
            if got != catalog.get(k):
                diff = [x for x in fp.FIELDS if got[x] != (catalog.get(k) or {}).get(x)]
                bad.append('%s stored digests differ from the catalog in %s' % (k, diff))
    print('P3 records=%d fields_outside_allow_list=%d problems=%d (expected: problems 0, outside 0)' % (len(keys), extra_fields, len(bad)))
    for b in bad[:20]:
        print('P3_PROBLEM', b)
    if bad:
        print('REFUSED P3'); sys.exit(3)
    print('P3_PASS')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
