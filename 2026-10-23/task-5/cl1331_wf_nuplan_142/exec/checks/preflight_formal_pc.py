"""PC. usage: python preflight_formal_pc.py PUMP.json RELEASE.json. Runs formal_preflight.py on both hosts, prints observed and expected."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump
P = pump.Pump(sys.argv[1])
r = json.loads(Path(sys.argv[2]).read_bytes())
inv = json.loads(Path(P.c['extra']['142']['inventory.json']).read_bytes())
code = (HERE / 'formal_preflight.py').read_text(encoding='utf-8')


def one(h):
    more = "'%s'" % json.dumps(inv['142']['sources']) if h == '142' else ''
    py = P.c['python'][h]
    text = "umask 077\nP=$(cat <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s %s '%s' %s 2>&1 | tail -n 12\n" % (
        code, py, r['root'][h], r['inventory_sha256'], json.dumps(r['prior']), more)
    return P.ask(h, text, 'formal_preflight', 100)


with ThreadPoolExecutor(2) as pool:
    a, b = pool.map(one, ('241', '142'))
print(json.dumps(a, indent=1), json.dumps(b, indent=1))
n = len(inv['142']['sources'])
rows = [('241 inventory', a['inventory_equal'], True), ('241 sources', a['sources'], [len(inv['241']['sources'])] * 2), ('142 sources', b['sources'], [n, n]),
        ('241 earlier phases', a['prior'], {k: 'PASS' for k in r['prior']}), ('241 stops', a['stops'], []),
        ('241 windows, actions', [a['pin'].get('windows'), a['pin'].get('actions')], [4817, 4975485]),
        ('241 comparison', a['pin'].get('comparison_sha256'), r['accepted_comparison']), ('241 item13', a['item13'], r['item13_sha256']),
        ('nothing of this leg on 241', a['left_from_142_leg'], []), ('nothing of this leg on 142', b['left_from_142_leg'], []),
        ('history below the limit', a['members'][1] <= r['transfer_limit_bytes']['project'], True)]
bad = [k for k, x, y in rows if x != y]
for k, x, y in rows:
    print('PASS' if x == y else 'FAIL', k, 'observed', x, 'expected', y)
print('RESULT', 'PASS' if not bad else 'FAIL ' + str(bad))
sys.exit(bool(bad))
