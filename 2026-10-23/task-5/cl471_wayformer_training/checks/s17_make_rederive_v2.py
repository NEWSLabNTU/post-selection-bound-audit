"""Build checks/s17_rederive_v2.py from v1 (reason: checks/s17_rederive_v2.reason.txt)."""
import difflib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s17_rederive_v1.py').read_bytes().decode('utf-8').replace('\r\n', '\n')
new = old
for a, b in (('''    if event == "open" and str(args[0]).startswith(("/tmp/", "/var/tmp/", "/usr/tmp/")):\n''',
              '''    if event == "open" and str(args[0]).startswith(("/tmp/", "/var/tmp/", "/usr/tmp/")) and not str(args[0]).startswith(OWN):\n'''),
             ("    code = r'''import errno, sys, tempfile\n", "    code = r'''import errno, sys, tempfile\nOWN = sys.argv[1] + \"/\"\n"),
             ("p = subprocess.run([sys.executable, '-I', '-c', code], cwd=", "p = subprocess.run([sys.executable, '-I', '-c', code, T], cwd=")):
    assert new.count(a) == 1, a
    new = new.replace(a, b)
checks = lambda text: [x.strip() for x in text.split('\n') if x.strip().startswith('check(')]
assert checks(old) == checks(new)
with open(H / 'checks/s17_rederive_v2.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(new)
with open(H / 'records/s17_rederive_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), 'v1', 'v2', lineterm='', n=0)) + '\n')
print('BUILT checks/s17_rederive_v2.py check_lines_identical=%d' % len(checks(new)))
