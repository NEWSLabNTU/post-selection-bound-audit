"""e38: test_watch41.py: the digest of a label file was refused: 'stage' only by the owner; the same word for a file of another kind stays with the session. Usage: e38 <R>"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'watch/test_watch41.py'; t = p.read_text('utf-8')
a = "r = cut('plain', 'open', later + over + ('STATE_20261006',))\n"
assert t.count(a) == 1
new = '''for name, category, place, mine in (('digest', 'file_digest', 'labels41.py', False), ('changed', 'file_changed', 'labels41.py', False), ('other_file', 'file_digest', 'store41.py', True), ('other_fault', 'label_time', 'labels41.py', True)):
    r = cut('C_again', 'refused_' + name, later + over + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_20261006_01'))
    h = json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())
    h['fault'] = dict(category=category, kind='Refused', where=[['seed41.py', 1, 'stage'], [place, 1, 'made_up'], ['store41.py', 38, 'need']])
    (r / 'admin/HOLD_20261006_01.json').write_bytes(json.dumps(h).encode())
    rc, out, err = run('look41.py', r)
    check('refused, %s in %s: who may order stage' % (category, place), (rc, says(out, '  stage: ONLY THE OWNER, the digest of a label file was refused'), says(out, '  stage: this session, at once, only once')), (3, not mine, mine))
    rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'stage', 'session')
    check('the same: stage by the session', (rc, says(err, 'the_digest_of_a_label_file_was_refused_ask_the_owner'), (r / 'orders/ORDER_20261006_01.json').exists()), (0, False, True) if mine else (1, True, False))
    if not mine:
        rc, out, err = run('answer41.py', r, 'HOLD_20261006_01.json', 'stage', 'owner', OUT / 'again.txt')
        check('the same: stage by the owner', (rc, 'action stage' in out), (0, True))

'''
p.write_text(t.replace(a, new + a), 'utf-8', newline='\n')
