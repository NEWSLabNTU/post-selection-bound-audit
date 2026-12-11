"""CL528 package: why did the watch drill's timeout case observe "rc 0, 0 probe lines" and not a timeout?  Raw values only; judges nothing.
Nothing of the package is run and nothing is sent: subprocess.run on this PC with a child that sleeps 6 s without reading its stdin,
timeout 1 s, and three input sizes (the real probe's size among them).  The last column tries input from a file instead of a pipe."""
import pathlib
import subprocess
import sys
import time

H = pathlib.Path(__file__).resolve().parent.parent
OUT = H / 'records' / sys.argv[1]
OUT.mkdir()
size = len((H / 'remote/watch_probe_v5_1.py').read_bytes())
print('python %s platform %s probe_bytes=%d' % (sys.version.split()[0], sys.platform, size))
for n in (10, size, 70000):
    for how in ('input=bytes', 'stdin=file'):
        kw = {}
        fh = None
        if how == 'input=bytes':
            kw['input'] = b'#' * n
        else:
            p = OUT / ('input_%d.bin' % n)
            with open(p, 'xb') as f:
                f.write(b'#' * n)
            fh = open(p, 'rb')
            kw['stdin'] = fh
        t0 = time.monotonic()
        try:
            r = subprocess.run([sys.executable, '-c', 'import time; time.sleep(6)'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=1, **kw)
            result = 'returned rc=%d' % r.returncode
        except subprocess.TimeoutExpired:
            result = 'TimeoutExpired'
        if fh:
            fh.close()
        print('bytes=%d %s timeout=1 child=6 -> %s after %.2f s' % (n, how, result, time.monotonic() - t0), flush=True)
print('TIMEOUT_DIAG_PRINTED')
