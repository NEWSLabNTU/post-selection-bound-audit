"""PC. The W2 comparison of accept.py for one seed, ahead of the full step. usage: early_dev.py PUMP.json SEED"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump
P = pump.Pump(sys.argv[1])
code = (HERE / 'side.py').read_bytes().hex()
code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
v = P.ask('142', "umask 077\nP=$(xxd -r -p <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s dev %s 2>&1 | tail -n 15\n"
          % (code, P.c['python']['142'], P.c['root']['142'], sys.argv[2]), 'early_dev', 300)
print(json.dumps(v, indent=1))
ok = v['diff'] == {} and v['windows'] == 100 and v['actions'] == 146358 and bool(v['must_fail_one_bit'])
print('W2', sys.argv[2], 'PASS' if ok else 'FAIL', 'observed diff', v['diff'], 'expected {}')
sys.exit(not ok)
