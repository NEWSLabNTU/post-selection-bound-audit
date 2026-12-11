"""Print the check values of chosen scenarios from a LOOP_RESULTS.json (reading aid; writes nothing).

usage: python -I -S -B show_loop_results_r1.py LOOP_RESULTS.json NAME [NAME ...]
"""
import json
import sys
from pathlib import Path

res = json.loads(Path(sys.argv[1]).read_bytes())
for sc in res['scenarios']:
    if sc['name'] not in sys.argv[2:]:
        continue
    print('==', sc['name'], 'passed' if sc['passed'] else 'FAILED', 'checks:', len(sc['checks']))
    for key, ok in sc['checks'].items():
        print('  %s %s' % ('ok ' if ok else 'BAD', key))
    extra = sc.get('extra') or {}
    for name, d in sorted((extra.get('documents') or {}).items()):
        print('  doc %s byte_equal=%s differences=%s' % (name, d['byte_equal'], d['differences']))
    r = sc['result']
    print('  virtual clock %.0f s; log %s' % (r['virtual_clock_s'], r['log_events']))
    ptr = r.get('pointer') or {}
    print('  final pointer: active=%s status=%s last_epoch=%s history_tail=%s' % (
        ptr.get('active_attempt'), ptr.get('status'), ptr.get('last_complete_epoch'), (ptr.get('historical_attempts_preserved') or [])[-3:]))
