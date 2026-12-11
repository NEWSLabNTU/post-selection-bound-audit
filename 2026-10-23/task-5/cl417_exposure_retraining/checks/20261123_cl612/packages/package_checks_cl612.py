"""CL612 section 3.3: two checks of the package, read-only on the inputs.
  1  DIFF_watch_v4_to_v5.diff: the unified diff of package_my/watch_241_v4.py (the registered watcher logic) against watch_241_v5.py, and
     which v4 functions are byte-identical in v5 (function bodies compared as text);
  2  bash -n (parse only, nothing executed) of the installer and of the four start scripts, through WSL's bash.
Writes the diff file into OUT_DIR (new); prints the rest.

usage: python -I -B package_checks_cl612.py OUT_DIR"""
import ast, difflib, hashlib, os, subprocess, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
G = os.path.dirname(os.path.abspath(__file__))
V4 = C + 'package_my/watch_241_v4.py'
V5 = os.path.join(G, 'watch_241_v5.py')
sha = lambda b: hashlib.sha256(b).hexdigest()
out_dir = sys.argv[1]
os.makedirs(out_dir)
a, b = open(V4, 'rb').read(), open(V5, 'rb').read()
print('V4 %s %s' % (sha(a), V4))
print('V5 %s %s' % (sha(b), V5))
diff = ''.join(difflib.unified_diff(a.decode('utf-8').splitlines(True), b.decode('utf-8').splitlines(True), 'watch_241_v4.py', 'watch_241_v5.py'))
with open(os.path.join(out_dir, 'DIFF_watch_v4_to_v5.diff'), 'x', encoding='utf-8', newline='\n') as f:
    f.write(diff)
print('DIFF lines %d sha256 %s' % (diff.count('\n'), sha(diff.encode('utf-8'))))


def functions(src):
    tree = ast.parse(src)
    lines = src.split('\n')
    return dict((n.name, '\n'.join(lines[n.lineno - 1:n.end_lineno])) for n in tree.body if isinstance(n, ast.FunctionDef))


fa, fb = functions(a.decode('utf-8')), functions(b.decode('utf-8'))
for name in sorted(set(fa) | set(fb)):
    state = 'v4 only' if name not in fb else 'v5 only' if name not in fa else ('IDENTICAL' if fa[name] == fb[name] else 'changed')
    print('FUNCTION %-18s %s' % (name, state))
WSL = lambda p: '/mnt/' + p[0].lower() + p[2:].replace('\\', '/')
paths = [os.path.join(G, 'installer', 'install_watch5_241.sh')] + [
    os.path.join(G, 'out', '241', '00000000_04_00.0', rid, 'start_241.sh')
    for rid in ('cl417-mx-s20261007-v3', 'cl417-my-smokeb2-s20261007-v3', 'cl417-my-smokeb3-s20261007-v3', 'cl417-my-s20261007-v3')]
bad = 0
for p in paths:
    p = p.replace('\\', '/')
    r = subprocess.run(['wsl.exe', '-e', 'bash', '-n', WSL(p)], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    print('BASH_N rc=%d %s %s' % (r.returncode, sha(open(p, 'rb').read())[:16], p) + (' stderr=%r' % r.stderr[:300] if r.stderr else ''))
    bad += r.returncode != 0
print('PACKAGE_CHECKS bash_n_failures=%d' % bad)
sys.exit(0 if bad == 0 else 10)
