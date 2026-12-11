# -*- coding: utf-8 -*-
"""CL v0.98 T8 local helper: FINAL_SHA_T8.txt, the diff against the T7 tool, and the delivery manifest, from the files as they are now."""
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t8 as A  # noqa: E402
import run_t8_status as B  # noqa: E402

OLD = HERE.parent / 'tpack_t8r1'
PAIRS = tuple((n, n) for n in ('job_t8.py', 't8_readback.py', 'remote_t8_start.py', 'run_t8.py', 'run_t8_status.py', 'build_t8_roots.py', 'RUN_CONFIG_TEMPLATE_T8.json', 'make_final_sha.py', 'tests/test_build_roots.py', 'T8_EXECUTION_REQUEST_DRAFT.md', 'REPORT_T8.md', 'set_stdin_sha.py', 'tests/test_remote_t8.py'))
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
out = bytearray()
for old, new in PAIRS:
    out += subprocess.run(['git', 'diff', '--no-index', '--no-color', str(OLD / old), str(HERE / new)], capture_output=True).stdout
(HERE / 'DIFF_t8r1_to_t8r2.diff').write_bytes(bytes(out))
problems, _s, _d, s, _p = C.prepare(B.GATE, C.T5)
if problems or s != B.GATE.expected_stdin_sha:
    raise SystemExit('status: %s %s' % (problems, s))
start_problems, _s, _d, start_sha, _p = C.prepare(A.GATE, C.T5)
if start_problems or start_sha != A.GATE.expected_stdin_sha:
    raise SystemExit('start: %s %s' % (start_problems, start_sha))
lines = ['CL v0.98 T8: full SHA-256, local only; no server step is approved', '', '## 1. stdin',
         '%s  t8  line: %s' % (start_sha, A.APPROVAL_LINE),
         '%s  t8_status  line: %s' % (s, B.APPROVAL_LINE), '', '## 2. bound files']
for rel, want in A.GATE.bindings + B.GATE.bindings:
    lines.append('%s  %s' % (want, rel))
lines += ['', '## 3. the rev9 entry, bytes unchanged from what T7 deployed (import closure, 12 files, from %s)' % A.SRC_REL]
for name, want in sorted(A.REV9_SHA.items()):
    got = sha(C.T5 / A.SRC_REL / name)
    if got != want:
        raise SystemExit('%s differs' % name)
    lines.append('%s  %s' % (want, name))
lines += ['', '## 4. tool files']
for name in ('job_t8.py', 't8_readback.py', 'remote_t8_start.py', 'run_t8.py', 'run_t8_status.py', 'build_t8_roots.py', 'set_stdin_sha.py', 'make_final_sha.py', 'verify_t8_roots_final.py', 'RUN_CONFIG_TEMPLATE_T8.json', 'T8_ROOTS_FINAL.json', 'VERIFY_T8_ROOTS_FINAL.json'):
    lines.append('%s  %s' % (sha(HERE / name), name))
lines.append('%s  %s  (the status remote file, byte for byte the T7 one)' % (sha(C.T5 / B.REMOTE_REL), B.REMOTE_REL))
lines += ['', '## 5. index list: 0 to 705831 once, ascending, made on the server from this rule and held to this SHA', '%s  segment_indices.json' % hashlib.sha256(A.indices_bytes()).hexdigest()]
(HERE / 'FINAL_SHA_T8.txt').write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))
manifest = []
for p in sorted(HERE.rglob('*')):
    if p.is_file() and p.name != 'DELIVERY_MANIFEST_T8.sha256' and '__pycache__' not in p.parts:
        manifest.append('%s  %s' % (sha(p), p.relative_to(HERE).as_posix()))
(HERE / 'DELIVERY_MANIFEST_T8.sha256').write_bytes(('\n'.join(manifest) + '\n').encode('utf-8'))
print('manifest', len(manifest), hashlib.sha256((HERE / 'DELIVERY_MANIFEST_T8.sha256').read_bytes()).hexdigest())
