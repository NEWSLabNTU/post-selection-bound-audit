"""CL471 supplement 06 extra test: run a rehearsal harness with the stand-in /home "full" for what a training child prints.

usage: s06_full_disk_harness_v1.py HARNESS WORLD MODE MAX_SLEEPS
A child whose stdout file lies under WORLD/w (the stand-in of /home) gets /dev/full instead, i.e. a real ENOSPC when it prints.
Files anywhere else are untouched.  /dev/full is only ever written, never read.
"""
import os
import runpy
import subprocess
import sys

harness = sys.argv[1]
home = os.path.join(sys.argv[2], 'w') + os.sep
RealPopen = subprocess.Popen


class Popen(RealPopen):
    def __init__(self, *args, **kw):
        out = kw.get('stdout')
        name = getattr(out, 'name', None)
        if isinstance(name, str) and name.startswith(home):
            kw['stdout'] = open('/dev/full', 'wb')
            print('STANDIN_HOME_FULL', name, flush=True)
        super().__init__(*args, **kw)


subprocess.Popen = Popen
sys.argv = [harness] + sys.argv[2:]
runpy.run_path(harness, run_name='__main__')
