"""Joint step and its acceptance with a seed in which no arm acts and one in which every arm acts; then with other sets of passers and C."""
from kit import *
T = R.parent / 'ff10_t1'
def go(name, folders, offered=d.SEEDS):
    r, root, st, rc = joint(folders, 'jr_' + name, offered=offered)
    code, bad, held = check_extra40.verdict(root, st)
    e = J(root / 'MTR_F_ENDPOINT_PRIVATE.json')
    print('%-22s writer %s passers %s | joint exit %d %s | pooled %s %s' % (name, rc[:2], r.internal['passers'], code, bad, e['pooled'] is not None, e['reason']))
    print('      ', {k: (v['joint'], v['state']) for k, v in r.internal['endpoint'].items()} if len(r.internal['passers']) > 1 else '')
go('never_always', [R / 's06_never', R / 's07_always', T40 / 's08'])
go('never_only', [R / 's06_never', T40 / 's07_refused', T / 's08_refused'])
go('two_passers', [R / 's06_never', T40 / 's07_refused', T40 / 's08'])
go('none', [T / 's06_refused', T40 / 's07_refused', T / 's08_refused'])
go('broken_C', [T / 's06_C_breaks', R / 's07_always', T40 / 's08'])
