"""CL1014-03 Q2 row check: a scan-builder run must list exactly the expected keys (each with kind, exception type,
message and code location) and leave no cache: the target folder does not exist.
usage: python -B -s scan_check.py CONSOLE TARGET_DIR EXPECTED_KEYS_COMMA   (exit 0 PASS, 3 REFUSED)"""
import json, os, sys
console, target, expected = sys.argv[1], sys.argv[2], set(k for k in sys.argv[3].split(',') if k)
rows = [json.loads(l[7:]) for l in open(console, encoding='utf-8', errors='replace') if l.startswith('LISTED ')]
stopped = any(l.startswith('STOPPED ') for l in open(console, encoding='utf-8', errors='replace'))
listed = [r['key'] for r in rows]
incomplete = [r['key'] for r in rows if r['kind'] == 'raised' and not (r['type'] and r['message'] and r['native'])]
cache = os.path.exists(target)
print('SCAN_CHECK listed=%s expected=%s stopped_line=%s target_exists=%s incomplete_rows=%d'
      % (sorted(listed), sorted(expected), stopped, cache, len(incomplete)))
for r in rows:
    print('ROW', json.dumps(r, sort_keys=True))
bad = []
if sorted(listed) != sorted(expected) or len(listed) != len(set(listed)): bad.append('listed keys differ from expected')
if not stopped: bad.append('no STOPPED line')
if cache: bad.append('target folder exists: %s' % target)
if incomplete: bad.append('rows without type/message/location: %s' % incomplete)
for b in bad: print('SCAN_PROBLEM', b)
if bad:
    print('REFUSED SCAN'); sys.exit(3)
print('SCAN_PASS')
