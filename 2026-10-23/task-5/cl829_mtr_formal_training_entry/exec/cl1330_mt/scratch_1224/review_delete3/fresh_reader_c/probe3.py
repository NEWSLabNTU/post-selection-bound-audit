"""Exit code of the process when BASE goes; retries with counters; memory and speed of a large entry."""
import ctypes, importlib.util, json, os, stat, subprocess, sys, threading, time, tracemalloc, _winapi
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.argv = [sys.argv[0], sys.argv[1]]
src = (HERE / 'probe2.py').read_text('utf-8').split("print('A1 ")[0]
exec(compile(src, str(HERE / 'probe2.py'), 'exec'))

print('K retries: a read-only file with a second name in another entry, in use for 1.3 s; a folder that is a working folder for 2 s; a file in use for 1.3 s')


def more(x):
    os.link(x.base / 'w/one/a.txt', x.base / 'w/two/a2.txt')
    os.chmod(x.base / 'w/one/a.txt', stat.S_IREAD)
    os.chmod(x.base / 'w/one/z', stat.S_IREAD)


x = world(more)
q = []


def do():
    q.append(held(x.base / 'w/one/a.txt', 1.3, 1)); q.append(held(x.base / 'w/one/deep/b.bin', 1.8, 1)); q.append(held(x.base / 'w/one/m', 2.6, 3))


after_look(x, do)
run(x)
[z.wait() for z in q]

print('L exit code of a process of its own when BASE is taken away while the run goes on')
x = world(lambda x: [put(x.base / 'w/one/many' / ('%04d.txt' % i)) for i in range(400)])
t = SCRIPT.read_text('utf-8')
body = t.replace("BASE = r'D:\\nothing'", 'BASE = %r' % x.m.BASE).replace("RECEIPT = r'D:\\nothing\\RECEIPT.jsonl'", 'RECEIPT = %r' % x.m.RECEIPT)
a, b = body.index('KEPT = ['), body.index('RECEIPT = ')
body = body[:a] + 'KEPT = %r\n' % x.m.KEPT + body[b:]
a, b = body.index('ENTRIES = ['), body.index('class Stop')
body = body[:a] + 'ENTRIES = %r\n\n\n' % x.m.ENTRIES + body[b:]
s = x.w / 'delete_own.py'
s.write_bytes(body.encode('utf-8'))
stop = [False]


def cleaner():
    """What a clean-up of the whole scratch folder does: as soon as the receipt is there, everything of BASE goes, bottom up, again and again until BASE is gone."""
    while not os.path.exists(x.m.RECEIPT):
        time.sleep(.001)
    while os.path.lexists(x.base) and not stop[0]:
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


assert HERE in x.base.parents
th = threading.Thread(target=cleaner)
th.start()
r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(s), 'delete', H(s.read_bytes()), str(x.w / 'words.txt')], capture_output=True, text=True, encoding='utf-8')
stop[0] = True
th.join()
print('   exit code', r.returncode)
print('   stdout, last two lines:', r.stdout.strip().split('\n')[-2:])
print('   stderr, last line:', r.stderr.strip().split('\n')[-1])
rows = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
print('   receipt lines', len(rows), '| has its end:', 'well' in rows[-1], '| last line', rows[-1])

print('M memory of 55,155 paths, as in the largest entry')
m = x.m
pre = 'c:\\users\\12254\\appdata\\local\\temp\\claude\\s\\424216203035\\scratchpad\\w\\run41\\v2\\'
tracemalloc.start()
known = {pre + 'some_folder_%05d\\another_folder_name\\file_with_a_name_%06d.json' % (i // 7, i): 'file %d %d' % (i * 1000, 1766500000000000000 + i) for i in range(55155)}
print('   known %.0f MB' % (tracemalloc.get_traced_memory()[0] / 1e6))
t0 = time.time()
m.whole(known)
print('   peak with whole() %.0f MB, %.2f s' % (tracemalloc.get_traced_memory()[1] / 1e6, time.time() - t0))
tracemalloc.stop()

print('N speed: 9,000 files in 1,000 folders')
x = world(lambda x: [put(x.base / 'w/two' / ('d%03d' % (i // 9)) / ('%05d.txt' % i)) for i in range(9000)])
t0 = time.time()
x.m.check()
print('   check() %.1f s' % (time.time() - t0))
rc, r = run(x)
