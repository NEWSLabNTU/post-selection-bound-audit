"""PC, read only. After the formal outbound leg: W1 for the history, and the chain waiting without a trace of 06.
usage: python accept_out.py PUMP.json"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

P = pump.Pump(sys.argv[1])
R, PY = P.c['root'], P.c['python']
code = (HERE / 'side.py').read_bytes().hex()
code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
bad = []


def say(name, seen, want):
    print('PASS' if seen == want else 'FAIL', name, 'observed', json.dumps(seen), 'expected', json.dumps(want), flush=True)
    if seen != want:
        bad.append(name)


def members(h):
    return P.ask(h, "umask 077\nP=$(xxd -r -p <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s members project 2>&1 | tail -n 15\n"
                 % (code, PY[h], R[h]), 'out_members', 600)


with ThreadPoolExecutor(2) as pool:
    a, b = pool.map(members, ('142', '241'))
say('W1 history: files, bytes, table digest, 142 against 241', [a['files'], a['bytes'], a['table_sha256']], [b['files'], b['bytes'], b['table_sha256']])
say('W4 history: windows + index', a['files'], 4818)
out = P.until('142', "ls %s/authority/s2026* %s/s2026* %s/service/ex/s2026* 2>/dev/null | wc -l | sed 's/^/TRACE /'\n"
              "echo \"CHAIN $(tmux ls | grep -c %s_chain)\"\ncat %s/service/ex/chain.*.log | tail -n 2\necho SEEN\n" % (R['142'], R['142'], R['142'], P.c['tag'], R['142']), 'trace', 'SEEN').splitlines()
say('06 has no permit, access or other record', [x for x in out if x.startswith('TRACE')], ['TRACE 0'])
say('the chain is alive', [x for x in out if x.startswith('CHAIN ')], ['CHAIN 1'])
say('it is waiting for the card', any(x.startswith('WAIT CARD s20261006') and 'line=30000' in x for x in out), True)
print('RESULT', 'PASS' if not bad else 'FAIL ' + '; '.join(bad))
sys.exit(bool(bad))
