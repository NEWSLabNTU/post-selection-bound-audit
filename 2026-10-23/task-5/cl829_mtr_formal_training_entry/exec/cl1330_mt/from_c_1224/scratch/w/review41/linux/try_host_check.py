"""Runs host_check41.py against the copy with stand-ins, as far as Windows allows: child.py and the last lines need /proc and are replaced."""
import os, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'code_posix'))
import posix_standin
t = (HERE / 'host_check41.py').read_text('utf-8')
a, b = t.index("(folder / 'child.py').write_text('''"), t.index("''')\nparent41")
t = t[:a] + """(folder / 'child.py').write_text('''import json, os, signal, sys, time
import numpy
if sys.argv[1] == 'sleep': time.sleep(30)
if sys.argv[1] == 'die': os._exit(247)
print(json.dumps(dict(env=sorted(set(os.environ) - {'HOME', 'PATH'}), numpy=numpy.__version__, exe=sys.executable)))
sys.exit(3)
""" + t[b:]
t = re.sub(r"os\.kill\(pid, 0\)", "pass", t).replace('os.kill(pid, signal.SIGKILL)', 'os.kill(pid, signal.SIGTERM)').replace('os.uname().nodename', "'pc'").replace("Path('/proc/sys/kernel/core_pattern').read_text().strip()", "'-'")
t = re.sub(r'(?m)^os\.symlink.*$', '', t)              # no right to make links here; absent gives the same words
t = re.sub(r"(?m)^check\('no limit.*$", '', t)
q = HERE / 'host_check41_windows.py'
q.write_text(t, 'utf-8')
k = 1
top = HERE / 'probe'
if not top.exists():
    os.mkdir(top, 0o700)
while (top / ('p%02d' % k)).exists():
    k += 1
r = subprocess.run([sys.executable, '-B', '-s', str(q), str(HERE / 'code_posix'), str(top / ('p%02d' % k))], capture_output=True)
print(r.returncode, r.stdout.decode('utf-8', 'replace'), r.stderr.decode('utf-8', 'replace')[-1500:])
