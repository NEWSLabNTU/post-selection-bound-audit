"""CL1017-09: syntax checks of the r2 files (own tooling). Usage: python -B check_s08_scripts_r2_02.py <out (new)>
Version 02: plain bash from Python on this PC is C:\\Windows\\System32\\bash.exe (WSL, forbidden by the owner);
this version runs Git's bash by absolute path and refuses anything under System32. Otherwise as check_s08_scripts_r2.py.
bash -n on every .sh in scripts_r2; ast.parse on the python heredoc bodies (between <<'PY' and PY) of launch08_02.sh,
read08_root.sh, readback08_root.sh and on tools/transfer08_root.py and tools/check_readback08_root.py; the digest of
the wrapper that launch08_02.sh asserts equals the generated wrapper; no line of launch08_02.sh, run_ledger_08_root.sh
or read08_root.sh names a write target under /mnt/p5plus other than the read-only inputs (listed lines are printed).
"""
import ast, hashlib, re, subprocess, sys
from pathlib import Path

GIT_BASH = Path(r'C:\Program Files\Git\usr\bin\bash.exe')
assert GIT_BASH.is_file() and 'system32' not in str(GIT_BASH).lower() and 'Git' in GIT_BASH.parts, GIT_BASH

D = Path(__file__).resolve().parents[1]
S, T = D / 'scripts_r2', D / 'tools'
lines, ok = [], []


def rec(name, good, detail=''):
    ok.append(good); lines.append(f'{"PASS" if good else "FAIL"} {name} {detail}'.rstrip())


for sh in sorted(S.glob('*.sh')):
    r = subprocess.run([str(GIT_BASH), '-n', sh.as_posix()], capture_output=True, text=True)
    rec(f'bash -n {sh.name}', r.returncode == 0, r.stderr.strip())
for name in ('launch08_02.sh', 'read08_root.sh', 'readback08_root.sh'):
    text = (S / name).read_text(encoding='utf-8')
    m = re.search(r"<<'PY'\n(.*?)\nPY\n", text, re.S)
    try:
        ast.parse(m.group(1)); rec(f'ast heredoc {name}', True)
    except SyntaxError as e:
        rec(f'ast heredoc {name}', False, str(e))
for py in (T / 'transfer08_root.py', T / 'check_readback08_root.py'):
    try:
        ast.parse(py.read_text(encoding='utf-8')); rec(f'ast {py.name}', True)
    except SyntaxError as e:
        rec(f'ast {py.name}', False, str(e))
wrap = hashlib.sha256((S / 'run_ledger_08_root.sh').read_bytes()).hexdigest()
rec('launch08_02.sh asserts the wrapper digest', f"WRAP_SHA = '{wrap}'" in (S / 'launch08_02.sh').read_text(encoding='utf-8'), wrap)
for name in ('launch08_02.sh', 'run_ledger_08_root.sh', 'read08_root.sh'):
    for i, l in enumerate((S / name).read_text(encoding='utf-8').splitlines(), 1):
        if '/mnt/p5plus' in l or "w / '" in l or '$W/' in l:
            lines.append(f'  p5plus reference {name}:{i}: {l.strip()[:170]}')
lines.append('RESULT ' + ('PASS' if all(ok) else f'FAIL ({ok.count(False)} of {len(ok)})'))
body = '\n'.join(lines) + '\n'
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
