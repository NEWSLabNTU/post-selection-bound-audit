"""Summarise WOMD input build durations from executor build records.
Usage: python -B build_times.py <file> [<file> ...]
Prints sha256, START/END lines, number of per-shard elapsed_seconds values, their sum/median/max,
number of BUILT lines and summed bytes where present.
"""
import sys, re, hashlib, statistics, json

for path in sys.argv[1:]:
    raw = open(path, 'rb').read()
    text = raw.decode('utf-8', 'replace').replace('\r\n', '\n')
    print('==', path)
    print('sha256', hashlib.sha256(raw).hexdigest(), 'lines', text.count('\n'))
    for l in text.split('\n'):
        if l.startswith(('START_TAIPEI', 'END_TAIPEI', 'SSH_EXIT', 'workers', 'WORKERS')) or '"workers"' in l:
            print(' ', l.strip()[:160])
    el = [float(x) for x in re.findall(r'"elapsed_seconds":\s*([0-9.]+)', text)]
    if el:
        print('  elapsed_seconds n', len(el), 'sum_h', round(sum(el) / 3600, 3), 'median_s', round(statistics.median(el), 1), 'max_s', round(max(el), 1))
    built = re.findall(r'^BUILT (\{.*\})$', text, re.M)
    if built:
        recs = [json.loads(b) for b in built]
        print('  BUILT json lines', len(recs), 'reused', sum(1 for r in recs if r.get('reused')), 'bytes', sum(r.get('bytes', 0) for r in recs),
              'members', sum(r.get('physical_members', r.get('members', 0)) for r in recs))
    b2 = re.findall(r'^BUILT (\d{5}) (\d+) (\d+) ([0-9.]+)$', text, re.M)
    if b2:
        secs = [float(x[3]) for x in b2]
        print('  BUILT plain lines', len(b2), 'members', sum(int(x[1]) for x in b2), 'bytes', sum(int(x[2]) for x in b2),
              'last-field sum', round(sum(secs), 1), 'median', round(statistics.median(secs), 1), 'max', max(secs))
    m = re.findall(r'^(BEGIN|END|STARTED|FINISHED|started|finished)[ _=:].{0,120}$', text, re.M)
    if m:
        print('  markers', len(m))
