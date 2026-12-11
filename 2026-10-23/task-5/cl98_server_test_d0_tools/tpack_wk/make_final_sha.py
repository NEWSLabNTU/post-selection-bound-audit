# -*- coding: utf-8 -*-
"""CL v0.98 WK: the full SHA-256 list of the delivery, into FINAL_SHA_WK.txt.  Every stdin is made here again from the files as they are; a stdin that differs from the one written in its runner stops this script."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_rb  # noqa: E402
import run_rb_status  # noqa: E402
import run_wk  # noqa: E402
import run_wk_status  # noqa: E402

TOOL_FILES = ('run_rb.py', 'remote_rb_start.py', 'job_rb.py', 'run_rb_status.py', 'make_rb_inputs.py', 'RB_INPUTS.json',
              'run_wk.py', 'remote_wk_start.py', 'job_wk.py', 'wk_cpu.py', 'run_wk_status.py', 'make_wk_window.py', 'wk_window_indices.json',
              'set_stdin_sha.py', 'make_final_sha.py')
TESTS = ('tests/test_remote_rb.py', 'tests/test_remote_wk.py', 'tests/test_run_wk.py', 'tests/test_wk_entry.py', 'tests/mutation_check_wk.py', 'tests/mutation_local_wk.py', 'tests/run_wsl.sh', 'tests/run_mutation_wsl.sh')
DOCS = ('RB_EXECUTION_REQUEST_DRAFT.md', 'WK_EXECUTION_REQUEST_DRAFT.md', 'READ_WRITE_LIST_RB.md', 'READ_WRITE_LIST_WK.md', 'REPORT_WK.md', 'DIFF_WK_from_T7_T8.diff', 'PROGRESS_WK_2026-11-03.md')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    out = ['CL v0.98 WK (A: T8 read-back, B: workers short test): full SHA-256, local only; no server step is approved', '']
    out.append('## 1. stdin (made again here; each equals the value written in its runner)')
    for module in (run_rb, run_rb_status, run_wk, run_wk_status):
        problems, _, _, s, _ = C.prepare(module.GATE, C.T5)
        if problems or s != module.EXPECTED_STDIN_SHA:
            raise SystemExit('%s: %s / %s vs %s' % (module.GATE.name, problems, s, module.EXPECTED_STDIN_SHA))
        out.append('%s  %-9s line: %s' % (s, module.GATE.name, module.GATE.approval_line))
    out += ['', '## 2. bound files of the start gates (relative to task-5)']
    seen = set()
    for module in (run_rb, run_rb_status, run_wk, run_wk_status):
        for rel, want in module.GATE.bindings:
            if rel in seen:
                continue
            seen.add(rel)
            got = sha(C.T5 / rel)
            if got != want:
                raise SystemExit('%s differs' % rel)
            out.append('%s  %s' % (got, rel))
    out += ['', '## 3. rev9, bytes unchanged from what T7 and T8 deployed (cl98_server_test_d0_tools/tpack_t7r1/rev9/src)']
    src = C.T5 / run_wk.SRC_REL
    for name in sorted(set(run_wk.REV9_SHA) | set(run_rb.REV9_SHA)):
        got = sha(src / name)
        if got != (run_wk.REV9_SHA.get(name) or run_rb.REV9_SHA.get(name)):
            raise SystemExit('%s differs' % name)
        out.append('%s  %s%s' % (got, name, '' if name in run_wk.REV9_SHA else '  (A only)') + ('  (also A)' if name in run_rb.REV9_SHA and name in run_wk.REV9_SHA else ''))
    out.append('%s  cl98_server_test_d0_tools/tpack_t8r2/t8_readback.py  (A, T8 bytes)' % sha(C.T5 / run_rb.READBACK_REL))
    out.append('%s  cl98_server_test_d0_tools/tpack_t7r1/remote_t7_status.py  (both status reads, byte for byte the T7 one)' % sha(C.T5 / run_wk_status.REMOTE_REL))
    for title, names in (('## 4. tool files (tpack_wk)', TOOL_FILES), ('## 5. tests', TESTS), ('## 6. documents', DOCS)):
        out += ['', title]
        for name in names:
            out.append('%s  %s' % (sha(HERE / name), name))
    results = sorted(p for p in (HERE / 'test_results').iterdir() if p.is_file())
    out += ['', '## 7. test results (tpack_wk/test_results)'] + ['%s  %s' % (sha(p), p.name) for p in results]
    (HERE / 'FINAL_SHA_WK.txt').write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
    print('\n'.join(out[:8]))


if __name__ == '__main__':
    main()
