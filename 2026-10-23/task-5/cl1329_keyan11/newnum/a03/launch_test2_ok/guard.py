"""Stand-in for the guard, used to test the order and the arguments of launch_a03_01.py. Opens nothing."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
with (H / 'calls.txt').open('a', encoding='utf-8') as f:
    f.write('guard %s\n' % sys.argv[1:])
if (H / 'fail.txt').exists() and (H / 'fail.txt').read_text().strip() == 'guard ' + sys.argv[1]:
    raise SystemExit('stand-in failure')
if sys.argv[1] in ('stage', 'grant'):
    with (H / (sys.argv[1] + '_a03.json')).open('x') as f:
        f.write(json.dumps(dict(stand_in=sys.argv[1])))
else:
    print('proposed ' + 'ab' * 32 + ' configuration ' + 'cd' * 32)
