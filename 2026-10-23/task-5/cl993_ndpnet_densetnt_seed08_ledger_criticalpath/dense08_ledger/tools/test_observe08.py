"""Own tooling check of observe08.decide on synthetic observation outputs. Usage: <python> -B test_observe08.py <out (new)>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import observe08 as O  # noqa: E402
UP, DOWN = 'SESSION UP\n', 'SESSION DOWN\n'
H0 = DOWN + 't HANDOFF {}\nt EXIT 0 HANDOFF_DONE\n'
cases = [('both waiting', 'first', UP, UP + 'TAIL t WAIT handoff absent\n', None),
         ('118 handed off, 133 waiting', 'first', H0, UP, None),
         ('first progress', 'first', H0, UP + 't LAUNCHED {}\nt FIRST_PROGRESS {}\n', (0, 'FIRST_PROGRESS')),
         ('118 receipt bad', 'first', DOWN + 't EXIT 3 RECEIPT_BAD\n', UP, (2, 'SERVER_EXIT')),
         ('133 lock exists before first progress', 'first', H0, DOWN + 't EXIT 7 LOCK_EXISTS x\n', (2, 'SERVER_EXIT')),
         ('133 session gone without EXIT', 'first', UP, DOWN + 'TAIL t WAIT\n', (3, 'SESSION_GONE')),
         ('118 session gone without EXIT', 'first', DOWN, UP, (3, 'SESSION_GONE')),
         ('end mode: rate written, done', 'end', H0, DOWN + 't RATE_1H_WRITTEN {}\nt EXIT 0 DONE\n', (0, 'CHAIN_END')),
         ('end mode: still in the rate hour', 'end', H0, UP + 't FIRST_PROGRESS {}\n', None)]
out = []
for name, mode, a, b, want in cases:
    got = O.decide(mode, a, b)
    out.append(f'{"PASS" if got == want else "FAIL"} {name}: {got}')
out.append('RESULT ' + ('PASS' if all(x.startswith('PASS') for x in out) else 'FAIL'))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
