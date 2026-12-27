"""PC. The finished part of the walk: outbound leg, forward 06, return 06. Same measurements and expectations as accept.py.
usage: python accept_part.py PUMP.json"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

P = pump.Pump(sys.argv[1])
ROOT, PY = P.c['root'], P.c['python']
want = json.loads(Path(P.c['expect']).read_text())
code = (HERE / 'side.py').read_bytes().hex()
code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
bad = []


def say(name, seen, wish):
    print('PASS' if seen == wish else 'FAIL', name, 'observed', json.dumps(seen)[:150], 'expected', json.dumps(wish)[:150], flush=True)
    if seen != wish:
        bad.append(name)


def side(j):
    h, a = j
    return P.ask(h, "umask 077\nP=$(xxd -r -p <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s %s 2>&1 | tail -n 15\n"
                 % (code, PY[h], ROOT[h], ' '.join(a)), 'part_' + '_'.join(a), 300)


S = 's20261006'
jobs = [(h, ('members', s)) for s in ('project', S) for h in ('142', '241')] + [(h, ('shapes', S)) for h in ('142', '241')] + [('142', ('dev', S))]
with ThreadPoolExecutor(4) as pool:
    G = dict(zip(jobs, pool.map(side, jobs)))
for s in ('project', S):
    a, b = G[('142', ('members', s))], G[('241', ('members', s))]
    say('W1 %s files, bytes, table digest' % s, [a['files'], a['bytes'], a['table_sha256']], [b['files'], b['bytes'], b['table_sha256']])
    say('W1 %s must fail: one file missing' % s, dict(list(a['table'].items())[1:]) == b['table'], False)
for h in ('142', '241'):
    v = G[(h, ('shapes', S))]
    say('W4 06 on %s windows, actions, keys, shards' % h, [v['windows'], v['actions'], v['keys_equal_cache'], v['every_shard_ok']],
        [want['windows'], want['actions'], True, True])
v = G[('142', ('dev', S))]
say('W2 06 archived ledger', v['dev_index_sha256'][:8], '0010142d')
say('W2 06 windows, actions, differing arrays', [v['windows'], v['actions'], v['diff']], [want['windows'], want['actions'], {}])
say('W2 06 must fail: last bit of one coordinate', bool(v['must_fail_one_bit']), True)
print('RESULT', 'PASS' if not bad else 'FAIL ' + '; '.join(bad))
sys.exit(bool(bad))
