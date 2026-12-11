"""Derive checks/build_daemon_v3c.py from build_daemon_v3.py: one line differs (CRLF -> LF before the replacements).
Same reason as build_daemon_v3b.reason.txt.  build_daemon_v3b.py was never run: sed wrote real line breaks into that line, and it is kept as it is."""
import pathlib

H = pathlib.Path(__file__).resolve().parent
old = "s = data.decode('utf-8')\n"
new = "s = data.decode('utf-8').replace('\\r\\n', '\\n')\n"
text = (H / 'build_daemon_v3.py').read_bytes().decode('utf-8')
assert text.count(old) == 1
with open(H / 'build_daemon_v3c.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text.replace(old, new))
print('build_daemon_v3c.py written')
