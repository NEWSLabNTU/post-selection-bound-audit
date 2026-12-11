"""CL436 supplement 10B, stop record S16: why build_dev32.py stopped, and what it left behind.

Read-only. It builds nothing, applies no replacement and does not rerun the build.
A the literal anchors of build_dev32.py: occurrences of each in dev31's projection_sign.py and, where an anchor's first
  line occurs with other leading blanks, those lines.
B the three anchors computed for projection_bindings.py: occurrences in dev31.
C which dev32 outputs exist; the digest of dev31.tar and whether each member of the dev31 tree equals the digest list.
"""
import ast
import hashlib
import pathlib
import time

S10 = pathlib.Path(__file__).resolve().parent.parent
T = S10 / 'stage' / 'dev31'


def sha(b):
    return hashlib.sha256(b).hexdigest()


print('time', time.strftime('%F %T %z'))
print('## A anchors for projection_sign.py')
hook = (T / 'womdr/projection_sign.py').read_text(encoding='utf-8')
calls = [n for n in ast.walk(ast.parse((S10 / 'build/build_dev32.py').read_text(encoding='utf-8')))
         if isinstance(n, ast.Call) and getattr(n.func, 'id', None) == 'sub' and getattr(n.args[0], 'id', None) == 'H']
for n in sorted(calls, key=lambda x: x.lineno):
    anchor = ast.literal_eval(n.args[1])
    first = anchor.split('\n')[0]
    print('builder line %d | occurrences %d | first anchor line, %d leading blanks: %r'
          % (n.lineno, hook.count(anchor), len(first) - len(first.lstrip()), first.strip()))
    if not hook.count(anchor):
        for i, line in enumerate(hook.split('\n'), 1):
            if line.strip() == first.strip():
                print('   same text in dev31 at line %d with %d leading blanks' % (i, len(line) - len(line.lstrip())))

print('## B anchors for projection_bindings.py')
pb = (T / 'womdr/projection_bindings.py').read_text(encoding='utf-8')
rel = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md'
for name, anchor in (('amendment path', "'%s'" % rel), ('amendment digest', sha((T / rel).read_bytes())),
                     ('adapter digest', sha((T / 'womdr/projection_sign.py').read_bytes()))):
    print(name, '| occurrences', pb.count(anchor))

print('## C outputs and dev31')
for n in ('dev32', 'dev32.tar', 'dev32.tar.sha256', 'dev32_vs_dev31.diff', 'dev32_vs_dev29.diff'):
    print('exists' if (S10 / 'stage' / n).exists() else 'absent', 's10/stage/' + n)
print('dev31.tar', sha((S10 / 'stage/dev31.tar').read_bytes()))
rows = (S10 / 'stage/dev31.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]
print('dev31 members compared', len(rows), '| different', sum(sha((T / r[66:]).read_bytes()) != r[:64] for r in rows))
