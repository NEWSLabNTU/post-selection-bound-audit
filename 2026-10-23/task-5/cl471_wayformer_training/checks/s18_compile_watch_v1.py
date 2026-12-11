"""CL555 ruling 2: does each new file parse as Python?  compile() only: nothing is executed and no .pyc is written.
usage (from the task directory): python -B checks/s18_compile_watch_v1.py
Writes records/s18_compile_watch_1.txt (exclusive create) and prints the same.
The probe is compiled from exactly the bytes watcher v5.3 sends (CRLF -> LF, remote/watch_v5_3.py) under the name '<stdin>', as
`/usr/bin/python3 -I -S -` reads it on 142.  142 runs Python 3.10; this PC compiles with the version printed below.  A parse here shows the
code is valid for this PC's grammar; it says nothing about 142's library or about running."""
import hashlib
import pathlib
import platform

H = pathlib.Path(__file__).resolve().parent.parent
FILES = ['remote/watch_probe_v5_2.py', 'remote/watch_v5_3.py', 'checks/s18_watch_alarm_v3.py', 'checks/s18_local_processes_v3.py',
         'checks/s18_drill_watch_v3.py', 'checks/s18_derive_deadlines_v1_1.py', 'checks/s18_make_watch_v5_3.py']
out = ['COMPILER python %s (%s)' % (platform.python_version(), platform.python_implementation())]
failed = 0
for rel in FILES:
    data = (H / rel).read_bytes()
    name = rel
    if rel == 'remote/watch_probe_v5_2.py':
        data, name = data.replace(b'\r\n', b'\n'), '<stdin>'
    try:
        compile(data, name, 'exec', dont_inherit=True)
        out.append('COMPILE OK     %s %s' % (hashlib.sha256(data).hexdigest(), rel))
    except SyntaxError as exc:
        failed += 1
        out.append('COMPILE FAILED %s %s %r' % (hashlib.sha256(data).hexdigest(), rel, exc))
out.append('COMPILE files=%d failed=%d' % (len(FILES), failed))
text = '\n'.join(out) + '\n'
with open(H / 'records/s18_compile_watch_1.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(text, end='')
raise SystemExit(1 if failed else 0)
