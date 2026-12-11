# -*- coding: utf-8 -*-
"""CL v0.99 local helper, from tpack_t8r2/make_final_sha.py: write REV10_SHA into run_formal.py from the rev10 import closure as it is now,
then FINAL_SHA_FORMAL.txt and the delivery manifest.  The start gate has no stdin while the formal application has not written its decisions:
that is recorded, not filled in.  usage: python -B make_final_sha.py"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
src = HERE / 'rev10' / 'src'
runner = HERE / 'run_formal.py'
import run_formal as A  # noqa: E402
closure = {n: sha(src / n) for n in A.import_closure(src)}
text = runner.read_bytes().decode('utf-8')
new, n = re.subn(r"^REV10_SHA = \{[^\n]*\}[^\n]*$", 'REV10_SHA = %r  # the rev10 import closure as delivered, written by make_final_sha.py' % (dict(sorted(closure.items())),), text, flags=re.M)
assert n == 1
runner.write_bytes(new.encode('utf-8'))
for name in ('run_formal', 'run_formal_status'):
    sys.modules.pop(name, None)
import run_formal as A  # noqa: E402,F811
import run_formal_status as B  # noqa: E402
problems, _s, _d, s, _p = C.prepare(B.GATE, C.T5)
if problems or s != B.GATE.expected_stdin_sha:
    raise SystemExit('status: %s %s (run set_stdin_sha.py first)' % (problems, s))
start_problems, _s, _d, start_sha, _p = C.prepare(A.GATE, C.T5)
lines = ['CL v0.99 formal: full SHA-256, local only; no server step is approved', '', '## 1. stdin',
         'none yet  formal  line: %s  (refused at step 2 until the formal application writes DECISIONS: %d pending)' % (A.APPROVAL_LINE, len(A.decision_problems(A.DECISIONS))) if start_sha is None else '%s  formal  line: %s' % (start_sha, A.APPROVAL_LINE),
         '%s  formal_status  line: %s' % (s, B.APPROVAL_LINE), '', '## 2. bound files']
for rel, want in A.GATE.bindings + B.GATE.bindings:
    lines.append('%s  %s' % (want, rel))
lines += ['', '## 3. the rev10 entry, import closure deployed by the start (%d files, %s)' % (len(closure), A.SRC_REL)]
lines += ['%s  %s' % (v, k) for k, v in sorted(closure.items())]
lines += ['', '## 4. tool files']
for name in ('job_formal.py', 'remote_formal_start.py', 'run_formal.py', 'run_formal_status.py', 'set_stdin_sha.py', 'make_final_sha.py', 'make_config_diff.py', 'rev10/RUN_CONFIG_TEMPLATE_v2.json'):
    lines.append('%s  %s' % (sha(HERE / name), name))
lines.append('%s  %s  (the status remote file, byte for byte the T7 one)' % (sha(C.T5 / B.REMOTE_REL), B.REMOTE_REL))
(HERE / 'FINAL_SHA_FORMAL.txt').write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
manifest = []
for p in sorted(HERE.rglob('*')):
    if p.is_file() and p.name != 'DELIVERY_MANIFEST_FORMAL.sha256' and '__pycache__' not in p.parts:
        manifest.append('%s  %s' % (sha(p), p.relative_to(HERE).as_posix()))
(HERE / 'DELIVERY_MANIFEST_FORMAL.sha256').write_bytes(('\n'.join(manifest) + '\n').encode('utf-8'))
print('manifest', len(manifest), sha(HERE / 'DELIVERY_MANIFEST_FORMAL.sha256'))
