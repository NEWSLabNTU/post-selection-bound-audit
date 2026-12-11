"""Read every locator of RESULT_SOURCES.csv from its source file and print the value; check sha, unique match, one current per key.
usage: python3 verify_rows.py T5_ROOT CSV"""
import csv, hashlib, json, os, re, sys, collections
T5, C = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(C, encoding='utf-8', newline='')))
bad = 0; cur = collections.Counter()
for r in rows:
    path = os.path.join(T5, *r['source_path'][3:].split('\\'))
    ok_sha = hashlib.sha256(open(path, 'rb').read()).hexdigest() == r['source_sha256']
    k, loc = r['locator_kind'], r['locator']
    if k == 'text_line_regex':
        m = re.match(r'line=(\d+); regex=(.*)$', loc); ln, rx = int(m.group(1)), m.group(2)
        line = open(path, encoding='utf-8').read().split('\n')[ln - 1]
        found = re.findall(rx, line); val = found[0] if len(found) == 1 else 'MATCHES=%d' % len(found)
        if len(found) != 1: bad += 1
    else:
        obj = json.load(open(path, encoding='utf-8'))
        for part in loc.split('.'):
            obj = obj[int(part)] if isinstance(obj, list) else obj[part]
        val = obj
    if not ok_sha: bad += 1
    if r['status'] == 'current': cur[(r['quantity_plain_en'], r['model'], r['dataset'], r['split'], r['seed'])] += 1
    print(r['row_id'], r['status'], r['seed'], r['quantity_symbol'], '=>', val, '' if ok_sha else 'SHA_MISMATCH')
dup = [k for k, n in cur.items() if n > 1]
print('ROWS', len(rows), 'BAD', bad, 'DUP_CURRENT', len(dup), dup[:3])
