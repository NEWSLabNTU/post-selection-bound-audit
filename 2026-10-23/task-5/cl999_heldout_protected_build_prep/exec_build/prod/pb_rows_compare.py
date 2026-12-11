"""CL999B rehearsal controls (dev data only): compare the copies' outputs with the original dev products.
usage:
  pb_rows_compare.py taskb   ORIGINAL_DEV_ANCHORS_CSV COPY_DEV_ANCHORS_CSV
      original rows restricted to the copy's recording_ids, in original order, must equal the copy's rows field by
      field (all columns of both headers; headers must be equal)
  pb_rows_compare.py cbound  REFERENCE_ROWS_JSON COPY_ROWS_JSON
      the 'rows' arrays must be equal element by element, in order
  pb_rows_compare.py members REFERENCE_MEMBERS_TXT COPY_MEMBERS_TXT
      the sets of member paths (second field of '<k> <path>' lines) must be equal
  pb_rows_compare.py manifest REFERENCE_RECORDINGS_JSON COPY_RECORDINGS_JSON
      the two {recording: [members]} objects must be equal
Prints counts and the verdict only, never a value. Exit 0 = SAME, 1 = DIFFERENT, 3 = usage or input error.
"""
import csv, io, json, sys


def out(label, ok, **counts):
    print('%s %s; %s' % (label, 'SAME' if ok else 'DIFFERENT', ', '.join('%s %s' % kv for kv in sorted(counts.items()))))
    sys.exit(0 if ok else 1)


try:
    mode, a, b = sys.argv[1:4]
except ValueError:
    print('usage error'); sys.exit(3)
if mode == 'taskb':
    ra = list(csv.DictReader(io.StringIO(open(a, encoding='utf-8-sig').read())))
    rb = list(csv.DictReader(io.StringIO(open(b, encoding='utf-8-sig').read())))
    ha = open(a, encoding='utf-8-sig').readline()
    hb = open(b, encoding='utf-8-sig').readline()
    recs = {r['recording_id'] for r in rb}
    sub = [r for r in ra if r['recording_id'] in recs]
    eq = sum(1 for x, y in zip(sub, rb) if x == y)
    out('TASKB rows', ha == hb and len(sub) == len(rb) and eq == len(rb), header_equal=ha == hb,
        original_rows_for_these_recordings=len(sub), copy_rows=len(rb), equal_in_order=eq, recordings=len(recs))
elif mode == 'cbound':
    ra = json.load(open(a, encoding='utf-8'))['rows']
    rb = json.load(open(b, encoding='utf-8'))['rows']
    eq = sum(1 for x, y in zip(ra, rb) if x == y)
    out('CBOUND rows', len(ra) == len(rb) and eq == len(ra), reference_rows=len(ra), copy_rows=len(rb), equal_in_order=eq)
elif mode == 'members':
    sa = {l.split(' ', 1)[1] for l in open(a, encoding='utf-8').read().splitlines() if l.strip()}
    sb = {l.split(' ', 1)[1] for l in open(b, encoding='utf-8').read().splitlines() if l.strip()}
    out('MEMBERS', sa == sb, reference=len(sa), copy=len(sb), only_reference=len(sa - sb), only_copy=len(sb - sa))
elif mode == 'manifest':
    ma = json.load(open(a, encoding='utf-8'))
    mb = json.load(open(b, encoding='utf-8'))
    out('MANIFEST', ma == mb, reference_recordings=len(ma), copy_recordings=len(mb),
        reference_members=sum(map(len, ma.values())), copy_members=sum(map(len, mb.values())))
else:
    print('usage error'); sys.exit(3)
