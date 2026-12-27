
import os, sys, time, _winapi
one, moved, first, ready = sys.argv[1:5]
os.mkdir(moved); _winapi.CreateJunction(moved, ready); os.rmdir(moved)
print('ready', flush=True)
end = time.time() + 20
while os.path.lexists(first) and time.time() < end: pass
n = 0
while time.time() < end:
    try: os.rename(one, moved); break
    except FileNotFoundError: print('gone before', flush=True); sys.exit()
    except OSError: n += 1
t = time.perf_counter()
while time.time() < end:
    try: os.rename(ready, one); break
    except OSError: pass
print('swapped, refusals of the first rename %d, gap %.0f us' % (n, 1e6 * (time.perf_counter() - t)), flush=True)
