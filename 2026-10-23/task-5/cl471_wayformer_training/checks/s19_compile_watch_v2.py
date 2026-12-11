"""CL565 section 1 C: does each new file parse as Python?  compile() only: nothing is executed and no .pyc is written.
usage (from the task directory): python -B checks/s19_compile_watch_v2.py
Writes records/s19_compile_watch_2.txt (exclusive create) and prints the same.
The probe is compiled from exactly its file bytes under the name '<stdin>', as watcher v5.4 sends them (no line-ending change) and as
`/usr/bin/python3 -I -S -` reads them on 142; the file must hold no CR byte and only ASCII.  142 runs Python 3.10; this PC compiles with the
version printed below.  A parse here shows the code is valid for this PC's grammar; it says nothing about 142's library or about running."""
import hashlib
import pathlib
import platform

H = pathlib.Path(__file__).resolve().parent.parent
FILES = ['remote/watch_probe_v5_3.py', 'remote/watch_v5_4.py', 'checks/s19_watch_alarm_v3_1.py', 'checks/s18_local_processes_v3.py',
         'checks/s19_drill_watch_v4.py', 'checks/s19_derive_deadlines_v2.py', 'checks/s19_make_watch_v5_4.py']
out = ['COMPILER python %s (%s)' % (platform.python_version(), platform.python_implementation())]
failed = 0
for rel in FILES:
    data = (H / rel).read_bytes()
    name = '<stdin>' if rel == 'remote/watch_probe_v5_3.py' else rel
    try:
        if name == '<stdin>' and (b'\r' in data or not data.isascii()):
            raise SyntaxError('probe bytes hold a CR byte or a non-ASCII byte')
        compile(data, name, 'exec', dont_inherit=True)
        out.append('COMPILE OK     %s %s' % (hashlib.sha256(data).hexdigest(), rel))
    except SyntaxError as exc:
        failed += 1
        out.append('COMPILE FAILED %s %s %r' % (hashlib.sha256(data).hexdigest(), rel, exc))
out.append('COMPILE files=%d failed=%d' % (len(FILES), failed))
text = '\n'.join(out) + '\n'
with open(H / 'records/s19_compile_watch_2.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(text, end='')
raise SystemExit(1 if failed else 0)
