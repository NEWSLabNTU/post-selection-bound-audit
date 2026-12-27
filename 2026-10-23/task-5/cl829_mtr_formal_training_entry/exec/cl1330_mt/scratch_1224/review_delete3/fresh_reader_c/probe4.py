"""Exit code of a process of its own when the whole scratch folder is cleaned away during the run (a file in use keeps the script waiting meanwhile)."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
src = (HERE / 'probe3.py').read_text('utf-8')
exec(compile((HERE / 'probe2.py').read_text('utf-8').split("print('A1 ")[0], str(HERE / 'probe2.py'), 'exec'))
import threading
x = world()
body = SCRIPT.read_text('utf-8').replace("BASE = r'D:\\nothing'", 'BASE = %r' % x.m.BASE).replace("RECEIPT = r'D:\\nothing\\RECEIPT.jsonl'", 'RECEIPT = %r' % x.m.RECEIPT)
a, b = body.index('KEPT = ['), body.index('RECEIPT = ')
body = body[:a] + 'KEPT = %r\n' % x.m.KEPT + body[b:]
a, b = body.index('ENTRIES = ['), body.index('class Stop')
body = body[:a] + 'ENTRIES = %r\n\n\n' % x.m.ENTRIES + body[b:]
s = x.w / 'delete_own.py'
s.write_bytes(body.encode('utf-8'))
done = [False]
assert HERE in x.base.parents


def cleaner():
    while not os.path.exists(x.m.RECEIPT):
        time.sleep(.001)
    while os.path.lexists(x.base) and not done[0]:
        for a, ds, fs in os.walk(x.base, topdown=False):
            for f in fs:
                try:
                    os.unlink(os.path.join(a, f))
                except OSError:
                    pass
            try:
                os.rmdir(a)
            except OSError:
                pass


q = held(x.base / 'w/one/a.txt', 2.2, 1)
th = threading.Thread(target=cleaner)
th.start()
r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(s), 'delete', H(s.read_bytes()), str(x.w / 'words.txt')], capture_output=True, text=True, encoding='utf-8')
done[0] = True
th.join()
q.wait()
print('exit code', r.returncode)
print('stdout:', *r.stdout.strip().split('\n')[2:], sep='\n   ')
print('stderr, last lines:', *r.stderr.strip().split('\n')[-6:], sep='\n   ')
rows = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
print('receipt lines', len(rows), '| has its end:', 'well' in rows[-1], '| last line', rows[-1], '| BASE there', x.base.exists())
