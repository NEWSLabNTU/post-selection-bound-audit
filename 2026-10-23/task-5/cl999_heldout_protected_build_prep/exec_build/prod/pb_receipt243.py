"""CL999B supplement 02 items 6-8, on 243: the 243 half of the build receipt, read from existing outputs only.
usage: python -I -B pb_receipt243.py LIST_CSV OVERLAP20_OUT EXTRACTED_PATHS SCENE_SUMS IDENTITY_TXT COVERAGE_OUT OUTDIR
Writes OUTDIR/receipt243.json (digests and counts) and OUTDIR/list_recording_ids.json (sorted recording_id values of the
checked list; consumed only by the manifest check on 241). Both must not exist. Prints the receipt243 fields (digests
and integers only) and RECEIPT243 VERDICT: PASS; exit 2 on any missing or malformed input.
"""
import csv, hashlib, io, json, os, re, sys

lst, ov, ext, sums, ident, cov, out = sys.argv[1:8]


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def stop(m):
    print('RECEIPT243 STOP: ' + m); print('RECEIPT243 VERDICT: FAIL'); sys.exit(2)


for n in ('receipt243.json', 'list_recording_ids.json'):
    if os.path.lexists(os.path.join(out, n)):
        stop('output exists: ' + n)
rows = list(csv.DictReader(io.StringIO(open(lst, encoding='utf-8', newline='').read())))
ids = sorted({r['recording_id'] for r in rows})
if len(ids) != len(rows):
    stop('recording_id not unique in the list')
m = re.search(r'^OVERLAP20 entries (\d+); overlap (\d+);', open(ov, encoding='utf-8').read(), re.M)
if not m:
    stop('overlap20 line')
identity = open(ident, encoding='utf-8').read().strip()
if not re.fullmatch(r'[0-9a-f]{64}', identity):
    stop('identity digest')
rec = {'list_sha256': sha(lst), 'list_rows': len(rows),
       'overlap20_entries': int(m.group(1)), 'overlap20_overlap': int(m.group(2)),
       'extracted_paths_sha256': sha(ext), 'scene_sums_sha256': sha(sums),
       'coverage_identity_sha256': identity, 'coverage_receipt_sha256': sha(cov)}
with open(os.path.join(out, 'list_recording_ids.json'), 'x', encoding='utf-8') as f:
    json.dump(ids, f)
rec['list_recording_ids_sha256'] = sha(os.path.join(out, 'list_recording_ids.json'))
with open(os.path.join(out, 'receipt243.json'), 'x', encoding='utf-8') as f:
    json.dump(rec, f, indent=1, sort_keys=True)
for k in sorted(rec):
    print('%s %s' % (k, rec[k]))
print('RECEIPT243 VERDICT: PASS')
