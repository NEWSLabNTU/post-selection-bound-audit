"""Print the JSON values of the phase B console (access lines, CUT_TIE rows, BUILD_DONE, receipt fields) as plain
key=value lines, so that claims can bind them without quotes.  usage: python -I -B plain_summary.py CONSOLE"""
import json, sys
text = open(sys.argv[1], encoding='utf-8').read()
lines = text.splitlines()
for l in lines:
    if l.startswith('{"access_accounting"'):
        r = json.loads(l)
        print('ACCESS', ' '.join('%s=%s' % (k, r[k]) for k in sorted(r) if k not in ('purpose', 'file_set')))
    elif l.startswith('CUT_TIE {'):
        r = json.loads(l[8:])
        for row in r['rows']:
            print('CUT_TIE key=%s' % r['key'], ' '.join('%s=%s' % (k, row[k]) for k in sorted(row)))
    elif l.startswith('BUILD_DONE '):
        r = json.loads(l[11:])
        print('BUILD_DONE', ' '.join('%s=%s' % (k, r[k]) for k in sorted(r)))
i = text.index('== outputs\n')
start = text.index('\n{', i) + 1
receipt, _ = json.JSONDecoder().raw_decode(text[start:])
print('RECEIPT', ' '.join('%s=%s' % (k, receipt[k]) for k in ('future_fields_stored', 'records', 'deserialized_scenes', 'scan_deserialized_scenes', 'pid', 'started', 'ended')))
print('RECEIPT argsort_calls_by_line', ' '.join('%s=%s' % kv for kv in sorted(receipt['argsort_calls_by_line'].items())))
print('RECEIPT imported_sources=%d' % len(receipt['imported_sources']))
print('RECEIPT files', ' '.join('%s:bytes=%d' % (k, v['bytes']) for k, v in sorted(receipt['files'].items())))
