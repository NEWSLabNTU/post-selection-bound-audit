import os, sys, time
d, t = sys.argv[1], time.time()
print('go', flush=True)
while time.time() - t < 12:
    for i in range(30): open(os.path.join(d, 'tmp%03d' % i), 'w').close()
    for i in range(30): os.unlink(os.path.join(d, 'tmp%03d' % i))
