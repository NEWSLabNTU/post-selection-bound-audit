"""More real runs, on the helpers of real.py. Usage: real_v3.py <new folder name>"""
import sys
from pathlib import Path
src = (Path(__file__).resolve().parent / 'real.py').read_text('utf-8')
exec(compile(src.split('\nfor f in (one_a')[0], 'real.py', 'exec'))

FAST = r'''
import ctypes, os, sys, time, _winapi
from ctypes import wintypes
one, moved, first, ready = sys.argv[1:5]
os.mkdir(moved); _winapi.CreateJunction(moved, ready); os.rmdir(moved)
k = ctypes.WinDLL('kernel32'); mv = k.MoveFileExW; mv.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD]
k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]; k.GetCurrentProcess.restype = wintypes.HANDLE
k.SetPriorityClass(k.GetCurrentProcess(), 0x80)
a, b, c, clock = '\\\\?\\' + one, '\\\\?\\' + moved, '\\\\?\\' + ready, time.perf_counter
print('ready', flush=True)
end = time.time() + 10
while os.path.lexists(first) and time.time() < end: pass
while not mv(a, b, 0) and time.time() < end: pass
t = clock()
while not mv(c, a, 0) and time.time() < end: pass
print('%.0f' % (1e6 * (clock() - t)), flush=True)
'''

print('1d a faster second process (two direct MoveFileExW, high priority), no hook')
put(HOME / 'mover.py', FAST.encode()); through, gaps, t0 = 0, [], __import__('time').time()
i = 0
while i < 40 and __import__('time').time() - t0 < 40:
    x = World('fast_%02d' % i); i += 1
    for k in range(400): put(x.base / ('w/one/f%04d.txt' % k))
    x.count()
    q = subprocess.Popen([sys.executable, '-B', '-X', 'utf8', str(HOME / 'mover.py'), str(x.base / 'w/one'), str(x.out / 'one_moved'), str(x.base / 'w/one/f0050.txt'), str(x.w / 'ready')], stdout=subprocess.PIPE, text=True)
    assert q.stdout.readline().strip() == 'ready'
    r = x.run(); gaps.append(int(q.communicate(timeout=30)[0].strip() or -1)); z = x.last()['removed']
    if not z['stopped']:
        through += 1; print('   went through the junction:', i - 1, 'rc', r[0], 'gap us', gaps[-1], 'left', len(z['left']), 'files left in the outside copy', len(files(x.out / 'one_moved')) if (x.out / 'one_moved').exists() else None)
print('   tries', i, '| not stopped', through, '| gap us min', min(gaps), 'median', sorted(gaps)[len(gaps) // 2])

print('3b chain that goes out and comes back into BASE; check only')
x = World('back_in'); J(x.base / 'stays', x.out / 'back'); J(x.out / 'back', x.base / 'stays/J'); J(x.base / 'stays/J', x.base / 'w/one/deep/L'); x.count(); print('  ', x.run('check'))
