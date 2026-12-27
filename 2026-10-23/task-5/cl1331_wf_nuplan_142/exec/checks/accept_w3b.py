"""PC. Runs neg_w3b_142.py and neg_w3_241.py on the walk roots. usage: python accept_w3b.py PUMP.json"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

P = pump.Pump(sys.argv[1])
R, PY = P.c['root'], P.c['python']
bad = []


def say(name, seen, want):
    print('PASS' if seen == want else 'FAIL', name, 'observed', json.dumps(seen)[:200], 'expected', json.dumps(want), flush=True)
    if seen != want:
        bad.append(name)


def packed(name):
    code = (HERE / name).read_bytes().hex()
    return '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))


B = R['142'] + '/neg_w3b'
r = P.ask('142', "umask 077\nmkdir %s && xxd -r -p > %s/run.py <<'E'\n%s\nE\n"
          "tmux new-session -d -s walk02_negb \"CUDA_VISIBLE_DEVICES= %s -I -B %s/run.py %s %s/result.json 2>&1 | tee %s/log.txt\"\n"
          "for i in $(seq 70); do [ -f %s/result.json ] && break; sleep 1; done\necho \"JSON $(cat %s/result.json)\"\ntail -n 4 %s/log.txt | cut -c1-600\n"
          % (B, B, packed('neg_w3b_142.py'), PY['142'], B, R['142'], B, B, B, B, B), 'neg_w3b', 110)
print(json.dumps(r, indent=1))
for k in ('a_prior_one_character', 'b_stop_present'):
    say('W3 142 ' + k, [r[k]['exit'], r[k]['access'], r[k]['done']], [2, False, False])
say('W3 142 a reason', 'digest of s20261006.done.json' in r['a_prior_one_character']['reason'], True)
say('W3 142 b reason', 's20261007 already has stop' in r['b_stop_present']['reason'], True)
say('W3 142 next step starts only after a pass', [r['c_intact'], r['c_exit_2'], r['c_done_changed'], r['c_no_exit_record']], [True, False, False, False])
say('W3 142 nothing left behind for s20261007', r['left'], [])
print('RESULT', 'PASS' if not bad else 'FAIL ' + '; '.join(bad))
sys.exit(bool(bad))
