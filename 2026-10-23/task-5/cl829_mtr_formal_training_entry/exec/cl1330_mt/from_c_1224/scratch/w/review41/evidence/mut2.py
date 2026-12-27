"""Runs a scenario of run41.py against a copy of the programs with one place changed. Data: the ready sets, read only.
Usage: mut.py <mutation> <scenario>[,<scenario>]"""
import json, re, shutil, sys, time, types
from pathlib import Path
W = Path(__file__).resolve().parent
TOP = W.parents[1]                                       # .../scratchpad/w holds the ready sets and this folder
READY = TOP / 'run41/v2'
sys.path.insert(0, str(W))
from mutations2 import M

name, scenarios = sys.argv[1], sys.argv[2].split(',')
at = W / 'm2' / name
Q = at / 'p'
if not Q.exists():
    shutil.copytree(W / 'snap2/first_read_parent', Q)
    for f, a, b in M[name][1]:
        p = Q / f
        t = p.read_text('utf-8')
        assert t.count(a) == 1, (f, t.count(a), a)
        p.write_text(t.replace(a, b), 'utf-8', newline='\n')
sys.modules['varied41'] = types.ModuleType('varied41')   # builds sets; not needed, the ready ones are read
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import run41
assert Path(run41.__file__).parents[1] == Q and run41.Q == Q
def data(base, gates):
    return json.loads((READY / ('varied_' + gates) / 'parts.json').read_bytes())
run41.data = data
right = run41.issue41.issue
def issue(folder, code_root, parts, **changes):
    r = changes.get('rehearsal')
    if type(r) is dict:
        changes['rehearsal'] = dict(r, root=str(TOP))
    return right(folder, code_root, parts, **changes)
run41.issue41.issue = issue
import subprocess, threading
def stop():
    """A changed copy that waits for ever: its own processes are ended, found by the path of the copy."""
    print('HANG: stopped after 240 s', flush=True)
    me = str(Q)
    subprocess.run(['powershell.exe', '-NoProfile', '-Command', "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -like '*%s*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -Confirm:$false }" % me])
dog = lambda: threading.Timer(240, stop)
base = at / 'r'
base.mkdir(exist_ok=True)
for s in scenarios:
    t = time.time()
    d = dog(); d.daemon = True; d.start()
    try:
        dict(refuse=run41.refuse, parents=run41.parents).get(s, lambda b: run41.scenario(b, s))(base)
        end = ''
    except Exception as e:
        end = 'driver stopped: %s %s' % (type(e).__name__, e)
    d.cancel()
    print('RESULT %s %s: checks=%d failed=%d %s %.0f s' % (name, s, len(run41.LOG), run41.LOG.count(False), end, time.time() - t), flush=True)
    run41.LOG.clear()
