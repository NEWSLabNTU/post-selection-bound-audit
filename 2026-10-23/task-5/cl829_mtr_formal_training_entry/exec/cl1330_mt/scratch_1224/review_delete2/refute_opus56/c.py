"""Case 10: a real SIGINT while the real look afterwards runs. c.py starts it as a process of its own."""
import _thread, subprocess
from w import *
if len(sys.argv) == 1:
    q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(HERE / 'c.py'), 'x'], capture_output=True)
    print('EXIT CODE', q.returncode, '| stderr', q.stderr.decode('utf-8', 'replace').strip().splitlines()[-1:], '\n' + q.stdout.decode('utf-8'))
    r = sorted((HERE / 'runs').glob('ctrlc2_*'))[-1]
    z = (r / 'RECEIPT.jsonl').read_text('utf-8').splitlines()
    print('receipt lines', len(z), 'closing lines', sum('"removed"' in y for y in z), 'last', z[-1][-60:], '| below BASE', sorted(p.name for p in (r / 'scratch').iterdir()))
    sys.exit()
x = World('ctrlc2', lambda b, o: [put(b / e / 'a.txt') for e in ('one', 'two')], ['one', 'two'])
rest, n = x.m.rest, [0]


def rest2():
    n[0] += 1
    if n[0] == 2:
        _thread.interrupt_main()
    return rest()


x.m.rest = rest2
sys.exit(x.m.main(x.args()))
