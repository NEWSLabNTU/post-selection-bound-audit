"""CL999B supplement 02 item 3, on the PC: how often the recording ids of a (development) list occur in given files.
usage: python -I -B count_ids_in_records.py LIST_CSV FILE...
Prints, per file, its byte count and the total number of occurrences of all list recording ids (raw bytes, so a file in
any encoding is searched as it is); then the grand total. Ids themselves are not printed.
"""
import csv, io, os, sys

ids = [r['recording_id'] for r in csv.DictReader(io.StringIO(open(sys.argv[1], encoding='utf-8', newline='').read()))]
total = 0
for p in sys.argv[2:]:
    b = open(p, 'rb').read()
    n = sum(b.count(i.encode('utf-8')) for i in ids)
    total += n
    print('%s: %d bytes, list recording id occurrences %d' % (p, len(b), n))
print('ids in list %d; total occurrences %d' % (len(ids), total))
