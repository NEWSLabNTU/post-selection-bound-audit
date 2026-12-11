# -*- coding: utf-8 -*-
"""CL v0.98 CSHA local helper: FINAL_SHA_CSHA.txt, the diff against the T7 tool, and the delivery manifest, from the files as they are now."""
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_csha as A  # noqa: E402
import run_csha_status as B  # noqa: E402

T7 = HERE.parent / 'tpack_t7r1'
PAIRS = (('remote_t7_start.py', 'remote_csha_start.py'), ('job_t7.py', 'job_csha.py'), ('run_t7.py', 'run_csha.py'), ('run_t7_status.py', 'run_csha_status.py'))
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
out = bytearray()
for old, new in PAIRS:
    cp = subprocess.run(['git', 'diff', '--no-index', '--no-color', str(T7 / old), str(HERE / new)], capture_output=True)
    out += cp.stdout
(HERE / 'DIFF_t7r1_to_csha.diff').write_bytes(bytes(out))
lines = ['CL v0.98 CSHA: full SHA-256, local only; no server step is approved', '', '## 1. stdin']
for gate in (A.GATE, B.GATE):
    problems, _s, _d, s, _p = C.prepare(gate, C.T5)
    if problems or s != gate.expected_stdin_sha:
        raise SystemExit('%s: %s %s' % (gate.name, problems, s))
    lines.append('%s  %s  line: %s' % (s, gate.name, gate.approval_line))
lines += ['', '## 2. bound files']
for rel, want in A.BINDINGS + B.BINDINGS:
    lines.append('%s  %s' % (want, rel))
targets, identity = A.read_audit((C.T5 / A.AUDIT_REL).read_bytes())
lines += ['', '## 3. receipts: the small read list, read by the start SSH only, each under 1 MiB, 16 MiB in all']
for r in A.receipt_list(identity, C.T5):
    lines.append('%s  %s' % (r['sha256'], r['path']))
lines += ['', '## 4. the read set: 32 files from the bound table, read limit of each = its size, group limit 394948458016']
for t in targets:
    lines.append('%15d  %s' % (t['size'], t['path']))
lines.append('%15d  total' % sum(t['size'] for t in targets))
lines += ['', '## 5. tool files']
for name in ('job_csha.py', 'remote_csha_start.py', 'run_csha.py', 'run_csha_status.py', 'set_stdin_sha.py', 'make_final_sha.py'):
    lines.append('%s  %s' % (sha(HERE / name), name))
lines.append('%s  %s  (the status remote file, byte for byte the T7 one)' % (sha(C.T5 / B.REMOTE_REL), B.REMOTE_REL))
(HERE / 'FINAL_SHA_CSHA.txt').write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
manifest = []
for p in sorted(HERE.rglob('*')):
    if p.is_file() and p.name != 'DELIVERY_MANIFEST_CSHA.sha256' and '__pycache__' not in p.parts:
        manifest.append('%s  %s' % (sha(p), p.relative_to(HERE).as_posix()))
(HERE / 'DELIVERY_MANIFEST_CSHA.sha256').write_bytes(('\n'.join(manifest) + '\n').encode('utf-8'))
print('manifest', len(manifest), hashlib.sha256((HERE / 'DELIVERY_MANIFEST_CSHA.sha256').read_bytes()).hexdigest())
