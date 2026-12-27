"""Own check of observe08_r2.decide on synthetic outputs. Usage: <python> -B test_observe08_r2.py <out (new)>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import observe08_r2 as O  # noqa: E402
UP = 'SESSION dense08_handoff118 UP\nSESSION dense08_chain133 UP\nSESSION dense08_follow133 UP\n'
hd = 'EVENT h118 t EXIT 0 HANDOFF_DONE'
cases = [('all waiting', UP, set(), ([], [])),
         ('handoff done is new', UP.replace('handoff118 UP', 'handoff118 DOWN') + hd + '\n', set(), ([hd], [])),
         ('handoff done already seen', UP.replace('handoff118 UP', 'handoff118 DOWN') + hd + '\n', {hd}, ([], [])),
         ('hourly reading is not reported', UP + 'EVENT follow t READING {}\n', set(), ([], [])),
         ('read failure is reported', UP + 'EVENT follow t READ_FAILED x\n', set(), (['EVENT follow t READ_FAILED x'], [])),
         ('chain session gone without EXIT', UP.replace('chain133 UP', 'chain133 DOWN') + 'EVENT follow t EXIT 0 DONE\n', {'EVENT follow t EXIT 0 DONE'}, ([], ['dense08_chain133']))]
out = ['%s %s: %s' % ('PASS' if O.decide(t, s) == w else 'FAIL', n, O.decide(t, s)) for n, t, s, w in cases]
out.append('RESULT ' + ('PASS' if all(x.startswith('PASS') for x in out) else 'FAIL'))
with open(Path(__file__).resolve().parent / sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
