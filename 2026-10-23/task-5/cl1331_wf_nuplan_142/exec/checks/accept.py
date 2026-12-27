"""PC. Runs side.py and the must-fail scripts on both hosts and prints W1-W5 with observed and expected.
usage: python accept.py PUMP.json STEP
STEP: neg_channel | neg_w3 | walk (W1, W2, W4, W5 on the finished walk) | formal (W1, W4, W5)"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

P = pump.Pump(sys.argv[1])
step = sys.argv[2]
ROOT, PY = P.c['root'], P.c['python']
SEEDS = ('s20261006', 's20261007', 's20261008')
fails = []


def say(name, seen, want):
    ok = seen == want
    print('%s  %-46s observed=%s expected=%s' % ('PASS' if ok else 'FAIL', name, json.dumps(seen)[:160], json.dumps(want)[:160]), flush=True)
    if not ok:
        fails.append(name)


def run(host, script, args, label, seconds=600, env='', tmux=None):
    code = (HERE / script).read_bytes().hex()
    code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
    head = 'umask 077\nP=$(xxd -r -p <<\'PYEND\'\n%s\nPYEND\n)\n' % code
    return P.ask(host, head + 'CUDA_VISIBLE_DEVICES= %s %s -I -B -c "$P" %s 2>&1 | tail -n 15\n' % (env, PY[host], args), label, seconds)


def side(host, *args):
    return run(host, 'side.py', ' '.join((ROOT[host],) + args), 'side_' + '_'.join(args), 1800)


def missing(table):
    return dict(list(table.items())[1:])


if step == 'neg_channel':
    with ThreadPoolExecutor(3) as pool:
        r = dict(zip(('intact', 'flip', 'missing'), pool.map(
            lambda c: run('142', 'neg_channel.py', ROOT['142'] + ' ' + c, 'neg_' + c, 200), ('intact', 'flip', 'missing'))))
    for c, v in r.items():
        print(c, json.dumps(v))
    say('W1 intact: both ends', r['intact']['ends'], dict(sender='closed', receiver='closed'))
    say('W1 intact: ack, files equal', [r['intact']['ack'], r['intact']['files_equal']], [True, True])
    for c in ('flip', 'missing'):
        say('W1 %s: both ends refuse' % c, [x.startswith('REFUSED') for x in r[c]['ends'].values()], [True, True])
        say('W1 %s: ack, files equal' % c, [r[c]['ack'], r[c]['files_equal']], [False, False])
elif step == 'neg_w3':
    out = ROOT['142'] + '/neg_w3/result.json'
    code = (HERE / 'neg_w3_142.py').read_bytes().hex()
    code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
    text = ("umask 077\nmkdir -p %s/neg_w3\nxxd -r -p > %s/neg_w3/neg_w3_142.py <<'E'\n%s\nE\n"
            "tmux new-session -d -s %s_neg \"CUDA_VISIBLE_DEVICES= %s -I -B %s/neg_w3/neg_w3_142.py %s %s 2>&1 | tee %s/neg_w3/log.txt\"\n"
            "for i in $(seq 60); do [ -f %s ] && break; sleep 1; done\necho \"JSON $(cat %s)\"\ntail -n 5 %s/neg_w3/log.txt | cut -c1-300 | sed 's/^JSON/LOG/'\n"
            % (ROOT['142'], ROOT['142'], code, P.c['tag'], PY['142'], ROOT['142'], ROOT['142'], out, ROOT['142'], out, out, ROOT['142']))
    r = P.ask('142', text, 'neg_w3', 120)
    print(json.dumps(r, indent=1))
    for k in ('a_prior_one_character', 'b_stop_present'):
        say('W3 142 ' + k, [r[k]['exit'], r[k]['access'], r[k]['done']], [2, False, False])
    say('W3 142 a reason', 'digest of s20261007.done.json' in r['a_prior_one_character']['reason'], True)
    say('W3 142 b reason', 's20261008 has a stop' in r['b_stop_present']['reason'], True)
    say('W3 142 next step starts only after a pass', [r['c_intact'], r['c_exit_2'], r['c_done_changed'], r['c_no_exit_record']], [True, False, False, False])
    r = run('241', 'neg_w3_241.py', ROOT['241'], 'neg_w3', 60)
    say('W3 241 bound check_chain', [r['intact'][:4], r['one_character'][:7], r['stop_present'][:7], r['intact_again'][:4]], ['PASS', 'REFUSED', 'REFUSED', 'PASS'])
else:
    want = json.loads(Path(P.c['expect']).read_text()) if 'expect' in P.c else dict(windows=100, actions=None)
    jobs = [(h, ('members', s)) for s in ('project',) + SEEDS for h in ('241', '142')]
    jobs += [(h, ('shapes', s)) for s in SEEDS for h in ('241', '142')] + [('241', ('opens',)), ('142', ('opens',))]
    if step == 'walk':
        jobs += [('142', ('dev', s)) for s in SEEDS]
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(jobs, pool.map(lambda j: side(j[0], *j[1]), jobs)))
    G = lambda h, *a: got[(h, a)]
    for s in ('project',) + SEEDS:
        a, b = (G('142', 'members', s), G('241', 'members', s))
        say('W1 %s: file table digest on both hosts' % s, a['table_sha256'], b['table_sha256'])
        say('W1 %s: files, bytes' % s, [a['files'], a['bytes']], [b['files'], b['bytes']])
        if a['table']:
            say('W1 %s: a table with one file missing is told apart' % s, missing(a['table']) == b['table'], False)
    for s in SEEDS:
        for h in ('142', '241'):
            v = G(h, 'shapes', s)
            say('W4 %s %s: windows' % (s, h), v['windows'], want['windows'])
            say('W4 %s %s: actions' % (s, h), v['actions'], want['actions'])
            say('W4 %s %s: keys, shards, COMPLETE' % (s, h), [v['keys_equal_cache'], v['every_shard_ok'], v['complete'] == dict(
                ledger_sha256=v['index_sha256'], windows=want['windows'], actions=want['actions'])], [True, True, True])
        say('W4 %s: INDEX and HEADER equal on both hosts' % s, [G('142', 'shapes', s)[k] for k in ('index_sha256', 'header_sha256')],
            [G('241', 'shapes', s)[k] for k in ('index_sha256', 'header_sha256')])
    say('W4 must fail: one window fewer', G('142', 'shapes', SEEDS[0])['windows'] - 1 == want['windows'], False)
    if step == 'walk':
        pins = {'s20261006': '0010142d', 's20261007': 'e1ff1f45', 's20261008': '23f2999d'}
        for s in SEEDS:
            v = G('142', 'dev', s)
            print(s, json.dumps(v['arrays']))
            say('W2 %s: archived ledger' % s, v['dev_index_sha256'][:8], pins[s])
            say('W2 %s: windows, actions compared' % s, [v['windows'], v['actions']], [want['windows'], want['actions']])
            say('W2 %s: arrays that differ in any bit' % s, v['diff'], {})
            say('W2 %s: must fail, last bit of one coordinate' % s, bool(v['must_fail_one_bit']), True)
    phases = {'241': ['receive_' + s for s in SEEDS] + ['send_history'], '142': ['receive_history'] + list(SEEDS) + ['send_' + s for s in SEEDS]}
    for h in ('241', '142'):
        v = G(h, 'opens')
        say('W5 %s: phases with a record' % h, sorted(v['records']), sorted(phases[h]))
        say('W5 %s: refused paths, h5py loaded' % h, [sum((x['refused'] for x in v['records'].values()), []), any(x['h5py'] for x in v['records'].values())], [[], False])
        say('W5 %s: must fail, four probe paths' % h, v['must_fail_paths'], [True, True, True, False])
        for k, x in v['records'].items():
            print('   ', h, k, x['paths'], json.dumps(x['top'])[:400])
print('RESULT', 'PASS' if not fails else 'FAIL ' + '; '.join(fails))
sys.exit(bool(fails))
