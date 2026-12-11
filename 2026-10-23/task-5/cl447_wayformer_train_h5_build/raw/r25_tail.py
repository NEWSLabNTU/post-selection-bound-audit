import json, datetime
tz = datetime.timezone(datetime.timedelta(hours=8))
for a in (1, 2):
    d = json.load(open('evidence/r25/runtime/train-s02-batch-0011/attempt-%d/BATCH_RECEIPT.json' % a))
    r = d['runs']['WRITE']
    f = lambda ns: datetime.datetime.fromtimestamp(ns / 1e9, tz).isoformat(timespec='milliseconds')
    print('attempt', a, 'rc', r['returncode'], 'started', f(r['started_unix_ns']), 'ended', f(r['ended_unix_ns']), 'lines', r['line_count'])
    for l in r['lines_tail']:
        print('   ', f(l['t_ns']) if 't_ns' in l else '-', json.dumps(l))
    print('    stderr', r['stderr_tail'][-200:])
