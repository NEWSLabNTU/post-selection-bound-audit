"""PC. Read only. Digests of the copies that stay, measured now. usage: recheck_copies.py 142 | 241
Expected values are the ones stored by the accepted runs."""
import json, re, sys, time
from pathlib import Path
E = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(E / 'prog'))
import pump
P, h, bad = pump.Pump(E / 'walk/walk03/pump_r3.json'), sys.argv[1], 0
PY = P.c['python'][h]
F = {'142': '/tmp3/thsxw_wf/wf1206', '241': '/home/thsxw/wf_nuplan_7b_241_a01'}[h]
acc = (E / 'records/accept_formal.txt').read_bytes().decode('utf-8-sig')
code = (E / 'checks/side.py').read_bytes().hex()
code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))


def side(args, sec):
    return P.ask(h, "P=$(xxd -r -p <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= nice -n 10 %s -I -B -c \"$P\" %s 2>&1 | tail -n 5\n" % (code, PY, args), 'copies', sec)


def row(ok, *say):
    global bad
    bad += not ok
    print('PASS' if ok else 'FAIL', time.strftime('%T'), h, *say, flush=True)


if h == '142':
    for s, pin in (('s20261006', '0010142d'), ('s20261007', 'e1ff1f45'), ('s20261008', '23f2999d')):
        d = side('/tmp3/thsxw_wf/wf1206_walk_02 dev ' + s, 600)
        row(d['diff'] == {} and d['windows'] == 100 and d['dev_index_sha256'].startswith(pin) and bool(d['must_fail_one_bit']), 'cl788 archived ledger equals walk_02', s, d['windows'], d['actions'], d['diff'])
for s in ('project', 's20261006', 's20261007', 's20261008'):
    w = re.search(r'W1 %s: file table digest on both hosts\s+observed="([0-9a-f]{64})" expected="\1"' % s, acc).group(1)
    n = json.loads(re.search(r'W1 %s: files, bytes\s+observed=(\[\d+, \d+\])' % s, acc).group(1))
    t = side('%s members %s' % (F, s), 3000)
    row(t['table_sha256'] == w and [t['files'], t['bytes']] == n, F, s, t['files'], t['bytes'], t['table_sha256'][:12], 'expected', w[:12])
print('RESULT', 'FAIL' if bad else 'PASS')
sys.exit(bool(bad))
