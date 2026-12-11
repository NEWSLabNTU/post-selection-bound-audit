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

OLD = HERE.parent / 'tpack_csha'
PAIRS = tuple((n, n) for n in ('job_csha.py', 'remote_csha_start.py', 'run_csha.py', 'run_csha_status.py', 'make_final_sha.py', 'tests/test_remote_csha.py', 'tests/test_run_csha.py', 'tests/mutation_check_csha.py', 'READ_WRITE_LIST_CSHA.md', 'CSHA_EXECUTION_REQUEST_DRAFT.md', 'REPORT_CSHA.md'))
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
out = bytearray()
for old, new in PAIRS:
    cp = subprocess.run(['git', 'diff', '--no-index', '--no-color', str(OLD / old), str(HERE / new)], capture_output=True)
    out += cp.stdout
(HERE / 'DIFF_csha_to_cshar1.diff').write_bytes(bytes(out))
lines = ['CL v0.98 CSHA: full SHA-256, local only; no server step is approved', '', '## 1. stdin']
for gate in (A.GATE, B.GATE):
    problems, _s, _d, s, _p = C.prepare(gate, C.T5)
    if problems or s != gate.expected_stdin_sha:
        raise SystemExit('%s: %s %s' % (gate.name, problems, s))
    lines.append('%s  %s  line: %s' % (s, gate.name, gate.approval_line))
lines += ['', '## 2. bound files']
for rel, want in A.BINDINGS + B.BINDINGS:
    lines.append('%s  %s' % (want, rel))
targets, identity, sources = A.read_set(C.T5)
lines += ['', '## 3. receipts: the small read list, read by the start SSH only, each under 1 MiB, 16 MiB in all']
for r in A.receipt_list(identity, C.T5):
    lines.append('%s  %s' % (r['sha256'], r['path']))
lines += ['', '## 4. the read set: 32 files from the bound table, then 20 file_list.pkl; read limit of each = its size; group limit = the total']
for t in targets:
    lines.append('%15d  %s' % (t['size'], t['path']))
lines.append('%15d  total of the 32' % sum(t['size'] for t in targets[:32]))
lines.append('%15d  total of the 20 file_list.pkl' % sum(t['size'] for t in targets[32:]))
lines.append('%15d  total' % sum(t['size'] for t in targets))
lines += ['', '## 4a. the record each file_list.pkl size stands in']
for batch, row in sorted(sources.items()):
    lines.append('%s  %15d  %s' % (batch, row['size'], row['size_source']))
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
