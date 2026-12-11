"""CL800 report items (own tool): reads ONLY these from the fetched tree: every run/groups/*/STATUS.json (tries table),
run/identity_check.json (all_same only), run/driver/selection_record.json (B_decision and identity only),
run/driver/state.json (stage begin/end times), run/stage0/stage0.json (its SHA-256 only), driver_rc.txt.
Never opens readout/ or any group's out/.  Prints Markdown pieces for REPORT_CL800.md.
usage: python -I -B report_items.py FETCH_REAL_V13_DIR"""
import glob
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
R = sys.argv[1]
run = os.path.join(R, 'run')
print('driver_rc.txt: %r' % open(os.path.join(R, 'driver_rc.txt'), encoding='utf-8').read().strip())
print('stage0.json sha256: %s' % hashlib.sha256(open(os.path.join(run, 'stage0', 'stage0.json'), 'rb').read()).hexdigest())
ic = json.load(open(os.path.join(run, 'identity_check.json'), encoding='utf-8'))
print('identity_check.json all_same: %r' % ic.get('all_same'))
sr = json.load(open(os.path.join(run, 'driver', 'selection_record.json'), encoding='utf-8'))
print('selection_record identity: %s' % json.dumps(sr.get('identity'), ensure_ascii=False))
print('selection_record B_decision: %s' % json.dumps(sr.get('B_decision'), ensure_ascii=False, sort_keys=True))
st = json.load(open(os.path.join(run, 'driver', 'state.json'), encoding='utf-8'))
print('\n| stage | begin | end |\n|---|---|---|')
for k in sorted(st.get('stages', {})):
    e = st['stages'][k]
    print('| %s | %s | %s |' % (k, e.get('begin'), e.get('end')))
rows = []
for p in sorted(glob.glob(os.path.join(run, 'groups', '*', 'STATUS.json'))):
    s = json.load(open(p, encoding='utf-8'))
    for t in s['tries']:
        rows.append((t.get('start'), s['gid'], t['try'], t.get('outcome'), t.get('start'), t.get('end'), t.get('gpu'), t.get('rc')))
rows.sort()
print('\n| # | group | try | outcome | start | end | GPU | rc |\n|---|---|---|---|---|---|---|---|')
for i, r in enumerate(rows, 1):
    print('| %d | `%s` | %s | %s | %s | %s | %s | %s |' % ((i,) + r[1:]))
oc = {}
for r in rows:
    oc[r[3]] = oc.get(r[3], 0) + 1
print('\nTRIES %d GROUPS %d OUTCOMES %s' % (len(rows), len({r[1] for r in rows}), json.dumps(oc)))
