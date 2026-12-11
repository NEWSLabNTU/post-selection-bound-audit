"""CL999B helper for the 243 job: row counts and the single-field must-fail fixtures of the rehearsal controls.
usage: pb_neg_fixtures.py rowcount ROWS_JSON          prints len(rows)
       pb_neg_fixtures.py shards LIST_CSV OUT_CSV      copy of the list with db_shards of the first data row + 1
       pb_neg_fixtures.py rowsminus1 ROWS_JSON OUT     copy of the conversion list without its first row
Outputs must not exist. Prints nothing else. Exit 0 on success, 3 otherwise.
"""
import csv, io, json, sys

try:
    mode = sys.argv[1]
    if mode == 'rowcount':
        print(len(json.load(open(sys.argv[2], encoding='utf-8'))['rows']))
    elif mode == 'shards':
        r = list(csv.reader(io.StringIO(open(sys.argv[2], encoding='utf-8').read())))
        i = r[0].index('db_shards')
        r[1][i] = str(int(r[1][i]) + 1)
        with open(sys.argv[3], 'x', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(r)
    elif mode == 'rowsminus1':
        o = json.load(open(sys.argv[2], encoding='utf-8'))
        o['rows'] = o['rows'][1:]
        with open(sys.argv[3], 'x', encoding='utf-8') as f:
            json.dump(o, f)
    else:
        sys.exit(3)
except Exception as e:
    print('pb_neg_fixtures error %s' % type(e).__name__, file=sys.stderr)
    sys.exit(3)
