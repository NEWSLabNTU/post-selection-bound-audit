"""CL536, rule 8 and note 02 B.2: why did the rehearsal world refuse?  Prints raw values only and judges nothing; runs no package script.

A  signal dispositions: pid 1 of the world, this driver, a stand-in daemon; what one TERM does to that stand-in.
B  the same after this driver sets SIGTERM and SIGINT to their defaults (what a harness fix would do).
C  three forms of remount of the stand-in's tmpfs, with the mount table's own lines.
D  the other primitives that the rehearsal's cases use: a 4 KiB file size limit, SIGSTOP, a PATH shim, two streams into one output.
Signals go only to stand-in processes of this namespace."""
import os
import signal
import subprocess
import time

import s13_world_lib_v2 as w


def masks(pid):
    s = dict(x.split(':', 1) for x in open('/proc/%s/status' % pid).read().splitlines() if ':' in x)
    ign, cgt = int(s['SigIgn'].strip(), 16), int(s['SigCgt'].strip(), 16)
    return 'SigIgn=%016x SigCgt=%016x TERM_ignored=%d TERM_caught=%d' % (ign, cgt, ign >> 14 & 1, cgt >> 14 & 1)


def show(label, *args, **kw):
    p = subprocess.run(list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kw)
    print('CMD %s %r rc=%d out=%r err=%r' % (label, args, p.returncode, p.stdout[:400], p.stderr[:400]), flush=True)


def daemon_term(label):
    w.fresh()
    d = w.daemons(1)[0]
    print('%s daemon %s' % (label, masks(d)), flush=True)
    os.kill(d, signal.SIGTERM)
    t0 = time.time()
    gone = w.wait_for(lambda: not os.path.exists('/proc/%d' % d), 4, 0.05)
    print('%s TERM gone=%s after %.2f s' % (label, gone, time.time() - t0), flush=True)


print('A pid1 %s' % masks(1), flush=True)
print('A driver %s' % masks('self'), flush=True)
daemon_term('A')

signal.signal(signal.SIGTERM, signal.SIG_DFL)
signal.signal(signal.SIGINT, signal.SIG_DFL)
print('B driver %s' % masks('self'), flush=True)
daemon_term('B')

w.fresh()
for line in open('/proc/self/mountinfo'):
    if line.split()[4] in ('/home', '/tmp3'):
        print('C mountinfo %s' % line.rstrip(), flush=True)
show('C1 target only', 'mount', '-o', 'remount,size=512m', '/home')
show('C2 source and target', 'mount', '-o', 'remount,size=512m', 'tmpfs', '/home')
print('C2 /home avail %d' % (os.statvfs('/home').f_bavail * os.statvfs('/home').f_frsize), flush=True)
show('C3 /tmp3 smaller', 'mount', '-o', 'remount,size=100g', 'tmpfs', '/tmp3')
print('C3 /tmp3 avail %d' % (os.statvfs('/tmp3').f_bavail * os.statvfs('/tmp3').f_frsize), flush=True)
show('C4 /home read-only', 'mount', '-o', 'remount,ro', 'tmpfs', '/home')
print('C4 /home ST_RDONLY %d' % (os.statvfs('/home').f_flag & os.ST_RDONLY), flush=True)

w.fresh()
show('D1 size limit', 'bash', '-c',
     "trap '' XFSZ; ulimit -f 4; exec bash --noprofile --norc -s",
     input=b'cat /home/thsxw/wf_train/configs/gate2b_s1_pin.json > /tmp3/thsxw_wf/limit_probe; echo rc=$?; stat -c %s /tmp3/thsxw_wf/limit_probe\n')
d = w.daemons(1)[0]
os.kill(d, signal.SIGSTOP)
time.sleep(0.5)
print('D2 stopped state %s' % open('/proc/%d/stat' % d).read().rsplit(')', 1)[1].split()[0], flush=True)
w.put('/tmp/diag_shim/nvidia-smi', '#!/bin/bash\nexit 7\n', 0o755)
show('D3 shim', 'bash', '-c', 'nvidia-smi -L; echo rc=$?', env=dict(os.environ, PATH='/tmp/diag_shim:' + os.environ['PATH']))
os.write(1, b'D4 stdout one\n')
os.write(2, b'D4 stderr two\n')
os.write(1, b'D4 stdout three\n')
w.end_all()
print('HARNESS_DIAG_PRINTED', flush=True)
