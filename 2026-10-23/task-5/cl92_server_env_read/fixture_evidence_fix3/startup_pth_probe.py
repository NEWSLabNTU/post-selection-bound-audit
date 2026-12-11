"""Observation only: what the interpreter's own site processing does with a .pth that is a link, before this script's first line.
Local fixture; nothing connects anywhere."""
import os
import subprocess
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix3')
import test_server_env_read as t

fx = t.Fixture()
try:
    outside = fx.base + '/outside'
    t.write(outside + '/x.pth', b'# OUTSIDE comment line\n')
    os.symlink(outside + '/x.pth', fx.purelib + '/linked.pth')
    trace = fx.base + '/trace.txt'
    marker = '/cl92-script-start'
    payload = ("import os\ntry:\n    os.stat(%r)\nexcept OSError:\n    pass\n" % marker).encode() + t.runner.build_payload(fx.plan, False)
    done = subprocess.run(['strace', '-f', '-qq', '-s', '4096', '-e', 'trace=%file', '-o', trace, fx.env + '/bin/python', '-B', '-I', '-'],
                          input=payload, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=fx.base,
                          env={'PATH': os.environ.get('PATH', '/usr/bin:/bin')}, timeout=240)
    print('exit', done.returncode)
    phase = 'interpreter startup, before the script'
    print('---', phase)
    for line in open(trace, encoding='utf-8', errors='replace'):
        if marker in line:
            phase = 'script'
            print('---', phase)
            continue
        if 'linked.pth' in line or outside in line:
            print(line.split(None, 1)[1].rstrip().replace(fx.base, '<fx>'))
finally:
    fx.cleanup()
