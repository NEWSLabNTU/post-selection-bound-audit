"""Diagnostic for item T1 of records/s17_rederive_1.txt: raw values only.  The injected fault, the stand-in's directory, every path the
standard library tried, and the child's stderr.  Local (WSL).
usage: python3 -B checks/s17_rederive_t1_diag_v1.py"""
import os
import subprocess
import sys
import tempfile

code = r'''import errno, sys, tempfile
def hook(event, args):
    if event == "open":
        p = str(args[0])
        hit = p.startswith(("/tmp/", "/var/tmp/", "/usr/tmp/"))
        if "/" in p and not p.endswith(".py"):
            print("TRIED injected=%s %s" % (hit, p.rsplit("/", 1)[0]), file=sys.stderr)
        if hit:
            raise OSError(errno.ENOSPC, "injected", p)
sys.addaudithook(hook)
print(tempfile.gettempdir())'''
with tempfile.TemporaryDirectory(prefix='cl471-rederive-') as T:
    print('STANDIN_DIR %s' % T)
    os.makedirs(T + '/entry')
    p = subprocess.run([sys.executable, '-I', '-c', code], cwd=T + '/entry', stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print('RC %d' % p.returncode)
    print('STDOUT %r' % p.stdout.decode())
    seen = []
    for line in p.stderr.decode().splitlines():
        if line not in seen:
            seen.append(line)
    for line in seen[:30]:
        print('STDERR %s' % line)
