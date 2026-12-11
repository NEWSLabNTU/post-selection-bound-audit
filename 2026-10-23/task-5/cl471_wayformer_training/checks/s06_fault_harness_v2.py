"""CL471 supplement 06 extra tests: run a rehearsal harness with one injected ENOSPC (supersedes s06_full_disk_harness_v1.py, never run).

usage: s06_fault_harness_v2.py HARNESS FAULT WORLD MODE MAX_SLEEPS
  none               nothing injected
  old_stdout         a child whose stdout file lies under WORLD/w (stand-in of /home) gets /dev/full: a real ENOSPC when it prints
  state              opening WORLD/w/daemon_state.json.part for writing raises ENOSPC
  state_after_spawn  the same, only once a child has been started in this world
No link is created; /dev/full is only written; the daemon's bytes are untouched.
"""
import builtins
import errno
import os
import runpy
import subprocess
import sys

harness, fault, world = sys.argv[1:4]
assert fault in ('none', 'old_stdout', 'state', 'state_after_spawn'), fault
home = os.path.join(world, 'w') + os.sep
part = home + 'daemon_state.json.part'
real_open = builtins.open
RealPopen = subprocess.Popen


class Popen(RealPopen):
    def __init__(self, *args, **kw):
        name = getattr(kw.get('stdout'), 'name', None)
        if fault == 'old_stdout' and isinstance(name, str) and name.startswith(home):
            kw['stdout'] = real_open('/dev/full', 'wb')
            print('INJECTED old_stdout', name, flush=True)
        super().__init__(*args, **kw)


def faulty_open(file, mode='r', *args, **kw):
    if file == part and 'w' in mode:
        if fault == 'state' or (fault == 'state_after_spawn' and os.path.exists(os.path.join(world, 'spawned.jsonl'))):
            raise OSError(errno.ENOSPC, 'No space left on device (injected)', file)
    return real_open(file, mode, *args, **kw)


subprocess.Popen = Popen
builtins.open = faulty_open
sys.argv = [harness] + sys.argv[3:]
runpy.run_path(harness, run_name='__main__')
