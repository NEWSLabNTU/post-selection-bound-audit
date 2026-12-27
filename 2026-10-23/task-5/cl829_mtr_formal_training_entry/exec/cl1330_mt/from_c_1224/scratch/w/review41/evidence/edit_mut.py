from pathlib import Path
p = Path(__file__).resolve().parent / 'mut.py'
t = p.read_text('utf-8')
a = "base = at / 'r'\n"
assert t.count(a) == 1
t = t.replace(a, '''import subprocess, threading
def stop():
    """A changed copy that waits for ever: its own processes are ended, found by the path of the copy."""
    print('HANG: stopped after 240 s', flush=True)
    me = str(Q)
    subprocess.run(['powershell.exe', '-NoProfile', '-Command', "Get-CimInstance Win32_Process -Filter \\"Name='python.exe'\\" | Where-Object { $_.CommandLine -like '*%s*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -Confirm:$false }" % me])
dog = lambda: threading.Timer(240, stop)
''' + a)
a = "    t = time.time()\n    try:\n"
assert t.count(a) == 1
t = t.replace(a, "    t = time.time()\n    d = dog(); d.daemon = True; d.start()\n    try:\n")
a = "    print('RESULT %s %s"
assert t.count(a) == 1
t = t.replace(a, "    d.cancel()\n" + a)
p.write_text(t, 'utf-8', newline='\n')
print('ok')
